# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-08. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 08 Tuesday, 1661 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 71+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 70.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.84      316  |   +3.26   24 |   +3.58    5 |  +31.30   16 |  Vanderbilt
   2  Quinn Ellis               =  +6.55      372  |   +3.54   13 |   +3.01   15 |  +24.96   78 |  St. John's (NY)
   3  Dedan Thomas Jr.          =  +6.19      341  |   +3.57   11 |   +2.61   32 |  +26.97   52 |  Houston
   4  Andrej Stojakovic         =  +6.13      304  |   +5.42    1 |   +0.71  825 |  +30.70   21 |  Illinois
   5  Quentin Coleman           =  +5.78      273  |   +4.42    2 |   +1.36  350 |  +29.61   28 |  Illinois
   6  Motiejus Krivas           =  +5.73      295  |   +3.31   20 |   +2.42   47 |  +22.21  137 |  Arizona
   7  Austin Goosby             =  +5.44      275  |   +1.61  335 |   +3.83    2 |  +31.27   18 |  Texas
   8  Brady Koehler             =  +5.36      347  |   +3.96    4 |   +1.39  326 |  +18.73  239 |  Notre Dame
   9  Pryce Sandfort            =  +5.30      316  |   +4.23    3 |   +1.07  522 |  +22.54  130 |  Nebraska
  10  Tounde Yessoufou          =  +5.25      289  |   +1.71  284 |   +3.55    6 |  +26.32   61 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Joseph Tugler             =  +5.15      284  |   +3.08   28 |   +2.08   88 |  +26.46   59 |  Houston
  12  Tre Singleton             =  +5.15      269  |   +1.90  213 |   +3.24    9 |  +22.00  140 |  Iowa St.
  13  Tre White                 =  +5.07      290  |   +2.33  114 |   +2.75   26 |  +22.71  125 |  Kansas
  14  Asim Djulovic             =  +5.06      278  |   +3.73    8 |   +1.33  364 |  +19.84  201 |  Butler
  15  Jaeden Mustaf             =  +5.04      288  |   +2.19  143 |   +2.85   22 |  +27.51   42 |  Indiana
  16  Zavier Zens               =  +4.94      244  |   +3.31   22 |   +1.63  228 |  +30.48   23 |  Illinois
  17  Cayden Boozer             =  +4.92      232  |   +1.89  220 |   +3.03   14 |  +23.42  114 |  Duke
  18  Eric Dailey Jr.           =  +4.90      290  |   +2.52   81 |   +2.37   54 |  +24.91   80 |  UCLA
  19  Tyran Stokes              =  +4.89      224  |   +1.95  199 |   +2.94   18 |  +24.99   77 |  Kansas
  20  Simon Majok               =  +4.86      139  |   +1.80  249 |   +3.06   12 |  +31.85    9 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Thijs De Ridder           =  +4.86      303  |   +2.98   32 |   +1.88  132 |  +24.37   90 |  Virginia
  22  Darren Harris             =  +4.80      293  |   +3.90    5 |   +0.90  659 |  +26.52   58 |  Indiana
  23  Donovan Dent              =  +4.77      354  |   +2.19  142 |   +2.58   34 |  +22.54  131 |  LSU
  24  Caleb Holt                =  +4.77      327  |   +2.73   52 |   +2.04   96 |  +18.51  253 |  Arizona
  25  Ace Glass III             =  +4.73      245  |   +2.78   44 |   +1.95  117 |  +31.32   15 |  Vanderbilt
  26  Sebastian Williams-Adams  =  +4.67      243  |   +2.79   42 |   +1.89  130 |  +31.29   17 |  Vanderbilt
  27  J.P. Estrella             =  +4.67      275  |   +3.61   10 |   +1.06  530 |  +14.69  432 |  Michigan
  28  Shelton Henderson         =  +4.67      327  |   +1.00  692 |   +3.67    3 |  +26.17   62 |  Miami (FL)
  29  Narcisse Ngoy             =  +4.65      144  |   +1.34  475 |   +3.31    8 |  +31.76   12 |  Auburn
  30  Jaylen Petty              =  +4.63      279  |   +2.23  136 |   +2.40   50 |  +24.52   86 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Urban Klavzar             =  +4.61      237  |   +2.77   45 |   +1.84  147 |  +21.25  151 |  Florida
  32  Jeremy Dent-Smith         =  +4.61      269  |   +3.65    9 |   +0.96  605 |  +16.26  358 |  Saint Mary's (CA)
  33  Baye Ndongo               =  +4.60      299  |   +2.28  128 |   +2.32   61 |  +21.02  159 |  Pittsburgh
  34  Toni Bryant               =  +4.58      266  |   +2.22  138 |   +2.35   58 |  +26.84   53 |  Missouri
  35  Amari Allen               =  +4.57      310  |   +2.54   77 |   +2.04   97 |  +10.93  675 |  Alabama
  36  David Punch               =  +4.57      277  |   +2.72   56 |   +1.85  145 |  +27.87   38 |  Texas
  37  Ben Henshall              =  +4.50      223  |   +2.31  122 |   +2.19   71 |  +25.06   76 |  Ole Miss
  38  Jalil Bethea              =  +4.42      190  |   +2.03  180 |   +2.38   53 |  +25.70   67 |  Pittsburgh
  39  Tomislav Ivisic           =  +4.41      242  |   +3.24   25 |   +1.17  449 |  +30.72   20 |  Illinois
  40  Lincoln Williams          =  +4.37      157  |   +3.35   19 |   +1.02  562 |  +33.59    7 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Michael Ruzic             =  +4.37      235  |   +2.43   94 |   +1.94  120 |  +28.31   35 |  LSU
  42  Jacob Walker              =  +4.34      273  |   +2.89   36 |   +1.45  298 |  +21.82  144 |  Oklahoma St.
  43  Isaac Asuma               =  +4.31      306  |   +2.24  133 |   +2.07   89 |  +16.01  364 |  Minnesota
  44  Alijah Arenas             =  +4.30      371  |   +1.98  192 |   +2.32   62 |  +17.45  305 |  Southern California
  45  Dovydas Butka             =  +4.29      302  |   +2.13  157 |   +2.16   76 |  +15.19  405 |  Boise St.
  46  Dallin Hall               =  +4.29      294  |   +3.36   17 |   +0.93  626 |  +26.78   55 |  Utah St.
  47  Mason Falslev             =  +4.28      284  |   +3.31   21 |   +0.97  591 |  +27.32   46 |  Utah St.
  48  Ethan Brown               =  +4.24      290  |   +2.73   53 |   +1.51  267 |  +27.61   40 |  Illinois
  49  Robert Wright III         =  +4.23      154  |   +3.73    7 |   +0.49 1062 |  +29.85   26 |  BYU
  50  Cruz Davis                =  +4.22      307  |   +0.85  823 |   +3.37    7 |  +22.68  126 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Chase Foster              =  +4.21      288  |   +2.58   72 |   +1.63  221 |  +20.70  170 |  Pittsburgh
  52  Adam Clark                =  +4.21      292  |   +1.85  227 |   +2.36   56 |  +20.65  175 |  Ole Miss
  53  Layden Blocker            =  +4.20      278  |   +1.11  608 |   +3.09   11 |  +20.29  189 |  DePaul
  54  Jermaine O'Neal Jr.       =  +4.17      143  |   +2.46   89 |   +1.71  189 |  +35.85    4 |  SMU
  55  Kashie Natt               =  +4.14      272  |   +2.76   49 |   +1.38  338 |  +21.00  161 |  Oklahoma St.
  56  Jalen Shelley             =  +4.12      246  |   +2.73   54 |   +1.39  329 |  +22.57  129 |  Texas A&M
  57  Kael Combs                =  +4.12      161  |   +2.51   83 |   +1.61  236 |  +26.37   60 |  Iowa
  58  Luka Bogavac              =  +4.11      147  |   +2.34  112 |   +1.77  168 |  +29.02   30 |  Oklahoma St.
  59  Sam Lewis                 =  +4.10      305  |   +1.79  252 |   +2.31   63 |  +22.15  138 |  Virginia
  60  Kevair Kennedy            =  +4.09      359  |   +2.90   35 |   +1.19  438 |  +17.23  320 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Adrien Stevens            =  +4.09      269  |   +2.38  105 |   +1.71  188 |  +18.76  237 |  Marquette
  62  Juke Harris               =  +4.05      250  |   +1.07  635 |   +2.98   17 |  +17.61  302 |  Tennessee
  63  Damarion Dennis           =  +4.03      183  |   +1.12  603 |   +2.91   19 |  +30.00   25 |  Texas Tech
  64  Joe Philon III            =  +4.03      201  |   +2.05  177 |   +1.99  110 |  +28.49   32 |  UCLA
  65  Jake Hall                 =  +4.03      254  |   +2.02  185 |   +2.01  104 |  +17.03  333 |  New Mexico
  66  Peter Bandelj             =  +4.01      208  |   +1.33  480 |   +2.68   30 |  +20.49  179 |  Nevada
  67  Cale Jacobsen             =  +4.00      274  |   +1.23  533 |   +2.77   25 |  +20.12  192 |  Nebraska
  68  Brent Bland               =  +3.99      178  |   +2.46   91 |   +1.53  255 |  +30.69   22 |  Miami (FL)
  69  Jeremy Fears Jr.          =  +3.97      258  |   +1.94  201 |   +2.03   98 |  +18.66  244 |  Michigan St.
  70  Chandler Bing             =  +3.97      256  |   +2.67   60 |   +1.31  373 |  +28.33   34 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Bryce Lindsay             =  +3.96      260  |   +2.79   41 |   +1.17  451 |  +24.24   94 |  Indiana
  72  Mercy Miller              =  +3.96      308  |   +2.99   30 |   +0.97  592 |  +24.06   98 |  Houston
  73  Caleb Gaskins             =  +3.96      230  |   +1.44  417 |   +2.52   38 |  +31.58   13 |  Miami (FL)
  74  Jayden Ross               =  +3.93      261  |   +1.75  271 |   +2.18   72 |  +19.01  227 |  UConn
  75  Jacob Cofie               =  +3.93      252  |   +1.13  595 |   +2.79   24 |  +20.94  162 |  Southern California
  76  Collin Chandler           =  +3.92      268  |   +3.47   14 |   +0.45 1111 |  +19.37  217 |  BYU
  77  Moustapha Thiam           =  +3.92      229  |   +2.40  101 |   +1.52  264 |  +15.21  404 |  Michigan
  78  Thomas Dowd               =  +3.90      228  |   +0.76  884 |   +3.13   10 |  +20.02  196 |  Auburn
  79  Matas Vokietaitis         =  +3.86      263  |   +1.13  597 |   +2.73   27 |  +27.39   44 |  Texas
  80  Robert Fields             =  +3.86      267  |   +2.31  123 |   +1.55  248 |  +22.81  122 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Josh Clark                =  +3.84      135  |   +2.22  139 |   +1.63  229 |  +30.31   24 |  Marquette
  82  Brandon Williams          =  +3.83      174  |   +2.13  160 |   +1.70  192 |  +32.67    8 |  UCLA
  83  Berke Buyuktuncel         =  +3.83      250  |   +2.74   51 |   +1.08  509 |  +27.19   49 |  Vanderbilt
  84  David Iweze               =  +3.81      103  |   +2.35  108 |   +1.46  291 |  +35.83    5 |  Cincinnati
  85  Royce Parham              =  +3.81      275  |   +2.10  166 |   +1.71  191 |  +18.27  266 |  Marquette
  86  Sonny Wilson              =  +3.80      320  |   +2.83   40 |   +0.98  588 |  +15.46  393 |  South Fla.
  87  Tae Simmons               =  +3.79      206  |   +2.69   58 |   +1.10  495 |  +20.37  187 |  San Diego St.
  88  Solomon Callaghan         =  +3.79      269  |   +2.64   62 |   +1.15  473 |  +27.05   51 |  Utah St.
  89  Thomas Haugh              =  +3.78      316  |   +2.88   37 |   +0.91  649 |  +14.07  471 |  Florida
  90  Trey Kaufman-Renn         =  +3.78      261  |   +0.93  752 |   +2.85   21 |  +21.12  155 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jason Rivera-Torres       =  +3.77      216  |   +1.34  472 |   +2.43   43 |  +21.08  158 |  High Point
  92  Mason Williams            =  +3.77      240  |   +1.90  215 |   +1.86  140 |  +18.64  245 |  Seattle U
  93  Keanu Dawes               =  +3.76      216  |   +1.99  190 |   +1.77  171 |  +23.49  112 |  Kansas
  94  Damon Wilkinson           =  +3.73      177  |   +1.81  242 |   +1.92  126 |  +25.31   72 |  Nebraska
  95  Elijah Perryman           =  +3.72      167  |   +2.52   82 |   +1.20  433 |  +24.87   82 |  Cincinnati
  96  Vincent Iwuchukwu         =  +3.70      220  |   +3.36   18 |   +0.34 1225 |  +18.98  230 |  Georgetown
  97  Jonathan Powell           =  +3.69      365  |   +1.53  364 |   +2.17   75 |  +17.43  308 |  Pittsburgh
  98  Hampton Sanders           =  +3.69      218  |   +2.76   48 |   +0.93  619 |  +16.57  347 |  Columbia
  99  Brayden Shorter           =  +3.69      249  |   +1.36  458 |   +2.32   60 |  +24.09   97 |  Murray St.
 100  Ivan Kharchenkov          =  +3.68      323  |   +2.23  137 |   +1.46  292 |  +14.74  424 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Sam Alexis                =  +3.68      177  |   +2.32  117 |   +1.36  352 |  +27.93   36 |  Indiana
 102  Abdi Bashir Jr.           =  +3.67      252  |   +2.40   99 |   +1.27  392 |  +25.16   74 |  LSU
 103  Isaiah Johnson            =  +3.66      282  |   +1.82  241 |   +1.84  148 |  +23.94  103 |  Texas
 104  Trevin Jirak              =  +3.65      147  |   +3.08   27 |   +0.58  970 |  +27.42   43 |  Iowa
 105  Patrick Ngongba           =  +3.65      274  |   +1.50  379 |   +2.15   79 |  +18.05  277 |  Duke
 106  Na'jai Hines              =  +3.64      212  |   +2.62   69 |   +1.03  549 |  +21.13  154 |  UConn
 107  John Mobley Jr.           =  +3.63      322  |   +2.62   68 |   +1.02  559 |  +12.75  545 |  Ohio St.
 108  Tamin Lipsey              =  +3.63      269  |   -0.37 2113 |   +4.00    1 |  +19.80  204 |  Iowa St.
 109  Braylon Mullins           =  +3.63      240  |   +2.62   65 |   +1.00  570 |  +18.84  235 |  UConn
 110  Jamichael Stillwell       =  +3.61      180  |   +1.04  662 |   +2.56   35 |  +25.31   71 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Mihailo Petrovic          =  +3.58      194  |   +1.15  580 |   +2.42   45 |  +19.00  228 |  Seton Hall
 112  Blake Barkley             =  +3.56      213  |   +2.19  144 |   +1.37  345 |  +19.94  199 |  Grand Canyon
 113  Warren Keel               =  +3.56      223  |   +2.32  116 |   +1.24  416 |   +7.93  885 |  Radford
 114  Mo Dioubate               =  +3.56      248  |   +1.90  218 |   +1.66  211 |  +23.25  116 |  LSU
 115  Cooper Koch               =  +3.55      223  |   +2.18  147 |   +1.38  339 |  +20.92  163 |  Iowa
 116  Martin Somerville         =  +3.53      182  |   +1.65  311 |   +1.88  133 |  +21.67  147 |  West Virginia
 117  Seth Trimble              =  +3.53      245  |   +1.91  209 |   +1.62  233 |  +11.23  648 |  Louisville
 118  Paul Djobet               =  +3.53      320  |   +2.30  125 |   +1.22  421 |  +20.69  171 |  Texas St.
 119  Jordan Scott              =  +3.51      210  |   +1.65  315 |   +1.86  141 |  +17.62  301 |  Michigan St.
 120  Adonis Ratliff            =  +3.51      206  |   +1.76  267 |   +1.75  176 |  +24.03   99 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Coen Carr                 =  +3.50      199  |   +1.75  269 |   +1.75  179 |  +19.64  210 |  Michigan St.
 122  Dra Gibbs-Lawhorn         =  +3.50      242  |   +1.30  494 |   +2.19   70 |  +22.96  120 |  Texas Tech
 123  Quentin Jones             =  +3.49      320  |   +2.41   97 |   +1.08  512 |  +13.88  483 |  Saint Louis
 124  Ryder Frost               =  +3.47      142  |   +1.49  386 |   +1.97  112 |  +31.84   10 |  George Washington
 125  Kellen Pickett            =  +3.46      283  |   +2.31  124 |   +1.16  463 |  +14.69  434 |  Wright St.
 126  DJ Hall                   =  +3.46      303  |   +2.61   70 |   +0.84  706 |  +20.42  181 |  Texas St.
 127  Nasir Meyer               =  +3.45      265  |   +1.48  396 |   +1.96  115 |  +18.26  267 |  Wyoming
 128  Brian Carter Jr.          =  +3.43      228  |   +1.65  310 |   +1.78  165 |   +8.80  830 |  William & Mary
 129  Chance Mallory            =  +3.42      313  |   +2.85   38 |   +0.56  986 |  +20.39  184 |  Virginia
 130  Johann Grünloh            =  +3.41      333  |   +1.20  554 |   +2.21   69 |  +20.02  195 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Keyshawn Hall             =  +3.40      345  |   +2.25  132 |   +1.16  465 |  +20.67  173 |  St. John's (NY)
 132  Leroy Blyden Jr.          =  +3.39      290  |   +0.96  727 |   +2.43   44 |  +19.10  223 |  Kansas
 133  Ben Hammond               =  +3.36      272  |   +2.28  127 |   +1.08  510 |  +15.00  418 |  Virginia Tech
 134  Corey Hadnot II           =  +3.35      189  |   +1.32  488 |   +2.03   99 |  +27.90   37 |  Houston
 135  Jackson Shelstad          =  +3.33      332  |   +1.68  296 |   +1.65  217 |   +9.88  751 |  Louisville
 136  Dame Sarr                 =  +3.32      273  |   +1.26  517 |   +2.05   94 |  +17.43  310 |  Duke
 137  Rodney Rice               =  +3.31      342  |   +1.83  236 |   +1.48  274 |  +17.25  319 |  Southern California
 138  Chase McCarty             =  +3.30      181  |   +0.85  828 |   +2.46   41 |  +24.71   85 |  Houston
 139  Alex Condon               =  +3.30      286  |   +1.81  243 |   +1.49  273 |  +14.35  453 |  Florida
 140  Andrija Jelavic           =  +3.30      240  |   +2.03  184 |   +1.27  389 |  +15.08  412 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  William Berg              =  +3.30      254  |   +1.77  259 |   +1.53  257 |  +16.49  349 |  Wichita St.
 142  Stefan Vaaks              =  +3.29      259  |   +2.63   63 |   +0.67  864 |  +25.93   64 |  Illinois
 143  Acaden Lewis              =  +3.29      360  |   +1.40  437 |   +1.89  128 |  +23.27  115 |  Miami (FL)
 144  Braden Huff               =  +3.28      257  |   +2.35  107 |   +0.93  625 |  +11.79  617 |  Gonzaga
 145  Michael Gray Jr.          =  +3.27      171  |   +1.10  616 |   +2.17   74 |  +18.32  264 |  Wichita St.
 146  Arafan Diane              =  +3.27      160  |   +1.28  508 |   +1.99  109 |  +29.76   27 |  Houston
 147  Javan Buchanan            =  +3.27      174  |   +1.19  561 |   +2.08   87 |  +20.83  167 |  West Virginia
 148  Sadiq White Jr.           =  +3.27      228  |   +1.60  336 |   +1.67  207 |  +15.10  409 |  Syracuse
 149  DJ Thomas                 =  +3.26      248  |   +0.37 1257 |   +2.89   20 |  +18.75  238 |  TCU
 150  Santiago Trouet           =  +3.26      190  |   +1.20  553 |   +2.06   92 |  +24.02  101 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Somto Cyril               =  +3.26      224  |   +0.91  778 |   +2.35   59 |  +27.67   39 |  Miami (FL)
 152  Colin Porter              =  +3.25      121  |   +2.23  135 |   +1.02  557 |  +26.09   63 |  Marquette
 153  Ryan Prather Jr.          =  +3.25      270  |   +1.40  436 |   +1.85  144 |  +18.35  261 |  Iowa St.
 154  Jordan Burks              =  +3.25      236  |   +2.77   46 |   +0.48 1072 |  +20.22  191 |  Oklahoma St.
 155  MJ Collins                =  +3.22      267  |   +1.74  273 |   +1.48  278 |  +17.84  286 |  Cincinnati
 156  Thierry Darlan            =  +3.22      227  |   +3.08   26 |   +0.14 1487 |  +12.89  535 |  Santa Clara
 157  Flory Bidunga             =  +3.21      279  |   +2.75   50 |   +0.46 1100 |  +10.51  711 |  Louisville
 158  Ethan Roberts             =  +3.20      289  |   +1.21  546 |   +2.00  105 |  +17.11  328 |  Notre Dame
 159  Justin Ray                =  +3.20      291  |   +3.44   15 |   -0.24 1968 |  +17.08  330 |  Wake Forest
 160  Luke Almodovar            =  +3.19      217  |   +2.61   71 |   +0.58  968 |   +9.36  789 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Lucas Morillo             =  +3.18       81  |   +1.78  256 |   +1.41  319 |  +44.73    1 |  Illinois
 162  Jesse McCulloch           =  +3.18       90  |   +1.80  248 |   +1.37  344 |  +28.69   31 |  Michigan St.
 163  Daniel Freitag            =  +3.17      252  |   +2.70   57 |   +0.47 1088 |  +20.30  188 |  Oregon St.
 164  Davi Remagen              =  +3.16      230  |   +1.70  291 |   +1.47  286 |  +10.25  731 |  UT Martin
 165  Churchill Abass           =  +3.16      141  |   +2.68   59 |   +0.49 1066 |  +18.90  233 |  UCF
 166  Samet Yigitoglu           =  +3.16      218  |   +1.53  360 |   +1.63  226 |  +25.76   66 |  Indiana
 167  Jordan Butler             =  +3.16      141  |   +1.49  392 |   +1.67  205 |  +19.32  218 |  Furman
 168  JJ Andrews                =  +3.15      190  |   +1.93  203 |   +1.22  426 |  +20.54  177 |  Arkansas
 169  Ahmad Nowell              =  +3.15      189  |   +2.76   47 |   +0.39 1175 |  +18.34  262 |  VCU
 170  Isiah Harwell             =  +3.14      228  |   +2.34  111 |   +0.80  748 |  +12.85  541 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  JJ Mandaquit              =  +3.14      322  |   +1.35  466 |   +1.79  160 |  +14.53  445 |  Arizona
 172  Trent Pierce              =  +3.14      248  |   +1.84  232 |   +1.30  377 |  +22.03  139 |  Missouri
 173  Baba Oladotun             =  +3.13      170  |   +1.43  419 |   +1.69  197 |  +15.52  390 |  Maryland
 174  Dante Allen               =  +3.12      306  |   +1.59  341 |   +1.53  254 |  +22.80  123 |  Miami (FL)
 175  Tyler Boston              =  +3.12      293  |   +0.07 1593 |   +3.05   13 |  +15.53  388 |  Seattle U
 176  Omari Witherspoon         =  +3.12      218  |   +0.39 1234 |   +2.73   29 |  +24.28   92 |  George Washington
 177  Armelo Boone              =  +3.11      229  |   +0.64  993 |   +2.48   39 |   +6.63  975 |  Western Ky.
 178  Nojus Indrusaitis         =  +3.10      236  |   +2.13  159 |   +0.98  590 |  +11.75  622 |  California
 179  Amari Evans               =  +3.10      193  |   +2.63   64 |   +0.48 1074 |  +29.35   29 |  Texas
 180  Jaylen Crocker-Johnson    =  +3.10      272  |   +2.55   74 |   +0.55 1001 |  +13.71  490 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Oziyah Sellers            =  +3.10      332  |   +1.17  573 |   +1.93  123 |  +15.15  407 |  SMU
 182  Antwone Woolfolk          =  +3.10      186  |   +0.93  757 |   +2.17   73 |  +16.79  342 |  Miami (OH)
 183  François Wibaut           =  +3.10      175  |   +1.49  388 |   +1.60  238 |  +17.93  281 |  Penn St.
 184  BJ Davis                  =  +3.09      302  |   +0.96  732 |   +2.13   80 |   +9.98  747 |  Creighton
 185  Elijah Williams           =  +3.09      189  |   +2.31  121 |   +0.78  767 |  +20.38  185 |  Baylor
 186  Rihards Vavers            =  +3.07      305  |   +2.01  187 |   +1.06  525 |   +8.23  863 |  Memphis
 187  Trevan Leonhardt          =  +3.07      189  |   +2.16  151 |   +0.90  650 |  +23.90  104 |  Nebraska
 188  Rylan Griffen             =  +3.07      238  |   +0.34 1299 |   +2.73   28 |  +17.85  285 |  Texas A&M
 189  Brock Harding             =  +3.06      340  |   +2.17  150 |   +0.89  660 |  +14.48  447 |  TCU
 190  Braedan Lue               =  +3.06      155  |   +1.06  640 |   +2.00  106 |  +19.61  211 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Anthony Robinson II       =  +3.05      229  |   +1.94  202 |   +1.12  486 |  +20.39  183 |  Florida St.
 192  Damarius Owens            =  +3.04      149  |   +1.34  471 |   +1.69  196 |  +24.39   88 |  Marquette
 193  Dimp Pernell              =  +3.03      265  |   +1.01  688 |   +2.02  103 |  +22.65  127 |  Texas St.
 194  Brandon Bass Jr.          =  +3.02      167  |   +2.35  109 |   +0.68  855 |  +23.76  107 |  Florida St.
 195  Derek Dixon               =  +3.02      328  |   +1.66  309 |   +1.36  348 |  +14.37  452 |  Arizona
 196  Kur Teng                  =  +3.02      141  |   +2.46   90 |   +0.56  992 |  +23.75  108 |  Michigan St.
 197  Nikola Kusturica          =  +3.02      295  |   +1.74  272 |   +1.27  390 |  +19.79  206 |  UCLA
 198  Brandon Benjamin          =  +3.01      191  |   +0.92  769 |   +2.09   84 |  +21.16  153 |  Boston College
 199  Isaac Garrett             =  +3.01      250  |   +2.08  170 |   +0.92  630 |  +18.54  252 |  High Point
 200  Jamichael Davis           =  +2.99      160  |   +2.45   93 |   +0.55 1007 |  +17.33  314 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Tim Ibukunoluwa           =  +2.99      363  |   +2.43   95 |   +0.56  983 |   +8.41  851 |  Siena
 202  Jayden Leverett           =  +2.99       85  |   +1.16  579 |   +1.83  151 |  +36.81    2 |  Vanderbilt
 203  Rowan Brumbaugh           =  +2.99      213  |   +1.43  422 |   +1.56  246 |  +18.01  279 |  SMU
 204  Tristan Reed              =  +2.99      175  |   +1.78  253 |   +1.21  429 |  +17.43  311 |  Mississippi St.
 205  Preston Edmead            =  +2.99      298  |   +3.37   16 |   -0.38 2123 |  +16.66  344 |  NC State
 206  Tyler Tejada              =  +2.98      248  |   +2.16  152 |   +0.81  730 |  +17.75  295 |  Cincinnati
 207  Gustav Winther            =  +2.97      189  |   +2.10  168 |   +0.87  682 |  +10.52  709 |  Evansville
 208  Joel Foxwell              =  +2.97      335  |   +1.19  562 |   +1.79  159 |  +15.61  385 |  Arizona St.
 209  Mike McNair, Jr.          =  +2.97      247  |   +2.38  104 |   +0.59  962 |  +10.54  702 |  Maryland
 210  Miles Sadler              =  +2.97      244  |   +2.05  176 |   +0.91  638 |  +15.81  371 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Tyshawn Archie            =  +2.96      123  |   +1.30  493 |   +1.66  212 |  +34.50    6 |  Texas A&M
 212  Kyler Theophile           =  +2.96      210  |   +1.72  278 |   +1.24  415 |  +13.74  486 |  Kennesaw St.
 213  Dylan Mingo               =  +2.95      219  |   +1.54  359 |   +1.42  310 |  +17.82  287 |  Baylor
 214  Sananda Fru               =  +2.95      233  |   -0.03 1701 |   +2.99   16 |  +18.58  248 |  Marquette
 215  Zak Smrekar               =  +2.94      302  |   +1.84  233 |   +1.10  501 |  +15.10  410 |  Boston College
 216  Jack Stanton              =  +2.93      230  |   +1.87  225 |   +1.06  528 |   +8.47  849 |  Princeton
 217  Delrecco Gillespie        =  +2.93      246  |   +1.15  586 |   +1.78  162 |  +21.57  148 |  Houston
 218  Gavin Hightower           =  +2.92      209  |   -0.68 2416 |   +3.60    4 |  +16.00  365 |  Providence
 219  Tyler Betsey              =  +2.92      250  |   +2.73   55 |   +0.19 1417 |  +17.04  331 |  BYU
 220  Jakai Newton              =  +2.91      264  |   +0.83  837 |   +2.08   86 |   +7.88  890 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Rodney Brown Jr.          =  +2.91      167  |   +0.89  791 |   +2.02  102 |  +19.67  209 |  Seton Hall
 222  Dillon Battie             =  +2.90      228  |   +2.39  102 |   +0.51 1036 |  +15.09  411 |  Wichita St.
 223  Juan Fernández            =  +2.90      229  |   +1.19  559 |   +1.71  190 |  +16.40  351 |  South Carolina
 224  Markus Burton             =  +2.89      282  |   +2.06  175 |   +0.83  715 |  +22.33  135 |  Indiana
 225  Latrell Davis             =  +2.88      268  |   +2.42   96 |   +0.47 1091 |  +14.11  464 |  San Diego St.
 226  Kimani Hamilton           =  +2.88      250  |   +1.50  377 |   +1.37  343 |  +13.66  492 |  Mississippi St.
 227  Aaron McGee               =  +2.88      244  |   +1.51  372 |   +1.36  347 |  +14.65  439 |  Arkansas St.
 228  Will Hornseth             =  +2.88      230  |   +2.23  134 |   +0.64  890 |  +26.81   54 |  Utah St.
 229  Evan Ipsaro               =  +2.87      210  |   +1.76  265 |   +1.11  492 |  +15.13  408 |  Miami (OH)
 230  Jasper Johnson            =  +2.86      159  |   +1.01  689 |   +1.85  142 |  +15.75  375 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  KJ Lewis                  =  +2.85      275  |   +1.25  523 |   +1.60  240 |  +18.48  254 |  Southern California
 232  Lateef Patrick Jr         =  +2.84      282  |   +3.04   29 |   -0.20 1923 |  +11.85  614 |  Fordham
 233  Malik Presley             =  +2.84      133  |   +1.40  439 |   +1.44  300 |  +24.94   79 |  George Mason
 234  Jason Crowe Jr            =  +2.84      314  |   +1.95  195 |   +0.89  667 |  +19.58  212 |  Missouri
 235  Jeremiah Wilkinson        =  +2.84      194  |   +0.62 1018 |   +2.22   68 |  +21.21  152 |  Arkansas
 236  Kingston Tosi             =  +2.83      234  |   +1.74  276 |   +1.09  505 |  +24.38   89 |  Utah St.
 237  Antwane Daniels           =  +2.83      133  |   +0.56 1076 |   +2.26   65 |  +17.13  325 |  Kennesaw St.
 238  Isaiah Denis              =  +2.82      113  |   +1.45  410 |   +1.38  342 |  +21.31  150 |  North Carolina
 239  Aiden Sherrell            =  +2.81      289  |   +1.84  231 |   +0.97  597 |  +23.49  111 |  Indiana
 240  Josh Hubbard              =  +2.80      324  |   +1.78  255 |   +1.02  555 |  +11.53  638 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Silas Demary Jr.          =  +2.80      268  |   +1.78  257 |   +1.02  556 |  +15.23  403 |  UConn
 242  Mason Williams            =  +2.79      191  |   +2.11  163 |   +0.69  841 |  +14.68  436 |  Kentucky
 243  Kalek House               =  +2.79      219  |   +0.98  705 |   +1.81  153 |  +14.07  472 |  Xavier
 244  Kellen Thames             =  +2.79      229  |   +1.04  660 |   +1.75  180 |  +16.91  339 |  Saint Louis
 245  Dior Johnson              =  +2.79      328  |   +1.91  212 |   +0.88  673 |   +9.82  753 |  UCF
 246  Aidan Mahaney             =  +2.79      184  |   +2.11  162 |   +0.68  853 |  +18.30  265 |  UC Santa Barbara
 247  Kenny Noland              =  +2.78      124  |   +0.98  711 |   +1.81  152 |  +20.09  193 |  Michigan
 248  Latrell Allmond           =  +2.78      138  |   +1.25  524 |   +1.52  259 |  +25.51   68 |  Oklahoma St.
 249  Karson Templin            =  +2.77      208  |   +1.50  381 |   +1.27  387 |  +24.82   83 |  Utah St.
 250  Robert Miller III         =  +2.77      183  |   +1.59  340 |   +1.18  444 |  +25.86   65 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Amadou Seini              =  +2.75      125  |   +0.82  843 |   +1.93  122 |  +23.97  102 |  West Virginia
 252  Isaac Carr                =  +2.74      256  |   +1.26  521 |   +1.48  277 |  +16.13  360 |  Wake Forest
 253  Shaun Arnold              =  +2.74      186  |   +1.07  630 |   +1.66  210 |  +15.02  416 |  Tennessee Tech
 254  Ilias Kamardine           =  +2.73      249  |   +0.10 1566 |   +2.64   31 |  +18.77  236 |  Ole Miss
 255  Gavin Walsh               =  +2.73      282  |   +2.65   61 |   +0.08 1561 |  +11.68  625 |  UNCW
 256  Connor May                =  +2.73      141  |   +0.86  816 |   +1.87  136 |  +10.82  681 |  Yale
 257  Chauncey Wiggins          =  +2.72      113  |   +1.82  239 |   +0.90  657 |  +16.27  357 |  Gonzaga
 258  Martin Carrere            =  +2.70      107  |   +1.54  357 |   +1.16  464 |  +31.46   14 |  Virginia
 259  Taj DeGourville           =  +2.69      171  |   +1.37  452 |   +1.32  368 |  +20.79  168 |  Nebraska
 260  Isaiah West               =  +2.69      208  |   +0.29 1346 |   +2.40   51 |   +9.59  769 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Nikos Chitikoudis         =  +2.69      163  |   +0.59 1039 |   +2.09   83 |  +17.67  298 |  Xavier
 262  Eduardo Klafke            =  +2.69      301  |   +2.78   43 |   -0.09 1784 |  +13.98  476 |  Butler
 263  Luigi Suigo               =  +2.68      228  |   +0.85  822 |   +1.83  150 |  +11.94  603 |  Villanova
 264  George Kimble III         =  +2.68      165  |   +1.51  371 |   +1.16  461 |  +18.56  250 |  Auburn
 265  Anthony Felesi            =  +2.66      268  |   +0.29 1338 |   +2.36   55 |  +17.75  294 |  Oklahoma St.
 266  Christian Bliss           =  +2.65      210  |   +0.55 1081 |   +2.10   81 |  +14.63  441 |  Stanford
 267  Matas Deniusas            =  +2.65      216  |   +1.73  277 |   +0.92  635 |  +19.80  205 |  Rhode Island
 268  Chance Gladden            =  +2.65      243  |   +3.54   12 |   -0.90 2633 |  +14.45  449 |  San Diego St.
 269  Taylen Kinney             =  +2.64      263  |   +1.46  401 |   +1.18  448 |  +18.45  256 |  Kansas
 270  Tomislav Buljan           =  +2.64      207  |   +2.03  181 |   +0.61  934 |  +12.05  595 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Nick Janowski             =  +2.62      308  |   +1.35  464 |   +1.27  393 |  +14.94  419 |  Davidson
 272  Kamai Samuels             =  +2.62      220  |   +2.01  186 |   +0.61  931 |  +13.96  477 |  Tennessee Tech
 273  Alex Samodurov            =  +2.62      109  |   +1.14  589 |   +1.48  282 |  +21.70  146 |  North Carolina
 274  John Blackwell            =  +2.62      284  |   +0.64  985 |   +1.97  113 |  +15.08  413 |  Duke
 275  Arden Conyers             =  +2.61      163  |   +1.43  425 |   +1.19  442 |  +17.76  293 |  Charlotte
 276  Wes Enis                  =  +2.61      326  |   +2.16  153 |   +0.45 1113 |   +8.62  842 |  Creighton
 277  Leon Bond III             =  +2.61      117  |   +0.84  832 |   +1.77  169 |  +24.03  100 |  Iowa St.
 278  Sebastian Wilkins         =  +2.60      174  |   +0.93  754 |   +1.67  204 |  +18.19  271 |  Duke
 279  Christian Gurdak          =  +2.59      198  |   +2.14  156 |   +0.45 1107 |  +12.74  546 |  Rutgers
 280  Ismaila Diagne            =  +2.59      205  |   +1.39  446 |   +1.21  428 |  +10.91  678 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Benjamin Ahmed            =  +2.59      122  |   +0.98  708 |   +1.61  234 |  +27.27   47 |  Oklahoma St.
 282  Elias Rapieque            =  +2.59      133  |   +0.13 1509 |   +2.46   40 |  +12.54  563 |  Loyola Chicago
 283  Keitenn Bristow           =  +2.59      147  |   +1.18  570 |   +1.41  313 |  +16.94  337 |  Alabama
 284  Chris Tadjo               =  +2.59      195  |   +0.71  929 |   +1.87  135 |  +15.38  397 |  Santa Clara
 285  Cole Franklin             =  +2.58      208  |   +1.30  498 |   +1.28  384 |  +10.99  669 |  North Texas
 286  Benjamin Bill             =  +2.58      240  |   +1.77  263 |   +0.81  732 |  +15.81  372 |  St. Bonaventure
 287  Kristian Payne            =  +2.57      123  |   +0.85  827 |   +1.73  184 |  +14.31  456 |  CSU Bakersfield
 288  Jacobe Coleman            =  +2.57      219  |   +0.92  760 |   +1.65  218 |   +0.86 1489 |  Sam Houston
 289  Trent Perry               =  +2.57      275  |   +0.15 1485 |   +2.42   46 |  +20.89  165 |  UCLA
 290  Christian Collins         =  +2.57      162  |   +1.22  538 |   +1.35  357 |  +20.56  176 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Carmelo Pacheco           =  +2.56      198  |   +2.95   34 |   -0.39 2140 |  +12.08  592 |  UCF
 292  Armoni Zeigler            =  +2.56      313  |   +0.93  758 |   +1.63  224 |  +13.67  491 |  Boston College
 293  Riley Allenspach          =  +2.56      121  |   +2.49   86 |   +0.07 1577 |  +23.89  105 |  Cincinnati
 294  Jackson McAndrew          =  +2.55      193  |   +2.62   66 |   -0.07 1761 |  +13.33  508 |  Creighton
 295  Kahmare Holmes            =  +2.54      167  |   +1.82  240 |   +0.72  807 |  +22.41  134 |  DePaul
 296  Jahari Long               =  +2.54      256  |   +0.74  908 |   +1.80  154 |  +14.07  473 |  Wichita St.
 297  Jayden Reid               =  +2.54      347  |   +1.50  380 |   +1.04  544 |   +6.23 1009 |  Memphis
 298  Fredrick King             =  +2.53      128  |   +1.93  205 |   +0.61  933 |  +14.91  420 |  Creighton
 299  Damari Wheeler-Thomas     =  +2.53      300  |   +2.10  167 |   +0.43 1129 |  +11.11  657 |  Boise St.
 300  Rubén Prey                =  +2.53      290  |   +1.01  687 |   +1.52  262 |  +19.06  225 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Blake Harper              =  +2.52      266  |   +1.92  207 |   +0.60  937 |  +11.68  627 |  VCU
 302  Semaj Stampley            =  +2.52      176  |   +2.96   33 |   -0.44 2190 |  +13.96  478 |  South Dakota St.
 303  Kolby King                =  +2.52      160  |   +1.70  287 |   +0.82  725 |  +17.87  284 |  Auburn
 304  Adam Olsen                =  +2.51      209  |   +1.25  526 |   +1.26  401 |  +16.07  363 |  Auburn
 305  Jake Wilkins              =  +2.49      216  |   +1.82  237 |   +0.67  858 |  +10.26  728 |  California
 306  Paul McNeil, Jr.          =  +2.49      316  |   +2.17  148 |   +0.32 1256 |  +14.73  426 |  NC State
 307  Jordan Pope               =  +2.49      272  |   +1.67  299 |   +0.82  722 |  +17.77  292 |  Texas A&M
 308  Daniel Culberson          =  +2.49      113  |   +1.29  503 |   +1.20  434 |  +14.23  460 |  CSUN
 309  Landen Joseph             =  +2.49      238  |   +1.05  655 |   +1.44  299 |  +10.50  712 |  Dayton
 310  Caden Hinker              =  +2.49      196  |   +2.53   80 |   -0.04 1722 |  +17.73  296 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  London Jemison            =  +2.48      158  |   +2.55   76 |   -0.07 1756 |  +17.28  318 |  Alabama
 312  Marcus Scurry             =  +2.48      165  |   +2.17  149 |   +0.31 1275 |  +11.79  618 |  SFA
 313  Mantas Juzenas            =  +2.48      352  |   +2.32  118 |   +0.16 1463 |  +10.51  710 |  Saint Mary's (CA)
 314  Torey Alston              =  +2.47      216  |   +3.31   23 |   -0.83 2584 |  +14.65  440 |  VCU
 315  Jordan Ross               =  +2.47      235  |   +1.70  285 |   +0.77  775 |   +9.41  786 |  California
 316  Eemeli Yalaho             =  +2.47      157  |   +2.27  129 |   +0.19 1419 |  +19.77  207 |  NC State
 317  Jared Turner              =  +2.46      223  |   +1.66  308 |   +0.81  739 |  +11.62  630 |  Old Dominion
 318  Myles Colvin              =  +2.45      184  |   +1.36  460 |   +1.09  508 |  +18.20  270 |  Cincinnati
 319  Kamrin Oriol              =  +2.45      140  |   +1.64  322 |   +0.81  740 |  +17.10  329 |  Akron
 320  DeWayne Brown II          =  +2.45      274  |   +0.36 1267 |   +2.09   85 |  +11.41  645 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Nick Dorn                 =  +2.45      209  |   +1.17  574 |   +1.28  386 |  +23.84  106 |  Miami (FL)
 322  Garrett Sundra            =  +2.45      232  |   +1.64  320 |   +0.80  746 |  +10.54  703 |  James Madison
 323  Dylan Grant               =  +2.44      192  |   +0.74  904 |   +1.70  194 |  +15.27  401 |  Charlotte
 324  Tom Koppens               =  +2.44      209  |   +2.21  141 |   +0.23 1368 |   +8.72  836 |  CSU Bakersfield
 325  Garwey Dual               =  +2.43      156  |   +1.64  325 |   +0.80  751 |  +11.88  610 |  Syracuse
 326  Joe Sterling              =  +2.43      137  |   +1.61  334 |   +0.81  729 |  +28.39   33 |  Texas
 327  Trey Parker               =  +2.43      209  |   +0.48 1139 |   +1.95  118 |  +15.28  400 |  Seton Hall
 328  Gabriel Pozzato           =  +2.42      173  |   +1.83  235 |   +0.59  961 |  +18.06  276 |  Xavier
 329  Renars Sondors            =  +2.41      138  |   +2.34  110 |   +0.07 1575 |  +19.93  200 |  Wyoming
 330  Jacob Patrick             =  +2.41       97  |   +1.50  383 |   +0.91  643 |  +24.47   87 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Parker Gerrits            =  +2.41      229  |   +1.33  477 |   +1.08  518 |  +17.03  332 |  Wyoming
 332  Jonah Hinton              =  +2.40      266  |   +1.72  279 |   +0.68  842 |  +17.30  316 |  Rhode Island
 333  DeShawn Harris-Smith      =  +2.40      262  |   +1.11  612 |   +1.29  379 |   +6.88  955 |  Delaware
 334  Chris Johnson             =  +2.40      240  |   +1.89  219 |   +0.50 1049 |  +19.29  219 |  Oregon St.
 335  Jalen Reece               =  +2.40      147  |   +1.09  624 |   +1.31  372 |  +25.34   70 |  Texas A&M
 336  Xaivian Lee               =  +2.39      203  |   +0.04 1626 |   +2.36   57 |  +12.20  586 |  Gonzaga
 337  Darrion Williams          =  +2.38      225  |   +1.45  408 |   +0.93  622 |  +18.68  241 |  Texas Tech
 338  Vangelis Zougris          =  +2.38      280  |   +2.55   75 |   -0.17 1881 |  +11.65  628 |  Saint Mary's (CA)
 339  Roko Prkačin              =  +2.36      246  |   +1.67  297 |   +0.69  835 |  +12.58  559 |  Penn St.
 340  Ryan Moesch               =  +2.36      249  |   +1.27  514 |   +1.10  504 |  +12.55  562 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Divine Ugochukwu          =  +2.36      211  |   +0.58 1060 |   +1.78  161 |  +22.84  121 |  LSU
 342  Andrija Grbovic           =  +2.35      133  |   +0.94  738 |   +1.41  315 |  +21.10  156 |  Oklahoma St.
 343  Tyler Bike                =  +2.35      312  |   +0.25 1384 |   +2.10   82 |   +6.03 1028 |  New Hampshire
 344  Keyshuan Tillery          =  +2.34      323  |   +1.94  200 |   +0.40 1166 |   +9.56  772 |  Charlotte
 345  Kyan Evans                =  +2.34      299  |   +1.48  399 |   +0.87  689 |  +11.54  637 |  Minnesota
 346  Ben Roseborough           =  +2.34      242  |   +1.95  197 |   +0.39 1176 |  +10.52  707 |  Towson
 347  Seydou Traore             =  +2.34      162  |   +0.72  926 |   +1.62  232 |  +16.92  338 |  West Virginia
 348  Davion Thompson           =  +2.33      268  |   +2.13  158 |   +0.20 1411 |  +14.48  446 |  Arkansas
 349  Mackenzie Mgbako          =  +2.33      277  |   +0.53 1101 |   +1.80  157 |  +17.77  291 |  Texas A&M
 350  Styles Phipps             =  +2.32      226  |   +0.62 1010 |   +1.70  193 |  +14.16  462 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Alvaro Folgueiras         =  +2.32      256  |   +2.08  171 |   +0.24 1361 |   +9.44  784 |  Louisville
 352  Baraka Okojie             =  +2.31      270  |   +0.48 1136 |   +1.83  149 |  +16.47  350 |  George Mason
 353  Josiah Lake II            =  +2.31      302  |   +1.65  317 |   +0.66  872 |  +17.45  306 |  Oregon St.
 354  Ege Demir                 =  +2.31      150  |   +1.30  495 |   +1.01  567 |  +13.73  487 |  Duquesne
 355  Gavin Sykes               =  +2.31      234  |   +0.88  802 |   +1.42  307 |  +14.35  454 |  TCU
 356  Ousmane Ndiaye            =  +2.30      162  |   +1.81  246 |   +0.50 1057 |  +13.28  513 |  Kentucky
 357  Aziz Olajuwon             =  +2.30      253  |   +1.66  304 |   +0.64  887 |  +10.93  676 |  Stanford
 358  Lovro Urbiha              =  +2.30      224  |   +1.32  486 |   +0.98  589 |  +20.85  166 |  George Washington
 359  Franck Kepnang            =  +2.30       91  |   -0.11 1798 |   +2.40   52 |  +19.47  215 |  Kentucky
 360  Elijah Crawford           =  +2.29      295  |   +1.49  385 |   +0.80  750 |  +10.41  719 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jalen Cox                 =  +2.29      137  |   +0.42 1198 |   +1.87  137 |  +24.27   93 |  Southern California
 362  Mason Bendinger           =  +2.29      142  |   +1.95  196 |   +0.34 1227 |  +13.56  498 |  Western Mich.
 363  Jaylon Dean-Vines         =  +2.29      138  |   +1.37  456 |   +0.92  631 |  +12.31  579 |  McNeese
 364  Kam Williams              =  +2.29      129  |   +0.40 1229 |   +1.89  129 |  +13.09  523 |  Kentucky
 365  Blake Ellwein             =  +2.29       85  |   +0.86  813 |   +1.43  305 |  +21.95  141 |  South Dakota St.
 366  Felix Kossaras            =  +2.29      190  |   +0.36 1264 |   +1.93  125 |  +24.91   81 |  George Washington
 367  Kash Polk                 =  +2.29      166  |   +0.84  835 |   +1.45  296 |   +7.00  946 |  Jacksonville St.
 368  Domen Petrovic            =  +2.27       74  |   +0.40 1224 |   +1.88  134 |  +25.49   69 |  Florida
 369  Abass Bodija              =  +2.27      239  |   +0.36 1268 |   +1.91  127 |  +10.67  689 |  Fordham
 370  Xavion Staton             =  +2.27      246  |   +2.07  173 |   +0.20 1410 |  +19.08  224 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Zayden High               =  +2.27      235  |   +0.86  815 |   +1.41  316 |  +16.09  362 |  South Fla.
 372  Dillan Shaw               =  +2.27      341  |   +1.36  462 |   +0.91  646 |  +14.08  470 |  Arizona St.
 373  RJ Smith                  =  +2.25      164  |   +0.38 1244 |   +1.87  138 |  +17.63  300 |  UC Santa Barbara
 374  Trent Lincoln             =  +2.25      140  |   +0.50 1124 |   +1.75  178 |  +23.15  117 |  TCU
 375  Elijah Fisher             =  +2.24      266  |   +1.22  541 |   +1.03  552 |  +12.61  554 |  Seton Hall
 376  Zymicah Wilkins           =  +2.23      146  |   +2.99   31 |   -0.76 2509 |  +20.54  178 |  NC State
 377  Isaia Howard              =  +2.23      189  |   +1.63  330 |   +0.60  938 |  +16.61  346 |  Iowa
 378  Jason Schofield           =  +2.23      171  |   +1.55  354 |   +0.68  852 |  +11.01  668 |  Loyola Chicago
 379  Josh Scovens              =  +2.23      315  |   +1.22  539 |   +1.01  563 |  +14.09  465 |  Davidson
 380  Lachlan Crate             =  +2.23      203  |   +0.57 1066 |   +1.66  216 |  +20.66  174 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Kayden Mingo              =  +2.22      257  |   +1.58  342 |   +0.64  894 |  +12.61  556 |  Baylor
 382  RJ Keene                  =  +2.22       91  |   +1.34  474 |   +0.88  675 |  +24.13   96 |  NC State
 383  Braden East               =  +2.22      125  |   +1.05  650 |   +1.17  454 |  +27.18   50 |  Houston
 384  Brooks Bahr               =  +2.21      136  |   +1.15  585 |   +1.06  529 |  +19.11  222 |  BYU
 385  Donovan Atwell            =  +2.21      224  |   +0.06 1602 |   +2.15   78 |  +17.49  304 |  Texas Tech
 386  Brett Decker Jr.          =  +2.21      210  |   +1.90  217 |   +0.31 1273 |  +17.67  297 |  Baylor
 387  Brayden Gross             =  +2.21      187  |   +2.50   84 |   -0.30 2031 |   +7.93  884 |  NIU
 388  Jahnathan Lamothe         =  +2.20      220  |   +0.74  907 |   +1.46  290 |  +10.76  684 |  UNCW
 389  Drew Fielder              =  +2.19      215  |   +2.18  145 |   +0.00 1650 |   +8.22  864 |  Alabama
 390  Sebastian Rancik          =  +2.18      305  |   +2.53   78 |   -0.35 2097 |  +16.86  341 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jaden Henley              =  +2.18      285  |   +0.02 1650 |   +2.16   77 |  +13.18  521 |  Grand Canyon
 392  Christian Brown           =  +2.17       80  |   +1.17  571 |   +1.00  571 |  +30.88   19 |  Ole Miss
 393  Cam Hutson                =  +2.17      169  |   +1.87  223 |   +0.30 1284 |  +18.64  246 |  Saint Louis
 394  Kaspar Sepp               =  +2.17      220  |   +1.32  485 |   +0.85  705 |   +8.88  826 |  Cornell
 395  Aleksas Bieliauskas       =  +2.17      217  |   +0.41 1217 |   +1.76  173 |  +14.70  431 |  South Carolina
 396  Josiah Moseley            =  +2.17      145  |   -0.44 2190 |   +2.61   33 |  +25.18   73 |  Texas Tech
 397  Bryson Tiller             =  +2.17      272  |   +1.07  636 |   +1.10  500 |  +18.37  260 |  Missouri
 398  Isaac Williams            =  +2.17      209  |   +0.69  950 |   +1.48  280 |  +16.26  359 |  Baylor
 399  Jalen Haynes              =  +2.16      263  |   +1.48  395 |   +0.68  847 |   +7.40  923 |  Southern Ill.
 400  Jordan Frison             =  +2.16      231  |   +1.90  216 |   +0.26 1325 |  +13.28  514 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Logan Carey               =  +2.16      167  |   +1.14  587 |   +1.01  564 |  +12.32  577 |  Saint Joseph's
 402  CJ Worsham                =  +2.15      157  |   +1.65  318 |   +0.50 1050 |   +6.11 1019 |  A&M-Corpus Christi
 403  Tru Washington            =  +2.15      290  |   +0.90  788 |   +1.25  406 |  +10.49  714 |  Xavier
 404  Dorian Grosber            =  +2.15      358  |   +1.50  382 |   +0.65  880 |   +2.68 1325 |  Northeastern
 405  Mading Kuany              =  +2.14       97  |   +0.74  905 |   +1.40  320 |  +18.69  240 |  Georgia
 406  Jalen Stokes              =  +2.14      262  |   +0.98  713 |   +1.16  462 |   +7.70  904 |  UC Davis
 407  Emmanuel Manyuon          =  +2.14      280  |   +0.11 1539 |   +2.03  100 |   +9.43  785 |  Marshall
 408  Noah Taitz                =  +2.14      153  |   +0.78  862 |   +1.35  354 |   +3.15 1289 |  Lindenwood
 409  Braden Hausen             =  +2.13      255  |   +0.60 1032 |   +1.53  256 |  +15.29  399 |  High Point
 410  Khaden Bennett            =  +2.13      260  |   +1.51  374 |   +0.63  906 |  +15.48  392 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Arminas Vilkas            =  +2.13      195  |   +1.51  376 |   +0.63  903 |   +8.80  829 |  UT Martin
 412  Marcus Millender          =  +2.13      280  |   +1.81  244 |   +0.32 1263 |   +9.10  808 |  Georgia
 413  Gallagher Placide         =  +2.12      225  |   +0.92  771 |   +1.20  430 |  +17.38  313 |  Wake Forest
 414  Leonardo Marangon         =  +2.12      165  |   +0.52 1105 |   +1.60  242 |  +13.09  524 |  Providence
 415  Shon Abaev                =  +2.11      191  |   +0.92  763 |   +1.19  437 |  +21.90  142 |  Florida St.
 416  Marcus Spears Jr.         =  +2.11      222  |   +0.64  986 |   +1.47  284 |  +22.79  124 |  Texas
 417  Quel'Ron House            =  +2.11      210  |   +1.39  442 |   +0.72  808 |  +17.39  312 |  Texas St.
 418  Layne Taylor              =  +2.11      345  |   +1.11  615 |   +1.00  569 |   +7.86  892 |  Arkansas St.
 419  Tyler Johnson             =  +2.11      206  |   +0.50 1128 |   +1.61  235 |  +13.62  493 |  Virginia Tech
 420  Eric Dibami               =  +2.10      142  |   +1.04  661 |   +1.06  527 |  +18.15  273 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Yanis Bamba               =  +2.10      161  |   -0.34 2084 |   +2.44   42 |   +3.13 1291 |  Maine
 422  Bol Agu                   =  +2.10      206  |   +0.95  736 |   +1.15  466 |   +2.69 1323 |  FDU
 423  Tahj Staveskie            =  +2.10      214  |   +0.29 1340 |   +1.80  155 |  +11.74  623 |  Akron
 424  Jason Jakstys             =  +2.10       79  |   +1.56  352 |   +0.54 1016 |  +36.30    3 |  Illinois
 425  Aleksa Milenkovic         =  +2.10       94  |   +1.12  604 |   +0.98  585 |  +11.99  599 |  California Baptist
 426  Zacch Wiggins             =  +2.10      276  |   +1.05  653 |   +1.05  538 |   +9.01  817 |  Old Dominion
 427  Jacolb Fredson-Cole       =  +2.09      273  |   +2.10  169 |   -0.00 1666 |   +7.58  909 |  Georgia St.
 428  Gavin Placide             =  +2.09      326  |   +0.97  721 |   +1.12  483 |  +14.08  466 |  Wake Forest
 429  Ian Jackson               =  +2.09      291  |   +0.97  722 |   +1.13  482 |  +18.63  247 |  St. John's (NY)
 430  Andrea Holden             =  +2.08      240  |   +1.10  617 |   +0.98  580 |  +12.70  548 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Jakub Nečas               =  +2.08      219  |   +1.20  551 |   +0.88  679 |  +16.87  340 |  South Carolina
 432  Decarl Payne              =  +2.08       89  |   +0.98  707 |   +1.10  503 |  +19.81  203 |  ETSU
 433  Bryson Howard             =  +2.07       78  |   +0.59 1044 |   +1.48  279 |  +24.71   84 |  Duke
 434  Ari Fulton                =  +2.07      246  |   +0.89  797 |   +1.18  447 |  +14.46  448 |  St. Bonaventure
 435  Zaide Lowery              =  +2.06      165  |   -0.18 1891 |   +2.24   67 |  +12.39  572 |  Dayton
 436  Jake Ensminger            =  +2.06      316  |   +0.59 1045 |   +1.47  285 |   +9.21  802 |  Santa Clara
 437  Christian Hammond         =  +2.05      234  |   +2.14  154 |   -0.09 1785 |  +15.87  368 |  NC State
 438  Maper Maker               =  +2.04       94  |   +2.27  130 |   -0.22 1950 |  +24.34   91 |  Arkansas
 439  Dominic Eason             =  +2.04      146  |   +1.29  505 |   +0.75  783 |  +17.43  309 |  Lamar University
 440  Derwin Hodge              =  +2.03      136  |   +0.89  796 |   +1.14  477 |   +7.20  935 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jacob Lanier              =  +2.03      101  |   +1.07  632 |   +0.96  604 |  +27.51   41 |  Nebraska
 442  Jake Fiegen               =  +2.02      318  |   +0.24 1397 |   +1.78  163 |   +9.81  754 |  Villanova
 443  Nate Pickens              =  +2.02      146  |   +0.77  880 |   +1.25  407 |  +18.46  255 |  BYU
 444  Peyton Law                =  +2.01      195  |   +0.53 1102 |   +1.48  276 |   +9.24  797 |  South Alabama
 445  Jackson Fields            =  +2.00      260  |   +1.74  274 |   +0.26 1328 |   +9.69  762 |  Georgia Tech
 446  Austin Rapp               =  +2.00      210  |   +1.45  405 |   +0.55 1006 |  +10.21  733 |  Wisconsin
 447  Trey Green                =  +2.00      288  |   +2.10  165 |   -0.10 1796 |  +10.75  685 |  Saint Louis
 448  Zvonimir Ivisic           =  +2.00      115  |   +0.36 1271 |   +1.64  219 |  +27.26   48 |  Illinois
 449  David Douglas Jr.         =  +2.00      281  |   +2.46   92 |   -0.46 2214 |   +6.66  972 |  NIU
 450  Sam Hughes                =  +2.00      307  |   +0.78  865 |   +1.21  427 |   +3.95 1207 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Dez White                 =  +1.99      142  |   +1.40  438 |   +0.59  952 |   +7.98  879 |  Temple
 452  Isaiah Brown              =  +1.99      121  |   +1.33  484 |   +0.67  867 |  +17.02  334 |  Florida
 453  Alex Lloyd                =  +1.98       95  |   +1.48  397 |   +0.51 1046 |  +25.12   75 |  Florida
 454  Tristan Beckford          =  +1.98      235  |   +1.65  314 |   +0.33 1244 |   +7.50  918 |  Bowling Green
 455  Jean Aranguren            =  +1.98      216  |   +1.06  642 |   +0.91  641 |  +20.77  169 |  George Washington
 456  Caleb Williams            =  +1.97      161  |   +1.71  282 |   +0.26 1327 |  +15.08  414 |  Auburn
 457  Will Heimbrodt            =  +1.97      302  |   +0.17 1467 |   +1.80  156 |  +13.36  507 |  Seattle U
 458  Darin Smith, Jr.          =  +1.97      143  |   +2.14  155 |   -0.17 1885 |  +15.67  379 |  Rutgers
 459  Zach Philipkoski          =  +1.97      253  |   +1.42  427 |   +0.55 1003 |  +14.29  458 |  St. Bonaventure
 460  Tate Sage                 =  +1.97      162  |   +1.02  678 |   +0.94  612 |  +18.99  229 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Mekhi Wallace             =  +1.97       85  |   +1.06  639 |   +0.90  652 |   +6.51  980 |  A&M-Corpus Christi
 462  ROBBIE.AVILA              =  +1.97      109  |   +1.65  316 |   +0.32 1265 |  +13.90  481 |  TCU
 463  Jaxon Kohler              =  +1.96      210  |   +2.21  140 |   -0.24 1979 |  +16.30  356 |  BYU
 464  KJ Cochran                =  +1.96       72  |   +1.45  413 |   +0.52 1030 |  +19.83  202 |  Santa Clara
 465  Imanuel Zorgvol           =  +1.96      172  |   +0.54 1090 |   +1.42  308 |   +2.60 1331 |  Hofstra
 466  Christian Jeffrey         =  +1.96      165  |   -0.06 1743 |   +2.02  101 |  +10.47  715 |  Loyola Chicago
 467  Azavier Robinson          =  +1.96      177  |   +2.39  103 |   -0.43 2173 |  +21.84  143 |  UCLA
 468  Martin Kalu               =  +1.96      206  |   +1.30  496 |   +0.66  870 |   +6.28 1001 |  Col. of Charleston
 469  Brenen Lorient            =  +1.96      214  |   +1.70  286 |   +0.26 1333 |  +14.53  444 |  West Virginia
 470  Barrington Hargress       =  +1.96      290  |   +0.94  739 |   +1.02  560 |   +7.20  934 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Talis Soulhac             =  +1.96      234  |   +0.09 1572 |   +1.86  139 |  +18.58  249 |  Murray St.
 472  Juslin Bodo Bodo          =  +1.95      135  |   +1.33  478 |   +0.62  913 |  +19.95  198 |  Baylor
 473  Legend Smiley             =  +1.95      261  |   +2.53   79 |   -0.58 2346 |  +17.87  283 |  Oregon St.
 474  Eric Mahaffey             =  +1.95      166  |   +0.67  961 |   +1.28  383 |  +15.79  373 |  Cincinnati
 475  Roman Siulepa             =  +1.95      138  |   +0.26 1372 |   +1.69  198 |  +21.45  149 |  Ole Miss
 476  Jayden Jones              =  +1.95      169  |   -0.03 1698 |   +1.98  111 |   +2.15 1380 |  Tennessee St.
 477  Sekou Konneh              =  +1.95      189  |   +1.87  224 |   +0.08 1562 |  +12.13  589 |  San Diego
 478  Rikus Schulte             =  +1.94      160  |   +1.18  567 |   +0.76  778 |  +14.08  468 |  Fordham
 479  Caleb Sanders             =  +1.94      288  |   +2.30  126 |   -0.36 2103 |   +8.09  873 |  Tennessee Tech
 480  Darius Bivins             =  +1.92      262  |   +1.26  519 |   +0.67  866 |  +10.71  687 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Bobby Durkin              =  +1.92      251  |   +1.06  644 |   +0.87  691 |  +12.04  597 |  Minnesota
 482  Rueben Chinyelu           =  +1.92      234  |   +2.48   87 |   -0.56 2313 |  +12.91  532 |  Florida
 483  Nordin Kapic              =  +1.92      250  |   +1.03  674 |   +0.89  666 |   +3.67 1232 |  Campbell
 484  Gavin Ward                =  +1.91      209  |   +1.29  502 |   +0.62  916 |   +4.91 1119 |  William & Mary
 485  Avantae Parker            =  +1.91      253  |   +1.03  675 |   +0.88  672 |   +1.71 1425 |  Queens (NC)
 486  Austin Maurer             =  +1.91      251  |   -0.61 2354 |   +2.52   37 |   +9.21  801 |  Stanford
 487  Kalu Anya                 =  +1.91      137  |   +0.32 1316 |   +1.58  243 |  +20.68  172 |  Virginia
 488  Miles Byrd                =  +1.90      320  |   +0.15 1482 |   +1.75  177 |   +9.00  818 |  Providence
 489  Tylik Weeks               =  +1.90      306  |   +0.89  794 |   +1.01  565 |   +5.76 1051 |  Memphis
 490  Preston Squire            =  +1.90      225  |   +0.30 1331 |   +1.60  241 |   +7.79  899 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  C.J. Cox                  =  +1.89      282  |   +2.31  120 |   -0.42 2162 |   +6.76  965 |  Purdue
 492  Justin Neely              =  +1.89      167  |   +2.56   73 |   -0.67 2436 |  +10.67  688 |  Colorado
 493  Miles Heide               =  +1.89      156  |   +0.43 1194 |   +1.47  288 |  +14.43  450 |  Virginia Tech
 494  Koree Cotton              =  +1.89      245  |   +0.26 1373 |   +1.63  225 |  +15.67  380 |  DePaul
 495  Max Weisbrod              =  +1.89      303  |   +3.75    6 |   -1.86 3166 |   +5.82 1045 |  NIU
 496  Magoon Gwath              =  +1.88      186  |   -0.08 1776 |   +1.96  114 |  +17.59  303 |  DePaul
 497  Teodor Simic              =  +1.88      140  |   +0.76  888 |   +1.12  484 |   +9.51  779 |  UT Arlington
 498  Reed Bailey               =  +1.87      123  |   +0.34 1290 |   +1.53  253 |  +22.52  132 |  St. John's (NY)
 499  Braden Pierce             =  +1.87      177  |   +0.48 1137 |   +1.39  334 |   +9.08  810 |  Col. of Charleston
 500  Ilija Milijasevic         =  +1.87      252  |   +1.25  522 |   +0.61  920 |  +11.59  632 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Junior County             =  +1.87      150  |   +1.44  415 |   +0.43 1128 |  +15.72  377 |  UConn
 502  Justin Pippen             =  +1.87      278  |   +1.91  210 |   -0.04 1720 |   +9.59  770 |  Ohio St.
 503  Aaron Bradshaw            =  +1.86      167  |   +0.45 1164 |   +1.41  314 |   +3.11 1295 |  Tennessee St.
 504  Cameron Williams          =  +1.86       79  |   +0.55 1084 |   +1.31  370 |  +26.69   56 |  Duke
 505  Billy Richmond III        =  +1.86      313  |   +1.37  455 |   +0.49 1061 |  +11.94  602 |  Arkansas
 506  Amani Hansberry           =  +1.86      266  |   +2.36  106 |   -0.50 2267 |  +11.23  650 |  Virginia Tech
 507  Ryan Zan                  =  +1.86      293  |   +0.11 1553 |   +1.75  175 |   +5.83 1042 |  New Hampshire
 508  ZZ Clark                  =  +1.86      179  |   +1.08  626 |   +0.77  768 |   +6.37  989 |  William & Mary
 509  Jarin Stevenson           =  +1.85      231  |   +0.60 1034 |   +1.25  405 |   +8.80  831 |  North Carolina
 510  Fred Payne                =  +1.85      248  |   +2.83   39 |   -0.98 2710 |   +5.72 1055 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Chris Davis Jr            =  +1.85      280  |   +1.63  329 |   +0.22 1385 |  +12.07  594 |  South Fla.
 512  Jaden Bailes              =  +1.85      172  |   +0.80  858 |   +1.05  536 |  +15.38  396 |  Seattle U
 513  Mike Nwoko                =  +1.84      228  |   +0.58 1061 |   +1.27  394 |  +11.75  621 |  Xavier
 514  PJ Haggerty               =  +1.84      291  |   +0.19 1450 |   +1.66  215 |  +13.04  527 |  Texas A&M
 515  Ade Popoola               =  +1.84      244  |   +0.94  745 |   +0.90  653 |  +14.08  469 |  DePaul
 516  Owen Foxwell              =  +1.84      292  |   +0.90  781 |   +0.94  617 |   +7.52  915 |  Wisconsin
 517  Curtis Givens III         =  +1.84      103  |   +0.54 1095 |   +1.30  376 |  +18.13  275 |  Ohio St.
 518  Drew Cooper               =  +1.84      123  |   +1.37  453 |   +0.46 1095 |   +1.46 1448 |  Southeast Mo. St.
 519  Terry Copeland Jr.        =  +1.83      133  |   +0.16 1476 |   +1.67  201 |  +17.23  321 |  Seton Hall
 520  Sayerr Senghore           =  +1.83       72  |   +1.42  432 |   +0.42 1146 |  +14.68  435 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Connor Igoe               =  +1.83      293  |   -0.24 1958 |   +2.06   91 |   +7.50  917 |  Columbia
 522  Jax Kerr                  =  +1.83      150  |   +1.65  313 |   +0.18 1441 |  +18.39  258 |  Saint Louis
 523  Jaxon Prunty              =  +1.82      108  |   +1.23  534 |   +0.59  953 |   +8.61  843 |  Western Caro.
 524  Thomas Bassong            =  +1.82      210  |   +0.72  925 |   +1.10  496 |  +12.39  573 |  Mississippi St.
 525  Trey McKenney             =  +1.82      326  |   +2.50   85 |   -0.68 2445 |   +7.63  907 |  Michigan
 526  Jaden Toombs              =  +1.82      272  |   +1.56  351 |   +0.26 1334 |  +14.83  423 |  SMU
 527  Tajh Ariza                =  +1.82      149  |   +0.67  958 |   +1.15  471 |   +7.13  940 |  Oregon
 528  Brayden Fagbemi           =  +1.82       97  |   +0.24 1401 |   +1.58  244 |  +16.54  348 |  UC Davis
 529  DANIEL.JAMES              =  +1.82      112  |   +0.62 1019 |   +1.20  432 |  +11.11  656 |  Central Conn. St.
 530  Chris Howell              =  +1.82      161  |   +1.33  483 |   +0.49 1064 |  +13.72  488 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  CJ Shaw                   =  +1.82      185  |   +0.65  981 |   +1.17  457 |  +15.72  376 |  UC Santa Barbara
 532  Fawaz "Tacko" Ifaola      =  +1.81      159  |   +1.93  206 |   -0.11 1806 |  +10.60  695 |  Fla. Atlantic
 533  KJ Younger                =  +1.81      165  |   +0.42 1207 |   +1.39  328 |  +18.13  274 |  Texas St.
 534  Dominick Stewart          =  +1.81      292  |   +1.00  693 |   +0.81  741 |   +6.34  993 |  Richmond
 535  Jace Whiting              =  +1.81      218  |   +1.45  409 |   +0.36 1209 |  +10.36  724 |  UTEP
 536  Ofri Naveh                =  +1.80      253  |   +0.93  753 |   +0.87  681 |   +3.70 1229 |  Middle Tenn.
 537  Rakim Chaney              =  +1.80      276  |   +0.88  807 |   +0.93  629 |   +4.45 1165 |  Valparaiso
 538  Jahmere Tripp             =  +1.80      196  |   +1.64  321 |   +0.16 1466 |  +17.80  289 |  Rhode Island
 539  Hudson Greer              =  +1.80      192  |   +0.27 1362 |   +1.53  252 |   +9.75  757 |  Creighton
 540  Patrick Wessler           =  +1.80      283  |   +1.80  251 |   +0.00 1649 |   +9.66  763 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Courterius Scott          =  +1.80       96  |   +0.16 1473 |   +1.63  222 |  +13.72  489 |  SFA
 542  Denton Forsythe           =  +1.80      117  |   +0.70  941 |   +1.10  502 |  +16.40  352 |  Tulsa
 543  Jasen Green               =  +1.80      170  |   +1.59  339 |   +0.20 1405 |   +8.40  852 |  Creighton
 544  Derin Saran               =  +1.79      306  |   +2.62   67 |   -0.82 2575 |   +6.25 1007 |  Richmond
 545  Patton Pinkins            =  +1.79      236  |   +0.51 1115 |   +1.28  382 |  +17.94  280 |  Ole Miss
 546  Pavle Nikolic             =  +1.79      132  |   -0.26 1978 |   +2.05   95 |  +18.85  234 |  Murray St.
 547  Denzel Aberdeen           =  +1.79      271  |   +1.83  234 |   -0.04 1718 |  +10.91  677 |  Florida
 548  Terrence Hill Jr.         =  +1.79      263  |   -0.06 1740 |   +1.84  146 |  +10.64  692 |  Tennessee
 549  Brigham Rogers            =  +1.78      272  |   -0.01 1680 |   +1.80  158 |  +17.82  288 |  Murray St.
 550  Brant Byers               =  +1.78      221  |   +0.39 1242 |   +1.39  331 |  +10.22  732 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Alex Steen                =  +1.77      165  |   +2.33  115 |   -0.56 2316 |  +18.98  231 |  Florida St.
 552  Jackson Keith             =  +1.77      206  |   +0.66  973 |   +1.11  490 |  +14.57  443 |  Davidson
 553  Khadim Mboup              =  +1.77      157  |   +0.10 1567 |   +1.67  203 |  +16.11  361 |  BYU
 554  Jeremiah Anderson         =  +1.77      179  |   +0.62 1021 |   +1.15  472 |   +4.94 1117 |  Merrimack
 555  Jaden Brown               =  +1.76      119  |   +0.14 1500 |   +1.63  227 |  +12.66  551 |  Fairfield
 556  Arness Lawson             =  +1.76      178  |   +1.04  666 |   +0.73  803 |  +10.41  720 |  Duquesne
 557  Shane Pendergrass         =  +1.76      150  |   +0.85  829 |   +0.91  640 |  +18.43  257 |  George Mason
 558  Grayson Grove             =  +1.76      200  |   +1.82  238 |   -0.06 1751 |  +12.86  538 |  Minnesota
 559  Blue Cain                 =  +1.76      316  |   +0.94  748 |   +0.82  721 |   +7.44  922 |  Georgia
 560  Zach Bleshoy              =  +1.76      222  |   +1.76  264 |   -0.01 1669 |   +7.55  911 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Tre Holloman              =  +1.74      258  |   +1.15  582 |   +0.59  957 |  +11.17  654 |  Grand Canyon
 562  Trent Perry               =  +1.74      126  |   +2.32  119 |   -0.57 2336 |  +18.15  272 |  Kansas
 563  Pharaoh Compton           =  +1.74      123  |   +1.68  293 |   +0.06 1591 |   +9.55  775 |  Oregon
 564  Sam Brown                 =  +1.74      285  |   +0.90  787 |   +0.84  709 |  +12.90  533 |  Davidson
 565  Elzie Harrington          =  +1.74      257  |   +1.22  543 |   +0.52 1025 |  +11.86  613 |  San Diego St.
 566  Promis N'Landu            =  +1.73      166  |   +0.55 1085 |   +1.19  441 |  +22.42  133 |  George Washington
 567  Makaih Williams           =  +1.73      173  |   +1.13  592 |   +0.60  946 |  +15.93  367 |  Grand Canyon
 568  Naithan George            =  +1.73      324  |   +0.25 1387 |   +1.47  283 |  +14.84  421 |  Pittsburgh
 569  Nikola Dzepina            =  +1.73      294  |   +1.06  648 |   +0.67  859 |   +7.51  916 |  Washington
 570  Dorian Finister           =  +1.73      204  |   +0.01 1664 |   +1.72  185 |  +10.20  734 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Corey Stephenson          =  +1.72      237  |   -0.05 1733 |   +1.78  164 |  +16.69  343 |  Ole Miss
 572  Jonathan Barton           =  +1.72      165  |   -0.68 2424 |   +2.41   49 |  +10.50  713 |  Towson
 573  Mark Mitchell             =  +1.72      222  |   +1.61  333 |   +0.11 1519 |  +18.91  232 |  Missouri
 574  Gregory Dunson Jr         =  +1.72      131  |   +1.28  509 |   +0.44 1115 |   +9.54  778 |  Colorado St.
 575  Iyran Francis Jr.         =  +1.72      182  |   +1.08  628 |   +0.64  897 |   +9.00  819 |  Louisiana Tech
 576  Will Felton               =  +1.72      164  |   -0.13 1837 |   +1.85  143 |  +12.25  582 |  N.C. A&T
 577  Malique Ewin              =  +1.72      199  |   +1.76  266 |   -0.04 1719 |   +6.26 1005 |  Oregon
 578  Ayden Evans               =  +1.72      235  |   +0.11 1544 |   +1.61  237 |   +1.17 1466 |  Maine
 579  Marcus Johnson            =  +1.72      219  |   +1.51  370 |   +0.20 1404 |  +12.15  587 |  South Carolina
 580  Luke Ertel                =  +1.72      195  |   +1.29  504 |   +0.42 1139 |   +6.78  963 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Emmanuel Kanga            =  +1.71      189  |   +0.38 1249 |   +1.33  360 |  +16.36  353 |  George Mason
 582  Elisee Assui              =  +1.71      214  |   +1.36  459 |   +0.35 1216 |  +15.62  383 |  Florida St.
 583  Chris Loofe               =  +1.71      193  |   +0.64  994 |   +1.08  517 |  +11.43  643 |  Tulsa
 584  Tavari Johnson            =  +1.71      264  |   +1.39  441 |   +0.31 1268 |   +5.42 1078 |  Col. of Charleston
 585  Braydon Hawthorne         =  +1.70      147  |   +1.13  593 |   +0.57  977 |  +12.26  581 |  Kentucky
 586  T.O. Barrett              =  +1.70      130  |   -0.35 2092 |   +2.05   93 |  +23.03  119 |  Vanderbilt
 587  Dusty Stromer             =  +1.70      322  |   +1.21  545 |   +0.50 1058 |   +7.26  932 |  San Diego
 588  Lefteris Liotopoulos      =  +1.70      177  |   +0.44 1172 |   +1.26  402 |  +18.26  268 |  St. John's (NY)
 589  Dai Dai Ames              =  +1.70      212  |   +0.98  710 |   +0.72  813 |  +10.18  735 |  Tennessee
 590  Miro Little               =  +1.70      167  |   +0.66  972 |   +1.04  545 |  +15.40  395 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  DeMarcus Surratt          =  +1.69      201  |   +0.96  725 |   +0.73  800 |   +0.01 1572 |  Bellarmine
 592  Jayden Thomas             =  +1.69      107  |   +1.10  621 |   +0.60  945 |   +6.29  998 |  North Dakota
 593  Andrew Phillips           =  +1.69      152  |   +1.66  306 |   +0.03 1619 |  +21.71  145 |  George Washington
 594  Ishan Sharma              =  +1.69      297  |   +1.75  268 |   -0.07 1752 |  +10.87  679 |  Saint Louis
 595  Jaylen Lawal              =  +1.69      232  |   +0.54 1092 |   +1.15  474 |  +10.14  738 |  Tulsa
 596  Johan Munch               =  +1.68      177  |   +0.84  831 |   +0.84  710 |  +14.30  457 |  SMU
 597  Joey Chammaa              =  +1.67      342  |   +0.84  830 |   +0.83  714 |   +6.73  966 |  San Jose St.
 598  Nolan Minessale           =  +1.67      166  |   -0.07 1757 |   +1.74  181 |  +17.12  327 |  Marquette
 599  Tyler Perkins             =  +1.67      321  |   +0.00 1670 |   +1.67  206 |   +8.10  871 |  Villanova
 600  Chase Thompson            =  +1.67      267  |   +0.62 1014 |   +1.05  539 |   +7.52  914 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ty Owens                  =  +1.67      237  |   +1.41  433 |   +0.25 1342 |   +9.02  812 |  Tennessee Tech
 602  Ben Kopetzki              =  +1.67      280  |   +0.73  915 |   +0.93  620 |   +2.34 1364 |  App State
 603  Efeosa Oliogu-Elabor      =  +1.67      208  |   +0.66  965 |   +1.00  572 |  +16.95  336 |  George Mason
 604  Skyy Clark                =  +1.66      326  |   +1.72  280 |   -0.06 1741 |  +16.99  335 |  LSU
 605  Aleks Alston              =  +1.66      182  |   +0.76  885 |   +0.90  655 |   +8.34  857 |  UAB
 606  Micah Robinson            =  +1.66      335  |   +1.70  292 |   -0.03 1698 |  +11.80  616 |  TCU
 607  Kameron Taylor            =  +1.66      286  |   +1.70  288 |   -0.04 1711 |  +15.58  387 |  Florida St.
 608  Kaden Gumbs               =  +1.66      226  |   +0.92  765 |   +0.74  798 |  +19.54  213 |  Texas St.
 609  Ben Waller                =  +1.66      137  |   +1.57  347 |   +0.08 1555 |   +5.34 1086 |  UC Riverside
 610  Jahari Williamson         =  +1.65      245  |   +1.03  671 |   +0.62  907 |   +5.41 1079 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Jalen Jackson             =  +1.65      332  |   +1.11  614 |   +0.54 1011 |  +10.58  699 |  Butler
 612  Efrem Johnson             =  +1.65      163  |   +1.66  301 |   -0.02 1680 |  +11.37  646 |  Virginia Tech
 613  RJ Johnson                =  +1.64      247  |   +0.29 1350 |   +1.36  351 |  +10.37  722 |  Mississippi St.
 614  Aaron McBride             =  +1.64      233  |   +0.77  879 |   +0.87  686 |   +8.39  855 |  LMU (CA)
 615  Joshua Dent               =  +1.64      341  |   +1.91  211 |   -0.27 2010 |   +8.91  824 |  Saint Mary's (CA)
 616  Sharron Young             =  +1.63      262  |   +0.46 1153 |   +1.17  455 |   +1.05 1476 |  Western Ky.
 617  Braeden Smith             =  +1.63      354  |   +1.93  204 |   -0.29 2030 |  +11.82  615 |  Notre Dame
 618  Anthony Ponga             =  +1.63      203  |   +1.90  214 |   -0.27 2012 |   +5.94 1031 |  Cal St. Fullerton
 619  Darrel Yepdo              =  +1.63      163  |   +1.33  482 |   +0.30 1283 |   +4.11 1196 |  Vermont
 620  Mekhi Mason               =  +1.63      329  |   +1.18  563 |   +0.44 1118 |   +7.17  937 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  James Scott               =  +1.62      274  |   +1.19  555 |   +0.43 1137 |   +8.04  876 |  Georgia
 622  Antoine Hurns             =  +1.62       95  |   -0.05 1730 |   +1.67  202 |  +19.40  216 |  N.C. A&T
 623  Mike James                =  +1.62      256  |   -0.26 1987 |   +1.88  131 |  +12.86  539 |  South Fla.
 624  Mervedi Miteo             =  +1.62       84  |   +1.27  513 |   +0.35 1218 |  +19.05  226 |  Rutgers
 625  AJ Bates                  =  +1.62      111  |   +0.18 1463 |   +1.44  302 |  +24.22   95 |  Utah St.
 626  Justin Nordin             =  +1.61      126  |   +0.23 1403 |   +1.38  337 |   +0.96 1479 |  Navy
 627  Cade Norris               =  +1.61      251  |   +1.89  222 |   -0.28 2015 |   +2.39 1357 |  Samford
 628  Jakub Szumert             =  +1.61      233  |   +0.08 1582 |   +1.52  261 |  +16.32  355 |  SMU
 629  Niccolo Moretti           =  +1.60      243  |   +1.58  346 |   +0.03 1630 |  +13.28  511 |  Lamar University
 630  Jelani Hamilton           =  +1.60      202  |   +1.91  208 |   -0.31 2048 |   +6.98  950 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Aiden Argabright          =  +1.60      295  |   +0.75  898 |   +0.85  701 |   +6.31  995 |  Richmond
 632  M.J. Wardlow              =  +1.59      131  |   +0.78  872 |   +0.82  726 |  +15.42  394 |  Lamar University
 633  Nolan Adekunle            =  +1.59      242  |   +1.21  548 |   +0.39 1180 |  +18.32  263 |  Virginia
 634  Andrew Meadow             =  +1.59      230  |   +1.46  402 |   +0.13 1495 |   +4.68 1136 |  Oregon
 635  Koren Johnson             =  +1.59      144  |   +0.20 1444 |   +1.39  327 |   +9.95  748 |  Portland St.
 636  Ben Defty                 =  +1.59      178  |   +0.33 1307 |   +1.26  403 |  +17.79  290 |  Arizona St.
 637  Quan Lax                  =  +1.59      121  |   +1.43  424 |   +0.16 1462 |   -0.35 1607 |  North Ala.
 638  Luke Wilson               =  +1.59      195  |   +0.95  735 |   +0.64  895 |  +10.95  673 |  Syracuse
 639  Jaland Lowe               =  +1.59      313  |   +1.50  378 |   +0.08 1551 |  +10.44  718 |  Georgetown
 640  Dominick Nelson           =  +1.59      259  |   +0.78  869 |   +0.81  738 |   +5.22 1096 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Kanon Catchings           =  +1.59      289  |   +0.36 1273 |   +1.23  418 |   +6.80  959 |  Georgia
 642  BJ Plummer                =  +1.59      191  |   +0.04 1623 |   +1.55  249 |   -0.84 1658 |  North Florida
 643  Lino Mark                 =  +1.58      212  |   +1.84  230 |   -0.26 1995 |  +10.00  745 |  Rutgers
 644  Justin Begg               =  +1.58      202  |   +1.01  685 |   +0.56  982 |   -1.30 1712 |  Sam Houston
 645  Amare Bynum               =  +1.57      318  |   +1.84  229 |   -0.27 2008 |   +8.82  828 |  Ohio St.
 646  Ahmere Carson             =  +1.57      258  |   +1.06  643 |   +0.51 1039 |   -0.09 1583 |  Green Bay
 647  Drayton Jones             =  +1.57      241  |   +0.82  840 |   +0.74  791 |  +12.81  543 |  Butler
 648  Vaughn Weems              =  +1.57      229  |   +1.05  656 |   +0.52 1024 |  +10.96  672 |  Nevada
 649  Alex Mack                 =  +1.57      163  |   +0.02 1655 |   +1.55  247 |   -1.50 1732 |  Canisius
 650  Davante Hackett           =  +1.57      167  |   +0.72  927 |   +0.85  703 |  +12.32  578 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Colben Landrew            =  +1.56      256  |   +0.47 1143 |   +1.09  507 |  +11.50  640 |  UConn
 652  Grant Randall             =  +1.56      282  |   +1.18  565 |   +0.38 1187 |   +7.69  905 |  Dayton
 653  CJ Brown                  =  +1.56      247  |   +0.57 1069 |   +0.99  577 |  +14.67  437 |  High Point
 654  Michael Cooper            =  +1.56      243  |   +1.14  591 |   +0.42 1141 |   +6.03 1027 |  California
 655  Cavin Holden              =  +1.56      236  |   +1.66  305 |   -0.10 1793 |   +1.46 1447 |  Montana St.
 656  Jamari McDowell           =  +1.56      251  |   +2.18  146 |   -0.62 2386 |  +12.80  544 |  Wake Forest
 657  AJ Levine                 =  +1.55      127  |   +0.44 1174 |   +1.11  491 |   +8.96  822 |  Penn
 658  Brewer Carruth            =  +1.55      102  |   -0.11 1808 |   +1.66  214 |   +5.53 1071 |  Southern Miss.
 659  Fedor Zugic               =  +1.54      212  |   +0.42 1197 |   +1.12  485 |  +10.59  696 |  Santa Clara
 660  Xavier Edmonds            =  +1.54      244  |   +1.11  611 |   +0.43 1132 |  +13.48  501 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Matt Able                 =  +1.54      250  |   +1.70  290 |   -0.16 1867 |   +7.44  921 |  North Carolina
 662  CJ Luster                 =  +1.54      256  |   +1.78  258 |   -0.24 1969 |   +9.01  814 |  UNCW
 663  Eli Herbert               =  +1.54      228  |   +1.55  355 |   -0.02 1679 |   +4.53 1154 |  Liberty
 664  Kobi Pearson              =  +1.53      112  |   +0.89  790 |   +0.64  892 |  +11.43  642 |  SFA
 665  Davion Hill               =  +1.53      219  |   +1.66  303 |   -0.13 1833 |   +9.29  792 |  San Diego
 666  Jevon Hill                =  +1.53      209  |   +1.47  400 |   +0.06 1593 |   +9.22  799 |  San Diego
 667  Riccardo Greppi           =  +1.53      141  |   -0.41 2162 |   +1.94  119 |   +0.85 1492 |  Sam Houston
 668  Tahaad Pettiford          =  +1.52      212  |   +1.49  387 |   +0.03 1615 |  +12.04  598 |  Auburn
 669  Josh Gatete               =  +1.52      168  |   +1.19  558 |   +0.33 1242 |   +7.06  943 |  Air Force
 670  Elyjah Freeman            =  +1.52      232  |   +0.71  933 |   +0.82  727 |  +22.30  136 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Xzayvier Brown            =  +1.51      241  |   +0.24 1395 |   +1.27  391 |   +8.27  860 |  Oklahoma
 672  Kory Mincy                =  +1.51      256  |   +0.49 1129 |   +1.02  558 |  +12.66  552 |  South Carolina
 673  Pop Isaacs                =  +1.51      270  |   +0.36 1265 |   +1.15  468 |   +9.74  758 |  Oklahoma
 674  Bubz Alvarez              =  +1.51      187  |   +0.75  896 |   +0.76  777 |   +7.46  920 |  Houston Christian
 675  Lathan Sommerville        =  +1.51      163  |   +1.64  323 |   -0.13 1826 |   +9.30  791 |  Washington
 676  Chadlyn Traylor           =  +1.51      225  |   +0.94  741 |   +0.57  974 |  +12.49  567 |  Wright St.
 677  Max Vanlaningham          =  +1.51      100  |   +0.22 1414 |   +1.29  380 |   +4.82 1127 |  Long Beach St.
 678  Marcis Ponder             =  +1.51      200  |   +0.96  728 |   +0.55 1002 |  +17.12  326 |  Florida St.
 679  Alex Dickeson             =  +1.51      252  |   +0.94  747 |   +0.57  979 |   +7.76  900 |  Colorado
 680  King Grace                =  +1.51      184  |   +1.74  275 |   -0.23 1956 |  +11.75  620 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Neiko Mundey              =  +1.51       83  |   +0.63 1004 |   +0.88  676 |  +26.67   57 |  Texas A&M
 682  Kobe McDowell-White       =  +1.50      267  |   +1.58  343 |   -0.08 1768 |   +5.18 1099 |  Chattanooga
 683  Michael Zanoni            =  +1.50      367  |   +1.49  390 |   +0.01 1647 |   +3.91 1214 |  Penn
 684  Gabe Oldham               =  +1.50      175  |   +0.04 1622 |   +1.45  294 |   +2.53 1341 |  Drake
 685  CJ O'Hara                 =  +1.49      266  |   +0.78  871 |   +0.72  819 |  +10.44  717 |  Wright St.
 686  Elliot Cadeau             =  +1.49      314  |   +0.53 1104 |   +0.96  598 |   +7.94  881 |  Michigan
 687  Isaiah Henry              =  +1.49      283  |   +1.13  594 |   +0.36 1206 |   -1.86 1781 |  Queens (NC)
 688  Jaquay Randolph           =  +1.49      320  |   +1.21  547 |   +0.28 1303 |   +0.49 1527 |  Portland St.
 689  Mekhi Lowery              =  +1.48      218  |   +0.50 1122 |   +0.98  582 |   +8.63  841 |  UIC
 690  Devin Royal               =  +1.48      314  |   +0.56 1075 |   +0.92  633 |   +8.75  834 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Cooper Bowser             =  +1.48      266  |   -0.12 1826 |   +1.60  239 |  +12.62  553 |  Arkansas
 692  Brady Dunlap              =  +1.48      163  |   +0.26 1381 |   +1.22  425 |  +10.58  701 |  Georgia
 693  Chuck Bailey III          =  +1.47      202  |   +0.95  737 |   +0.53 1021 |   +8.26  861 |  Delaware
 694  Jaxson Thompson           =  +1.47      265  |   +1.64  324 |   -0.17 1878 |   +3.75 1224 |  Rice
 695  Garrett Johnson           =  +1.47      232  |   +1.95  194 |   -0.49 2244 |  +12.07  593 |  South Fla.
 696  Torian Lee                =  +1.47       93  |   +0.12 1529 |   +1.34  358 |  +10.73  686 |  UC Irvine
 697  Jordy Barnes              =  +1.46      259  |   +0.63  999 |   +0.83  711 |   +5.16 1100 |  Utah Valley
 698  Tristian Ford             =  +1.46      284  |   +1.96  193 |   -0.50 2261 |   +7.55  912 |  Dayton
 699  Michael Marcus Jr.        =  +1.46       85  |   +1.03  670 |   +0.43 1134 |  +23.07  118 |  George Mason
 700  Jacob Dar                 =  +1.46      287  |   +0.77  878 |   +0.69  840 |   +3.36 1268 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Finley Bizjack            =  +1.46      234  |   +0.93  755 |   +0.53 1022 |  +12.61  555 |  West Virginia
 702  Jaden Matingou            =  +1.45      157  |   +0.26 1369 |   +1.19  439 |   +6.35  992 |  Hawaii
 703  Gicarri Harris            =  +1.45      222  |   +1.53  362 |   -0.08 1769 |   +6.81  957 |  Purdue
 704  Jaydon Young              =  +1.45      140  |   +0.93  750 |   +0.51 1037 |  +12.04  596 |  North Carolina
 705  Josiah Sanders            =  +1.45       99  |   +1.33  481 |   +0.12 1506 |   -0.00 1577 |  Montana
 706  Tylen Riley               =  +1.45      176  |   +0.89  800 |   +0.56  989 |  +12.70  549 |  Cincinnati
 707  Davion Hannah             =  +1.45      116  |   -0.06 1744 |   +1.50  271 |  +19.99  197 |  South Carolina
 708  Elijah Price              =  +1.44      238  |   +0.94  742 |   +0.50 1048 |  +10.37  723 |  Nevada
 709  Enel St. Bernard          =  +1.44      200  |   +0.96  729 |   +0.48 1068 |   -1.72 1764 |  Sam Houston
 710  Josh Omojafo              =  +1.44      200  |   +0.89  795 |   +0.55  997 |  +11.97  600 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Dominik Robinson          =  +1.44      131  |   +1.26  520 |   +0.18 1432 |   +4.36 1174 |  Washington St.
 712  LJ Smith                  =  +1.44      159  |   +1.29  506 |   +0.15 1476 |  +12.96  531 |  Ohio St.
 713  Jaxon Johnson             =  +1.43      119  |   +0.83  839 |   +0.60  941 |   +9.00  820 |  Utah
 714  Boden Kapke               =  +1.43      195  |   +1.35  465 |   +0.08 1565 |  +15.97  366 |  Nebraska
 715  Jovan Milicevic           =  +1.43      256  |   +0.38 1247 |   +1.05  537 |  +10.31  726 |  Xavier
 716  Marley Zeller             =  +1.43      113  |   +0.69  947 |   +0.74  796 |   +9.27  794 |  Cal St. Fullerton
 717  Frankquon Sherman         =  +1.42      181  |   +0.48 1138 |   +0.94  615 |  +14.83  422 |  High Point
 718  Viljami Vartiainen        =  +1.42       72  |   +1.43  420 |   -0.01 1672 |  +22.61  128 |  UC Santa Barbara
 719  Sammy Jackson             =  +1.42       74  |   +0.03 1633 |   +1.39  336 |  +23.71  109 |  VCU
 720  Ernas Valauskas           =  +1.42      100  |   +0.64  987 |   +0.78  765 |  +11.58  633 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Matthew Willenborg        =  +1.42      200  |   +1.49  389 |   -0.07 1760 |   +6.22 1010 |  Cal St. Fullerton
 722  Brogan Madson             =  +1.42      181  |   +1.42  431 |   -0.00 1658 |   +6.61  976 |  St. Thomas (MN)
 723  B.J. Edwards              =  +1.41      278  |   +1.39  443 |   +0.03 1624 |   +8.91  823 |  Oklahoma
 724  Caleb Williams            =  +1.41      202  |   +1.23  531 |   +0.18 1435 |  +13.00  528 |  Georgetown
 725  Jonovan Wilkinson         =  +1.41      176  |   +1.17  572 |   +0.24 1364 |   +7.16  939 |  St. Thomas (MN)
 726  Victor Payne              =  +1.41      141  |   +0.85  821 |   +0.55  994 |   +5.31 1090 |  Central Conn. St.
 727  Pietro Iannuzzi           =  +1.41       77  |   +0.33 1303 |   +1.07  521 |  +12.50  565 |  CSU Bakersfield
 728  Spencer Mahoney           =  +1.41       95  |   +0.14 1493 |   +1.26  400 |   +4.64 1139 |  Denver
 729  Amarion Dickerson         =  +1.40      207  |   +1.41  434 |   -0.01 1673 |  +10.53  706 |  Grand Canyon
 730  Jojo McIver               =  +1.40      219  |   +0.29 1337 |   +1.10  497 |   +5.12 1104 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  DaKari Spear              =  +1.40      127  |   -1.40 2970 |   +2.80   23 |  +23.67  110 |  Texas Tech
 732  Amael L'Etang             =  +1.39      251  |   +0.81  845 |   +0.58  969 |   +7.74  902 |  Dayton
 733  Adrian Myers              =  +1.39      237  |   +0.51 1119 |   +0.89  668 |   +7.13  941 |  James Madison
 734  Hayden Tibbits            =  +1.39      341  |   +1.30  499 |   +0.09 1536 |   +3.78 1222 |  St. Thomas (MN)
 735  Halvine Dzellat           =  +1.39      257  |   +0.13 1513 |   +1.26  399 |  +12.61  557 |  Seattle U
 736  Roman Domon               =  +1.39      350  |   +0.45 1168 |   +0.94  616 |  +15.16  406 |  Murray St.
 737  Martin Kheil              =  +1.39      153  |   -0.38 2125 |   +1.77  170 |   +7.75  901 |  Iona
 738  Elijah Jones              =  +1.39      196  |   +0.34 1286 |   +1.04  543 |  +15.52  389 |  George Mason
 739  Ernest Shelton            =  +1.39      224  |   +1.38  448 |   +0.00 1653 |  +14.74  425 |  Boston College
 740  Maxim Klitschko           =  +1.38      131  |   +0.61 1031 |   +0.78  763 |   +9.50  780 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Jan Vide                  =  +1.38       98  |   +0.05 1607 |   +1.33  363 |  +20.41  182 |  Virginia
 742  Willie Piggott Jr         =  +1.38       79  |   +0.56 1079 |   +0.82  719 |   +7.18  936 |  Troy
 743  Troy Plumtree             =  +1.38      117  |   +2.11  164 |   -0.73 2484 |   +0.43 1540 |  Cal Poly
 744  Gus Yalden                =  +1.38       78  |   +0.28 1357 |   +1.10  498 |  +12.33  576 |  Vermont
 745  David Tubek               =  +1.38      223  |   +0.48 1135 |   +0.89  661 |   -1.63 1754 |  USC Upstate
 746  Uzziah Buntyn             =  +1.38      170  |   +1.65  319 |   -0.27 2007 |   +7.48  919 |  NIU
 747  Salim London              =  +1.38      319  |   +0.76  883 |   +0.61  926 |   +4.43 1166 |  UAB
 748  Caden Wilkins             =  +1.37      187  |   +1.49  391 |   -0.12 1808 |   +5.88 1035 |  St. Thomas (MN)
 749  Tanner Davis              =  +1.37       93  |   +1.06  641 |   +0.31 1274 |  +12.97  530 |  Utah Valley
 750  Sergej Macura             =  +1.37       73  |   +0.81  848 |   +0.56  985 |  +31.83   11 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Alex Wilkins              =  +1.37      247  |   +1.37  454 |   +0.00 1656 |   +6.81  958 |  Kentucky
 752  Taylor Bol Bowen          =  +1.37      122  |   +0.99  698 |   +0.37 1191 |  +12.58  561 |  Oregon
 753  Efe Demirel               =  +1.37      230  |   +0.49 1131 |   +0.88  678 |  +11.78  619 |  Grand Canyon
 754  Rob Dockery               =  +1.37      216  |   +0.20 1438 |   +1.17  453 |   +6.13 1016 |  La Salle
 755  Donovan Criss             =  +1.37      145  |   +0.36 1266 |   +1.01  566 |  +13.81  485 |  UTEP
 756  Khoi Thurmon              =  +1.37      137  |   +0.07 1592 |   +1.30  378 |  +10.25  730 |  Old Dominion
 757  Ben Bradford              =  +1.37      261  |   +0.68  952 |   +0.69  839 |   +4.73 1132 |  Col. of Charleston
 758  Arne Osojnik              =  +1.37      105  |   -0.30 2025 |   +1.66  209 |   +1.93 1397 |  Northwestern St.
 759  London Praytor            =  +1.36      111  |   +0.12 1527 |   +1.24  413 |   +4.71 1133 |  Montana St.
 760  Michael Mora              =  +1.36      191  |   +0.73  911 |   +0.63  902 |  +14.26  459 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Nils Cooper               =  +1.36      210  |   +0.08 1583 |   +1.28  385 |   +5.31 1089 |  UC Irvine
 762  Kavien Jones              =  +1.36      114  |   +0.81  850 |   +0.55  998 |   +5.19 1097 |  Tennessee St.
 763  Cooper Campbell           =  +1.36      250  |   +1.42  426 |   -0.07 1755 |   +3.97 1203 |  Liberty
 764  Nathan De Sousa           =  +1.36      129  |   +1.77  260 |   -0.41 2153 |   +9.39  788 |  Gonzaga
 765  CHRIS.JONES               =  +1.35      115  |   +0.51 1113 |   +0.84  708 |  +13.30  509 |  Georgia St.
 766  Jimmie Williams           =  +1.35      198  |   +0.90  782 |   +0.45 1109 |  +10.00  746 |  Ohio St.
 767  Braeden Shrewsberry       =  +1.35      337  |   +2.03  182 |   -0.68 2443 |  +10.58  698 |  Notre Dame
 768  EJ Horton                 =  +1.35      103  |   -1.06 2740 |   +2.41   48 |  +14.38  451 |  North Texas
 769  Jacob Bannarbie           =  +1.34      224  |   +0.45 1163 |   +0.89  669 |   +8.75  833 |  Providence
 770  Malik Reneau              =  +1.34      190  |   +1.17  577 |   +0.17 1447 |  +18.54  251 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Trey Pearson              =  +1.34      107  |   -0.06 1747 |   +1.40  324 |  +20.37  186 |  High Point
 772  Dylan Ducommun            =  +1.34      204  |   +0.70  942 |   +0.64  889 |   -2.39 1836 |  Buffalo
 773  Beau Billingsley          =  +1.34      121  |   -0.29 2019 |   +1.63  223 |   +4.33 1176 |  A&M-Corpus Christi
 774  Christian Reeves          =  +1.33      103  |   +1.57  349 |   -0.23 1959 |  +18.01  278 |  Kansas
 775  Bruno Alocen              =  +1.33      141  |   +0.23 1406 |   +1.10  494 |   +5.84 1040 |  Valparaiso
 776  Tunde Vahlberg Fasasi     =  +1.33      219  |   +0.67  955 |   +0.66  873 |  +11.94  601 |  New Mexico
 777  Jonah Butler              =  +1.33       95  |   +0.36 1261 |   +0.96  599 |  +15.25  402 |  Stony Brook
 778  Montana Wheeler           =  +1.33      147  |   +1.12  606 |   +0.21 1390 |   +5.13 1103 |  Kansas St.
 779  Isaiah Elohim             =  +1.32      204  |   +1.13  599 |   +0.20 1408 |  +10.98  670 |  Virginia Tech
 780  Malachi Moreno            =  +1.32      250  |   +2.40  100 |   -1.08 2788 |   +7.00  947 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Will Shaver               =  +1.32      193  |   +0.71  931 |   +0.61  919 |   +2.78 1320 |  Samford
 782  Kobi Williams             =  +1.32      197  |   +0.91  779 |   +0.41 1152 |   +9.13  805 |  Tulsa
 783  Kaleb Banks               =  +1.32      136  |   -0.09 1778 |   +1.40  322 |  +10.33  725 |  Tulsa
 784  Kaden House               =  +1.31      225  |   +1.04  659 |   +0.27 1317 |   +6.04 1024 |  Maryland
 785  Samis Calderon            =  +1.31      242  |   +0.05 1611 |   +1.27  397 |   +9.62  765 |  Butler
 786  RaSheed Jones             =  +1.31      135  |   +0.66  964 |   +0.65  883 |  +11.06  664 |  Rutgers
 787  Jeremiah Jackson          =  +1.31      265  |   +1.52  367 |   -0.21 1937 |   +4.99 1111 |  Southern Ill.
 788  Kennard Davis Jr.         =  +1.31      275  |   +0.42 1199 |   +0.88  674 |  +14.59  442 |  Missouri
 789  Kolton Mitchell           =  +1.30      228  |   +1.54  358 |   -0.23 1957 |   +7.00  945 |  Ohio
 790  Stas Sivka                =  +1.30      155  |   +1.05  652 |   +0.26 1335 |   +4.61 1144 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Ryan Jackson, Jr.         =  +1.30      109  |   +0.91  776 |   +0.39 1172 |  +12.73  547 |  UTEP
 792  Kaden Magwood             =  +1.30      113  |   +0.20 1439 |   +1.10  499 |  +14.15  463 |  Murray St.
 793  Parker Robinson           =  +1.30      115  |   +1.12  600 |   +0.18 1437 |  +21.09  157 |  Oklahoma St.
 794  Gavin Gores               =  +1.30      179  |   -0.22 1937 |   +1.52  263 |  +14.70  429 |  Wyoming
 795  Brock Mendoza             =  +1.30      146  |   +1.20  550 |   +0.09 1537 |   +0.94 1484 |  Central Mich.
 796  John Carter               =  +1.30      160  |   +0.05 1614 |   +1.25  404 |  +13.28  512 |  Davidson
 797  Uriyah Rojas              =  +1.30      214  |   +1.35  467 |   -0.05 1736 |  +13.45  502 |  Wyoming
 798  Reid Cason                =  +1.29      132  |   +0.58 1062 |   +0.72  817 |  +11.86  612 |  UTEP
 799  Rene D'Amelio             =  +1.29      143  |   +0.03 1638 |   +1.27  396 |   +4.55 1148 |  California Baptist
 800  Jermaine Washington       =  +1.29      227  |   +0.70  937 |   +0.59  964 |   -1.63 1753 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Justin Kirby              =  +1.28      204  |   +0.40 1226 |   +0.88  671 |  +10.30  727 |  Miami (OH)
 802  Ilia Ermakov              =  +1.28      238  |   +0.89  798 |   +0.39 1173 |  +12.38  574 |  St. Bonaventure
 803  Mark Morano               =  +1.28      163  |   +0.47 1151 |   +0.81  735 |  +15.61  384 |  Syracuse
 804  Brayden O'Connor          =  +1.28      290  |   -0.45 2209 |   +1.73  183 |  +13.49  500 |  George Mason
 805  Josh Irving               =  +1.27      141  |   -0.08 1768 |   +1.35  355 |  +18.66  243 |  Texas A&M
 806  Luke Winkel               =  +1.27      220  |   +1.23  530 |   +0.04 1611 |   +3.81 1219 |  North Dakota
 807  Andrew Alekseyenko        =  +1.27      234  |   +0.11 1550 |   +1.17  456 |   +1.22 1459 |  Colgate
 808  Jayson Petty              =  +1.27      198  |   +0.62 1011 |   +0.65  878 |   -0.99 1676 |  Central Mich.
 809  Rashaud Marshall          =  +1.27      144  |   +0.19 1445 |   +1.08  516 |   -0.84 1659 |  Austin Peay
 810  Logan Imes                =  +1.27      227  |   +0.32 1319 |   +0.95  610 |   +9.93  749 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  JRob Croy                 =  +1.27      185  |   +1.65  312 |   -0.38 2128 |  +17.18  322 |  Arizona St.
 812  Kaia Isaac                =  +1.27      178  |   -0.45 2202 |   +1.72  187 |   +0.48 1530 |  Portland
 813  Eli Shetlar               =  +1.27      177  |   +0.09 1568 |   +1.17  452 |   +4.04 1198 |  Drake
 814  Chaz Watson               =  +1.27      223  |   +1.20  552 |   +0.06 1587 |   +7.93  882 |  Arkansas St.
 815  Brad Longcor III          =  +1.26      281  |   +1.46  403 |   -0.19 1909 |   +8.18  867 |  Santa Clara
 816  Jayden Tyler              =  +1.26      120  |   +0.21 1421 |   +1.05  535 |   +4.32 1177 |  Youngstown St.
 817  Brandon Lee               =  +1.26      238  |   +1.63  328 |   -0.37 2116 |   +7.01  944 |  James Madison
 818  Darren Buchanan Jr.       =  +1.26      201  |   +0.99  702 |   +0.27 1316 |   +8.50  848 |  Rutgers
 819  Noah Barnett              =  +1.25      257  |   +2.07  172 |   -0.81 2569 |   -0.51 1624 |  Vermont
 820  Joaquim Boumtje Boumtje   =  +1.25      230  |   +0.17 1464 |   +1.08  515 |  +11.92  606 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Josiah Parker             =  +1.25      165  |   +1.28  507 |   -0.04 1702 |  +11.19  653 |  Georgetown
 822  Joah Chappelle            =  +1.24      163  |   +0.50 1123 |   +0.74  793 |   +4.74 1131 |  Tulane
 823  Austin Herro              =  +1.24      175  |   +1.07  634 |   +0.17 1448 |   +4.22 1189 |  St. Thomas (MN)
 824  Anthony Brown Jr          =  +1.24      160  |   +0.04 1616 |   +1.20  435 |  +19.53  214 |  Vanderbilt
 825  Timothy Bollin            =  +1.24      254  |   +0.01 1661 |   +1.23  420 |   +2.38 1362 |  Brown
 826  Caleb Foster              =  +1.24      210  |   +0.50 1127 |   +0.74  797 |  +11.57  635 |  Duke
 827  Dallas Washington         =  +1.23      117  |   -0.16 1860 |   +1.39  333 |   +4.36 1172 |  UC Riverside
 828  Ted Neal                  =  +1.23      153  |   +0.17 1470 |   +1.06  526 |   +4.23 1188 |  App State
 829  Tariq Francis             =  +1.23      216  |   +1.45  407 |   -0.22 1942 |   +8.39  854 |  Rutgers
 830  Deron Rippey Jr.          =  +1.23      109  |   -0.18 1894 |   +1.41  311 |  +17.29  317 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Peteris Pinnis            =  +1.23      105  |   +0.26 1374 |   +0.97  594 |  +19.68  208 |  Oregon St.
 832  Marqus Marion             =  +1.23      207  |   +0.31 1323 |   +0.91  642 |   +3.20 1282 |  ETSU
 833  Lase Olalere              =  +1.23      234  |   +0.11 1538 |   +1.11  489 |   +2.56 1337 |  Charleston So.
 834  Kam Craft                 =  +1.23      299  |   +1.57  348 |   -0.34 2085 |   +7.85  894 |  Georgia Tech
 835  Qayden Samuels            =  +1.23      203  |   +1.27  512 |   -0.05 1728 |   +5.48 1076 |  Alabama
 836  Sir Issac Herron          =  +1.22      101  |   +0.51 1116 |   +0.71  821 |   +5.69 1060 |  Temple
 837  D.J. Wagner               =  +1.22      252  |   +1.27  515 |   -0.04 1716 |   +6.25 1006 |  Maryland
 838  Kyle Jorgensen            =  +1.22      290  |   +0.30 1335 |   +0.93  627 |   +4.14 1194 |  Colorado St.
 839  Luca Vincini              =  +1.22      120  |   +0.05 1610 |   +1.17  450 |  +13.39  504 |  San Diego St.
 840  Kyran Tilley              =  +1.22      260  |   +0.04 1624 |   +1.18  446 |   +5.39 1083 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jake Wahlin               =  +1.22      191  |   +0.39 1241 |   +0.83  716 |  +13.38  506 |  BYU
 842  Seven Spurlock            =  +1.21      117  |   +1.34  473 |   -0.13 1824 |   +5.50 1074 |  Oregon
 843  Brandon Fussell           =  +1.21      112  |   +1.30  501 |   -0.09 1775 |   +5.60 1067 |  Samford
 844  Paulius Murauskas         =  +1.21      354  |   +0.97  718 |   +0.24 1365 |  +12.42  570 |  Arizona St.
 845  Augustinas Kiudulas       =  +1.21      172  |   -0.37 2112 |   +1.57  245 |   +8.13  870 |  Western Mich.
 846  Kruz McClure              =  +1.21      220  |   -0.79 2516 |   +1.99  108 |  +13.96  479 |  DePaul
 847  Jalen Haralson            =  +1.20      167  |   +1.46  404 |   -0.25 1983 |   +8.56  845 |  Tennessee
 848  Jalen Pitre               =  +1.20      123  |   +0.94  744 |   +0.27 1321 |   -0.77 1652 |  Buffalo
 849  Braeden Carrington        =  +1.20      281  |   +0.87  810 |   +0.33 1237 |   +6.09 1020 |  Wisconsin
 850  Shane Kirker              =  +1.20      203  |   +1.21  544 |   -0.01 1668 |   -3.86 1987 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Isaiah Johnson-Arigu      =  +1.20      236  |   +1.68  295 |   -0.48 2232 |   -2.98 1897 |  UNI
 852  Malik Mack                =  +1.20      340  |   +0.69  946 |   +0.51 1042 |   +6.45  985 |  Providence
 853  Kaden Johnson             =  +1.20      155  |   +0.13 1507 |   +1.07  524 |   +5.71 1057 |  Eastern Mich.
 854  Adrian Wooley             =  +1.20      289  |   +1.53  361 |   -0.33 2071 |   +6.29  997 |  Louisville
 855  Anthony Nimani            =  +1.20      246  |   +0.41 1211 |   +0.79  757 |   +5.60 1066 |  Cornell
 856  Fynn Lastring             =  +1.20      137  |   +0.70  940 |   +0.50 1051 |   +9.28  793 |  New Mexico
 857  William Whorton           =  +1.20      101  |   +1.09  622 |   +0.11 1524 |   +9.61  768 |  Memphis
 858  TJ Drain                  =  +1.19      110  |   +1.01  690 |   +0.19 1420 |   +7.92  887 |  Liberty
 859  Kayde Dotson              =  +1.19      120  |   +0.22 1408 |   +0.97  593 |   +3.19 1283 |  UC San Diego
 860  Desmond Kent Jr.          =  +1.19      148  |   +0.92  759 |   +0.27 1318 |   +0.45 1535 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Shane Cherry              =  +1.19      208  |   +0.85  819 |   +0.34 1235 |   -1.29 1710 |  Mercer
 862  Taj Au-Duke               =  +1.19      266  |   +0.22 1411 |   +0.97  596 |  +11.70  624 |  St. Bonaventure
 863  Drae Vasser               =  +1.19       80  |   +0.51 1120 |   +0.68  845 |   +3.96 1205 |  Eastern Ky.
 864  Kendyl Sanders            =  +1.18       97  |   +1.17  578 |   +0.02 1638 |  +15.87  369 |  Mississippi St.
 865  Corneilous Williams       =  +1.18      157  |   +2.41   98 |   -1.22 2896 |   +5.18 1098 |  Memphis
 866  Evan Sterck               =  +1.18      170  |   +0.78  874 |   +0.40 1164 |   -6.19 2192 |  Jacksonville
 867  Filip Petkovski           =  +1.18      202  |   +0.68  951 |   +0.50 1059 |   +5.22 1095 |  UT Martin
 868  Oscar Goodman             =  +1.18       94  |   +0.76  890 |   +0.42 1142 |  +15.78  374 |  Michigan
 869  Armandas Bancevicius      =  +1.18       99  |   +0.15 1487 |   +1.03  550 |   +9.34  790 |  UT Martin
 870  Darnell Lloyd IV          =  +1.18      153  |   -0.82 2543 |   +1.99  107 |   +5.64 1063 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Peyton McCollum           =  +1.17      126  |   +1.67  298 |   -0.50 2259 |  +17.32  315 |  Iowa
 872  Noah Meeusen              =  +1.17      238  |   +1.01  682 |   +0.16 1465 |  +12.40  571 |  DePaul
 873  Caleb Embeya              =  +1.17      176  |   +1.10  619 |   +0.08 1564 |   +8.06  875 |  Towson
 874  Myles Rigsby              =  +1.17      229  |   -0.24 1963 |   +1.41  312 |   +8.21  865 |  Tulsa
 875  Jaidyn Coon               =  +1.17       88  |   +0.75  897 |   +0.42 1140 |  +20.48  180 |  Iowa
 876  Chance Westry             =  +1.17      166  |   +0.74  903 |   +0.43 1133 |  +11.54  636 |  Xavier
 877  Bangot Dak                =  +1.17      148  |   +0.45 1171 |   +0.72  806 |  +20.26  190 |  Vanderbilt
 878  Vincent Neugebauer        =  +1.17      219  |   -0.14 1847 |   +1.31  371 |   +3.66 1233 |  Belmont
 879  Jordan Smith Jr           =  +1.17      275  |   +1.85  228 |   -0.68 2446 |   +9.46  783 |  Arkansas
 880  Bubu Benjamin             =  +1.17      225  |   +0.31 1324 |   +0.85  697 |   +8.02  877 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Tyler Doyle               =  +1.16      328  |   +1.01  683 |   +0.15 1475 |   -4.40 2038 |  Bellarmine
 882  Kayvaun Mulready          =  +1.16      283  |   +1.99  188 |   -0.83 2582 |  +10.06  742 |  Georgetown
 883  Miles Rubin               =  +1.16      223  |   +0.29 1342 |   +0.87  684 |   +9.85  752 |  Tennessee
 884  Jack Janicki              =  +1.16      104  |   +0.69  944 |   +0.47 1087 |  +13.50  499 |  Wisconsin
 885  Baron Walker              =  +1.16       72  |   +0.44 1180 |   +0.72  811 |  +15.59  386 |  Butler
 886  Brian Harris              =  +1.16       97  |   +0.49 1133 |   +0.67  856 |   +4.51 1158 |  South Carolina St.
 887  Kenyon Giles              =  +1.16      259  |   +1.36  461 |   -0.20 1920 |  +11.59  631 |  Wichita St.
 888  Xabi Lopez                =  +1.16       80  |   +1.45  411 |   -0.29 2026 |   +7.32  928 |  Abilene Christian
 889  Blake Buchanan            =  +1.16      171  |   -0.60 2341 |   +1.75  174 |  +15.83  370 |  Iowa St.
 890  Kevin Patton Jr.          =  +1.15      200  |   +1.15  581 |   +0.00 1657 |   -5.07 2093 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Zach Halligan             =  +1.15      148  |   -0.17 1877 |   +1.32  367 |  +10.59  697 |  Akron
 892  Beckett Currie            =  +1.15      313  |   +0.84  834 |   +0.31 1269 |   +0.18 1559 |  Lafayette
 893  Ven-Allen Lubin           =  +1.15      285  |   +0.98  714 |   +0.17 1446 |  +12.34  575 |  NC State
 894  Arrinten Page             =  +1.15      194  |   +0.28 1353 |   +0.87  688 |   +7.90  888 |  Providence
 895  Rrezon Elezaj             =  +1.15       72  |   +0.58 1053 |   +0.57  981 |   +9.27  795 |  App State
 896  Luke Laczkowski           =  +1.15       87  |   +0.32 1318 |   +0.83  718 |  +15.67  378 |  Saint Louis
 897  Nick Allen                =  +1.15       87  |   +0.59 1048 |   +0.56  987 |   +8.70  838 |  Illinois St.
 898  Tamiel Green              =  +1.15      149  |   +0.89  793 |   +0.25 1338 |   -0.47 1621 |  Northern Ariz.
 899  Khaafiq Myers             =  +1.14      299  |   +0.54 1087 |   +0.60  942 |   +5.87 1037 |  Saint Joseph's
 900  Will Garlock              =  +1.14      154  |   +0.56 1078 |   +0.58  971 |   +6.79  961 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Peyton Marshall           =  +1.14      109  |   +0.96  726 |   +0.17 1445 |  +13.18  519 |  Charlotte
 902  Tanner Toolson            =  +1.14      269  |   +1.98  191 |   -0.85 2596 |  +12.58  560 |  TCU
 903  Trent Mosquera            =  +1.13      251  |   +0.51 1118 |   +0.62  909 |   +8.17  868 |  Tennessee Tech
 904  Samson Aletan             =  +1.13       86  |   -0.26 1988 |   +1.39  332 |  +13.59  494 |  Providence
 905  Jaylen Benard             =  +1.13      290  |   +0.79  859 |   +0.34 1234 |   +1.49 1445 |  Longwood
 906  Obinna Ekezie Jr.         =  +1.13      141  |   +0.49 1132 |   +0.64  891 |   +9.54  777 |  Louisville
 907  Giannos Xanthopoulos      =  +1.12       86  |   -0.58 2314 |   +1.70  195 |   +7.87  891 |  New Hampshire
 908  Isaiah Brown              =  +1.12      101  |   +0.69  945 |   +0.43 1136 |   +7.93  886 |  Howard
 909  Owen Freeman              =  +1.12      126  |   +2.03  183 |   -0.91 2641 |  +12.52  564 |  Auburn
 910  LeJuan Watts              =  +1.12      285  |   +0.96  730 |   +0.16 1468 |   +6.13 1017 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Keoni Sacco               =  +1.12       85  |   +1.30  500 |   -0.18 1893 |  +13.29  510 |  Saint Joseph's
 912  Julien Gomez              =  +1.12      139  |   +0.46 1161 |   +0.66  871 |   +8.35  856 |  Western Mich.
 913  Jack Benter               =  +1.11      243  |   +0.82  842 |   +0.29 1291 |   +6.07 1021 |  Purdue
 914  Teagan Moore              =  +1.11      247  |   +0.19 1446 |   +0.92  634 |   +0.66 1514 |  Western Ky.
 915  Eetu Heinonen             =  +1.11       88  |   +0.01 1666 |   +1.11  493 |  +18.24  269 |  Davidson
 916  Aden Holloway             =  +1.11      240  |   +1.00  694 |   +0.11 1518 |   +2.51 1343 |  Alabama
 917  Panagiotis Pagonis        =  +1.11      192  |   +0.72  923 |   +0.39 1177 |   +1.54 1440 |  Drexel
 918  Keelan Steele             =  +1.11      108  |   +0.63  995 |   +0.48 1076 |   +4.15 1193 |  Mercer
 919  Mason Klabo               =  +1.11      195  |   +1.52  369 |   -0.41 2152 |   +3.39 1262 |  Illinois St.
 920  Rytis Petraitis           =  +1.11       74  |   +0.38 1248 |   +0.73  804 |  +14.71  428 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Josiah Sanders            =  +1.11      253  |   +0.25 1383 |   +0.85  702 |   +6.38  988 |  Colorado
 922  Ian Platteeuw             =  +1.11      250  |   +0.15 1489 |   +0.96  603 |  +11.93  605 |  Davidson
 923  Isaiah Lewis              =  +1.10      132  |   -0.05 1731 |   +1.15  467 |   +1.83 1410 |  A&M-Corpus Christi
 924  Damarien Yates            =  +1.10       98  |   +0.14 1497 |   +0.96  600 |   -1.15 1692 |  North Ala.
 925  Isaac Hawkins             =  +1.10      161  |   +1.19  557 |   -0.09 1786 |   +4.52 1156 |  Utah Valley
 926  Morris Ugusuk             =  +1.10      204  |   +1.24  528 |   -0.14 1843 |   +7.59  908 |  Stony Brook
 927  Kenyon DeMuynck           =  +1.10      200  |   +1.14  588 |   -0.05 1725 |   -3.97 1996 |  Idaho St.
 928  Sader Servilus            =  +1.10       92  |   +0.33 1309 |   +0.77  771 |   +6.47  983 |  Valparaiso
 929  Riley Kugel               =  +1.10      228  |   +1.52  365 |   -0.43 2171 |   +8.69  839 |  UCF
 930  Kachi Nzeh                =  +1.09      220  |   +0.29 1348 |   +0.81  737 |   +4.53 1153 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Acen Jimenez              =  +1.09      118  |   +0.91  775 |   +0.18 1433 |   +6.16 1013 |  Dartmouth
 932  Jeremiah Cherry           =  +1.09      225  |   +1.42  430 |   -0.33 2069 |  +10.66  690 |  San Diego St.
 933  JaQualon "JQ" Roberts     =  +1.09      117  |   +0.10 1561 |   +0.98  581 |  +14.69  433 |  Davidson
 934  Ryan Beasley              =  +1.08      334  |   +0.78  866 |   +0.30 1286 |   +5.90 1032 |  Washington
 935  Cam Miles                 =  +1.08      302  |   +1.36  463 |   -0.28 2014 |   +2.39 1358 |  UNLV
 936  TreVaun Clark             =  +1.08      110  |   +0.71  932 |   +0.37 1193 |   +6.15 1015 |  UT Arlington
 937  Dylan Williamson          =  +1.08      259  |   +0.40 1225 |   +0.68  850 |  +14.08  467 |  Rhode Island
 938  Hunter Harding            =  +1.08      128  |   +1.43  418 |   -0.36 2100 |   +0.36 1545 |  Elon
 939  Colin White               =  +1.08      107  |   +0.26 1367 |   +0.81  734 |  +10.78  683 |  Akron
 940  Austin Swartz             =  +1.07      278  |   +0.32 1313 |   +0.75  782 |   +5.44 1077 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jevon Porter              =  +1.07      280  |   +1.38  450 |   -0.30 2040 |   +5.90 1033 |  LMU (CA)
 942  Caleb Steger              =  +1.07       87  |   +0.81  851 |   +0.27 1320 |  +17.15  324 |  Texas St.
 943  Boubacar Djigo            =  +1.07      112  |   +0.32 1311 |   +0.75  786 |  +11.08  661 |  Marshall
 944  Jerrin Samuel             =  +1.07      113  |   +0.17 1469 |   +0.90  651 |  +10.64  693 |  Furman
 945  Devin Williams            =  +1.07      181  |   +0.64  991 |   +0.43 1121 |  +11.28  647 |  Seton Hall
 946  Joson Sanon               =  +1.07      167  |   +0.92  766 |   +0.15 1477 |  +13.38  505 |  West Virginia
 947  Zach Clemence             =  +1.07      208  |   +1.20  549 |   -0.13 1840 |  +13.27  515 |  Texas A&M
 948  Gavin Ripp                =  +1.07      253  |   +0.65  980 |   +0.42 1144 |   +4.84 1126 |  Pacific
 949  Xavier Amos               =  +1.06      109  |   -0.24 1962 |   +1.30  375 |   +9.13  806 |  Loyola Chicago
 950  Jemai Lake                =  +1.06      129  |   +0.88  805 |   +0.18 1431 |  +18.67  242 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Vincent Delano            =  +1.06      190  |   +0.74  906 |   +0.32 1252 |   -3.99 1997 |  Northern Colo.
 952  Jaden Daughtry            =  +1.06      180  |   +0.73  916 |   +0.33 1239 |   +7.96  880 |  Stony Brook
 953  Parker Jones              =  +1.06      257  |   +1.62  332 |   -0.56 2318 |   -0.33 1604 |  Colgate
 954  Jacob Bascom              =  +1.06      100  |   -0.25 1975 |   +1.31  374 |   +3.60 1238 |  Central Mich.
 955  Daniel Jacobsen           =  +1.05      287  |   +0.99  699 |   +0.06 1589 |   +4.76 1130 |  Purdue
 956  Nick Townsend             =  +1.05      350  |   +0.59 1051 |   +0.46 1092 |   +7.35  924 |  Stanford
 957  Bryce Slay                =  +1.05      321  |   +0.65  978 |   +0.40 1168 |   +6.47  984 |  Marshall
 958  Javan Simmons             =  +1.05      240  |   +0.98  706 |   +0.07 1581 |   +5.35 1085 |  Ohio
 959  Jalen Vazquez             =  +1.05      228  |   +0.95  734 |   +0.10 1533 |   +3.91 1213 |  Lehigh
 960  Drew Scharnowski          =  +1.05       72  |   +0.59 1046 |   +0.46 1097 |  +15.64  382 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Kanaan Carlyle            =  +1.05      303  |   +0.97  716 |   +0.07 1572 |   +4.29 1180 |  Fla. Atlantic
 962  Trevon Carter-Givens      =  +1.04       92  |   -0.36 2106 |   +1.40  321 |  +13.96  480 |  Creighton
 963  Money Williams            =  +1.04      229  |   +1.26  516 |   -0.22 1949 |   +9.25  796 |  Boston College
 964  Sage Mateo                =  +1.04       82  |   +0.71  930 |   +0.33 1246 |   +9.72  759 |  Cornell
 965  Dax Hall                  =  +1.03      153  |   +1.77  261 |   -0.73 2487 |  +13.59  495 |  New Mexico
 966  Kamden McGilveary         =  +1.03      141  |   +1.18  566 |   -0.15 1854 |   -2.10 1802 |  Ball St.
 967  Zoom Diallo               =  +1.03      250  |   +0.41 1214 |   +0.62  908 |   +6.72  968 |  Kentucky
 968  Justin Román              =  +1.03      182  |   -0.05 1716 |   +1.07  520 |   +5.88 1036 |  FIU
 969  Jeremiah Jones            =  +1.02      191  |   +1.03  673 |   -0.01 1670 |  +13.41  503 |  Lamar University
 970  Karim Rtail               =  +1.02      148  |   +2.11  161 |   -1.09 2799 |   +4.38 1168 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Evan Chatman              =  +1.02      156  |   -1.05 2728 |   +2.07   90 |  +13.14  522 |  Baylor
 972  Trevor Mullin             =  +1.01      314  |   +1.11  613 |   -0.10 1789 |   -2.73 1871 |  Yale
 973  Korbin Dixon              =  +1.01       75  |   -0.26 1992 |   +1.27  388 |   +6.43  986 |  Elon
 974  Goc Malual                =  +1.01       72  |   -1.25 2875 |   +2.26   66 |  +12.66  550 |  Colorado
 975  Alonzo Dodd               =  +1.01      266  |   +1.13  596 |   -0.12 1820 |   -5.15 2101 |  East Texas A&M
 976  Camden Heide              =  +1.00      227  |   +0.97  720 |   +0.03 1616 |  +10.26  729 |  South Carolina
 977  Onyx Nnani                =  +1.00      271  |   -0.35 2094 |   +1.35  356 |   -2.54 1852 |  Bryant
 978  Walter Campbell           =  +0.99       90  |   +0.18 1461 |   +0.81  728 |   -0.90 1665 |  LSU New Orleans
 979  Cedric Taylor III         =  +0.99      314  |   -0.35 2089 |   +1.34  359 |   +2.81 1315 |  Howard
 980  Brayden Boe               =  +0.99      109  |   +0.79  860 |   +0.20 1401 |  +23.44  113 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Roddie Anderson III       =  +0.99      243  |   +0.22 1412 |   +0.77  774 |  +11.19  652 |  Seton Hall
 982  Griffen Goodbary          =  +0.99       73  |   +0.29 1345 |   +0.70  832 |   +8.70  837 |  Drake
 983  Brycen Blaine             =  +0.99      290  |   -0.41 2163 |   +1.40  323 |   +4.55 1149 |  East Carolina
 984  Taj Manning               =  +0.98      131  |   +0.12 1523 |   +0.85  699 |  +17.44  307 |  Iowa St.
 985  Billy White III           =  +0.98      204  |   +1.71  281 |   -0.74 2494 |  +11.92  607 |  SMU
 986  Jeremiah Davis            =  +0.97      204  |   +1.95  198 |   -0.98 2705 |   +0.16 1560 |  Montana St.
 987  Gabe Weis                 =  +0.97      120  |   +0.85  825 |   +0.12 1505 |   +3.43 1258 |  Western Ky.
 988  Alex Zakheim              =  +0.97      141  |   +1.06  646 |   -0.09 1783 |   +5.78 1048 |  Boston U.
 989  Kris Keinys               =  +0.97      136  |   +0.41 1219 |   +0.56  990 |   +8.69  840 |  Houston Christian
 990  Isaiah Williams           =  +0.96      133  |   +0.36 1272 |   +0.61  929 |  +10.15  736 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Rashad King               =  +0.96      355  |   +0.56 1073 |   +0.40 1167 |   +0.61 1521 |  Northeastern
 992  Diego Trejo-Delgado       =  +0.96      129  |   +0.55 1082 |   +0.41 1153 |   +2.12 1384 |  Idaho
 993  Ben Oosterbaan            =  +0.96      195  |   -0.22 1941 |   +1.19  443 |   +8.18  866 |  San Francisco
 994  Trevon Payton             =  +0.96      253  |   -0.72 2457 |   +1.68  200 |   -0.89 1663 |  Bradley
 995  A'lahn Sumler             =  +0.96      305  |   +0.82  844 |   +0.14 1483 |  +13.23  517 |  Pittsburgh
 996  Brayden Young             =  +0.96      187  |   -0.70 2446 |   +1.66  213 |   +3.01 1304 |  Northeastern
 997  Yonatan Levy              =  +0.96      189  |   +0.66  966 |   +0.29 1294 |   +4.99 1112 |  Chattanooga
 998  Jaylen Smith              =  +0.95      291  |   +1.11  610 |   -0.16 1868 |   +2.14 1381 |  Kansas City
 999  Seydina N'Diaye           =  +0.95      171  |   +0.10 1563 |   +0.86  694 |   +5.75 1053 |  FIU
1000  Danny Delgardo III        =  +0.95      183  |   -0.27 1996 |   +1.22  424 |   +8.10  872 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Nino Carter-Smith         =  +0.95       89  |   +0.88  804 |   +0.06 1584 |   +7.53  913 |  NIU
1002  Tama Isaac                =  +0.95      222  |   -0.11 1803 |   +1.06  533 |   +3.95 1206 |  UC Irvine
1003  LA Pratt                  =  +0.94      304  |   +1.00  696 |   -0.05 1733 |   +0.67 1511 |  Northwestern
1004  Derek Rollins             =  +0.94      110  |   +0.61 1029 |   +0.34 1230 |   -1.08 1687 |  Lindenwood
1005  Macon Emory               =  +0.94      162  |   +0.50 1126 |   +0.44 1117 |   +9.65  764 |  Tulsa
1006  Foday Sheriff             =  +0.94      189  |   +1.64  326 |   -0.69 2455 |   -5.06 2090 |  Chicago St.
1007  Cade Phillips             =  +0.94      102  |   -0.26 1990 |   +1.20  431 |  +27.33   45 |  Texas A&M
1008  Isaiah Sy                 =  +0.94      185  |   -0.83 2557 |   +1.77  167 |   +9.93  750 |  San Diego St.
1009  Milan Momcilovic          =  +0.94      320  |   +1.18  569 |   -0.24 1974 |   +4.85 1124 |  Kentucky
1010  Diing Maiwen              =  +0.94       95  |   +0.34 1294 |   +0.60  948 |   +2.37 1363 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Emmanuel Innocenti        =  +0.93      152  |   +0.27 1366 |   +0.66  868 |  +11.10  659 |  Arizona St.
1012  Hayden Jones              =  +0.93      107  |   +0.48 1141 |   +0.45 1112 |   +5.71 1059 |  Wisconsin
1013  Elijah Parker             =  +0.93      129  |   +0.21 1426 |   +0.72  818 |   +2.79 1319 |  Central Conn. St.
1014  Ali Assran                =  +0.93      113  |   +0.01 1656 |   +0.91  645 |   -3.06 1904 |  Cal Poly
1015  Josh Bowman               =  +0.93      101  |   +1.26  518 |   -0.34 2075 |   +8.52  846 |  Chattanooga
1016  Lazar Milosevic           =  +0.92      176  |   +1.70  289 |   -0.78 2526 |   +1.73 1423 |  Longwood
1017  Robert Vaihola            =  +0.92      268  |   +0.31 1330 |   +0.61  921 |   +7.17  938 |  San Jose St.
1018  Aginaldo Neto             =  +0.92      320  |   +0.86  814 |   +0.06 1588 |   +7.00  948 |  Boise St.
1019  Gavin Doty                =  +0.92      189  |   +0.78  864 |   +0.14 1490 |  +12.24  583 |  Syracuse
1020  Elijah Duval              =  +0.92      182  |   +1.04  667 |   -0.12 1814 |   +5.78 1047 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Todd Brogna               =  +0.91      251  |   -0.04 1713 |   +0.96  602 |   -0.97 1672 |  Merrimack
1022  Conrad Luczynski          =  +0.91      131  |   +0.62 1016 |   +0.29 1292 |   -2.26 1823 |  Central Mich.
1023  Kamari Jones              =  +0.91      111  |   +0.30 1333 |   +0.61  923 |   -3.71 1972 |  LIU
1024  Tayshawn Comer            =  +0.91      245  |   -0.47 2219 |   +1.38  340 |   +5.24 1091 |  Washington
1025  Duke Brennan              =  +0.91       74  |   +0.59 1049 |   +0.33 1249 |  +21.02  160 |  Oklahoma
1026  Josh Ward                 =  +0.91      241  |   +1.04  664 |   -0.13 1835 |   +2.59 1334 |  Cal St. Fullerton
1027  Langston Redfield         =  +0.91      111  |   +0.54 1086 |   +0.36 1200 |   +5.72 1056 |  UC Irvine
1028  Cooper Schwieger          =  +0.90      129  |   +0.42 1200 |   +0.48 1071 |  +17.17  323 |  Florida St.
1029  Hank Alvey                =  +0.90      258  |   +0.47 1147 |   +0.43 1131 |   +2.17 1377 |  Lehigh
1030  Elijah Moore              =  +0.90      200  |   +1.02  681 |   -0.12 1815 |   +4.86 1122 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Matthieu Biembongo        =  +0.90      112  |   -1.04 2716 |   +1.93  121 |   -0.22 1593 |  Western Ill.
1032  Christopher Kirkpatrick   =  +0.90      249  |   +0.96  731 |   -0.06 1744 |   +2.40 1356 |  Princeton
1033  Will McClendon            =  +0.89      192  |   +0.80  854 |   +0.09 1541 |   +4.49 1162 |  Pepperdine
1034  Brooklyn Hicks            =  +0.89      232  |   +0.09 1573 |   +0.80  747 |   +1.19 1463 |  CSUN
1035  Massamba Diop             =  +0.89      195  |   +0.86  811 |   +0.03 1622 |   +7.27  930 |  Gonzaga
1036  Grant Neal                =  +0.89      160  |   +0.45 1167 |   +0.44 1120 |   -3.18 1919 |  Bellarmine
1037  Tyus Parrish-Tillman      =  +0.89      210  |   +0.16 1474 |   +0.72  810 |   -0.76 1648 |  UC Riverside
1038  Christian Jones           =  +0.88      200  |   +0.50 1125 |   +0.38 1185 |  +13.58  497 |  Murray St.
1039  Sam Wright                =  +0.88      221  |   +1.01  684 |   -0.13 1832 |   +0.43 1539 |  Colgate
1040  Ashley Sims, II           =  +0.88      230  |   +0.26 1379 |   +0.62  914 |   -7.12 2273 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Aidan Hadaway             =  +0.88      161  |   -0.63 2377 |   +1.51  268 |   -1.24 1706 |  Green Bay
1042  Jurian Dixon              =  +0.88       83  |   +0.76  887 |   +0.12 1510 |  +20.06  194 |  Virginia
1043  Joshua Dalton             =  +0.87      248  |   +0.54 1093 |   +0.34 1236 |   -2.04 1797 |  Elon
1044  Tyrell Ward               =  +0.87       92  |   +0.83  838 |   +0.04 1606 |  +15.65  381 |  VCU
1045  Conrad Martinez           =  +0.87      141  |   +0.21 1432 |   +0.67  865 |  +14.16  461 |  High Point
1046  Ronnie Harrison           =  +0.87      217  |   +0.57 1068 |   +0.30 1290 |   +0.09 1563 |  Washington St.
1047  Moussa Konare             =  +0.87      137  |   -0.21 1927 |   +1.08  513 |   +1.76 1420 |  Western Ky.
1048  Braden Frager             =  +0.86      290  |   +1.02  676 |   -0.16 1871 |  +13.89  482 |  Nebraska
1049  Riley Jacobs              =  +0.86      294  |   +0.26 1375 |   +0.60  939 |   -4.90 2076 |  UMBC
1050  Ruben Dominguez           =  +0.86      169  |   -0.76 2495 |   +1.62  231 |  +11.42  644 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Buddy Hammer Jr.          =  +0.86      133  |   +0.03 1637 |   +0.83  713 |   +9.61  766 |  Akron
1052  Amadou Doumbia            =  +0.86      199  |   -0.10 1789 |   +0.96  608 |   +7.09  942 |  Arkansas St.
1053  KJ LaMonte                =  +0.86      240  |   +0.34 1300 |   +0.52 1026 |   -3.63 1957 |  Mercer
1054  Matas Buteliauskas        =  +0.86       74  |   -0.55 2288 |   +1.41  318 |   +1.77 1417 |  Buffalo
1055  Trevon Lewis              =  +0.85       91  |   +0.14 1495 |   +0.71  822 |  -11.36 2619 |  Texas Southern
1056  Jayce Nathaniel           =  +0.85      171  |   +0.44 1182 |   +0.41 1150 |   +6.03 1025 |  UIC
1057  Dellquan Warren           =  +0.85      176  |   +1.04  665 |   -0.19 1905 |   +5.95 1030 |  McNeese
1058  Bo Ogden                  =  +0.85      126  |   +0.11 1545 |   +0.74  794 |  +20.91  164 |  Texas
1059  CJ Beaumont               =  +0.85       87  |   +0.12 1528 |   +0.73  801 |  +11.09  660 |  Kennesaw St.
1060  Kevin Overton             =  +0.85      183  |   -0.47 2221 |   +1.32  369 |  +10.93  674 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jaen Chatman              =  +0.85       77  |   +1.00  695 |   -0.15 1857 |  +17.63  299 |  Rhode Island
1062  Bilal Abdur-Rahman        =  +0.85      155  |   -0.19 1906 |   +1.04  546 |   +0.78 1500 |  Alabama A&M
1063  Amarri Monroe             =  +0.84      185  |   +1.32  487 |   -0.48 2234 |   +9.08  809 |  Syracuse
1064  Chris Riddle              =  +0.84       92  |   +1.00  691 |   -0.16 1872 |   +1.18 1465 |  Toledo
1065  Jerrell Colbert           =  +0.84       95  |   +0.03 1630 |   +0.81  736 |   +8.90  825 |  McNeese
1066  Gabriel Landeira          =  +0.84      115  |   +0.62 1009 |   +0.22 1378 |  +12.50  566 |  Georgetown
1067  Orlando Lovejoy           =  +0.84      298  |   +0.34 1296 |   +0.50 1053 |   -1.41 1718 |  Green Bay
1068  Josh Pascarelli           =  +0.84      331  |   +0.09 1576 |   +0.75  785 |   +1.64 1432 |  Colorado St.
1069  Caden Powell              =  +0.84      169  |   +0.63 1001 |   +0.21 1394 |  +10.41  721 |  Baylor
1070  Luke Moore                =  +0.84      193  |   -0.04 1709 |   +0.88  677 |   -5.00 2083 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Abou Magassa              =  +0.84      127  |   +0.96  724 |   -0.13 1827 |   -0.76 1647 |  UNC Asheville
1072  Ladji Coulibaly           =  +0.84      115  |   +0.22 1413 |   +0.61  922 |  +12.89  534 |  Seattle U
1073  Devin Vanterpool          =  +0.83       91  |   -0.31 2042 |   +1.14  475 |  +10.46  716 |  Providence
1074  Cayden Vasko              =  +0.83       72  |   +0.58 1056 |   +0.25 1343 |  +14.72  427 |  UCF
1075  Cameron Lomax             =  +0.82      111  |   +1.66  302 |   -0.84 2590 |  +15.07  415 |  SMU
1076  Parker Friedrichsen       =  +0.82      133  |   +0.64  988 |   +0.18 1428 |   +7.68  906 |  Washington
1077  RJ Jones                  =  +0.82      121  |   +0.54 1088 |   +0.28 1304 |   +2.74 1321 |  Washington St.
1078  Jazz Gardner              =  +0.82      139  |   -0.22 1939 |   +1.04  541 |   +9.55  774 |  Saint Mary's (CA)
1079  Curtis Williams Jr.       =  +0.82      216  |   +0.13 1510 |   +0.69  836 |  +12.97  529 |  High Point
1080  Anton Bonke               =  +0.82      106  |   +0.10 1557 |   +0.72  816 |  +14.70  430 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Damien Mayo Jr.           =  +0.82      242  |   +1.39  445 |   -0.57 2326 |   +4.50 1159 |  Southern Ill.
1082  Jaxson Bell               =  +0.82       79  |   +0.21 1418 |   +0.60  936 |   +9.22  800 |  Furman
1083  Cobi Campbell             =  +0.81       88  |   +1.52  368 |   -0.70 2463 |   +6.33  994 |  Liberty
1084  Benicio Leons             =  +0.81      157  |   +0.13 1503 |   +0.68  851 |   -4.11 2012 |  Stonehill
1085  Matt Mayock               =  +0.81      256  |   +1.25  525 |   -0.44 2187 |   +0.77 1504 |  American
1086  Luke Gray                 =  +0.81      186  |   +0.43 1188 |   +0.37 1192 |   -1.58 1743 |  Oral Roberts
1087  Garret Dutro              =  +0.81      101  |   +0.42 1196 |   +0.38 1182 |   -1.68 1760 |  Montana
1088  Ben Shtolzberg            =  +0.80      137  |   +0.64  992 |   +0.17 1456 |  +15.01  417 |  Murray St.
1089  Kendall Campbell          =  +0.80      163  |   +0.40 1222 |   +0.40 1162 |   +4.86 1123 |  ETSU
1090  Reid Ducharme             =  +0.80      274  |   +0.85  818 |   -0.05 1732 |   +4.59 1145 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Dallas Gardner            =  +0.80      346  |   +0.78  876 |   +0.03 1631 |   +0.05 1565 |  Ga. Southern
1092  DeMarco Johnson           =  +0.80       73  |   +0.58 1054 |   +0.22 1384 |  +11.62  629 |  Marshall
1093  Emmanuel Okorafor         =  +0.80       99  |   +0.62 1017 |   +0.18 1436 |   +9.79  755 |  Wichita St.
1094  Trent Egbiremolen         =  +0.80      354  |   +1.12  601 |   -0.32 2063 |   +4.38 1170 |  Siena
1095  Josiah Cunningham         =  +0.80      198  |   +1.01  686 |   -0.21 1936 |   +7.32  927 |  Columbia
1096  Abdramane Siby            =  +0.79      125  |   +0.46 1156 |   +0.33 1238 |  +11.93  604 |  Syracuse
1097  Brandon Garrison          =  +0.79      198  |   +1.77  262 |   -0.97 2701 |   +5.40 1080 |  Alabama
1098  Clyde Walters             =  +0.79       92  |   -0.04 1711 |   +0.83  717 |  +12.23  584 |  Providence
1099  Austin Parks              =  +0.79      193  |   -0.09 1780 |   +0.87  680 |   +1.88 1403 |  Toledo
1100  Nolan Groves              =  +0.79      141  |   -1.49 3011 |   +2.27   64 |  +12.13  590 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Nikas Stuknys             =  +0.78      137  |   +0.67  960 |   +0.12 1508 |   +4.52 1157 |  UT Martin
1102  Dusan Makitan             =  +0.78      270  |   +1.48  398 |   -0.69 2453 |   +5.15 1102 |  Ohio
1103  Martay Barnes             =  +0.78      133  |   +0.51 1110 |   +0.27 1311 |  +15.51  391 |  Florida St.
1104  Michael Phillips II       =  +0.78      108  |   +0.35 1282 |   +0.43 1122 |  +17.92  282 |  Marquette
1105  Luka Savanovic            =  +0.78       94  |   +0.39 1236 |   +0.39 1171 |   +3.40 1260 |  Campbell
1106  Jalen Wilson              =  +0.78      150  |   -0.41 2153 |   +1.19  440 |   -3.69 1969 |  UNI
1107  Roor Akhuar               =  +0.78      174  |   -0.11 1813 |   +0.90  658 |   +7.83  897 |  Fordham
1108  Aidan Cammann             =  +0.78      154  |   +0.59 1041 |   +0.19 1423 |  +10.05  743 |  Stanford
1109  Ian Inman                 =  +0.78      198  |   +0.66  968 |   +0.12 1509 |   +6.27 1004 |  Colorado
1110  Ethan Taylor              =  +0.78      105  |   +0.35 1279 |   +0.43 1135 |  +14.06  474 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Brett Freeman             =  +0.78      140  |   -0.47 2220 |   +1.25  410 |   -1.66 1756 |  Tarleton St.
1112  Rolyns Aligbe             =  +0.78      153  |   -0.34 2077 |   +1.12  488 |  +10.97  671 |  Xavier
1113  Chandler Jackson          =  +0.77      240  |   +1.34  469 |   -0.57 2337 |   -9.90 2516 |  Milwaukee
1114  Jaylin Stewart            =  +0.77      113  |   +1.42  428 |   -0.65 2403 |   +6.28 1000 |  SMU
1115  Jaylen Harrell            =  +0.77      253  |   +2.25  131 |   -1.48 3036 |   -1.85 1779 |  Washington St.
1116  Rob Lee Jr.               =  +0.77      162  |   +0.36 1270 |   +0.41 1151 |   +5.90 1034 |  Western Mich.
1117  Dylan James               =  +0.77      215  |   -0.56 2292 |   +1.32  365 |  +19.15  221 |  George Washington
1118  Akai Fleming              =  +0.77       96  |   +0.51 1111 |   +0.26 1336 |  +15.31  398 |  Cincinnati
1119  Dante Censori-Hercules    =  +0.76      135  |   -0.09 1786 |   +0.86  692 |   +0.34 1549 |  Portland
1120  IJ Ezuma                  =  +0.76       76  |   -0.03 1690 |   +0.78  760 |   -4.75 2068 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Isaiah Sutherland         =  +0.75      171  |   +0.65  982 |   +0.11 1523 |   -1.26 1707 |  Green Bay
1122  Dasonte Bowen             =  +0.75      292  |   +1.02  677 |   -0.27 2002 |   +7.74  903 |  Penn St.
1123  Kyle Evans                =  +0.75      144  |   -0.29 2013 |   +1.04  542 |  +13.26  516 |  NC State
1124  Izan Almansa              =  +0.75      172  |   +0.02 1639 |   +0.73  805 |   +4.71 1134 |  Gonzaga
1125  Quante Berry              =  +0.75      213  |   +0.98  704 |   -0.24 1964 |  +11.46  641 |  Lamar University
1126  Dontrez Williams          =  +0.75      221  |   +0.58 1063 |   +0.17 1449 |   +2.82 1314 |  UNLV
1127  Ponce James               =  +0.74      198  |   -0.68 2422 |   +1.43  306 |   +7.28  929 |  N.C. A&T
1128  Siebe Ledegen             =  +0.74      228  |   +1.34  470 |   -0.60 2366 |   +5.33 1087 |  Ohio
1129  TJ Nadeau                 =  +0.74      264  |   +0.34 1289 |   +0.40 1165 |   +1.09 1471 |  Tulane
1130  Christian Martin          =  +0.74       83  |   +0.10 1556 |   +0.64  898 |   +5.39 1081 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Terrence Brown            =  +0.74      261  |   +0.42 1203 |   +0.32 1262 |   +5.32 1088 |  North Carolina
1132  Aidan Rice                =  +0.74      182  |   +0.03 1631 |   +0.70  826 |   +0.66 1516 |  UC Riverside
1133  Terrence Hayes Jr.        =  +0.74       73  |   +0.15 1490 |   +0.59  958 |  +10.52  708 |  Wright St.
1134  Josiah Shackelford        =  +0.74      244  |   +1.45  406 |   -0.72 2475 |   +4.43 1167 |  Bowling Green
1135  Tristan Burth             =  +0.74      184  |   -0.25 1977 |   +0.99  575 |   -1.37 1715 |  New Haven
1136  Sam Orme                  =  +0.74      177  |   +0.46 1157 |   +0.28 1307 |  +12.47  568 |  Nebraska
1137  Anthony Isaac Jr.         =  +0.73      189  |   +0.28 1355 |   +0.46 1103 |   +3.37 1265 |  Purdue Fort Wayne
1138  Solomon Ominu             =  +0.73      141  |   +0.08 1585 |   +0.65  876 |   -6.54 2223 |  LSU New Orleans
1139  Dallas Thomas             =  +0.72      208  |   +0.15 1483 |   +0.57  976 |   +4.77 1129 |  Clemson
1140  Elton James               =  +0.72      126  |   +1.03  668 |   -0.31 2051 |   +2.10 1386 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Jayden Dawson             =  +0.72      183  |   +0.04 1618 |   +0.68  849 |   +3.92 1210 |  Loyola Chicago
1142  AJ Clark                  =  +0.72       80  |   +0.27 1365 |   +0.46 1104 |   +3.60 1239 |  VMI
1143  Jhett Carter              =  +0.72      196  |   +1.23  536 |   -0.50 2271 |   -0.56 1628 |  Wofford
1144  Al Amadou                 =  +0.72       99  |   +1.38  449 |   -0.66 2418 |   -7.51 2312 |  Milwaukee
1145  Jimmy Oladokun Jr.        =  +0.72      221  |   -0.45 2203 |   +1.17  460 |   +2.20 1375 |  Rice
1146  Ryan Burbach              =  +0.72      152  |   -0.15 1857 |   +0.87  690 |   +4.61 1143 |  Cornell
1147  Zander Carter             =  +0.71      254  |   +0.80  855 |   -0.09 1776 |   +2.48 1348 |  Liberty
1148  Isaiah Mbeng              =  +0.71      178  |   +0.59 1043 |   +0.12 1501 |   -0.32 1603 |  Elon
1149  Harry Bates               =  +0.71      153  |   -0.75 2493 |   +1.47  287 |   -1.75 1771 |  Denver
1150  Xavier McKinney           =  +0.71      133  |   +1.56  350 |   -0.85 2605 |   -0.22 1595 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Rory Hawke                =  +0.71       94  |   +1.28  510 |   -0.57 2334 |  +13.58  496 |  Saint Mary's (CA)
1152  Antonio Dorn              =  +0.71      107  |   +0.63 1006 |   +0.08 1557 |  +12.87  537 |  Wake Forest
1153  Jason Clarke Jr.          =  +0.71      151  |   +0.17 1471 |   +0.54 1014 |   +2.17 1378 |  IU Indy
1154  Jamie Kaiser, Jr.         =  +0.70      308  |   +0.89  801 |   -0.18 1897 |   +3.74 1226 |  Richmond
1155  Pearson Carmichael        =  +0.70      209  |   +0.18 1452 |   +0.52 1033 |   +7.86  893 |  Boise St.
1156  Sean Pouedet              =  +0.70       89  |   -0.17 1881 |   +0.87  683 |   +6.79  960 |  CSU Bakersfield
1157  Noah Lewis                =  +0.70      123  |   +0.32 1317 |   +0.38 1188 |  +10.15  737 |  Wright St.
1158  Olivier Rioux             =  +0.70      141  |   +0.44 1173 |   +0.25 1339 |   +3.77 1223 |  UC Irvine
1159  Jackson Holt              =  +0.69      142  |   -0.01 1677 |   +0.70  829 |   -5.14 2099 |  Eastern Ky.
1160  Kai Shinholster           =  +0.69      121  |   -0.01 1675 |   +0.70  830 |   +4.36 1173 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Boogie Fland              =  +0.69      121  |   +0.41 1212 |   +0.28 1302 |   +3.92 1212 |  Florida
1162  Samuel Hincapie           =  +0.69      242  |   +0.20 1440 |   +0.49 1063 |   +1.40 1454 |  North Dakota
1163  Noah Feddersen            =  +0.69      243  |   -0.69 2431 |   +1.38  341 |   +4.94 1115 |  Colorado
1164  Jonas Nichols             =  +0.69      100  |   +1.14  590 |   -0.45 2199 |   +6.52  979 |  Houston Christian
1165  Gasper Kocevar            =  +0.69       84  |   -0.01 1683 |   +0.70  831 |   +8.08  874 |  Howard
1166  Danny Carbuccia           =  +0.68      223  |   -0.70 2445 |   +1.39  335 |   +2.96 1307 |  Massachusetts
1167  Jadis Jones               =  +0.68      151  |   -0.75 2492 |   +1.43  304 |  +10.83  680 |  Southern California
1168  Bruce Branch III          =  +0.68      256  |   -0.11 1801 |   +0.78  759 |  +11.57  634 |  BYU
1169  Maxim Logue               =  +0.67       87  |   -0.28 2005 |   +0.96  607 |   +5.01 1110 |  Memphis
1170  Bryce Quinet              =  +0.67      329  |   +0.73  917 |   -0.05 1734 |   +1.40 1453 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Evan Boisdur              =  +0.67      208  |   +0.21 1425 |   +0.46 1096 |   -1.19 1696 |  Abilene Christian
1172  Jeremy Clayville          =  +0.67      101  |   -0.31 2039 |   +0.98  583 |   -2.76 1873 |  Le Moyne
1173  Adam Harakow              =  +0.66      169  |   -0.18 1890 |   +0.84  707 |   +6.40  987 |  Western Mich.
1174  Erik Makke                =  +0.66      188  |   +1.23  535 |   -0.57 2325 |   +3.38 1263 |  SFA
1175  Ace Buckner               =  +0.66      311  |   +1.63  331 |   -0.96 2693 |   +3.54 1248 |  Clemson
1176  Cam Scott                 =  +0.66      271  |   +1.99  189 |   -1.33 2947 |   -0.93 1668 |  Temple
1177  Amon Dörries              =  +0.66      249  |   +2.06  174 |   -1.41 2995 |   +4.27 1185 |  Richmond
1178  K.J. Windham              =  +0.66      264  |   +0.80  856 |   -0.15 1852 |   +5.39 1082 |  James Madison
1179  Jeremy Foumena            =  +0.65      128  |   +0.65  983 |   +0.01 1648 |   +4.19 1190 |  UNLV
1180  Malachi Richmond          =  +0.65      171  |   +0.62 1008 |   +0.03 1621 |   -7.60 2318 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jasai Miles               =  +0.65      284  |   +0.40 1221 |   +0.25 1347 |   +4.49 1161 |  LMU (CA)
1182  Adriel Nyorha             =  +0.65      306  |   +0.78  868 |   -0.13 1829 |   +3.36 1266 |  Pacific
1183  Bryce Heard               =  +0.65      218  |   +0.06 1600 |   +0.59  956 |   +9.72  760 |  Wichita St.
1184  Fabian Flores             =  +0.65      159  |   -0.34 2081 |   +0.99  574 |  +13.04  526 |  DePaul
1185  Caden Symons              =  +0.65      255  |   +0.54 1091 |   +0.11 1522 |   +1.77 1418 |  Evansville
1186  Chendall Weaver           =  +0.64      171  |   +0.34 1293 |   +0.30 1282 |  +16.62  345 |  Houston
1187  Andrija Vukovic           =  +0.64       74  |   +1.10  618 |   -0.46 2211 |  +19.24  220 |  George Washington
1188  Chike Ndefo               =  +0.64      113  |   -1.89 3164 |   +2.53   36 |   +8.39  853 |  Towson
1189  Lazar Djokovic            =  +0.64      244  |   -0.26 1983 |   +0.90  656 |   +7.99  878 |  VCU
1190  Max Pikaar                =  +0.64      246  |   +0.92  772 |   -0.28 2018 |   +3.80 1220 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Jaden Tengan              =  +0.64      290  |   +2.04  178 |   -1.40 2994 |   -3.90 1991 |  Long Beach St.
1192  Khalil London             =  +0.64      239  |   +0.78  875 |   -0.14 1846 |  -12.67 2719 |  ULM
1193  Linus Holmstrom           =  +0.63      216  |   +0.65  976 |   -0.02 1686 |   +0.03 1567 |  Youngstown St.
1194  Jonas Boulefaa            =  +0.63      132  |   +0.47 1144 |   +0.16 1464 |  +13.18  520 |  Murray St.
1195  De'Ante Green             =  +0.63      248  |   +0.34 1288 |   +0.29 1297 |   +7.79  898 |  Tennessee Tech
1196  Tyler Wagner              =  +0.63      120  |   -0.18 1889 |   +0.81  733 |   +0.73 1507 |  North Dakota
1197  Noah Cleveland            =  +0.63      181  |   -0.36 2105 |   +0.99  576 |   +1.80 1411 |  Illinois St.
1198  Tyler Jackson             =  +0.63      109  |   +0.67  957 |   -0.04 1715 |   -9.17 2449 |  Hampton
1199  Jeff Nwankwo              =  +0.63      254  |   -0.12 1818 |   +0.75  790 |   +0.02 1569 |  Youngstown St.
1200  Triston Wilson            =  +0.63      283  |   +1.22  542 |   -0.59 2351 |   -6.17 2190 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jorke Aav                 =  +0.62      147  |   -0.42 2172 |   +1.05  540 |   +1.09 1473 |  Longwood
1202  Dominykas Daubaris        =  +0.62      119  |   +0.93  751 |   -0.31 2050 |   +8.14  869 |  California
1203  Stefanos Spartalis        =  +0.62      304  |   -0.63 2372 |   +1.25  408 |   -8.42 2375 |  Monmouth
1204  Jalin Holland             =  +0.62      219  |   -0.66 2397 |   +1.28  381 |   +5.48 1075 |  Colorado
1205  Blake Forrest             =  +0.62      198  |   +0.11 1537 |   +0.51 1047 |   -1.26 1708 |  Colgate
1206  Jamarion Davis-Fleming    =  +0.62      103  |   -0.82 2546 |   +1.44  303 |   +5.78 1050 |  Alabama
1207  Preston Fowler            =  +0.62      270  |   +1.22  540 |   -0.60 2361 |   +5.24 1092 |  James Madison
1208  Boden Williams            =  +0.62      249  |   +0.75  895 |   -0.13 1834 |   -3.39 1937 |  Oral Roberts
1209  Julius Thedford           =  +0.62      173  |   +0.86  812 |   -0.24 1978 |   +4.08 1197 |  Memphis
1210  Kameron Foman             =  +0.61      250  |   +0.61 1025 |   +0.00 1651 |   -6.84 2248 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Adlan Elamin              =  +0.61      115  |   +0.24 1399 |   +0.37 1198 |  +11.88  611 |  Cincinnati
1212  Khaman Maker              =  +0.61      155  |   -0.09 1782 |   +0.69  834 |   +7.26  931 |  Marshall
1213  Derrion Reid              =  +0.61      264  |   -0.08 1770 |   +0.68  843 |   +8.28  859 |  Oklahoma
1214  Kaleb Popotte             =  +0.61       83  |   -0.55 2285 |   +1.15  469 |   -5.54 2130 |  Chicago St.
1215  Elijah Mahi               =  +0.60      244  |   +0.89  792 |   -0.29 2022 |   +6.27 1003 |  Santa Clara
1216  Kiyan Anthony             =  +0.60      185  |   -0.08 1771 |   +0.68  846 |   +7.34  925 |  Syracuse
1217  Elmarko Jackson           =  +0.60      281  |   +1.48  394 |   -0.88 2625 |   +8.59  844 |  Georgetown
1218  Jaziah Harper             =  +0.60      161  |   +1.81  245 |   -1.21 2892 |   -2.65 1861 |  North Dakota St.
1219  Nic Codie                 =  +0.60      124  |   -0.91 2614 |   +1.51  269 |  +10.62  694 |  SMU
1220  Cole Certa                =  +0.60      304  |   +0.21 1433 |   +0.39 1174 |   +3.63 1234 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Trevian Carson            =  +0.60      104  |   +0.32 1312 |   +0.27 1310 |  +12.87  536 |  Cincinnati
1222  Brendan Coyle             =  +0.59      324  |   +0.63 1000 |   -0.04 1712 |   +3.61 1236 |  Siena
1223  Oliver Junker             =  +0.59      103  |   +0.39 1237 |   +0.20 1402 |   -1.16 1694 |  North Dakota St.
1224  Ryan Hunt                 =  +0.59      122  |   +0.70  938 |   -0.11 1804 |  +13.05  525 |  TCU
1225  Sean Logan                =  +0.59      276  |   -0.86 2576 |   +1.45  297 |   +5.08 1105 |  Saint Joseph's
1226  Dylan Darling             =  +0.59      291  |   -0.75 2491 |   +1.33  361 |  +10.03  744 |  Grand Canyon
1227  Harrison Beauchamp        =  +0.58      100  |   +1.08  629 |   -0.49 2256 |   -5.51 2129 |  Central Ark.
1228  Nehemiah Pollard          =  +0.58       94  |   +0.61 1030 |   -0.03 1692 |   +3.28 1275 |  Portland St.
1229  Braylon Wenger            =  +0.58      275  |   -0.29 2012 |   +0.87  685 |   +3.48 1254 |  Louisiana Tech
1230  Jake Holmes               =  +0.58      159  |   +0.97  723 |   -0.39 2133 |   -2.48 1845 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Kole Williams             =  +0.58      160  |   +0.33 1301 |   +0.24 1355 |   -3.19 1921 |  Le Moyne
1232  Jay Rodgers               =  +0.58       93  |   +0.24 1400 |   +0.34 1229 |  +10.54  704 |  Penn St.
1233  Jackson Rasmussen         =  +0.58       77  |   +0.21 1415 |   +0.36 1201 |  +18.37  259 |  Oregon St.
1234  Jibbe Sicking             =  +0.57      209  |   -0.94 2641 |   +1.52  265 |   +1.93 1395 |  Kansas City
1235  Lenny Anigbata            =  +0.57      229  |   +0.61 1027 |   -0.03 1701 |   +3.10 1296 |  Chattanooga
1236  Jahki Gupton              =  +0.57      121  |   +2.47   88 |   -1.90 3177 |   -6.80 2244 |  Norfolk St.
1237  Mekai Johnson             =  +0.57      111  |   -0.56 2293 |   +1.13  481 |   +6.06 1022 |  Saint Joseph's
1238  Jaiden Glover-Toscano     =  +0.57      284  |   -0.02 1687 |   +0.59  963 |   +6.06 1023 |  Saint Joseph's
1239  Bryson Lucas              =  +0.57      274  |   +1.67  300 |   -1.10 2805 |   -2.62 1858 |  FGCU
1240  Aaron Goldstein           =  +0.57      125  |   +1.07  631 |   -0.51 2274 |   +2.46 1350 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Rylie Marshall            =  +0.57       83  |   -0.10 1795 |   +0.67  862 |   -1.93 1783 |  Central Ark.
1242  Bryce Ruglass Dortch      =  +0.56      127  |   -0.21 1933 |   +0.78  764 |  +11.14  655 |  Notre Dame
1243  Zack Davidson             =  +0.56      178  |   +0.11 1541 |   +0.45 1105 |   +3.19 1284 |  Hawaii
1244  Kajus Kublickas           =  +0.56      239  |   -0.21 1928 |   +0.78  766 |   -0.81 1657 |  South Dakota
1245  Mohammad Habhab           =  +0.56      235  |   +0.13 1511 |   +0.43 1124 |   +3.06 1301 |  Eastern Mich.
1246  Diego Garavaglia          =  +0.56       80  |   +0.76  889 |   -0.19 1912 |  +14.01  475 |  Rutgers
1247  Evan Stinson              =  +0.56      175  |   -0.58 2315 |   +1.14  478 |   +4.37 1171 |  Stanford
1248  Milhan Charles            =  +0.56      124  |   +0.47 1145 |   +0.09 1544 |   +6.11 1018 |  Fla. Atlantic
1249  Paulius Narvilas          =  +0.56      248  |   +0.88  803 |   -0.32 2062 |   +2.12 1383 |  VMI
1250  Malachi Johnson           =  +0.56      230  |   +0.36 1275 |   +0.21 1396 |   -5.34 2115 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Ayden Johnson             =  +0.56      267  |   -0.05 1729 |   +0.61  928 |   -0.69 1641 |  Merrimack
1252  Terrance Arceneaux        =  +0.56      145  |   +0.36 1269 |   +0.20 1407 |  +16.33  354 |  George Washington
1253  Jayden Riley              =  +0.56       86  |   +0.13 1515 |   +0.43 1127 |   -2.32 1831 |  SIUE
1254  Jarne Elouna Eyenga       =  +0.56      130  |   +1.33  476 |   -0.78 2525 |   +1.73 1422 |  Rice
1255  Arturo Dean               =  +0.56      260  |   +0.39 1240 |   +0.17 1453 |   +4.95 1114 |  UCF
1256  Jayden Pretty             =  +0.55      111  |   +0.18 1455 |   +0.37 1194 |   +0.77 1503 |  South Carolina St.
1257  Jay Tyler                 =  +0.55      196  |   +0.39 1233 |   +0.16 1459 |   +3.07 1300 |  Louisiana Tech
1258  Gediminas Alisas          =  +0.55      170  |   +1.56  353 |   -1.00 2722 |   +3.29 1273 |  SFA
1259  Sean Jones                =  +0.55      317  |   -0.17 1876 |   +0.72  820 |   -1.38 1717 |  Toledo
1260  Chase Martin              =  +0.55      162  |   -0.13 1840 |   +0.68  844 |   -0.66 1638 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jonathan Sanderson        =  +0.55      170  |   +0.65  977 |   -0.10 1795 |   +8.46  850 |  Notre Dame
1262  Mitchell Taylor           =  +0.55      154  |   -0.53 2265 |   +1.08  519 |   +0.26 1555 |  South Carolina St.
1263  Lance Waddles             =  +0.55      293  |   +1.60  337 |   -1.05 2754 |   -0.24 1596 |  Campbell
1264  Tyler Harris              =  +0.55       84  |   -0.89 2601 |   +1.44  301 |   +5.85 1038 |  UNLV
1265  Isaiah Howard             =  +0.55      281  |   -0.11 1800 |   +0.65  875 |   -2.71 1869 |  Grambling
1266  Petar Majstorovic         =  +0.54      235  |   +0.66  969 |   -0.12 1810 |   +2.53 1339 |  Pepperdine
1267  Felipe Quinones           =  +0.54      290  |   +1.58  345 |   -1.03 2746 |   +3.18 1286 |  Fla. Atlantic
1268  Tai Turnage               =  +0.54      211  |   +0.89  789 |   -0.35 2095 |   -1.99 1789 |  Quinnipiac
1269  Makhan Diouf              =  +0.54      160  |   -0.31 2044 |   +0.85  695 |   -2.23 1821 |  Lindenwood
1270  Tylis Jordan              =  +0.54      315  |   +1.75  270 |   -1.21 2882 |   +6.70  970 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Chandler Watts            =  +0.54      143  |   +0.29 1347 |   +0.25 1345 |   -2.80 1879 |  Southern Miss.
1272  Douglas Langford          =  +0.54      180  |   +0.32 1322 |   +0.22 1374 |   +5.96 1029 |  Columbia
1273  Jalyn Collingwood         =  +0.54       90  |   +0.21 1427 |   +0.33 1243 |   +8.97  821 |  Mississippi St.
1274  Precious Idiaru           =  +0.54      230  |   +0.94  746 |   -0.40 2145 |   +0.29 1553 |  IU Indy
1275  Mouhamed Sylla            =  +0.54      159  |   +0.21 1423 |   +0.32 1254 |   +9.79  756 |  West Virginia
1276  Ryan Lafferty             =  +0.53      139  |   -0.06 1746 |   +0.60  949 |   +0.35 1547 |  Idaho
1277  Landon Vanderwarker       =  +0.53      114  |   -0.92 2625 |   +1.45  295 |   +1.79 1413 |  Kent St.
1278  Maruan Cicic              =  +0.53      122  |   +1.05  649 |   -0.52 2286 |   -1.55 1738 |  Green Bay
1279  Jason Fontenet II         =  +0.53      241  |   +0.40 1227 |   +0.13 1496 |  +12.14  588 |  Rhode Island
1280  Alonzo Clawson-Smith      =  +0.53      199  |   +0.75  899 |   -0.22 1943 |   -8.11 2358 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Krisnan-Cole Ioane        =  +0.53      137  |   -0.13 1839 |   +0.66  869 |   -7.28 2287 |  UIW
1282  TJ Power                  =  +0.53      367  |   +0.51 1114 |   +0.01 1640 |   +1.88 1404 |  Penn
1283  Sayon Keita               =  +0.52      189  |   +0.67  956 |   -0.14 1848 |   +4.52 1155 |  North Carolina
1284  Martin Giant              =  +0.52      103  |   +0.98  709 |   -0.45 2204 |   -0.67 1639 |  UNC Greensboro
1285  Gerard O'Keefe            =  +0.52      292  |   +0.19 1447 |   +0.33 1241 |   +4.94 1116 |  Columbia
1286  Christophe Pare           =  +0.52       99  |   -0.83 2552 |   +1.35  353 |   -6.04 2180 |  UIW
1287  Deywilk Tavarez           =  +0.52      124  |   +1.13  598 |   -0.61 2374 |   -3.93 1993 |  Hofstra
1288  Oskar Giltay              =  +0.52      134  |   -0.43 2180 |   +0.95  611 |   +9.55  776 |  UConn
1289  Eric Michaels             =  +0.52      197  |   -0.21 1919 |   +0.73  802 |   +0.22 1557 |  American
1290  Tianhao (Howie) Wu        =  +0.52      124  |   +0.26 1368 |   +0.25 1340 |  -14.59 2838 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jameel Brown              =  +0.52      139  |   -0.88 2589 |   +1.40  325 |   +4.55 1150 |  Delaware
1292  Oliver Kanden             =  +0.52      107  |   +1.39  440 |   -0.88 2623 |   +2.25 1372 |  Pepperdine
1293  Marcus Kell               =  +0.51      232  |   +0.64  984 |   -0.13 1828 |   +5.52 1072 |  Furman
1294  Ethan Croley              =  +0.51      251  |   +1.49  384 |   -0.98 2708 |   -2.73 1870 |  Jacksonville St.
1295  Eren Banks                =  +0.51      179  |   +0.35 1283 |   +0.16 1460 |   +0.00 1573 |  App State
1296  Gage Lattimore            =  +0.51      119  |   -0.11 1804 |   +0.62  915 |   +3.07 1299 |  James Madison
1297  Chad Cook                 =  +0.51      114  |   -1.26 2879 |   +1.77  172 |   +3.52 1250 |  Richmond
1298  Sean Cusano               =  +0.51      114  |   +1.10  620 |   -0.59 2354 |   +4.57 1147 |  Chattanooga
1299  Dillon Watt               =  +0.51      246  |   +0.24 1398 |   +0.26 1324 |   -0.33 1605 |  Army West Point
1300  LaDricus Pittman          =  +0.50      237  |   +0.73  914 |   -0.23 1955 |   -0.48 1622 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Darius Adams              =  +0.50      175  |   -0.06 1752 |   +0.57  980 |  +12.46  569 |  NC State
1302  Davis Fogle               =  +0.50      277  |   +0.31 1329 |   +0.19 1413 |   +4.69 1135 |  Gonzaga
1303  Alon Michaeli             =  +0.50      131  |   -0.17 1878 |   +0.67  860 |   +7.84  895 |  Saint Louis
1304  Brandon Jennings          =  +0.50      220  |   +1.45  412 |   -0.95 2679 |   +6.84  956 |  VCU
1305  Kai Rogers                =  +0.50      166  |   -0.30 2034 |   +0.80  745 |   +6.47  982 |  Oklahoma
1306  Jon Mekonnen              =  +0.50      227  |   +1.44  416 |   -0.94 2678 |   +5.23 1094 |  South Dakota St.
1307  Brady MacAdams            =  +0.50       99  |   -0.34 2072 |   +0.83  712 |   +2.38 1361 |  Marist
1308  Mikah Ballew              =  +0.49      214  |   +0.88  806 |   -0.39 2131 |   -0.44 1615 |  CSUN
1309  Kris Parker               =  +0.49      146  |   -1.14 2807 |   +1.63  220 |   +8.51  847 |  Kennesaw St.
1310  Spencer Ahrens            =  +0.49      294  |   +1.81  247 |   -1.31 2941 |   +6.19 1011 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jaylen Alexander          =  +0.49      190  |   -1.47 3000 |   +1.96  116 |   -1.03 1682 |  Kansas St.
1312  Cameron Fens              =  +0.49       75  |   +0.24 1396 |   +0.24 1354 |   +9.02  813 |  North Carolina
1313  David Terrell Jr.         =  +0.48      226  |   -0.11 1802 |   +0.59  959 |  +11.02  667 |  SMU
1314  Chansey Willis Jr.        =  +0.48      220  |   +0.40 1223 |   +0.08 1560 |   -1.07 1686 |  Kent St.
1315  Louie Semona              =  +0.48      104  |   +0.80  857 |   -0.32 2058 |   +2.85 1311 |  Illinois St.
1316  Kaiden Bailey             =  +0.48      104  |   +0.44 1178 |   +0.04 1610 |  +11.68  626 |  Georgia Tech
1317  Augustus Gerhart          =  +0.48      218  |   +0.41 1213 |   +0.07 1574 |   +3.21 1281 |  Penn
1318  Devon Pryor               =  +0.48      225  |   -0.15 1850 |   +0.62  910 |   -2.30 1827 |  UTRGV
1319  Jayden Harrington         =  +0.48      111  |   -0.79 2520 |   +1.27  395 |   -1.12 1691 |  Colgate
1320  Isaac Celiscar            =  +0.47      212  |   -0.12 1815 |   +0.59  960 |   +9.55  773 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Elijah Gertrude           =  +0.47      196  |   -0.07 1764 |   +0.54 1012 |  +13.19  518 |  Virginia
1322  Cam Thrower               =  +0.46      130  |   +0.38 1245 |   +0.08 1559 |   -0.99 1677 |  Elon
1323  Marqui Worthy             =  +0.46      242  |   +1.11  609 |   -0.65 2404 |   +4.97 1113 |  San Diego
1324  Okku Federiko             =  +0.46      250  |   +0.03 1634 |   +0.43 1126 |   -0.14 1586 |  Northwestern
1325  Tyrin Jones               =  +0.46      324  |   +1.07  637 |   -0.60 2370 |   +0.16 1561 |  UNLV
1326  Tom Stoiber               =  +0.46       78  |   -0.66 2398 |   +1.13  480 |  +10.66  691 |  Davidson
1327  Cade Bennett              =  +0.46      160  |   +1.18  564 |   -0.72 2478 |   -3.81 1981 |  Northern Ariz.
1328  Mikehi Williams           =  +0.46      179  |   +0.92  768 |   -0.46 2212 |   +3.51 1252 |  Cornell
1329  Wei Lin                   =  +0.46      130  |   +0.70  935 |   -0.24 1976 |   +4.63 1141 |  Oregon
1330  Armon Almuttar            =  +0.46       89  |   -0.09 1777 |   +0.54 1009 |   -4.01 2003 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Andrew Osasuyi            =  +0.46       95  |   -0.30 2024 |   +0.75  781 |   +7.23  933 |  Georgia
1332  Ethan Elliott             =  +0.46      116  |   -0.18 1896 |   +0.64  893 |   +4.46 1163 |  Northern Ky.
1333  Logan Duncomb             =  +0.45      281  |   +1.71  283 |   -1.26 2916 |  +11.11  658 |  Notre Dame
1334  Phat Phat Brooks          =  +0.45      252  |   +1.19  560 |   -0.74 2495 |   -4.49 2047 |  Central Mich.
1335  Luke Skaljac              =  +0.45      182  |   +0.32 1321 |   +0.13 1494 |   +6.36  991 |  Miami (OH)
1336  Angelo Brizzi             =  +0.45       85  |   +0.36 1262 |   +0.09 1549 |   +9.01  816 |  North Carolina
1337  Connor Dubsky             =  +0.45      198  |   +1.43  423 |   -0.98 2709 |   -3.09 1910 |  UNC Asheville
1338  Jordan Pyke               =  +0.44      278  |   +0.93  749 |   -0.49 2254 |   +7.93  883 |  Arkansas St.
1339  Kevin Paul Jr.            =  +0.44      137  |   +0.47 1149 |   -0.03 1695 |   +0.95 1483 |  Alabama A&M
1340  Dominic Pangonis          =  +0.44      111  |   +0.63  998 |   -0.19 1910 |  +11.51  639 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Terry McMorris            =  +0.44      192  |   -0.35 2090 |   +0.79  755 |   +3.55 1247 |  San Diego
1342  Malick Kordel             =  +0.44      131  |   +0.12 1535 |   +0.32 1255 |   +9.17  803 |  Minnesota
1343  Evan Ashe                 =  +0.44      174  |   +0.21 1428 |   +0.23 1370 |   -1.15 1693 |  Binghamton
1344  Jaeden Roberts            =  +0.44      185  |   +0.30 1334 |   +0.14 1486 |   -2.90 1891 |  Western Caro.
1345  Charles Johnston          =  +0.44      238  |   +1.51  375 |   -1.07 2780 |   +4.84 1125 |  Furman
1346  Timoty van der Knaap      =  +0.43      175  |   -1.06 2744 |   +1.50  272 |   -2.38 1835 |  Bradley
1347  Sam Walters               =  +0.43      185  |   +0.47 1148 |   -0.04 1706 |   -2.78 1876 |  Troy
1348  Dallas Hobbs              =  +0.43      206  |   +0.16 1475 |   +0.27 1315 |   +0.56 1523 |  Rice
1349  Isaiah Chappell           =  +0.43      246  |   +0.21 1416 |   +0.22 1386 |   +3.59 1240 |  UC Davis
1350  Jayden Williams           =  +0.43       72  |   -0.03 1697 |   +0.46 1099 |  -12.78 2726 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Tyler Behrend             =  +0.43      155  |   +0.39 1235 |   +0.04 1613 |   +9.40  787 |  Grand Canyon
1352  Jamier Jones              =  +0.42      206  |   +0.22 1410 |   +0.20 1406 |  +11.05  665 |  Missouri
1353  Chace Holley              =  +0.42      169  |   -0.63 2373 |   +1.05  534 |   +3.97 1202 |  San Diego
1354  Shane Blakeney            =  +0.42      129  |   +0.43 1189 |   -0.01 1677 |  +11.07  662 |  South Carolina
1355  Jean Lafleur              =  +0.42       91  |   -0.13 1833 |   +0.55 1008 |  -13.21 2756 |  ULM
1356  Hudson Scroggins          =  +0.42       73  |   +0.69  943 |   -0.28 2016 |   +2.82 1313 |  Valparaiso
1357  Owen Bronston, Jr.        =  +0.41      134  |   +0.17 1466 |   +0.24 1358 |   -3.28 1927 |  Cleveland St.
1358  Mike Broxton jr           =  +0.41      118  |   +0.66  967 |   -0.25 1982 |   -1.84 1777 |  UTSA
1359  Kai Simpson               =  +0.41      245  |   +0.11 1547 |   +0.30 1285 |   -7.06 2269 |  Northwestern St.
1360  Caden Bell                =  +0.41      212  |   +0.39 1232 |   +0.02 1637 |   -2.93 1894 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Kristian Gonzalez         =  +0.41      216  |   +0.53 1097 |   -0.12 1822 |   -0.72 1644 |  Idaho
1362  LJ Hackman                =  +0.41      189  |   +0.73  910 |   -0.33 2066 |   -1.22 1702 |  Western Ky.
1363  Mookie Cook               =  +0.41      185  |   +0.61 1026 |   -0.20 1927 |   +4.24 1187 |  San Jose St.
1364  Jeremy Elyzee             =  +0.41      288  |   +1.41  435 |   -1.00 2723 |   +2.80 1317 |  UAB
1365  Christian King            =  +0.41      172  |   +0.97  719 |   -0.57 2328 |   -0.36 1608 |  Montana St.
1366  Marcus Adams Jr.          =  +0.40       99  |   -0.79 2524 |   +1.20  436 |   +0.43 1538 |  Hawaii
1367  Erich Harding             =  +0.40      162  |   -1.11 2782 |   +1.51  266 |   +3.51 1251 |  Marshall
1368  Tristan Vukotic           =  +0.40       87  |   +0.46 1162 |   -0.06 1740 |   +3.09 1298 |  Rice
1369  Jonathan Griman           =  +0.40      102  |   -0.11 1810 |   +0.51 1041 |   +6.72  969 |  Arizona St.
1370  Trap Johnson              =  +0.39      265  |   -0.23 1953 |   +0.63  904 |   +1.32 1456 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Luke Jack                 =  +0.39      125  |   -0.67 2404 |   +1.06  531 |   -5.71 2156 |  Lipscomb
1372  Bradley Floyd             =  +0.39      140  |   -1.02 2702 |   +1.41  317 |   -4.69 2062 |  Austin Peay
1373  Jayden Harris             =  +0.39      259  |   +0.47 1150 |   -0.08 1771 |   -0.02 1578 |  UMass Lowell
1374  Jordan Watford            =  +0.39      293  |   +1.68  294 |   -1.29 2933 |   -3.33 1931 |  Queens (NC)
1375  Marin Petkov              =  +0.39      101  |   -0.33 2064 |   +0.72  814 |   +3.56 1245 |  Ohio
1376  Greg Jones                =  +0.38      235  |   +0.60 1038 |   -0.21 1935 |   -1.45 1721 |  American
1377  Hudson Mayes              =  +0.38      214  |   +1.11  607 |   -0.73 2489 |   +8.77  832 |  New Mexico
1378  Kevon Vanderhorst         =  +0.38      356  |   -0.94 2643 |   +1.32  366 |   +0.02 1570 |  Iona
1379  Shaun Wysocki             =  +0.38      287  |   +0.01 1659 |   +0.37 1199 |   -3.76 1978 |  Denver
1380  Landon Clark              =  +0.37      246  |   +0.48 1140 |   -0.11 1799 |   +0.62 1518 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  BJ Ranson                 =  +0.37      285  |   -0.30 2020 |   +0.67  863 |   +4.63 1142 |  Saint Joseph's
1382  Matija Samar              =  +0.37      149  |   +0.99  701 |   -0.62 2379 |   +2.92 1309 |  Kansas City
1383  Mason Jones               =  +0.37      239  |   -0.96 2660 |   +1.33  362 |   -4.71 2065 |  Ball St.
1384  Todd Jones Jr.            =  +0.37       74  |   +0.37 1255 |   -0.00 1659 |   -1.54 1736 |  Louisiana
1385  Aaron Ekwere              =  +0.37      248  |   -0.18 1886 |   +0.55 1004 |   -2.69 1865 |  The Citadel
1386  Tijan Saine Jr.           =  +0.37      267  |   +0.92  762 |   -0.55 2310 |   +2.66 1327 |  FIU
1387  HARRY.BEAUCHAMP           =  +0.37       74  |   -0.04 1707 |   +0.41 1157 |   -3.71 1973 |  Central Ark.
1388  Michael Belle             =  +0.37      144  |   +0.37 1258 |   -0.00 1660 |   +6.89  953 |  VCU
1389  Damarion Winston          =  +0.36      109  |   -1.14 2808 |   +1.51  270 |   -2.99 1899 |  A&M-Corpus Christi
1390  Sebastian Mack            =  +0.36      280  |   +0.42 1204 |   -0.06 1738 |   +0.73 1508 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Elias Obenyah             =  +0.36      123  |   -0.03 1691 |   +0.39 1179 |   +3.92 1211 |  Stanford
1392  Elijah Brooks             =  +0.36      177  |   +0.26 1380 |   +0.10 1527 |   -1.73 1769 |  FGCU
1393  Mathieu Grujicic          =  +0.36      253  |   +0.19 1448 |   +0.17 1457 |   -1.94 1784 |  Radford
1394  Benny Gealer              =  +0.36      211  |   +0.28 1352 |   +0.08 1566 |   +5.06 1106 |  UIC
1395  Pace Prosser              =  +0.36      375  |   +1.31  490 |   -0.96 2686 |   +3.24 1277 |  Siena
1396  Izaiah Pasha              =  +0.36      178  |   -0.13 1830 |   +0.48 1067 |   +5.61 1065 |  Duquesne
1397  CJ Jones                  =  +0.36      266  |   -0.53 2268 |   +0.89  663 |   +1.97 1392 |  Pacific
1398  Tre Powell                =  +0.36      110  |   +0.92  764 |   -0.57 2324 |  -10.87 2581 |  Alabama St.
1399  Joshua Skinner            =  +0.36      146  |   -1.33 2929 |   +1.68  199 |   -7.96 2347 |  LIU
1400  Nedas Raupelis            =  +0.36      165  |   +0.62 1007 |   -0.27 2006 |  +10.09  740 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Tajuan Simpkins           =  +0.35      202  |   +1.52  366 |   -1.17 2854 |   +7.57  910 |  Mississippi St.
1402  Trey Williams Jr          =  +0.35      131  |   +0.06 1599 |   +0.29 1295 |   +0.93 1486 |  Missouri St.
1403  Jaxson Ford               =  +0.35      146  |   -0.30 2027 |   +0.65  881 |   -5.63 2146 |  East Texas A&M
1404  Federico Grani            =  +0.35       97  |   -0.03 1692 |   +0.38 1190 |  +11.07  663 |  New Mexico
1405  Zach Kinziger             =  +0.35      117  |   +0.78  877 |   -0.43 2175 |   +5.57 1068 |  Wisconsin
1406  Darius Ratliff            =  +0.35      212  |   +0.45 1170 |   -0.10 1794 |  +14.66  438 |  Southern California
1407  Manie Joses               =  +0.34       94  |   -0.56 2296 |   +0.90  654 |   +1.68 1427 |  Hawaii
1408  Cole Cloer                =  +0.34      219  |   +0.10 1560 |   +0.24 1359 |   +2.58 1335 |  Alabama
1409  Josiah Moore              =  +0.34      243  |   +0.11 1549 |   +0.23 1367 |   +1.27 1457 |  Tulane
1410  JT Pettigrew              =  +0.34      230  |   +0.44 1181 |   -0.10 1792 |   +1.92 1399 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Dominykas Pleta           =  +0.34      161  |   -0.17 1880 |   +0.51 1044 |  +11.22  651 |  Iowa St.
1412  Victor Okojie             =  +0.33      311  |   +0.29 1343 |   +0.04 1608 |   +0.12 1562 |  UMass Lowell
1413  Anton Strelnikov          =  +0.33      135  |   +0.20 1435 |   +0.13 1497 |   +1.77 1419 |  Dartmouth
1414  Karl Poom                 =  +0.33      148  |   +1.04  663 |   -0.71 2468 |   -4.41 2039 |  North Dakota St.
1415  Issac Williamson          =  +0.33      188  |   -1.13 2797 |   +1.46  289 |   -0.21 1592 |  UNLV
1416  Tristan Hankins           =  +0.33      252  |   +0.57 1070 |   -0.24 1973 |   +0.97 1478 |  UT Arlington
1417  Alier Maluk               =  +0.33      130  |   +0.63 1002 |   -0.30 2041 |   +4.54 1152 |  McNeese
1418  Kam Burton                =  +0.33      236  |   +1.80  250 |   -1.47 3032 |   -0.21 1591 |  La Salle
1419  Ryan Mela                 =  +0.32      191  |   -0.23 1949 |   +0.55  995 |   +1.65 1431 |  Providence
1420  Malik Shackleford         =  +0.32       83  |   +0.73  918 |   -0.40 2146 |  -12.86 2736 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Avery Thomas II           =  +0.32      191  |   -0.29 2015 |   +0.61  918 |   +5.67 1061 |  Kennesaw St.
1422  Luke Rasmussen            =  +0.32      229  |   -0.20 1913 |   +0.53 1023 |   +3.68 1231 |  Marshall
1423  Tiefing Diawara           =  +0.32       91  |   +1.17  576 |   -0.85 2599 |  +10.08  741 |  South Fla.
1424  Dwayne Pierce             =  +0.32      258  |   +0.23 1407 |   +0.10 1535 |   -4.63 2060 |  Grambling
1425  EJ Vernon                 =  +0.32      155  |   -0.71 2448 |   +1.03  551 |   +2.07 1387 |  Boston U.
1426  John Bol                  =  +0.32      209  |   -0.09 1779 |   +0.41 1158 |   +6.27 1002 |  UCF
1427  Jaiden Martin             =  +0.32      157  |   +0.81  852 |   -0.49 2248 |   +2.61 1330 |  Eastern Mich.
1428  Vice Zanki                =  +0.31       99  |   +0.18 1462 |   +0.14 1488 |   -0.06 1579 |  La Salle
1429  Michael Madueme           =  +0.31      165  |   -1.05 2727 |   +1.36  349 |   +5.15 1101 |  Columbia
1430  Preston Turner            =  +0.31      134  |   -1.14 2806 |   +1.45  293 |   -0.39 1609 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Aidan McDowell            =  +0.31      222  |   -0.03 1693 |   +0.34 1233 |   -5.61 2145 |  Sam Houston
1432  Jacob McFarland           =  +0.31       79  |   +0.60 1036 |   -0.29 2024 |   +3.84 1218 |  Pacific
1433  Ethan Simmon              =  +0.31      147  |   -1.18 2829 |   +1.48  275 |   +6.30  996 |  Stony Brook
1434  Bailey Nunn               =  +0.31      167  |   +0.34 1297 |   -0.03 1696 |   +3.75 1225 |  Cal St. Fullerton
1435  Cale Barclay              =  +0.31      190  |   +0.42 1205 |   -0.11 1802 |   -9.07 2439 |  Southern Utah
1436  Kyle Waltz                =  +0.30      145  |   +1.09  625 |   -0.78 2533 |   +6.67  971 |  Miami (OH)
1437  Joshua Obiora             =  +0.30      279  |   +0.64  989 |   -0.34 2080 |   -0.97 1674 |  Delaware St.
1438  Saliou Niang              =  +0.30      256  |   +0.45 1169 |   -0.15 1863 |  +13.85  484 |  LSU
1439  Ethan Lin                 =  +0.30      197  |   +0.98  703 |   -0.69 2451 |   +2.26 1370 |  Penn
1440  Kerem Konan               =  +0.29      242  |   +0.16 1478 |   +0.13 1491 |   +4.31 1178 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Terron Garrett            =  +0.29      197  |   +0.74  909 |   -0.45 2193 |   +2.13 1382 |  Valparaiso
1442  Mike Williams III         =  +0.29       83  |   -0.67 2407 |   +0.96  601 |   +3.89 1216 |  Tulsa
1443  Jabez Jenkins             =  +0.29      213  |   -0.67 2412 |   +0.96  606 |   +1.50 1442 |  Belmont
1444  Japhet Moupadele          =  +0.28      162  |   -0.27 1997 |   +0.55  993 |   -2.26 1822 |  Youngstown St.
1445  Isaiah Malone             =  +0.28      160  |   +0.75  891 |   -0.47 2229 |   +3.10 1297 |  UCF
1446  Cian Medley               =  +0.28      314  |   -0.23 1948 |   +0.51 1045 |   +2.80 1316 |  East Carolina
1447  Noah Mendy                =  +0.28      202  |   +0.58 1052 |   -0.30 2042 |   +3.46 1255 |  FIU
1448  Chase Walker              =  +0.28      148  |   +1.78  254 |   -1.50 3045 |   +0.81 1496 |  Illinois St.
1449  Sheek Pearson             =  +0.27      103  |   +0.29 1349 |   -0.01 1676 |   +9.47  781 |  Saint Louis
1450  Justin Bolis              =  +0.27      240  |   +0.44 1186 |   -0.16 1876 |   -7.13 2276 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Oliver Kullamäe           =  +0.27      172  |   +0.45 1165 |   -0.18 1896 |   +4.65 1138 |  San Jose St.
1452  Dhani Miller              =  +0.27      190  |   -0.61 2357 |   +0.89  670 |   -1.23 1703 |  Kent St.
1453  Alexander Leeth           =  +0.27      122  |   -0.44 2186 |   +0.71  824 |   -0.25 1597 |  Rice
1454  Vasileious Pourlidas      =  +0.27      116  |   +0.46 1158 |   -0.19 1906 |   +6.61  977 |  N.C. A&T
1455  Tanner Hayhurst           =  +0.27      193  |   -0.72 2458 |   +0.99  579 |   +3.73 1227 |  Western Mich.
1456  Victory Onuetu            =  +0.27       99  |   -1.28 2892 |   +1.54  250 |   +5.80 1046 |  Wisconsin
1457  Johnny Kinziger           =  +0.27      282  |   +0.62 1020 |   -0.35 2094 |   -0.27 1598 |  Illinois St.
1458  Jaden Steppe              =  +0.26      172  |   +0.75  894 |   -0.49 2242 |   -0.90 1664 |  Montana St.
1459  Jackson Holcombe          =  +0.26      217  |   -0.76 2500 |   +1.03  553 |   +2.38 1359 |  Utah
1460  Ty-Laur Johnson           =  +0.26      208  |   -0.28 2003 |   +0.54 1017 |   -4.23 2023 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Carlos Varela             =  +0.26      222  |   -0.81 2537 |   +1.07  523 |   -5.79 2159 |  UMBC
1462  Chris Morgan              =  +0.26      145  |   +0.30 1336 |   -0.04 1709 |   +2.73 1322 |  Purdue Fort Wayne
1463  Kaseem Watson             =  +0.26      291  |   -0.22 1940 |   +0.48 1069 |   +3.16 1288 |  East Carolina
1464  Jerry Easter II           =  +0.26       73  |   +0.27 1364 |   -0.01 1674 |   -0.43 1614 |  Oregon
1465  Christopher Parker        =  +0.25      132  |   -1.17 2823 |   +1.42  309 |   -3.33 1932 |  South Carolina St.
1466  Oskar Stumer              =  +0.25      233  |   -0.07 1759 |   +0.32 1261 |   -3.60 1955 |  Denver
1467  Donovan Williams Jr.      =  +0.25       92  |   +1.06  647 |   -0.81 2562 |   +9.13  804 |  Georgia
1468  Jamarion Batemon          =  +0.24      210  |   -0.05 1719 |   +0.29 1296 |  +12.20  585 |  Iowa St.
1469  Hamad Mousa               =  +0.24      229  |   +0.72  924 |   -0.48 2236 |   -8.28 2364 |  Cal Poly
1470  Jaylen Thompson           =  +0.24      178  |   -0.68 2420 |   +0.92  636 |   +1.58 1437 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Tristen Guillouette       =  +0.24       81  |   +0.49 1130 |   -0.25 1986 |   -0.45 1619 |  FGCU
1472  Will Feagles              =  +0.24      119  |   +0.73  920 |   -0.49 2245 |   +1.70 1426 |  William & Mary
1473  Anthony Parker            =  +0.24      261  |   -0.51 2253 |   +0.75  787 |   -1.67 1759 |  Delaware St.
1474  Nes Emeneke               =  +0.24      123  |   -0.62 2362 |   +0.85  698 |   +1.78 1414 |  UC Irvine
1475  Ty'Reek Coleman           =  +0.23      131  |   +0.72  922 |   -0.49 2249 |  +12.86  540 |  Iowa
1476  Edward Onyia              =  +0.23      169  |   -0.23 1946 |   +0.46 1101 |   -1.18 1695 |  Marist
1477  Filip Malesevic           =  +0.23       82  |   +0.58 1057 |   -0.35 2090 |  +14.32  455 |  Arizona St.
1478  Jaylen Fenner             =  +0.23      287  |   -0.19 1902 |   +0.42 1143 |   +2.96 1308 |  Louisiana Tech
1479  Erwann Bussing            =  +0.23      146  |   -0.59 2338 |   +0.82  723 |   -2.18 1814 |  UAlbany
1480  Akir Souare               =  +0.23      124  |   -0.25 1973 |   +0.48 1073 |  +12.59  558 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Rykan Woo                 =  +0.22       75  |   +0.02 1646 |   +0.20 1399 |   +1.56 1438 |  Brown
1482  Jack Graham               =  +0.22      273  |   -0.41 2154 |   +0.63  901 |   -1.61 1749 |  Marist
1483  Caden Pierce              =  +0.22      232  |   -0.12 1817 |   +0.34 1224 |   +1.99 1391 |  Purdue
1484  Elijah Flowers            =  +0.22       80  |   -0.19 1898 |   +0.41 1155 |   -5.55 2134 |  Holy Cross
1485  Makhi Leach               =  +0.22      262  |   +1.15  583 |   -0.93 2668 |   +3.23 1278 |  Bowling Green
1486  Jack Payne                =  +0.22      296  |   -0.30 2028 |   +0.52 1029 |   -4.79 2071 |  Long Beach St.
1487  Angelo Ciaravino          =  +0.22      277  |   +0.24 1393 |   -0.03 1694 |   -0.16 1588 |  Northwestern
1488  Jalen Langsy              =  +0.21      307  |   +0.54 1094 |   -0.32 2064 |   +1.59 1436 |  South Alabama
1489  Will James, Jr.           =  +0.21      196  |   -0.55 2286 |   +0.76  780 |   -1.84 1778 |  Toledo
1490  Devyn Martin              =  +0.21       93  |   -0.21 1921 |   +0.42 1145 |   -1.38 1716 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Yaroslav Nikonov          =  +0.21      315  |   +0.56 1077 |   -0.36 2099 |   -1.95 1785 |  Portland St.
1492  Cooper Haynes             =  +0.21       85  |   +0.02 1648 |   +0.19 1425 |   +1.83 1409 |  Belmont
1493  Isaac Davis               =  +0.21      208  |   +0.35 1280 |   -0.15 1850 |   +1.92 1398 |  Utah Valley
1494  Cal Liston                =  +0.21      106  |   +0.28 1356 |   -0.07 1763 |   +1.68 1430 |  VMI
1495  Ty Pence                  =  +0.20      184  |   -0.41 2152 |   +0.61  927 |   +6.29  999 |  Akron
1496  Segun Ezekiel Obe         =  +0.20       72  |   +0.34 1292 |   -0.14 1842 |  -12.60 2717 |  Rider
1497  Uriah Tenette             =  +0.20      232  |   -0.05 1737 |   +0.26 1332 |   +6.96  951 |  New Mexico
1498  Jackson Hicke             =  +0.20      334  |   -0.27 1993 |   +0.47 1084 |   +0.01 1571 |  Princeton
1499  Jackson Kiss              =  +0.20      176  |   -0.40 2142 |   +0.60  943 |   +0.48 1528 |  UNLV
1500  Kendrick De Luna          =  +0.20      118  |   +0.38 1253 |   -0.18 1886 |   +2.45 1351 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Malchiah Marable          =  +0.20      101  |   -0.72 2467 |   +0.92  632 |   -6.36 2200 |  Central Ark.
1502  Carlos Medlock Jr.        =  +0.20      110  |   +0.66  970 |   -0.46 2218 |   +9.56  771 |  Michigan St.
1503  Lucas Toukam              =  +0.20      242  |   +0.25 1389 |   -0.05 1735 |   -6.71 2233 |  Northern Ariz.
1504  Justin McBride            =  +0.20      106  |   +0.21 1430 |   -0.01 1675 |   +6.23 1008 |  Kentucky
1505  Del Jones                 =  +0.20       98  |   -0.86 2574 |   +1.06  532 |   +9.01  815 |  Seton Hall
1506  Karter Knox               =  +0.19      263  |   +0.46 1155 |   -0.27 2005 |   +2.50 1344 |  Louisville
1507  Dennis Parker, Jr.        =  +0.19      123  |   +0.92  767 |   -0.73 2486 |   +7.88  889 |  Kansas
1508  Alex Couto                =  +0.19       73  |   -0.15 1853 |   +0.34 1228 |   -0.51 1623 |  Oral Roberts
1509  Ognjen Stankovic          =  +0.19      263  |   -0.44 2194 |   +0.63  900 |   -4.42 2041 |  Manhattan
1510  Alex Atkinson             =  +0.19      129  |   -1.34 2935 |   +1.53  258 |   +5.06 1107 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jordan Marsh              =  +0.19      149  |   +0.38 1252 |   -0.19 1908 |   -0.10 1584 |  Temple
1512  Cooper Noard              =  +0.18      263  |   +1.33  479 |   -1.15 2839 |   -1.12 1690 |  Samford
1513  Josh Hayes                =  +0.18      149  |   -0.90 2604 |   +1.08  511 |   -1.92 1782 |  Tarleton St.
1514  Paul Jones III            =  +0.18      194  |   -0.18 1887 |   +0.36 1203 |   +3.13 1292 |  James Madison
1515  Kylan Howze               =  +0.18      192  |   -0.15 1856 |   +0.33 1240 |   +5.71 1058 |  Old Dominion
1516  Connor Teasley            =  +0.18      108  |   -0.12 1824 |   +0.30 1281 |  -12.55 2713 |  Bethune-Cookman
1517  Reese Miller              =  +0.18      246  |   -0.56 2301 |   +0.75  789 |   +5.53 1070 |  UTEP
1518  Jalen Lyn                 =  +0.18      176  |   +0.52 1107 |   -0.34 2079 |   -3.67 1966 |  Little Rock
1519  Charlie Dimmock           =  +0.18       93  |   +0.06 1598 |   +0.12 1513 |   -3.82 1983 |  Denver
1520  Chris Uwayo Jr            =  +0.18      108  |   -0.47 2225 |   +0.65  877 |   +0.00 1574 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Nigel James Jr.           =  +0.18      247  |   -1.60 3064 |   +1.77  166 |  +10.54  705 |  Marquette
1522  Cauã Pacheco              =  +0.17      210  |   -0.32 2052 |   +0.49 1060 |   -2.78 1875 |  Troy
1523  Cameron Holmes            =  +0.17      157  |   +0.41 1209 |   -0.24 1975 |   +9.47  782 |  Arizona
1524  Junjie Wang               =  +0.17      229  |   -1.07 2749 |   +1.24  412 |   -0.29 1602 |  Massachusetts
1525  Ne'quan Brown             =  +0.17      207  |   +0.73  912 |   -0.56 2320 |   -2.15 1809 |  Green Bay
1526  Tyler King                =  +0.17      101  |   -0.65 2387 |   +0.82  720 |   +0.85 1491 |  SIUE
1527  Makuei Riek               =  +0.17      254  |   -0.52 2263 |   +0.69  838 |   +1.77 1416 |  Evansville
1528  Isaiah Miranda            =  +0.17       83  |   -0.15 1851 |   +0.31 1271 |  -10.95 2588 |  Grambling
1529  Rahmir Barno              =  +0.17      171  |   +1.08  627 |   -0.92 2649 |   -1.99 1791 |  UC San Diego
1530  Josh Smith                =  +0.16      206  |   +0.63 1005 |   -0.46 2216 |   -5.70 2151 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Esyah Pippa-White         =  +0.16       74  |   +0.25 1388 |   -0.09 1778 |   +5.65 1062 |  Houston Christian
1532  Jayden Fort               =  +0.16       80  |   +1.53  363 |   -1.37 2971 |   +2.67 1326 |  Charlotte
1533  Kany Musungay Tchanda     =  +0.16      125  |   +0.68  954 |   -0.52 2285 |   -3.05 1903 |  Longwood
1534  Jefferson McLamb          =  +0.16      195  |   -0.05 1717 |   +0.20 1400 |   -2.48 1844 |  Charleston So.
1535  Chidi Chiakwelu           =  +0.16      203  |   +0.06 1603 |   +0.10 1528 |   -6.76 2238 |  Presbyterian
1536  Jabri Fitzpatrick         =  +0.16      219  |   +0.63 1003 |   -0.47 2226 |   +1.45 1449 |  Eastern Mich.
1537  Ryan Blount               =  +0.16      194  |   +0.15 1484 |   +0.00 1654 |   -0.28 1600 |  Tulane
1538  Madden Collins            =  +0.15      300  |   +1.30  497 |   -1.14 2837 |   -1.63 1751 |  American
1539  Roddy Gayle Jr.           =  +0.15      223  |   +0.03 1635 |   +0.12 1502 |   +2.50 1345 |  Michigan
1540  Jake Davis                =  +0.15      120  |   -1.07 2753 |   +1.23  419 |   -6.00 2177 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Jordan Clayton            =  +0.15      260  |   -0.09 1783 |   +0.24 1356 |   -0.61 1634 |  Massachusetts
1542  TJ Burch                  =  +0.15      167  |   -0.28 2002 |   +0.43 1130 |   +1.46 1446 |  Utah
1543  Deke Cooper Jr            =  +0.15      146  |   +0.27 1361 |   -0.12 1812 |   +2.48 1347 |  Army West Point
1544  Marcus McDonald           =  +0.15      139  |   -0.05 1735 |   +0.21 1397 |   -9.88 2514 |  LSU New Orleans
1545  Anthony Pacciarelli       =  +0.15       75  |   +0.21 1429 |   -0.06 1742 |   +0.50 1526 |  Manhattan
1546  Blake Nettles             =  +0.15      111  |   +0.21 1420 |   -0.06 1749 |  -11.87 2663 |  Jackson St.
1547  Mantas Kocanas            =  +0.15      103  |   +0.33 1310 |   -0.18 1892 |   +5.04 1108 |  California
1548  Madison Durr              =  +0.15      249  |   -0.20 1915 |   +0.35 1217 |   -9.96 2522 |  Monmouth
1549  Scottie Hubbard           =  +0.14       72  |   -0.10 1797 |   +0.25 1348 |   +6.64  974 |  Old Dominion
1550  Abdullah Ahmed            =  +0.14      155  |   -1.48 3004 |   +1.62  230 |   -0.78 1653 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Kanye Clary               =  +0.14       89  |   +0.12 1533 |   +0.02 1632 |   +3.49 1253 |  Oklahoma St.
1552  Isaiah Watts              =  +0.14      236  |   -0.50 2248 |   +0.64  884 |   -3.55 1950 |  UTSA
1553  Samuel Dada               =  +0.14      131  |   +0.90  783 |   -0.76 2514 |   -2.52 1847 |  Western Caro.
1554  Brock Vice                =  +0.13      230  |   +0.94  743 |   -0.81 2557 |   -3.66 1962 |  Kansas St.
1555  Chance Trujillo           =  +0.13      255  |   -0.72 2461 |   +0.85  700 |   +0.78 1501 |  Hawaii
1556  B.B. Knight               =  +0.13       83  |   -0.19 1908 |   +0.33 1250 |   -1.51 1735 |  UTRGV
1557  James Brown               =  +0.13      259  |   -0.04 1715 |   +0.18 1440 |   +1.22 1460 |  Howard
1558  Myles Blackley            =  +0.13      204  |   -1.09 2766 |   +1.22  422 |   -0.14 1587 |  New Hampshire
1559  David Torresani           =  +0.13       97  |   -1.59 3056 |   +1.72  186 |   +9.06  811 |  San Diego St.
1560  Izzy Miles                =  +0.13       94  |   +0.02 1651 |   +0.11 1520 |   -6.79 2243 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Josh Reed                 =  +0.13      270  |   +0.35 1284 |   -0.22 1944 |   +5.75 1052 |  Penn St.
1562  Ali Diouf                 =  +0.13      103  |   +1.04  658 |   -0.92 2654 |   -3.82 1984 |  Quinnipiac
1563  Katrelle Harmon           =  +0.12      204  |   +0.17 1465 |   -0.05 1729 |   +4.01 1199 |  Creighton
1564  Jed Miller                =  +0.12      203  |   +0.29 1339 |   -0.17 1882 |   -1.62 1750 |  Montana St.
1565  Jaheem Webber             =  +0.12      170  |   -0.20 1912 |   +0.32 1253 |   +3.18 1287 |  Southern Ill.
1566  Billy Smith               =  +0.12      276  |   +1.06  645 |   -0.94 2673 |   +0.47 1532 |  IU Indy
1567  Jackson Cooper            =  +0.12      228  |   -0.35 2093 |   +0.47 1081 |   +0.00 1575 |  Indiana St.
1568  Austin Williford          =  +0.12      209  |   -0.79 2519 |   +0.91  648 |   +5.54 1069 |  Saint Joseph's
1569  Didier Maleng             =  +0.12       78  |   -0.22 1942 |   +0.34 1226 |   -5.13 2097 |  Southern Ind.
1570  Anthony Robinson          =  +0.12      190  |   +1.12  605 |   -1.00 2719 |   +2.06 1388 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Courtland Muldrew         =  +0.12      114  |   -0.24 1968 |   +0.36 1204 |  +10.12  739 |  Georgia Tech
1572  Malick Diallo             =  +0.11      115  |   -0.61 2348 |   +0.72  815 |   +0.80 1497 |  Loyola Chicago
1573  Andy Sigiscar             =  +0.11      156  |   -0.21 1920 |   +0.32 1264 |   +3.31 1271 |  LMU (CA)
1574  Freddie Dilione V         =  +0.11      195  |   -1.82 3145 |   +1.93  124 |   +5.74 1054 |  Georgia
1575  Fallou Diagne             =  +0.11       84  |   +0.53 1096 |   -0.42 2168 |   -2.81 1881 |  Southern Miss.
1576  Antoine Lorick III        =  +0.11      193  |   -0.19 1907 |   +0.30 1287 |   -5.02 2086 |  Buffalo
1577  Tony Williams             =  +0.11      265  |   +0.01 1660 |   +0.10 1534 |   +0.46 1534 |  Fairfield
1578  Daemon Ely                =  +0.11       92  |   -0.13 1836 |   +0.24 1366 |   -0.27 1599 |  North Dakota
1579  Khani Rooths              =  +0.10      213  |   -0.67 2401 |   +0.77  769 |   +6.59  978 |  Oklahoma
1580  Tylon Chatman             =  +0.10      206  |   -0.62 2363 |   +0.72  812 |   -3.67 1967 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Ethan Sabec               =  +0.10       85  |   -0.37 2116 |   +0.47 1078 |   +0.92 1487 |  Princeton
1582  James Morrow              =  +0.10      144  |   +0.08 1589 |   +0.03 1629 |   -8.83 2418 |  Jacksonville
1583  Carson Johnson            =  +0.10      316  |   -0.55 2291 |   +0.65  874 |   -4.17 2017 |  Denver
1584  Musa Sagnia               =  +0.10      100  |   -0.23 1951 |   +0.33 1245 |   +6.03 1026 |  Virginia Tech
1585  Gavin Headings            =  +0.10      115  |   +0.33 1308 |   -0.23 1963 |   -4.83 2072 |  Cleveland St.
1586  Quintero Barnett          =  +0.09      284  |   -0.42 2174 |   +0.52 1032 |   -1.48 1729 |  Middle Tenn.
1587  MJ Williams               =  +0.09      267  |   +1.12  602 |   -1.03 2738 |   -0.87 1660 |  Longwood
1588  Ja'Corey Lipkins          =  +0.09      200  |   +0.06 1601 |   +0.03 1614 |   -4.29 2030 |  UNC Asheville
1589  Justin Houser             =  +0.09      173  |   -0.17 1874 |   +0.26 1331 |   -3.63 1959 |  FGCU
1590  Julius Price              =  +0.09      356  |   +0.41 1220 |   -0.32 2057 |   +5.24 1093 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Shawn Simmons II          =  +0.09       83  |   +0.11 1540 |   -0.02 1690 |   +4.91 1118 |  Houston Christian
1592  Tim Franks                =  +0.09      236  |   -0.07 1758 |   +0.15 1473 |   +0.79 1498 |  St. Thomas (MN)
1593  Nolan Winter              =  +0.09      252  |   -0.01 1676 |   +0.09 1539 |   +3.62 1235 |  Wisconsin
1594  Eli Pippins               =  +0.09      252  |   -0.38 2127 |   +0.47 1086 |  -19.50 3030 |  Mississippi Val.
1595  Tyler Nelson              =  +0.08      235  |   +1.66  307 |   -1.57 3067 |   +5.83 1041 |  UNCW
1596  Dalton Scantlebury        =  +0.08      129  |   +0.12 1534 |   -0.03 1699 |   +0.90 1488 |  Penn
1597  Joe Sayler                =  +0.08      262  |   +0.52 1108 |   -0.43 2180 |   +3.94 1209 |  South Dakota St.
1598  Xander Pintelon           =  +0.08      168  |   -0.38 2126 |   +0.46 1093 |   +6.98  949 |  Wake Forest
1599  Bradyn Hubbard            =  +0.08      175  |   +1.19  556 |   -1.11 2816 |   -4.16 2015 |  Little Rock
1600  Dallis Dillard            =  +0.08      147  |   +0.25 1385 |   -0.17 1884 |   -2.70 1868 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Jerimiyah Smith           =  +0.08       92  |   +0.05 1606 |   +0.03 1627 |   +0.96 1480 |  UT Arlington
1602  Hunter Carter             =  +0.08       90  |   -0.06 1742 |   +0.13 1492 |   -4.85 2074 |  Nicholls
1603  Tyran Mason               =  +0.07      266  |   -0.34 2078 |   +0.42 1147 |   +0.77 1502 |  ETSU
1604  Ivan Juric                =  +0.07      277  |   +0.11 1548 |   -0.04 1705 |   +5.63 1064 |  Penn St.
1605  Isaiah Walter             =  +0.07      250  |   +0.52 1106 |   -0.46 2208 |   -1.65 1755 |  UMass Lowell
1606  Gioacchino Panzini        =  +0.07      119  |   -0.44 2195 |   +0.51 1038 |   +3.04 1302 |  Cornell
1607  Wyatt DeGraaf             =  +0.07      106  |   +0.14 1494 |   -0.08 1765 |   -0.45 1617 |  Brown
1608  Josh Harris               =  +0.07      240  |   +0.70  936 |   -0.64 2396 |   +3.29 1274 |  Fla. Atlantic
1609  Kent Jackson              =  +0.07      266  |   -0.49 2245 |   +0.56  988 |   -6.48 2217 |  North Florida
1610  Eric Parnell              =  +0.06      123  |   +0.57 1071 |   -0.50 2266 |   +3.38 1264 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  CJ Happy                  =  +0.06      117  |   -0.61 2349 |   +0.67  857 |   +0.99 1477 |  Princeton
1612  Kalen Garry               =  +0.06       73  |   -0.72 2464 |   +0.78  758 |   +1.09 1472 |  South Dakota St.
1613  Chaze Harris              =  +0.06      194  |   +0.91  780 |   -0.84 2594 |   +4.17 1191 |  Charlotte
1614  Cameron Grant             =  +0.06      252  |   +0.98  715 |   -0.91 2647 |   -3.96 1995 |  UNC Greensboro
1615  Nikola Janicic            =  +0.06      130  |   -0.37 2118 |   +0.43 1125 |   +1.51 1441 |  UT Martin
1616  Nyk Lewis                 =  +0.06      250  |   +0.65  974 |   -0.60 2358 |   +6.89  954 |  VCU
1617  Riley Massey              =  +0.06      331  |   +0.99  700 |   -0.93 2671 |   -5.06 2091 |  North Dakota St.
1618  Derrick Green             =  +0.05      149  |   -1.04 2720 |   +1.09  506 |   -5.38 2122 |  Coastal Carolina
1619  Baboucarr Njie            =  +0.05      153  |   -0.06 1754 |   +0.12 1512 |   -0.65 1637 |  Temple
1620  Tom House                 =  +0.05      266  |   +0.75  893 |   -0.70 2459 |   +4.64 1140 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Elijah Hulsewe            =  +0.05       77  |   +0.31 1326 |   -0.26 1992 |   +7.84  896 |  UCF
1622  Colin Hardrick            =  +0.05      171  |   +0.47 1152 |   -0.42 2160 |   +1.20 1462 |  NIU
1623  Miles Mitchell            =  +0.05       74  |   -1.09 2767 |   +1.14  476 |   -9.70 2492 |  Norfolk St.
1624  Louis Hutchinson          =  +0.04      125  |   -0.21 1924 |   +0.25 1341 |   -9.27 2454 |  West Ga.
1625  Ramel Bethea              =  +0.04       81  |   -0.51 2251 |   +0.55 1005 |   -4.00 2001 |  The Citadel
1626  Thomas Allard             =  +0.04      271  |   +1.07  633 |   -1.03 2745 |   +6.79  962 |  Penn St.
1627  Edwin Suarez Jr.          =  +0.04       74  |   +1.05  651 |   -1.01 2726 |   -3.62 1956 |  Temple
1628  Braelon Green             =  +0.04      222  |   -0.62 2358 |   +0.65  879 |   +1.44 1450 |  Eastern Mich.
1629  Mier Panoam               =  +0.04      255  |   +0.62 1022 |   -0.58 2343 |   +0.05 1566 |  UT Arlington
1630  Levi Ball                 =  +0.03      187  |   -0.32 2058 |   +0.36 1210 |   +5.37 1084 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Bowyn Beatty              =  +0.03      112  |   +0.52 1109 |   -0.48 2240 |   -2.18 1815 |  La Salle
1632  Isaiah Manning            =  +0.03      158  |   -0.43 2182 |   +0.47 1089 |   -3.00 1900 |  Western Caro.
1633  Jonathan Moss             =  +0.03      128  |   -0.62 2359 |   +0.64  886 |   -1.58 1741 |  App State
1634  Elhadji Diallo            =  +0.03      129  |   -1.49 3013 |   +1.52  260 |   -0.17 1589 |  UMass Lowell
1635  Bradey Henige             =  +0.03      225  |   +1.38  447 |   -1.36 2963 |   -0.35 1606 |  Fresno St.
1636  AJ Abrams                 =  +0.03      193  |   -0.32 2049 |   +0.34 1221 |  -19.72 3035 |  Mississippi Val.
1637  Alton Hamilton IV         =  +0.03      266  |   -0.44 2191 |   +0.47 1090 |  -10.99 2593 |  Eastern Wash.
1638  Jake DiMichele            =  +0.03      137  |   +0.56 1074 |   -0.54 2294 |   +2.65 1328 |  Duquesne
1639  Will Lovings-Watts        =  +0.02      255  |   +0.97  717 |   -0.95 2680 |   -8.51 2385 |  Chicago St.
1640  Denis Badalau             =  +0.02       85  |   -0.44 2189 |   +0.46 1098 |   +3.30 1272 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Guillaume Grotzinger      =  +0.02      203  |   -0.22 1943 |   +0.24 1357 |   +1.56 1439 |  Loyola Chicago
1642  Darius Washington III     =  +0.02      224  |   -0.58 2322 |   +0.60  944 |   -5.71 2155 |  Coastal Carolina
1643  Jameel Morris             =  +0.02      195  |   -0.21 1923 |   +0.23 1372 |  -12.09 2682 |  Bethune-Cookman
1644  Lazerek Houston           =  +0.02      271  |   +1.43  421 |   -1.41 2999 |   -3.40 1938 |  Washington St.
1645  Dylan Benner              =  +0.01      155  |   -0.34 2086 |   +0.36 1208 |   -2.28 1825 |  Army West Point
1646  Tiger Cuff                =  +0.01       83  |   -0.57 2309 |   +0.58  967 |   +1.88 1407 |  Hawaii
1647  Latief Lorenzano-White    =  +0.01      236  |   -0.06 1745 |   +0.07 1578 |   -1.98 1788 |  Drexel
1648  Dillon Tingler            =  +0.01      161  |   -0.24 1969 |   +0.25 1344 |   -1.47 1727 |  Drexel
1649  EESHER.SINGH.SARAI        =  +0.01      126  |   +0.44 1175 |   -0.44 2182 |   -8.52 2388 |  Winthrop
1650  Chudi Dioramma            =  +0.00      160  |   +0.08 1586 |   -0.08 1764 |   +2.48 1346 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Demetrius Lilley          =  +0.00      258  |   +0.14 1502 |   -0.13 1838 |   -1.19 1697 |  Binghamton
1652  Jaden Johnson             =  +0.00      239  |   +1.54  356 |   -1.54 3058 |   -1.02 1680 |  La Salle
1653  Yoav Berman               =  +0.00      240  |   +0.42 1195 |   -0.42 2167 |   +2.91 1310 |  Duquesne
1654  Kaden Cooper              =  -0.00      158  |   +0.34 1298 |   -0.34 2077 |   +4.29 1179 |  East Carolina
1655  Maki Johnson              =  -0.00      200  |   +1.44  414 |   -1.45 3017 |   +1.68 1428 |  ETSU
1656  Liam McChesney            =  -0.00      184  |   +0.35 1277 |   -0.36 2098 |   -4.98 2082 |  Manhattan
1657  Ethan Kizer               =  -0.01      101  |   +0.13 1508 |   -0.14 1844 |   +0.67 1512 |  South Dakota
1658  Ante Beljan               =  -0.01      131  |   +0.66  971 |   -0.66 2427 |   -1.75 1772 |  UNC Greensboro
1659  Kaden Tate                =  -0.01      173  |   -1.67 3090 |   +1.66  208 |   -6.22 2195 |  North Dakota St.
1660  Markus Maxwell-Grimes     =  -0.01      105  |   +0.44 1179 |   -0.45 2201 |   -7.29 2288 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Adrian Shackleton         =  -0.01      182  |   -0.21 1918 |   +0.20 1412 |   -3.48 1944 |  Tarleton St.
1662  Tayeshaun Smith           =  -0.01      123  |   -0.62 2368 |   +0.61  925 |   -4.18 2020 |  Western Caro.
1663  Dylan Bordon              =  -0.01      303  |   -0.33 2067 |   +0.32 1258 |   +3.01 1303 |  San Francisco
1664  KC Ugwuakazi              =  -0.01      176  |   -0.48 2227 |   +0.46 1094 |   -9.56 2483 |  Robert Morris
1665  Jeremiah Jenkins          =  -0.01      341  |   -0.05 1718 |   +0.03 1618 |   -1.68 1761 |  Brown
1666  Terry Coner Jr.           =  -0.02      282  |   +0.35 1285 |   -0.36 2107 |   -1.47 1726 |  California Baptist
1667  Jarred Hall               =  -0.02      135  |   +0.69  949 |   -0.71 2465 |   -1.46 1725 |  Middle Tenn.
1668  Javion Guy-King           =  -0.02      157  |   -0.58 2317 |   +0.56  984 |   -2.31 1830 |  Ball St.
1669  Brenden Moss              =  -0.02       92  |   -0.19 1904 |   +0.17 1444 |   -2.75 1872 |  Kent St.
1670  Carter Bjerke             =  -0.02      278  |   +0.35 1278 |   -0.37 2115 |   +1.61 1434 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Howie Keene               =  -0.02      186  |   -0.07 1761 |   +0.05 1603 |   -2.43 1841 |  Montana St.
1672  Davian Williams           =  -0.02      136  |   -0.04 1710 |   +0.02 1636 |  -15.05 2851 |  Prairie View
1673  Aeneas Alexander          =  -0.02      184  |   -0.57 2310 |   +0.55  999 |   +3.22 1279 |  North Texas
1674  Jovan Jester Jr.          =  -0.02      198  |   +0.27 1358 |   -0.30 2033 |   +0.76 1505 |  UC Irvine
1675  Micah Smith               =  -0.02      154  |   -0.14 1846 |   +0.12 1507 |   -5.25 2108 |  West Ga.
1676  Max Majerle               =  -0.02      144  |   +1.35  468 |   -1.37 2974 |   -9.80 2506 |  Northern Ariz.
1677  Brice Dessert             =  -0.03      181  |   +0.04 1617 |   -0.07 1759 |  +12.27  580 |  LSU
1678  Jasraj Gill               =  -0.03      280  |   +0.25 1392 |   -0.27 2013 |   -2.34 1833 |  Lafayette
1679  Mister Dean               =  -0.03       78  |   -0.18 1897 |   +0.16 1469 |   -1.58 1742 |  UCF
1680  Cole Crissman             =  -0.03       88  |   -0.94 2646 |   +0.91  637 |   -1.85 1780 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Demar Burton              =  -0.04      123  |   +0.62 1013 |   -0.66 2416 |  -18.89 3021 |  Eastern Ill.
1682  Jaion Pitt                =  -0.04      272  |   -0.12 1828 |   +0.09 1545 |   +1.41 1451 |  Pacific
1683  Hudson Franz              =  -0.04      309  |   -0.45 2199 |   +0.41 1154 |   -4.79 2070 |  Maine
1684  Quentin Heady             =  -0.04      132  |   +1.31  492 |   -1.34 2955 |   -9.90 2515 |  Bethune-Cookman
1685  Trey Harris III           =  -0.04      154  |   +0.20 1443 |   -0.23 1961 |   -3.39 1935 |  Tarleton St.
1686  Ryan Kalambay             =  -0.04      116  |   -0.85 2563 |   +0.80  743 |   +3.45 1256 |  St. Bonaventure
1687  Myles Mayfield            =  -0.04      261  |   +0.26 1377 |   -0.30 2038 |   -5.18 2102 |  UNC Asheville
1688  Tyler Rolison             =  -0.05      314  |   +0.86  817 |   -0.90 2635 |   -9.14 2445 |  Southeastern La.
1689  Je'Shawn Stevenson        =  -0.05      295  |   +0.25 1382 |   -0.30 2037 |   +1.84 1408 |  North Texas
1690  Dean Shepherd             =  -0.05      130  |   -0.02 1688 |   -0.03 1693 |   +0.62 1520 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  David Wilson              =  -0.05      150  |   +0.10 1555 |   -0.15 1862 |   -7.12 2272 |  SIUE
1692  Trevor Manhertz           =  -0.05      124  |   +0.59 1042 |   -0.64 2401 |  +12.82  542 |  Indiana
1693  Kareem Thomas             =  -0.05       78  |   -1.78 3131 |   +1.74  182 |  +11.92  608 |  Seton Hall
1694  Takai Simpkins            =  -0.05      223  |   +0.83  836 |   -0.88 2628 |   -8.04 2353 |  Lipscomb
1695  James O'Donnell           =  -0.05      100  |   -0.16 1871 |   +0.11 1515 |   -1.99 1790 |  Portland
1696  Jaden Jackson             =  -0.05      318  |   +0.73  921 |   -0.78 2524 |   +2.52 1342 |  Georgia St.
1697  Cam'Ron Fletcher          =  -0.05      185  |   -1.04 2721 |   +0.99  578 |  +11.91  609 |  High Point
1698  Luka Toews                =  -0.05      203  |   -0.38 2123 |   +0.32 1251 |   +4.46 1164 |  Furman
1699  Sasa Ciani                =  -0.06      111  |   -0.12 1820 |   +0.06 1585 |   -7.93 2345 |  Sacramento St.
1700  Liutauras Lelevicius      =  -0.06      257  |   +0.26 1370 |   -0.32 2060 |   +3.12 1294 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Alex Egbuonu              =  -0.06       88  |   +0.11 1543 |   -0.17 1879 |  +10.79  682 |  Marquette
1702  TJ Robinson               =  -0.06      195  |   -0.12 1819 |   +0.06 1592 |   -1.20 1699 |  Longwood
1703  Julian Bowie              =  -0.06      170  |   +1.22  537 |   -1.28 2928 |   +2.43 1352 |  Boise St.
1704  Alec Anigbata             =  -0.06      229  |   -1.19 2837 |   +1.13  479 |   +1.36 1455 |  Utah
1705  Abdou Toure               =  -0.06      111  |   +0.09 1577 |   -0.15 1861 |  +12.12  591 |  Arkansas
1706  Eli Sancomb               =  -0.06      258  |   +0.73  919 |   -0.79 2541 |   +0.38 1543 |  Liberty
1707  James Graham              =  -0.06      241  |   -0.40 2148 |   +0.34 1232 |   -2.00 1793 |  Alabama A&M
1708  Mohamed Sankhe            =  -0.06       99  |   -0.85 2567 |   +0.79  756 |   -4.46 2045 |  Washington St.
1709  Zsombor Maronka           =  -0.06      119  |   +1.03  672 |   -1.09 2800 |  +11.03  666 |  St. John's (NY)
1710  Caleb Hollenbeck          =  -0.07      198  |   +1.15  584 |   -1.22 2893 |   +3.84 1217 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Cameron Jackson           =  -0.07      157  |   +1.17  575 |   -1.24 2901 |   -1.78 1775 |  Radford
1712  Noah Williams             =  -0.07      159  |   -1.29 2905 |   +1.22  423 |   -4.56 2052 |  Bradley
1713  Tyler Kropp               =  -0.07      168  |   -0.93 2631 |   +0.85  696 |   -4.28 2028 |  Washington St.
1714  Maximo Adams              =  -0.07      216  |   -1.00 2685 |   +0.93  628 |   +4.26 1186 |  North Carolina
1715  Mayar Wol                 =  -0.07       81  |   -0.78 2513 |   +0.71  823 |   +9.61  767 |  Seton Hall
1716  Youssouf Singare          =  -0.07      170  |   -1.08 2760 |   +1.01  568 |  -21.53 3092 |  Wagner
1717  Clayton Parker            =  -0.08      248  |   +1.63  327 |   -1.71 3123 |   -7.32 2291 |  Morehead St.
1718  Dontae Russo-Nance        =  -0.08      123  |   -0.67 2406 |   +0.59  954 |   +3.97 1204 |  Pepperdine
1719  Sami Pissis               =  -0.08      227  |   +0.27 1363 |   -0.34 2086 |   -1.49 1731 |  Alabama A&M
1720  Bryson Wilson             =  -0.08      124  |   -0.49 2237 |   +0.40 1159 |   -5.84 2163 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Mert Kocagozoglu          =  -0.08      127  |   +0.77  882 |   -0.85 2600 |   -7.80 2336 |  Bucknell
1722  Chuck Love III            =  -0.09      171  |   -0.27 1994 |   +0.18 1429 |   -7.23 2284 |  Austin Peay
1723  Jaxson Terry              =  -0.09      111  |   +0.78  867 |   -0.87 2615 |   -1.19 1698 |  Boston U.
1724  Michael Walz              =  -0.09      187  |   -0.64 2382 |   +0.56  991 |   +4.38 1169 |  Charlotte
1725  Ryan Sabol                =  -0.09       87  |   +0.12 1524 |   -0.21 1939 |   +9.23  798 |  Providence
1726  Collin O'Connor           =  -0.09      123  |   +0.14 1498 |   -0.23 1958 |   +1.71 1424 |  Stony Brook
1727  Nate Guerengomba          =  -0.10      117  |   +0.39 1243 |   -0.48 2239 |   -7.84 2339 |  Quinnipiac
1728  Youssouf Traore           =  -0.10      167  |   +1.00  697 |   -1.10 2803 |   +4.79 1128 |  UTEP
1729  Cameron Elwer             =  -0.10      191  |   +0.93  756 |   -1.03 2741 |   +4.54 1151 |  Furman
1730  Mason Ritter              =  -0.10      262  |   +0.58 1064 |   -0.67 2442 |   +3.97 1201 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Ashton Reynolds           =  -0.10      141  |   -0.30 2031 |   +0.20 1409 |   -6.97 2258 |  Central Conn. St.
1732  Brock Felder              =  -0.11       98  |   +1.23  532 |   -1.34 2951 |   -9.24 2452 |  Weber St.
1733  Jack Medalie              =  -0.11      102  |   -0.59 2332 |   +0.48 1070 |   -9.76 2498 |  Stonehill
1734  Julen Iturbe              =  -0.11      268  |   +0.02 1643 |   -0.13 1831 |   -2.08 1801 |  American
1735  Anthony Ruffolo           =  -0.11      339  |   +0.04 1620 |   -0.16 1865 |   -0.68 1640 |  Charleston So.
1736  Papa Amadou Kante         =  -0.11      145  |   +0.20 1436 |   -0.31 2054 |   -4.86 2075 |  Little Rock
1737  BJ Ward                   =  -0.12      273  |   +0.31 1325 |   -0.43 2176 |   -0.99 1675 |  ETSU
1738  Tyler Mason               =  -0.12      211  |   -0.97 2668 |   +0.86  693 |   -8.52 2386 |  N.C. Central
1739  Jaquan Womack             =  -0.12      263  |   +0.35 1276 |   -0.47 2220 |   +3.39 1261 |  Towson
1740  Camden Cerese             =  -0.12       78  |   -0.32 2051 |   +0.20 1403 |   -5.05 2089 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Kaleb Glenn               =  -0.12      128  |   -0.73 2475 |   +0.61  930 |   +8.74  835 |  Michigan St.
1742  Louis OKeefe              =  -0.12      120  |   -1.29 2903 |   +1.17  459 |   -1.23 1704 |  Princeton
1743  Ogbe Uagboe               =  -0.12      151  |   -0.20 1911 |   +0.08 1567 |   -5.24 2106 |  Cleveland St.
1744  Rickey Ballard            =  -0.12      257  |   +0.53 1099 |   -0.65 2414 |   -5.38 2119 |  Queens (NC)
1745  Lincoln Goodwin           =  -0.13      260  |   +1.51  373 |   -1.64 3091 |   +1.60 1435 |  Kansas City
1746  Caleb Jones               =  -0.13      293  |   +2.33  113 |   -2.46 3251 |   -7.04 2265 |  Queens (NC)
1747  Alliou Fall               =  -0.13      144  |   -1.37 2954 |   +1.23  417 |   -0.22 1594 |  Iona
1748  Antione West              =  -0.14      270  |   -0.27 1999 |   +0.14 1489 |   +1.89 1401 |  Purdue
1749  Cade Kelderman            =  -0.14      351  |   +0.25 1391 |   -0.38 2130 |   -2.18 1812 |  South Dakota
1750  Eian Elmer                =  -0.14      205  |   -0.49 2236 |   +0.35 1215 |   +3.90 1215 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  RJ Nance                  =  -0.14      177  |   -1.05 2726 |   +0.91  647 |   -4.07 2008 |  Portland
1752  Ousseynou Sambe           =  -0.14      112  |   -0.35 2098 |   +0.22 1387 |   -1.59 1746 |  UT Martin
1753  Jaden Slaughter           =  -0.14      176  |   +0.46 1159 |   -0.60 2360 |   -3.52 1947 |  Sacred Heart
1754  Tahlan Pettway            =  -0.14      303  |   +1.58  344 |   -1.72 3125 |   +4.89 1120 |  UNCW
1755  Roger Fabrega Urpina      =  -0.15      261  |   +0.77  881 |   -0.91 2644 |   +0.60 1522 |  Fresno St.
1756  Elías Pálsson             =  -0.15       82  |   +0.18 1453 |   -0.33 2070 |  -11.00 2594 |  Detroit Mercy
1757  Amaree Abram              =  -0.15      246  |   -0.92 2624 |   +0.77  770 |   -2.41 1837 |  Drexel
1758  Francis Chukwudebelu      =  -0.15       86  |   -0.45 2201 |   +0.30 1289 |   +1.90 1400 |  Santa Clara
1759  Roi Behar                 =  -0.15      262  |   -0.43 2179 |   +0.28 1305 |   -5.80 2160 |  Bryant
1760  Mikey Williams            =  -0.15       99  |   -1.39 2964 |   +1.24  414 |   -7.59 2317 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Marcus Jackson            =  -0.15      106  |   -0.74 2489 |   +0.59  955 |   -7.31 2290 |  Mercyhurst
1762  Isaiah Abraham            =  -0.15      234  |   +0.10 1559 |   -0.26 1990 |   -1.45 1722 |  Kansas St.
1763  Larry Johnson             =  -0.16      179  |   +0.45 1166 |   -0.61 2376 |   +1.49 1443 |  McNeese
1764  Caleb Smith               =  -0.16       74  |   +0.11 1551 |   -0.26 1996 |   -3.29 1928 |  CSUN
1765  Grant Best                =  -0.16      285  |   -0.34 2073 |   +0.18 1439 |   -1.60 1747 |  Air Force
1766  Eric Acker                =  -0.16      300  |   -0.16 1872 |   +0.00 1652 |   -5.87 2167 |  Northern Ky.
1767  Jasiah Jervis             =  -0.16      220  |   -0.71 2452 |   +0.55 1000 |   +9.10  807 |  Michigan St.
1768  Terrell Wright            =  -0.17      155  |   -0.50 2247 |   +0.34 1231 |   -4.70 2063 |  UTRGV
1769  Justin Moore              =  -0.17      289  |   -0.37 2117 |   +0.21 1395 |   -6.81 2246 |  Hofstra
1770  Jah Hatchett              =  -0.17      282  |   -0.42 2166 |   +0.25 1350 |   -0.28 1601 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Jacob Meyer               =  -0.17      310  |   -0.07 1762 |   -0.10 1788 |   +2.32 1365 |  Georgia St.
1772  Marshal Destremau         =  -0.17       80  |   -0.98 2671 |   +0.81  742 |   -8.75 2408 |  West Ga.
1773  Stephen Williams          =  -0.17      251  |   +0.91  777 |   -1.08 2790 |   +1.16 1467 |  South Alabama
1774  Vernon Collins Jr.        =  -0.17       99  |   -0.69 2435 |   +0.52 1028 |   -5.70 2154 |  UNC Greensboro
1775  Mari Jordan               =  -0.18      212  |   -0.40 2150 |   +0.22 1376 |  -12.11 2683 |  Bethune-Cookman
1776  Jaylen Colon              =  -0.18      294  |   +0.29 1344 |   -0.47 2228 |   -2.28 1826 |  App State
1777  Aliou Maiga               =  -0.18      103  |   +0.26 1378 |   -0.44 2189 |   +5.02 1109 |  Arkansas St.
1778  Josh Ahayere              =  -0.19      246  |   +0.92  770 |   -1.10 2811 |   -3.02 1901 |  Colgate
1779  Brandon Rechsteiner       =  -0.19      330  |   -0.20 1910 |   +0.01 1645 |   -3.59 1953 |  Kansas St.
1780  Dwayne Aristode           =  -0.19      122  |   +0.81  846 |   -1.00 2718 |   -2.30 1828 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  George Natsvlishvili      =  -0.19      152  |   +0.48 1142 |   -0.67 2428 |   -3.18 1918 |  Winthrop
1782  Hudson Ward               =  -0.19      215  |   +1.09  623 |   -1.28 2924 |   -3.08 1909 |  Idaho
1783  Eoin Dillon               =  -0.19      141  |   -0.40 2143 |   +0.21 1392 |   -2.55 1853 |  Belmont
1784  Alec Squires              =  -0.19      148  |   +0.18 1457 |   -0.37 2118 |   +3.45 1257 |  South Dakota St.
1785  Baye Fall                 =  -0.19       90  |   -0.58 2313 |   +0.38 1181 |   -2.62 1859 |  Fresno St.
1786  Gabriel Ferreira          =  -0.19      131  |   -1.22 2856 |   +1.02  554 |   -6.18 2191 |  Radford
1787  Colton Watson             =  -0.19       91  |   -0.34 2074 |   +0.15 1482 |   -3.51 1945 |  Lehigh
1788  Zamoku Weluche-Ume        =  -0.19       88  |   -0.26 1986 |   +0.07 1580 |   +0.42 1542 |  Old Dominion
1789  EJ Walker                 =  -0.20      148  |   -0.06 1748 |   -0.14 1841 |   -3.75 1977 |  Western Ky.
1790  Sawyer Dotson             =  -0.20      121  |   -0.57 2302 |   +0.37 1196 |  -11.02 2597 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jackson Paveletzke        =  -0.20      268  |   +0.37 1259 |   -0.56 2319 |   +2.68 1324 |  Ohio
1792  Jamal Sumlin              =  -0.20      181  |   +0.44 1183 |   -0.64 2400 |   -3.18 1920 |  Kent St.
1793  Maksim Brnovic            =  -0.20      135  |   +0.40 1228 |   -0.60 2362 |   +6.92  952 |  Arizona
1794  BJ Omot                   =  -0.20      175  |   -0.36 2109 |   +0.16 1467 |   -3.44 1941 |  CSUN
1795  Ty Robinson               =  -0.20      179  |   -0.34 2082 |   +0.14 1484 |   -9.17 2448 |  Central Ark.
1796  Sash Gavalyugov           =  -0.20      228  |   +0.51 1117 |   -0.71 2470 |   +4.29 1181 |  Santa Clara
1797  KJ Martin Jr.             =  -0.20      196  |   +0.67  962 |   -0.87 2620 |   +2.83 1312 |  San Jose St.
1798  Marvin McGhee IV          =  -0.21      140  |   +0.80  853 |   -1.01 2725 |   +7.33  926 |  UC Santa Barbara
1799  Ndewedo Newbury           =  -0.21      164  |   -0.95 2651 |   +0.74  795 |   +4.12 1195 |  San Francisco
1800  Jay Jones                 =  -0.21       74  |   -0.16 1869 |   -0.05 1727 |   -0.94 1671 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Nate Malosa               =  -0.21      200  |   -1.46 2994 |   +1.24  411 |  -13.42 2773 |  Milwaukee
1802  RJ Greer                  =  -0.21      140  |   +0.69  948 |   -0.90 2636 |   -3.73 1975 |  UNC Greensboro
1803  Saxton Simley             =  -0.21      102  |   -0.04 1704 |   -0.18 1889 |   +2.80 1318 |  N.C. A&T
1804  Dezdrick Lindsay          =  -0.22      156  |   +0.27 1360 |   -0.49 2246 |   -5.55 2133 |  Kansas St.
1805  Nehemiah Lawrence         =  -0.22      106  |   -0.82 2545 |   +0.60  935 |  -12.80 2731 |  Hampton
1806  Jayson Peterson           =  -0.22      180  |   -0.91 2618 |   +0.70  833 |   -5.56 2138 |  UTSA
1807  Victor Valdes             =  -0.22      219  |   +0.34 1295 |   -0.56 2312 |   +2.59 1333 |  Georgia Tech
1808  Aiden Disu                =  -0.22      234  |   -0.77 2504 |   +0.55  996 |   +0.34 1548 |  Iona
1809  Trashaun Combs-Pierce     =  -0.22       87  |   -0.44 2193 |   +0.22 1381 |   -6.43 2209 |  Louisiana Tech
1810  JJ Gray                   =  -0.22      173  |   +0.90  786 |   -1.12 2821 |   -7.15 2278 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Almar Atlason             =  -0.22      194  |   +0.28 1351 |   -0.51 2272 |   +4.66 1137 |  Miami (OH)
1812  Tristan Gross             =  -0.22      263  |   -0.60 2343 |   +0.38 1189 |   -3.64 1960 |  Radford
1813  Aaron Gutman              =  -0.23      241  |   -0.49 2238 |   +0.26 1329 |   -1.30 1711 |  Evansville
1814  Tey Barbour               =  -0.23      264  |   +0.21 1419 |   -0.44 2191 |   -7.76 2334 |  Harvard
1815  Julian Adigun             =  -0.24       92  |   -0.18 1893 |   -0.06 1743 |  -10.49 2553 |  Harvard
1816  Quincy Wadley             =  -0.24      107  |   +0.87  808 |   -1.11 2815 |   +3.52 1249 |  Oklahoma
1817  Ruey Ruey                 =  -0.24      250  |   -0.27 1995 |   +0.03 1620 |   -2.53 1850 |  Niagara
1818  Timotej Malovec           =  -0.24      179  |   +0.82  841 |   -1.06 2769 |   -5.59 2142 |  Kansas St.
1819  Aleks Szymczyk            =  -0.24       76  |   -0.31 2036 |   +0.07 1583 |   -1.04 1684 |  UC Davis
1820  Curtis Stinson Jr.        =  -0.24      235  |   -1.16 2813 |   +0.91  639 |   -7.84 2340 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Declan Wucherpfennig      =  -0.24      255  |   -1.64 3076 |   +1.39  330 |   +2.30 1368 |  Fairfield
1822  Truman Claytor IV         =  -0.24      343  |   -0.73 2478 |   +0.49 1065 |   -2.04 1796 |  Ga. Southern
1823  KC Ibekwe                 =  -0.24      172  |   -0.89 2597 |   +0.64  885 |   -2.57 1854 |  Portland St.
1824  Frederik Erichsen         =  -0.24      246  |   -0.87 2578 |   +0.62  911 |   -3.73 1976 |  Radford
1825  AJ Casey                  =  -0.25      106  |   -0.12 1821 |   -0.13 1825 |   +0.86 1490 |  Evansville
1826  Amir Taylor               =  -0.25      197  |   -0.36 2110 |   +0.12 1511 |   +2.41 1354 |  Kennesaw St.
1827  LJ Wells                  =  -0.25       92  |   +0.09 1574 |   -0.34 2074 |   +1.99 1390 |  Louisville
1828  David Thomas              =  -0.25      266  |   +0.67  959 |   -0.91 2646 |   +2.38 1360 |  Georgia St.
1829  Marcus Overstreet         =  -0.25       72  |   -0.04 1714 |   -0.20 1929 |   -6.45 2211 |  Southern Miss.
1830  Nick Jefferson            =  -0.25      268  |   +0.37 1254 |   -0.62 2387 |   -6.77 2239 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Alessandro Perotti        =  -0.25      152  |   -0.96 2657 |   +0.70  828 |   -4.19 2021 |  USC Upstate
1832  Osmar Garcia-Araujo       =  -0.25      115  |   -0.31 2041 |   +0.06 1596 |   -3.39 1936 |  Liberty
1833  Dimitri Clerc             =  -0.26       74  |   -0.28 2006 |   +0.03 1625 |   -0.59 1631 |  Massachusetts
1834  Owen Kelly                =  -0.26      290  |   -0.31 2045 |   +0.06 1595 |   -2.64 1860 |  Lafayette
1835  Mikhail Pocknett          =  -0.26      185  |   -0.11 1811 |   -0.14 1849 |  -12.42 2701 |  Gardner-Webb
1836  Colt Langdon              =  -0.26      106  |   +0.07 1594 |   -0.32 2065 |   +1.89 1402 |  Marshall
1837  Mikhail Dulkay            =  -0.26      137  |   -0.89 2602 |   +0.64  899 |   -7.76 2333 |  Louisiana
1838  Myles Walker              =  -0.26       96  |   -0.24 1959 |   -0.03 1691 |   +0.02 1568 |  Nevada
1839  Christian Green           =  -0.26      153  |   -0.60 2346 |   +0.34 1222 |   -1.07 1685 |  SFA
1840  Simeon Wilcher            =  -0.26      176  |   -0.36 2107 |   +0.10 1532 |   +6.37  990 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Sheridan Sharp            =  -0.27      246  |   -0.87 2583 |   +0.60  940 |   -9.10 2443 |  Nicholls
1842  Dean Hogans               =  -0.27      111  |   -0.03 1699 |   -0.23 1962 |   -3.65 1961 |  American
1843  DJ Sandi                  =  -0.27       96  |   -0.99 2682 |   +0.72  809 |   -4.60 2055 |  American
1844  Ousmane Ndour             =  -0.27      169  |   -0.14 1843 |   -0.13 1836 |   +0.21 1558 |  North Texas
1845  Yohann Sissoko            =  -0.27       75  |   -0.72 2466 |   +0.45 1108 |   -5.39 2124 |  Long Beach St.
1846  Drew Steffe               =  -0.27      241  |   +0.13 1504 |   -0.41 2148 |   -7.39 2301 |  Buffalo
1847  Adante’ Holiman           =  -0.27      216  |   +0.75  900 |   -1.02 2734 |   +4.49 1160 |  Old Dominion
1848  Rashaad Williams          =  -0.27      171  |   -0.23 1952 |   -0.04 1721 |   -0.71 1643 |  Ga. Southern
1849  Stevie Elam               =  -0.27      183  |   +0.36 1263 |   -0.64 2395 |   +4.16 1192 |  Miami (OH)
1850  Eternity Eguagie          =  -0.27      199  |   +0.53 1100 |   -0.80 2555 |   -0.12 1585 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Marvin Christie III       =  -0.27       82  |   -0.87 2579 |   +0.59  951 |   -5.87 2166 |  Jacksonville St.
1852  Sebastian Akins           =  -0.27      198  |   -0.32 2056 |   +0.05 1604 |   -4.02 2004 |  Washington St.
1853  Kareem Stagg              =  -0.28      200  |   +1.31  491 |   -1.59 3076 |   +2.03 1389 |  Georgia
1854  Carl Thompson III         =  -0.28      139  |   +0.29 1341 |   -0.57 2338 |   -0.41 1612 |  Purdue Fort Wayne
1855  Gabe Hornberger           =  -0.28       73  |   +0.65  979 |   -0.93 2666 |   +2.60 1332 |  Columbia
1856  Samson Reilly             =  -0.28      201  |   +2.04  179 |   -2.32 3240 |   -4.48 2046 |  Sacred Heart
1857  Jack Daugherty            =  -0.28       84  |   -0.29 2017 |   +0.01 1644 |   -2.06 1800 |  NIU
1858  Dace Pleasant             =  -0.28      152  |   -1.46 2999 |   +1.18  445 |  -10.51 2554 |  Omaha
1859  Maurice Vassel            =  -0.28      114  |   -0.96 2659 |   +0.68  854 |  -10.65 2562 |  N.C. Central
1860  Noah Pagotto              =  -0.28      284  |   -0.34 2076 |   +0.06 1597 |   -4.94 2081 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Kosy Akametu              =  -0.28      111  |   -0.56 2295 |   +0.27 1309 |   -6.13 2188 |  Iona
1862  Anthony Gause             =  -0.28       86  |   +0.05 1612 |   -0.33 2068 |  -22.89 3131 |  Prairie View
1863  Yoav Vitlem               =  -0.29      283  |   -1.23 2860 |   +0.94  613 |   +2.26 1371 |  San Francisco
1864  Kedrick Curtis            =  -0.29      230  |   +1.87  226 |   -2.15 3222 |   -3.19 1922 |  Sacred Heart
1865  Nick Petronio             =  -0.29      258  |   -0.13 1831 |   -0.16 1874 |   +0.46 1533 |  Delaware
1866  Luka Skoric               =  -0.29      124  |   -0.58 2325 |   +0.29 1293 |   +5.51 1073 |  San Diego St.
1867  Mike Evbagharu            =  -0.29      170  |   +1.28  511 |   -1.57 3064 |  -12.04 2677 |  North Ala.
1868  Matai Baptiste            =  -0.29      181  |   +0.42 1201 |   -0.71 2469 |   -1.02 1679 |  Boston U.
1869  Jaylen Washington         =  -0.30      204  |   -0.58 2324 |   +0.29 1299 |   +2.53 1338 |  Western Mich.
1870  Kheni Briggs              =  -0.30       76  |   -0.38 2130 |   +0.09 1547 |   -4.74 2066 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Makhai Valentine          =  -0.30      214  |   -0.18 1885 |   -0.12 1821 |   +9.71  761 |  George Mason
1872  Jack Karasinski           =  -0.30      196  |   +0.20 1437 |   -0.50 2263 |   -2.91 1893 |  Northwestern
1873  Malik Ferguson            =  -0.30      169  |   -0.57 2308 |   +0.27 1312 |  -19.84 3040 |  Southern U.
1874  Christian Alston          =  -0.30      145  |   +0.54 1089 |   -0.84 2593 |   -5.61 2143 |  Tennessee St.
1875  Samuel Nosakhare          =  -0.30      192  |   +0.09 1570 |   -0.39 2142 |  -11.39 2621 |  Gardner-Webb
1876  Anquan Boldin Jr.         =  -0.31      178  |   +0.08 1580 |   -0.39 2137 |  -10.12 2530 |  Stonehill
1877  Zach Howell               =  -0.31      254  |   +0.75  901 |   -1.05 2760 |   +1.49 1444 |  Bowling Green
1878  Mynor Strong              =  -0.31      319  |   -0.54 2271 |   +0.23 1371 |   -3.10 1912 |  Toledo
1879  Cole McCormick            =  -0.31      160  |   -0.19 1903 |   -0.12 1817 |   -9.66 2491 |  Central Ark.
1880  Assane Diop               =  -0.31      271  |   +1.05  654 |   -1.36 2964 |   +0.33 1550 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Turk Brown                =  -0.31      209  |   +0.78  863 |   -1.10 2804 |   -5.69 2150 |  FGCU
1882  Levi Valdo                =  -0.31      148  |   +0.14 1496 |   -0.45 2202 |   -8.43 2376 |  UNI
1883  Deng Deng                 =  -0.31       86  |   -0.56 2300 |   +0.25 1346 |   -1.42 1719 |  Utah Valley
1884  Jordan Pickett            =  -0.31      230  |   -0.47 2217 |   +0.15 1474 |   -7.64 2324 |  SIUE
1885  Daniel Rouzan             =  -0.32      137  |   +0.60 1035 |   -0.91 2645 |  -14.16 2820 |  Bethune-Cookman
1886  Martin Minarovjech        =  -0.32       77  |   -0.12 1814 |   -0.20 1928 |   +1.78 1415 |  Lamar University
1887  Jase Butler               =  -0.32      353  |   +0.91  773 |   -1.23 2899 |   -0.41 1611 |  Colorado St.
1888  Sammie Yeanay             =  -0.32      182  |   -0.69 2430 |   +0.37 1197 |   +3.71 1228 |  California
1889  Quentin Duncan            =  -0.32      132  |   -0.51 2256 |   +0.19 1416 |  -10.64 2559 |  NJIT
1890  Jacob Furphy              =  -0.33      103  |   +0.06 1597 |   -0.39 2136 |   +3.79 1221 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Luca Ace-Nasteski         =  -0.33      142  |   -1.06 2742 |   +0.73  799 |   -8.82 2416 |  Harvard
1892  Jeremy Lorenz             =  -0.33      287  |   +0.72  928 |   -1.05 2752 |   +0.51 1525 |  St. Thomas (MN)
1893  Eric Chatfield Jr         =  -0.33      145  |   +0.05 1608 |   -0.38 2129 |   -6.62 2227 |  Bryant
1894  Eli Wilborn               =  -0.33      157  |   -1.35 2947 |   +1.02  561 |   -3.07 1906 |  Merrimack
1895  Krystian Lewis            =  -0.33      348  |   +0.16 1479 |   -0.49 2250 |   -0.52 1625 |  Tulane
1896  Juan Cranford, Jr.        =  -0.34      152  |   +0.33 1302 |   -0.67 2435 |   -1.24 1705 |  Bowling Green
1897  Kota Suttle Jr.           =  -0.34      115  |   -0.49 2244 |   +0.15 1472 |   -3.06 1905 |  UNLV
1898  Jackson Crawford          =  -0.34      277  |   +0.02 1647 |   -0.36 2111 |   -1.95 1786 |  Charleston So.
1899  Treyson Anderson          =  -0.34      169  |   +0.44 1187 |   -0.78 2529 |   +3.95 1208 |  Butler
1900  Joe Hurlburt              =  -0.35      210  |   +0.73  913 |   -1.08 2789 |   -5.24 2105 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Pape N'Diaye              =  -0.35      114  |   -1.28 2900 |   +0.93  623 |   -5.40 2125 |  Kansas St.
1902  Andrew Urosevic           =  -0.35       91  |   -0.34 2080 |   -0.01 1671 |   -4.93 2079 |  Lehigh
1903  Josiah Dotzler            =  -0.35      294  |   +0.10 1562 |   -0.45 2203 |   -2.14 1807 |  South Dakota
1904  Jaelyn Lee                =  -0.36      108  |   -0.28 2007 |   -0.07 1762 |  -20.36 3057 |  Prairie View
1905  Hayden Johns              =  -0.36      173  |   -0.57 2307 |   +0.21 1388 |   -7.88 2341 |  Vermont
1906  Tristan Thompson          =  -0.36      231  |   -1.34 2934 |   +0.98  584 |   -7.80 2337 |  Coastal Carolina
1907  Tan Yildizoglu            =  -0.36      231  |   -0.01 1684 |   -0.34 2083 |   +2.32 1366 |  Siena
1908  Michael Eley              =  -0.36      159  |   -1.16 2820 |   +0.80  749 |  -18.86 3019 |  Prairie View
1909  Connor Dow                =  -0.36      116  |   +0.13 1520 |   -0.49 2247 |   -5.86 2165 |  Oral Roberts
1910  Malik Abdullahi           =  -0.37      196  |   -0.54 2272 |   +0.17 1451 |   -1.51 1734 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Tony Duckett              =  -0.37      200  |   -0.61 2352 |   +0.24 1360 |   -2.60 1856 |  UC Riverside
1912  Shareef Jackson           =  -0.37      254  |   -0.58 2323 |   +0.21 1391 |   -3.08 1908 |  Lafayette
1913  Filip Brankovic           =  -0.37      101  |   -0.91 2620 |   +0.54 1013 |   +6.73  967 |  High Point
1914  Jovani Ruff               =  -0.37      126  |   -1.12 2788 |   +0.75  788 |   +0.30 1552 |  California
1915  Isak Homelius             =  -0.37      168  |   +0.84  833 |   -1.21 2888 |  -12.39 2698 |  Eastern Wash.
1916  Lenni Kunzewitsch         =  -0.37      182  |   +1.49  393 |   -1.86 3164 |   +0.82 1493 |  South Alabama
1917  Jacoby Hill               =  -0.38      210  |   -0.66 2391 |   +0.28 1301 |   +4.01 1200 |  Kennesaw St.
1918  Jaden Winston             =  -0.38      200  |   -0.45 2200 |   +0.07 1573 |   +3.56 1244 |  Pacific
1919  Kordrick Turner           =  -0.38      177  |   -0.59 2334 |   +0.21 1389 |   -8.58 2396 |  Northwestern St.
1920  Jeremiah Johnson          =  -0.38       99  |   -0.30 2026 |   -0.08 1767 |   +1.23 1458 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Kelvin Odih               =  -0.38      162  |   -0.39 2131 |   +0.01 1646 |   +1.10 1470 |  Fordham
1922  Jaden Alexander           =  -0.38      294  |   +0.18 1460 |   -0.56 2317 |   +1.06 1474 |  CSU Bakersfield
1923  Chance Puryear            =  -0.38      181  |   -0.04 1712 |   -0.34 2082 |   -2.00 1792 |  Indiana St.
1924  Amar Hot                  =  -0.38      101  |   +0.49 1134 |   -0.87 2621 |  -11.49 2631 |  East Texas A&M
1925  Romari Robinson           =  -0.39      102  |   -0.01 1674 |   -0.38 2124 |   -9.78 2504 |  Sacramento St.
1926  Rodrigo Farias            =  -0.39      127  |   -0.31 2037 |   -0.08 1770 |   -6.95 2255 |  West Florida
1927  Evan Ramsey               =  -0.39      163  |   +0.01 1667 |   -0.39 2139 |   -7.98 2349 |  Wofford
1928  Elidjah Savane            =  -0.39      199  |   -1.15 2811 |   +0.77  776 |   -2.80 1878 |  Ga. Southern
1929  Jacob Beccles             =  -0.39      209  |   -0.51 2254 |   +0.12 1503 |   +2.11 1385 |  Cornell
1930  Kyrone Alexander          =  -0.39      350  |   -0.48 2229 |   +0.09 1543 |   -0.76 1646 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Mike Price                =  -0.39      291  |   +0.59 1047 |   -0.97 2702 |  -11.16 2610 |  Chicago St.
1932  Noah Otshudi              =  -0.39      339  |   -0.79 2518 |   +0.40 1169 |   +2.47 1349 |  Marshall
1933  Leroy Kelly IV            =  -0.39      242  |   -1.20 2846 |   +0.81  731 |   -5.13 2096 |  Tarleton St.
1934  Jacob Zhu                 =  -0.39      143  |   +0.63  996 |   -1.03 2740 |   -5.35 2118 |  Western Caro.
1935  Christian Jones           =  -0.39      155  |   -0.45 2197 |   +0.05 1602 |   -5.42 2126 |  Long Beach St.
1936  Trey Lewis                =  -0.39      236  |   +0.44 1177 |   -0.84 2588 |   -7.77 2335 |  Ball St.
1937  Miikka Muurinen           =  -0.40      187  |   +0.05 1609 |   -0.45 2195 |   +8.30  858 |  Arkansas
1938  Oliver Faubert            =  -0.40       73  |   +0.12 1531 |   -0.52 2282 |   -7.72 2330 |  Maine
1939  Max Alexander             =  -0.40      242  |   +1.02  679 |   -1.42 3002 |   +0.79 1499 |  Houston Christian
1940  Dayton Williams           =  -0.40       77  |   -0.45 2204 |   +0.05 1600 |   -0.53 1627 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Tate Laczkowski           =  -0.40      239  |   -0.34 2075 |   -0.06 1748 |   -3.85 1986 |  Army West Point
1942  Jahvin Carter             =  -0.40      284  |   +0.04 1628 |   -0.44 2185 |   -2.51 1846 |  Middle Tenn.
1943  Malek Gomma               =  -0.40      125  |   -0.48 2231 |   +0.07 1569 |   +0.64 1517 |  Utah
1944  Ethan Potter              =  -0.40      250  |   -0.14 1842 |   -0.27 2001 |   -9.98 2523 |  Utah Tech
1945  Oliver Spence             =  -0.41      110  |   +0.19 1451 |   -0.59 2356 |   -8.94 2429 |  Morgan St.
1946  Mason Lee                 =  -0.41      189  |   +0.17 1468 |   -0.58 2342 |   -4.12 2013 |  North Florida
1947  Semetri (TT) Carr         =  -0.41      176  |   -0.05 1723 |   -0.36 2110 |   +1.93 1396 |  California
1948  Shey Eberwein             =  -0.41      181  |   +0.02 1653 |   -0.43 2172 |   -7.13 2275 |  UTSA
1949  Abijah Franklin           =  -0.41      219  |   +0.04 1625 |   -0.45 2200 |   +2.96 1306 |  Furman
1950  AJ Rodriguez              =  -0.41      151  |   -0.80 2529 |   +0.39 1178 |  -20.87 3076 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Elliot Tulip              =  -0.41      108  |   +0.01 1663 |   -0.42 2165 |   -3.07 1907 |  Southern Miss.
1952  Jasiah Cannady            =  -0.41      242  |   -0.61 2347 |   +0.19 1415 |   -2.15 1808 |  UMass Lowell
1953  Tate McCubbin             =  -0.42      154  |   +1.24  529 |   -1.65 3104 |   -5.48 2128 |  UNI
1954  Lucas Lueth               =  -0.42      306  |   +0.25 1390 |   -0.67 2431 |   -0.45 1618 |  Penn
1955  Tim Hall Jr.              =  -0.42      114  |   -0.90 2603 |   +0.47 1079 |   -9.44 2468 |  West Florida
1956  Taye Moore                =  -0.42      161  |   -1.20 2845 |   +0.78  761 |   -7.43 2305 |  Western Ill.
1957  Cutter Sisk               =  -0.42      157  |   +0.57 1067 |   -1.00 2717 |   -7.60 2319 |  Wofford
1958  Edwin Daniel              =  -0.42       84  |   -1.19 2834 |   +0.76  779 |   -1.01 1678 |  SFA
1959  Patrick Tivnan Jr.        =  -0.43      117  |   -0.30 2021 |   -0.13 1830 |   -1.68 1762 |  Dartmouth
1960  Emondrek Erkins-Ford      =  -0.43      153  |   -0.05 1722 |   -0.38 2125 |   -4.76 2069 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Aaron Clark               =  -0.43      233  |   -0.00 1672 |   -0.42 2166 |   -5.54 2132 |  Little Rock
1962  Alexander Daushvili       =  -0.43      215  |   -0.73 2480 |   +0.31 1278 |   -1.56 1740 |  VMI
1963  Leif Moeller              =  -0.43      224  |   -0.34 2087 |   -0.08 1774 |   +3.22 1280 |  UTEP
1964  Quinn Gibson              =  -0.43      207  |   +0.85  824 |   -1.28 2925 |   +0.35 1546 |  Cornell
1965  Anthony Thompson          =  -0.43      183  |   -0.68 2421 |   +0.25 1349 |   +5.83 1043 |  Ohio St.
1966  Aidan Able                =  -0.43      314  |   -1.03 2710 |   +0.59  950 |   -8.18 2362 |  UMBC
1967  Keegan Harvey             =  -0.43      281  |   -1.60 3063 |   +1.17  458 |   -6.10 2185 |  Bryant
1968  Deshaun Jackson Jr.       =  -0.43      228  |   -0.94 2644 |   +0.51 1040 |   -4.56 2050 |  South Carolina St.
1969  Axton Perry               =  -0.43      135  |   +0.91  774 |   -1.34 2956 |  -10.65 2561 |  Southeast Mo. St.
1970  Lionel Larvadain          =  -0.43      119  |   -1.02 2703 |   +0.58  965 |  -20.10 3050 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Keshawn Fisher            =  -0.43      304  |   +1.60  338 |   -2.03 3207 |   -6.92 2254 |  Winthrop
1972  Isaiah Wilks              =  -0.44      126  |   -1.33 2928 |   +0.89  665 |   -9.45 2469 |  Louisiana
1973  DJ Hubbard                =  -0.44      279  |   -1.01 2698 |   +0.57  975 |   -2.18 1811 |  Charleston So.
1974  Christian Doerr           =  -0.44      193  |   -0.32 2057 |   -0.12 1807 |   +3.56 1246 |  Towson
1975  Trent Sisley              =  -0.44      100  |   +0.35 1281 |   -0.79 2540 |  +11.23  649 |  Indiana
1976  Jerry Ashley Jr.          =  -0.44      238  |   -0.32 2059 |   -0.12 1809 |   -7.35 2296 |  Navy
1977  Chancellor Perkins        =  -0.44      101  |   -0.27 2000 |   -0.17 1877 |   -7.91 2343 |  Grambling
1978  Kole Hanson               =  -0.45      215  |   -0.90 2608 |   +0.46 1102 |   -9.45 2470 |  Holy Cross
1979  Niko Bundalo              =  -0.45      117  |   -0.59 2339 |   +0.15 1481 |   -3.46 1942 |  UT Arlington
1980  Josh Jones                =  -0.45      157  |   -0.68 2426 |   +0.24 1362 |   -1.21 1701 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  JaVaughn Hannah           =  -0.45      274  |   +0.62 1015 |   -1.07 2775 |   +2.42 1353 |  San Jose St.
1982  Lucius Gibson-Savadel     =  -0.45      206  |   -0.77 2503 |   +0.32 1259 |  -19.76 3038 |  UMES
1983  Justin Redmond            =  -0.45      200  |   +0.00 1668 |   -0.45 2205 |   -8.65 2402 |  West Ga.
1984  Elijah Saunders           =  -0.45      126  |   +0.43 1192 |   -0.88 2627 |   +0.93 1485 |  Providence
1985  Camarion Bead             =  -0.45       75  |   -0.22 1944 |   -0.23 1952 |  -13.31 2763 |  Central Ark.
1986  Bol Dengdit               =  -0.45      208  |   -0.40 2151 |   -0.05 1726 |   -0.61 1633 |  Hawaii
1987  TJ Johnson                =  -0.45      295  |   -0.10 1793 |   -0.35 2089 |   -0.97 1673 |  VMI
1988  Julius Clark              =  -0.46       98  |   -0.84 2558 |   +0.38 1186 |  -11.50 2632 |  North Ala.
1989  Jaiden Haynes             =  -0.46      302  |   -0.54 2278 |   +0.09 1550 |   -3.93 1994 |  Youngstown St.
1990  David Fuchs               =  -0.46      159  |   -0.59 2330 |   +0.13 1499 |   +0.69 1509 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Andrew Ball               =  -0.46      151  |   +0.27 1359 |   -0.73 2490 |   -0.69 1642 |  Richmond
1992  Malik Messina-Moore       =  -0.46      243  |   +0.63  997 |   -1.10 2802 |   -1.72 1763 |  Illinois St.
1993  Gabe Cupps                =  -0.46      194  |   -0.05 1725 |   -0.41 2155 |   +2.24 1373 |  UIC
1994  Samuel Mbingazo           =  -0.46      113  |   -0.05 1721 |   -0.42 2158 |  -13.72 2793 |  Jacksonville
1995  TJ Coulter                =  -0.46      105  |   +0.21 1422 |   -0.67 2441 |   +3.13 1293 |  Nevada
1996  Michael Montano           =  -0.47       98  |   -0.01 1681 |   -0.45 2206 |  -10.71 2566 |  Southern Miss.
1997  Robbie Long III           =  -0.47      141  |   -0.78 2511 |   +0.31 1267 |  -10.20 2534 |  Loyola Maryland
1998  Najimi George             =  -0.47      100  |   -0.39 2132 |   -0.08 1772 |   -4.56 2051 |  Samford
1999  Amari McCottry            =  -0.47      270  |   -1.26 2882 |   +0.79  754 |   +3.69 1230 |  Saint Louis
2000  Jaylen Curry              =  -0.47      244  |   -0.60 2344 |   +0.13 1493 |   +4.59 1146 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Trevor Polite             =  -0.47      146  |   +1.36  457 |   -1.84 3158 |   -2.21 1819 |  NIU
2002  Ricky Liburd              =  -0.47      175  |   -0.13 1834 |   -0.35 2087 |   +3.19 1285 |  Michigan
2003  Logan Woods               =  -0.47      344  |   +0.70  934 |   -1.18 2862 |   -4.17 2016 |  Niagara
2004  KK Robinson               =  -0.47      112  |   -0.53 2267 |   +0.06 1594 |   -8.59 2398 |  New Mexico St.
2005  Tyler Lundblade           =  -0.48      195  |   -1.28 2896 |   +0.80  744 |   +5.78 1049 |  Tennessee
2006  Marcus Eaves              =  -0.48      148  |   +0.90  785 |   -1.37 2977 |  -11.46 2623 |  Southeast Mo. St.
2007  Sasha Savkov              =  -0.48      234  |   -0.56 2298 |   +0.08 1552 |   +0.27 1554 |  UT Martin
2008  MJ Thomas                 =  -0.48      140  |   +0.13 1518 |   -0.60 2368 |   -3.31 1929 |  UNLV
2009  Brannon Martinsen         =  -0.48      102  |   -1.18 2832 |   +0.70  827 |   +0.74 1506 |  San Diego
2010  Ty Davis                  =  -0.48      218  |   +1.32  489 |   -1.80 3149 |   -3.02 1902 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Duce Paschal              =  -0.48      140  |   -1.15 2810 |   +0.67  861 |   -1.73 1768 |  Indiana St.
2012  Zion Ibekwe               =  -0.48       75  |   -0.10 1790 |   -0.38 2127 |  -13.84 2798 |  Hampton
2013  Noah Treadwell            =  -0.48      197  |   -0.83 2553 |   +0.35 1214 |   -5.70 2153 |  South Carolina St.
2014  Dayton Forsythe           =  -0.48      121  |   -0.19 1905 |   -0.29 2027 |   +3.58 1241 |  Oklahoma
2015  T.J. Caldwell             =  -0.48      215  |   +0.41 1216 |   -0.89 2630 |   +0.48 1531 |  UAB
2016  Derek Goodman             =  -0.48      270  |   +0.58 1058 |   -1.06 2766 |   -9.38 2463 |  Mercer
2017  Josh Lowe                 =  -0.48      188  |   -0.06 1751 |   -0.42 2164 |   -9.46 2472 |  Eastern Ky.
2018  Jacobe Whitted            =  -0.49      118  |   +0.02 1654 |   -0.50 2269 |  -11.07 2600 |  North Ala.
2019  Jordyn Buchanan           =  -0.49      152  |   -0.51 2255 |   +0.03 1628 |   -0.79 1654 |  East Carolina
2020  Kwame Evans Jr.           =  -0.49      203  |   -0.80 2532 |   +0.31 1270 |   +2.18 1376 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Jake West                 =  -0.49      329  |   +0.68  953 |   -1.17 2850 |   -2.44 1842 |  Northwestern
2022  Alex Charlotin            =  -0.49       87  |   -0.67 2411 |   +0.18 1430 |   -5.04 2088 |  Marshall
2023  Colin Smith               =  -0.49      138  |   -0.85 2564 |   +0.36 1205 |   -4.07 2007 |  Northwestern
2024  Ismail Habib              =  -0.49      270  |   -0.34 2085 |   -0.15 1853 |  -10.24 2535 |  UIW
2025  TJ Crumble                =  -0.49      105  |   -1.32 2922 |   +0.82  724 |   +1.19 1464 |  North Texas
2026  Gasper Skorjanc           =  -0.50      246  |   -1.53 3031 |   +1.03  548 |   -8.90 2423 |  East Texas A&M
2027  Hassan Washington         =  -0.50      131  |   -0.91 2616 |   +0.41 1149 |   -6.42 2205 |  Grambling
2028  Alex Harper               =  -0.50      157  |   +0.11 1552 |   -0.60 2371 |   -2.86 1884 |  Charleston So.
2029  Gavin Lowe                =  -0.50      261  |   +0.23 1404 |   -0.73 2481 |  -10.78 2570 |  Weber St.
2030  Jaylen Robinson           =  -0.50      195  |   +0.02 1641 |   -0.52 2287 |   -1.77 1774 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jordan Clark              =  -0.50      222  |   -1.08 2758 |   +0.58  973 |  -11.02 2596 |  Montana
2032  Trey Campbell             =  -0.50      265  |   -0.59 2333 |   +0.08 1554 |   +0.45 1536 |  Utah
2033  Melakih Cunningham        =  -0.50      169  |   +0.51 1112 |   -1.02 2733 |   -5.57 2140 |  Missouri St.
2034  Darius Carr               =  -0.51      102  |   -0.66 2393 |   +0.15 1471 |   -7.41 2303 |  UTRGV
2035  Samu Adler                =  -0.51      188  |   -1.30 2912 |   +0.79  753 |   +4.88 1121 |  Butler
2036  Anthony Smith lll         =  -0.51      283  |   +1.89  221 |   -2.40 3247 |   -7.49 2310 |  Winthrop
2037  Preston Vandermyde        =  -0.51      133  |   +0.07 1591 |   -0.58 2347 |  -13.30 2762 |  Utah Tech
2038  Carl Daughtery Jr.        =  -0.51      197  |   +0.18 1454 |   -0.69 2454 |   -1.56 1739 |  Kansas City
2039  Ethan Greenberg           =  -0.51      158  |   +0.61 1023 |   -1.12 2824 |   -3.10 1914 |  Air Force
2040  Travis Perry              =  -0.51      117  |   -0.15 1854 |   -0.36 2112 |   +2.53 1340 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Eze Wali                  =  -0.51      183  |   -0.20 1914 |   -0.31 2052 |   -7.53 2314 |  West Florida
2042  Arterio Morris            =  -0.52      153  |   -0.83 2556 |   +0.32 1266 |   -6.77 2240 |  Tennessee St.
2043  Drew Harris               =  -0.52      221  |   -0.70 2438 |   +0.18 1438 |   -1.46 1723 |  Howard
2044  Amari Owens               =  -0.52       77  |   -0.52 2260 |   -0.00 1662 |  -13.62 2789 |  Eastern Ky.
2045  Jyi Dawkins               =  -0.52      112  |   +0.15 1488 |   -0.67 2434 |   -8.33 2367 |  Wofford
2046  Christian Henry           =  -0.52      171  |   -0.30 2032 |   -0.22 1946 |   -4.29 2029 |  Kent St.
2047  Rylan Parsley             =  -0.52      101  |   -0.07 1756 |   -0.46 2213 |   -2.81 1880 |  Fresno St.
2048  Deuce Jones               =  -0.53      268  |   -0.04 1708 |   -0.48 2241 |   +0.66 1513 |  UAB
2049  Antoine Arnett            =  -0.53       74  |   -0.87 2584 |   +0.35 1219 |   -5.38 2120 |  IU Indy
2050  Justin Menard             =  -0.53      231  |   +0.10 1558 |   -0.63 2392 |   -0.94 1670 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Randall Pettus II         =  -0.53      245  |   -0.29 2018 |   -0.24 1966 |   -6.09 2182 |  Elon
2052  Alex Cotton               =  -0.53      236  |   -1.14 2805 |   +0.61  924 |   -1.48 1728 |  Howard
2053  Christian Williams        =  -0.53      212  |   +0.53 1098 |   -1.06 2765 |   -1.21 1700 |  Cal St. Fullerton
2054  Isaac Dye                 =  -0.53      189  |   +0.44 1185 |   -0.97 2694 |   -5.38 2121 |  Abilene Christian
2055  Anderson Diaz             =  -0.53      155  |   -0.33 2069 |   -0.20 1918 |   -1.73 1766 |  Alabama
2056  Heri Bukinga              =  -0.53       86  |   -1.03 2715 |   +0.50 1054 |  -13.91 2806 |  Omaha
2057  Neo Avdalas               =  -0.54      100  |   +0.01 1662 |   -0.55 2302 |   +2.31 1367 |  North Carolina
2058  Karon Boyd                =  -0.54      304  |   -0.39 2133 |   -0.15 1858 |   -7.16 2281 |  Mercer
2059  Mambourou Mara            =  -0.54      183  |   -0.04 1705 |   -0.51 2273 |   +0.68 1510 |  Houston Christian
2060  Filip Borovicanin         =  -0.54      260  |   -0.32 2053 |   -0.22 1948 |   +4.27 1184 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Seth Amunrud              =  -0.54       75  |   -0.93 2632 |   +0.38 1183 |   -5.33 2113 |  Montana St.
2062  Stefan Marjanovic         =  -0.55      115  |   -1.02 2705 |   +0.47 1080 |  -11.05 2599 |  Monmouth
2063  David Bolden              =  -0.55      384  |   -0.69 2432 |   +0.14 1485 |  -11.24 2614 |  NJIT
2064  Binael Basil              =  -0.55      131  |   -1.05 2731 |   +0.50 1052 |   -7.97 2348 |  A&M-Corpus Christi
2065  Bryce Ford                =  -0.55      115  |   +0.67  963 |   -1.22 2894 |   +6.49  981 |  Arizona St.
2066  Aleksander Pachucki       =  -0.55      397  |   +0.00 1669 |   -0.56 2311 |  -10.80 2571 |  Bucknell
2067  Jinup Dobuol              =  -0.55      110  |   -1.82 3144 |   +1.27  398 |  -13.13 2753 |  Monmouth
2068  Christian Nitu            =  -0.56      103  |   -0.14 1844 |   -0.42 2163 |   -0.77 1650 |  McNeese
2069  Luke Susko                =  -0.56      146  |   +0.42 1206 |   -0.97 2703 |   -0.79 1655 |  Southern Ill.
2070  Chase Konieczny           =  -0.56      292  |   +0.89  799 |   -1.44 3011 |   -5.07 2092 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Joshua Osayanrhion        =  -0.56       99  |   +0.07 1595 |   -0.63 2388 |  -10.53 2555 |  Queens (NC)
2072  Deke Thompson             =  -0.56      239  |   -0.40 2149 |   -0.16 1869 |  -10.37 2545 |  Omaha
2073  Jared Taylor              =  -0.56      161  |   -1.50 3015 |   +0.93  618 |  -10.28 2540 |  Nicholls
2074  Daniel Ogunyemi           =  -0.56      246  |   +0.03 1632 |   -0.60 2359 |   -6.58 2225 |  Yale
2075  Markus Pastorcic-Straun   =  -0.56      157  |   +0.30 1332 |   -0.86 2613 |   -2.86 1887 |  IU Indy
2076  JaVar Daniel              =  -0.56       78  |   -0.41 2157 |   -0.15 1864 |   -7.74 2332 |  Tarleton St.
2077  Desmond Bellot Jr         =  -0.57       80  |   -1.50 3019 |   +0.93  621 |   -2.95 1895 |  Fordham
2078  Alex Constanza            =  -0.57      142  |   +0.62 1012 |   -1.19 2865 |   -2.04 1798 |  Pepperdine
2079  Bryce Cofield             =  -0.57      246  |   -1.02 2704 |   +0.45 1110 |   +0.37 1544 |  CSU Bakersfield
2080  Sir Mohammed              =  -0.57       90  |   -0.67 2410 |   +0.10 1530 |   -6.69 2231 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Mason Blazer              =  -0.57      167  |   +0.21 1424 |   -0.78 2532 |   -0.75 1645 |  FIU
2082  Bo Aldridge               =  -0.57      232  |   +0.15 1481 |   -0.73 2483 |   -9.71 2494 |  East Texas A&M
2083  Luke Flynn                =  -0.57      145  |   -0.01 1682 |   -0.56 2315 |  -12.68 2721 |  Wofford
2084  Jordyn Kee                =  -0.57      101  |   -1.09 2765 |   +0.52 1034 |   -6.78 2242 |  Radford
2085  David Simon               =  -0.57      119  |   -0.21 1926 |   -0.36 2108 |  -13.50 2778 |  West Ga.
2086  Matt Mbole                =  -0.57       90  |   -1.16 2815 |   +0.58  966 |   -0.88 1661 |  UAB
2087  Clen David Jacob Moore    =  -0.58      142  |   +0.23 1402 |   -0.81 2560 |   -4.39 2035 |  Merrimack
2088  Chase Cormier             =  -0.58      193  |   -0.33 2062 |   -0.25 1980 |   -6.48 2219 |  The Citadel
2089  Justin Burns              =  -0.58      133  |   -0.46 2211 |   -0.12 1813 |   -0.09 1582 |  Drake
2090  Regimantas Ciunys         =  -0.58      112  |   -1.47 3001 |   +0.89  662 |  -10.36 2544 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  JoJo Wallace              =  -0.58      153  |   -0.22 1935 |   -0.37 2113 |   -2.99 1898 |  Sacred Heart
2092  Dragos Lungu              =  -0.58      256  |   +0.33 1304 |   -0.92 2652 |   -1.48 1730 |  Fresno St.
2093  Nehemiah Reedus           =  -0.59      107  |   -0.91 2622 |   +0.33 1247 |   -9.73 2496 |  Delaware St.
2094  Omer Mayer                =  -0.59      143  |   -1.67 3087 |   +1.08  514 |   -1.45 1720 |  Purdue
2095  Amir Danforth             =  -0.59       79  |   +0.96  733 |   -1.54 3059 |   -9.53 2478 |  North Dakota St.
2096  Bishop Boswell            =  -0.59      196  |   -0.81 2540 |   +0.22 1377 |   -0.64 1636 |  Maryland
2097  Dennis Johnson III        =  -0.59      262  |   +0.78  870 |   -1.37 2976 |   -3.87 1988 |  Portland St.
2098  Pedro Santos              =  -0.60      200  |   -0.44 2187 |   -0.16 1866 |   -7.66 2326 |  UAlbany
2099  Isaiah Langham            =  -0.60      200  |   +0.02 1642 |   -0.62 2384 |   -3.59 1954 |  Brown
2100  Edouard Benoit            =  -0.60      216  |   +0.39 1231 |   -0.99 2715 |   -1.36 1714 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Pharrel Payne             =  -0.60      261  |   +0.20 1441 |   -0.80 2547 |   +0.24 1556 |  Maryland
2102  Kareem Watson             =  -0.60      179  |   -0.68 2423 |   +0.08 1558 |  -21.24 3082 |  Wagner
2103  Peyton Heiss              =  -0.60      219  |   -0.58 2316 |   -0.02 1688 |   -2.01 1794 |  IU Indy
2104  Rashund Washington Jr     =  -0.60      222  |   -0.21 1929 |   -0.39 2138 |   +2.15 1379 |  UIC
2105  Timo George               =  -0.61      187  |   -0.31 2040 |   -0.30 2032 |   -6.48 2218 |  Portland
2106  Owen Mackay               =  -0.61      258  |   -0.26 1980 |   -0.35 2092 |   -9.54 2479 |  Utah Tech
2107  John Squire               =  -0.61      247  |   -0.67 2409 |   +0.06 1590 |   -0.39 1610 |  New Hampshire
2108  Alexander Lesburt Jr.     =  -0.62      314  |   -0.67 2414 |   +0.06 1598 |   -3.36 1934 |  Merrimack
2109  Josiah Johnson            =  -0.62      167  |   -1.15 2812 |   +0.53 1018 |   -1.67 1758 |  UC Irvine
2110  Miguel Allen              =  -0.62       77  |   -0.30 2033 |   -0.32 2059 |   -2.77 1874 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Jadin Collins-Roberts     =  -0.62      273  |   -1.37 2956 |   +0.75  784 |   -2.60 1857 |  Marist
2112  Zoumana Traore            =  -0.62      232  |   -2.10 3197 |   +1.48  281 |   -6.81 2245 |  New Haven
2113  Novak Manojlovic          =  -0.62      119  |   -0.57 2305 |   -0.06 1739 |   -9.78 2503 |  Manhattan
2114  Connor Lyons              =  -0.62       85  |   -1.10 2772 |   +0.47 1077 |  -12.23 2689 |  Bryant
2115  Darryl Simmons II         =  -0.63       93  |   -0.36 2104 |   -0.27 1998 |   +1.74 1421 |  Villanova
2116  Ryan Agarwal              =  -0.63      193  |   -0.66 2392 |   +0.03 1617 |   -1.03 1681 |  Loyola Chicago
2117  Jaevian Alston            =  -0.63       99  |   -0.29 2011 |   -0.34 2078 |   -9.71 2495 |  Coastal Carolina
2118  Jamar Livingston          =  -0.63      118  |   -1.21 2848 |   +0.58  972 |   -7.13 2274 |  Youngstown St.
2119  Jacob Taylor              =  -0.63      307  |   -1.25 2876 |   +0.62  912 |   -2.21 1820 |  Charleston So.
2120  Dan Mukuna                =  -0.63      202  |   -0.53 2269 |   -0.10 1791 |   -7.00 2261 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Justin Johnson            =  -0.63      246  |   -1.40 2969 |   +0.77  773 |  -12.01 2675 |  LIU
2122  Amire Robinson            =  -0.64       90  |   -0.08 1775 |   -0.55 2309 |   -8.77 2411 |  Oral Roberts
2123  Holden Pierre-Louis       =  -0.64       83  |   -0.99 2680 |   +0.35 1213 |  -12.07 2680 |  Quinnipiac
2124  Quinn Costello            =  -0.64      213  |   +0.31 1328 |   -0.95 2684 |   +0.95 1481 |  Michigan
2125  Trevor Best               =  -0.64      258  |   -0.76 2497 |   +0.12 1514 |   +0.62 1519 |  East Carolina
2126  Adam Oumiddoch            =  -0.64      113  |   +0.39 1239 |   -1.03 2744 |   +3.27 1276 |  Villanova
2127  Landon Williams           =  -0.65      175  |   -0.06 1739 |   -0.59 2355 |   -6.20 2194 |  Dartmouth
2128  PHOENIX.WOODSON           =  -0.65       82  |   -0.15 1855 |   -0.50 2260 |   -7.40 2302 |  New Mexico St.
2129  Rashaan Mbemba            =  -0.65      167  |   -0.39 2135 |   -0.26 1988 |   -2.69 1866 |  Colorado St.
2130  Spence Wewe               =  -0.65      138  |   -0.26 1991 |   -0.39 2132 |  -10.28 2541 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Caleb Walker              =  -0.66      303  |   +0.55 1083 |   -1.21 2884 |   -2.53 1851 |  Air Force
2132  Elijah Perkins            =  -0.66      142  |   -1.05 2735 |   +0.40 1170 |   -6.74 2236 |  Saint Peter's
2133  Willan Marie-Anais        =  -0.66      169  |   +0.11 1542 |   -0.77 2521 |   -5.70 2152 |  Abilene Christian
2134  Cheick Sylla              =  -0.66       91  |   -0.48 2232 |   -0.18 1898 |   -4.84 2073 |  Massachusetts
2135  Jon Mani                  =  -0.66      215  |   -0.90 2609 |   +0.24 1353 |   -6.43 2210 |  UNC Greensboro
2136  Ryder Bradley             =  -0.66      296  |   +0.31 1327 |   -0.97 2700 |  -16.06 2899 |  Oakland
2137  Zion Stanford             =  -0.66      266  |   -0.54 2275 |   -0.12 1816 |   +2.41 1355 |  Towson
2138  Cbo Newton                =  -0.66      103  |   -0.21 1922 |   -0.46 2207 |   -7.27 2286 |  Tennessee Tech
2139  Amar Amkou                =  -0.66      147  |   -1.18 2833 |   +0.52 1031 |   -1.59 1745 |  North Texas
2140  Mathis Courbon            =  -0.67      102  |   -0.97 2669 |   +0.31 1276 |   +5.85 1039 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Felipe Minzer             =  -0.67      220  |   -1.01 2693 |   +0.34 1223 |   -9.46 2471 |  Austin Peay
2142  Jamari Phillips           =  -0.67      202  |   -0.74 2481 |   +0.07 1579 |   -4.07 2009 |  Washington St.
2143  Zack Parks                =  -0.67      200  |   -0.32 2050 |   -0.35 2096 |   -2.86 1885 |  North Dakota
2144  Vukasin Todorovic         =  -0.67       99  |   -1.11 2781 |   +0.44 1119 |   -6.45 2212 |  Niagara
2145  Caden Harris              =  -0.67      129  |   +0.12 1522 |   -0.80 2544 |  -15.64 2881 |  North Ala.
2146  Brandin Cummings          =  -0.67      128  |   +0.58 1059 |   -1.25 2912 |   -4.25 2025 |  Memphis
2147  Gerlouis Tokody           =  -0.67       73  |   -0.70 2441 |   +0.03 1626 |  -22.50 3118 |  UMES
2148  Josiah Lawson             =  -0.67      171  |   -0.61 2355 |   -0.06 1746 |   -0.47 1620 |  Howard
2149  Isaiah Carroll            =  -0.67      100  |   -0.78 2509 |   +0.10 1526 |   -5.99 2175 |  Penn
2150  Peter Kramer              =  -0.67      116  |   +0.41 1215 |   -1.08 2792 |   -3.21 1923 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  McCaden Adams             =  -0.67      306  |   +0.24 1394 |   -0.92 2655 |   -6.15 2189 |  Long Beach St.
2152  Kaiden Myers              =  -0.67       74  |   -0.33 2066 |   -0.34 2081 |   -6.00 2176 |  Rice
2153  Sherman Weatherspoon IV   =  -0.68      112  |   -0.76 2496 |   +0.08 1553 |   -1.10 1689 |  Utah Valley
2154  Emanuel Richards          =  -0.68      193  |   -0.74 2484 |   +0.06 1586 |   -1.03 1683 |  Eastern Mich.
2155  Rollie Castineyra         =  -0.68       80  |   -1.21 2853 |   +0.53 1020 |   -5.24 2107 |  Massachusetts
2156  Carter Hopoi              =  -0.68      236  |   -0.64 2381 |   -0.04 1707 |   -0.18 1590 |  Valparaiso
2157  Adrame Diongue            =  -0.68      121  |   -0.85 2566 |   +0.17 1454 |   -9.95 2521 |  New Mexico St.
2158  Zion Sensley              =  -0.68      319  |   -0.21 1932 |   -0.47 2222 |   +1.64 1433 |  LMU (CA)
2159  Edir Ortiz                =  -0.68      162  |   +0.05 1605 |   -0.73 2491 |   -2.52 1848 |  Purdue Fort Wayne
2160  Robert Jennings           =  -0.68      108  |   -1.00 2691 |   +0.32 1260 |   -0.43 1613 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kenyata Carbon            =  -0.69      136  |   +0.32 1314 |   -1.01 2727 |   -6.43 2208 |  Morehead St.
2162  Cameron Love              =  -0.69      118  |   +0.12 1536 |   -0.81 2559 |   -2.18 1813 |  Kansas City
2163  Yvens Paul                =  -0.69      149  |   -0.66 2394 |   -0.03 1697 |  -11.76 2654 |  Eastern Ky.
2164  Jason Singleton           =  -0.69      206  |   +0.09 1569 |   -0.79 2539 |   -8.57 2393 |  Harvard
2165  Marcus Whitlock           =  -0.69      200  |   +0.43 1193 |   -1.12 2826 |   -4.17 2019 |  Middle Tenn.
2166  Jayshayne Woodard         =  -0.69       77  |   -0.29 2010 |   -0.41 2147 |   -4.24 2024 |  East Carolina
2167  Steven Reynolds III       =  -0.70      166  |   -0.67 2415 |   -0.02 1689 |   -5.55 2135 |  California Baptist
2168  Chad Moodie               =  -0.70      215  |   -0.20 1916 |   -0.49 2255 |   -4.27 2026 |  App State
2169  Zaxton King               =  -0.70      105  |   -0.97 2665 |   +0.27 1314 |   -4.57 2053 |  Illinois St.
2170  DJ Shine                  =  -0.70      232  |   -0.38 2128 |   -0.32 2056 |   -8.05 2354 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Brandon Stores Jr.        =  -0.70      244  |   -0.81 2535 |   +0.11 1521 |  -11.99 2673 |  NJIT
2172  Jalen Harper              =  -0.70       97  |   +0.13 1517 |   -0.83 2576 |   +5.82 1044 |  Rhode Island
2173  Parker Seithel            =  -0.70       97  |   -0.43 2178 |   -0.27 2011 |  -10.28 2539 |  Lindenwood
2174  KiJan Robinson            =  -0.70      119  |   -1.05 2737 |   +0.35 1212 |   -4.70 2064 |  Binghamton
2175  Clayton Jewell            =  -0.70       93  |   -0.51 2250 |   -0.19 1913 |  -13.90 2803 |  Southeast Mo. St.
2176  Trey Boyd III             =  -0.70       81  |   -0.63 2370 |   -0.08 1766 |  -12.42 2700 |  Hofstra
2177  Alex Godley               =  -0.70      171  |   +0.60 1033 |   -1.30 2938 |   -9.85 2510 |  West Florida
2178  Owen Larson               =  -0.70      289  |   -0.85 2565 |   +0.15 1478 |   -1.72 1765 |  Drake
2179  Evan Mahaffey             =  -0.71      202  |   -1.21 2847 |   +0.50 1055 |   +3.15 1290 |  Akron
2180  Trey Miller               =  -0.71      151  |   -0.89 2599 |   +0.18 1427 |  -16.37 2922 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Ethan Sage                =  -0.72      182  |   -0.05 1732 |   -0.66 2423 |   -2.11 1804 |  Belmont
2182  KJ Torbert                =  -0.72       94  |   +1.03  669 |   -1.75 3136 |   -5.01 2085 |  Bowling Green
2183  Sano Rutatika             =  -0.72      171  |   +0.41 1210 |   -1.13 2829 |   -9.32 2459 |  West Florida
2184  Troy Henderson            =  -0.72      105  |   -0.22 1945 |   -0.49 2252 |   +1.88 1405 |  Tennessee
2185  Fredy-Salam Sylla         =  -0.72      181  |   -0.66 2395 |   -0.06 1737 |   -8.63 2401 |  Southern Ind.
2186  Patrick McDonough         =  -0.72       84  |   -0.47 2222 |   -0.25 1981 |   -5.73 2157 |  Army West Point
2187  Raúl Villar               =  -0.72      213  |   -0.08 1774 |   -0.64 2398 |   -7.01 2263 |  Elon
2188  Ethan Griffin             =  -0.72      111  |   -0.81 2541 |   +0.09 1540 |  -24.04 3143 |  Alcorn
2189  BB.WASHINGTON             =  -0.73      122  |   +0.21 1417 |   -0.94 2677 |   -7.00 2260 |  FGCU
2190  Luca Soroa Schaller       =  -0.73      384  |   +0.04 1621 |   -0.77 2522 |  -10.94 2587 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Xavier Booker             =  -0.73      147  |   -0.07 1765 |   -0.66 2415 |   +4.34 1175 |  UCLA
2192  Kayden Allen              =  -0.73      122  |   -0.16 1864 |   -0.57 2335 |   +0.42 1541 |  Georgia Tech
2193  Malik Olafioye            =  -0.73      137  |   -0.59 2336 |   -0.14 1845 |  -11.47 2626 |  Chicago St.
2194  Armonii Benjamin          =  -0.73       87  |   -0.62 2360 |   -0.11 1805 |  -25.63 3177 |  Southern U.
2195  Damarion Bonds            =  -0.73      165  |   -0.54 2280 |   -0.19 1902 |  -16.73 2936 |  Alabama St.
2196  Jaylan Ouwinga            =  -0.73      282  |   -0.88 2588 |   +0.15 1479 |   -4.39 2037 |  Toledo
2197  Jaden Newell              =  -0.73       94  |   +0.34 1287 |   -1.08 2785 |  -18.52 3012 |  Jacksonville
2198  Ben Brown                 =  -0.73      126  |   -0.95 2654 |   +0.22 1382 |   -1.59 1744 |  Dartmouth
2199  Mooda Gittens             =  -0.73      107  |   +0.19 1449 |   -0.93 2662 |   -8.71 2405 |  Sacred Heart
2200  Frank Oguche              =  -0.74      176  |   +0.05 1613 |   -0.78 2531 |   -0.06 1580 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Ronald Jessamy            =  -0.74      122  |   -0.69 2436 |   -0.04 1723 |   +8.84  827 |  Texas St.
2202  Jaylen Hunter-Coleman     =  -0.74       75  |   -0.23 1950 |   -0.51 2278 |   -3.53 1949 |  San Francisco
2203  Matthew Zobrist           =  -0.74      151  |   -0.35 2095 |   -0.39 2134 |   -3.78 1979 |  Belmont
2204  Isaiah Sullivan           =  -0.74      220  |   -0.37 2119 |   -0.37 2114 |   -2.91 1892 |  Delaware St.
2205  Rickey Bradley            =  -0.74      281  |   -0.65 2385 |   -0.09 1780 |   -1.73 1767 |  VMI
2206  Josh Ojianwuna            =  -0.74      112  |   +0.18 1458 |   -0.92 2659 |   +1.95 1394 |  Ohio St.
2207  Michelangelo Oberti       =  -0.74      245  |   +0.78  873 |   -1.52 3053 |   -2.42 1838 |  Boston U.
2208  Osiris Grady              =  -0.74      169  |   -1.01 2696 |   +0.27 1322 |  -10.87 2580 |  Sacramento St.
2209  Christian Gibson          =  -0.74      252  |   +0.90  784 |   -1.64 3095 |  -10.03 2525 |  Utah Tech
2210  Jordan Ellerbee           =  -0.74      161  |   -1.26 2886 |   +0.52 1027 |   +3.41 1259 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Aidan Losiewicz           =  -0.75      105  |   -0.10 1794 |   -0.64 2402 |  -11.07 2601 |  New Haven
2212  Nick Coval                =  -0.75      108  |   -1.39 2963 |   +0.65  882 |   +3.36 1267 |  Davidson
2213  Julius Halaifonua         =  -0.75      218  |   +0.02 1652 |   -0.76 2517 |   +8.24  862 |  Oklahoma St.
2214  Filip Radaković           =  -0.75       79  |   -0.66 2389 |   -0.09 1781 |   +1.10 1469 |  Lamar University
2215  Amani Lyles               =  -0.75      100  |   -0.73 2476 |   -0.02 1684 |   +3.57 1242 |  Cincinnati
2216  Peyton Smith              =  -0.75      204  |   -0.94 2639 |   +0.19 1421 |   -2.96 1896 |  Fairfield
2217  Aleix Sempere             =  -0.75      128  |   -0.69 2433 |   -0.06 1745 |   -9.07 2437 |  West Ga.
2218  Keyon Kensie Jr.          =  -0.75       81  |   -0.18 1892 |   -0.57 2339 |   -3.80 1980 |  Nevada
2219  AT Manyuon                =  -0.76      163  |   -1.26 2884 |   +0.50 1056 |  -19.93 3044 |  Jackson St.
2220  Deuce Drake               =  -0.76      115  |   +0.53 1103 |   -1.29 2931 |   -6.10 2186 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Elijah Garner             =  -0.76      200  |   +0.08 1588 |   -0.84 2592 |   -9.38 2464 |  Idaho St.
2222  Yakhya Diop               =  -0.76      204  |   -1.17 2827 |   +0.41 1156 |   -5.89 2170 |  Mount St. Mary's
2223  Cameron Ward              =  -0.77      163  |   +0.36 1274 |   -1.12 2823 |   +6.17 1012 |  Michigan St.
2224  Trevor Roe                =  -0.77      312  |   -0.73 2474 |   -0.04 1710 |  -10.25 2536 |  Le Moyne
2225  Kenneth Francis Jr.       =  -0.77      111  |   +0.39 1238 |   -1.16 2845 |   -5.97 2172 |  Brown
2226  Isaiah Barganier          =  -0.77      111  |   -1.02 2708 |   +0.25 1337 |  -19.84 3041 |  Alabama St.
2227  Gabrielius Jokubauskas    =  -0.77      138  |   +0.14 1499 |   -0.91 2643 |   -9.49 2475 |  Northern Ky.
2228  Chris Mubiru              =  -0.77      222  |   +0.81  847 |   -1.59 3075 |   -0.08 1581 |  Houston Christian
2229  Bryson Wheatfall          =  -0.78       81  |   -1.04 2722 |   +0.27 1323 |  -12.45 2704 |  A&M-Corpus Christi
2230  Jayden Williams           =  -0.78      177  |   -0.32 2046 |   -0.46 2215 |   -4.21 2022 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  De'Vion Lavergne          =  -0.78      198  |   -0.80 2533 |   +0.03 1623 |   -9.11 2444 |  Louisiana
2232  Ethan Marten-Coney        =  -0.78       75  |   -0.63 2378 |   -0.15 1855 |  -15.34 2864 |  Bucknell
2233  Maguire Mitchell          =  -0.78      250  |   -1.18 2831 |   +0.40 1163 |   -2.88 1889 |  Indiana St.
2234  Donovan Rakotonanahary    =  -0.78      185  |   -0.35 2096 |   -0.43 2174 |   -7.51 2313 |  Northern Ky.
2235  Jayden Cooper             =  -0.78      156  |   -1.72 3108 |   +0.94  614 |   -5.89 2169 |  ETSU
2236  Andre Mills               =  -0.78      197  |   -0.10 1791 |   -0.68 2449 |   +2.21 1374 |  Maryland
2237  EJ Ryans                  =  -0.79      249  |   +0.38 1246 |   -1.17 2857 |   +1.40 1452 |  South Dakota St.
2238  RJ Smith                  =  -0.79      165  |   -1.43 2983 |   +0.64  888 |   -5.10 2094 |  La Salle
2239  Kole Grandison            =  -0.79       89  |   -0.13 1832 |   -0.67 2432 |   +6.64  973 |  Texas St.
2240  Samuel Obenjo             =  -0.79      204  |   -0.98 2673 |   +0.19 1424 |  -13.10 2751 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  JJ Chaikovsky             =  -0.79      117  |   -0.36 2108 |   -0.43 2181 |   -8.45 2377 |  Long Beach St.
2242  Kerrington Kiel           =  -0.80      256  |   -0.09 1785 |   -0.70 2462 |   -6.50 2222 |  Troy
2243  Xavier Thomas             =  -0.80      239  |   -2.05 3190 |   +1.25  409 |   -8.17 2361 |  Saint Peter's
2244  Kam Martin                =  -0.80      243  |   -0.29 2016 |   -0.51 2276 |   -6.46 2216 |  Denver
2245  Kaan Onat                 =  -0.80      161  |   -0.66 2390 |   -0.14 1847 |   -2.16 1810 |  UT Martin
2246  Davis Molnar              =  -0.80       75  |   -1.78 3130 |   +0.98  587 |   -1.67 1757 |  Furman
2247  Hamoudy Mashhour          =  -0.80      157  |   +0.13 1514 |   -0.93 2669 |  -18.08 2992 |  Oakland
2248  Erik Taylor               =  -0.80      195  |   -0.04 1703 |   -0.77 2520 |   -9.62 2487 |  Presbyterian
2249  Michael Parrotta          =  -0.81      120  |   -0.54 2281 |   -0.26 1994 |   -7.61 2322 |  Quinnipiac
2250  Matt Bewley               =  -0.81       76  |   -0.88 2592 |   +0.07 1570 |  -18.34 3003 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Larry Hughes II           =  -0.81      184  |   -1.07 2751 |   +0.26 1326 |  -11.10 2604 |  Sacramento St.
2252  Brandon McCreesh          =  -0.81      269  |   -1.00 2688 |   +0.19 1422 |  -12.80 2730 |  UIW
2253  Afan Trnka                =  -0.81      229  |   -1.00 2690 |   +0.19 1418 |   -9.07 2438 |  Southern Ind.
2254  Evan Haywood              =  -0.81      241  |   +0.43 1190 |   -1.25 2910 |   -1.46 1724 |  Pepperdine
2255  Matthew Hampton           =  -0.81      255  |   -0.35 2088 |   -0.47 2223 |   +0.53 1524 |  Chattanooga
2256  Derek Edmond              =  -0.82      299  |   -1.45 2991 |   +0.64  896 |   -6.02 2178 |  USC Upstate
2257  Nicholas Errica           =  -0.82       72  |   -0.55 2287 |   -0.27 1999 |  -11.55 2638 |  Charleston So.
2258  Joseph Hunter             =  -0.82      125  |   -0.21 1931 |   -0.60 2372 |  -21.13 3079 |  Southern U.
2259  Josiah LeGree             =  -0.82      159  |   +0.47 1146 |   -1.29 2932 |   -8.50 2383 |  UTSA
2260  Thomas Batties II         =  -0.82      288  |   -1.60 3065 |   +0.78  762 |   -9.29 2455 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Justus McNair             =  -0.82      200  |   -0.16 1859 |   -0.67 2430 |   -1.98 1787 |  Valparaiso
2262  Izaiah Day                =  -0.82      111  |   +0.85  826 |   -1.67 3109 |  -13.26 2759 |  Morehead St.
2263  Jake Blackburn            =  -0.82      115  |   -0.42 2165 |   -0.41 2150 |   -5.63 2147 |  Binghamton
2264  Stef van Bussel           =  -0.82      196  |   -0.40 2145 |   -0.43 2170 |   -4.38 2033 |  South Dakota
2265  Torrey Brooks Jr          =  -0.82      163  |   -0.60 2342 |   -0.22 1951 |  -11.07 2602 |  Monmouth
2266  Mykolaus Ivanauskas       =  -0.82      112  |   -0.45 2205 |   -0.37 2117 |   -2.20 1816 |  NIU
2267  Jaren Curtis              =  -0.83       91  |   -0.05 1738 |   -0.77 2523 |  -24.14 3148 |  Wagner
2268  Mateen Rafiq              =  -0.83      219  |   -0.25 1970 |   -0.58 2345 |   -0.63 1635 |  Cornell
2269  Anthony Finkley           =  -0.83      243  |   -0.37 2115 |   -0.46 2209 |   -2.79 1877 |  La Salle
2270  Mason Watkins             =  -0.83      223  |   -1.74 3115 |   +0.91  644 |  -10.58 2557 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Vuk Boskovic              =  -0.83      221  |   -1.70 3100 |   +0.87  687 |  -14.64 2842 |  Bethune-Cookman
2272  Quinton Perkins II        =  -0.83      299  |   -0.12 1827 |   -0.71 2467 |   -9.37 2461 |  Mercer
2273  Jasir Rencher             =  -0.83       84  |   -0.82 2542 |   -0.02 1683 |   -2.34 1832 |  Washington
2274  Jack Riley                =  -0.83      278  |   -0.36 2103 |   -0.47 2230 |   -8.55 2389 |  Western Ill.
2275  Mihailo Stijovic          =  -0.83       94  |   -1.31 2917 |   +0.48 1075 |  -19.90 3043 |  Florida A&M
2276  Misha Bednostin           =  -0.83      110  |   -0.82 2544 |   -0.02 1682 |   -9.76 2500 |  Lafayette
2277  Ray Cuevas                =  -0.84      208  |   -2.21 3218 |   +1.37  346 |   -4.92 2078 |  Brown
2278  Junior Sileu              =  -0.84       81  |   -1.01 2699 |   +0.17 1443 |  -16.37 2921 |  Nicholls
2279  Rashawn Inglemon          =  -0.84      285  |   +1.18  568 |   -2.02 3202 |   -3.13 1916 |  Campbell
2280  Iliam Fevry               =  -0.84      172  |   +0.02 1640 |   -0.86 2608 |   -4.17 2018 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Ray Adams                 =  -0.84      117  |   +0.09 1579 |   -0.93 2667 |   +3.56 1243 |  Seattle U
2282  Clayton Everett, Jr       =  -0.84       87  |   -0.80 2531 |   -0.04 1713 |   -9.61 2486 |  South Carolina St.
2283  Chase DeGraffenried       =  -0.84      181  |   -0.81 2538 |   -0.03 1700 |  -11.53 2635 |  Southern Utah
2284  Taj Walters               =  -0.85      146  |   +0.11 1554 |   -0.95 2685 |   -9.56 2481 |  Little Rock
2285  Belal El Shakery          =  -0.85      125  |   +0.38 1250 |   -1.23 2898 |  -20.25 3054 |  Oakland
2286  Austin Goode              =  -0.85      161  |   -1.07 2750 |   +0.22 1375 |  -12.88 2738 |  Cal Poly
2287  Josiah Sabino             =  -0.85      336  |   -0.24 1966 |   -0.61 2375 |   -5.58 2141 |  Manhattan
2288  Donovan Oday              =  -0.85      306  |   +0.94  740 |   -1.79 3148 |   -5.30 2111 |  Troy
2289  Darius Kane               =  -0.86      204  |   -0.67 2402 |   -0.19 1904 |  -11.18 2611 |  N.C. Central
2290  Bencao Vungo              =  -0.86      278  |   -0.55 2289 |   -0.31 2044 |  -18.31 3000 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Dom Aekins                =  -0.86      260  |   -0.79 2527 |   -0.06 1750 |   -4.74 2067 |  Youngstown St.
2292  KaiMani Murdock           =  -0.86      133  |   -1.55 3043 |   +0.69  837 |   -8.03 2352 |  Lafayette
2293  Cameron Hiatt             =  -0.86      177  |   -0.05 1727 |   -0.81 2565 |   -7.11 2271 |  Dartmouth
2294  Rashaad Davis             =  -0.86      260  |   +0.56 1072 |   -1.42 3006 |  -13.03 2746 |  Southern Utah
2295  Keyshawn Mitchell         =  -0.86      260  |   -0.68 2427 |   -0.18 1888 |   -3.53 1948 |  Iona
2296  Mason Nicholson           =  -0.86      105  |   -0.24 1967 |   -0.62 2380 |   -3.67 1964 |  Georgia St.
2297  Will Occomy               =  -0.86       74  |   -1.89 3167 |   +1.03  547 |  -13.81 2797 |  Robert Morris
2298  Chiante Tramble           =  -0.86       90  |   -0.23 1955 |   -0.63 2390 |   -9.94 2519 |  Northern Colo.
2299  Yohandry Ortiz            =  -0.86      147  |   +0.17 1472 |   -1.03 2742 |  -14.66 2844 |  LSU New Orleans
2300  DJ Daniel                 =  -0.86      123  |   -0.16 1873 |   -0.70 2460 |  -11.20 2612 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tomas Valentiny           =  -0.87       90  |   -0.83 2551 |   -0.04 1708 |   +0.00 1576 |  Stony Brook
2302  Isaiah Kalala             =  -0.87       87  |   -1.31 2918 |   +0.44 1116 |   -8.80 2414 |  Longwood
2303  Jordan Stiemke            =  -0.87      309  |   -0.15 1858 |   -0.71 2471 |   -6.05 2181 |  Jacksonville St.
2304  Isaac Taveras             =  -0.87      282  |   -1.72 3104 |   +0.85  704 |   -5.26 2109 |  Southern Miss.
2305  Isaiah Rogers             =  -0.87      133  |   -0.86 2573 |   -0.02 1685 |   +3.61 1237 |  Stanford
2306  Augusto Cassia            =  -0.88      202  |   -1.80 3140 |   +0.93  624 |   +1.96 1393 |  UTEP
2307  Josh Smith                =  -0.88      120  |   -0.39 2140 |   -0.48 2238 |   -2.42 1839 |  Duquesne
2308  Trey Moss                 =  -0.88      186  |   +0.40 1230 |   -1.27 2921 |   -3.99 1999 |  La Salle
2309  Louis Bond                =  -0.88      336  |   +0.65  975 |   -1.53 3056 |   -2.68 1864 |  Northeastern
2310  Zach Matulu               =  -0.88      241  |   +0.09 1575 |   -0.97 2696 |   -5.97 2173 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Justas Stonkus            =  -0.88      232  |   -0.26 1985 |   -0.62 2383 |   -3.81 1982 |  California Baptist
2312  Joven Dulay               =  -0.88      104  |   +0.81  849 |   -1.69 3118 |  -11.81 2657 |  Idaho St.
2313  Jaylin Craine             =  -0.88       85  |   -1.31 2916 |   +0.43 1138 |  -26.70 3196 |  Alcorn
2314  Stephaun Walker           =  -0.88      219  |   -0.79 2526 |   -0.09 1777 |   -4.61 2056 |  Alabama A&M
2315  Ian Imegwu                =  -0.88      110  |   -0.41 2161 |   -0.47 2225 |   -3.59 1952 |  Cornell
2316  Jaiun Simon               =  -0.88       96  |   -0.89 2593 |   +0.00 1655 |   +0.44 1537 |  Dayton
2317  Jamari Piercy             =  -0.88      182  |   -1.49 3012 |   +0.61  932 |  -15.38 2868 |  Coppin St.
2318  Doyel Cockrill III        =  -0.89      243  |   -0.71 2450 |   -0.18 1890 |   -9.87 2513 |  Nicholls
2319  Trent Middleton Jr.       =  -0.89      110  |   -0.70 2442 |   -0.19 1903 |   -8.72 2406 |  Louisiana
2320  Lucas Hobin               =  -0.89      272  |   +0.75  902 |   -1.63 3089 |   -2.87 1888 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Kelvin Amoako             =  -0.89      201  |   -0.58 2318 |   -0.31 2046 |   -5.46 2127 |  Youngstown St.
2322  Travis Torain             =  -0.89      287  |   +0.46 1160 |   -1.35 2957 |   -8.49 2381 |  FDU
2323  Redd Thompson Jr.         =  -0.89      302  |   -0.49 2243 |   -0.40 2144 |   -6.89 2253 |  Mount St. Mary's
2324  Mason Fuentes             =  -0.89       74  |   -0.74 2487 |   -0.15 1856 |  -24.34 3152 |  Stetson
2325  Zyree Collins             =  -0.89      256  |   -0.95 2650 |   +0.05 1601 |   -9.37 2462 |  Austin Peay
2326  Luke Hunger               =  -0.89      173  |   +0.33 1306 |   -1.23 2897 |   +3.01 1305 |  Boston College
2327  Ryan Curry                =  -0.90      324  |   -0.25 1971 |   -0.65 2405 |   -4.28 2027 |  Army West Point
2328  AJ Patterson              =  -0.90      132  |   -0.33 2061 |   -0.57 2332 |   -6.38 2201 |  Air Force
2329  Felipe Patino             =  -0.90      167  |   -1.06 2743 |   +0.17 1458 |  -11.73 2653 |  Stonehill
2330  Kilian Brockhoff          =  -0.90      105  |   -0.74 2485 |   -0.16 1870 |   -5.34 2116 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Davion Cunningham         =  -0.90      119  |   +0.03 1629 |   -0.93 2672 |  -10.66 2563 |  Morehead St.
2332  Brian Amuneke             =  -0.90      264  |   +0.92  761 |   -1.82 3154 |   -2.30 1829 |  Fresno St.
2333  Logan Rodriguez           =  -0.90       80  |   -1.88 3159 |   +0.98  586 |  -12.04 2678 |  Marist
2334  Jack Smiley               =  -0.90      237  |   -0.23 1957 |   -0.67 2429 |   -3.36 1933 |  Belmont
2335  Thomas Ndong              =  -0.90       92  |   -0.39 2137 |   -0.51 2279 |   +1.88 1406 |  Saint Mary's (CA)
2336  Clem Edomwonyin           =  -0.90      147  |   -0.58 2328 |   -0.32 2061 |   -6.81 2247 |  Drexel
2337  Andrew Alia               =  -0.91      235  |   +0.18 1456 |   -1.09 2796 |   -3.15 1917 |  Drake
2338  Brennan Miller            =  -0.91      193  |   -0.10 1796 |   -0.81 2556 |   -9.30 2458 |  SIUE
2339  Farouk Muntari            =  -0.91       88  |   -1.68 3092 |   +0.77  772 |   -6.49 2221 |  Delaware St.
2340  PJ Farmer                 =  -0.91      153  |   +0.98  712 |   -1.89 3172 |  -12.47 2707 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Justin Payne              =  -0.91       92  |   -0.63 2375 |   -0.28 2020 |  -15.74 2883 |  Morehead St.
2342  Erik Oliver-Bush          =  -0.91      224  |   -2.46 3242 |   +1.54  251 |   -2.14 1806 |  New Hampshire
2343  Bobby Crawford Jr         =  -0.92      167  |   -0.35 2097 |   -0.56 2322 |   -6.39 2202 |  UTRGV
2344  Davis Bynum               =  -0.92      113  |   -0.53 2266 |   -0.39 2135 |  -22.33 3113 |  Prairie View
2345  Grant Stubblefield        =  -0.92      274  |   -0.86 2572 |   -0.07 1753 |   -9.33 2460 |  Omaha
2346  Chace Watley              =  -0.92      314  |   +0.01 1657 |   -0.94 2676 |   -7.35 2295 |  Wofford
2347  Casmir Chavis             =  -0.93      271  |   -1.46 2995 |   +0.53 1019 |   -0.59 1632 |  North Texas
2348  Mac Wrecke                =  -0.93       82  |   -1.90 3168 |   +0.97  595 |  -14.28 2826 |  Green Bay
2349  Josiah Davis              =  -0.93      225  |   -0.82 2549 |   -0.11 1797 |   -5.14 2100 |  CSUN
2350  Victor Yimga Moukouri     =  -0.93      125  |   -0.28 2004 |   -0.65 2410 |   -8.48 2380 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Josh Townley-Thomas       =  -0.93      164  |   -0.43 2181 |   -0.50 2268 |   -6.46 2214 |  South Dakota
2352  Devin Brown               =  -0.94      112  |   -0.95 2653 |   +0.01 1642 |   -8.91 2424 |  Alabama A&M
2353  TJ.COPE                   =  -0.94      183  |   -0.90 2607 |   -0.04 1704 |   -9.40 2465 |  Tarleton St.
2354  Ebo Wilson                =  -0.94       72  |   -0.72 2468 |   -0.22 1940 |  -23.79 3140 |  Jackson St.
2355  Mike White                =  -0.94      148  |   +0.21 1431 |   -1.15 2840 |  -17.85 2981 |  ULM
2356  Jaylen Jones              =  -0.94      162  |   +0.61 1024 |   -1.55 3060 |  -14.34 2828 |  Bethune-Cookman
2357  Jacob Hogarth             =  -0.94      125  |   -0.84 2561 |   -0.10 1790 |   -4.09 2011 |  James Madison
2358  Junseok Yeo               =  -0.94      225  |   -1.69 3097 |   +0.74  792 |   +6.77  964 |  Seattle U
2359  Da'Mori Lytch             =  -0.94      150  |   +0.12 1526 |   -1.07 2773 |   -6.09 2183 |  App State
2360  Bryan Ndjonga             =  -0.95      193  |   -0.71 2451 |   -0.24 1972 |   +0.81 1495 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Caden Diggs               =  -0.95      107  |   +0.26 1376 |   -1.21 2886 |  -10.86 2578 |  Troy
2362  David Jevtic              =  -0.95      262  |   +0.42 1202 |   -1.37 2972 |   -8.92 2427 |  FDU
2363  Max Garcia-Plata          =  -0.95       96  |   -0.61 2350 |   -0.34 2084 |  -18.00 2987 |  UIW
2364  Marcus Banks              =  -0.95      234  |   -0.04 1702 |   -0.92 2651 |   -6.59 2226 |  The Citadel
2365  Aaron Womack III          =  -0.96      194  |   -0.09 1784 |   -0.86 2610 |  -15.24 2861 |  Milwaukee
2366  Xavier Shegog             =  -0.96       76  |   -1.36 2949 |   +0.40 1161 |  -17.16 2954 |  West Ga.
2367  O'Marion Harvey           =  -0.96      112  |   -0.15 1852 |   -0.81 2561 |  -14.63 2841 |  Monmouth
2368  Gage Howard               =  -0.96      143  |   -0.76 2498 |   -0.20 1916 |  -13.99 2814 |  Loyola Maryland
2369  Hassan Koureissi          =  -0.96      176  |   -1.55 3046 |   +0.60  947 |   -0.92 1667 |  Fordham
2370  Will Davies               =  -0.96      324  |   +1.04  657 |   -2.01 3200 |   -5.80 2161 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Jack Collins              =  -0.96      288  |   -1.13 2796 |   +0.17 1450 |  -11.80 2656 |  Monmouth
2372  Dalen Davis               =  -0.96      151  |   -1.43 2982 |   +0.47 1083 |   -5.56 2136 |  Princeton
2373  Carson Schwieger          =  -0.96      166  |   -0.65 2384 |   -0.31 2055 |   -2.20 1818 |  Tulane
2374  Veniamin Abosi            =  -0.96      151  |   -1.85 3153 |   +0.89  664 |   -1.61 1748 |  UC Davis
2375  Kyler D'Augustino         =  -0.96      109  |   -1.21 2850 |   +0.24 1352 |   -4.00 2000 |  Ohio
2376  AJ Dixon                  =  -0.97       82  |   -0.59 2335 |   -0.38 2121 |   -6.86 2249 |  Utah Valley
2377  Desmond Williams          =  -0.97       84  |   -0.57 2311 |   -0.39 2143 |   -4.54 2048 |  South Alabama
2378  Duane Thompson            =  -0.97      236  |   -0.11 1799 |   -0.86 2609 |   -7.81 2338 |  Bryant
2379  Akbar Waheed III          =  -0.97       74  |   -1.19 2835 |   +0.22 1383 |   -2.69 1867 |  St. Bonaventure
2380  DeAndre Lewis             =  -0.97      130  |   -0.11 1812 |   -0.86 2606 |   -3.66 1963 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Abdoulaye Fall            =  -0.97      185  |   -1.77 3127 |   +0.79  752 |   -7.31 2289 |  UAlbany
2382  Ashton Walker             =  -0.97      251  |   -0.93 2634 |   -0.04 1717 |  -12.09 2681 |  Monmouth
2383  Jalik Dunkley             =  -0.97      209  |   -0.69 2434 |   -0.28 2019 |  -11.83 2660 |  Robert Morris
2384  Kase Wynott               =  -0.97      269  |   -0.11 1807 |   -0.86 2612 |   -4.43 2042 |  Idaho
2385  Jordan Brathwaite         =  -0.97      267  |   -0.77 2505 |   -0.20 1930 |   -8.38 2371 |  Yale
2386  Isaiah Brown              =  -0.98       90  |   +0.13 1519 |   -1.10 2810 |  -16.49 2926 |  North Florida
2387  Robert Cowherd            =  -0.98      166  |   +0.22 1409 |   -1.20 2878 |  -17.33 2959 |  ULM
2388  Eli DeLaurier             =  -0.98      130  |   -0.03 1695 |   -0.95 2681 |   -3.69 1968 |  East Carolina
2389  Elijah Hayeems            =  -0.98       92  |   -1.42 2977 |   +0.44 1114 |   -8.47 2379 |  Bryant
2390  Kaidon Rayfield           =  -0.98      142  |   -1.25 2878 |   +0.28 1308 |  -11.55 2637 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Peyton White              =  -0.98      173  |   -0.14 1848 |   -0.83 2586 |   +1.21 1461 |  Nevada
2392  LoLo Rudolph              =  -0.98      113  |   -0.39 2136 |   -0.59 2349 |  -13.95 2808 |  Montana
2393  Leo Beath                 =  -0.98      237  |   -0.12 1822 |   -0.86 2607 |   -6.42 2207 |  UC San Diego
2394  Davis Kern                =  -0.98      214  |   +0.13 1505 |   -1.11 2818 |   +0.48 1529 |  South Dakota St.
2395  Dwayne Wimbley, Jr.       =  -0.98      251  |   -1.55 3045 |   +0.57  978 |   -2.46 1843 |  Massachusetts
2396  Ross Candelino            =  -0.99      296  |   +0.46 1154 |   -1.45 3018 |   -2.68 1863 |  Fresno St.
2397  Ian Smikle                =  -0.99      116  |   +0.08 1584 |   -1.07 2779 |  -12.24 2691 |  UNI
2398  Ben Ndour                 =  -0.99      222  |   -2.11 3200 |   +1.12  487 |  -17.50 2969 |  Florida A&M
2399  Cristian Sanon            =  -0.99      232  |   -1.04 2725 |   +0.05 1599 |  -10.68 2565 |  N.C. Central
2400  Andrew Hilman             =  -0.99      210  |   -0.27 1998 |   -0.72 2476 |   +0.32 1551 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jotham Nweke              =  -1.00      108  |   -0.16 1866 |   -0.84 2589 |   -0.58 1629 |  Old Dominion
2402  Carey Booth               =  -1.00      321  |   +0.16 1480 |   -1.15 2843 |   -1.34 1713 |  Colorado St.
2403  Dylan Faulkner            =  -1.00      260  |   +0.64  990 |   -1.64 3092 |   +1.05 1475 |  Clemson
2404  Uchenna Amene             =  -1.00       79  |   -0.74 2482 |   -0.26 1993 |  -11.30 2616 |  Central Mich.
2405  Easton Reagan             =  -1.00      190  |   -1.61 3071 |   +0.61  917 |   -4.41 2040 |  UC Riverside
2406  DeShawn Gory              =  -1.00      291  |   -0.24 1964 |   -0.76 2512 |  +10.58  700 |  Oregon St.
2407  Jalen Haynes              =  -1.00      117  |   -0.77 2508 |   -0.23 1954 |   -2.82 1882 |  Dayton
2408  Taison Chatman            =  -1.00      176  |   -0.63 2371 |   -0.37 2120 |   -2.52 1849 |  Utah
2409  Bennett Basich            =  -1.00      146  |   -1.17 2825 |   +0.17 1455 |   -3.83 1985 |  NIU
2410  Kenyon Aguino             =  -1.01       83  |   -0.73 2473 |   -0.28 2017 |  -17.23 2957 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Charles Barnes            =  -1.01      161  |   -0.26 1979 |   -0.75 2506 |   -8.27 2363 |  UNC Greensboro
2412  Babacar Sane              =  -1.01      119  |   -0.30 2029 |   -0.71 2466 |   +6.15 1014 |  St. John's (NY)
2413  Matheo Coffi              =  -1.01      290  |   -0.92 2628 |   -0.09 1779 |  -11.57 2639 |  NJIT
2414  Lureon Walker             =  -1.01       87  |   -1.03 2713 |   +0.02 1635 |  -16.15 2909 |  Monmouth
2415  Jeremiah Quigley          =  -1.02      326  |   -0.38 2129 |   -0.63 2391 |   -3.99 1998 |  Binghamton
2416  Aiden Derkack             =  -1.02      297  |   -0.59 2340 |   -0.43 2178 |   +1.80 1412 |  Dayton
2417  Teshaun Steele            =  -1.02      276  |   -1.43 2979 |   +0.40 1160 |   -7.43 2306 |  New Haven
2418  Jayden Teat               =  -1.02      264  |   -0.42 2171 |   -0.60 2367 |  -10.72 2567 |  Le Moyne
2419  Malachi Brown             =  -1.02      187  |   -0.85 2570 |   -0.17 1880 |   -7.98 2350 |  Western Caro.
2420  ArDarius Grayson          =  -1.02      222  |   +0.37 1260 |   -1.39 2990 |  -13.17 2755 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Tyler Mrus                =  -1.03      232  |   +0.12 1532 |   -1.14 2835 |   -6.72 2235 |  The Citadel
2422  Jacob Hudson              =  -1.03       76  |   -1.23 2861 |   +0.20 1398 |  -28.50 3219 |  Gardner-Webb
2423  Ras Elijah Godbolt        =  -1.03      129  |   -1.30 2910 |   +0.27 1313 |  -12.48 2708 |  FDU
2424  Daylon Dickerson          =  -1.03      175  |   -0.39 2138 |   -0.64 2399 |  -10.15 2532 |  West Florida
2425  Ore Odutayo               =  -1.04      270  |   -0.98 2678 |   -0.05 1731 |   -3.70 1970 |  Iona
2426  Alessio Calamita          =  -1.04      135  |   -0.80 2530 |   -0.24 1970 |   -5.33 2114 |  Indiana St.
2427  Tanner Thomas             =  -1.04      265  |   -0.51 2249 |   -0.53 2293 |   -8.74 2407 |  Hofstra
2428  Tarris Bouie              =  -1.04      100  |   -0.79 2522 |   -0.25 1984 |   -2.01 1795 |  Alabama
2429  Jalen Kampen              =  -1.04      174  |   -0.00 1673 |   -1.04 2750 |   -8.58 2395 |  Central Mich.
2430  DeVontes Cobbs            =  -1.05       80  |   -0.18 1888 |   -0.87 2618 |   -7.43 2304 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  KJ Garris Jr              =  -1.05      217  |   -0.40 2141 |   -0.65 2409 |  -14.49 2835 |  Robert Morris
2432  Narit Chotikavanic        =  -1.05      204  |   -0.33 2068 |   -0.71 2472 |   -0.77 1649 |  SFA
2433  Isaiah Kerr               =  -1.05       73  |   +0.02 1645 |   -1.07 2776 |  -11.50 2633 |  Hawaii
2434  Samuel Shoptaw            =  -1.05      153  |   -0.45 2198 |   -0.60 2369 |   -1.80 1776 |  South Alabama
2435  Yaniel Rivera             =  -1.05      210  |   -1.56 3048 |   +0.51 1043 |   -7.46 2307 |  Abilene Christian
2436  Shia Francis              =  -1.05       79  |   +0.13 1512 |   -1.18 2863 |  -30.17 3231 |  Eastern Ill.
2437  Jaxon Richardson          =  -1.05      156  |   -0.05 1728 |   -1.00 2724 |   -3.44 1940 |  Alabama
2438  Kellen Hampton            =  -1.05       81  |   -0.52 2258 |   -0.54 2297 |   -7.32 2293 |  Hawaii
2439  Amir Lindsey              =  -1.06      256  |   -0.53 2270 |   -0.52 2288 |   +1.68 1429 |  Fordham
2440  Manasseh Stackhouse       =  -1.06      208  |   -0.49 2239 |   -0.57 2333 |   -3.21 1924 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Cameron Williams          =  -1.06      110  |   -0.03 1694 |   -1.03 2743 |   -8.92 2428 |  Kent St.
2442  Elijah Kelly              =  -1.06      177  |   -1.34 2938 |   +0.28 1306 |   -4.93 2080 |  Longwood
2443  Thomas Zorbas             =  -1.06       99  |   -0.32 2048 |   -0.74 2500 |  -12.40 2699 |  Oral Roberts
2444  Jalyke Gaines-Wyatt       =  -1.06      365  |   -0.16 1865 |   -0.90 2637 |   -5.78 2158 |  Southern Miss.
2445  Antoine Almuttar          =  -1.06      215  |   -0.26 1989 |   -0.80 2551 |  -11.34 2618 |  Northwestern St.
2446  Leo Ricketts              =  -1.06      220  |   -0.52 2259 |   -0.55 2303 |  -14.32 2827 |  Loyola Maryland
2447  Colby Duggan              =  -1.06      187  |   -1.23 2864 |   +0.17 1452 |   +4.27 1183 |  Boston College
2448  MJ Russell                =  -1.06      160  |   -0.73 2479 |   -0.33 2067 |   -3.73 1974 |  SFA
2449  T'Johnn Brown             =  -1.06       95  |   -0.48 2226 |   -0.59 2353 |  -11.03 2598 |  UTRGV
2450  Kingston McKoy            =  -1.07      210  |   -0.87 2582 |   -0.20 1925 |   -6.28 2199 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Tyler Thompson            =  -1.07      216  |   -1.06 2738 |   -0.02 1681 |  -12.47 2705 |  Montana
2452  Deion Ware                =  -1.08       87  |   -0.16 1863 |   -0.92 2653 |  -17.51 2970 |  Louisiana
2453  Abdou Khadre Kébé         =  -1.08      299  |   -0.87 2581 |   -0.21 1931 |   -7.63 2323 |  Mount St. Mary's
2454  Dusan Eric                =  -1.08       82  |   -1.12 2783 |   +0.04 1609 |  -12.02 2676 |  Manhattan
2455  Bukky Oboye               =  -1.08      152  |   +0.56 1080 |   -1.63 3090 |   +2.63 1329 |  Auburn
2456  Davee Flowers             =  -1.08      145  |   -0.06 1741 |   -1.02 2737 |  -13.47 2775 |  Western Ill.
2457  Samuele Miccoli           =  -1.08      307  |   -0.57 2306 |   -0.51 2281 |   -5.61 2144 |  Niagara
2458  Quincy Allen              =  -1.09      217  |   +0.15 1486 |   -1.24 2902 |  -12.20 2687 |  Southeastern La.
2459  All Wright                =  -1.09      290  |   -0.42 2173 |   -0.66 2425 |   +0.66 1515 |  LMU (CA)
2460  Braden Housley            =  -1.09      204  |   -0.17 1875 |   -0.92 2658 |   -2.10 1803 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Latif Diouf               =  -1.09      169  |   -0.05 1736 |   -1.03 2748 |   -6.70 2232 |  Kent St.
2462  Amari Jedkins             =  -1.09       83  |   -0.55 2282 |   -0.55 2301 |  -17.39 2964 |  Montana
2463  David Simonovic           =  -1.09      202  |   -0.02 1689 |   -1.07 2772 |   -6.23 2196 |  Drexel
2464  Ashton Williams           =  -1.09       75  |   -0.54 2276 |   -0.55 2307 |  -21.88 3103 |  Florida A&M
2465  Sentinel Moore            =  -1.09      161  |   -0.30 2030 |   -0.79 2542 |   -6.41 2204 |  Campbell
2466  Makhi Myles               =  -1.09      126  |   +1.07  638 |   -2.16 3224 |  -22.77 3128 |  Stetson
2467  Evan Morton               =  -1.09      210  |   -0.39 2134 |   -0.70 2464 |  -10.85 2574 |  UMBC
2468  Jae'Coby Osborne          =  -1.10      249  |   -0.97 2670 |   -0.12 1819 |   -8.83 2417 |  New Mexico St.
2469  Gavin Edwards             =  -1.10       76  |   -0.34 2071 |   -0.76 2510 |  -24.86 3163 |  Wagner
2470  Jordan Cain               =  -1.10       95  |   -1.45 2992 |   +0.36 1211 |  -11.11 2606 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.09 1578 |   -1.19 2866 |  -17.82 2980 |  Central Ark.
2472  Courtney Wallace          =  -1.10      238  |   -0.87 2577 |   -0.23 1960 |   -6.95 2256 |  Yale
2473  Makai Kvamme              =  -1.10      292  |   -0.03 1696 |   -1.07 2782 |   -8.62 2400 |  Western Ill.
2474  Cameron Simpson           =  -1.10      106  |   -0.68 2417 |   -0.43 2169 |  -15.48 2873 |  Nicholls
2475  Alex Kazanecki            =  -1.10       99  |   -0.59 2331 |   -0.52 2283 |   -7.69 2328 |  Delaware
2476  JT Rock                   =  -1.10       82  |   -0.61 2351 |   -0.50 2258 |  -12.37 2696 |  Kansas St.
2477  Bryson Cokley             =  -1.10      219  |   +0.03 1636 |   -1.13 2830 |   -7.50 2311 |  Elon
2478  Trey Patterson            =  -1.11      183  |   -0.74 2488 |   -0.36 2106 |   -9.82 2507 |  Saint Peter's
2479  Dayan Nessah              =  -1.11      172  |   -1.00 2687 |   -0.11 1798 |   -2.06 1799 |  Loyola Chicago
2480  Sam Donald                =  -1.11      328  |   +0.41 1218 |   -1.51 3050 |   -8.84 2419 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Collin Kuhl               =  -1.11      194  |   +0.76  886 |   -1.87 3167 |  -21.77 3100 |  Stetson
2482  Hunter Te Ratana          =  -1.11      156  |   -1.12 2787 |   +0.01 1643 |  -16.90 2942 |  Mercyhurst
2483  Chris Komin               =  -1.11      274  |   +0.79  861 |   -1.90 3176 |   -9.58 2484 |  Northern Ariz.
2484  Trey Pettigrew            =  -1.11      108  |   -1.11 2779 |   -0.00 1663 |  -12.60 2716 |  Morgan St.
2485  Lance Carr                =  -1.11      225  |   -1.42 2975 |   +0.31 1279 |  -17.36 2963 |  ULM
2486  Jayden Wright             =  -1.11      179  |   -0.44 2192 |   -0.67 2437 |  -20.37 3058 |  Eastern Ill.
2487  Jeremiah Evans            =  -1.11       88  |   -1.29 2908 |   +0.18 1434 |  -16.14 2908 |  Louisiana
2488  Aidan Braccia             =  -1.11       95  |   -0.48 2233 |   -0.63 2393 |   -4.39 2036 |  San Francisco
2489  Melvin Bell Jr.           =  -1.11      317  |   +0.38 1251 |   -1.49 3042 |   -7.65 2325 |  North Dakota St.
2490  Tucker Anderson           =  -1.11      113  |   -0.76 2501 |   -0.35 2093 |  -13.95 2809 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Yuto Yamanouchi-Williams  =  -1.12      131  |   -1.14 2799 |   +0.02 1633 |  -12.82 2733 |  Southern Ind.
2492  Ralfs Rudusans            =  -1.12      107  |   -1.05 2730 |   -0.07 1754 |   -8.59 2397 |  Lehigh
2493  Mathok Majok              =  -1.12      127  |   -0.40 2147 |   -0.72 2477 |   -9.24 2451 |  Charleston So.
2494  Cam Gillus                =  -1.12      311  |   -2.11 3202 |   +0.99  573 |   -1.51 1733 |  Howard
2495  Taj Glover                =  -1.12       81  |   -0.48 2228 |   -0.65 2406 |  -15.78 2884 |  Sacramento St.
2496  Josh Scott                =  -1.13      182  |   -0.79 2521 |   -0.34 2073 |  -11.85 2661 |  Lipscomb
2497  U-Mier Graham             =  -1.13      284  |   -0.70 2447 |   -0.43 2179 |   -7.32 2292 |  UAlbany
2498  Kevin de Kovachich        =  -1.13       82  |   -1.13 2793 |   -0.00 1665 |   -8.76 2409 |  Middle Tenn.
2499  Cam McDaniels             =  -1.13      186  |   -0.03 1700 |   -1.10 2809 |   +2.56 1336 |  UTEP
2500  Cameron Brown             =  -1.14      105  |   -0.33 2060 |   -0.81 2564 |  -13.39 2771 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  JR Jacobs                 =  -1.14      273  |   -0.32 2054 |   -0.82 2571 |   -8.91 2425 |  FDU
2502  Momo Nkugwa               =  -1.14      220  |   +0.14 1492 |   -1.28 2927 |   -9.77 2502 |  Vermont
2503  Shadrak Lasu              =  -1.14      147  |   -1.21 2849 |   +0.07 1582 |  -11.46 2624 |  Eastern Ky.
2504  Eric Mejia                =  -1.15      111  |   -0.78 2514 |   -0.36 2109 |  -10.06 2526 |  Fairfield
2505  Jose Roberto Tanchyn      =  -1.15      185  |   -1.31 2921 |   +0.16 1461 |   -1.73 1770 |  San Diego
2506  Johann Pautsch            =  -1.15      134  |   -0.42 2169 |   -0.73 2488 |  -12.85 2734 |  Southern Ind.
2507  Cam Lowe                  =  -1.15      240  |   +1.42  429 |   -2.57 3255 |  -10.27 2537 |  Wofford
2508  Caleb Zhu                 =  -1.15      132  |   -1.14 2804 |   -0.01 1678 |   -8.92 2426 |  Elon
2509  Tyler Weaver              =  -1.15       99  |   -0.41 2160 |   -0.74 2501 |   -6.71 2234 |  Utah Valley
2510  Vince Dawson III          =  -1.16      237  |   +0.08 1581 |   -1.24 2904 |  -10.28 2538 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Mohamed Diakite           =  -1.16      288  |   +0.09 1571 |   -1.25 2911 |  -10.29 2542 |  East Texas A&M
2512  Chamberlain Burgess       =  -1.16      161  |   -0.95 2656 |   -0.20 1926 |  -12.24 2690 |  Weber St.
2513  Ahmad Henderson II        =  -1.16      156  |   -1.50 3021 |   +0.35 1220 |   -0.77 1651 |  UIC
2514  Sean Stewart              =  -1.16       83  |   -0.35 2091 |   -0.81 2563 |   -2.90 1890 |  Oregon
2515  Cal Furnish               =  -1.16      214  |   -0.19 1900 |   -0.97 2698 |   -8.13 2360 |  Oral Roberts
2516  Daeshun Ruffin            =  -1.16      159  |   -1.84 3151 |   +0.68  848 |  -25.01 3165 |  Jackson St.
2517  Phoenix Gill              =  -1.16      180  |   -1.39 2961 |   +0.23 1369 |   -6.67 2229 |  Northwestern
2518  Isaac Johnson             =  -1.17      144  |   -0.95 2648 |   -0.22 1945 |   -7.18 2282 |  Manhattan
2519  ND Okafor                 =  -1.17      141  |   -1.28 2899 |   +0.11 1516 |   +1.11 1468 |  Mississippi St.
2520  Jaquan Johnson            =  -1.17      157  |   -0.33 2070 |   -0.83 2585 |   +3.35 1269 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  RJ Taylor                 =  -1.17      250  |   -0.06 1750 |   -1.11 2812 |  -18.24 2996 |  Oakland
2522  Mason Blackwood           =  -1.17      103  |   -0.65 2383 |   -0.52 2290 |   -3.46 1943 |  St. Bonaventure
2523  Darnez Slater             =  -1.17      114  |   -1.46 2993 |   +0.29 1300 |  -10.86 2579 |  Montana St.
2524  Vinny Sigona              =  -1.17      184  |   -0.61 2356 |   -0.56 2314 |  -12.79 2728 |  Canisius
2525  Kjay Bradley              =  -1.17      263  |   -0.69 2429 |   -0.49 2243 |   -0.91 1666 |  CSU Bakersfield
2526  Carmelo Adkins            =  -1.17      271  |   -0.71 2449 |   -0.47 2219 |   -3.10 1913 |  Rice
2527  Kevin Kearney             =  -1.18      133  |   -0.34 2079 |   -0.84 2587 |  -12.90 2739 |  Manhattan
2528  Amare Hereford            =  -1.18      296  |   +0.33 1305 |   -1.51 3048 |  -14.54 2836 |  Milwaukee
2529  Cooper Kesler             =  -1.18      324  |   -0.44 2184 |   -0.74 2499 |   -5.56 2137 |  Lafayette
2530  Xander Alarie             =  -1.18      155  |   -1.40 2968 |   +0.22 1379 |   -7.09 2270 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Gregory Lawson            =  -1.18       81  |   -1.22 2859 |   +0.04 1607 |   -8.70 2403 |  Eastern Mich.
2532  Kai McGrew                =  -1.18       80  |   -0.77 2507 |   -0.41 2149 |  -14.06 2817 |  Ball St.
2533  Andre Wright Jr.          =  -1.18      286  |   +0.20 1442 |   -1.38 2983 |   -4.63 2059 |  Campbell
2534  Seth Joba                 =  -1.19      195  |   +0.12 1525 |   -1.31 2939 |   -5.94 2171 |  Idaho
2535  Shamiere Green            =  -1.19      235  |   -1.27 2890 |   +0.08 1556 |   -8.35 2368 |  Lindenwood
2536  Isaiah Alexander          =  -1.19      195  |   -0.70 2443 |   -0.49 2251 |   -8.80 2415 |  West Florida
2537  Noah Shelby               =  -1.19      218  |   -0.17 1879 |   -1.02 2736 |   -3.22 1925 |  UT Arlington
2538  Jeremiah Hammond          =  -1.19      169  |   +0.14 1491 |   -1.34 2950 |  -11.63 2646 |  Northern Colo.
2539  Jack Whitbourn            =  -1.20      197  |   -0.13 1838 |   -1.06 2770 |   -1.09 1688 |  Fordham
2540  Clayton Mpiana            =  -1.20      144  |   -0.67 2405 |   -0.53 2291 |  -16.09 2901 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Donovan Hunter            =  -1.20      155  |   -0.42 2170 |   -0.78 2528 |  -14.23 2825 |  Southern Ind.
2542  Bastien Rieber            =  -1.20      317  |   -0.14 1849 |   -1.05 2761 |   -6.42 2206 |  Niagara
2543  Cameron Wallace           =  -1.20      234  |   -0.14 1845 |   -1.06 2768 |   -6.57 2224 |  Southern Miss.
2544  Raphel Laurent            =  -1.20      224  |   -0.46 2210 |   -0.75 2504 |   -7.46 2308 |  Central Conn. St.
2545  Jace Posey                =  -1.20      242  |   +0.42 1208 |   -1.62 3084 |   -6.87 2251 |  UTRGV
2546  Melian Martinez           =  -1.20       89  |   -0.67 2400 |   -0.54 2295 |  -21.49 3090 |  Bethune-Cookman
2547  Ben Tweedy                =  -1.21      196  |   -0.79 2523 |   -0.42 2159 |   -8.37 2369 |  Manhattan
2548  Dre Kindell               =  -1.21      278  |   +0.23 1405 |   -1.43 3008 |   -2.86 1886 |  Drake
2549  Drew Haffner              =  -1.21      120  |   -0.26 1982 |   -0.95 2683 |   -9.73 2497 |  Abilene Christian
2550  Rich Barron               =  -1.21      119  |   -1.31 2915 |   +0.09 1538 |  -11.02 2595 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jacob Huggins             =  -1.21      169  |   -0.31 2035 |   -0.91 2639 |   -5.54 2131 |  Princeton
2552  Isaiah Campbell-Finch     =  -1.21      119  |   -0.25 1974 |   -0.96 2692 |   -7.68 2327 |  Samford
2553  Isaiah Buckley            =  -1.21      106  |   -1.04 2723 |   -0.17 1883 |  -15.91 2891 |  N.C. Central
2554  Max Iversen               =  -1.22      360  |   +1.39  444 |   -2.60 3259 |   -7.33 2294 |  North Dakota St.
2555  Liam Koelsch              =  -1.22      111  |   -0.13 1835 |   -1.09 2794 |   -9.52 2477 |  Northeastern
2556  Nedas Cholevinskas        =  -1.22       90  |   -0.49 2242 |   -0.73 2480 |  -12.20 2688 |  Quinnipiac
2557  Kaleb Siler               =  -1.22      173  |   -1.32 2923 |   +0.10 1531 |   -6.02 2179 |  Middle Tenn.
2558  Dylan Godfrey             =  -1.22      243  |   -0.20 1917 |   -1.01 2730 |   -5.20 2103 |  Binghamton
2559  Austin Ball               =  -1.22      153  |   -0.81 2534 |   -0.41 2157 |  -13.90 2802 |  Eastern Ky.
2560  Kellen Robinson           =  -1.22      104  |   -0.91 2615 |   -0.31 2053 |  -12.67 2720 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Eddrin Bronson            =  -1.22      198  |   -1.01 2697 |   -0.21 1938 |   -5.84 2164 |  The Citadel
2562  Max Green                 =  -1.22      227  |   -0.97 2667 |   -0.25 1985 |   -2.35 1834 |  Col. of Charleston
2563  Danny Young               =  -1.23      181  |   -1.07 2755 |   -0.15 1860 |   -9.30 2456 |  New Haven
2564  Peter Da Cruz             =  -1.23      147  |   -1.10 2775 |   -0.13 1823 |  -16.83 2939 |  Hampton
2565  Franck Emmou              =  -1.23      213  |   -0.54 2274 |   -0.69 2450 |   -3.89 1989 |  Tarleton St.
2566  Demari Williams           =  -1.23       97  |   -0.38 2122 |   -0.85 2601 |  -11.61 2644 |  UTSA
2567  Ozgur Cengiz              =  -1.24      111  |   -0.59 2337 |   -0.65 2407 |   -5.39 2123 |  Stony Brook
2568  Parrish Edmond, Jr.       =  -1.24      151  |   -0.54 2277 |   -0.70 2458 |   -4.36 2032 |  Siena
2569  Abdou Yadd                =  -1.24      116  |   -0.40 2144 |   -0.84 2595 |  -10.90 2583 |  Sacred Heart
2570  Dylan Warlick             =  -1.24      290  |   -0.32 2047 |   -0.93 2664 |  -13.61 2787 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dylan Rowe                =  -1.25      133  |   +0.01 1665 |   -1.25 2915 |   -9.62 2488 |  Missouri St.
2572  Langston Hackworth        =  -1.25       94  |   -0.68 2425 |   -0.57 2323 |  -16.55 2930 |  Presbyterian
2573  Jayden Hastings           =  -1.25       79  |   -0.84 2560 |   -0.41 2151 |   -3.10 1911 |  Cincinnati
2574  Dylan Veillette           =  -1.25       75  |   -0.42 2175 |   -0.83 2579 |  -12.64 2718 |  Merrimack
2575  Delyle Williams           =  -1.25      163  |   -0.38 2124 |   -0.87 2622 |  -19.12 3026 |  Jackson St.
2576  Julian Greer              =  -1.26       77  |   -0.51 2252 |   -0.75 2503 |  -32.77 3248 |  Southern U.
2577  Tamaje Izuagbe            =  -1.26      137  |   -0.30 2022 |   -0.96 2689 |   -3.90 1990 |  Purdue Fort Wayne
2578  Karmani Gregory           =  -1.26      271  |   -1.19 2836 |   -0.07 1758 |   -3.25 1926 |  Indiana St.
2579  Daivion Traylor           =  -1.26      186  |   -0.34 2083 |   -0.92 2650 |  -11.60 2642 |  Western Ill.
2580  Nasir Mann                =  -1.26      384  |   +1.25  527 |   -2.51 3253 |   -7.19 2283 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jean Paul Ndong           =  -1.27      109  |   -0.89 2595 |   -0.38 2126 |  -15.05 2852 |  UMBC
2582  Dionjahe Thomas           =  -1.27      109  |   -0.91 2611 |   -0.36 2104 |  -15.39 2871 |  Northwestern St.
2583  Tarik Fadel Mula          =  -1.27       75  |   -1.07 2748 |   -0.20 1924 |  -10.12 2531 |  IU Indy
2584  Chris Walker              =  -1.27      244  |   -1.53 3033 |   +0.26 1330 |  -15.89 2889 |  Norfolk St.
2585  Macarhy Morris            =  -1.27      271  |   -0.22 1938 |   -1.05 2755 |  -11.33 2617 |  Idaho St.
2586  Andre Ngomabie            =  -1.27      116  |   -0.84 2562 |   -0.43 2177 |   -9.30 2457 |  South Carolina St.
2587  Robert Davis Jr.          =  -1.28      221  |   +0.11 1546 |   -1.38 2985 |   -9.83 2508 |  Troy
2588  Noah Collier              =  -1.28      246  |   -0.06 1753 |   -1.21 2889 |   -3.55 1951 |  La Salle
2589  Hunter Vaughn             =  -1.28      173  |   -1.24 2867 |   -0.04 1703 |   -8.77 2410 |  Western Ill.
2590  Jordan Gabriel            =  -1.28      207  |   -1.01 2695 |   -0.27 2003 |   -5.03 2087 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Jerry Guerrero            =  -1.28      126  |   +0.44 1184 |   -1.72 3124 |  -15.12 2859 |  Canisius
2592  Alijah Curry              =  -1.28       78  |   -2.43 3240 |   +1.15  470 |  -16.84 2940 |  Jacksonville St.
2593  Rokas Zilys               =  -1.28      184  |   -0.04 1706 |   -1.24 2906 |   -5.13 2098 |  VMI
2594  Naas Cunningham           =  -1.28      253  |   -0.47 2218 |   -0.81 2570 |   -7.73 2331 |  Jacksonville St.
2595  Thiago Sucatzky           =  -1.28      191  |   +0.04 1619 |   -1.32 2946 |  -22.05 3106 |  Stetson
2596  Josh Pickett              =  -1.29      244  |   -1.65 3082 |   +0.36 1202 |  -13.09 2749 |  LIU
2597  Lucas Scroggins           =  -1.29      141  |   -0.56 2299 |   -0.73 2485 |   -2.57 1855 |  UIC
2598  Daniil Glazkov            =  -1.29      113  |   -1.29 2904 |   -0.01 1667 |  -13.95 2810 |  Vermont
2599  Ashton Williamson         =  -1.29      109  |   -0.68 2418 |   -0.62 2381 |   -9.08 2441 |  Purdue Fort Wayne
2600  Spencer Elliott           =  -1.30      111  |   -0.88 2591 |   -0.41 2154 |   -3.63 1958 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Nasir Whitlock            =  -1.30      193  |   -1.12 2790 |   -0.18 1894 |   +0.82 1494 |  Georgia Tech
2602  William Kassi             =  -1.30      138  |   -0.00 1671 |   -1.30 2937 |  -22.07 3107 |  Oakland
2603  Lohan Stephane Djiya      =  -1.31      137  |   -1.33 2930 |   +0.02 1634 |  -17.45 2968 |  Chicago St.
2604  Will Mortimore            =  -1.31      127  |   +0.08 1587 |   -1.39 2987 |   -7.55 2316 |  Col. of Charleston
2605  Brandon Hardy             =  -1.31      253  |   -0.23 1956 |   -1.07 2781 |   -7.61 2321 |  Grambling
2606  Max Langenfeld            =  -1.31      264  |   -0.06 1755 |   -1.24 2907 |   -3.31 1930 |  Evansville
2607  Gianni Cobb               =  -1.31      225  |   -1.50 3020 |   +0.19 1414 |   -9.95 2520 |  SIUE
2608  Andrija Radojevic         =  -1.31       98  |   -0.11 1805 |   -1.20 2879 |  -11.59 2641 |  North Dakota
2609  Kyle Marshall             =  -1.31      119  |   -0.83 2554 |   -0.48 2235 |  -17.41 2966 |  Bucknell
2610  Harrison Pickett          =  -1.31      121  |   -1.62 3072 |   +0.31 1277 |  -35.00 3255 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Brady Shoulders           =  -1.31      311  |   -0.12 1825 |   -1.19 2869 |  -10.48 2552 |  Mercer
2612  Stephen Osei              =  -1.32       98  |   -0.64 2380 |   -0.67 2440 |  -20.44 3060 |  Monmouth
2613  RChaun King               =  -1.32      140  |   -1.09 2768 |   -0.23 1953 |  -25.21 3169 |  Southern U.
2614  Mateo Esmeraldo           =  -1.32      328  |   -0.19 1901 |   -1.13 2831 |  -10.82 2572 |  Lipscomb
2615  Cole Kirouac              =  -1.33      112  |   -1.21 2851 |   -0.12 1811 |   -2.12 1805 |  Georgia Tech
2616  Benjamin Thornbrue        =  -1.33      192  |   -1.02 2707 |   -0.31 2045 |   -8.79 2412 |  Bradley
2617  Will Fowler               =  -1.33      148  |   -1.49 3010 |   +0.16 1470 |  -13.24 2758 |  Canisius
2618  Tyler McKinley            =  -1.33      117  |   -1.07 2747 |   -0.27 2000 |   -2.66 1862 |  Charlotte
2619  Akira Jacobs              =  -1.34      206  |   -0.32 2055 |   -1.02 2732 |   -0.88 1662 |  Fordham
2620  Ryan Tolliver             =  -1.34      136  |   -0.76 2499 |   -0.58 2344 |  -14.45 2831 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Ayuba Bryant Jr.          =  -1.34      198  |   -1.13 2795 |   -0.21 1933 |  -11.10 2603 |  North Florida
2622  Fidel Rotta               =  -1.34      216  |   -0.22 1936 |   -1.12 2825 |   -8.87 2421 |  Niagara
2623  Brandon Arnold            =  -1.34      118  |   -1.36 2952 |   +0.02 1639 |   -9.84 2509 |  Marist
2624  Kenyon Goodin             =  -1.34      293  |   -1.03 2712 |   -0.31 2049 |   -9.56 2482 |  Bellarmine
2625  Tim Walker                =  -1.35      187  |   -1.42 2978 |   +0.08 1563 |   -9.65 2490 |  New Haven
2626  EJ Mosley                 =  -1.35      220  |   -0.36 2099 |   -0.99 2716 |   -2.27 1824 |  Purdue Fort Wayne
2627  Bobby Montgomery Jr.      =  -1.35      212  |   -1.82 3146 |   +0.47 1082 |   -7.16 2280 |  Binghamton
2628  Mekhi Fitts               =  -1.35      222  |   -1.53 3030 |   +0.18 1442 |  -10.46 2550 |  Grambling
2629  Etienne Strothers         =  -1.35      212  |   -1.33 2932 |   -0.02 1687 |  -14.89 2848 |  Hampton
2630  Isaac Ondekane            =  -1.36      183  |   +0.12 1530 |   -1.48 3035 |  -14.22 2823 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jonny Jordan Jr.          =  -1.36      244  |   -0.92 2629 |   -0.44 2184 |  -11.96 2671 |  Omaha
2632  Mike Loughnane            =  -1.36      334  |   -0.11 1809 |   -1.25 2913 |   -3.91 1992 |  Northeastern
2633  Seifeldin Hendawy         =  -1.37      259  |   -0.39 2139 |   -0.98 2704 |   -8.95 2430 |  Winthrop
2634  Bryce Eaton               =  -1.37      257  |   -2.00 3182 |   +0.63  905 |   -8.52 2387 |  Saint Peter's
2635  Joshua Ingram             =  -1.37      244  |   -0.55 2284 |   -0.83 2577 |   -4.04 2006 |  Lehigh
2636  Duor Duor                 =  -1.38      139  |   -1.20 2841 |   -0.18 1891 |  -13.50 2779 |  N.C. Central
2637  Carson Vis                =  -1.38      285  |   -0.33 2063 |   -1.05 2753 |   -9.15 2446 |  UNI
2638  Josh Akpovwa              =  -1.38      107  |   -1.19 2839 |   -0.19 1899 |  -27.02 3204 |  Texas Southern
2639  Dennis Evans              =  -1.38      119  |   -0.83 2555 |   -0.55 2304 |   +4.28 1182 |  Oregon St.
2640  N'famara Dabo             =  -1.38      301  |   -0.94 2642 |   -0.44 2186 |   -4.38 2034 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jackson Furman            =  -1.38      225  |   -0.62 2364 |   -0.76 2513 |  -12.59 2715 |  Southeastern La.
2642  Alex Bruskotter           =  -1.38      148  |   -1.38 2958 |   -0.00 1661 |  -15.11 2858 |  Cleveland St.
2643  Gustav Knudsen            =  -1.38      306  |   -1.69 3095 |   +0.31 1280 |   -0.52 1626 |  San Francisco
2644  Miles Goodman             =  -1.38       87  |   -0.33 2065 |   -1.05 2756 |  -10.96 2589 |  UT Arlington
2645  Cole Scherer              =  -1.38      215  |   -1.74 3116 |   +0.36 1207 |  -16.16 2910 |  Eastern Wash.
2646  Joao Panzo                =  -1.39       95  |   -1.62 3073 |   +0.24 1363 |  -10.11 2529 |  VMI
2647  Dylan Sanders             =  -1.39      192  |   -0.09 1781 |   -1.30 2936 |  -16.13 2907 |  Southern Utah
2648  David Castillo            =  -1.39      252  |   -0.46 2213 |   -0.93 2661 |   +0.95 1482 |  Santa Clara
2649  Trey Beamer               =  -1.39      267  |   -0.92 2626 |   -0.47 2221 |   -1.63 1752 |  FIU
2650  Vasean Allette            =  -1.39      230  |   -0.89 2596 |   -0.50 2264 |  -14.09 2818 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Gavin Welch               =  -1.39      230  |   -0.07 1763 |   -1.31 2942 |  -22.75 3125 |  Eastern Ill.
2652  SAM.SIMMONS               =  -1.39      104  |   -0.19 1909 |   -1.19 2872 |   -9.15 2447 |  Richmond
2653  DaJohn Craig              =  -1.39      123  |   -1.12 2784 |   -0.27 2009 |  -12.79 2729 |  Coastal Carolina
2654  Sebastian Robinson        =  -1.39      147  |   +0.70  939 |   -2.09 3212 |  -11.61 2643 |  A&M-Corpus Christi
2655  Corey Caulker             =  -1.39      217  |   -0.72 2456 |   -0.68 2444 |   -3.11 1915 |  FIU
2656  Jaelon Germany            =  -1.40      284  |   -1.24 2868 |   -0.16 1873 |  -10.86 2577 |  Holy Cross
2657  Kam Sanders               =  -1.40      307  |   +0.75  892 |   -2.16 3223 |   -4.43 2043 |  Air Force
2658  Parby Kabamba             =  -1.41       98  |   -0.58 2321 |   -0.83 2580 |  -11.52 2634 |  Radford
2659  Ylan Esso Essis           =  -1.41      224  |   -0.78 2512 |   -0.63 2389 |   -3.43 1939 |  UC Davis
2660  Garrett Shoemaker         =  -1.41      217  |   +0.61 1028 |   -2.02 3203 |  -12.25 2692 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Isaiah Vick               =  -1.41      216  |   -1.70 3101 |   +0.29 1298 |  -11.67 2649 |  Northwestern St.
2662  Casey Jones               =  -1.41      106  |   -1.15 2809 |   -0.26 1991 |  -12.78 2727 |  Washington St.
2663  Connor Sevilla            =  -1.41      187  |   -0.87 2586 |   -0.54 2296 |   -1.28 1709 |  UC Davis
2664  Trevion LaBeaux           =  -1.42      144  |   -0.21 1925 |   -1.20 2881 |   -8.71 2404 |  Western Ky.
2665  Carter Evanson            =  -1.42      226  |   -0.62 2369 |   -0.80 2545 |   -4.61 2057 |  North Dakota
2666  Reece Robinson            =  -1.42      165  |   -0.27 2001 |   -1.15 2841 |   -5.65 2149 |  North Texas
2667  Miles Klapper             =  -1.42      262  |   -0.06 1749 |   -1.36 2965 |   -5.89 2168 |  Idaho
2668  Jermaurhiyun Anderson     =  -1.42      103  |   -1.51 3025 |   +0.09 1548 |  -13.67 2792 |  UNC Asheville
2669  Jordan Briggs             =  -1.43      185  |   -1.09 2764 |   -0.34 2076 |  -16.71 2935 |  Detroit Mercy
2670  Anastasios Rozakeas       =  -1.43      131  |   -1.95 3178 |   +0.51 1035 |  -12.33 2695 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Jamese Jordan             =  -1.43      144  |   -1.02 2706 |   -0.41 2156 |  -18.01 2988 |  Norfolk St.
2672  Jordan Blair              =  -1.43       90  |   -1.23 2865 |   -0.20 1917 |  -14.72 2845 |  Missouri St.
2673  Always Wright             =  -1.44      135  |   -0.02 1686 |   -1.42 3001 |  -11.93 2668 |  UTRGV
2674  Ryan Abelman              =  -1.44      258  |   +0.85  820 |   -2.29 3237 |  -10.53 2556 |  Northern Ariz.
2675  DJ Dudley                 =  -1.44      195  |   -1.66 3086 |   +0.22 1373 |  -11.87 2664 |  New Mexico St.
2676  Alex Doyle                =  -1.44      138  |   -0.46 2214 |   -0.98 2706 |  -22.64 3121 |  Stetson
2677  Lyndell Buckingham Jr.    =  -1.44      116  |   -0.48 2234 |   -0.96 2690 |  -20.52 3061 |  Jacksonville
2678  Gio Sanford               =  -1.44      159  |   -1.32 2927 |   -0.12 1818 |  -13.91 2805 |  Southeastern La.
2679  Caleb Middleton           =  -1.44      143  |   -0.01 1685 |   -1.43 3007 |  -13.06 2748 |  Coastal Carolina
2680  Chip Brunt                =  -1.45      100  |   -1.24 2870 |   -0.21 1934 |  -23.69 3137 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Travelle Bryson           =  -1.45      134  |   -0.54 2279 |   -0.91 2642 |  -11.67 2650 |  Western Caro.
2682  Trey Brown                =  -1.45      205  |   -1.89 3161 |   +0.43 1123 |  -13.86 2800 |  N.C. Central
2683  Antonio Shannon           =  -1.46      196  |   -0.07 1760 |   -1.39 2988 |  -10.10 2528 |  Grambling
2684  Colby Garland             =  -1.46      256  |   -0.74 2486 |   -0.72 2474 |   -2.20 1817 |  Georgia Tech
2685  Iverson King              =  -1.46      145  |   -0.10 1788 |   -1.36 2967 |  -13.02 2745 |  Presbyterian
2686  Gus Etchison              =  -1.46      252  |   +0.44 1176 |   -1.90 3179 |   -5.35 2117 |  IU Indy
2687  Tiernan Stynes            =  -1.46      195  |   +0.43 1191 |   -1.89 3175 |   -4.15 2014 |  Cal St. Fullerton
2688  Robert Hinton             =  -1.47      284  |   -0.62 2367 |   -0.85 2598 |  -10.85 2575 |  Harvard
2689  Jaylen Peterson           =  -1.47      294  |   -0.41 2155 |   -1.06 2764 |  -11.69 2652 |  Presbyterian
2690  Arius Alijosius           =  -1.47      255  |   -1.84 3152 |   +0.37 1195 |  -11.11 2605 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Darius Livingston         =  -1.47      296  |   -1.23 2863 |   -0.24 1965 |  -13.11 2752 |  Robert Morris
2692  Zion Wilburn              =  -1.47       88  |   -0.21 1930 |   -1.26 2917 |   -5.64 2148 |  Georgia St.
2693  Marcus Wilson             =  -1.48      198  |   -0.95 2655 |   -0.52 2289 |  -12.55 2712 |  Sacramento St.
2694  Jael Martin               =  -1.48      188  |   -0.68 2419 |   -0.80 2550 |   -7.16 2279 |  CSUN
2695  Declan Ryan               =  -1.48      105  |   -0.94 2640 |   -0.54 2298 |  -15.57 2876 |  Holy Cross
2696  Atuka Bakhtadze           =  -1.48      158  |   -0.67 2408 |   -0.81 2567 |   -6.41 2203 |  Kansas City
2697  Riley Parker              =  -1.49      246  |   -0.30 2023 |   -1.19 2871 |   -7.96 2346 |  Portland
2698  Vophcy Prophete           =  -1.50      163  |   -0.52 2261 |   -0.98 2707 |  -13.47 2776 |  FDU
2699  Noah Amenhauser           =  -1.50      204  |   +0.34 1291 |   -1.84 3159 |   -9.94 2518 |  Long Beach St.
2700  Cameron McNamee           =  -1.50      179  |   +0.10 1565 |   -1.60 3081 |   -8.07 2356 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Treysen Eaglestaff        =  -1.51      200  |   -0.08 1773 |   -1.42 3005 |   -9.46 2473 |  UC San Diego
2702  Jaden Zimmerman           =  -1.51      145  |   -0.10 1787 |   -1.41 2997 |   -0.93 1669 |  Grand Canyon
2703  Kade Sebastian            =  -1.51      103  |   -0.65 2386 |   -0.85 2604 |  -13.09 2750 |  American
2704  EJ Smith                  =  -1.51      128  |   +0.32 1315 |   -1.83 3155 |  -16.12 2904 |  Presbyterian
2705  Lewis Walker              =  -1.51      139  |   +0.37 1256 |   -1.88 3169 |   -1.54 1737 |  UCF
2706  Cam Ryans                 =  -1.51      191  |   -0.42 2167 |   -1.09 2801 |  -12.13 2685 |  Austin Peay
2707  Richie Rosa               =  -1.52      130  |   -1.63 3074 |   +0.11 1517 |  -20.01 3046 |  Rider
2708  Nathan Kirk               =  -1.52      134  |   -0.18 1884 |   -1.34 2953 |   -6.26 2198 |  Iona
2709  Dalman Alexander          =  -1.52      187  |   -1.21 2852 |   -0.31 2047 |  -12.81 2732 |  Morehead St.
2710  Danilo Jovanovich         =  -1.52      320  |   +0.14 1501 |   -1.66 3106 |  -15.54 2875 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Mobi Ikegwuruka           =  -1.52      150  |   -0.46 2216 |   -1.06 2763 |  -11.12 2607 |  Troy
2712  K'Jei Parker              =  -1.53      159  |   -1.60 3066 |   +0.07 1571 |   -9.25 2453 |  Ball St.
2713  Ebenezer Ogoh             =  -1.53       87  |   -0.73 2477 |   -0.80 2548 |  -25.87 3183 |  UMES
2714  Ace Flagg                 =  -1.53      310  |   -1.34 2933 |   -0.19 1911 |   -9.03 2435 |  Maine
2715  Ace Talbert               =  -1.54      164  |   -1.07 2745 |   -0.47 2224 |  -15.90 2890 |  Gardner-Webb
2716  Hugo Tidare               =  -1.54      231  |   -0.16 1862 |   -1.38 2981 |  -12.55 2711 |  Lipscomb
2717  Nasir Muhammad            =  -1.54      239  |   -1.61 3070 |   +0.08 1568 |   -3.51 1946 |  Delaware St.
2718  Adam Tokpah               =  -1.54      148  |   -1.64 3078 |   +0.10 1529 |  -26.50 3192 |  Alcorn
2719  Kyle Grill                =  -1.54      155  |   -1.73 3109 |   +0.18 1426 |   -8.56 2391 |  Bradley
2720  Josh Dixon                =  -1.54      158  |   +0.60 1037 |   -2.14 3220 |   -7.89 2342 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Hunter Adam               =  -1.55      276  |   -0.55 2283 |   -1.00 2720 |   -7.38 2300 |  Portland
2722  Lucas Sekasi              =  -1.55      310  |   -0.89 2598 |   -0.66 2421 |   -7.69 2329 |  Quinnipiac
2723  Ahmed Nedal Abdelrahman   =  -1.55      181  |   -0.23 1954 |   -1.32 2945 |  -21.39 3085 |  Texas Southern
2724  Eli Greenberg             =  -1.55      178  |   -1.77 3129 |   +0.22 1380 |  -15.09 2855 |  Stonehill
2725  Mason Porter-Brown        =  -1.56      152  |   -1.08 2761 |   -0.47 2227 |   -5.57 2139 |  Fla. Atlantic
2726  Trey Simmons              =  -1.56       92  |   -1.26 2881 |   -0.30 2035 |   -8.58 2394 |  Bowling Green
2727  Jeremiah Kwarteng         =  -1.56      226  |   -1.05 2733 |   -0.51 2280 |  -10.77 2569 |  Morgan St.
2728  Will Shortt               =  -1.56      151  |   -0.97 2663 |   -0.60 2363 |  -14.01 2816 |  Northern Ky.
2729  Tre Norman                =  -1.57      276  |   -0.16 1861 |   -1.41 2996 |  -16.31 2917 |  Milwaukee
2730  Landyn Colyer             =  -1.57      192  |   -1.31 2920 |   -0.26 1987 |   -7.47 2309 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Jaden Vance               =  -1.57      121  |   -0.18 1895 |   -1.38 2986 |  -13.62 2788 |  UC San Diego
2732  Mark Brown                =  -1.57      236  |   -0.13 1829 |   -1.45 3014 |  -13.49 2777 |  Utah Tech
2733  Malek Archie              =  -1.58      102  |   -0.66 2388 |   -0.92 2657 |  -22.77 3127 |  Lindenwood
2734  Wyatt Nausadis            =  -1.58      197  |   -1.36 2948 |   -0.22 1947 |   -8.56 2392 |  American
2735  Diego Roman               =  -1.58      192  |   -1.28 2893 |   -0.30 2039 |   -4.00 2002 |  South Alabama
2736  Darren Williams           =  -1.58      222  |   -1.25 2872 |   -0.34 2072 |   -8.40 2373 |  FGCU
2737  Mikkel Tyne               =  -1.59      180  |   -0.45 2207 |   -1.14 2832 |  -10.83 2573 |  Buffalo
2738  Greyson Uelmen            =  -1.59      269  |   +0.05 1604 |   -1.65 3097 |   -9.64 2489 |  UNI
2739  Tameron Ferguson          =  -1.59      307  |   -0.40 2146 |   -1.19 2873 |   +3.32 1270 |  Arkansas St.
2740  Ziyade Ndancky            =  -1.59      210  |   -0.63 2379 |   -0.96 2688 |  -18.13 2994 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Che Brogan                =  -1.59       73  |   -0.87 2580 |   -0.73 2482 |  -12.19 2686 |  Ohio
2742  Daniel Michelini-Jackson  =  -1.60      228  |   -0.41 2164 |   -1.18 2864 |   -8.98 2433 |  A&M-Corpus Christi
2743  Baasil Saunders           =  -1.60      207  |   -1.91 3171 |   +0.31 1272 |  -18.73 3017 |  Coppin St.
2744  Lukas Bojovic             =  -1.60       72  |   -1.92 3175 |   +0.32 1257 |   -5.00 2084 |  Wake Forest
2745  Jalen StClair             =  -1.60      123  |   -1.10 2778 |   -0.50 2262 |   -9.76 2499 |  Delaware St.
2746  Niko Abusara              =  -1.60      137  |   -0.29 2008 |   -1.32 2943 |  -10.98 2591 |  Dartmouth
2747  Gavin Griffiths           =  -1.60      264  |   -0.01 1679 |   -1.59 3079 |   -6.09 2184 |  Temple
2748  Jahki Howard              =  -1.61      235  |   +0.57 1065 |   -2.18 3225 |  -14.48 2834 |  LIU
2749  Grant Chamberlain         =  -1.61       77  |   -0.31 2043 |   -1.30 2935 |  -28.62 3221 |  ULM
2750  David Burnett             =  -1.61      290  |   -0.81 2539 |   -0.80 2549 |  -11.13 2608 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Nehemiah Turner           =  -1.62      102  |   -0.92 2630 |   -0.69 2452 |  -17.93 2985 |  Jacksonville
2752  Jalyn Patterson           =  -1.62      277  |   -1.76 3125 |   +0.15 1480 |   -8.37 2370 |  USC Upstate
2753  Daniel Thomas             =  -1.62      256  |   -0.55 2290 |   -1.06 2771 |  -10.00 2524 |  UNC Asheville
2754  Ace Meeks                 =  -1.62      119  |   -1.89 3160 |   +0.27 1319 |   -6.69 2230 |  James Madison
2755  Nathan Amoran             =  -1.62      197  |   -1.10 2774 |   -0.52 2284 |  -12.95 2742 |  Idaho St.
2756  Ethan Connery             =  -1.62      184  |   -0.12 1816 |   -1.50 3044 |  -12.12 2684 |  William & Mary
2757  DeAndre Craig             =  -1.62      256  |   -0.05 1726 |   -1.57 3068 |   -2.43 1840 |  Purdue Fort Wayne
2758  Elton Smith               =  -1.62       79  |   -0.42 2168 |   -1.20 2880 |  -16.99 2947 |  ETSU
2759  Chris Lockett Jr.         =  -1.62      324  |   -0.19 1899 |   -1.44 3009 |   -7.06 2268 |  Jacksonville St.
2760  Oliver Sassella           =  -1.62       79  |   -1.25 2874 |   -0.38 2122 |  -15.27 2862 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jaxson Whitaker           =  -1.63      229  |   +0.58 1055 |   -2.21 3228 |  -10.38 2546 |  Central Mich.
2762  Carl Parrish              =  -1.63      294  |   +0.06 1596 |   -1.70 3119 |  -11.43 2622 |  Presbyterian
2763  Jake Lemelman             =  -1.64      342  |   -0.57 2304 |   -1.07 2774 |  -11.68 2651 |  Mercyhurst
2764  Tuscan Onuoha             =  -1.64       92  |   -1.35 2943 |   -0.29 2025 |  -26.17 3189 |  Florida A&M
2765  Villiam Garcia Adsten     =  -1.64      152  |   -2.09 3194 |   +0.45 1106 |  -13.39 2770 |  Maine
2766  Yesan Warren              =  -1.64      118  |   -1.10 2769 |   -0.54 2300 |  -15.22 2860 |  Southern Ind.
2767  Hayden Wood               =  -1.64      170  |   -0.36 2111 |   -1.27 2922 |  -13.79 2796 |  Jacksonville
2768  Damien King               =  -1.64      177  |   -1.46 2997 |   -0.18 1895 |  -15.64 2879 |  Le Moyne
2769  Jerrell Barron Jr.        =  -1.64       73  |   -0.90 2606 |   -0.74 2496 |  -11.49 2629 |  Brown
2770  Andrej Shoshkikj          =  -1.64      176  |   -0.47 2224 |   -1.17 2856 |   +2.29 1369 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Chuck Hare                =  -1.65      161  |   -0.71 2453 |   -0.93 2670 |  -15.68 2882 |  Holy Cross
2772  Chris Tshibola            =  -1.65      220  |   -1.59 3059 |   -0.06 1747 |   -4.91 2077 |  Lehigh
2773  Christian Matos           =  -1.65      125  |   -0.29 2009 |   -1.37 2969 |   -8.12 2359 |  Chattanooga
2774  Yoda Oke                  =  -1.65      161  |   +0.13 1516 |   -1.78 3145 |  -14.46 2833 |  Sam Houston
2775  Cam Cole                  =  -1.65      247  |   -2.12 3204 |   +0.47 1085 |  -12.30 2694 |  Navy
2776  Jordan Mathews            =  -1.66      143  |   -1.05 2732 |   -0.61 2377 |  -13.97 2813 |  Saint Peter's
2777  Kayden Fish               =  -1.66      102  |   -0.41 2158 |   -1.25 2914 |  -11.48 2628 |  Belmont
2778  Darrae Goodwin            =  -1.66      281  |   -1.45 2987 |   -0.21 1932 |  -14.39 2830 |  UIW
2779  Iker Garmendia            =  -1.66      129  |   -1.60 3061 |   -0.07 1757 |  -13.04 2747 |  Elon
2780  Sidi Gueye                =  -1.66      131  |   +0.28 1354 |   -1.94 3190 |   -4.08 2010 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Christian Barnes          =  -1.67       95  |   -1.16 2821 |   -0.50 2270 |  -16.42 2923 |  South Carolina St.
2782  Caleb Cameron             =  -1.67      292  |   -0.62 2361 |   -1.05 2759 |  -23.70 3138 |  Mississippi Val.
2783  Bobby Cannon              =  -1.67      155  |   -1.32 2926 |   -0.35 2088 |  -27.71 3212 |  Alcorn
2784  Carson Smith              =  -1.67      109  |   +0.10 1564 |   -1.77 3143 |  -17.35 2962 |  North Dakota St.
2785  Camaren Sparrow           =  -1.68      255  |   -1.80 3139 |   +0.13 1500 |  -17.89 2984 |  Coppin St.
2786  Rich Brisco               =  -1.68      285  |   -1.01 2701 |   -0.66 2422 |  -16.28 2915 |  Rider
2787  De'Undrae Perteete        =  -1.68      130  |   -1.64 3077 |   -0.04 1714 |  -11.81 2659 |  UC Riverside
2788  TRE.BLASSINGAME           =  -1.68      167  |   -1.01 2700 |   -0.67 2433 |  -11.47 2625 |  William & Mary
2789  Alfredo Addesa            =  -1.69       86  |   -0.72 2465 |   -0.97 2695 |  -15.09 2856 |  Lehigh
2790  Phillip Tillman           =  -1.69      304  |   -1.30 2914 |   -0.39 2141 |  -17.88 2982 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Chase Rawlins             =  -1.70      203  |   -0.96 2658 |   -0.75 2502 |   -4.62 2058 |  UC Davis
2792  Jayden Williams           =  -1.70      322  |   -1.54 3038 |   -0.16 1875 |  -13.41 2772 |  Bucknell
2793  Jordan Wright             =  -1.71       78  |   -1.79 3134 |   +0.09 1546 |  -12.70 2722 |  Eastern Mich.
2794  Josh Holloway             =  -1.71      117  |   -0.72 2462 |   -0.99 2711 |  -11.14 2609 |  Memphis
2795  CJ Geathers               =  -1.71      130  |   +1.02  680 |   -2.73 3265 |   -3.70 1971 |  Arkansas St.
2796  Timeo Pons                =  -1.71      167  |   -0.05 1720 |   -1.66 3108 |  -10.92 2585 |  Abilene Christian
2797  EJ McQuillan              =  -1.71       79  |   -1.35 2946 |   -0.36 2105 |  -15.10 2857 |  Indiana St.
2798  Miles Rose                =  -1.71      155  |   +0.59 1050 |   -2.30 3238 |   -9.07 2440 |  UAlbany
2799  Darrion Baker             =  -1.72      153  |   -1.05 2736 |   -0.66 2417 |  -13.57 2784 |  SIUE
2800  Omer Suljanovic           =  -1.72      109  |   -0.16 1870 |   -1.55 3062 |   -6.97 2257 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Mason Abittan             =  -1.72      249  |   +0.08 1590 |   -1.79 3147 |  -13.57 2783 |  Weber St.
2802  Zion Walker               =  -1.72       76  |   -0.57 2312 |   -1.15 2842 |  -20.21 3053 |  Radford
2803  Max Gaspa                 =  -1.72      204  |   -1.43 2980 |   -0.30 2034 |   -8.47 2378 |  Bradley
2804  Steven Solano             =  -1.73       74  |   -0.98 2677 |   -0.74 2498 |  -19.54 3034 |  Delaware
2805  Treyvon Maddox            =  -1.73      109  |   -0.99 2681 |   -0.74 2493 |   -5.97 2174 |  UNCW
2806  Jah'Likai King            =  -1.73      259  |   -0.08 1772 |   -1.65 3100 |   -8.79 2413 |  Little Rock
2807  Amont'e Allen-Johnson     =  -1.73      282  |   -0.52 2257 |   -1.21 2891 |   -8.51 2384 |  USC Upstate
2808  Tom Beattie               =  -1.73      183  |   -0.05 1724 |   -1.68 3112 |   -9.80 2505 |  UC San Diego
2809  Ibrahim Olajuwon          =  -1.73       75  |   -1.14 2798 |   -0.60 2357 |  -32.40 3245 |  Southern U.
2810  Or Ashkenazi              =  -1.73       79  |   -0.26 1984 |   -1.47 3030 |  -26.74 3197 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Khalon Hudson             =  -1.73       93  |   -0.52 2262 |   -1.21 2887 |  -20.63 3068 |  Presbyterian
2812  Kam Wylie                 =  -1.73      120  |   -1.10 2771 |   -0.64 2397 |  -20.83 3073 |  Rider
2813  Nas Hart                  =  -1.74      205  |   -1.58 3055 |   -0.15 1859 |   -8.60 2399 |  Quinnipiac
2814  Riley Fox                 =  -1.74      294  |   -1.17 2824 |   -0.57 2330 |   -8.40 2374 |  Yale
2815  John Awoke                =  -1.74      156  |   -0.08 1769 |   -1.66 3107 |  -11.29 2615 |  Morgan St.
2816  Damone King               =  -1.74      180  |   -0.91 2612 |   -0.83 2583 |  -14.17 2821 |  Eastern Ky.
2817  Jeremy Nyakundi           =  -1.74       83  |   -0.98 2676 |   -0.76 2508 |  -38.26 3266 |  Ark.-Pine Bluff
2818  Adrian Petkovic           =  -1.74       95  |   -0.93 2633 |   -0.81 2566 |  -11.86 2662 |  Drexel
2819  Caleb Crawford            =  -1.75      181  |   -0.38 2121 |   -1.37 2970 |  -10.43 2548 |  Maine
2820  Antoine Shannon           =  -1.75      128  |   -1.45 2990 |   -0.29 2029 |  -15.64 2880 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Miles Newton              =  -1.75       79  |   -1.17 2826 |   -0.58 2340 |  -12.07 2679 |  Northeastern
2822  Marcus Hall               =  -1.75      349  |   -0.01 1678 |   -1.74 3133 |   -7.37 2298 |  Green Bay
2823  Spence Sims               =  -1.75      298  |   +0.18 1459 |   -1.93 3187 |   -8.07 2355 |  Winthrop
2824  Tycen McDaniels           =  -1.75      151  |   -0.93 2638 |   -0.82 2573 |   -7.24 2285 |  UT Arlington
2825  Tyler Jones               =  -1.75      336  |   -1.82 3147 |   +0.07 1576 |   -6.78 2241 |  UAlbany
2826  Dan Civello               =  -1.75      111  |   -0.66 2396 |   -1.09 2797 |  -13.34 2765 |  Dartmouth
2827  Brady Kennison            =  -1.76       80  |   -0.58 2327 |   -1.18 2860 |  -17.76 2977 |  Idaho
2828  Mekhi Connor              =  -1.76      185  |   -1.50 3024 |   -0.26 1989 |  -15.98 2896 |  UIW
2829  Ladji Dembele             =  -1.76      156  |   +0.20 1434 |   -1.97 3196 |  -12.37 2697 |  Washington St.
2830  Martins Kilups            =  -1.76      113  |   -0.17 1883 |   -1.59 3077 |  -16.89 2941 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Xinyi Li                  =  -1.76      105  |   -0.71 2454 |   -1.05 2757 |  -22.86 3130 |  LIU
2832  Omer Hamama               =  -1.77      124  |   -0.48 2230 |   -1.29 2930 |  -17.03 2950 |  Eastern Ky.
2833  Je'kel Cotton             =  -1.77      111  |   +0.13 1506 |   -1.90 3178 |  -20.84 3074 |  Detroit Mercy
2834  Clarence Payia            =  -1.77      106  |   -0.78 2510 |   -0.99 2713 |  -16.28 2914 |  Green Bay
2835  Ja'Corey Robinson         =  -1.77      194  |   -1.98 3180 |   +0.21 1393 |  -10.97 2590 |  Radford
2836  Sean Morgan               =  -1.77      114  |   -0.54 2273 |   -1.23 2900 |  -27.51 3209 |  Stetson
2837  Rajan Roberts             =  -1.78      124  |   -0.57 2303 |   -1.21 2885 |   -6.23 2197 |  Valparaiso
2838  Griffin Barrouk           =  -1.78      249  |   +1.38  451 |   -3.15 3275 |   -7.15 2277 |  Sacred Heart
2839  Wilguens Junior Exacte    =  -1.78      272  |   -0.93 2637 |   -0.85 2597 |   -9.87 2512 |  Mount St. Mary's
2840  Tyrese Lacey              =  -1.78      155  |   -0.70 2440 |   -1.08 2793 |  -12.94 2741 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Azmar Abdullah            =  -1.78      286  |   -0.88 2587 |   -0.91 2640 |   -4.59 2054 |  Boston U.
2842  Ben Eisendrath            =  -1.78      260  |   -1.08 2762 |   -0.70 2461 |  -11.54 2636 |  Harvard
2843  Mazi Mosley               =  -1.79      267  |   -1.34 2937 |   -0.45 2196 |   -0.81 1656 |  LMU (CA)
2844  Ayomi Odetoyinbo          =  -1.79       85  |   -1.74 3114 |   -0.05 1730 |  -18.88 3020 |  Colgate
2845  Jayden Thomas             =  -1.79      150  |   -0.26 1981 |   -1.53 3055 |  -18.07 2991 |  UIW
2846  Ryan Pettis               =  -1.79      134  |   -1.60 3062 |   -0.20 1914 |  -27.60 3210 |  Wagner
2847  Levi Beckwith             =  -1.79      159  |   -1.14 2802 |   -0.65 2413 |  -24.62 3159 |  UMES
2848  Will Gerdes               =  -1.80      107  |   -0.83 2550 |   -0.97 2699 |  -17.58 2971 |  UNI
2849  JJ Kelly                  =  -1.80      248  |   -1.00 2689 |   -0.80 2546 |   -9.00 2434 |  UTSA
2850  Ky Pernell                =  -1.80      105  |   -0.05 1734 |   -1.75 3135 |   -0.44 1616 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Tyler Ringgold            =  -1.80      280  |   +0.01 1658 |   -1.82 3151 |   -4.31 2031 |  Tulane
2852  JaJuan Nicholls           =  -1.80      203  |   -1.50 3017 |   -0.31 2043 |  -15.42 2872 |  Southern Utah
2853  Josh Ibukunoluwa          =  -1.80      119  |   -2.10 3198 |   +0.30 1288 |  -13.94 2807 |  Bradley
2854  Leandro Gysel             =  -1.80      226  |   -1.61 3067 |   -0.20 1915 |  -13.97 2812 |  Le Moyne
2855  Steele Venters            =  -1.81      222  |   -0.24 1960 |   -1.57 3065 |   -0.58 1630 |  Washington
2856  KyeRon Lindsay-Martin     =  -1.81      113  |   +0.13 1521 |   -1.93 3185 |  -10.65 2560 |  UAB
2857  Cornelius Robinson Jr.    =  -1.81      173  |   -1.28 2897 |   -0.53 2292 |  -18.26 2997 |  Hampton
2858  Joel Cwik                 =  -1.82      129  |   -1.34 2936 |   -0.48 2231 |  -18.49 3007 |  Winthrop
2859  Greg Grays Jr.            =  -1.82      119  |   -0.86 2575 |   -0.96 2687 |  -21.18 3080 |  Detroit Mercy
2860  Jaxon Olvera              =  -1.82      239  |   -0.46 2212 |   -1.36 2966 |   -8.50 2382 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Oswin Erhunmwunse         =  -1.82      124  |   -0.99 2684 |   -0.83 2581 |   -4.45 2044 |  Creighton
2862  Dylan Anderson            =  -1.82       99  |   -1.08 2757 |   -0.75 2505 |  -22.45 3116 |  Northern Ariz.
2863  Landren Blocker           =  -1.83      108  |   -0.63 2376 |   -1.20 2876 |  -24.00 3142 |  Southeast Mo. St.
2864  Jayden Joseph             =  -1.83      153  |   -1.28 2894 |   -0.55 2308 |  -21.64 3096 |  Florida A&M
2865  Ryan Archey               =  -1.83      141  |   -0.84 2559 |   -0.99 2714 |  -16.22 2912 |  N.C. Central
2866  Qadir Martin              =  -1.83      159  |   -0.49 2240 |   -1.34 2954 |   -8.55 2390 |  Fairfield
2867  Collin Tanner             =  -1.83       92  |   -1.16 2818 |   -0.67 2439 |  -11.81 2658 |  Richmond
2868  Shay Stephens             =  -1.84      197  |   -0.67 2403 |   -1.17 2853 |  -13.37 2769 |  Western Ill.
2869  Keziah Ekissi             =  -1.84      193  |   -0.72 2470 |   -1.12 2820 |   -6.99 2259 |  CSUN
2870  Leon Horner               =  -1.84      246  |   +0.50 1121 |   -2.35 3243 |   -8.08 2357 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Cayden Ward               =  -1.84      154  |   -0.70 2439 |   -1.15 2838 |  -16.92 2943 |  Cal Poly
2872  Drew Fuquay               =  -1.84      123  |   -1.22 2858 |   -0.62 2382 |  -17.82 2979 |  Coastal Carolina
2873  D'Aundre Samuels          =  -1.84      188  |   -0.49 2241 |   -1.35 2961 |   -5.12 2095 |  Houston Christian
2874  Seth Brown                =  -1.85      215  |   -1.40 2971 |   -0.44 2192 |  -16.49 2925 |  Gardner-Webb
2875  James Evans Jr.           =  -1.85       92  |   -1.74 3113 |   -0.11 1801 |  -16.49 2924 |  UC Riverside
2876  Darius Lopes              =  -1.85      278  |   -1.55 3044 |   -0.30 2036 |   -9.77 2501 |  Maine
2877  Matar Diop                =  -1.85       77  |   -1.13 2794 |   -0.72 2479 |  -27.90 3213 |  Lindenwood
2878  Dehrio McCaskill          =  -1.85      193  |   -0.99 2679 |   -0.87 2614 |  -12.70 2723 |  SIUE
2879  Wyatt Triestman           =  -1.85      147  |   -1.76 3126 |   -0.09 1782 |  -13.30 2761 |  Maine
2880  KJ Tenner                 =  -1.86      313  |   -1.03 2711 |   -0.83 2578 |   -7.04 2266 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Ezenwa Nwakamma           =  -1.86      137  |   -0.62 2366 |   -1.24 2905 |  -17.15 2953 |  LSU New Orleans
2882  Eltramon Smith            =  -1.86      328  |   -0.46 2215 |   -1.40 2992 |   -5.27 2110 |  Ga. Southern
2883  Halon Rawlins             =  -1.87      215  |   -1.49 3014 |   -0.37 2119 |   -5.23 2104 |  Fairfield
2884  Cameron Johnson           =  -1.87      263  |   -2.00 3183 |   +0.13 1498 |  -13.52 2780 |  Mercyhurst
2885  Ja'Caiden Cone            =  -1.87       82  |   -0.80 2528 |   -1.08 2784 |  -17.66 2972 |  South Carolina St.
2886  Tafara Gapare             =  -1.87      241  |   -1.98 3181 |   +0.10 1525 |  -18.46 3005 |  Coppin St.
2887  Fontaine Williams, Jr.    =  -1.87      230  |   -0.61 2353 |   -1.26 2918 |  -16.56 2931 |  Southeast Mo. St.
2888  Keon Mitchell             =  -1.87      145  |   -1.27 2891 |   -0.60 2365 |  -21.86 3102 |  Norfolk St.
2889  Hunter Caldwell           =  -1.88      201  |   -0.52 2264 |   -1.35 2962 |  -13.36 2768 |  Northern Colo.
2890  Aaron Bliss               =  -1.88      107  |   -0.41 2156 |   -1.47 3033 |  -21.19 3081 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Reece Hagy                =  -1.88       88  |   -1.12 2785 |   -0.76 2518 |  -15.57 2877 |  IU Indy
2892  Mark Lavrenov             =  -1.89      215  |   -1.70 3098 |   -0.19 1907 |  -12.29 2693 |  New Mexico St.
2893  Ollie Engen               =  -1.89      394  |   -1.30 2911 |   -0.59 2350 |   -6.20 2193 |  UAlbany
2894  Delang Muon               =  -1.89      202  |   -0.97 2664 |   -0.92 2656 |   -1.75 1773 |  Arkansas St.
2895  Max Frazier               =  -1.89      259  |   -1.76 3121 |   -0.13 1837 |  -16.51 2929 |  Hampton
2896  Jacob Wassler             =  -1.89      244  |   -0.10 1792 |   -1.79 3146 |  -11.79 2655 |  Bellarmine
2897  Kobe Butler               =  -1.89       81  |   -0.78 2515 |   -1.11 2813 |  -29.59 3226 |  Jackson St.
2898  Ryan Bewley               =  -1.89      144  |   -1.28 2895 |   -0.61 2378 |  -19.96 3045 |  LIU
2899  Andrew Nagy               =  -1.90      240  |   -0.16 1868 |   -1.74 3129 |  -11.95 2670 |  North Dakota St.
2900  Christian Jones           =  -1.90      316  |   -0.72 2469 |   -1.18 2861 |   -4.55 2049 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Kaden Brown               =  -1.90      247  |   -2.28 3230 |   +0.38 1184 |  -11.66 2648 |  Southern Ind.
2902  Anthony Igiede            =  -1.90      325  |   +0.05 1615 |   -1.95 3192 |   -7.61 2320 |  Southern Miss.
2903  Connor Dick               =  -1.90       99  |   -1.54 3039 |   -0.36 2102 |  -22.73 3124 |  Montana
2904  Alex Chaikin              =  -1.91      153  |   +0.87  809 |   -2.78 3266 |  -12.71 2724 |  UC San Diego
2905  Julius Gizzi              =  -1.91      161  |   -0.25 1976 |   -1.66 3105 |  -15.81 2887 |  Bellarmine
2906  Dionte Neal               =  -1.92      246  |   -0.63 2374 |   -1.29 2929 |   -9.08 2442 |  UNC Greensboro
2907  Angel Montas Jr.          =  -1.92      232  |   -0.58 2329 |   -1.34 2949 |   -9.48 2474 |  Toledo
2908  Caleb McAbee              =  -1.93       84  |   -1.04 2718 |   -0.89 2631 |  -19.12 3025 |  Campbell
2909  Magnus Entenmann          =  -1.94      196  |   -0.37 2114 |   -1.56 3063 |  -24.60 3157 |  Stetson
2910  Jamai Felt                =  -1.94      111  |   -1.39 2966 |   -0.55 2305 |  -16.11 2903 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Isaiah Coleman            =  -1.95      187  |   +0.16 1477 |   -2.11 3214 |   -9.41 2466 |  UTSA
2912  Miles Webb                =  -1.95      230  |   -0.85 2569 |   -1.10 2807 |  -10.66 2564 |  USC Upstate
2913  Aleksa Ristic             =  -1.95      142  |   -0.79 2517 |   -1.17 2852 |  -11.63 2645 |  Belmont
2914  Assane Mbaye              =  -1.96      123  |   -1.72 3106 |   -0.24 1967 |  -25.06 3167 |  Florida A&M
2915  Marquintez Dixon          =  -1.96      125  |   -1.46 2998 |   -0.50 2265 |  -24.22 3151 |  Alabama St.
2916  John Roland               =  -1.96       97  |   -0.76 2502 |   -1.20 2877 |  -20.72 3070 |  William & Mary
2917  Logan Threatt             =  -1.97      115  |   -1.34 2939 |   -0.62 2385 |  -16.33 2919 |  Denver
2918  Dywane Chess              =  -1.97      263  |   -0.94 2645 |   -1.03 2739 |   -6.86 2250 |  Marist
2919  Bobby Gardner             =  -1.97      270  |   -1.23 2862 |   -0.74 2497 |  -21.45 3088 |  UMES
2920  Isaac Palmer              =  -1.97       82  |   -1.08 2756 |   -0.90 2634 |  -25.26 3170 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Jalen Griffith            =  -1.98      160  |   -1.18 2828 |   -0.80 2553 |  -19.75 3037 |  Eastern Wash.
2922  Kevin Stubblefield Jr     =  -1.98      171  |   -1.76 3123 |   -0.22 1941 |  -11.24 2613 |  Missouri St.
2923  Luke Soden                =  -1.98      272  |   +0.02 1644 |   -2.00 3199 |  -13.86 2799 |  Bucknell
2924  Jon Carroll               =  -1.99      240  |   -0.91 2610 |   -1.08 2791 |   -6.12 2187 |  Drake
2925  Cam Estevez               =  -1.99      214  |   -1.79 3133 |   -0.20 1919 |  -27.14 3206 |  Wagner
2926  Brett Wright              =  -1.99      166  |   -0.17 1882 |   -1.82 3152 |  -11.92 2667 |  Long Beach St.
2927  Xander Wedlow             =  -2.00      103  |   -1.50 3016 |   -0.51 2277 |  -25.70 3180 |  Texas Southern
2928  Deandre Jones             =  -2.01      147  |   -1.56 3049 |   -0.45 2198 |  -18.60 3015 |  Cleveland St.
2929  Xavier Abreu              =  -2.01      182  |   -0.16 1867 |   -1.85 3162 |   -6.88 2252 |  Col. of Charleston
2930  Meechie White             =  -2.01      136  |   -1.08 2759 |   -0.94 2675 |   -9.42 2467 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Nasir Washington          =  -2.02       80  |   -1.37 2955 |   -0.65 2408 |  -30.44 3234 |  Rider
2932  Guzman Vasilic            =  -2.02      196  |   -0.23 1947 |   -1.80 3150 |  -15.97 2895 |  Cal Poly
2933  Coen Collier              =  -2.03      154  |   -1.91 3174 |   -0.11 1803 |  -12.48 2709 |  USC Upstate
2934  KJ Greene                 =  -2.03      333  |   -0.38 2120 |   -1.65 3102 |   -3.67 1965 |  Tulane
2935  Quaran McPherson          =  -2.03      182  |   -1.25 2871 |   -0.78 2530 |  -18.91 3022 |  ULM
2936  Sebastian Hartmann        =  -2.03      207  |   -0.89 2600 |   -1.14 2833 |   -7.01 2264 |  Kansas City
2937  Cole Edelen               =  -2.04      125  |   -1.86 3157 |   -0.18 1887 |   -7.00 2262 |  Fairfield
2938  Jamil Miller              =  -2.05      279  |   -1.38 2959 |   -0.66 2426 |  -16.32 2918 |  Eastern Wash.
2939  Maleek Arington           =  -2.05      162  |   -0.98 2674 |   -1.07 2777 |   +0.06 1564 |  Seattle U
2940  Keith Richard             =  -2.05      260  |   -1.48 3008 |   -0.57 2329 |   -9.70 2493 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Elijah Crispin            =  -2.05      121  |   -2.15 3208 |   +0.09 1542 |  -20.62 3067 |  Bryant
2942  Chol Machot               =  -2.05       98  |   -1.25 2877 |   -0.80 2552 |   -7.38 2299 |  Georgetown
2943  Yoro Diallo               =  -2.06       79  |   -1.59 3060 |   -0.46 2217 |  -11.64 2647 |  Notre Dame
2944  Kevin McCarthy            =  -2.06      161  |   -0.72 2471 |   -1.33 2948 |  -15.08 2854 |  Army West Point
2945  Zine Eddine Bedri         =  -2.06      135  |   -0.36 2100 |   -1.71 3121 |   -6.75 2237 |  San Jose St.
2946  Rocco Lamuno              =  -2.06      321  |   -1.25 2873 |   -0.81 2568 |  -13.73 2794 |  Bucknell
2947  Justin McCarter           =  -2.07      147  |   -0.58 2326 |   -1.49 3041 |  -17.00 2948 |  Eastern Ky.
2948  Maxime Carrio             =  -2.07       91  |   -1.28 2898 |   -0.79 2543 |  -21.48 3089 |  East Texas A&M
2949  Truman Byrne              =  -2.08      191  |   -0.56 2294 |   -1.52 3051 |  -18.31 2998 |  Lipscomb
2950  Max Ortega                =  -2.08       85  |   -1.40 2972 |   -0.67 2438 |  -26.94 3201 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Rayzhon Bergersen         =  -2.08      143  |   -1.52 3028 |   -0.57 2331 |   -2.85 1883 |  Boise St.
2952  Cade Orness               =  -2.09      133  |   -1.80 3136 |   -0.29 2028 |  -15.37 2866 |  Mount St. Mary's
2953  Ace Valentine             =  -2.09      197  |   -0.58 2319 |   -1.51 3046 |  -18.53 3013 |  Robert Morris
2954  Sean Blake                =  -2.09      251  |   -2.10 3199 |   +0.01 1641 |  -10.99 2592 |  Ball St.
2955  Christian Winborne        =  -2.10      198  |   -0.72 2459 |   -1.38 2982 |  -12.44 2703 |  Nicholls
2956  Alfred Worrell Jr.        =  -2.10      295  |   -1.18 2830 |   -0.92 2648 |  -10.32 2543 |  Morgan St.
2957  Jalen Carruth             =  -2.10       87  |   +0.02 1649 |   -2.12 3215 |  -17.35 2960 |  Alabama A&M
2958  Jahni Summers             =  -2.10      276  |   -1.09 2763 |   -1.01 2728 |   -6.48 2220 |  South Dakota
2959  Devin Booker              =  -2.10      223  |   -0.91 2617 |   -1.19 2868 |   -9.22 2450 |  La Salle
2960  Emil Skytta               =  -2.11      141  |   -1.84 3150 |   -0.27 2004 |  -12.99 2743 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Ryan Williams             =  -2.11       89  |   -0.67 2399 |   -1.44 3012 |  -20.09 3049 |  Northeastern
2962  Zion Pipkin               =  -2.11      156  |   -1.55 3042 |   -0.56 2321 |  -16.34 2920 |  Sam Houston
2963  Deshawn Jean-Charles      =  -2.12      156  |   -1.10 2776 |   -1.02 2731 |  -19.54 3033 |  LIU
2964  Abdullah Amzil            =  -2.12      140  |   -1.61 3068 |   -0.51 2275 |  -20.59 3066 |  Loyola Maryland
2965  Josh Baldwin              =  -2.12      181  |   -0.50 2246 |   -1.63 3087 |  -14.37 2829 |  William & Mary
2966  Adam Boyd                 =  -2.13      183  |   -1.19 2838 |   -0.94 2674 |   -8.39 2372 |  Louisiana Tech
2967  Christian Thompson        =  -2.13       76  |   -1.89 3166 |   -0.24 1971 |  -20.54 3062 |  Missouri St.
2968  Jaiden Feroah             =  -2.14      286  |   -1.36 2950 |   -0.78 2535 |  -15.78 2885 |  Southern Utah
2969  Daquan Davis              =  -2.14      378  |   -1.48 3007 |   -0.66 2419 |  -14.62 2840 |  LIU
2970  Jacob Daniels             =  -2.14      251  |   -0.44 2188 |   -1.71 3122 |  -10.40 2547 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Roderick Williams Jr      =  -2.14      123  |   -0.79 2525 |   -1.35 2960 |  -11.97 2672 |  South Alabama
2972  Kieran Mullen             =  -2.15      130  |   -1.90 3170 |   -0.24 1977 |   -8.30 2366 |  Fla. Atlantic
2973  Andrej Acimovic           =  -2.15      162  |   -0.77 2506 |   -1.38 2980 |  -12.59 2714 |  Missouri St.
2974  Jonathan Noudjihidi       =  -2.15       72  |   -1.67 3089 |   -0.48 2237 |  -24.86 3164 |  Saint Peter's
2975  Luke Jungers              =  -2.15      202  |   -1.47 3003 |   -0.68 2447 |   -8.28 2365 |  Iona
2976  Khayri Dunn               =  -2.16      171  |   -0.08 1766 |   -2.08 3210 |  -15.39 2869 |  UNC Asheville
2977  Sublime Gbiegba           =  -2.16      155  |   -0.22 1934 |   -1.94 3188 |  -16.09 2900 |  Vermont
2978  Eddie Placer              =  -2.17      190  |   -0.82 2547 |   -1.35 2958 |  -13.63 2790 |  North Florida
2979  Brady Loughlin            =  -2.17      291  |   -1.32 2924 |   -0.85 2602 |   -6.46 2213 |  Brown
2980  Justin Jones              =  -2.17      213  |   -2.13 3206 |   -0.04 1724 |  -19.73 3036 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Mike Williams             =  -2.17      279  |   -2.17 3215 |   -0.00 1664 |  -23.51 3136 |  Jackson St.
2982  Fazl Oshodi               =  -2.18      162  |   -1.16 2814 |   -1.02 2735 |   -6.64 2228 |  Marshall
2983  Elijah Mitchell           =  -2.18      197  |   -1.69 3096 |   -0.50 2257 |  -24.76 3161 |  Prairie View
2984  Jasteven Walker           =  -2.19       95  |   -1.04 2724 |   -1.14 2836 |  -29.72 3228 |  Alabama St.
2985  Yanis Ndjonga             =  -2.19      234  |   -1.10 2770 |   -1.09 2798 |  -13.34 2766 |  Southeastern La.
2986  Jeromy Davis              =  -2.20      189  |   -0.74 2483 |   -1.46 3025 |   -9.51 2476 |  Ga. Southern
2987  Jayden Mott               =  -2.20      145  |   -1.50 3022 |   -0.70 2457 |  -15.52 2874 |  Central Conn. St.
2988  Josiah Dunham             =  -2.20      177  |   -1.35 2942 |   -0.85 2603 |  -16.73 2937 |  Southern Ind.
2989  John Broom                =  -2.20      274  |   +0.59 1040 |   -2.79 3269 |   -7.36 2297 |  Vermont
2990  Dante Kearse              =  -2.20      186  |   -0.24 1965 |   -1.96 3194 |  -15.93 2893 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Tayeshawn Cunningham-Pemb =  -2.20      220  |   -1.24 2866 |   -0.96 2691 |  -10.43 2549 |  Quinnipiac
2992  Kyrell Shaw               =  -2.20      105  |   -0.88 2590 |   -1.32 2944 |  -22.44 3115 |  Morehead St.
2993  Drey Carter               =  -2.21      149  |   +0.25 1386 |   -2.46 3249 |  -20.75 3071 |  North Ala.
2994  Kameron Tinsley           =  -2.21      267  |   -0.56 2297 |   -1.65 3101 |   -5.32 2112 |  IU Indy
2995  Olavi Suutela             =  -2.21      112  |   -0.60 2345 |   -1.61 3083 |  -15.37 2867 |  UC San Diego
2996  Alan Gballou              =  -2.21       77  |   -1.20 2842 |   -1.01 2729 |  -28.51 3220 |  Eastern Wash.
2997  Ethan Duncan              =  -2.22      179  |   -1.05 2734 |   -1.16 2849 |   -8.89 2422 |  California Baptist
2998  Manning Shareef           =  -2.22      167  |   -1.12 2786 |   -1.10 2808 |  -16.04 2898 |  Northern Colo.
2999  Chris Arias               =  -2.22      222  |   -0.12 1823 |   -2.10 3213 |  -11.93 2669 |  Wofford
3000  Ty Tabales                =  -2.24      180  |   -1.16 2817 |   -1.08 2787 |  -13.56 2782 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Myles Parker              =  -2.24      152  |   -2.09 3195 |   -0.15 1851 |  -10.77 2568 |  Marist
3002  Alex Montes               =  -2.24      104  |   -1.29 2906 |   -0.95 2682 |  -24.62 3160 |  Florida A&M
3003  Andrew Crawford           =  -2.25      209  |   -1.36 2951 |   -0.89 2629 |  -14.55 2837 |  Northern Colo.
3004  D'Andre Harrison          =  -2.25      180  |   -1.16 2816 |   -1.09 2795 |  -20.26 3055 |  Loyola Maryland
3005  Marsai Mason              =  -2.25      186  |   -2.15 3209 |   -0.10 1787 |  -15.07 2853 |  Lindenwood
3006  Jack Sullivan             =  -2.25      241  |   -1.12 2789 |   -1.13 2828 |  -11.36 2620 |  Yale
3007  Semaj Carter              =  -2.25      100  |   -1.35 2944 |   -0.91 2638 |  -25.60 3176 |  Montana
3008  Anthony Breland           =  -2.25      159  |   -1.06 2739 |   -1.19 2874 |  -18.95 3023 |  Southern Utah
3009  Khalil Williams           =  -2.26      245  |   -1.39 2965 |   -0.86 2611 |  -13.91 2804 |  Le Moyne
3010  Sayed Sayed               =  -2.26      141  |   -2.58 3254 |   +0.33 1248 |  -24.60 3158 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Seth Hubbard              =  -2.26      258  |   -0.98 2672 |   -1.28 2926 |  -17.22 2955 |  Hampton
3012  Brock Scholl              =  -2.26       97  |   -1.39 2962 |   -0.87 2619 |  -25.55 3175 |  Omaha
3013  Raysean Johnson           =  -2.26      142  |   -1.58 3054 |   -0.68 2448 |  -18.68 3016 |  FDU
3014  Jonas Zilinskas           =  -2.26      119  |   -0.68 2428 |   -1.58 3070 |  -13.78 2795 |  California Baptist
3015  Dani Pounds               =  -2.27      133  |   -2.16 3211 |   -0.11 1800 |  -18.49 3008 |  Louisiana
3016  Jaylin Payne              =  -2.27       96  |   -1.27 2887 |   -1.00 2721 |  -12.85 2735 |  FIU
3017  Campbell Blogg            =  -2.27       89  |   -2.68 3258 |   +0.42 1148 |  -24.50 3155 |  Northern Colo.
3018  Trevor Hennig             =  -2.27      199  |   -1.00 2686 |   -1.27 2923 |   -7.04 2267 |  ETSU
3019  Daniel Ntambwe            =  -2.29      136  |   -1.24 2869 |   -1.04 2751 |  -26.09 3187 |  Eastern Ill.
3020  Jaden Smith               =  -2.29      145  |   -1.94 3176 |   -0.35 2091 |  -17.14 2952 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Ken Walker                =  -2.30      129  |   -0.90 2605 |   -1.40 2991 |  -17.02 2949 |  Saint Peter's
3022  Ty Francis                =  -2.30      270  |   -2.54 3250 |   +0.24 1351 |  -13.35 2767 |  Le Moyne
3023  Cortez Graham-Howard      =  -2.30      112  |   -0.81 2536 |   -1.49 3040 |  -25.34 3172 |  North Ala.
3024  Jamias Ferere             =  -2.31      154  |   +0.26 1371 |   -2.57 3257 |  -20.56 3064 |  Gardner-Webb
3025  Mark Butler               =  -2.32      281  |   -1.35 2945 |   -0.97 2697 |  -18.10 2993 |  Rider
3026  Pearse McGuinn            =  -2.32      106  |   -0.08 1767 |   -2.24 3231 |  -25.78 3182 |  Stonehill
3027  Tybo Bailey               =  -2.32      182  |   -1.11 2780 |   -1.21 2890 |  -15.37 2865 |  Southeastern La.
3028  Emmett Marquardt          =  -2.32      260  |   -1.54 3040 |   -0.78 2527 |  -17.26 2958 |  Eastern Wash.
3029  Petar Ivancic             =  -2.32      118  |   -1.72 3107 |   -0.60 2364 |  -10.15 2533 |  CSU Bakersfield
3030  Michael Collins           =  -2.33      127  |   -0.73 2472 |   -1.60 3080 |   -4.64 2061 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Xavier Spencer            =  -2.33      232  |   -1.68 3094 |   -0.65 2412 |  -13.28 2760 |  Lindenwood
3032  Marko Markovic            =  -2.34       95  |   -1.89 3163 |   -0.45 2194 |  -25.66 3179 |  East Texas A&M
3033  Josiah Coleman            =  -2.34      248  |   -3.29 3271 |   +0.95  609 |   -5.84 2162 |  New Hampshire
3034  Jess Esso Essis           =  -2.34      212  |   -1.90 3169 |   -0.44 2188 |  -15.98 2897 |  Cal Poly
3035  Zavier Fitch              =  -2.34      145  |   -0.72 2460 |   -1.62 3085 |  -15.32 2863 |  UNC Greensboro
3036  Titas Sargiunas           =  -2.35      283  |   -1.10 2777 |   -1.24 2908 |  -12.94 2740 |  Lipscomb
3037  Jayden Moore              =  -2.35      149  |   -1.81 3142 |   -0.54 2299 |  -12.87 2737 |  North Dakota
3038  Keenan Garner             =  -2.35      238  |   +0.04 1627 |   -2.39 3245 |  -11.90 2665 |  Central Mich.
3039  Luke Kearney              =  -2.37      146  |   -0.48 2235 |   -1.88 3170 |  -16.68 2934 |  Portland St.
3040  Keith McKnight            =  -2.37      293  |   -0.91 2613 |   -1.46 3024 |   -9.86 2511 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Aaron Davis               =  -2.37      157  |   -2.17 3212 |   -0.20 1922 |  -21.43 3086 |  Hampton
3042  Camden Thompson           =  -2.37      212  |   -0.72 2463 |   -1.65 3103 |  -22.61 3120 |  Oakland
3043  Saxby Sunderland          =  -2.38      195  |   -1.21 2854 |   -1.17 2851 |  -27.91 3214 |  Alcorn
3044  Nassim Mashhour           =  -2.39      379  |   -0.11 1806 |   -2.28 3234 |  -20.02 3047 |  Oakland
3045  Terrence Hampton Jr.      =  -2.40      138  |   -1.29 2902 |   -1.12 2819 |  -26.19 3190 |  Alabama St.
3046  John St. Germain III      =  -2.41      131  |   -2.22 3223 |   -0.19 1901 |  -20.56 3063 |  Holy Cross
3047  Tayshaun Wells            =  -2.41      176  |   -1.04 2717 |   -1.37 2978 |  -20.33 3056 |  Gardner-Webb
3048  Kyle Morgan               =  -2.41      191  |   -0.95 2652 |   -1.47 3027 |  -14.84 2847 |  Winthrop
3049  Aris Rodriguez            =  -2.42      177  |   -1.71 3102 |   -0.71 2473 |  -18.14 2995 |  Utah Tech
3050  Thomas Duchamp            =  -2.42      205  |   -1.76 3124 |   -0.66 2420 |  -16.22 2911 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Favour Aire               =  -2.43       85  |   -1.65 3080 |   -0.78 2537 |  -34.43 3253 |  Coppin St.
3052  Ty Bevins                 =  -2.43      282  |   -0.47 2223 |   -1.96 3195 |  -17.72 2975 |  Rider
3053  Justin Hinds              =  -2.44      143  |   -0.99 2683 |   -1.45 3013 |  -10.92 2586 |  Air Force
3054  Jaden Schutt              =  -2.44      319  |   -1.37 2953 |   -1.07 2783 |   -8.01 2351 |  Kansas St.
3055  Kenneth Chime             =  -2.44      206  |   -0.44 2196 |   -1.99 3198 |  -16.51 2928 |  West Ga.
3056  Arman Madi                =  -2.44      106  |   -1.86 3156 |   -0.58 2341 |  -22.24 3111 |  Sacramento St.
3057  DeAndre Williams          =  -2.45      354  |   -0.86 2571 |   -1.59 3078 |  -10.85 2576 |  Maine
3058  AJ Dent                   =  -2.45      280  |   -2.31 3232 |   -0.13 1839 |  -12.73 2725 |  Nicholls
3059  Jackson Seastrunk         =  -2.45      116  |   -0.70 2437 |   -1.75 3141 |  -18.39 3004 |  Bradley
3060  Sean Van Dorn Jr.         =  -2.45      105  |   -0.25 1972 |   -2.20 3227 |  -35.85 3258 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Jozohn Price              =  -2.45       99  |   -0.71 2455 |   -1.74 3131 |  -27.01 3203 |  N.C. Central
3062  Justyn Fernandez          =  -2.45      210  |   -1.56 3050 |   -0.89 2632 |   -4.02 2005 |  UAB
3063  Victor Ezeh               =  -2.46      198  |   -1.79 3135 |   -0.66 2424 |  -22.98 3133 |  UMES
3064  Kobe Edwards              =  -2.46       93  |   -0.92 2623 |   -1.54 3057 |  -18.52 3011 |  Col. of Charleston
3065  Ahmad Torrence            =  -2.46      103  |   -1.91 3173 |   -0.55 2306 |  -26.77 3199 |  Norfolk St.
3066  Daveyon Lydner            =  -2.47      107  |   -1.13 2792 |   -1.34 2952 |  -26.69 3195 |  Coppin St.
3067  Christian Valarezo        =  -2.47      131  |   -0.45 2206 |   -2.02 3201 |  -19.27 3028 |  West Florida
3068  Nate Fouts                =  -2.47      253  |   -1.49 3009 |   -0.99 2712 |  -14.23 2824 |  Canisius
3069  Jo Van Buggenhout         =  -2.47       92  |   -1.55 3041 |   -0.92 2660 |  -21.66 3097 |  Sacred Heart
3070  Ethan Blackmon            =  -2.48       98  |   -1.66 3085 |   -0.82 2572 |  -18.33 3002 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Kendall Blue              =  -2.48      158  |   -0.70 2444 |   -1.77 3144 |   -9.54 2480 |  St. Thomas (MN)
3072  Ayden Carter              =  -2.48      224  |   -0.36 2101 |   -2.12 3219 |  -18.84 3018 |  Detroit Mercy
3073  Jovan Ristic              =  -2.49      249  |   -1.75 3118 |   -0.74 2492 |  -14.46 2832 |  UMBC
3074  Deven Bates               =  -2.49       93  |   -1.22 2857 |   -1.27 2920 |  -18.96 3024 |  Louisiana Tech
3075  Daniel Johnson            =  -2.50      230  |   -1.07 2754 |   -1.42 3004 |  -19.90 3042 |  Bethune-Cookman
3076  Ewan Steele               =  -2.50      121  |   -2.21 3219 |   -0.28 2021 |  -25.64 3178 |  Stonehill
3077  Jordan Pennick            =  -2.50      282  |   -1.35 2940 |   -1.16 2847 |  -10.89 2582 |  Navy
3078  Nick Richart              =  -2.51      113  |   -1.27 2889 |   -1.24 2903 |  -14.61 2839 |  California Baptist
3079  Alphonzo Billups III      =  -2.51      295  |   -0.82 2548 |   -1.69 3115 |   -6.46 2215 |  Longwood
3080  Sean Griffin              =  -2.52      120  |   -1.73 3110 |   -0.79 2538 |  -21.33 3083 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Trey Simpson              =  -2.52      115  |   -1.76 3122 |   -0.76 2515 |  -14.20 2822 |  Kennesaw St.
3082  J.C. Riley Jr.            =  -2.52       79  |   -0.44 2183 |   -2.09 3211 |  -31.77 3241 |  Norfolk St.
3083  Denver Anglin             =  -2.53      279  |   -0.89 2594 |   -1.64 3093 |   -7.93 2344 |  Merrimack
3084  Royal Blue Smith          =  -2.53      122  |   -0.58 2320 |   -1.95 3191 |  -10.47 2551 |  Arkansas St.
3085  Quron Elliott             =  -2.53      249  |   -0.13 1841 |   -2.39 3246 |   -9.90 2517 |  Manhattan
3086  Kelcy Phipps              =  -2.53      223  |   -1.39 2960 |   -1.14 2834 |  -13.02 2744 |  UNC Asheville
3087  Shelton Henton            =  -2.53      171  |   -0.95 2649 |   -1.58 3072 |  -11.48 2627 |  Lafayette
3088  Isaiah Dorceus            =  -2.53      129  |   -1.43 2981 |   -1.10 2806 |  -24.59 3156 |  Milwaukee
3089  Julien Smith              =  -2.54       93  |   -3.08 3267 |   +0.54 1010 |  -22.48 3117 |  Mount St. Mary's
3090  Hussain Williams          =  -2.54      143  |   -1.73 3111 |   -0.80 2554 |  -23.17 3134 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Joshua DeCady             =  -2.55      260  |   -1.17 2822 |   -1.38 2984 |  -12.47 2706 |  Hofstra
3092  Tyrell Bowles             =  -2.55      238  |   -2.47 3245 |   -0.08 1773 |  -17.13 2951 |  LIU
3093  Augustine Ekwe            =  -2.56      304  |   -1.80 3138 |   -0.76 2507 |  -15.58 2878 |  Weber St.
3094  Jakai Sanders             =  -2.56      209  |   -1.74 3112 |   -0.82 2574 |  -18.59 3014 |  Monmouth
3095  Chase Dawson              =  -2.56      281  |   -0.44 2185 |   -2.12 3217 |  -13.22 2757 |  Morehead St.
3096  Jayden Kelsey             =  -2.56      168  |   -1.29 2901 |   -1.27 2919 |  -12.49 2710 |  Binghamton
3097  Devon Arlington           =  -2.56      208  |   -2.07 3191 |   -0.49 2253 |  -16.93 2944 |  Stonehill
3098  Papa Kounta               =  -2.56       87  |   -1.03 2714 |   -1.53 3054 |  -22.53 3119 |  UAlbany
3099  Rontavious Blackshear     =  -2.57      109  |   -1.50 3018 |   -1.07 2778 |  -21.63 3095 |  Niagara
3100  Dom Clay                  =  -2.59      158  |   -2.17 3214 |   -0.42 2161 |  -17.73 2976 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Devon Malcolm             =  -2.59      140  |   -3.13 3268 |   +0.54 1015 |  -14.98 2850 |  UC Riverside
3102  Paul McMillan IV          =  -2.59      213  |   -0.96 2661 |   -1.63 3088 |  -22.82 3129 |  Alabama St.
3103  Isaiah Griffin            =  -2.60      279  |   -1.48 3005 |   -1.13 2827 |  -22.19 3110 |  UMES
3104  Roman Miller              =  -2.61       77  |   -0.92 2627 |   -1.68 3113 |  -37.68 3265 |  Stetson
3105  Cam Amboree               =  -2.61      131  |   -0.96 2662 |   -1.65 3099 |  -32.48 3246 |  Southern U.
3106  Jacoi Hutchinson          =  -2.62      280  |   -1.44 2985 |   -1.18 2858 |  -11.58 2640 |  Troy
3107  Chandler Davis            =  -2.62      149  |   -1.86 3155 |   -0.76 2511 |  -25.70 3181 |  Florida A&M
3108  DJ Davis                  =  -2.62      172  |   -1.14 2800 |   -1.48 3038 |  -27.19 3207 |  Jackson St.
3109  Jordan Muller             =  -2.62      268  |   -0.87 2585 |   -1.75 3138 |   -7.53 2315 |  California Baptist
3110  Shaedon Simpson           =  -2.63      104  |   -1.51 3026 |   -1.12 2822 |  -21.94 3104 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Bahsil Laster             =  -2.64      291  |   -1.53 3032 |   -1.11 2814 |  -18.05 2990 |  Norfolk St.
3112  Ibrahima Traore           =  -2.64      229  |   -2.28 3229 |   -0.36 2101 |  -12.01 2674 |  Morgan St.
3113  Zach Kraft                =  -2.64      218  |   -0.62 2365 |   -2.02 3205 |   -8.86 2420 |  North Dakota
3114  Jamyron Keller            =  -2.65      170  |   -1.61 3069 |   -1.03 2747 |  -16.51 2927 |  Louisiana
3115  Jalen Calloway            =  -2.65      183  |   -0.43 2177 |   -2.22 3230 |  -26.77 3198 |  Eastern Ill.
3116  Kyle Pock                 =  -2.65       73  |   -1.01 2694 |   -1.64 3096 |  -27.07 3205 |  UNI
3117  Nick Jones                =  -2.66      190  |   -0.91 2619 |   -1.75 3140 |  -18.32 3001 |  LSU New Orleans
3118  Cham Okey                 =  -2.67      213  |   -1.20 2843 |   -1.47 3029 |  -16.62 2932 |  LSU New Orleans
3119  Trenton Walters           =  -2.69       94  |   -1.82 3143 |   -0.87 2617 |  -26.82 3200 |  Niagara
3120  Trey Perry                =  -2.69      254  |   -1.52 3029 |   -1.18 2859 |  -13.97 2811 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Derrian Ford              =  -2.69      263  |   -0.36 2102 |   -2.34 3241 |   -8.96 2431 |  Temple
3122  Makoi Mabor Makoi         =  -2.70      224  |   -1.58 3053 |   -1.11 2817 |  -16.26 2913 |  Mercer
3123  Trent Edwards             =  -2.70      284  |   -2.74 3261 |   +0.04 1612 |  -11.91 2666 |  Morgan St.
3124  Jamie Phillips Jr.        =  -2.70      245  |   +0.32 1320 |   -3.02 3273 |  -17.40 2965 |  Jacksonville
3125  Nigel Thomas              =  -2.70      126  |   -1.46 2996 |   -1.24 2909 |  -35.32 3256 |  Alcorn
3126  JJ Starling               =  -2.71      222  |   -1.55 3047 |   -1.16 2846 |  -13.87 2801 |  Buffalo
3127  Dyllan Thompson           =  -2.73      123  |   -0.45 2208 |   -2.27 3233 |  -24.12 3147 |  Weber St.
3128  Braylon Jackson           =  -2.73       75  |   -1.65 3083 |   -1.08 2786 |  -28.24 3217 |  South Carolina St.
3129  Jhace Johnson             =  -2.73      196  |   -1.68 3093 |   -1.05 2758 |  -14.12 2819 |  Central Conn. St.
3130  Brendan Johnson           =  -2.73      311  |   -1.97 3179 |   -0.76 2516 |  -19.53 3032 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Warren Marshall IV        =  -2.74      260  |   -1.05 2729 |   -1.69 3116 |  -21.55 3093 |  Oakland
3132  Rocco Awad                =  -2.74      202  |   -2.54 3249 |   -0.20 1921 |  -20.16 3052 |  NJIT
3133  Jude Haigh                =  -2.74      141  |   -1.29 2909 |   -1.45 3021 |  -22.65 3122 |  Holy Cross
3134  Devin Dinkins             =  -2.76      100  |   -1.72 3103 |   -1.04 2749 |  -19.13 3027 |  Delaware
3135  Aaron Powell              =  -2.76      183  |   -2.15 3210 |   -0.60 2373 |  -18.48 3006 |  Weber St.
3136  Jaylen Wharton            =  -2.76       97  |   -1.41 2974 |   -1.35 2959 |  -37.46 3261 |  Prairie View
3137  Carlos Lopez              =  -2.77       76  |   -0.85 2568 |   -1.92 3182 |  -30.35 3232 |  Hofstra
3138  Antonio Baker Jr.         =  -2.77       96  |   -0.75 2490 |   -2.02 3206 |  -37.51 3262 |  Florida A&M
3139  Dramane Camara            =  -2.78      194  |   -1.19 2840 |   -1.58 3073 |  -21.51 3091 |  Norfolk St.
3140  Anthony Arrington, Jr.    =  -2.78      233  |   -1.41 2973 |   -1.37 2973 |  -13.43 2774 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Aaron Hall                =  -2.78       93  |   -2.08 3193 |   -0.70 2456 |  -37.61 3263 |  Southern U.
3142  Khalil Farmer             =  -2.78      306  |   -1.02 2709 |   -1.76 3142 |  -18.31 2999 |  Rider
3143  Jaylen Cross              =  -2.78      233  |   -1.20 2844 |   -1.59 3074 |  -13.55 2781 |  Coastal Carolina
3144  Geon Hutchins             =  -2.79      165  |   -2.01 3185 |   -0.78 2536 |  -16.96 2945 |  UNI
3145  Godswill Erheriene        =  -2.80      264  |   -1.10 2773 |   -1.70 3120 |  -17.42 2967 |  UIW
3146  Sebastien Emenalo         =  -2.82      156  |   -1.64 3079 |   -1.17 2855 |  -24.16 3150 |  Loyola Maryland
3147  Kedrick Osby              =  -2.82      219  |   -1.75 3119 |   -1.06 2767 |  -17.89 2983 |  LSU New Orleans
3148  Langston Reynolds         =  -2.82      254  |   -1.89 3162 |   -0.93 2665 |  -13.65 2791 |  Northern Colo.
3149  Jermaine Coleman          =  -2.82      109  |   -1.45 2986 |   -1.37 2975 |  -24.16 3149 |  Youngstown St.
3150  Tayvion Tangiora          =  -2.84       96  |   -1.65 3081 |   -1.19 2867 |  -26.56 3193 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Jah-Mel Bruce             =  -2.84      166  |   -1.32 2925 |   -1.52 3052 |  -19.51 3031 |  Nicholls
3152  London Maiden             =  -2.85      215  |   -2.22 3222 |   -0.63 2394 |  -21.00 3077 |  Detroit Mercy
3153  Michael Wilson Jr.        =  -2.87      353  |   -1.68 3091 |   -1.19 2870 |  -13.16 2754 |  Canisius
3154  Jordan Lowery             =  -2.87      173  |   -1.13 2791 |   -1.74 3134 |  -20.80 3072 |  Cleveland St.
3155  Tanner Cuff               =  -2.87      154  |   -1.39 2967 |   -1.48 3037 |  -10.61 2558 |  Hawaii
3156  Jaden Ellis               =  -2.88      125  |   -1.42 2976 |   -1.47 3028 |  -18.51 3009 |  Army West Point
3157  Jayme Mitchell Jr.        =  -2.89      153  |   -2.62 3256 |   -0.27 1997 |  -22.18 3109 |  Hampton
3158  Ta'Zir Smith              =  -2.91      220  |   -2.12 3203 |   -0.78 2534 |  -17.96 2986 |  Robert Morris
3159  Gideon Ekukwai            =  -2.91      153  |   -1.07 2752 |   -1.83 3157 |  -13.60 2785 |  Delaware St.
3160  Armari Carraway           =  -2.91      108  |   -0.98 2675 |   -1.93 3186 |  -28.14 3216 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Tanner Vogel              =  -2.92      202  |   -0.31 2038 |   -2.62 3261 |  -28.87 3223 |  Eastern Ill.
3162  Willie Foster             =  -2.93      223  |   -1.53 3035 |   -1.40 2993 |  -16.12 2905 |  Northern Ky.
3163  Gabe Pickens              =  -2.94      102  |   -1.21 2855 |   -1.73 3127 |  -25.04 3166 |  New Mexico St.
3164  Anton Safin               =  -2.95       82  |   -1.26 2880 |   -1.69 3117 |  -25.21 3168 |  California Baptist
3165  Tai Hamilton              =  -2.96      102  |   -1.77 3128 |   -1.19 2875 |  -27.26 3208 |  Winthrop
3166  JR Bartelus               =  -2.97      168  |   -2.49 3247 |   -0.48 2233 |  -21.45 3087 |  North Florida
3167  B.J. Davis-Ray            =  -2.97      300  |   -2.04 3189 |   -0.93 2663 |  -11.49 2630 |  Northern Ky.
3168  Chris Eagan               =  -2.98       80  |   -1.50 3023 |   -1.47 3031 |  -26.95 3202 |  American
3169  Steven Huan               =  -3.01       81  |   -2.44 3241 |   -0.57 2327 |  -33.17 3249 |  UMBC
3170  Noah Limol                =  -3.01      101  |   -1.70 3099 |   -1.31 2940 |  -24.06 3146 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Caden Hawkins             =  -3.01       76  |   -0.93 2636 |   -2.08 3209 |  -25.28 3171 |  Southern Ill.
3172  Tyler Spratt              =  -3.01      258  |   -1.58 3052 |   -1.44 3010 |  -20.58 3065 |  Detroit Mercy
3173  Victor Vanderstraeten     =  -3.02      350  |   -1.45 2988 |   -1.57 3066 |  -16.13 2906 |  NJIT
3174  James Dyson-Merwe         =  -3.03       89  |   -1.47 3002 |   -1.55 3061 |  -24.40 3154 |  Evansville
3175  Khalil Badru              =  -3.03      182  |   -0.43 2176 |   -2.60 3260 |  -16.30 2916 |  Vermont
3176  Kaden Rickard             =  -3.05      128  |   -1.59 3057 |   -1.46 3023 |  -10.91 2584 |  Kennesaw St.
3177  Jacen Holloway            =  -3.06      312  |   -2.47 3244 |   -0.59 2348 |   -8.96 2432 |  Army West Point
3178  Jordan Skyers             =  -3.06      310  |   -1.48 3006 |   -1.58 3069 |  -18.51 3010 |  Norfolk St.
3179  Kahlil Singleton          =  -3.07      264  |   -1.59 3058 |   -1.47 3034 |  -16.66 2933 |  LSU New Orleans
3180  Tymias Williams           =  -3.07      313  |   -1.66 3084 |   -1.42 3000 |  -26.21 3191 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Caleb Williams            =  -3.08      211  |   -0.93 2635 |   -2.15 3221 |  -20.66 3069 |  Jacksonville
3182  Christian Richardson      =  -3.08      147  |   -1.26 2885 |   -1.82 3153 |  -38.72 3267 |  Alcorn
3183  Jason Kimbrough Jr.       =  -3.09      267  |   -0.76 2494 |   -2.34 3242 |  -23.22 3135 |  Texas Southern
3184  Cole Farrell              =  -3.10      211  |   -1.94 3177 |   -1.16 2844 |  -16.10 2902 |  Niagara
3185  Sadiku Ibine Ayo          =  -3.12      164  |   -1.38 2957 |   -1.74 3132 |  -14.92 2849 |  Iona
3186  Matt Anglo                =  -3.13      132  |   -1.01 2692 |   -2.12 3218 |  -34.29 3252 |  Mississippi Val.
3187  Devin Davenport           =  -3.13      113  |   -1.72 3105 |   -1.41 2998 |  -39.70 3269 |  Eastern Ill.
3188  Teon Tindal               =  -3.15      116  |   -1.30 2913 |   -1.85 3161 |  -22.12 3108 |  South Carolina St.
3189  Deraje Agbaosi            =  -3.16      269  |   -2.58 3253 |   -0.59 2352 |  -16.83 2938 |  Mercyhurst
3190  Justin Page               =  -3.17      167  |   -0.67 2413 |   -2.49 3252 |  -32.19 3243 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Devin Ceaser              =  -3.18      209  |   -2.72 3260 |   -0.46 2210 |  -17.23 2956 |  UMBC
3192  Xavier Istomin-Monroe     =  -3.18      148  |   -1.06 2741 |   -2.12 3216 |  -28.74 3222 |  Detroit Mercy
3193  Rob Diaz III              =  -3.18      292  |   -1.16 2819 |   -2.02 3204 |  -13.34 2764 |  North Dakota St.
3194  Geoff Sprouse             =  -3.21      294  |   -1.91 3172 |   -1.30 2934 |  -15.96 2894 |  Mercyhurst
3195  Nicholas McLean           =  -3.21      171  |   -1.27 2888 |   -1.94 3189 |  -19.36 3029 |  Queens (NC)
3196  Dorian McMillian          =  -3.22      310  |   -2.93 3265 |   -0.29 2023 |  -24.06 3145 |  Jackson St.
3197  Jahmari Hamilton-Brown    =  -3.22      138  |   -1.80 3141 |   -1.42 3003 |  -47.14 3276 |  Ark.-Pine Bluff
3198  Luke Mayberry             =  -3.23      138  |   -2.35 3236 |   -0.88 2624 |  -22.94 3132 |  Navy
3199  Kehlin Farooq             =  -3.23      230  |   -0.41 2159 |   -2.82 3270 |  -25.39 3173 |  Texas Southern
3200  Ben Kalonji               =  -3.24      192  |   -2.37 3238 |   -0.87 2616 |  -21.67 3098 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Taj Bryant                =  -3.26      200  |   -3.30 3272 |   +0.05 1605 |  -31.28 3236 |  Wagner
3202  Lance Stone               =  -3.27      221  |   -1.54 3037 |   -1.73 3126 |  -22.29 3112 |  Detroit Mercy
3203  Jinwoo Kim                =  -3.27      302  |   -1.53 3034 |   -1.74 3130 |  -14.66 2843 |  Navy
3204  John Kelly                =  -3.27      221  |   -2.22 3220 |   -1.05 2762 |  -21.38 3084 |  NJIT
3205  Nathan Ojukwu             =  -3.27      130  |   -0.91 2621 |   -2.36 3244 |  -26.04 3185 |  Northwestern St.
3206  Darrion Sutton            =  -3.28      167  |   -0.97 2666 |   -2.30 3239 |  -25.48 3174 |  Southeast Mo. St.
3207  Vince Buzelis             =  -3.29      310  |   -1.44 2984 |   -1.85 3160 |   -9.06 2436 |  South Dakota
3208  Cahmai Crosby             =  -3.29      228  |   -2.08 3192 |   -1.21 2883 |  -19.78 3039 |  Omaha
3209  Rex Stirling              =  -3.29      117  |   -1.67 3088 |   -1.63 3086 |  -33.32 3250 |  Jacksonville
3210  Jackson Skipper           =  -3.30      157  |   -1.35 2941 |   -1.95 3193 |  -24.38 3153 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Chas Lewless              =  -3.32      220  |   -1.88 3158 |   -1.45 3016 |  -18.05 2989 |  West Ga.
3212  Tristen Wilson            =  -3.33      307  |   -2.56 3251 |   -0.76 2519 |  -15.39 2870 |  Holy Cross
3213  Mike James                =  -3.34      169  |   -1.45 2989 |   -1.89 3173 |  -29.60 3227 |  Alabama St.
3214  Kaden Stuckey             =  -3.37      139  |   -1.33 2931 |   -2.04 3208 |  -29.03 3224 |  Le Moyne
3215  Brandon Weston            =  -3.37      192  |   -1.51 3027 |   -1.86 3163 |  -15.85 2888 |  Southern Miss.
3216  Andre Pasha               =  -3.38      266  |   -2.57 3252 |   -0.81 2558 |  -13.99 2815 |  Bryant
3217  Chris Fields Jr.          =  -3.38      384  |   -0.95 2647 |   -2.43 3248 |  -21.96 3105 |  Oakland
3218  Deondrea Lindsey          =  -3.40      159  |   -2.02 3186 |   -1.37 2979 |  -21.08 3078 |  Tennessee St.
3219  Clarence Massamba         =  -3.43      207  |   -1.57 3051 |   -1.86 3165 |  -10.06 2527 |  UC Davis
3220  Juaquin Dixon             =  -3.44      150  |   -2.27 3227 |   -1.16 2848 |  -24.05 3144 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Calvin Sirmans            =  -3.47      248  |   -1.26 2883 |   -2.21 3229 |  -32.60 3247 |  Alcorn
3222  Jalen Brown               =  -3.52      187  |   -2.03 3187 |   -1.49 3043 |  -21.84 3101 |  Montana
3223  Tajae Jones               =  -3.53      148  |   -2.65 3257 |   -0.88 2626 |  -37.19 3260 |  Wagner
3224  Bryce Baker               =  -3.53      330  |   -1.07 2746 |   -2.46 3250 |  -20.05 3048 |  Rider
3225  LeBron Thomas             =  -3.54       89  |   -2.03 3188 |   -1.51 3047 |  -31.45 3239 |  Green Bay
3226  Josh Powell               =  -3.54      148  |   -1.79 3132 |   -1.75 3139 |  -36.81 3259 |  Alcorn
3227  Eddie Cooke III           =  -3.54      184  |   -3.36 3275 |   -0.19 1900 |  -22.42 3114 |  Robert Morris
3228  Elijah Elliott            =  -3.55      190  |   -1.63 3075 |   -1.92 3183 |  -20.12 3051 |  North Florida
3229  Davius Loury              =  -3.55      137  |   -2.34 3234 |   -1.22 2895 |  -29.83 3229 |  Chicago St.
3230  Mario Tatum, Jr.          =  -3.59      312  |   -1.76 3120 |   -1.83 3156 |  -17.70 2973 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Nikk Williams             =  -3.59      175  |   -3.16 3269 |   -0.44 2183 |  -32.17 3242 |  Jackson St.
3232  Juok Riak                 =  -3.60      131  |   -1.31 2919 |   -2.29 3236 |  -29.47 3225 |  Southern Utah
3233  Grant Whitaker            =  -3.60      132  |   -1.04 2719 |   -2.57 3256 |  -28.30 3218 |  Bellarmine
3234  Alvin Cole                =  -3.62      213  |   -2.97 3266 |   -0.65 2411 |  -28.13 3215 |  UMES
3235  Aidan Richard             =  -3.65      320  |   -3.21 3270 |   -0.45 2197 |  -15.80 2886 |  Holy Cross
3236  James Jones               =  -3.68      194  |   -2.23 3224 |   -1.45 3019 |  -17.80 2978 |  Central Conn. St.
3237  Tory James Jr.            =  -3.71      204  |   -1.80 3137 |   -1.91 3180 |  -31.27 3235 |  Mississippi Val.
3238  Ries Naugle               =  -3.71      309  |   -2.24 3225 |   -1.46 3026 |  -12.43 2702 |  USC Upstate
3239  Kean Webb                 =  -3.75      160  |   -2.00 3184 |   -1.75 3137 |  -23.72 3139 |  UAlbany
3240  Trenton Ruth              =  -3.75      210  |   -2.17 3216 |   -1.58 3071 |  -21.72 3099 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Danny Stephens            =  -3.75      212  |   -2.39 3239 |   -1.36 2968 |  -17.35 2961 |  Western Ill.
3242  Flash Burton              =  -3.76      276  |   -2.31 3231 |   -1.45 3022 |  -17.70 2974 |  UMBC
3243  Braylhan Thomas           =  -3.77      177  |   -2.17 3213 |   -1.60 3082 |  -34.58 3254 |  Alcorn
3244  Drew McKenna              =  -3.78      196  |   -3.90 3279 |   +0.12 1504 |  -14.81 2846 |  New Hampshire
3245  Everett Barnes            =  -3.81      144  |   -2.36 3237 |   -1.45 3020 |  -30.05 3230 |  Loyola Maryland
3246  Rayvon Griffith           =  -3.88      194  |   -0.29 2014 |   -3.59 3278 |  -21.59 3094 |  Cleveland St.
3247  Killian Gribben           =  -3.91      169  |   -2.46 3243 |   -1.45 3015 |  -23.85 3141 |  Maine
3248  Ralph Martino Jr.         =  -3.92      151  |   -2.28 3228 |   -1.64 3094 |  -31.57 3240 |  Florida A&M
3249  Dayjaun Anderson          =  -3.98      368  |   -1.29 2907 |   -2.69 3264 |  -20.43 3059 |  ULM
3250  Jesse Mcintosh            =  -4.01      145  |   -0.24 1961 |   -3.77 3279 |  -25.95 3184 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Braylon Johnson           =  -4.07      144  |   -1.14 2801 |   -2.93 3272 |  -48.21 3279 |  Ark.-Pine Bluff
3252  Jahseem Felton            =  -4.07      136  |   -1.83 3148 |   -2.24 3232 |  -41.00 3271 |  Alcorn
3253  Ben Pearce                =  -4.08      324  |   -2.19 3217 |   -1.89 3171 |  -13.61 2786 |  Manhattan
3254  Carter Berg-McLean        =  -4.10      235  |   -2.13 3205 |   -1.97 3197 |  -22.75 3126 |  Loyola Maryland
3255  Daniel Dormu              =  -4.11      190  |   -1.83 3149 |   -2.29 3235 |  -33.51 3251 |  Southern U.
3256  Josh Pratt                =  -4.13      217  |   -2.22 3221 |   -1.91 3181 |   -9.60 2485 |  Columbia
3257  MACALEAB.RICH             =  -4.14      140  |   -2.25 3226 |   -1.89 3174 |  -46.63 3275 |  Ark.-Pine Bluff
3258  Treven Raymon             =  -4.15      148  |   -2.51 3248 |   -1.65 3098 |  -22.69 3123 |  South Carolina St.
3259  Preist Ryan               =  -4.27      329  |   -2.88 3263 |   -1.39 2989 |  -15.92 2892 |  Canisius
3260  Saadiq Moore              =  -4.28      189  |   -2.35 3235 |   -1.93 3184 |  -31.34 3238 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Trey Thomas               =  -4.30      253  |   -2.11 3201 |   -2.19 3226 |  -32.35 3244 |  Alcorn
3262  Pavle Stosic              =  -4.32      140  |   -1.53 3036 |   -2.79 3268 |  -30.39 3233 |  FDU
3263  Malek Robinson            =  -4.34      280  |   -2.47 3246 |   -1.87 3168 |  -20.87 3075 |  Chicago St.
3264  Jaden Miller              =  -4.37      154  |   -1.14 2803 |   -3.23 3276 |  -40.96 3270 |  Eastern Ill.
3265  Gabriel Martinez          =  -4.43      264  |   -1.89 3165 |   -2.54 3254 |  -31.33 3237 |  Mississippi Val.
3266  Micah Bell                =  -4.43      159  |   -2.69 3259 |   -1.73 3128 |  -35.53 3257 |  Prairie View
3267  Karris Bilal              =  -4.47      316  |   -2.79 3262 |   -1.68 3110 |  -24.77 3162 |  Texas Southern
3268  Marqueas Bell             =  -4.55      194  |   -1.86 3154 |   -2.69 3263 |  -26.13 3188 |  Southeast Mo. St.
3269  Patrick O'Brien           =  -4.57      193  |   -3.73 3278 |   -0.84 2591 |  -26.04 3186 |  Bucknell
3270  Jalen Tatum               =  -4.61      333  |   -2.93 3264 |   -1.68 3111 |  -39.48 3268 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Kalli Johnson             =  -4.78      181  |   -1.75 3117 |   -3.03 3274 |  -47.23 3277 |  Ark.-Pine Bluff
3272  CJ Smith                  =  -4.79      240  |   -2.14 3207 |   -2.65 3262 |  -43.66 3273 |  Ark.-Pine Bluff
3273  Jaden Kempson             =  -4.84      287  |   -3.35 3274 |   -1.49 3039 |  -26.63 3194 |  Florida A&M
3274  Markus Blackwell          =  -4.89      111  |   -3.37 3276 |   -1.51 3049 |  -46.07 3274 |  Eastern Ill.
3275  Clinton Efinda            =  -4.97      335  |   -2.10 3196 |   -2.87 3271 |  -16.98 2946 |  Canisius
3276  Ma'Kye Taylor             =  -5.04      222  |   -3.35 3273 |   -1.69 3114 |  -37.62 3264 |  Alcorn
3277  Daisean Williford         =  -5.11      267  |   -2.33 3233 |   -2.78 3267 |  -27.69 3211 |  Florida A&M
3278  Jai’chaunn Hayes          =  -5.18      260  |   -2.60 3255 |   -2.58 3258 |  -43.60 3272 |  Ark.-Pine Bluff
3279  Creed Williamson          =  -7.07      292  |   -3.72 3277 |   -3.35 3277 |  -47.95 3278 |  Ark.-Pine Bluff
```
