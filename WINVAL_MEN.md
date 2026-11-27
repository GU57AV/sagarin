# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-26. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 26 Thursday, 1135 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 56+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +5.1 points
per 40 minutes; pace = 70.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Isaac Asuma               =  +5.55      212  |   +3.68    4 |   +1.87   96 |  +30.70   40 |  Minnesota
   2  Andrej Stojakovic         =  +5.49      217  |   +4.92    1 |   +0.56  866 |  +33.85   16 |  Illinois
   3  Toni Bryant               =  +5.46      175  |   +3.05   19 |   +2.41   22 |  +39.61    2 |  Missouri
   4  Quinn Ellis               =  +5.33      236  |   +2.73   35 |   +2.61   15 |  +27.57   83 |  St. John's (NY)
   5  Thijs De Ridder           =  +5.30      212  |   +3.14   12 |   +2.16   35 |  +32.02   27 |  Virginia
   6  Tyler Tanner              =  +5.26      226  |   +1.92  134 |   +3.33    3 |  +31.62   31 |  Vanderbilt
   7  Motiejus Krivas           =  +5.18      240  |   +3.07   17 |   +2.11   50 |  +23.28  166 |  Arizona
   8  Tomislav Ivisic           =  +4.87      167  |   +3.73    3 |   +1.14  358 |  +38.23    4 |  Illinois
   9  Donovan Dent              =  +4.87      292  |   +1.78  178 |   +3.09    6 |  +25.16  124 |  LSU
  10  Amari Allen               =  +4.87      205  |   +2.63   42 |   +2.24   31 |  +24.06  145 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Pryce Sandfort            =  +4.74      211  |   +3.63    5 |   +1.11  383 |  +29.41   60 |  Nebraska
  12  Simon Majok               =  +4.70      118  |   +1.48  308 |   +3.23    4 |  +34.23   14 |  Nevada
  13  Jermaine O'Neal Jr.       =  +4.70      142  |   +2.64   40 |   +2.06   58 |  +36.08    8 |  SMU
  14  Sebastian Williams-Adams  =  +4.58      172  |   +2.73   34 |   +1.85  100 |  +34.58   12 |  Vanderbilt
  15  Quentin Coleman           =  +4.57      184  |   +4.01    2 |   +0.56  867 |  +32.02   28 |  Illinois
  16  Zavier Zens               =  +4.48      177  |   +2.68   37 |   +1.80  115 |  +34.45   13 |  Illinois
  17  Austin Goosby             =  +4.47      190  |   +1.59  254 |   +2.88    9 |  +33.72   18 |  Texas
  18  Urban Klavzar             =  +4.41      182  |   +2.68   38 |   +1.73  130 |  +23.68  156 |  Florida
  19  Alijah Arenas             =  +4.39      257  |   +2.65   39 |   +1.74  129 |  +23.30  165 |  Southern California
  20  Jaylen Petty              =  +4.36      188  |   +2.39   58 |   +1.98   72 |  +29.66   54 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Cayden Boozer             =  +4.29      141  |   +2.16   84 |   +2.13   46 |  +30.05   46 |  Duke
  22  Michael Ruzic             =  +4.22      199  |   +2.09   96 |   +2.13   44 |  +30.27   44 |  LSU
  23  Sam Lewis                 =  +4.21      226  |   +2.30   70 |   +1.91   90 |  +27.05   94 |  Virginia
  24  Brady Koehler             =  +4.18      234  |   +3.56    6 |   +0.61  805 |  +21.03  236 |  Notre Dame
  25  Dedan Thomas Jr.          =  +4.16      189  |   +2.81   25 |   +1.34  250 |  +22.97  178 |  Houston
  26  Rodney Rice               =  +4.15      267  |   +1.88  147 |   +2.27   30 |  +22.94  179 |  Southern California
  27  Tyran Stokes              =  +4.15      156  |   +1.83  164 |   +2.31   27 |  +27.33   88 |  Kansas
  28  Eric Dailey Jr.           =  +4.05      194  |   +2.09   97 |   +1.96   77 |  +29.62   58 |  UCLA
  29  Ivan Kharchenkov          =  +4.03      282  |   +2.75   29 |   +1.28  282 |  +18.04  343 |  Arizona
  30  Asim Djulovic             =  +4.03      194  |   +3.08   16 |   +0.95  498 |  +20.46  253 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Joe Philon III            =  +4.02      149  |   +2.31   69 |   +1.71  135 |  +34.69   11 |  UCLA
  32  Jaeden Mustaf             =  +4.01      192  |   +1.71  200 |   +2.30   28 |  +26.69   98 |  Indiana
  33  Somto Cyril               =  +3.96      168  |   +0.86  688 |   +3.10    5 |  +32.84   23 |  Miami (FL)
  34  Dallin Hall               =  +3.95      226  |   +3.40    7 |   +0.55  875 |  +30.00   47 |  Utah St.
  35  Luka Bogavac              =  +3.94      106  |   +2.80   28 |   +1.14  363 |  +33.42   20 |  Oklahoma St.
  36  Thomas Haugh              =  +3.93      251  |   +3.18   10 |   +0.74  660 |  +16.06  423 |  Florida
  37  Kael Combs                =  +3.92      107  |   +1.90  140 |   +2.02   67 |  +33.60   19 |  Iowa
  38  Jeremy Dent-Smith         =  +3.90      176  |   +3.16   11 |   +0.74  662 |  +24.08  144 |  Saint Mary's (CA)
  39  Abdi Bashir Jr.           =  +3.90      206  |   +2.44   55 |   +1.46  197 |  +28.21   74 |  LSU
  40  Ace Glass III             =  +3.89      169  |   +2.04  104 |   +1.86   99 |  +33.00   22 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jalen Shelley             =  +3.88      178  |   +2.85   24 |   +1.04  436 |  +24.81  129 |  Texas A&M
  42  Tounde Yessoufou          =  +3.87      170  |   +1.77  184 |   +2.10   53 |  +29.10   64 |  St. John's (NY)
  43  Brandon Williams          =  +3.83      141  |   +2.17   83 |   +1.66  146 |  +36.75    7 |  UCLA
  44  Tre Singleton             =  +3.81      175  |   +1.19  439 |   +2.62   14 |  +20.78  245 |  Iowa St.
  45  Cruz Davis                =  +3.81      241  |   +0.42 1123 |   +3.39    2 |  +23.74  153 |  Texas Tech
  46  Peter Bandelj             =  +3.76      178  |   +0.97  608 |   +2.79   10 |  +21.09  233 |  Nevada
  47  Jacob Cofie               =  +3.76      186  |   +1.37  354 |   +2.39   23 |  +26.14  105 |  Southern California
  48  Dylan Mingo               =  +3.74      168  |   +2.22   79 |   +1.52  179 |  +26.03  107 |  Baylor
  49  Chance Mallory            =  +3.71      223  |   +2.81   27 |   +0.90  532 |  +25.47  118 |  Virginia
  50  Chandler Bing             =  +3.69      178  |   +2.43   56 |   +1.25  296 |  +30.75   39 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Baye Ndongo               =  +3.67      235  |   +2.04  103 |   +1.63  153 |  +20.76  246 |  Pittsburgh
  52  Juke Harris               =  +3.66      178  |   +0.75  787 |   +2.91    7 |  +24.34  138 |  Tennessee
  53  Xavion Staton             =  +3.63      190  |   +2.69   36 |   +0.95  504 |  +26.55  100 |  Oregon St.
  54  Ben Henshall              =  +3.62      169  |   +1.74  193 |   +1.88   94 |  +26.17  104 |  Ole Miss
  55  Evan Ipsaro               =  +3.62      144  |   +1.85  156 |   +1.77  123 |  +21.81  209 |  Miami (OH)
  56  Braden Huff               =  +3.62      177  |   +2.32   67 |   +1.30  275 |  +19.82  278 |  Gonzaga
  57  Wes Enis                  =  +3.61      211  |   +2.45   53 |   +1.16  342 |  +18.83  315 |  Creighton
  58  Gavin Walsh               =  +3.60      169  |   +2.36   61 |   +1.24  299 |  +18.10  341 |  UNCW
  59  Ethan Brown               =  +3.60      196  |   +2.87   22 |   +0.73  673 |  +30.86   35 |  Illinois
  60  Damon Wilkinson           =  +3.59      135  |   +1.89  145 |   +1.70  137 |  +31.68   30 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Layden Blocker            =  +3.59      180  |   +0.69  841 |   +2.90    8 |  +21.70  213 |  DePaul
  62  Adonis Ratliff            =  +3.58      165  |   +1.94  127 |   +1.64  150 |  +30.37   43 |  Southern California
  63  Isaiah Johnson            =  +3.57      185  |   +2.49   52 |   +1.08  405 |  +29.03   66 |  Texas
  64  Adam Clark                =  +3.57      215  |   +1.50  299 |   +2.06   57 |  +22.68  186 |  Ole Miss
  65  Vincent Iwuchukwu         =  +3.56      172  |   +3.10   14 |   +0.46  980 |  +23.18  173 |  Georgetown
  66  Dra Gibbs-Lawhorn         =  +3.56      184  |   +1.20  438 |   +2.36   24 |  +26.27  102 |  Texas Tech
  67  Darren Harris             =  +3.53      199  |   +3.00   20 |   +0.53  903 |  +24.17  140 |  Indiana
  68  David Iweze               =  +3.51       78  |   +1.39  349 |   +2.12   47 |  +38.63    3 |  Cincinnati
  69  Caleb Gaskins             =  +3.50      184  |   +1.47  312 |   +2.03   64 |  +31.92   29 |  Miami (FL)
  70  Kingston Tosi             =  +3.48      183  |   +2.00  112 |   +1.49  189 |  +29.62   57 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Collin Chandler           =  +3.47      240  |   +3.10   15 |   +0.37 1076 |  +18.25  335 |  BYU
  72  Robert Wright III         =  +3.46      123  |   +3.13   13 |   +0.33 1123 |  +29.72   52 |  BYU
  73  Antwone Woolfolk          =  +3.46      138  |   +1.32  374 |   +2.14   42 |  +21.46  223 |  Miami (OH)
  74  Jonathan Powell           =  +3.44      291  |   +1.57  264 |   +1.87   98 |  +17.84  353 |  Pittsburgh
  75  Brayden Shorter           =  +3.43      178  |   +1.33  369 |   +2.10   54 |  +27.11   92 |  Murray St.
  76  Jake Hall                 =  +3.42      182  |   +2.00  110 |   +1.42  221 |  +20.58  250 |  New Mexico
  77  Mercy Miller              =  +3.42      159  |   +2.85   23 |   +0.57  851 |  +22.82  182 |  Houston
  78  Coen Carr                 =  +3.39      141  |   +1.81  172 |   +1.59  166 |  +23.16  174 |  Michigan St.
  79  Braylon Mullins           =  +3.37      158  |   +2.32   66 |   +1.05  423 |  +18.90  309 |  UConn
  80  Mason Falslev             =  +3.37      225  |   +2.81   26 |   +0.56  872 |  +28.24   73 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Chase McCarty             =  +3.36      137  |   +1.41  334 |   +1.94   80 |  +24.19  139 |  Houston
  82  Brent Bland               =  +3.35      126  |   +1.73  197 |   +1.62  159 |  +32.52   24 |  Miami (FL)
  83  Damarion Dennis           =  +3.34      149  |   +1.05  538 |   +2.29   29 |  +28.78   68 |  Texas Tech
  84  Ryder Frost               =  +3.32       95  |   +1.41  337 |   +1.91   88 |  +33.77   17 |  George Washington
  85  David Punch               =  +3.32      186  |   +2.11   94 |   +1.21  320 |  +29.22   62 |  Texas
  86  Caleb Holt                =  +3.31      254  |   +2.31   68 |   +1.00  468 |  +17.62  362 |  Arizona
  87  Xaivian Lee               =  +3.30      141  |   +1.12  483 |   +2.18   34 |  +23.52  161 |  Gonzaga
  88  J.P. Estrella             =  +3.30      199  |   +3.19    8 |   +0.11 1436 |   +9.71  819 |  Michigan
  89  Cooper Koch               =  +3.24      140  |   +1.88  146 |   +1.36  242 |  +26.77   97 |  Iowa
  90  Jaylen Crocker-Johnson    =  +3.23      182  |   +2.74   30 |   +0.48  956 |  +25.68  113 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Anthony Robinson II       =  +3.22      160  |   +1.26  405 |   +1.96   75 |  +27.42   85 |  Florida St.
  92  John Mobley Jr.           =  +3.21      218  |   +1.84  159 |   +1.37  239 |  +14.47  511 |  Ohio St.
  93  Jalil Bethea              =  +3.20      160  |   +1.52  286 |   +1.68  144 |  +22.72  185 |  Pittsburgh
  94  Vangelis Zougris          =  +3.20      192  |   +3.19    9 |   +0.01 1554 |  +21.84  207 |  Saint Mary's (CA)
  95  Cale Jacobsen             =  +3.16      180  |   +0.84  702 |   +2.33   26 |  +25.01  126 |  Nebraska
  96  Davi Remagen              =  +3.16      177  |   +1.95  121 |   +1.21  319 |  +11.96  674 |  UT Martin
  97  Michael Gray Jr.          =  +3.16      119  |   +0.80  736 |   +2.36   25 |  +21.18  228 |  Wichita St.
  98  Shelton Henderson         =  +3.15      226  |   +0.48 1065 |   +2.67   12 |  +25.66  114 |  Miami (FL)
  99  Amari Evans               =  +3.15      149  |   +2.35   63 |   +0.80  619 |  +32.03   26 |  Texas
 100  Mo Dioubate               =  +3.14      199  |   +1.04  552 |   +2.10   51 |  +24.45  134 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Mantas Juzenas            =  +3.13      245  |   +2.62   43 |   +0.51  922 |  +19.09  300 |  Saint Mary's (CA)
 102  Kyan Evans                =  +3.13      209  |   +1.30  384 |   +1.83  106 |  +23.01  177 |  Minnesota
 103  Ben Hammond               =  +3.12      189  |   +1.72  199 |   +1.40  227 |  +21.45  224 |  Virginia Tech
 104  Alex Condon               =  +3.12      224  |   +1.80  176 |   +1.32  264 |  +15.39  452 |  Florida
 105  Kimani Hamilton           =  +3.12      177  |   +1.90  141 |   +1.22  314 |  +17.51  365 |  Mississippi St.
 106  Tae Simmons               =  +3.11      152  |   +2.02  109 |   +1.09  403 |  +22.03  198 |  San Diego St.
 107  Patrick Ngongba           =  +3.11      189  |   +1.40  345 |   +1.71  136 |  +19.65  283 |  Duke
 108  Benjamin Bill             =  +3.10      216  |   +1.97  117 |   +1.13  369 |  +18.50  323 |  St. Bonaventure
 109  Taylen Kinney             =  +3.10      181  |   +1.88  148 |   +1.23  307 |  +21.50  222 |  Kansas
 110  Trey Kaufman-Renn         =  +3.10      180  |   +0.97  614 |   +2.13   43 |  +20.37  258 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Chauncey Wiggins          =  +3.08       68  |   +1.91  139 |   +1.17  338 |  +31.59   32 |  Gonzaga
 112  Hampton Sanders           =  +3.08      128  |   +1.59  260 |   +1.49  188 |  +24.40  137 |  Columbia
 113  Preston Edmead            =  +3.07      212  |   +2.50   51 |   +0.57  845 |  +20.86  240 |  NC State
 114  Armelo Boone              =  +3.06      145  |   +0.65  872 |   +2.41   20 |  +15.97  430 |  Western Ky.
 115  Jeremy Fears Jr.          =  +3.06      205  |   +1.64  235 |   +1.42  220 |  +18.19  337 |  Michigan St.
 116  Jacob Walker              =  +3.05      173  |   +2.74   31 |   +0.31 1162 |  +20.17  266 |  Oklahoma St.
 117  DJ Hall                   =  +3.04      178  |   +2.36   62 |   +0.69  727 |  +24.46  133 |  Texas St.
 118  Jeremiah Wilkinson        =  +3.04      156  |   +0.89  666 |   +2.15   40 |  +23.89  150 |  Arkansas
 119  Jesse McCulloch           =  +3.03       88  |   +1.74  196 |   +1.30  279 |  +28.40   70 |  Michigan St.
 120  Jamichael Davis           =  +3.03      139  |   +2.53   50 |   +0.50  932 |  +22.73  184 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jackson Fields            =  +3.01      181  |   +1.89  142 |   +1.12  377 |  +17.81  354 |  Georgia Tech
 122  Brandon Bass Jr.          =  +3.00      100  |   +2.15   86 |   +0.85  568 |  +34.93    9 |  Florida St.
 123  Quentin Jones             =  +3.00      222  |   +1.70  209 |   +1.31  269 |  +10.99  731 |  Saint Louis
 124  Paul Djobet               =  +3.00      182  |   +2.00  111 |   +1.00  470 |  +24.49  131 |  Texas St.
 125  Kennard Davis Jr.         =  +2.99      189  |   +1.85  155 |   +1.14  364 |  +27.33   87 |  Missouri
 126  Jason Crowe Jr            =  +2.99      219  |   +1.87  150 |   +1.12  381 |  +27.25   89 |  Missouri
 127  Kellen Pickett            =  +2.99      220  |   +2.11   93 |   +0.88  550 |  +14.93  477 |  Wright St.
 128  Berke Buyuktuncel         =  +2.99      177  |   +1.67  220 |   +1.31  267 |  +27.99   76 |  Vanderbilt
 129  Jackson McAndrew          =  +2.98      122  |   +2.27   74 |   +0.71  705 |  +25.76  111 |  Creighton
 130  Dante Allen               =  +2.98      202  |   +1.38  351 |   +1.60  165 |  +25.16  125 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Taj DeGourville           =  +2.96      118  |   +0.82  721 |   +2.15   38 |  +30.83   36 |  Nebraska
 132  Josh Hubbard              =  +2.96      229  |   +1.70  206 |   +1.26  295 |  +13.82  551 |  Mississippi St.
 133  Lucas Morillo             =  +2.95       75  |   +1.67  221 |   +1.28  283 |  +44.98    1 |  Illinois
 134  Hayden Tibbits            =  +2.95      237  |   +2.10   95 |   +0.85  572 |  +10.44  772 |  St. Thomas (MN)
 135  Matas Vokietaitis         =  +2.94      173  |   +1.51  295 |   +1.43  210 |  +29.64   56 |  Texas
 136  Trevin Jirak              =  +2.94      102  |   +2.58   47 |   +0.35 1101 |  +30.80   37 |  Iowa
 137  Stefan Vaaks              =  +2.91      172  |   +1.54  278 |   +1.37  237 |  +30.08   45 |  Illinois
 138  Blake Barkley             =  +2.91      129  |   +1.89  144 |   +1.02  456 |  +25.29  122 |  Grand Canyon
 139  Gavin Hightower           =  +2.90      177  |   -0.61 2276 |   +3.51    1 |  +16.54  406 |  Providence
 140  Brian Carter Jr.          =  +2.90      168  |   +1.12  486 |   +1.78  120 |  +13.41  581 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Koree Cotton              =  +2.90      169  |   +1.08  512 |   +1.81  110 |  +21.15  229 |  DePaul
 142  Johann Grünloh            =  +2.89      245  |   +1.12  479 |   +1.76  125 |  +21.98  200 |  Virginia
 143  Alvaro Folgueiras         =  +2.89      161  |   +1.55  272 |   +1.34  254 |  +16.04  425 |  Louisville
 144  Jason Rivera-Torres       =  +2.88      147  |   +1.20  435 |   +1.68  141 |  +19.08  301 |  High Point
 145  Josh Clark                =  +2.87       94  |   +1.52  285 |   +1.35  248 |  +29.66   55 |  Marquette
 146  BJ Davis                  =  +2.86      196  |   +0.65  874 |   +2.21   32 |  +16.99  389 |  Creighton
 147  Elijah Williams           =  +2.86      140  |   +1.84  163 |   +1.03  449 |  +26.13  106 |  Baylor
 148  Jordan Scott              =  +2.86      155  |   +1.35  360 |   +1.51  182 |  +17.99  349 |  Michigan St.
 149  Daniel Freitag            =  +2.86      212  |   +2.29   71 |   +0.57  856 |  +22.29  190 |  Oregon St.
 150  Joseph Tugler             =  +2.86      143  |   +1.43  330 |   +1.43  211 |  +20.01  270 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Will Hornseth             =  +2.86      183  |   +2.73   32 |   +0.12 1414 |  +29.89   49 |  Utah St.
 152  Karson Templin            =  +2.85      157  |   +1.70  207 |   +1.15  352 |  +29.08   65 |  Utah St.
 153  Trey Parker               =  +2.83      136  |   +0.68  843 |   +2.15   39 |  +17.18  376 |  Seton Hall
 154  Jamichael Stillwell       =  +2.82      135  |   +0.70  834 |   +2.12   48 |  +24.47  132 |  Texas Tech
 155  Isaac Williams            =  +2.81      167  |   +1.00  575 |   +1.81  112 |  +23.27  167 |  Baylor
 156  Myles Colvin              =  +2.81      144  |   +1.84  162 |   +0.97  486 |  +20.78  244 |  Cincinnati
 157  Rihards Vavers            =  +2.80      184  |   +2.56   49 |   +0.25 1242 |  +12.40  640 |  Memphis
 158  Austin Rapp               =  +2.80      145  |   +1.48  309 |   +1.32  263 |  +21.70  212 |  Wisconsin
 159  Andrija Grbovic           =  +2.80      105  |   +1.52  288 |   +1.28  286 |  +26.21  103 |  Oklahoma St.
 160  Santiago Trouet           =  +2.79      148  |   +1.10  494 |   +1.69  138 |  +25.43  119 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Christian Bliss           =  +2.79      156  |   +1.21  427 |   +1.57  168 |  +18.28  334 |  Stanford
 162  Solomon Callaghan         =  +2.79      211  |   +2.63   41 |   +0.15 1366 |  +27.85   77 |  Utah St.
 163  Isaiah Denis              =  +2.78       90  |   +1.17  453 |   +1.61  164 |  +28.95   67 |  North Carolina
 164  Jacobe Coleman            =  +2.78      187  |   +0.87  679 |   +1.91   87 |   +2.69 1304 |  Sam Houston
 165  Lachlan Crate             =  +2.78      137  |   +1.24  412 |   +1.54  173 |  +26.60   99 |  Murray St.
 166  Chase Foster              =  +2.78      218  |   +2.03  107 |   +0.75  657 |  +18.62  319 |  Pittsburgh
 167  Malik Presley             =  +2.76       77  |   +1.67  223 |   +1.10  401 |  +33.26   21 |  George Mason
 168  Braeden Smith             =  +2.76      234  |   +2.61   46 |   +0.15 1368 |  +17.81  356 |  Notre Dame
 169  Victor Payne              =  +2.74       79  |   +1.93  131 |   +0.82  597 |  +18.96  304 |  Central Conn. St.
 170  Na'jai Hines              =  +2.74      127  |   +2.03  108 |   +0.72  700 |  +20.30  262 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Ade Popoola               =  +2.73      187  |   +1.67  224 |   +1.07  415 |  +18.23  336 |  DePaul
 172  Martin Somerville         =  +2.73      123  |   +1.62  245 |   +1.12  378 |  +20.53  251 |  West Virginia
 173  Rowan Brumbaugh           =  +2.73      143  |   +1.11  491 |   +1.62  160 |  +19.55  284 |  SMU
 174  Anthony Felesi            =  +2.72      184  |   +0.77  766 |   +1.95   79 |  +18.41  332 |  Oklahoma St.
 175  Ryan Prather Jr.          =  +2.71      183  |   +0.70  832 |   +2.01   70 |  +17.05  383 |  Iowa St.
 176  Sonny Wilson              =  +2.71      250  |   +1.95  122 |   +0.76  641 |  +13.38  583 |  South Fla.
 177  Caden Hinker              =  +2.71      105  |   +2.20   80 |   +0.50  929 |  +23.65  157 |  Lamar University
 178  Amani Hansberry           =  +2.69      185  |   +2.94   21 |   -0.25 1900 |  +19.82  279 |  Virginia Tech
 179  Markus Burton             =  +2.68      181  |   +2.38   59 |   +0.30 1177 |  +22.16  193 |  Indiana
 180  Dorian Finister           =  +2.67      161  |   +0.82  717 |   +1.85  101 |  +14.10  532 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Delrecco Gillespie        =  +2.66      160  |   +1.94  129 |   +0.72  695 |  +18.42  329 |  Houston
 182  Juslin Bodo Bodo          =  +2.65      107  |   +2.23   78 |   +0.42 1014 |  +29.39   61 |  Baylor
 183  Marcus Spears Jr.         =  +2.65      156  |   +1.43  324 |   +1.22  313 |  +28.33   71 |  Texas
 184  JJ Mandaquit              =  +2.65      250  |   +1.35  363 |   +1.30  274 |  +15.05  471 |  Arizona
 185  Jayden Ross               =  +2.65      180  |   +1.33  372 |   +1.31  268 |  +15.09  469 |  UConn
 186  Mason Bendinger           =  +2.64      104  |   +2.05  101 |   +0.60  818 |  +19.93  272 |  Western Mich.
 187  Joshua Dent               =  +2.64      239  |   +2.73   33 |   -0.09 1670 |  +17.80  358 |  Saint Mary's (CA)
 188  ZZ Clark                  =  +2.64      133  |   +1.60  251 |   +1.04  438 |  +14.99  474 |  William & Mary
 189  Sadiq White Jr.           =  +2.63      178  |   +1.13  476 |   +1.50  186 |  +15.51  449 |  Syracuse
 190  Kevair Kennedy            =  +2.62      219  |   +1.80  174 |   +0.82  590 |  +16.66  401 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Trent Pierce              =  +2.62      183  |   +1.59  256 |   +1.03  451 |  +26.89   96 |  Missouri
 192  Leroy Blyden Jr.          =  +2.60      204  |   +1.19  442 |   +1.41  223 |  +17.31  369 |  Kansas
 193  Ian Platteeuw             =  +2.60      167  |   +0.50 1047 |   +2.10   52 |  +20.44  254 |  Davidson
 194  RJ Smith                  =  +2.59       86  |   +0.96  617 |   +1.64  152 |  +27.69   81 |  UC Santa Barbara
 195  Zymicah Wilkins           =  +2.59       90  |   +1.94  124 |   +0.65  772 |  +31.42   33 |  NC State
 196  Braedan Lue               =  +2.58      124  |   +1.07  520 |   +1.51  181 |  +24.15  142 |  Tennessee
 197  Kashie Natt               =  +2.58      175  |   +1.80  175 |   +0.78  626 |  +17.79  359 |  Oklahoma St.
 198  Azavier Robinson          =  +2.58      127  |   +2.61   44 |   -0.03 1602 |  +29.45   59 |  UCLA
 199  Baba Oladotun             =  +2.57      108  |   +0.76  777 |   +1.82  109 |  +21.51  220 |  Maryland
 200  Adrian Myers              =  +2.57      154  |   +0.77  765 |   +1.80  114 |  +14.78  488 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  John Blackwell            =  +2.57      201  |   +0.85  692 |   +1.71  133 |  +16.65  402 |  Duke
 202  Caden Wilkins             =  +2.57      132  |   +1.84  160 |   +0.73  686 |  +14.34  517 |  St. Thomas (MN)
 203  Garrett Sundra            =  +2.56      157  |   +1.41  335 |   +1.15  347 |  +15.17  464 |  James Madison
 204  Christian Hammond         =  +2.56      181  |   +1.91  136 |   +0.65  768 |  +20.38  257 |  NC State
 205  Mading Kuany              =  +2.55       69  |   +1.20  437 |   +1.36  243 |  +29.95   48 |  Georgia
 206  Kalek House               =  +2.55      142  |   +0.53 1014 |   +2.02   68 |  +19.15  298 |  Xavier
 207  Colin Porter              =  +2.55       77  |   +1.51  293 |   +1.03  440 |  +27.38   86 |  Marquette
 208  Mason Williams            =  +2.54      160  |   +1.43  327 |   +1.11  387 |  +16.85  396 |  Seattle U
 209  Jalen Stokes              =  +2.54      178  |   +0.77  759 |   +1.77  122 |  +13.96  539 |  UC Davis
 210  Jackson Keith             =  +2.54      148  |   +1.26  403 |   +1.27  288 |  +21.57  218 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Armoni Zeigler            =  +2.53      217  |   +1.16  459 |   +1.37  238 |  +19.38  287 |  Boston College
 212  Terry Copeland Jr.        =  +2.51      107  |   +0.59  936 |   +1.91   86 |  +22.49  187 |  Seton Hall
 213  Isaia Howard              =  +2.50      110  |   +1.30  385 |   +1.20  325 |  +24.43  136 |  Iowa
 214  Brogan Madson             =  +2.50      102  |   +2.13   88 |   +0.37 1081 |  +18.43  328 |  St. Thomas (MN)
 215  Styles Phipps             =  +2.49      198  |   +0.93  633 |   +1.56  170 |  +14.91  479 |  Nevada
 216  Aidan Mahaney             =  +2.49      100  |   +2.33   64 |   +0.16 1361 |  +23.87  151 |  UC Santa Barbara
 217  Latrell Allmond           =  +2.49      101  |   +1.28  395 |   +1.21  317 |  +27.70   79 |  Oklahoma St.
 218  Bobby Durkin              =  +2.49      186  |   +1.65  226 |   +0.84  578 |  +22.11  195 |  Minnesota
 219  Miles Sadler              =  +2.49      169  |   +1.32  376 |   +1.17  339 |  +15.24  460 |  West Virginia
 220  Bryson Tiller             =  +2.48      190  |   +1.04  553 |   +1.45  205 |  +25.88  108 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Josiah Lake II            =  +2.48      236  |   +1.46  318 |   +1.01  461 |  +20.27  263 |  Oregon St.
 222  Arness Lawson             =  +2.47      147  |   +1.87  154 |   +0.61  811 |  +13.46  577 |  Duquesne
 223  Rubén Prey                =  +2.47      188  |   +1.82  169 |   +0.65  762 |  +21.77  210 |  St. John's (NY)
 224  Dez White                 =  +2.47      114  |   +1.53  283 |   +0.94  506 |  +13.33  588 |  Temple
 225  Adrien Stevens            =  +2.47      186  |   +1.14  465 |   +1.33  261 |  +14.53  506 |  Marquette
 226  Ethan Roberts             =  +2.46      206  |   +1.52  287 |   +0.94  505 |  +18.05  342 |  Notre Dame
 227  Samet Yigitoglu           =  +2.46      141  |   +1.98  116 |   +0.49  947 |  +24.72  130 |  Indiana
 228  Mihailo Petrovic          =  +2.46      125  |   +0.65  875 |   +1.81  111 |  +13.82  550 |  Seton Hall
 229  Dovydas Butka             =  +2.46      175  |   +0.99  590 |   +1.47  192 |  +13.72  560 |  Boise St.
 230  Tre White                 =  +2.46      196  |   +1.35  362 |   +1.11  385 |  +17.43  366 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Roman Siulepa             =  +2.45      128  |   +0.53 1020 |   +1.93   84 |  +25.31  121 |  Ole Miss
 232  Daniel Culberson          =  +2.45       61  |   +1.31  382 |   +1.14  361 |  +23.72  154 |  CSUN
 233  Trent Lincoln             =  +2.45      100  |   +0.69  839 |   +1.76  126 |  +27.47   84 |  TCU
 234  Uzziah Buntyn             =  +2.44       91  |   +1.63  240 |   +0.81  599 |  +13.26  591 |  NIU
 235  Jackson Shelstad          =  +2.44      192  |   +1.18  447 |   +1.26  294 |  +12.75  617 |  Louisville
 236  Nikos Chitikoudis         =  +2.44      115  |   +0.03 1559 |   +2.41   21 |  +22.38  189 |  Xavier
 237  Isaac Garrett             =  +2.44      169  |   +1.36  356 |   +1.08  411 |  +17.52  364 |  High Point
 238  Keitenn Bristow           =  +2.43      126  |   +1.14  468 |   +1.30  278 |  +21.63  216 |  Alabama
 239  Rylan Griffen             =  +2.43      161  |   +0.49 1050 |   +1.94   82 |  +18.14  339 |  Texas A&M
 240  Jayden Reid               =  +2.43      196  |   +2.03  105 |   +0.39 1050 |  +10.68  753 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jasper Johnson            =  +2.42      127  |   +0.51 1027 |   +1.91   89 |  +16.04  424 |  Oregon
 242  Nolan Adekunle            =  +2.42      187  |   +1.83  167 |   +0.59  824 |  +24.12  143 |  Virginia
 243  Elias Rapieque            =  +2.41      114  |   -0.18 1790 |   +2.59   16 |  +13.92  542 |  Loyola Chicago
 244  Royce Parham              =  +2.41      195  |   +0.73  803 |   +1.68  140 |  +14.14  529 |  Marquette
 245  Elijah Perryman           =  +2.40      100  |   +1.48  304 |   +0.92  522 |  +23.49  162 |  Cincinnati
 246  Sananda Fru               =  +2.40      155  |   -0.33 1954 |   +2.73   11 |  +18.67  318 |  Marquette
 247  Marcus Scurry             =  +2.40      113  |   +1.35  366 |   +1.05  424 |  +16.11  420 |  SFA
 248  Jarin Stevenson           =  +2.38      150  |   +0.60  931 |   +1.78  118 |  +17.93  350 |  North Carolina
 249  Keanu Dawes               =  +2.38      138  |   +1.37  352 |   +1.01  464 |  +20.47  252 |  Kansas
 250  Jacolb Fredson-Cole       =  +2.38      203  |   +1.55  273 |   +0.83  582 |   +9.17  857 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Josiah Moseley            =  +2.38      106  |   -0.10 1705 |   +2.48   19 |  +30.42   42 |  Texas Tech
 252  Benjamin Ahmed            =  +2.37       81  |   +1.62  242 |   +0.75  651 |  +31.14   34 |  Oklahoma St.
 253  Christian Collins         =  +2.37       64  |   +1.54  275 |   +0.83  588 |  +37.79    5 |  Southern California
 254  Derek Dixon               =  +2.37      274  |   +1.62  241 |   +0.74  664 |  +14.01  537 |  Arizona
 255  Garwey Dual               =  +2.36      137  |   +1.77  181 |   +0.59  826 |  +13.86  547 |  Syracuse
 256  Kory Mincy                =  +2.33      199  |   +1.09  504 |   +1.25  298 |  +17.26  372 |  South Carolina
 257  Warren Keel               =  +2.33      117  |   +1.00  578 |   +1.33  257 |   +4.75 1138 |  Radford
 258  Owen Foxwell              =  +2.33      203  |   +1.14  467 |   +1.19  329 |  +15.71  444 |  Wisconsin
 259  Robert Fields             =  +2.33      156  |   +1.15  460 |   +1.18  333 |  +23.56  160 |  Texas St.
 260  Maxim Klitschko           =  +2.33       99  |   +0.78  753 |   +1.55  172 |  +18.56  320 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kayden Mingo              =  +2.32      186  |   +0.87  680 |   +1.45  201 |  +18.01  347 |  Baylor
 262  Juan Fernández            =  +2.30      167  |   +1.40  344 |   +0.90  534 |  +18.46  327 |  South Carolina
 263  Kur Teng                  =  +2.30      105  |   +1.68  211 |   +0.62  802 |  +24.95  128 |  Michigan St.
 264  Silas Demary Jr.          =  +2.30      182  |   +1.27  400 |   +1.03  441 |  +12.70  619 |  UConn
 265  Reed Bailey               =  +2.29       84  |   +0.27 1282 |   +2.03   65 |  +29.89   50 |  St. John's (NY)
 266  Dior Johnson              =  +2.29      242  |   +1.82  168 |   +0.47  967 |   +6.75  991 |  UCF
 267  Gerard O'Keefe            =  +2.29      167  |   +0.90  660 |   +1.39  229 |  +17.02  385 |  Columbia
 268  Mark Mitchell             =  +2.29      141  |   +2.09   98 |   +0.20 1304 |  +29.18   63 |  Missouri
 269  Tyler Tejada              =  +2.28      163  |   +1.21  430 |   +1.07  413 |  +17.14  378 |  Cincinnati
 270  Damarius Owens            =  +2.28      100  |   +0.66  868 |   +1.62  158 |  +23.22  170 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Carter Bjerke             =  +2.27      194  |   +2.12   89 |   +0.15 1371 |  +10.91  736 |  St. Thomas (MN)
 272  Arafan Diane              =  +2.27       78  |   +0.89  663 |   +1.38  234 |  +30.78   38 |  Houston
 273  Rodney Brown Jr.          =  +2.26      114  |   +1.00  585 |   +1.26  293 |  +15.83  437 |  Seton Hall
 274  Nordin Kapic              =  +2.26      196  |   +1.10  495 |   +1.16  344 |   +3.74 1219 |  Campbell
 275  Amadou Seini              =  +2.26       93  |   +0.88  673 |   +1.37  235 |  +22.73  183 |  West Virginia
 276  Jace Whiting              =  +2.26      155  |   +1.47  313 |   +0.79  623 |  +18.14  340 |  UTEP
 277  Kaden Gumbs               =  +2.25      151  |   +1.30  383 |   +0.95  499 |  +23.82  152 |  Texas St.
 278  Ty Owens                  =  +2.25      150  |   +1.99  113 |   +0.27 1223 |  +12.44  634 |  Tennessee Tech
 279  JJ Andrews                =  +2.25      141  |   +1.40  340 |   +0.85  571 |  +18.55  321 |  Arkansas
 280  Jakai Newton              =  +2.24      150  |   +0.63  904 |   +1.61  161 |  +11.26  715 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Tristan Reed              =  +2.24      114  |   +1.65  227 |   +0.58  829 |  +17.26  371 |  Mississippi St.
 282  Oziyah Sellers            =  +2.24      236  |   +0.89  672 |   +1.35  247 |  +14.54  503 |  SMU
 283  Dame Sarr                 =  +2.22      180  |   +0.86  690 |   +1.36  240 |  +17.35  367 |  Duke
 284  Darin Smith, Jr.          =  +2.22      133  |   +2.44   54 |   -0.22 1872 |  +19.72  282 |  Rutgers
 285  MJ Collins                =  +2.22      185  |   +0.88  674 |   +1.34  255 |  +16.00  429 |  Cincinnati
 286  Austin Herro              =  +2.20      117  |   +1.68  215 |   +0.52  910 |  +11.54  699 |  St. Thomas (MN)
 287  Narcisse Ngoy             =  +2.20      105  |   +0.17 1404 |   +2.03   63 |  +19.84  277 |  Auburn
 288  Brett Decker Jr.          =  +2.20      172  |   +1.46  316 |   +0.74  670 |  +21.93  203 |  Baylor
 289  Marcus Millender          =  +2.20      211  |   +2.20   81 |   -0.00 1565 |  +14.01  536 |  Georgia
 290  Tyler Boston              =  +2.20      205  |   +0.22 1352 |   +1.97   73 |  +14.23  524 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Tru Washington            =  +2.19      205  |   +0.16 1420 |   +2.03   62 |  +15.38  453 |  Xavier
 292  Isaiah West               =  +2.19      129  |   +0.47 1076 |   +1.73  131 |  +12.08  667 |  Belmont
 293  Ilias Kamardine           =  +2.19      199  |   -0.46 2095 |   +2.65   13 |  +19.48  285 |  Ole Miss
 294  Donovan Atwell            =  +2.19      174  |   +0.10 1489 |   +2.08   56 |  +19.32  291 |  Texas Tech
 295  Latrell Davis             =  +2.19      203  |   +1.77  182 |   +0.42 1011 |  +14.24  523 |  San Diego St.
 296  Luke Almodovar            =  +2.18      146  |   +1.78  180 |   +0.40 1046 |  +12.37  646 |  Memphis
 297  KJ Younger                =  +2.18      102  |   +0.91  651 |   +1.27  290 |  +27.17   91 |  Texas St.
 298  Jaxon Prunty              =  +2.18      108  |   +1.46  317 |   +0.71  701 |   +8.67  891 |  Western Caro.
 299  Tylik Weeks               =  +2.18      182  |   +1.71  201 |   +0.46  973 |  +10.59  764 |  Memphis
 300  Connor Igoe               =  +2.17      173  |   +0.03 1560 |   +2.14   41 |  +16.26  416 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Darius Bivins             =  +2.17      175  |   +2.05  100 |   +0.12 1416 |  +19.32  293 |  Saint Mary's (CA)
 302  Connor May                =  +2.17       96  |   +0.83  709 |   +1.33  256 |  +11.66  690 |  Yale
 303  Jared Turner              =  +2.16      142  |   +1.65  228 |   +0.51  921 |  +13.92  543 |  Old Dominion
 304  Lateef Patrick Jr         =  +2.16      194  |   +1.98  114 |   +0.18 1329 |  +12.16  664 |  Fordham
 305  Emmanuel Manyuon          =  +2.16      199  |   +0.10 1499 |   +2.06   59 |   +9.24  847 |  Marshall
 306  Tyler Betsey              =  +2.16      226  |   +2.06   99 |   +0.10 1440 |  +14.67  494 |  BYU
 307  Jordy Barnes              =  +2.16      165  |   +1.39  346 |   +0.76  640 |   +9.33  838 |  Utah Valley
 308  Andrew Phillips           =  +2.16      102  |   +1.94  126 |   +0.22 1279 |  +23.22  171 |  George Washington
 309  Thomas Dowd               =  +2.16      180  |   +0.55  997 |   +1.61  163 |  +13.34  586 |  Auburn
 310  Chance Gladden            =  +2.15      191  |   +3.05   18 |   -0.90 2584 |  +14.34  518 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Ernest Shelton            =  +2.15      176  |   +1.41  338 |   +0.75  654 |  +20.40  256 |  Boston College
 312  Malique Ewin              =  +2.15      136  |   +1.79  177 |   +0.36 1091 |  +13.73  559 |  Oregon
 313  Jordan Pope               =  +2.15      189  |   +1.59  255 |   +0.56  871 |  +18.42  330 |  Texas A&M
 314  Dillan Shaw               =  +2.15      240  |   +1.64  239 |   +0.51  924 |  +14.13  530 |  Arizona St.
 315  Dimp Pernell              =  +2.15      162  |   +1.02  569 |   +1.13  371 |  +23.15  175 |  Texas St.
 316  Nikola Kusturica          =  +2.14      202  |   +1.00  589 |   +1.15  353 |  +21.91  204 |  UCLA
 317  Maper Maker               =  +2.14       69  |   +2.19   82 |   -0.04 1616 |  +30.62   41 |  Arkansas
 318  Jordan Burks              =  +2.14      159  |   +1.71  202 |   +0.43 1004 |  +17.24  374 |  Oklahoma St.
 319  Kobe McDowell-White       =  +2.14      201  |   +1.52  290 |   +0.62  801 |   +6.31 1020 |  Chattanooga
 320  Jason Schofield           =  +2.14      157  |   +1.68  214 |   +0.46  982 |  +12.26  657 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Javan Buchanan            =  +2.13      116  |   +0.91  643 |   +1.22  315 |  +18.02  346 |  West Virginia
 322  Matthew Willenborg        =  +2.13      114  |   +1.56  268 |   +0.56  860 |   +7.89  930 |  Cal St. Fullerton
 323  Paul McNeil, Jr.          =  +2.13      218  |   +0.98  600 |   +1.15  356 |  +17.29  370 |  NC State
 324  George Kimble III         =  +2.12      127  |   +1.04  556 |   +1.09  404 |  +16.53  407 |  Auburn
 325  Kash Polk                 =  +2.12      116  |   +1.12  480 |   +1.00  472 |   +8.86  877 |  Jacksonville St.
 326  Seydou Traore             =  +2.11      118  |   +1.08  506 |   +1.02  452 |  +16.86  395 |  West Virginia
 327  Domen Petrovic            =  +2.10       73  |   +0.30 1238 |   +1.81  113 |  +25.66  115 |  Florida
 328  Nasir Meyer               =  +2.10      173  |   +1.06  528 |   +1.04  432 |  +13.67  563 |  Wyoming
 329  K.J. Windham              =  +2.09      169  |   +1.94  128 |   +0.16 1363 |  +12.86  609 |  James Madison
 330  Shon Abaev                =  +2.09      190  |   +1.26  401 |   +0.82  593 |  +22.04  197 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Kanon Catchings           =  +2.08      184  |   +1.12  484 |   +0.96  491 |  +13.79  554 |  Georgia
 332  Sharron Young             =  +2.08      164  |   +0.98  601 |   +1.10  393 |   +9.49  827 |  Western Ky.
 333  Churchill Abass           =  +2.08       85  |   +1.84  161 |   +0.24 1252 |  +14.61  498 |  UCF
 334  Ben Kopetzki              =  +2.07      211  |   +0.75  782 |   +1.32  265 |   +6.02 1046 |  App State
 335  Chase Thompson            =  +2.07      211  |   +1.35  365 |   +0.72  691 |  +10.28  786 |  Clemson
 336  Mark Morano               =  +2.07      121  |   +0.39 1145 |   +1.68  145 |  +22.89  181 |  Syracuse
 337  Keyshawn Hall             =  +2.07      212  |   +1.65  225 |   +0.41 1027 |  +20.22  265 |  St. John's (NY)
 338  Emmanuel Kanga            =  +2.06      153  |   +0.54 1004 |   +1.52  178 |  +19.94  271 |  George Mason
 339  Christian Gurdak          =  +2.06      171  |   +1.91  137 |   +0.15 1372 |  +15.95  431 |  Rutgers
 340  Peyton Law                =  +2.06      160  |   +0.66  869 |   +1.40  226 |   +9.50  826 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Zak Smrekar               =  +2.06      218  |   +1.31  381 |   +0.75  650 |  +17.81  357 |  Boston College
 342  Mike Nwoko                =  +2.05      167  |   +0.94  628 |   +1.11  384 |  +17.25  373 |  Xavier
 343  Efrem Johnson             =  +2.05      104  |   +2.24   77 |   -0.20 1824 |  +22.14  194 |  Virginia Tech
 344  Mike McNair, Jr.          =  +2.04      157  |   +1.67  217 |   +0.37 1075 |  +13.34  587 |  Maryland
 345  Jonah Hinton              =  +2.04      200  |   +1.35  361 |   +0.69  725 |  +18.96  306 |  Rhode Island
 346  Reid Cason                =  +2.04      108  |   +0.66  862 |   +1.38  233 |  +21.51  221 |  UTEP
 347  Fredrick King             =  +2.04       68  |   +1.98  115 |   +0.06 1496 |  +25.47  117 |  Creighton
 348  Tamin Lipsey              =  +2.03      184  |   -0.47 2119 |   +2.50   17 |  +14.88  482 |  Iowa St.
 349  Acaden Lewis              =  +2.03      265  |   +0.47 1073 |   +1.56  171 |  +21.99  199 |  Miami (FL)
 350  Braden Hausen             =  +2.03      186  |   +0.40 1142 |   +1.63  155 |  +14.21  525 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  DJ Thomas                 =  +2.03      177  |   +0.21 1365 |   +1.82  107 |  +17.20  375 |  TCU
 352  Nojus Indrusaitis         =  +2.03      181  |   +1.38  350 |   +0.64  777 |  +13.66  565 |  California
 353  Joe Sterling              =  +2.03      104  |   +1.71  203 |   +0.32 1155 |  +29.88   51 |  Texas
 354  Peyton McCollum           =  +2.02       87  |   +1.22  425 |   +0.81  605 |  +27.83   78 |  Iowa
 355  Jahmere Tripp             =  +2.02      180  |   +1.82  170 |   +0.20 1298 |  +19.32  292 |  Rhode Island
 356  Brigham Rogers            =  +2.02      192  |   -0.14 1739 |   +2.15   36 |  +20.85  242 |  Murray St.
 357  Jalen Reece               =  +2.02      108  |   +0.58  960 |   +1.44  207 |  +23.39  163 |  Texas A&M
 358  Amarion Dickerson         =  +2.02      125  |   +1.60  252 |   +0.42 1012 |  +19.86  276 |  Grand Canyon
 359  Gavin Ward                =  +2.02      151  |   +0.61  925 |   +1.41  224 |  +11.50  703 |  William & Mary
 360  Pavle Nikolic             =  +2.01       85  |   +0.25 1313 |   +1.76  124 |  +24.05  146 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Niccolo Moretti           =  +2.01      137  |   +1.34  367 |   +0.66  752 |  +15.84  434 |  Lamar University
 362  Drew Fielder              =  +2.00      144  |   +2.25   76 |   -0.24 1898 |  +17.78  360 |  Alabama
 363  Mason Ritter              =  +2.00      148  |   +0.67  854 |   +1.33  258 |  +17.86  352 |  Columbia
 364  Antwane Daniels           =  +2.00       99  |   -0.15 1754 |   +2.15   37 |  +14.28  521 |  Kennesaw St.
 365  Divine Ugochukwu          =  +2.00      170  |   +0.34 1195 |   +1.66  148 |  +24.01  147 |  LSU
 366  Abass Bodija              =  +2.00      172  |   +0.59  944 |   +1.41  222 |  +11.14  721 |  Fordham
 367  Patton Pinkins            =  +2.00      175  |   +0.54 1003 |   +1.45  200 |  +21.96  201 |  Ole Miss
 368  Mekhi Wallace             =  +2.00       74  |   +1.06  525 |   +0.93  517 |   +5.29 1095 |  A&M-Corpus Christi
 369  Brandon Benjamin          =  +1.99      134  |   +0.34 1198 |   +1.65  149 |  +23.23  169 |  Boston College
 370  DeWayne Brown II          =  +1.99      181  |   -0.10 1698 |   +2.09   55 |  +16.98  390 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Isaac Carr                =  +1.99      175  |   +1.13  477 |   +0.86  559 |  +15.81  440 |  Wake Forest
 372  Patrick Wessler           =  +1.99      161  |   +1.75  191 |   +0.24 1259 |  +12.86  607 |  UNCW
 373  Blake Harper              =  +1.97      221  |   +1.23  413 |   +0.74  669 |   +7.88  931 |  VCU
 374  Xzayvier Brown            =  +1.97      182  |   +1.23  419 |   +0.74  663 |  +12.39  644 |  Oklahoma
 375  Eemeli Yalaho             =  +1.97      116  |   +1.92  135 |   +0.05 1502 |  +21.66  215 |  NC State
 376  Jacob Lanier              =  +1.96      100  |   +1.08  507 |   +0.88  547 |  +27.69   80 |  Nebraska
 377  Jasen Green               =  +1.96      124  |   +1.68  213 |   +0.28 1208 |  +14.97  475 |  Creighton
 378  Ben Roseborough           =  +1.96      183  |   +1.76  188 |   +0.20 1299 |  +10.66  755 |  Towson
 379  Jalen Haynes              =  +1.96      200  |   +1.23  418 |   +0.73  679 |   +6.71  993 |  Southern Ill.
 380  Kameron Taylor            =  +1.96      199  |   +1.59  258 |   +0.37 1079 |  +21.12  231 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jax Kerr                  =  +1.96      102  |   +1.54  277 |   +0.42 1018 |  +15.94  432 |  Saint Louis
 382  Ian Jackson               =  +1.95      186  |   +1.61  249 |   +0.35 1106 |  +19.88  274 |  St. John's (NY)
 383  Isak Homelius             =  +1.95      116  |   +1.85  157 |   +0.10 1441 |   +1.21 1419 |  Eastern Wash.
 384  Jevon Porter              =  +1.95      194  |   +2.04  102 |   -0.10 1686 |  +12.05  669 |  LMU (CA)
 385  François Wibaut           =  +1.94      130  |   +0.93  635 |   +1.01  463 |  +17.03  384 |  Penn St.
 386  Braden East               =  +1.94       73  |   +1.33  373 |   +0.61  804 |  +26.98   95 |  Houston
 387  Isiah Harwell             =  +1.94      170  |   +1.65  233 |   +0.29 1191 |  +14.38  515 |  Gonzaga
 388  Promis N'Landu            =  +1.94      104  |   +0.81  725 |   +1.13  372 |  +23.36  164 |  George Washington
 389  Corey Hadnot II           =  +1.93       92  |   +0.18 1401 |   +1.76  127 |  +24.44  135 |  Houston
 390  Kellen Thames             =  +1.93      156  |   +0.83  710 |   +1.10  390 |  +10.97  733 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Brock Harding             =  +1.93      251  |   +1.52  291 |   +0.41 1028 |  +12.28  655 |  TCU
 392  Tim Ibukunoluwa           =  +1.92      250  |   +1.44  323 |   +0.48  954 |   +6.25 1026 |  Siena
 393  Kolby King                =  +1.92      124  |   +1.06  530 |   +0.86  563 |  +15.51  448 |  Auburn
 394  Will Heimbrodt            =  +1.92      205  |   +0.53 1012 |   +1.39  230 |  +13.26  590 |  Seattle U
 395  Kendall Campbell          =  +1.92       81  |   +0.71  811 |   +1.20  324 |  +13.36  585 |  ETSU
 396  Josh Scovens              =  +1.91      221  |   +0.89  668 |   +1.02  455 |  +15.16  465 |  Davidson
 397  William Berg              =  +1.91      168  |   +1.51  294 |   +0.40 1042 |  +13.81  552 |  Wichita St.
 398  Zach Philipkoski          =  +1.91      215  |   +1.53  282 |   +0.39 1056 |  +15.78  442 |  St. Bonaventure
 399  Kamrin Oriol              =  +1.91      113  |   +1.47  314 |   +0.44  993 |  +14.42  513 |  Akron
 400  Josh Reed                 =  +1.91      200  |   +1.19  441 |   +0.72  697 |  +13.17  594 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Jason Jakstys             =  +1.91       68  |   +1.48  307 |   +0.43 1005 |  +37.68    6 |  Illinois
 402  Martin Kheil              =  +1.91       97  |   +0.26 1287 |   +1.64  151 |  +14.28  522 |  Iona
 403  Cord Stansberry           =  +1.90       58  |   +1.02  566 |   +0.88  546 |  +34.77   10 |  Missouri
 404  Blue Cain                 =  +1.90      211  |   +1.58  262 |   +0.32 1146 |  +13.44  579 |  Georgia
 405  KJ Lewis                  =  +1.90      175  |   +1.37  353 |   +0.53  900 |  +21.53  219 |  Southern California
 406  Trey Green                =  +1.90      220  |   +1.75  192 |   +0.15 1373 |   +7.80  937 |  Saint Louis
 407  Roko Prkačin              =  +1.90      187  |   +1.24  411 |   +0.66  757 |  +13.59  570 |  Penn St.
 408  Sam Brown                 =  +1.89      199  |   +0.45 1090 |   +1.44  206 |  +16.08  422 |  Davidson
 409  Aziz Olajuwon             =  +1.89      190  |   +1.14  469 |   +0.75  649 |  +10.39  779 |  Stanford
 410  Isaiah Elohim             =  +1.88      138  |   +1.69  210 |   +0.19 1311 |  +19.87  275 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Zayden High               =  +1.88      172  |   +0.89  667 |   +0.99  481 |  +16.21  418 |  South Fla.
 412  Kaden House               =  +1.87      162  |   +1.22  422 |   +0.65  764 |  +11.09  726 |  Maryland
 413  Obinna Ekezie Jr.         =  +1.87       86  |   +1.59  259 |   +0.28 1206 |  +20.23  264 |  Louisville
 414  Augustinas Kiudulas       =  +1.87      126  |   -0.32 1941 |   +2.18   33 |  +13.65  566 |  Western Mich.
 415  Joey Chammaa              =  +1.86      237  |   +1.11  492 |   +0.76  644 |   +9.17  856 |  San Jose St.
 416  Jaland Lowe               =  +1.86      244  |   +1.52  289 |   +0.34 1110 |  +14.51  507 |  Georgetown
 417  Dylan Grant               =  +1.86      109  |   -0.27 1900 |   +2.13   45 |  +14.19  526 |  Charlotte
 418  Braeden Shrewsberry       =  +1.86      250  |   +2.29   72 |   -0.44 2135 |  +14.54  505 |  Notre Dame
 419  Enel St. Bernard          =  +1.85      174  |   +0.95  623 |   +0.90  528 |   +0.51 1480 |  Sam Houston
 420  Viljami Vartiainen        =  +1.85       59  |   +1.61  248 |   +0.25 1245 |  +29.69   53 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Billy Richmond III        =  +1.85      213  |   +1.02  567 |   +0.83  585 |  +12.86  608 |  Arkansas
 422  Noah Barnett              =  +1.84      147  |   +1.73  198 |   +0.12 1423 |   +9.92  804 |  Vermont
 423  Izan Almansa              =  +1.83      123  |   +0.71  812 |   +1.12  380 |  +13.88  546 |  Gonzaga
 424  Chadlyn Traylor           =  +1.83      169  |   +1.25  408 |   +0.58  830 |  +15.76  443 |  Wright St.
 425  Tom Koppens               =  +1.83      158  |   +1.31  380 |   +0.52  914 |   +8.72  887 |  CSU Bakersfield
 426  Mackenzie Mgbako          =  +1.82      193  |   +0.69  838 |   +1.13  370 |  +17.81  355 |  Texas A&M
 427  Grayson Grove             =  +1.82      146  |   +1.64  238 |   +0.18 1327 |  +21.74  211 |  Minnesota
 428  Jordan Butler             =  +1.82       81  |   +0.69  842 |   +1.13  367 |  +18.72  317 |  Furman
 429  Ilija Milijasevic         =  +1.82      182  |   +0.82  720 |   +1.00  471 |  +12.79  615 |  Wright St.
 430  D.J. Wagner               =  +1.81      189  |   +1.25  406 |   +0.56  862 |   +9.67  821 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Tate Sage                 =  +1.81       94  |   +0.96  616 |   +0.85  570 |  +25.26  123 |  Iowa
 432  Jakub Nečas               =  +1.81      175  |   +1.43  329 |   +0.38 1059 |  +18.47  326 |  South Carolina
 433  Denzel Aberdeen           =  +1.81      213  |   +1.93  133 |   -0.12 1707 |  +12.20  663 |  Florida
 434  Khoi Thurmon              =  +1.81       96  |   +0.38 1159 |   +1.43  215 |  +15.83  436 |  Old Dominion
 435  Trent Perry               =  +1.81      188  |   -0.21 1832 |   +2.02   66 |  +23.12  176 |  UCLA
 436  Brooks Bahr               =  +1.80      123  |   +1.04  550 |   +0.76  643 |  +17.90  351 |  BYU
 437  Dylan Darling             =  +1.79      183  |   -0.14 1742 |   +1.93   83 |  +17.02  386 |  Grand Canyon
 438  Trevan Leonhardt          =  +1.79      133  |   +2.12   91 |   -0.33 2005 |  +25.00  127 |  Nebraska
 439  Kristian Payne            =  +1.79       68  |   +0.81  733 |   +0.98  482 |  +16.43  409 |  CSU Bakersfield
 440  Baraka Okojie             =  +1.79      201  |   +0.28 1266 |   +1.51  184 |  +16.75  399 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Uriyah Rojas              =  +1.78      132  |   +1.67  219 |   +0.11 1438 |  +13.66  564 |  Wyoming
 442  Cavin Holden              =  +1.78      170  |   +1.40  342 |   +0.38 1069 |   +2.49 1322 |  Montana St.
 443  Layne Taylor              =  +1.77      232  |   +0.90  661 |   +0.88  548 |   +6.06 1042 |  Arkansas St.
 444  Christian Jeffrey         =  +1.77      150  |   -0.26 1896 |   +2.04   61 |  +11.23  718 |  Loyola Chicago
 445  Logan Carey               =  +1.77      107  |   +0.74  794 |   +1.03  442 |  +14.65  496 |  Saint Joseph's
 446  Braeden Carrington        =  +1.77      190  |   +0.87  678 |   +0.90  533 |  +14.69  493 |  Wisconsin
 447  Gicarri Harris            =  +1.76      177  |   +1.33  371 |   +0.43 1007 |  +12.15  665 |  Purdue
 448  Christian Brown           =  +1.76       59  |   +0.65  873 |   +1.11  389 |  +33.89   15 |  Ole Miss
 449  Jordan Frison             =  +1.76      151  |   +1.47  315 |   +0.29 1188 |  +13.68  562 |  Wichita St.
 450  Joaquim Boumtje Boumtje   =  +1.76      176  |   +0.26 1292 |   +1.50  187 |  +14.31  519 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Benjamin Schuch           =  +1.76       70  |   +1.36  358 |   +0.40 1043 |  +28.13   75 |  New Mexico
 452  Ryan Jackson, Jr.         =  +1.75       80  |   +0.81  726 |   +0.94  513 |  +21.40  225 |  UTEP
 453  Gallagher Placide         =  +1.74      137  |   +0.75  783 |   +0.99  475 |  +18.90  311 |  Wake Forest
 454  Kaspar Sepp               =  +1.74      140  |   +1.29  388 |   +0.45  986 |   +8.31  906 |  Cornell
 455  Ousmane Ndiaye            =  +1.74      116  |   +1.65  232 |   +0.09 1452 |  +13.37  584 |  Kentucky
 456  Nick Janowski             =  +1.74      206  |   +0.32 1228 |   +1.42  217 |  +15.12  468 |  Davidson
 457  Preston Squire            =  +1.74      146  |   +1.07  517 |   +0.66  753 |  +13.08  598 |  Bowling Green
 458  Lincoln Williams          =  +1.73       97  |   +1.59  257 |   +0.14 1382 |  +27.25   90 |  Illinois
 459  Jackson Holt              =  +1.73       70  |   +0.28 1264 |   +1.45  202 |  +10.85  740 |  Eastern Ky.
 460  Luigi Suigo               =  +1.73      148  |   +1.03  558 |   +0.70  714 |  +15.56  446 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jaydon Young              =  +1.73       88  |   +0.39 1153 |   +1.35  249 |  +23.64  158 |  North Carolina
 462  Cooper Bowser             =  +1.72      177  |   -0.15 1758 |   +1.87   95 |  +14.88  481 |  Arkansas
 463  Shane Kirker              =  +1.72      134  |   +1.52  284 |   +0.20 1307 |   +0.43 1488 |  Mercyhurst
 464  Flory Bidunga             =  +1.72      165  |   +1.64  237 |   +0.08 1470 |  +10.44  774 |  Louisville
 465  Leonardo Marangon         =  +1.72      123  |   +0.81  724 |   +0.90  527 |  +12.81  614 |  Providence
 466  Dylan Benner              =  +1.71      118  |   +0.51 1034 |   +1.20  323 |   +4.81 1129 |  Army West Point
 467  Michael Cooper            =  +1.70      157  |   +0.62  914 |   +1.08  406 |  +12.23  660 |  California
 468  Legend Smiley             =  +1.70      217  |   +2.12   92 |   -0.42 2106 |  +18.89  312 |  Oregon St.
 469  Riley Allenspach          =  +1.70       89  |   +1.65  229 |   +0.04 1513 |  +21.05  234 |  Cincinnati
 470  Marcus Kell               =  +1.69      141  |   +1.01  571 |   +0.68  731 |  +13.50  576 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Drew Cooper               =  +1.69       72  |   +0.89  664 |   +0.80  613 |  +10.66  756 |  Southeast Mo. St.
 472  PJ Haggerty               =  +1.69      220  |   +0.08 1513 |   +1.61  162 |  +14.90  480 |  Texas A&M
 473  Chris Howell              =  +1.69      139  |   +0.79  744 |   +0.90  537 |  +15.18  463 |  New Mexico
 474  Aaron McGee               =  +1.69      162  |   +1.23  417 |   +0.46  977 |  +11.58  696 |  Arkansas St.
 475  Matas Deniusas            =  +1.69      162  |   +1.20  433 |   +0.49  944 |  +19.25  295 |  Rhode Island
 476  Kenny Noland              =  +1.69       67  |   +0.51 1029 |   +1.17  336 |  +16.78  398 |  Michigan
 477  Bryce Lindsay             =  +1.68      168  |   +1.13  475 |   +0.56  870 |  +17.68  361 |  Indiana
 478  Jack Stanton              =  +1.68      110  |   +0.74  793 |   +0.94  508 |  +10.88  738 |  Princeton
 479  Fred Payne                =  +1.68      156  |   +2.57   48 |   -0.89 2579 |  +10.69  751 |  Oregon
 480  Arden Conyers             =  +1.68       94  |   +0.34 1199 |   +1.34  251 |  +14.80  486 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  C.J. Cox                  =  +1.67      222  |   +1.95  120 |   -0.28 1946 |  +10.40  778 |  Purdue
 482  Khaden Bennett            =  +1.67      175  |   +1.18  448 |   +0.49  948 |  +12.46  630 |  Wyoming
 483  Eric Dibami               =  +1.67       75  |   +1.50  301 |   +0.18 1336 |  +21.86  206 |  UC Santa Barbara
 484  Ben Defty                 =  +1.67      112  |   +0.70  825 |   +0.97  490 |  +20.88  238 |  Arizona St.
 485  Khadim Mboup              =  +1.67      140  |   +0.36 1175 |   +1.31  270 |  +16.36  414 |  BYU
 486  David Douglas Jr.         =  +1.67      194  |   +2.28   73 |   -0.61 2332 |   +3.47 1248 |  NIU
 487  Stas Sivka                =  +1.67      110  |   +0.68  852 |   +0.99  479 |  +13.19  592 |  William & Mary
 488  Anthony Ponga             =  +1.67      114  |   +1.51  297 |   +0.16 1358 |   +3.71 1222 |  Cal St. Fullerton
 489  Tyshawn Archie            =  +1.66       89  |   +0.93  631 |   +0.73  680 |  +27.61   82 |  Texas A&M
 490  Dusty Stromer             =  +1.66      193  |   +1.09  499 |   +0.57  857 |  +11.86  682 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Halvine Dzellat           =  +1.66      170  |   +0.91  646 |   +0.75  653 |  +13.94  541 |  Seattle U
 492  Enzo Shahrvin             =  +1.66       58  |   +1.33  370 |   +0.32 1142 |  +23.71  155 |  Purdue
 493  Gustav Winther            =  +1.66      115  |   +1.62  244 |   +0.04 1518 |   +4.38 1161 |  Evansville
 494  Jamarion Davis-Fleming    =  +1.65       79  |   -0.29 1920 |   +1.94   81 |  +19.77  280 |  Alabama
 495  Jake Wilkins              =  +1.65      134  |   +1.20  436 |   +0.45  983 |  +14.50  508 |  California
 496  Elisee Assui              =  +1.65      132  |   +0.66  871 |   +1.00  473 |  +21.95  202 |  Florida St.
 497  Grant Neal                =  +1.65      120  |   +0.55  990 |   +1.10  399 |   +2.36 1333 |  Bellarmine
 498  Parker Robinson           =  +1.65       85  |   +0.71  814 |   +0.94  511 |  +28.32   72 |  Oklahoma St.
 499  Edward Onyia              =  +1.65      111  |   +0.62  913 |   +1.03  446 |  +11.14  722 |  Marist
 500  Seth Trimble              =  +1.64      146  |   +1.53  281 |   +0.12 1424 |   +9.03  866 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Jordan Ross               =  +1.64      148  |   +1.08  510 |   +0.56  865 |  +12.78  616 |  California
 502  Corey Stephenson          =  +1.64      174  |   -0.26 1892 |   +1.90   91 |  +18.90  310 |  Ole Miss
 503  Kahmare Holmes            =  +1.64      109  |   +0.83  703 |   +0.81  607 |  +21.61  217 |  DePaul
 504  Jake Fiegen               =  +1.64      225  |   +0.29 1260 |   +1.35  244 |  +13.55  573 |  Villanova
 505  Tylen Riley               =  +1.64      141  |   +0.48 1064 |   +1.16  345 |  +14.75  489 |  Cincinnati
 506  Chris Loofe               =  +1.64      148  |   +0.74  791 |   +0.89  538 |   +9.24  845 |  Tulsa
 507  Shaun Arnold              =  +1.63      107  |   +0.46 1080 |   +1.18  335 |  +13.95  540 |  Tennessee Tech
 508  Dallas Washington         =  +1.63       63  |   +0.50 1048 |   +1.14  365 |  +11.53  700 |  UC Riverside
 509  Brayden Fagbemi           =  +1.63       96  |   +0.39 1152 |   +1.24  301 |  +16.65  403 |  UC Davis
 510  Jamier Jones              =  +1.63      145  |   +0.58  947 |   +1.04  430 |  +23.90  149 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Alex Samodurov            =  +1.63       73  |   +0.53 1018 |   +1.10  396 |  +25.59  116 |  North Carolina
 512  Tyler Bike                =  +1.63      212  |   -0.26 1890 |   +1.88   93 |   +3.97 1199 |  New Hampshire
 513  Davante Hackett           =  +1.62      108  |   +1.22  424 |   +0.40 1039 |  +16.25  417 |  Tennessee Tech
 514  Justin Ray                =  +1.62      168  |   +1.93  132 |   -0.30 1974 |  +15.00  473 |  Wake Forest
 515  Darren Buchanan Jr.       =  +1.62      172  |   +1.45  321 |   +0.17 1342 |  +14.59  499 |  Rutgers
 516  Josh Irving               =  +1.61      104  |   +0.26 1289 |   +1.35  246 |  +20.86  241 |  Texas A&M
 517  Charles Johnston          =  +1.61      165  |   +2.32   65 |   -0.71 2426 |  +12.11  666 |  Furman
 518  Lamine Niang              =  +1.61       58  |   +0.19 1389 |   +1.42  216 |  +16.01  427 |  CSUN
 519  Lefteris Liotopoulos      =  +1.61      115  |   +0.66  866 |   +0.95  500 |  +21.83  208 |  St. John's (NY)
 520  London Jemison            =  +1.60      145  |   +1.81  171 |   -0.20 1837 |  +16.87  394 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Alex Wilkins              =  +1.60      157  |   +1.42  333 |   +0.18 1323 |   +9.88  808 |  Kentucky
 522  Omari Witherspoon         =  +1.60      147  |   +0.04 1551 |   +1.56  169 |  +15.26  458 |  George Washington
 523  Bol Agu                   =  +1.60      121  |   +0.36 1173 |   +1.23  302 |   -0.02 1531 |  FDU
 524  Jalen Haralson            =  +1.59       96  |   +0.56  979 |   +1.03  439 |  +20.31  260 |  Tennessee
 525  Thierry Darlan            =  +1.59      159  |   +1.96  118 |   -0.38 2066 |   +8.11  919 |  Santa Clara
 526  Miles Byrd                =  +1.59      242  |   +0.24 1335 |   +1.35  245 |   +8.75  884 |  Providence
 527  Roman Domon               =  +1.59      242  |   +0.92  638 |   +0.66  756 |  +16.62  404 |  Murray St.
 528  Sebastian Rancik          =  +1.58      209  |   +1.68  216 |   -0.09 1679 |  +20.12  267 |  Florida St.
 529  Trevon Carter-Givens      =  +1.58       83  |   -0.21 1828 |   +1.79  117 |  +20.42  255 |  Creighton
 530  Rolyns Aligbe             =  +1.58      117  |   -0.37 1995 |   +1.95   78 |  +19.23  296 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jacob Bascom              =  +1.58       80  |   +0.06 1526 |   +1.51  180 |  +10.53  766 |  Central Mich.
 532  Joah Chappelle            =  +1.57      139  |   +1.00  580 |   +0.57  854 |   +4.64 1146 |  Tulane
 533  CJ Beaumont               =  +1.57       76  |   +0.45 1097 |   +1.12  379 |  +16.36  412 |  Kennesaw St.
 534  Renars Sondors            =  +1.56       94  |   +1.87  153 |   -0.30 1971 |  +14.56  501 |  Wyoming
 535  Gabriel Pozzato           =  +1.56      116  |   +0.94  626 |   +0.62  796 |  +20.11  268 |  Xavier
 536  Luca Vincini              =  +1.56      101  |   +0.27 1285 |   +1.30  276 |  +17.09  380 |  San Diego St.
 537  Ruben Dominguez           =  +1.56      119  |   -0.93 2583 |   +2.49   18 |  +21.04  235 |  Xavier
 538  Dominik Robinson          =  +1.56       89  |   +1.48  305 |   +0.07 1475 |  +10.04  797 |  Washington St.
 539  Seven Spurlock            =  +1.55       57  |   +1.24  409 |   +0.31 1163 |  +19.74  281 |  Oregon
 540  Yanis Bamba               =  +1.55      111  |   -0.14 1743 |   +1.69  139 |   +2.00 1360 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Shane Pendergrass         =  +1.54      107  |   +0.72  806 |   +0.82  598 |  +19.39  286 |  George Mason
 542  Drayton Jones             =  +1.54      161  |   +1.05  543 |   +0.49  942 |  +13.65  567 |  Butler
 543  Tomislav Buljan           =  +1.54      150  |   +1.21  429 |   +0.33 1134 |  +12.50  629 |  Maryland
 544  Dillon Battie             =  +1.53      144  |   +1.62  243 |   -0.08 1663 |  +11.05  727 |  Wichita St.
 545  Arminas Vilkas            =  +1.53      138  |   +1.58  263 |   -0.05 1622 |   +8.99  870 |  UT Martin
 546  Luke Skaljac              =  +1.53      117  |   +0.92  641 |   +0.61  810 |  +11.58  697 |  Miami (OH)
 547  Dylan Williamson          =  +1.52      201  |   +0.43 1112 |   +1.10  400 |  +17.15  377 |  Rhode Island
 548  Teodor Simic              =  +1.52      117  |   +0.41 1126 |   +1.11  388 |  +11.90  679 |  UT Arlington
 549  Joshua Dalton             =  +1.52      188  |   +0.24 1328 |   +1.28  284 |   +2.39 1330 |  Elon
 550  Austin Parks              =  +1.52      117  |   +0.99  594 |   +0.54  899 |  +10.35  783 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  CJ O'Hara                 =  +1.52      206  |   +0.55  995 |   +0.97  488 |  +11.33  711 |  Wright St.
 552  Darnell Lloyd IV          =  +1.52      104  |   -0.47 2111 |   +1.98   71 |  +10.92  735 |  Boston U.
 553  Jalen Cox                 =  +1.51       93  |   +0.05 1536 |   +1.46  195 |  +27.08   93 |  Southern California
 554  Elzie Harrington          =  +1.51      200  |   +0.76  768 |   +0.74  661 |  +12.44  635 |  San Diego St.
 555  Isaac Hawkins             =  +1.50      138  |   +0.80  740 |   +0.71  708 |   +7.71  941 |  Utah Valley
 556  Ishan Sharma              =  +1.50      206  |   +0.45 1089 |   +1.05  421 |   +7.59  945 |  Saint Louis
 557  Tavari Johnson            =  +1.50      162  |   +1.05  535 |   +0.45  987 |   +8.62  893 |  Col. of Charleston
 558  Paulius Murauskas         =  +1.50      248  |   +1.54  276 |   -0.04 1609 |  +12.71  618 |  Arizona St.
 559  Justin Neely              =  +1.50      133  |   +1.74  194 |   -0.24 1890 |   +7.94  926 |  Colorado
 560  Jahari Williamson         =  +1.50      150  |   +0.77  756 |   +0.72  690 |   +6.03 1045 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Ven-Allen Lubin           =  +1.49      196  |   +0.63  902 |   +0.86  560 |  +16.38  410 |  NC State
 562  James Scott               =  +1.49      190  |   +1.67  218 |   -0.18 1807 |  +12.63  623 |  Georgia
 563  Jaxon Johnson             =  +1.48       93  |   +0.36 1177 |   +1.12  376 |  +11.59  694 |  Utah
 564  Kyler Theophile           =  +1.48      155  |   +1.04  546 |   +0.44  998 |   +6.97  971 |  Kennesaw St.
 565  Landen Joseph             =  +1.48      152  |   +0.48 1060 |   +1.00  474 |  +10.52  768 |  Dayton
 566  Fedor Zugic               =  +1.47      188  |   +1.04  551 |   +0.44 1001 |   +8.59  895 |  Santa Clara
 567  Tyler Johnson             =  +1.47      146  |   +0.56  978 |   +0.91  526 |  +17.06  382 |  Virginia Tech
 568  Andrea Holden             =  +1.47      180  |   +0.32 1218 |   +1.15  354 |  +12.30  652 |  Wright St.
 569  Talis Soulhac             =  +1.47      158  |   +0.50 1043 |   +0.98  485 |  +18.96  305 |  Murray St.
 570  Moustapha Thiam           =  +1.47      143  |   +0.83  711 |   +0.64  781 |   +4.08 1185 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Michael Phillips II       =  +1.47       81  |   +0.55  999 |   +0.92  523 |  +22.90  180 |  Marquette
 572  Nolan Minessale           =  +1.46      117  |   -0.12 1723 |   +1.58  167 |  +16.75  400 |  Marquette
 573  LA Pratt                  =  +1.46      210  |   +1.09  505 |   +0.38 1068 |   +7.24  963 |  Northwestern
 574  Dominic Eason             =  +1.46      104  |   +0.89  665 |   +0.57  850 |  +15.79  441 |  Lamar University
 575  Salim London              =  +1.46      215  |   +0.71  816 |   +0.75  655 |   +6.36 1015 |  UAB
 576  Trent Egbiremolen         =  +1.46      253  |   +1.51  296 |   -0.05 1625 |   +4.85 1123 |  Siena
 577  Ilia Ermakov              =  +1.45      211  |   +1.28  397 |   +0.18 1325 |  +13.99  538 |  St. Bonaventure
 578  Brayden O'Connor          =  +1.45      211  |   -0.34 1963 |   +1.79  116 |  +15.12  467 |  George Mason
 579  Quel'Ron House            =  +1.45      111  |   +1.21  428 |   +0.24 1253 |  +21.69  214 |  Texas St.
 580  Evan Ashe                 =  +1.45       91  |   +1.04  545 |   +0.41 1033 |   +6.37 1013 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kevin Patton Jr.          =  +1.45      107  |   +1.39  348 |   +0.06 1485 |   -1.66 1671 |  Bethune-Cookman
 582  CJ Worsham                =  +1.45      105  |   +1.13  472 |   +0.32 1152 |   -0.25 1547 |  A&M-Corpus Christi
 583  Trevon Payton             =  +1.45      163  |   +0.02 1569 |   +1.43  213 |   +3.77 1216 |  Bradley
 584  Austin Swartz             =  +1.45      195  |   +0.81  723 |   +0.64  785 |  +11.92  678 |  Creighton
 585  Andrija Jelavic           =  +1.45      163  |   +0.91  648 |   +0.54  895 |  +11.09  725 |  Ohio St.
 586  A'lahn Sumler             =  +1.45      249  |   +1.10  497 |   +0.35 1103 |  +14.40  514 |  Pittsburgh
 587  Adam Olsen                =  +1.45      172  |   +0.59  939 |   +0.85  567 |  +10.74  747 |  Auburn
 588  Sam Alexis                =  +1.43      117  |   +0.37 1172 |   +1.06  417 |  +18.93  308 |  Indiana
 589  Darrion Williams          =  +1.43      164  |   +0.63  899 |   +0.80  614 |  +17.31  368 |  Texas Tech
 590  Miro Little               =  +1.43       88  |   +1.01  572 |   +0.42 1010 |  +18.94  307 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Owen Freeman              =  +1.43       95  |   +1.48  303 |   -0.06 1629 |  +14.56  502 |  Auburn
 592  Brady Dunlap              =  +1.43      116  |   +0.15 1436 |   +1.28  287 |  +15.84  435 |  Georgia
 593  Money Williams            =  +1.42      128  |   +1.56  271 |   -0.13 1723 |  +18.48  324 |  Boston College
 594  Tunde Vahlberg Fasasi     =  +1.42      156  |   +1.26  402 |   +0.16 1359 |  +15.29  456 |  New Mexico
 595  Rikus Schulte             =  +1.42      100  |   +0.88  675 |   +0.54  892 |  +15.22  461 |  Fordham
 596  Ahmad Nowell              =  +1.42      153  |   +1.17  454 |   +0.25 1240 |   +9.06  865 |  VCU
 597  T.O. Barrett              =  +1.42      117  |   -0.59 2253 |   +2.01   69 |  +20.86  239 |  Vanderbilt
 598  Zacch Wiggins             =  +1.42      189  |   +1.07  516 |   +0.35 1105 |   +9.14  858 |  Old Dominion
 599  Nikas Stuknys             =  +1.42      101  |   +1.06  534 |   +0.36 1086 |  +10.38  780 |  UT Martin
 600  Aaron McBride             =  +1.42      164  |   +0.64  889 |   +0.78  630 |  +11.18  720 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Sergej Macura             =  +1.42       73  |   +0.84  700 |   +0.58  838 |  +32.04   25 |  UCLA
 602  Kolton Mitchell           =  +1.42      155  |   +1.34  368 |   +0.08 1467 |   +8.71  888 |  Ohio
 603  Tyler Perkins             =  +1.42      216  |   -0.21 1831 |   +1.63  157 |  +12.40  641 |  Villanova
 604  Rob Lee Jr.               =  +1.41      110  |   +0.82  715 |   +0.59  825 |  +12.04  670 |  Western Mich.
 605  Quan Lax                  =  +1.41       79  |   +1.00  576 |   +0.41 1031 |   +3.73 1220 |  North Ala.
 606  Sekou Konneh              =  +1.41      120  |   +0.91  644 |   +0.50  935 |  +14.80  487 |  San Diego
 607  Aden Holloway             =  +1.40      140  |   +0.96  618 |   +0.44  991 |  +15.26  457 |  Alabama
 608  Chris Johnson             =  +1.40      179  |   +1.19  443 |   +0.21 1285 |  +18.51  322 |  Oregon St.
 609  Timoty van der Knaap      =  +1.40      121  |   -0.23 1857 |   +1.63  154 |   +4.57 1149 |  Bradley
 610  Jazz Gardner              =  +1.40      111  |   +0.12 1468 |   +1.27  289 |  +18.82  316 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Jaylon Dean-Vines         =  +1.40       74  |   +0.80  738 |   +0.60  819 |   +5.66 1072 |  McNeese
 612  Max Vanlaningham          =  +1.39       96  |   +0.17 1413 |   +1.22  308 |   +2.50 1321 |  Long Beach St.
 613  Cam Hutson                =  +1.39       98  |   +0.97  609 |   +0.42 1015 |  +12.36  647 |  Saint Louis
 614  Dominick Stewart          =  +1.39      199  |   +0.81  727 |   +0.58  840 |   +5.96 1049 |  Richmond
 615  Ted Neal                  =  +1.39      109  |   +0.24 1322 |   +1.14  360 |   +8.79  881 |  App State
 616  Ismaila Diagne            =  +1.38      151  |   +1.04  549 |   +0.34 1111 |   +8.21  911 |  San Francisco
 617  Willie Piggott Jr         =  +1.38       66  |   +0.40 1138 |   +0.98  483 |   +9.21  851 |  Troy
 618  Eric Michaels             =  +1.38      102  |   +0.69  840 |   +0.69  724 |   +6.16 1034 |  American
 619  Michael Marcus Jr.        =  +1.38       60  |   +0.68  845 |   +0.70  718 |  +25.32  120 |  George Mason
 620  Magoon Gwath              =  +1.38      112  |   +0.36 1180 |   +1.02  459 |  +18.17  338 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Chris Tadjo               =  +1.37      146  |   +0.15 1429 |   +1.22  312 |  +10.41  776 |  Santa Clara
 622  TreVaun Clark             =  +1.37       92  |   +0.33 1211 |   +1.04  433 |  +11.27  714 |  UT Arlington
 623  AJ Bates                  =  +1.37       92  |   +0.14 1446 |   +1.23  306 |  +25.71  112 |  Utah St.
 624  Nick Dorn                 =  +1.37      156  |   +0.55 1000 |   +0.82  591 |  +21.27  227 |  Miami (FL)
 625  Luke Ertel                =  +1.36      127  |   +0.82  712 |   +0.54  896 |  +13.08  597 |  Purdue
 626  Joel Foxwell              =  +1.36      236  |   +1.22  421 |   +0.14 1385 |  +12.46  631 |  Arizona St.
 627  Dominick Nelson           =  +1.36      169  |   +1.05  536 |   +0.31 1167 |   +5.84 1057 |  Utah Valley
 628  Justin Pippen             =  +1.36      189  |   +2.15   87 |   -0.79 2497 |   +9.71  818 |  Ohio St.
 629  Quante Berry              =  +1.36      118  |   +0.85  693 |   +0.51  920 |  +14.04  535 |  Lamar University
 630  Ronnie Harrison           =  +1.35      100  |   +0.77  758 |   +0.58  833 |   +7.36  953 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Corneilous Williams       =  +1.34      104  |   +2.40   57 |   -1.06 2702 |  +10.53  767 |  Memphis
 632  Vaughn Weems              =  +1.34      201  |   +0.45 1092 |   +0.89  540 |  +10.07  795 |  Nevada
 633  Brandon Fussell           =  +1.34       68  |   +0.54 1009 |   +0.80  611 |  +12.87  606 |  Samford
 634  Elyjah Freeman            =  +1.34      161  |   +0.96  620 |   +0.38 1061 |  +23.62  159 |  Texas
 635  Tanner Hayhurst           =  +1.33      132  |   +0.46 1081 |   +0.87  554 |   +9.97  799 |  Western Mich.
 636  Jakub Szumert             =  +1.33      163  |   +0.41 1131 |   +0.92  520 |  +16.94  392 |  SMU
 637  Caleb Williams            =  +1.33      167  |   +1.00  588 |   +0.34 1118 |  +15.45  450 |  Georgetown
 638  Kamari Jones              =  +1.33       97  |   +0.27 1286 |   +1.07  416 |   +2.03 1359 |  LIU
 639  Zvonimir Ivisic           =  +1.33       95  |   -0.09 1697 |   +1.43  214 |  +23.19  172 |  Illinois
 640  Nik Khamenia              =  +1.33       58  |   +0.12 1471 |   +1.21  318 |  +28.47   69 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Armandas Bancevicius      =  +1.33       98  |   +0.14 1455 |   +1.19  328 |   +9.40  834 |  UT Martin
 642  Jaylen Washington         =  +1.33      139  |   +0.47 1072 |   +0.86  566 |  +10.60  762 |  Western Mich.
 643  Cooper Schwieger          =  +1.32       93  |   +0.55  991 |   +0.77  635 |  +24.17  141 |  Florida St.
 644  Ronald Jessamy            =  +1.32       76  |   +1.28  393 |   +0.04 1514 |  +25.77  110 |  Texas St.
 645  Iyran Francis Jr.         =  +1.32      126  |   +0.81  729 |   +0.51  926 |  +12.95  603 |  Louisiana Tech
 646  Logan Imes                =  +1.31      147  |   +0.32 1224 |   +0.99  478 |  +11.58  698 |  Notre Dame
 647  Tyler Doyle               =  +1.31      243  |   +1.22  423 |   +0.09 1454 |   -4.14 1860 |  Bellarmine
 648  Lino Mark                 =  +1.31      192  |   +1.83  165 |   -0.52 2239 |  +12.46  633 |  Rutgers
 649  Mason Klabo               =  +1.30      148  |   +1.84  158 |   -0.54 2252 |   +2.12 1353 |  Illinois St.
 650  Devin Royal               =  +1.30      221  |   +0.36 1174 |   +0.94  509 |  +12.08  668 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Jalen Pitre               =  +1.30       64  |   +0.64  894 |   +0.66  749 |   +3.74 1218 |  Buffalo
 652  Emmanuel Okorafor         =  +1.30       71  |   +0.41 1134 |   +0.89  539 |  +14.13  531 |  Wichita St.
 653  Brayden Gross             =  +1.30      132  |   +1.75  190 |   -0.45 2161 |   +3.12 1262 |  NIU
 654  DeMarcus Surratt          =  +1.30      140  |   +0.56  984 |   +0.74  666 |   -0.96 1614 |  Bellarmine
 655  Ahmere Carson             =  +1.30      149  |   +0.77  757 |   +0.52  907 |   -2.96 1772 |  Green Bay
 656  CJ Brown                  =  +1.30      171  |   +0.16 1416 |   +1.14  366 |  +13.12  595 |  High Point
 657  Dai Dai Ames              =  +1.30      147  |   +0.25 1306 |   +1.04  431 |  +14.72  492 |  Tennessee
 658  Ben Waller                =  +1.29       97  |   +1.23  420 |   +0.07 1479 |   +6.29 1022 |  UC Riverside
 659  Timothy Bollin            =  +1.29      160  |   -0.02 1620 |   +1.32  266 |   +4.49 1155 |  Brown
 660  Elijah Crawford           =  +1.29      198  |   +0.48 1069 |   +0.82  595 |  +12.93  604 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Anton Bonke               =  +1.29       80  |   +0.74  792 |   +0.55  888 |  +20.30  261 |  Michigan St.
 662  Tahj Staveskie            =  +1.29      181  |   -0.14 1746 |   +1.43  212 |   +8.18  913 |  Akron
 663  Danny Carbuccia           =  +1.29      159  |   -0.55 2200 |   +1.83  104 |   +9.19  854 |  Massachusetts
 664  Jacob Bannarbie           =  +1.29      168  |   +0.55  998 |   +0.74  667 |   +9.02  867 |  Providence
 665  Mekai Johnson             =  +1.29       70  |   +0.10 1498 |   +1.19  330 |  +14.81  484 |  Saint Joseph's
 666  Curtis Givens III         =  +1.29       75  |   +0.19 1388 |   +1.10  398 |  +15.58  445 |  Ohio St.
 667  Justin Román              =  +1.28      139  |   +0.56  982 |   +0.73  687 |   +9.42  833 |  FIU
 668  Jay Tyler                 =  +1.28      137  |   +0.53 1013 |   +0.75  652 |   +9.66  822 |  Louisiana Tech
 669  Ari Fulton                =  +1.28      217  |   +0.67  858 |   +0.61  808 |  +13.57  572 |  St. Bonaventure
 670  Akir Souare               =  +1.28      106  |   +0.23 1347 |   +1.05  425 |  +19.37  288 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Luke Jack                 =  +1.27       70  |   +0.35 1184 |   +0.92  521 |   +2.98 1275 |  Lipscomb
 672  Caleb Williams            =  +1.27      127  |   +1.04  554 |   +0.24 1262 |  +11.20  719 |  Auburn
 673  M.J. Wardlow              =  +1.27       67  |   +0.81  722 |   +0.46  978 |  +17.01  387 |  Lamar University
 674  Elijah Jones              =  +1.27      145  |   +0.57  966 |   +0.69  721 |  +16.57  405 |  George Mason
 675  Jayden Harris             =  +1.27      141  |   +0.65  876 |   +0.62  803 |   +5.67 1070 |  UMass Lowell
 676  Ege Demir                 =  +1.27      108  |   +1.07  518 |   +0.19 1309 |   +9.34  837 |  Duquesne
 677  Troy Plumtree             =  +1.26       66  |   +1.57  265 |   -0.30 1969 |   +6.52 1009 |  Cal Poly
 678  Bruno Alocen              =  +1.26       92  |   +0.32 1225 |   +0.95  502 |   +9.14  860 |  Valparaiso
 679  King Grace                =  +1.26      130  |   +1.32  377 |   -0.05 1628 |  +11.40  707 |  Mississippi St.
 680  Maki Johnson              =  +1.26       91  |   +1.25  407 |   +0.01 1555 |   +8.37  902 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Hudson Greer              =  +1.26      140  |   +0.49 1054 |   +0.77  636 |  +13.11  596 |  Creighton
 682  Elijah Price              =  +1.26      210  |   +0.56  985 |   +0.70  710 |   +9.48  828 |  Nevada
 683  Yonatan Levy              =  +1.25      141  |   +0.73  801 |   +0.52  906 |   +5.58 1076 |  Chattanooga
 684  Adrian Wooley             =  +1.25      178  |   +1.77  183 |   -0.51 2224 |   +8.98  871 |  Louisville
 685  Chaz Watson               =  +1.25      151  |   +0.38 1161 |   +0.87  556 |   +7.32  957 |  Arkansas St.
 686  Eli Shetlar               =  +1.25       93  |   +0.09 1503 |   +1.16  346 |  +12.84  611 |  Drake
 687  Eric Mahaffey             =  +1.25      127  |   +0.83  708 |   +0.42 1020 |  +13.38  582 |  Cincinnati
 688  Emmanuel Innocenti        =  +1.25       73  |   +1.17  452 |   +0.07 1472 |  +12.57  626 |  Arizona St.
 689  Jahari Long               =  +1.25      174  |   +0.02 1579 |   +1.23  303 |  +10.59  763 |  Wichita St.
 690  Elijah Fisher             =  +1.25      197  |   +0.92  642 |   +0.33 1129 |   +7.53  949 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Julien Gomez              =  +1.25       94  |   +0.58  952 |   +0.66  751 |  +11.96  675 |  Western Mich.
 692  Jan Vide                  =  +1.24       64  |   +0.23 1339 |   +1.01  462 |  +25.80  109 |  Virginia
 693  Tyler Behrend             =  +1.24      113  |   +0.75  784 |   +0.49  937 |  +17.61  363 |  Grand Canyon
 694  Nolan Groves              =  +1.24      119  |   -0.72 2406 |   +1.96   76 |  +19.05  302 |  Minnesota
 695  Carl Thompson III         =  +1.24       92  |   +1.12  482 |   +0.12 1420 |   +6.45 1011 |  Purdue Fort Wayne
 696  BJ Ward                   =  +1.24      160  |   +0.56  975 |   +0.67  737 |   +1.84 1371 |  ETSU
 697  Mervedi Miteo             =  +1.24       75  |   +0.95  622 |   +0.28 1205 |  +20.67  247 |  Rutgers
 698  Jean Aranguren            =  +1.24      143  |   +0.71  815 |   +0.53  905 |  +13.51  575 |  George Washington
 699  Orlando Lovejoy           =  +1.24      176  |   +0.77  755 |   +0.46  975 |   -2.58 1750 |  Green Bay
 700  Davion Hill               =  +1.23      135  |   +1.11  488 |   +0.12 1418 |  +12.68  620 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Kayde Dotson              =  +1.23       64  |   +0.44 1109 |   +0.80  618 |   +7.69  942 |  UC San Diego
 702  Parker Gerrits            =  +1.23      141  |   +0.19 1384 |   +1.04  434 |  +11.89  681 |  Wyoming
 703  Isaiah Mbeng              =  +1.23      144  |   +0.76  772 |   +0.47  966 |   +4.33 1163 |  Elon
 704  Bradley Floyd             =  +1.23       64  |   -0.26 1891 |   +1.49  190 |   +7.76  939 |  Austin Peay
 705  Sebastian Wilkins         =  +1.23      124  |   +0.34 1194 |   +0.88  544 |  +14.54  504 |  Duke
 706  Kobi Pearson              =  +1.23       68  |   +0.86  682 |   +0.36 1090 |  +15.40  451 |  SFA
 707  Donovan Criss             =  +1.22      123  |   +0.34 1204 |   +0.89  543 |  +15.90  433 |  UTEP
 708  Sam Wright                =  +1.22      111  |   +1.07  523 |   +0.16 1364 |   -1.44 1652 |  Colgate
 709  Mekhi Mason               =  +1.22      233  |   +1.40  341 |   -0.18 1803 |   +7.91  929 |  San Jose St.
 710  Luka Toews                =  +1.22      159  |   +0.48 1059 |   +0.74  668 |  +11.29  713 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Billy White III           =  +1.22      162  |   +1.71  204 |   -0.49 2195 |  +10.96  734 |  SMU
 712  RaSheed Jones             =  +1.22      114  |   +0.54 1002 |   +0.67  736 |  +16.37  411 |  Rutgers
 713  Brewer Carruth            =  +1.22       91  |   -0.63 2298 |   +1.85  102 |   +6.61 1002 |  Southern Miss.
 714  Qayden Samuels            =  +1.22      133  |   +1.31  379 |   -0.09 1682 |  +15.22  462 |  Alabama
 715  Makaih Williams           =  +1.21      144  |   +0.52 1023 |   +0.69  723 |  +14.65  495 |  Grand Canyon
 716  Naithan George            =  +1.21      246  |   +0.29 1254 |   +0.93  519 |  +14.49  509 |  Pittsburgh
 717  Ryan Moesch               =  +1.21      194  |   +0.48 1061 |   +0.73  682 |   +9.93  802 |  Syracuse
 718  Jeremy Foumena            =  +1.21      110  |   +0.48 1066 |   +0.73  685 |   +8.56  896 |  UNLV
 719  Tayshawn Comer            =  +1.21      158  |   -0.04 1638 |   +1.25  297 |   +9.73  817 |  Washington
 720  Tristan Beckford          =  +1.20      149  |   +1.46  320 |   -0.25 1911 |  +10.76  744 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Micah Robinson            =  +1.20      251  |   +1.49  302 |   -0.28 1949 |  +10.65  757 |  TCU
 722  Jeremiah Jones            =  +1.20      107  |   +0.58  957 |   +0.62  798 |  +15.06  470 |  Lamar University
 723  Sam Hughes                =  +1.20      229  |   +1.05  537 |   +0.15 1377 |   +5.13 1110 |  Boston U.
 724  Derwin Hodge              =  +1.20       78  |   +0.79  747 |   +0.41 1034 |   +6.80  984 |  South Carolina St.
 725  Malik Reneau              =  +1.20      122  |   +0.90  657 |   +0.30 1180 |  +18.87  313 |  Miami (FL)
 726  Chris Davis Jr            =  +1.20      220  |   +1.27  399 |   -0.07 1648 |   +9.74  815 |  South Fla.
 727  RJ Johnson                =  +1.19      173  |   +0.59  940 |   +0.60  813 |   +9.97  800 |  Mississippi St.
 728  Aleks Alston              =  +1.19      142  |   +0.38 1160 |   +0.81  600 |   +7.93  927 |  UAB
 729  Bryce Heard               =  +1.19      162  |   +0.35 1187 |   +0.84  576 |  +10.90  737 |  Wichita St.
 730  Zach Bleshoy              =  +1.19      159  |   +1.42  332 |   -0.23 1883 |   +5.01 1118 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Jalen Jackson             =  +1.19      234  |   +1.26  404 |   -0.07 1649 |  +10.02  798 |  Butler
 732  Braden Frager             =  +1.19      196  |   +0.97  607 |   +0.22 1284 |  +19.20  297 |  Nebraska
 733  Davion Thompson           =  +1.19      178  |   +1.19  444 |   +0.00 1564 |  +12.57  627 |  Arkansas
 734  Isaiah Lewis              =  +1.18       90  |   +0.14 1456 |   +1.05  427 |   -0.43 1568 |  A&M-Corpus Christi
 735  Sir Issac Herron          =  +1.18       78  |   +0.63  896 |   +0.55  883 |   +8.35  903 |  Temple
 736  Tajh Ariza                =  +1.18       85  |   +0.24 1320 |   +0.94  512 |  +12.27  656 |  Oregon
 737  Ryan Zan                  =  +1.18      197  |   -0.45 2081 |   +1.63  156 |   +3.63 1234 |  New Hampshire
 738  Teagan Moore              =  +1.18      155  |   -0.11 1707 |   +1.29  281 |   +5.95 1050 |  Western Ky.
 739  Kayvaun Mulready          =  +1.18      222  |   +1.83  166 |   -0.65 2370 |  +12.82  613 |  Georgetown
 740  Riccardo Greppi           =  +1.17      124  |   -0.25 1876 |   +1.42  218 |   -0.33 1556 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Trevor Mullin             =  +1.17      249  |   +1.46  319 |   -0.29 1952 |   -1.81 1686 |  Yale
 742  Robert Miller III         =  +1.17      123  |   +0.65  883 |   +0.52  911 |  +20.90  237 |  Miami (FL)
 743  Cooper Campbell           =  +1.17      181  |   +1.28  396 |   -0.11 1696 |   +4.53 1152 |  Liberty
 744  TJ Drain                  =  +1.17       79  |   +1.01  574 |   +0.16 1354 |   +9.90  806 |  Liberty
 745  LaDricus Pittman          =  +1.17      159  |   +1.14  466 |   +0.03 1531 |   +3.84 1211 |  Drexel
 746  Ryan Burbach              =  +1.16       94  |   -0.06 1656 |   +1.22  311 |   +6.84  981 |  Cornell
 747  Terrence Hill Jr.         =  +1.16      178  |   -0.67 2344 |   +1.83  105 |  +15.01  472 |  Tennessee
 748  Will Felton               =  +1.16      117  |   +0.06 1525 |   +1.10  394 |   +6.18 1032 |  N.C. A&T
 749  Miles Rubin               =  +1.16      165  |   +0.10 1494 |   +1.06  419 |  +15.25  459 |  Tennessee
 750  Chance Westry             =  +1.16      123  |   +0.38 1164 |   +0.78  624 |  +16.31  415 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Darius Ratliff            =  +1.16      177  |   +0.98  595 |   +0.18 1332 |  +20.32  259 |  Southern California
 752  Nate Pickens              =  +1.16      137  |   +0.49 1055 |   +0.67  744 |  +14.75  491 |  BYU
 753  Noah Lewis                =  +1.16       96  |   +0.72  810 |   +0.44  996 |  +14.10  533 |  Wright St.
 754  Billy Smith               =  +1.15      142  |   +1.09  500 |   +0.06 1488 |   +6.67  998 |  IU Indy
 755  Malick Kordel             =  +1.15      100  |   +0.26 1297 |   +0.89  541 |  +20.05  269 |  Minnesota
 756  Davion Hannah             =  +1.15       95  |   +0.12 1470 |   +1.03  444 |  +20.64  248 |  South Carolina
 757  Ray Cuevas                =  +1.15      138  |   -0.74 2436 |   +1.90   92 |   +3.31 1255 |  Brown
 758  Jay Rodgers               =  +1.15       70  |   +0.45 1102 |   +0.71  707 |  +18.00  348 |  Penn St.
 759  Christopher Kirkpatrick   =  +1.15      138  |   +0.49 1053 |   +0.66  755 |   +6.58 1006 |  Princeton
 760  Aleksas Bieliauskas       =  +1.15      169  |   +0.16 1421 |   +0.99  477 |  +14.18  527 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Jaylen Harrell            =  +1.15      153  |   +1.91  138 |   -0.76 2459 |   +2.28 1338 |  Washington St.
 762  Bubu Benjamin             =  +1.15      137  |   +0.63  897 |   +0.52  913 |  +10.44  773 |  Old Dominion
 763  Jojo McIver               =  +1.15      142  |   -0.07 1669 |   +1.22  316 |   +5.72 1065 |  Colorado St.
 764  Rakim Chaney              =  +1.15      162  |   +0.67  853 |   +0.47  963 |   +5.38 1089 |  Valparaiso
 765  Jamari Phillips           =  +1.14      122  |   +0.11 1487 |   +1.04  435 |   +4.53 1151 |  Washington St.
 766  Martin Kalu               =  +1.14      111  |   +1.06  531 |   +0.09 1462 |   +8.33  904 |  Col. of Charleston
 767  Giannos Xanthopoulos      =  +1.14       78  |   -0.16 1767 |   +1.30  271 |   +6.95  972 |  New Hampshire
 768  Gavin Placide             =  +1.14      198  |   +0.41 1132 |   +0.73  674 |  +12.30  653 |  Wake Forest
 769  Michael Madueme           =  +1.14      124  |   -0.64 2309 |   +1.78  121 |  +14.61  497 |  Columbia
 770  Lase Olalere              =  +1.14      134  |   -0.25 1887 |   +1.39  228 |   +0.59 1466 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Gavin Sykes               =  +1.14      168  |   +0.09 1506 |   +1.05  426 |  +10.71  750 |  TCU
 772  Tom House                 =  +1.14      184  |   +1.00  586 |   +0.14 1387 |  +10.19  789 |  Furman
 773  David Tubek               =  +1.14      169  |   +0.76  774 |   +0.38 1067 |   -4.32 1873 |  USC Upstate
 774  Paulius Narvilas          =  +1.14      166  |   +0.47 1075 |   +0.67  742 |   +6.07 1041 |  VMI
 775  KJ LaMonte                =  +1.13      149  |   +1.03  562 |   +0.10 1445 |   -1.82 1687 |  Mercer
 776  Jelani Hamilton           =  +1.12       91  |   +1.51  292 |   -0.39 2083 |  +14.17  528 |  Fla. Atlantic
 777  Nikola Dzepina            =  +1.12      171  |   +1.03  559 |   +0.09 1461 |   +9.02  868 |  Washington
 778  Isaiah Watts              =  +1.12      167  |   +0.60  929 |   +0.52  915 |   +5.82 1059 |  UTSA
 779  Sam Orme                  =  +1.12      107  |   +0.24 1326 |   +0.88  551 |  +21.39  226 |  Nebraska
 780  Wesley Yates III          =  +1.12       67  |   +0.63  905 |   +0.49  946 |  +23.24  168 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Justin Begg               =  +1.11      171  |   +0.75  786 |   +0.36 1089 |   -2.44 1736 |  Sam Houston
 782  Parker Friedrichsen       =  +1.11       69  |   +0.31 1230 |   +0.80  617 |  +16.89  393 |  Washington
 783  Gavin Gores               =  +1.11      126  |   +0.23 1337 |   +0.87  555 |  +11.66  691 |  Wyoming
 784  Jimmie Williams           =  +1.11      136  |   +0.65  882 |   +0.45  984 |  +11.41  706 |  Ohio St.
 785  Isaiah Johnson-Arigu      =  +1.10      175  |   +2.36   60 |   -1.26 2831 |   -2.52 1746 |  UNI
 786  Michael Zanoni            =  +1.10      227  |   +0.77  764 |   +0.33 1122 |   +1.67 1385 |  Penn
 787  Isaac Davis               =  +1.09      133  |   +1.07  519 |   +0.02 1536 |   +6.10 1038 |  Utah Valley
 788  Eric Chatfield Jr         =  +1.09       77  |   +0.77  760 |   +0.32 1147 |   -0.46 1570 |  Bryant
 789  Christian Jones           =  +1.09      147  |   +0.29 1257 |   +0.80  610 |  +15.52  447 |  Murray St.
 790  Gediminas Alisas          =  +1.09      121  |   +1.06  529 |   +0.03 1530 |   +7.82  935 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Cade Norris               =  +1.09      169  |   +1.13  473 |   -0.04 1615 |   +3.78 1215 |  Samford
 792  Barrington Hargress       =  +1.09      231  |   +0.33 1205 |   +0.75  647 |   +2.60 1310 |  Colorado
 793  Garrett Johnson           =  +1.09      169  |   +1.40  339 |   -0.32 1987 |  +10.68  754 |  South Fla.
 794  Damien Mayo Jr.           =  +1.08      180  |   +1.43  326 |   -0.35 2038 |   +4.68 1142 |  Southern Ill.
 795  Aidan Cammann             =  +1.08      119  |   +0.79  746 |   +0.29 1200 |  +13.05  599 |  Stanford
 796  Terrence Brown            =  +1.08      171  |   +0.41 1133 |   +0.67  746 |  +11.95  677 |  North Carolina
 797  Derin Saran               =  +1.07      206  |   +1.87  151 |   -0.80 2500 |   +5.50 1081 |  Richmond
 798  Jemai Lake                =  +1.07      100  |   +1.06  532 |   +0.02 1549 |  +21.11  232 |  Oregon St.
 799  Langston Redfield         =  +1.07       60  |   +0.38 1166 |   +0.69  719 |   +7.87  932 |  UC Irvine
 800  Cedric Taylor III         =  +1.07      199  |   -0.02 1621 |   +1.09  402 |   +3.61 1235 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Will Garlock              =  +1.07       99  |   +0.26 1300 |   +0.81  603 |  +13.77  557 |  Wisconsin
 802  Cameron Lomax             =  +1.07       72  |   +1.05  541 |   +0.02 1537 |  +19.02  303 |  SMU
 803  Marley Zeller             =  +1.07       73  |   +0.34 1200 |   +0.73  676 |   +4.97 1120 |  Cal St. Fullerton
 804  Jack Graham               =  +1.07      176  |   +0.51 1037 |   +0.56  863 |   +4.81 1130 |  Marist
 805  Darrel Yepdo              =  +1.07      145  |   +1.28  392 |   -0.21 1851 |   +5.45 1085 |  Vermont
 806  Jimmy Oladokun Jr.        =  +1.07      170  |   -0.34 1960 |   +1.40  225 |   +4.02 1188 |  Rice
 807  Arne Osojnik              =  +1.07       75  |   -0.16 1773 |   +1.23  304 |   +2.19 1348 |  Northwestern St.
 808  Josiah Parker             =  +1.06      120  |   +1.01  573 |   +0.06 1491 |  +14.46  512 |  Georgetown
 809  Gus Yalden                =  +1.06       77  |   +0.29 1256 |   +0.78  629 |  +12.41  638 |  Vermont
 810  Colin Hardrick            =  +1.06      117  |   +0.81  730 |   +0.25 1233 |   +3.82 1213 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Dax Hall                  =  +1.06      119  |   +1.94  125 |   -0.88 2567 |  +15.82  438 |  New Mexico
 812  Gregory Dunson Jr         =  +1.06       74  |   +0.61  921 |   +0.44  990 |  +10.76  745 |  Colorado St.
 813  Luke Wilson               =  +1.06      156  |   +0.34 1191 |   +0.71  703 |  +10.24  787 |  Syracuse
 814  Taylor Bol Bowen          =  +1.05      101  |   +0.97  611 |   +0.08 1465 |  +12.40  642 |  Oregon
 815  Justin Nordin             =  +1.05       81  |   +0.22 1358 |   +0.83  581 |   -0.01 1529 |  Navy
 816  Jordan Pyke               =  +1.05      171  |   +0.80  741 |   +0.25 1237 |   +8.87  876 |  Arkansas St.
 817  Michael Mora              =  +1.05      137  |   +1.08  511 |   -0.03 1604 |  +10.48  770 |  Wyoming
 818  Jamari McDowell           =  +1.05      137  |   +0.99  592 |   +0.06 1497 |  +13.59  569 |  Wake Forest
 819  Jake Davis                =  +1.04       76  |   -0.79 2478 |   +1.84  103 |   +3.16 1260 |  Cal Poly
 820  Jaxon Kohler              =  +1.04      186  |   +1.48  306 |   -0.44 2145 |  +12.98  602 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Jonovan Wilkinson         =  +1.04      156  |   +1.56  270 |   -0.52 2228 |   +7.04  969 |  St. Thomas (MN)
 822  Jack Karasinski           =  +1.04      120  |   +1.47  310 |   -0.44 2134 |   +7.35  954 |  Northwestern
 823  Ethan Kizer               =  +1.04       88  |   +0.39 1150 |   +0.65  775 |   +8.74  886 |  South Dakota
 824  Jayson Petty              =  +1.04      138  |   +0.10 1497 |   +0.94  510 |   -0.27 1550 |  Central Mich.
 825  Karim Rtail               =  +1.04      111  |   +1.76  185 |   -0.73 2438 |   +5.04 1117 |  Campbell
 826  Elmarko Jackson           =  +1.03      213  |   +1.42  331 |   -0.39 2079 |  +13.01  601 |  Georgetown
 827  Xavier Amos               =  +1.03       91  |   +0.07 1522 |   +0.97  487 |  +11.05  728 |  Loyola Chicago
 828  Jaden Alexander           =  +1.03      180  |   +1.58  261 |   -0.55 2265 |   +5.09 1114 |  CSU Bakersfield
 829  George Natsvlishvili      =  +1.03      102  |   +0.25 1309 |   +0.78  632 |   +5.97 1048 |  Winthrop
 830  Trap Johnson              =  +1.03      186  |   -0.08 1679 |   +1.11  386 |   +4.53 1153 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Bubz Alvarez              =  +1.02       95  |   -0.44 2078 |   +1.47  193 |  +11.38  708 |  Houston Christian
 832  Rueben Chinyelu           =  +1.02      184  |   +2.26   75 |   -1.24 2820 |  +10.62  761 |  Florida
 833  Seydina N'Diaye           =  +1.02      133  |   +0.07 1517 |   +0.95  497 |   +8.06  921 |  FIU
 834  Christian Martin          =  +1.02       58  |   +0.79  748 |   +0.24 1261 |  +13.79  555 |  Massachusetts
 835  Angelo Ciaravino          =  +1.02      200  |   +0.75  779 |   +0.27 1225 |   +6.25 1027 |  Northwestern
 836  Noah Meeusen              =  +1.02      162  |   +1.08  515 |   -0.06 1630 |  +11.83  684 |  DePaul
 837  Dennis Parker, Jr.        =  +1.02      106  |   +1.53  279 |   -0.51 2222 |  +11.81  686 |  Kansas
 838  Vice Zanki                =  +1.02       77  |   +0.70  830 |   +0.32 1149 |   +4.07 1187 |  La Salle
 839  Torey Alston              =  +1.02      179  |   +1.93  130 |   -0.91 2593 |   +6.67  999 |  VCU
 840  Milan Momcilovic          =  +1.02      194  |   +1.16  457 |   -0.15 1748 |   +6.20 1031 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Karl Poom                 =  +1.01       89  |   +1.23  416 |   -0.22 1860 |   +1.96 1364 |  North Dakota St.
 842  Tyler Lundblade           =  +1.01      151  |   -0.81 2495 |   +1.82  108 |  +16.02  426 |  Tennessee
 843  Jake Wahlin               =  +1.01      173  |   +0.75  789 |   +0.26 1226 |  +12.66  621 |  BYU
 844  Justin Kirby              =  +1.01      144  |   +0.19 1385 |   +0.82  594 |  +10.64  758 |  Miami (OH)
 845  Trent Mosquera            =  +1.01      161  |   +0.68  849 |   +0.33 1128 |   +6.93  974 |  Tennessee Tech
 846  Jefferson McLamb          =  +1.01      134  |   -0.02 1619 |   +1.03  447 |   -1.50 1657 |  Charleston So.
 847  Semetri (TT) Carr         =  +1.00      119  |   +0.81  731 |   +0.20 1306 |  +12.36  648 |  California
 848  Eduardo Klafke            =  +1.00      212  |   +1.95  123 |   -0.94 2632 |  +10.74  746 |  Butler
 849  Acen Jimenez              =  +1.00       82  |   +0.60  930 |   +0.40 1045 |   +9.34  836 |  Dartmouth
 850  Akai Fleming              =  +1.00       66  |   +1.19  446 |   -0.19 1809 |  +19.88  273 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Braden Pierce             =  +1.00      104  |   -0.19 1805 |   +1.19  331 |   +9.24  846 |  Col. of Charleston
 852  Jaden Henley              =  +1.00      173  |   -0.33 1950 |   +1.32  262 |  +14.58  500 |  Grand Canyon
 853  Dorian Grosber            =  +1.00      253  |   +1.43  325 |   -0.44 2140 |   -3.79 1834 |  Northeastern
 854  Logan Duncomb             =  +1.00      187  |   +2.12   90 |   -1.13 2746 |  +14.80  485 |  Notre Dame
 855  Miles Heide               =  +1.00      102  |   +0.15 1427 |   +0.84  575 |  +16.94  391 |  Virginia Tech
 856  Tariq Francis             =  +0.99      185  |   +1.47  311 |   -0.48 2186 |  +12.40  643 |  Rutgers
 857  Ben Bradford              =  +0.99      165  |   +0.71  823 |   +0.28 1204 |   +6.53 1008 |  Col. of Charleston
 858  Dwayne Wimbley, Jr.       =  +0.99      157  |   -0.15 1757 |   +1.14  362 |   +8.24  908 |  Massachusetts
 859  Andrija Vukovic           =  +0.99       73  |   +1.23  414 |   -0.25 1903 |  +19.37  289 |  George Washington
 860  Gavin Doty                =  +0.99      188  |   +0.82  718 |   +0.17 1346 |  +12.32  650 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Hunter Harding            =  +0.98      103  |   +1.20  434 |   -0.21 1854 |   +1.55 1397 |  Elon
 862  Elliot Cadeau             =  +0.98      221  |   +0.29 1259 |   +0.70  716 |   +3.11 1264 |  Michigan
 863  Alex Dickeson             =  +0.98      195  |   +0.59  941 |   +0.39 1055 |   +4.11 1182 |  Colorado
 864  Austin Maurer             =  +0.98      173  |   -0.46 2097 |   +1.43  209 |   +7.62  943 |  Stanford
 865  Trey Pearson              =  +0.97       81  |   -0.32 1945 |   +1.30  277 |  +17.10  379 |  High Point
 866  Martin Carrere            =  +0.97       86  |   +0.43 1111 |   +0.54  893 |  +22.26  192 |  Virginia
 867  Lenny Anigbata            =  +0.97      177  |   +1.00  587 |   -0.03 1595 |   +3.26 1257 |  Chattanooga
 868  Taj Au-Duke               =  +0.97      230  |   +0.37 1169 |   +0.59  822 |  +12.34  649 |  St. Bonaventure
 869  CJ Luster                 =  +0.97      147  |   +1.27  398 |   -0.31 1978 |   +8.79  880 |  UNCW
 870  Abou Magassa              =  +0.96      111  |   +0.73  804 |   +0.24 1254 |   -1.76 1678 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Del Jones                 =  +0.96       86  |   -0.42 2049 |   +1.37  236 |  +14.84  483 |  Seton Hall
 872  Okku Federiko             =  +0.96      155  |   +0.23 1341 |   +0.72  689 |   +7.34  955 |  Northwestern
 873  Aiden Argabright          =  +0.95      201  |   +0.17 1412 |   +0.79  621 |   +5.22 1101 |  Richmond
 874  Imanuel Zorgvol           =  +0.95       67  |   +0.27 1275 |   +0.68  735 |   +5.35 1092 |  Hofstra
 875  Lazar Djokovic            =  +0.95      202  |   +0.28 1265 |   +0.67  747 |   +6.30 1021 |  VCU
 876  Matt Able                 =  +0.95      157  |   +1.15  461 |   -0.20 1833 |  +11.95  676 |  North Carolina
 877  Musa Sagnia               =  +0.95       57  |   +0.14 1440 |   +0.80  612 |  +22.39  188 |  Virginia Tech
 878  Amon Dörries              =  +0.94      178  |   +1.96  119 |   -1.02 2679 |   +5.84 1058 |  Richmond
 879  Dallas Gardner            =  +0.94      268  |   +0.28 1270 |   +0.66  754 |   +1.57 1395 |  Ga. Southern
 880  Isaiah Henry              =  +0.94      194  |   +0.97  604 |   -0.04 1608 |   -4.33 1875 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Kyran Tilley              =  +0.93      165  |   -0.09 1687 |   +1.02  454 |  +10.43  775 |  Louisiana Tech
 882  Isaiah Sutherland         =  +0.93      117  |   +1.08  513 |   -0.15 1749 |   -2.88 1768 |  Green Bay
 883  Sean Jones                =  +0.93      201  |   -0.03 1627 |   +0.96  494 |   +2.40 1329 |  Toledo
 884  Jaden Toombs              =  +0.92      205  |   +1.00  577 |   -0.08 1656 |  +12.46  632 |  SMU
 885  Jalen Vazquez             =  +0.92      141  |   +0.81  734 |   +0.12 1421 |   +6.79  985 |  Lehigh
 886  Buddy Hammer Jr.          =  +0.92      109  |   -0.04 1630 |   +0.96  495 |   +8.81  879 |  Akron
 887  Caleb Foster              =  +0.92      163  |   +0.43 1113 |   +0.49  941 |   +9.74  816 |  Duke
 888  Jalen Wilson              =  +0.92      100  |   -0.19 1801 |   +1.10  391 |   -0.75 1594 |  UNI
 889  Samis Calderon            =  +0.92      173  |   +0.12 1472 |   +0.80  616 |   +8.12  918 |  Butler
 890  Duke Brennan              =  +0.91       73  |   +0.47 1074 |   +0.45  988 |  +21.15  230 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Xavier McKinney           =  +0.91       91  |   +1.11  490 |   -0.20 1827 |   +1.65 1387 |  Cleveland St.
 892  Aiden Sherrell            =  +0.91      180  |   +1.09  501 |   -0.18 1802 |  +18.04  344 |  Indiana
 893  Kamai Samuels             =  +0.91      141  |   +1.50  300 |   -0.59 2300 |   +8.56  897 |  Tennessee Tech
 894  Ayden Evans               =  +0.91      117  |   -0.62 2288 |   +1.53  176 |   +0.57 1470 |  Maine
 895  Jake Ensminger            =  +0.90      243  |   +0.27 1273 |   +0.63  791 |   +5.59 1075 |  Santa Clara
 896  Mouhamed Sylla            =  +0.90      113  |   +0.62  916 |   +0.29 1201 |  +10.63  760 |  West Virginia
 897  Davis Fogle               =  +0.90      190  |   +0.58  953 |   +0.32 1143 |  +10.41  777 |  Gonzaga
 898  Javan Simmons             =  +0.90      174  |   +0.72  805 |   +0.18 1330 |   +4.85 1124 |  Ohio
 899  Josh Omojafo              =  +0.90      141  |   +0.92  640 |   -0.02 1578 |  +10.99  732 |  South Fla.
 900  Semaj Stampley            =  +0.90       86  |   +1.70  208 |   -0.80 2501 |  +10.13  793 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jaquay Randolph           =  +0.90      208  |   +0.56  974 |   +0.34 1115 |   -5.40 1946 |  Portland St.
 902  Andrew Ball               =  +0.90      110  |   +0.58  959 |   +0.32 1140 |   +6.25 1028 |  Richmond
 903  Luke Moore                =  +0.89      169  |   +0.25 1317 |   +0.65  774 |   -1.00 1620 |  Central Ark.
 904  Keyshuan Tillery          =  +0.89      225  |   +0.57  971 |   +0.32 1138 |   +5.30 1094 |  Charlotte
 905  Josiah Cunningham         =  +0.89      106  |   +0.15 1437 |   +0.74  658 |  +12.84  612 |  Columbia
 906  Ethan Sabec               =  +0.89       64  |   -0.13 1732 |   +1.02  458 |  +10.14  792 |  Princeton
 907  EJ Walker                 =  +0.89       99  |   +0.29 1258 |   +0.60  814 |   +8.88  874 |  Western Ky.
 908  Jaylen Lawal              =  +0.89      166  |   +0.20 1372 |   +0.69  726 |   +4.83 1127 |  Tulsa
 909  Mier Panoam               =  +0.89      220  |   +0.97  605 |   -0.08 1664 |   +4.86 1122 |  UT Arlington
 910  Tamiel Green              =  +0.89       84  |   +1.65  234 |   -0.76 2461 |   -3.21 1788 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jaxson Thompson           =  +0.89      200  |   +0.84  701 |   +0.05 1509 |   +2.97 1279 |  Rice
 912  Chandler Jackson          =  +0.88      138  |   +0.86  689 |   +0.02 1533 |   -7.54 2097 |  Milwaukee
 913  Nick Allen                =  +0.88       64  |   +0.70  824 |   +0.18 1335 |   +5.43 1086 |  Illinois St.
 914  Marcus Johnson            =  +0.88      163  |   +0.64  890 |   +0.24 1257 |  +11.72  689 |  South Carolina
 915  Reese Miller              =  +0.88      194  |   -0.27 1907 |   +1.15  350 |  +11.76  687 |  UTEP
 916  Jeremiah Jackson          =  +0.88      208  |   +1.05  539 |   -0.17 1785 |   +3.04 1267 |  Southern Ill.
 917  Adriel Nyorha             =  +0.87      212  |   +0.36 1182 |   +0.51  917 |   +6.79  986 |  Pacific
 918  Eli Herbert               =  +0.87      161  |   +1.07  521 |   -0.20 1828 |   +3.66 1227 |  Liberty
 919  Terrance Arceneaux        =  +0.87      108  |   +0.64  892 |   +0.23 1272 |  +13.62  568 |  George Washington
 920  Max Weisbrod              =  +0.86      211  |   +2.61   45 |   -1.74 3006 |   +0.64 1462 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Deron Rippey Jr.          =  +0.86       97  |   -0.59 2251 |   +1.46  198 |  +13.75  558 |  Duke
 922  Alonzo Dodd               =  +0.86      175  |   +1.16  458 |   -0.30 1964 |   -1.44 1651 |  East Texas A&M
 923  Trent Perry               =  +0.86       90  |   +1.74  195 |   -0.88 2569 |  +12.60  624 |  Kansas
 924  Chris Riddle              =  +0.86       86  |   +1.00  582 |   -0.14 1740 |   +2.22 1342 |  Toledo
 925  Panagiotis Pagonis        =  +0.86      171  |   +0.64  893 |   +0.22 1278 |   +2.05 1356 |  Drexel
 926  Max Green                 =  +0.86      146  |   +0.30 1235 |   +0.55  876 |   +6.25 1025 |  Col. of Charleston
 927  Alex Steen                =  +0.85      115  |   +0.86  685 |   -0.01 1568 |  +19.35  290 |  Florida St.
 928  Kaden Tate                =  +0.85      123  |   -0.51 2156 |   +1.36  241 |   +0.02 1520 |  North Dakota St.
 929  Ali Assran                =  +0.85       72  |   +0.02 1582 |   +0.83  580 |   +0.18 1505 |  Cal Poly
 930  Filip Petkovski           =  +0.85      154  |   +0.83  707 |   +0.02 1547 |   +4.31 1168 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Zach Clemence             =  +0.84      157  |   +1.37  355 |   -0.52 2240 |  +11.98  673 |  Texas A&M
 932  Ty'Reek Coleman           =  +0.84       81  |   +0.63  895 |   +0.21 1293 |  +22.09  196 |  Iowa
 933  Blake Nettles             =  +0.84       89  |   +0.29 1255 |   +0.55  879 |   -5.79 1983 |  Jackson St.
 934  Isaac Celiscar            =  +0.84      167  |   -0.43 2059 |   +1.27  292 |  +13.89  545 |  Baylor
 935  Collin O'Connor           =  +0.83      110  |   +0.65  880 |   +0.18 1324 |   +4.48 1157 |  Stony Brook
 936  Jameel Morris             =  +0.83      121  |   +0.30 1239 |   +0.53  901 |   -7.61 2106 |  Bethune-Cookman
 937  Vernon Collins Jr.        =  +0.82       81  |   +0.25 1310 |   +0.57  853 |   +1.48 1400 |  UNC Greensboro
 938  Denton Forsythe           =  +0.82       75  |   +0.19 1380 |   +0.63  793 |  +10.16  791 |  Tulsa
 939  Elliot Tulip              =  +0.82       67  |   +0.79  749 |   +0.03 1523 |   +5.28 1096 |  Southern Miss.
 940  Desmond Kent Jr.          =  +0.82      107  |   +0.68  848 |   +0.14 1386 |   -5.46 1953 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Emondrek Erkins-Ford      =  +0.82      102  |   +0.54 1005 |   +0.27 1216 |   +7.39  952 |  Western Ky.
 942  Caden Symons              =  +0.82      167  |   +0.23 1344 |   +0.59  828 |   -0.45 1569 |  Evansville
 943  Camden Heide              =  +0.81      171  |   +0.70  831 |   +0.11 1427 |  +11.51  702 |  South Carolina
 944  Felix Kossaras            =  +0.81      116  |   -0.64 2310 |   +1.45  204 |  +16.36  413 |  George Washington
 945  Brenen Lorient            =  +0.81      137  |   +1.03  557 |   -0.23 1874 |  +10.34  784 |  West Virginia
 946  Zaide Lowery              =  +0.81       69  |   -0.40 2029 |   +1.21  321 |  +11.63  692 |  Dayton
 947  Efeosa Oliogu-Elabor      =  +0.81      154  |   -0.35 1969 |   +1.15  351 |  +14.48  510 |  George Mason
 948  Amadou Doumbia            =  +0.80      127  |   +0.20 1373 |   +0.60  812 |   +6.06 1043 |  Arkansas St.
 949  Boden Kapke               =  +0.80      120  |   +0.74  797 |   +0.07 1478 |  +19.29  294 |  Nebraska
 950  Isaiah Malone             =  +0.80      154  |   +0.92  639 |   -0.12 1711 |   +3.70 1223 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jeremy Elyzee             =  +0.80      202  |   +1.57  266 |   -0.76 2464 |   +5.23 1100 |  UAB
 952  Kruz McClure              =  +0.80      154  |   -0.66 2331 |   +1.46  194 |  +13.18  593 |  DePaul
 953  Nathan De Sousa           =  +0.80       85  |   +0.98  603 |   -0.18 1796 |  +12.24  659 |  Gonzaga
 954  Mason Williams            =  +0.80      112  |   +1.14  470 |   -0.34 2022 |   +9.42  832 |  Kentucky
 955  CJ Jones                  =  +0.79      165  |   -0.33 1955 |   +1.12  373 |   +7.29  958 |  Pacific
 956  Montana Wheeler           =  +0.79      104  |   +0.56  981 |   +0.23 1263 |   +6.37 1014 |  Kansas St.
 957  Luke Rasmussen            =  +0.79      167  |   -0.01 1604 |   +0.80  615 |   +3.35 1251 |  Marshall
 958  Madison Durr              =  +0.79      143  |   +0.36 1183 |   +0.44 1000 |   -8.38 2169 |  Monmouth
 959  Oscar Goodman             =  +0.79       65  |   +0.50 1044 |   +0.29 1192 |  +12.64  622 |  Michigan
 960  Dean Hogans               =  +0.79       74  |   +0.14 1441 |   +0.64  778 |   +5.32 1093 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  B.J. Edwards              =  +0.79      192  |   +0.93  637 |   -0.14 1733 |   +8.51  901 |  Oklahoma
 962  Jack Benter               =  +0.79      184  |   +1.00  583 |   -0.21 1853 |   +9.85  809 |  Purdue
 963  Makhan Diouf              =  +0.78      111  |   -0.55 2202 |   +1.33  259 |   -3.58 1813 |  Lindenwood
 964  Skyy Clark                =  +0.78      266  |   +0.84  699 |   -0.06 1631 |  +16.00  428 |  LSU
 965  CJ Shaw                   =  +0.78      103  |   +0.71  822 |   +0.07 1473 |  +14.30  520 |  UC Santa Barbara
 966  James Brown               =  +0.78      161  |   +0.58  949 |   +0.19 1310 |   +3.32 1253 |  Howard
 967  Pearson Carmichael        =  +0.77      126  |   +0.62  910 |   +0.15 1375 |   +8.19  912 |  Boise St.
 968  Tre Holloman              =  +0.77      136  |   +1.10  498 |   -0.32 1995 |  +13.54  574 |  Grand Canyon
 969  Jaidyn Coon               =  +0.77       61  |   +0.46 1082 |   +0.31 1157 |  +22.29  191 |  Iowa
 970  Daniel Jacobsen           =  +0.77      209  |   +0.94  627 |   -0.17 1786 |   +8.94  873 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Xander Pintelon           =  +0.77      101  |   -0.06 1658 |   +0.83  587 |  +11.12  723 |  Wake Forest
 972  Ben Oosterbaan            =  +0.77      194  |   -0.34 1968 |   +1.11  382 |   +8.24  910 |  San Francisco
 973  Ernas Valauskas           =  +0.77       79  |   +0.32 1220 |   +0.44  994 |   +8.14  917 |  Dartmouth
 974  Deshaun Jackson Jr.       =  +0.76      157  |   +0.29 1250 |   +0.47  964 |   -0.96 1613 |  South Carolina St.
 975  Gabriel Landeira          =  +0.76       95  |   +0.40 1141 |   +0.36 1087 |  +15.33  455 |  Georgetown
 976  Frankquon Sherman         =  +0.76      134  |   +0.11 1481 |   +0.65  765 |  +11.03  730 |  High Point
 977  Kanaan Carlyle            =  +0.76      192  |   +0.90  654 |   -0.14 1742 |   +5.39 1087 |  Fla. Atlantic
 978  Mike James                =  +0.76      215  |   -0.51 2162 |   +1.27  291 |   +9.33  839 |  South Fla.
 979  Damarien Yates            =  +0.76       76  |   +0.00 1593 |   +0.75  646 |   -1.59 1665 |  North Ala.
 980  Jean Lafleur              =  +0.76       71  |   +0.09 1507 |   +0.67  743 |   -9.58 2266 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Drew Scharnowski          =  +0.75       58  |   +0.65  885 |   +0.11 1435 |  +12.02  671 |  Duke
 982  Drae Vasser               =  +0.75       80  |   +0.33 1216 |   +0.43 1008 |   +3.98 1196 |  Eastern Ky.
 983  Jaden Brown               =  +0.75       68  |   -0.47 2116 |   +1.22  310 |   +5.11 1113 |  Fairfield
 984  Samuel Hincapie           =  +0.75      195  |   +0.54 1006 |   +0.21 1291 |   +1.72 1379 |  North Dakota
 985  Tristan Hankins           =  +0.75      222  |   +0.73  798 |   +0.02 1548 |   +4.36 1162 |  UT Arlington
 986  Curtis Williams Jr.       =  +0.75      159  |   -0.28 1910 |   +1.03  450 |  +11.04  729 |  High Point
 987  Zach Halligan             =  +0.75      130  |   -0.27 1908 |   +1.02  453 |   +7.73  940 |  Akron
 988  Jack Janicki              =  +0.75      103  |   +0.49 1051 |   +0.26 1232 |  +13.59  571 |  Wisconsin
 989  Mohammad Habhab           =  +0.75      148  |   +0.33 1206 |   +0.41 1025 |   +5.15 1107 |  Eastern Mich.
 990  Isaiah Sy                 =  +0.74      151  |   -0.56 2213 |   +1.30  273 |  +10.35  782 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Antione West              =  +0.74      193  |   +0.69  837 |   +0.05 1507 |   +8.88  875 |  Purdue
 992  Jayden Tyler              =  +0.74      102  |   +0.20 1370 |   +0.54  897 |   +0.00 1523 |  Youngstown St.
 993  Gabe Oldham               =  +0.74       83  |   +0.20 1377 |   +0.54  890 |   +6.32 1019 |  Drake
 994  Carlos Medlock Jr.        =  +0.74       87  |   +0.61  922 |   +0.13 1405 |  +15.37  454 |  Michigan St.
 995  LJ Hackman                =  +0.74      120  |   +0.70  826 |   +0.03 1525 |   +5.37 1090 |  Western Ky.
 996  Kylan Howze               =  +0.74      111  |   +0.17 1406 |   +0.57  858 |   +9.79  812 |  Old Dominion
 997  Alex Lloyd                =  +0.74       66  |   +0.80  739 |   -0.06 1632 |  +18.42  331 |  Florida
 998  Jalyn Collingwood         =  +0.74       74  |   +0.41 1128 |   +0.33 1135 |  +12.52  628 |  Mississippi St.
 999  Aaron Hunkin-Claytor      =  +0.74       59  |   +0.16 1426 |   +0.58  835 |  +23.93  148 |  Southern California
1000  Jason Fontenet II         =  +0.73      186  |   +0.17 1414 |   +0.57  855 |  +14.36  516 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  TJ Power                  =  +0.73      226  |   +0.29 1252 |   +0.45  989 |   +0.01 1522 |  Penn
1002  Ryan Hunt                 =  +0.73       83  |   +0.95  621 |   -0.22 1865 |  +16.18  419 |  TCU
1003  Terry McMorris            =  +0.73      107  |   +0.41 1130 |   +0.32 1154 |  +10.34  785 |  San Diego
1004  Phat Phat Brooks          =  +0.73      178  |   +1.18  451 |   -0.45 2160 |   -2.05 1704 |  Central Mich.
1005  Alliou Fall               =  +0.73      125  |   -0.73 2420 |   +1.46  196 |   +5.15 1108 |  Iona
1006  Donovan Williams Jr.      =  +0.72       72  |   +1.29  389 |   -0.57 2280 |  +16.99  388 |  Georgia
1007  Taj Manning               =  +0.72       95  |   +0.32 1227 |   +0.41 1030 |  +13.89  544 |  Iowa St.
1008  Maruan Cicic              =  +0.72       71  |   +1.51  298 |   -0.78 2485 |   -2.52 1747 |  Green Bay
1009  Federico Grani            =  +0.72       70  |   +0.16 1423 |   +0.56  859 |  +19.11  299 |  New Mexico
1010  Jeremiah Davis            =  +0.72      157  |   +1.75  189 |   -1.03 2682 |   -0.47 1571 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Christian King            =  +0.72      145  |   +0.99  591 |   -0.27 1930 |   +2.04 1358 |  Montana St.
1012  Massamba Diop             =  +0.72      139  |   +0.86  684 |   -0.14 1745 |  +11.76  688 |  Gonzaga
1013  Christian Reeves          =  +0.72       74  |   +1.24  410 |   -0.52 2236 |  +16.51  408 |  Kansas
1014  Brandon Lee               =  +0.71      149  |   +1.00  584 |   -0.28 1950 |   +8.01  923 |  James Madison
1015  Conrad Luczynski          =  +0.71      131  |   +0.44 1103 |   +0.27 1222 |   -2.28 1725 |  Central Mich.
1016  Andrew Osasuyi            =  +0.71       72  |   -0.19 1813 |   +0.90  531 |  +12.85  610 |  Georgia
1017  Clyde Walters             =  +0.71       91  |   -0.06 1661 |   +0.77  634 |  +12.31  651 |  Providence
1018  Jake Holmes               =  +0.71      100  |   +0.65  877 |   +0.06 1492 |   -0.97 1615 |  UC San Diego
1019  Jaylin Stewart            =  +0.71       82  |   +0.90  652 |   -0.20 1826 |   +4.72 1141 |  SMU
1020  London Praytor            =  +0.71       85  |   -0.01 1602 |   +0.71  702 |   +1.38 1407 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Lazerek Houston           =  +0.70      168  |   +1.56  269 |   -0.85 2550 |   -0.27 1549 |  Washington St.
1022  Amare Bynum               =  +0.70      220  |   +1.18  449 |   -0.48 2183 |   +7.01  970 |  Ohio St.
1023  Vincent Neugebauer        =  +0.70      146  |   -0.02 1618 |   +0.73  688 |   +3.53 1243 |  Belmont
1024  Isaiah Chappell           =  +0.70      164  |   +0.18 1393 |   +0.52  912 |   +8.32  905 |  UC Davis
1025  Augusto Cassia            =  +0.70      150  |   -0.98 2609 |   +1.68  142 |  +12.00  672 |  UTEP
1026  CHRIS.JONES               =  +0.70       70  |   +0.04 1544 |   +0.66  760 |  +11.52  701 |  Georgia St.
1027  Chandler Watts            =  +0.70       96  |   +0.07 1523 |   +0.63  788 |   +0.53 1477 |  Southern Miss.
1028  Xavier Edmonds            =  +0.70      187  |   +0.54 1008 |   +0.16 1365 |  +10.18  790 |  TCU
1029  Augustus Gerhart          =  +0.70      109  |   -0.04 1631 |   +0.73  675 |   +1.48 1402 |  Penn
1030  Jevon Hill                =  +0.70      141  |   +0.97  606 |   -0.28 1937 |  +10.07  796 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Wyatt DeGraaf             =  +0.69       67  |   -0.10 1701 |   +0.79  620 |   +7.80  936 |  Brown
1032  Aidan Rice                =  +0.69      112  |   +0.26 1298 |   +0.43 1002 |   +1.77 1376 |  UC Riverside
1033  ROBBIE.AVILA              =  +0.69       70  |   +1.00  581 |   -0.31 1981 |   +2.91 1284 |  TCU
1034  BJ Plummer                =  +0.69      135  |   -0.69 2377 |   +1.38  231 |   -4.52 1889 |  North Florida
1035  Jason Clarke Jr.          =  +0.69      104  |   +0.72  807 |   -0.04 1605 |   +6.83  983 |  IU Indy
1036  Lance Waddles             =  +0.69      230  |   +1.60  250 |   -0.92 2599 |   -1.71 1675 |  Campbell
1037  Ofri Naveh                =  +0.68      207  |   +0.56  986 |   +0.13 1402 |   +2.20 1347 |  Middle Tenn.
1038  De'Ante Green             =  +0.68      154  |   +0.62  911 |   +0.06 1483 |   +7.41  950 |  Tennessee Tech
1039  Sheridan Sharp            =  +0.68      173  |   -0.75 2446 |   +1.44  208 |   -3.70 1824 |  Nicholls
1040  Ethan Lin                 =  +0.68      114  |   +1.08  509 |   -0.40 2090 |   +1.70 1381 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Jaden Matingou            =  +0.68      109  |   -0.15 1755 |   +0.83  584 |   +5.14 1109 |  Hawaii
1042  Alex Zakheim              =  +0.68       94  |   +0.97  610 |   -0.29 1959 |   +6.60 1003 |  Boston U.
1043  Hank Alvey                =  +0.68      166  |   +0.78  751 |   -0.10 1693 |   +4.10 1183 |  Lehigh
1044  Jaelyn Lee                =  +0.68       74  |   -0.01 1606 |   +0.69  728 |   -8.59 2188 |  Prairie View
1045  Ryan Lafferty             =  +0.68       72  |   +0.90  662 |   -0.22 1859 |   +1.03 1439 |  Idaho
1046  AJ Levine                 =  +0.67       78  |   -0.15 1751 |   +0.82  592 |   +4.10 1184 |  Penn
1047  Noah Taitz                =  +0.67      108  |   -0.11 1714 |   +0.78  625 |   -6.25 2017 |  Lindenwood
1048  Armon Almuttar            =  +0.67       76  |   +0.09 1508 |   +0.59  827 |   -2.63 1754 |  Northwestern St.
1049  Cameron Jackson           =  +0.67       77  |   +0.76  776 |   -0.08 1662 |   -2.71 1758 |  Radford
1050  Fabian Flores             =  +0.67      125  |   -1.19 2767 |   +1.87   97 |  +13.46  578 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  KC Ibekwe                 =  +0.67      106  |   -0.52 2172 |   +1.19  326 |   -4.17 1862 |  Portland St.
1052  Kam Craft                 =  +0.67      200  |   +0.86  686 |   -0.19 1817 |   +9.78  813 |  Georgia Tech
1053  Robert Vaihola            =  +0.67      193  |   +0.45 1087 |   +0.22 1282 |   +8.06  920 |  San Jose St.
1054  TJ Burch                  =  +0.67      139  |   -0.16 1774 |   +0.83  583 |   +4.01 1191 |  Utah
1055  Josh Ward                 =  +0.67      140  |   +0.54 1001 |   +0.12 1413 |   -2.23 1723 |  Cal St. Fullerton
1056  Kyrone Alexander          =  +0.67      249  |   -0.14 1740 |   +0.80  608 |   +3.58 1239 |  Boston U.
1057  Beckett Currie            =  +0.67      154  |   +0.50 1046 |   +0.17 1343 |   -5.77 1982 |  Lafayette
1058  Jaxson Bell               =  +0.67       57  |   +0.24 1333 |   +0.43 1006 |   +9.92  803 |  Furman
1059  Kenyon Giles              =  +0.67      169  |   +0.98  596 |   -0.32 1985 |   +9.30  841 |  Wichita St.
1060  Sader Servilus            =  +0.66       64  |   +0.35 1186 |   +0.31 1159 |   +6.77  988 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Eetu Heinonen             =  +0.66       65  |   -0.27 1901 |   +0.93  516 |  +14.91  478 |  Davidson
1062  Josh Gatete               =  +0.66       95  |   +0.88  677 |   -0.21 1850 |   +1.74 1377 |  Air Force
1063  Mekhi Lowery              =  +0.66      152  |   -0.06 1663 |   +0.72  692 |   +4.77 1135 |  UIC
1064  Kobi Williams             =  +0.66      151  |   +0.96  615 |   -0.30 1975 |   +3.99 1195 |  Tulsa
1065  Anthony Robinson          =  +0.66      110  |   +0.89  670 |   -0.23 1876 |   +4.28 1170 |  Pepperdine
1066  Siebe Ledegen             =  +0.66      163  |   +1.03  561 |   -0.37 2063 |   +5.51 1080 |  Ohio
1067  Chuck Bailey III          =  +0.66      143  |   +0.57  970 |   +0.09 1458 |   -0.36 1559 |  Delaware
1068  Tai Turnage               =  +0.66      125  |   +0.87  681 |   -0.21 1847 |   +0.44 1485 |  Quinnipiac
1069  Pharaoh Compton           =  +0.65       73  |   +1.15  462 |   -0.50 2205 |   +8.61  894 |  Oregon
1070  Baye Fall                 =  +0.65       61  |   +0.26 1301 |   +0.39 1052 |   +7.95  925 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Marqui Worthy             =  +0.65      142  |   +0.81  728 |   -0.16 1766 |   +9.08  864 |  San Diego
1072  Rashaud Marshall          =  +0.65       87  |   -0.38 2005 |   +1.03  445 |   +2.75 1298 |  Austin Peay
1073  Jahnathan Lamothe         =  +0.65      116  |   +0.10 1495 |   +0.55  882 |   +7.60  944 |  UNCW
1074  Anthony Nimani            =  +0.65      164  |   +0.10 1493 |   +0.55  887 |   +3.03 1268 |  Cornell
1075  Cade Phillips             =  +0.65       65  |   -0.16 1771 |   +0.81  606 |  +26.45  101 |  Texas A&M
1076  Keoni Sacco               =  +0.64       63  |   +1.06  526 |   -0.42 2111 |  +11.47  704 |  Saint Joseph's
1077  Isaiah Barganier          =  +0.64       78  |   -0.05 1648 |   +0.69  722 |   -7.17 2068 |  Alabama St.
1078  Carmelo Pacheco           =  +0.64      130  |   +1.89  143 |   -1.25 2827 |   +3.59 1237 |  UCF
1079  Brock Mendoza             =  +0.64       84  |   +0.51 1031 |   +0.13 1409 |   +1.11 1426 |  Central Mich.
1080  Bailey Nunn               =  +0.64       83  |   +0.02 1576 |   +0.62  800 |   +0.59 1467 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Victor Okojie             =  +0.63      154  |   +0.36 1181 |   +0.28 1210 |   +4.15 1177 |  UMass Lowell
1082  Brant Byers               =  +0.63      142  |   -0.01 1608 |   +0.64  780 |   +9.38  835 |  Penn St.
1083  Matt Mayock               =  +0.63      116  |   +0.72  808 |   -0.09 1676 |   +1.59 1392 |  American
1084  Jaden Steppe              =  +0.63      127  |   +0.40 1140 |   +0.23 1268 |   +1.04 1436 |  Montana St.
1085  Jacob Dar                 =  +0.63      201  |   +0.45 1095 |   +0.18 1331 |   +2.18 1349 |  Rice
1086  Cayden Vasko              =  +0.63       61  |   +0.32 1222 |   +0.31 1165 |  +11.89  680 |  UCF
1087  Adrian Shackleton         =  +0.63      133  |   +0.14 1454 |   +0.49  943 |   -1.38 1646 |  Tarleton St.
1088  Evan Chatman              =  +0.62      123  |   -1.10 2694 |   +1.72  132 |  +14.75  490 |  Baylor
1089  Jayden Pretty             =  +0.62       93  |   -0.05 1640 |   +0.67  740 |   +0.43 1487 |  South Carolina St.
1090  Noah Cleveland            =  +0.62      132  |   +0.05 1540 |   +0.57  846 |   -0.40 1563 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Erich Harding             =  +0.62      121  |   -0.40 2030 |   +1.02  457 |   +3.31 1254 |  Marshall
1092  Precious Idiaru           =  +0.62      123  |   +0.89  671 |   -0.27 1925 |   +3.49 1246 |  IU Indy
1093  Aginaldo Neto             =  +0.62      190  |   +0.44 1105 |   +0.17 1341 |   +6.33 1017 |  Boise St.
1094  Sayon Keita               =  +0.61      116  |   +0.53 1010 |   +0.08 1466 |  +10.54  765 |  North Carolina
1095  Josh Bowman               =  +0.61       74  |   +1.02  563 |   -0.41 2101 |   +6.27 1024 |  Chattanooga
1096  Tajuan Simpkins           =  +0.61      133  |   +1.61  246 |   -1.00 2663 |   +9.20  853 |  Mississippi St.
1097  DaKari Spear              =  +0.61       91  |   -1.44 2902 |   +2.05   60 |  +20.85  243 |  Texas Tech
1098  Jasai Miles               =  +0.61      191  |   +0.59  937 |   +0.01 1553 |   +6.92  975 |  LMU (CA)
1099  Jovan Milicevic           =  +0.61      175  |   -0.35 1974 |   +0.96  496 |  +11.85  683 |  Xavier
1100  Antoine Lorick III        =  +0.61      107  |   +0.22 1354 |   +0.39 1054 |   -1.97 1699 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jaret Valencia            =  +0.60       60  |   -0.05 1651 |   +0.66  759 |   +9.92  805 |  Wichita St.
1102  Ryan Heath                =  +0.60       59  |   +0.51 1033 |   +0.09 1453 |  +12.41  639 |  St. Bonaventure
1103  Cole Franklin             =  +0.60      102  |   +0.42 1118 |   +0.18 1321 |   +4.08 1186 |  North Texas
1104  Blake Buchanan            =  +0.60      123  |   -0.59 2244 |   +1.19  332 |  +10.74  748 |  Iowa St.
1105  Tahaad Pettiford          =  +0.59      175  |   +0.93  634 |   -0.34 2018 |   +6.09 1039 |  Auburn
1106  Arturo Dean               =  +0.59      183  |   +0.93  636 |   -0.34 2019 |   +2.00 1361 |  UCF
1107  Pop Isaacs                =  +0.59      197  |   +0.48 1058 |   +0.10 1443 |   +8.26  907 |  Oklahoma
1108  Harry Bates               =  +0.59       75  |   -0.61 2272 |   +1.19  327 |   -5.19 1932 |  Denver
1109  Onyx Nnani                =  +0.59      189  |   -0.52 2168 |   +1.10  392 |   -3.87 1842 |  Bryant
1110  Marcis Ponder             =  +0.58      136  |   +0.30 1236 |   +0.28 1207 |  +18.32  333 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Kaden Johnson             =  +0.58      123  |   -0.08 1680 |   +0.67  745 |   +2.59 1311 |  Eastern Mich.
1112  Greg Jones                =  +0.58      120  |   +0.60  932 |   -0.02 1577 |   +0.88 1444 |  American
1113  Dusan Makitan             =  +0.58      195  |   +1.28  394 |   -0.69 2406 |   +4.75 1139 |  Ohio
1114  Daniel Ogunyemi           =  +0.58      202  |   +0.71  820 |   -0.13 1718 |   -2.84 1764 |  Yale
1115  Hamad Mousa               =  +0.58      161  |   +1.55  274 |   -0.96 2644 |   -6.48 2029 |  Cal Poly
1116  Louis OKeefe              =  +0.58       60  |   -0.23 1856 |   +0.81  604 |   +5.39 1088 |  Princeton
1117  Jaen Chatman              =  +0.58       60  |   +0.82  719 |   -0.24 1895 |  +16.79  397 |  Rhode Island
1118  Chase Walker              =  +0.57      113  |   +1.80  173 |   -1.23 2815 |   +0.70 1458 |  Illinois St.
1119  Avantae Parker            =  +0.57      158  |   +0.48 1067 |   +0.09 1451 |   -3.37 1799 |  Queens (NC)
1120  Luke Gray                 =  +0.57      149  |   +0.27 1277 |   +0.30 1183 |   -3.34 1795 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kaia Isaac                =  +0.57      113  |   -0.16 1770 |   +0.73  684 |   +1.74 1378 |  Portland
1122  Junior County             =  +0.57       97  |   +0.59  938 |   -0.03 1593 |  +10.45  771 |  UConn
1123  Chace Holley              =  +0.57      107  |   +0.23 1340 |   +0.34 1120 |   +8.75  885 |  San Diego
1124  Myles Blackley            =  +0.57      174  |   -1.11 2709 |   +1.68  143 |   +0.23 1499 |  New Hampshire
1125  Elijah Moore              =  +0.57      104  |   +0.94  629 |   -0.37 2064 |   -2.04 1703 |  McNeese
1126  Dasonte Bowen             =  +0.57      203  |   +1.05  542 |   -0.48 2187 |   +9.58  823 |  Penn St.
1127  Malachi Palmer            =  +0.56       59  |   -0.19 1808 |   +0.75  645 |  +18.87  314 |  Minnesota
1128  Ne'quan Brown             =  +0.56      114  |   +0.45 1088 |   +0.11 1434 |   -3.81 1838 |  Green Bay
1129  Omaha Biliew              =  +0.56       65  |   +0.71  817 |   -0.15 1753 |  +18.04  345 |  Grand Canyon
1130  Colin White               =  +0.56       92  |   +0.21 1359 |   +0.35 1104 |   +6.59 1005 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Erik Makke                =  +0.56      133  |   +0.98  597 |   -0.42 2112 |   +4.77 1134 |  SFA
1132  Chris Mubiru              =  +0.56      103  |   +0.40 1143 |   +0.16 1352 |   +8.18  914 |  Houston Christian
1133  Chike Ndefo               =  +0.56       96  |   -1.56 2958 |   +2.11   49 |   +8.02  922 |  Towson
1134  Yoav Berman               =  +0.56      184  |   +0.91  650 |   -0.35 2032 |   +3.42 1250 |  Duquesne
1135  Almar Atlason             =  +0.56      146  |   +0.39 1144 |   +0.16 1351 |   +7.91  928 |  Miami (OH)
1136  Isaiah Abraham            =  +0.56      189  |   +0.32 1219 |   +0.23 1266 |   +2.80 1293 |  Kansas St.
1137  Vuk Boskovic              =  +0.55      156  |   -0.46 2101 |   +1.02  460 |   -9.97 2295 |  Bethune-Cookman
1138  Fawaz "Tacko" Ifaola      =  +0.55       89  |   +0.77  754 |   -0.22 1864 |   +8.67  890 |  Fla. Atlantic
1139  Alexander Leeth           =  +0.55       98  |   -0.26 1893 |   +0.81  601 |   +1.63 1389 |  Rice
1140  Malik Shackleford         =  +0.55       74  |   +0.38 1158 |   +0.17 1345 |   -9.19 2239 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Alonzo Clawson-Smith      =  +0.55      120  |   +0.62  917 |   -0.07 1638 |   -3.31 1792 |  Southeast Mo. St.
1142  Kalu Anya                 =  +0.55       92  |   +0.30 1241 |   +0.25 1235 |  +16.10  421 |  Virginia
1143  Austin Williford          =  +0.55      181  |   -0.62 2281 |   +1.17  341 |   +6.64 1000 |  Saint Joseph's
1144  Michael Parrotta          =  +0.55       71  |   +0.22 1351 |   +0.32 1145 |   +5.15 1106 |  Quinnipiac
1145  Aaron Goldstein           =  +0.54      124  |   +0.97  613 |   -0.42 2113 |   +2.48 1323 |  South Alabama
1146  Eric Acker                =  +0.54      243  |   +0.05 1537 |   +0.49  938 |   -7.05 2063 |  Northern Ky.
1147  Dominykas Daubaris        =  +0.54       67  |   +0.37 1170 |   +0.17 1347 |  +15.13  466 |  California
1148  Peteris Pinnis            =  +0.54       84  |   -0.04 1639 |   +0.58  831 |  +17.09  381 |  Oregon St.
1149  Jaxson Terry              =  +0.54       58  |   +0.38 1162 |   +0.16 1360 |   +5.53 1079 |  Boston U.
1150  Mitchell Taylor           =  +0.54       85  |   -0.37 1988 |   +0.90  530 |   +2.37 1331 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Kris Parker               =  +0.53      106  |   -0.63 2292 |   +1.16  343 |   +5.71 1066 |  Kennesaw St.
1152  Brayden Boe               =  +0.53       85  |   +0.18 1400 |   +0.36 1098 |  +21.90  205 |  Utah St.
1153  Adlan Elamin              =  +0.53       75  |   +0.25 1314 |   +0.28 1202 |  +11.25  717 |  Cincinnati
1154  Kany Musungay Tchanda     =  +0.53      125  |   +1.08  514 |   -0.54 2254 |   -3.07 1779 |  Longwood
1155  Braylon Wenger            =  +0.53      192  |   -0.25 1873 |   +0.78  627 |   +7.27  959 |  Louisiana Tech
1156  Madden Collins            =  +0.53      144  |   +1.61  247 |   -1.08 2720 |   -0.14 1539 |  American
1157  Will Davies               =  +0.53      187  |   +1.00  579 |   -0.47 2179 |   +3.72 1221 |  Vermont
1158  Brayden Young             =  +0.53      118  |   -0.76 2454 |   +1.29  280 |   -3.38 1801 |  Northeastern
1159  Matthieu Biembongo        =  +0.53       74  |   -1.18 2762 |   +1.71  134 |   -0.80 1600 |  Western Ill.
1160  Colben Landrew            =  +0.52      160  |   +0.26 1303 |   +0.27 1220 |   +5.88 1056 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Elidjah Savane            =  +0.52      167  |   -0.47 2104 |   +0.99  480 |   +2.16 1350 |  Ga. Southern
1162  Kareem Stagg              =  +0.52      141  |   +1.35  364 |   -0.83 2528 |   +9.21  850 |  Georgia
1163  Dallas Thomas             =  +0.52      157  |   +0.78  750 |   -0.26 1919 |   +5.47 1084 |  Clemson
1164  Isaiah Brown              =  +0.52      100  |   +0.59  942 |   -0.07 1640 |   +9.10  863 |  Florida
1165  Krisnan-Cole Ioane        =  +0.52       71  |   -0.14 1749 |   +0.66  758 |   -5.65 1976 |  UIW
1166  Zander Carter             =  +0.51      192  |   +0.55  993 |   -0.04 1607 |   +2.21 1343 |  Liberty
1167  Trevian Carson            =  +0.51       70  |   -0.64 2311 |   +1.15  349 |  +12.87  605 |  Cincinnati
1168  Boogie Fland              =  +0.51      121  |   +0.30 1233 |   +0.21 1290 |   +3.94 1202 |  Florida
1169  Andrew Urosevic           =  +0.51       68  |   +0.17 1409 |   +0.34 1109 |   +4.01 1189 |  Lehigh
1170  Will Mortimore            =  +0.51       76  |   +0.65  886 |   -0.13 1728 |   +6.16 1033 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Chase Martin              =  +0.50      109  |   -0.23 1850 |   +0.73  683 |   -1.05 1622 |  Oral Roberts
1172  Marvin McGhee IV          =  +0.50       85  |   +1.70  205 |   -1.20 2794 |  +11.12  724 |  UC Santa Barbara
1173  Tahlan Pettway            =  +0.50      163  |   +1.68  212 |   -1.18 2785 |   +6.75  990 |  UNCW
1174  Tanner Toolson            =  +0.50      191  |   +1.65  230 |   -1.15 2766 |  +10.83  741 |  TCU
1175  Jaylen Smith              =  +0.50      197  |   +0.46 1083 |   +0.04 1517 |   -0.06 1536 |  Kansas City
1176  Alex Charlotin            =  +0.49       75  |   -0.40 2031 |   +0.89  542 |   +1.04 1434 |  Marshall
1177  Louie Semona              =  +0.49       72  |   +0.93  630 |   -0.44 2149 |   +2.54 1315 |  Illinois St.
1178  Derrion Reid              =  +0.49      189  |   +0.30 1234 |   +0.19 1317 |   +9.14  859 |  Oklahoma
1179  Rashaad Davis             =  +0.49      178  |   +0.68  850 |   -0.19 1814 |   -9.51 2258 |  Southern Utah
1180  TJ Robinson               =  +0.49      118  |   -0.55 2207 |   +1.04  437 |   -2.37 1731 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Cauã Pacheco              =  +0.48      160  |   -0.04 1636 |   +0.52  908 |   -0.97 1616 |  Troy
1182  Christophe Pare           =  +0.48       74  |   -0.18 1794 |   +0.66  750 |   -6.97 2057 |  UIW
1183  Jordan Smith Jr           =  +0.48      172  |   +0.85  694 |   -0.37 2056 |   +6.70  994 |  Arkansas
1184  David Fuchs               =  +0.48      138  |   +0.43 1110 |   +0.05 1511 |   +5.78 1062 |  Clemson
1185  Jacob Patrick             =  +0.48       62  |   +0.80  737 |   -0.32 1991 |  +12.44  636 |  SMU
1186  Ousseynou Sambe           =  +0.48       94  |   -0.20 1817 |   +0.67  738 |   +2.69 1305 |  UT Martin
1187  Carter Hopoi              =  +0.48      151  |   +0.06 1524 |   +0.41 1026 |   +4.32 1166 |  Valparaiso
1188  Foday Sheriff             =  +0.47      106  |   +1.78  179 |   -1.31 2856 |   -5.88 1990 |  Chicago St.
1189  Joe Hurlburt              =  +0.47      127  |   +0.17 1410 |   +0.30 1173 |   +2.82 1289 |  The Citadel
1190  Bryce Cofield             =  +0.47      160  |   +0.66  867 |   -0.19 1815 |   +3.29 1256 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Evan Boisdur              =  +0.47      142  |   +0.61  920 |   -0.14 1744 |   -2.39 1732 |  Abilene Christian
1192  Tyler Mason               =  +0.47      116  |   -0.05 1642 |   +0.52  916 |   -7.26 2073 |  N.C. Central
1193  Caleb Embeya              =  +0.47      127  |   +0.84  696 |   -0.38 2067 |   +5.54 1078 |  Towson
1194  Trevon Lewis              =  +0.47       62  |   -0.07 1673 |   +0.54  894 |  -12.89 2469 |  Texas Southern
1195  Kris Keinys               =  +0.47       88  |   +0.26 1305 |   +0.21 1289 |   +7.32  956 |  Houston Christian
1196  Alon Michaeli             =  +0.47      101  |   -0.40 2040 |   +0.87  557 |   +3.96 1201 |  Saint Louis
1197  Kameron Foman             =  +0.47      150  |   +0.96  619 |   -0.49 2200 |   -7.35 2081 |  Chicago St.
1198  Diego Garavaglia          =  +0.46       79  |   +0.70  829 |   -0.23 1880 |  +14.10  534 |  Rutgers
1199  Harris Reynolds           =  +0.46       66  |   -0.06 1660 |   +0.53  904 |   +7.96  924 |  Clemson
1200  Hudson Mayes              =  +0.46      152  |   +1.64  236 |   -1.18 2783 |  +10.86  739 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Elijah Parker             =  +0.46       71  |   +0.16 1417 |   +0.30 1174 |   +0.12 1508 |  Central Conn. St.
1202  Makhi Leach               =  +0.46      170  |   +1.53  280 |   -1.07 2709 |   +7.40  951 |  Bowling Green
1203  Jorke Aav                 =  +0.46       91  |   -0.42 2048 |   +0.88  553 |   -1.73 1676 |  Longwood
1204  Dominic Pangonis          =  +0.46      111  |   +0.70  827 |   -0.24 1896 |  +11.58  695 |  Wright St.
1205  Etienne Strothers         =  +0.46       79  |   -0.47 2118 |   +0.93  518 |   -4.29 1871 |  Hampton
1206  Anthony Isaac Jr.         =  +0.46      116  |   -0.09 1692 |   +0.55  880 |   +0.00 1524 |  Purdue Fort Wayne
1207  Roor Akhuar               =  +0.46      113  |   -0.60 2254 |   +1.05  420 |   +6.67  996 |  Fordham
1208  Trey Williams Jr          =  +0.46       67  |   -0.17 1778 |   +0.62  795 |  +10.79  743 |  Missouri St.
1209  Marcus Eaves              =  +0.46       98  |   +1.15  463 |   -0.69 2405 |   -2.61 1752 |  Southeast Mo. St.
1210  Kanye Clary               =  +0.45       89  |   +0.09 1505 |   +0.36 1085 |   +3.51 1245 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Douglas Langford          =  +0.45      117  |   -0.19 1806 |   +0.64  779 |   +9.90  807 |  Columbia
1212  Sam Walters               =  +0.45      125  |   +0.68  847 |   -0.23 1873 |   -1.55 1661 |  Troy
1213  Jackson Rasmussen         =  +0.45       70  |   +0.49 1057 |   -0.03 1599 |  +18.48  325 |  Oregon St.
1214  Cian Medley               =  +0.45      241  |   -0.71 2386 |   +1.15  348 |   +4.14 1180 |  East Carolina
1215  Rob Dockery               =  +0.44      111  |   -0.14 1737 |   +0.58  836 |   +4.31 1167 |  La Salle
1216  Jonathan Barton           =  +0.44      113  |   -1.34 2855 |   +1.78  119 |   +6.10 1037 |  Towson
1217  Brady MacAdams            =  +0.44       78  |   -0.05 1647 |   +0.49  945 |   +4.60 1147 |  Marist
1218  Saliou Niang              =  +0.44      208  |   +0.53 1017 |   -0.09 1674 |  +14.95  476 |  LSU
1219  Trey McKenney             =  +0.44      240  |   +1.44  322 |   -1.00 2661 |   +1.34 1410 |  Michigan
1220  Efe Demirel               =  +0.44      115  |   -0.05 1643 |   +0.49  951 |  +12.43  637 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Shane Blakeney            =  +0.44      107  |   +0.39 1146 |   +0.04 1512 |  +13.70  561 |  South Carolina
1222  Jaylen Alexander          =  +0.44      116  |   -0.37 1997 |   +0.81  602 |   +2.37 1332 |  Kansas St.
1223  Thomas Allard             =  +0.43      188  |   +1.13  471 |   -0.70 2410 |  +10.64  759 |  Penn St.
1224  Kiyan Anthony             =  +0.43      161  |   +0.32 1226 |   +0.12 1426 |   +6.92  976 |  Syracuse
1225  Isaiah Howard             =  +0.43      168  |   +0.60  934 |   -0.17 1780 |   -3.37 1798 |  Grambling
1226  AT Manyuon                =  +0.43       99  |   -0.43 2058 |   +0.86  564 |  -10.10 2302 |  Jackson St.
1227  Max Majerle               =  +0.43      125  |   +1.76  187 |   -1.33 2866 |   -8.16 2145 |  Northern Ariz.
1228  Alex Cotton               =  +0.43      155  |   -0.54 2189 |   +0.97  489 |   +1.56 1396 |  Howard
1229  Jayden Jones              =  +0.43       93  |   +0.04 1546 |   +0.39 1058 |   -9.91 2293 |  Tennessee St.
1230  Zach Howell               =  +0.43      167  |   +1.87  152 |   -1.44 2918 |   +7.57  947 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Mikah Ballew              =  +0.43      133  |   +0.61  919 |   -0.19 1811 |   -4.14 1861 |  CSUN
1232  Izaiah Pasha              =  +0.42      139  |   +0.25 1312 |   +0.17 1340 |   +5.21 1103 |  Duquesne
1233  Justus McNair             =  +0.42      127  |   +0.25 1318 |   +0.18 1334 |   +3.00 1274 |  Valparaiso
1234  Cam Miles                 =  +0.42      217  |   +0.70  835 |   -0.28 1939 |   +1.87 1370 |  UNLV
1235  Dillon Watt               =  +0.42      154  |   +0.51 1036 |   -0.09 1675 |   -3.84 1840 |  Army West Point
1236  Aliou Maiga               =  +0.42       73  |   +0.26 1293 |   +0.15 1370 |   +8.16  915 |  Arkansas St.
1237  Yvens Paul                =  +0.41       76  |   -0.29 1924 |   +0.71  706 |   +0.53 1476 |  Eastern Ky.
1238  Johan Munch               =  +0.41      123  |   +0.10 1496 |   +0.31 1156 |   +9.22  848 |  SMU
1239  Grant Randall             =  +0.41      190  |   +0.84  698 |   -0.43 2122 |   +4.96 1121 |  Dayton
1240  Keelan Steele             =  +0.41       65  |   +0.71  818 |   -0.30 1966 |   +1.13 1425 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Khaman Maker              =  +0.41      105  |   -0.74 2423 |   +1.15  357 |   +5.19 1105 |  Marshall
1242  Terrell Wright            =  +0.41       83  |   +0.27 1274 |   +0.13 1396 |   -0.14 1538 |  UTRGV
1243  Isaiah Williams           =  +0.41      111  |   -0.17 1777 |   +0.57  849 |   +7.14  966 |  Wright St.
1244  Edouard Benoit            =  +0.40      141  |   +1.08  508 |   -0.68 2398 |   +3.58 1238 |  Lehigh
1245  Bryce Slay                =  +0.40      230  |   -0.06 1655 |   +0.46  979 |   +3.65 1228 |  Marshall
1246  Markus Maxwell-Grimes     =  +0.40       84  |   +0.64  891 |   -0.24 1893 |   -2.98 1773 |  Mercyhurst
1247  Macon Emory               =  +0.40      122  |   +0.02 1571 |   +0.38 1063 |   +4.56 1150 |  Tulsa
1248  Jibbe Sicking             =  +0.40      158  |   -0.35 1970 |   +0.75  656 |   +1.28 1414 |  Kansas City
1249  Jed Miller                =  +0.40      149  |   +0.33 1209 |   +0.07 1480 |   -1.08 1623 |  Montana St.
1250  Kaan Onat                 =  +0.40      143  |   +0.04 1553 |   +0.36 1094 |   +2.86 1288 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Jasiah Jervis             =  +0.40      180  |   -0.32 1944 |   +0.72  699 |  +11.30  712 |  Michigan St.
1252  Finley Bizjack            =  +0.39      155  |   +1.03  560 |   -0.64 2351 |   +8.24  909 |  West Virginia
1253  Damari Wheeler-Thomas     =  +0.39      179  |   +0.99  593 |   -0.59 2312 |   +6.24 1029 |  Boise St.
1254  Ty Robinson               =  +0.39      149  |   +0.27 1271 |   +0.12 1422 |   -2.67 1757 |  Central Ark.
1255  Tyler Nelson              =  +0.39      139  |   +1.59  253 |   -1.20 2793 |   +6.90  977 |  UNCW
1256  Maximo Adams              =  +0.39      142  |   -0.30 1930 |   +0.69  720 |  +11.25  716 |  North Carolina
1257  Elijah Mahi               =  +0.39      171  |   +0.98  602 |   -0.59 2298 |   +4.78 1133 |  Santa Clara
1258  Benny Gealer              =  +0.39      156  |   +0.21 1361 |   +0.18 1333 |   +2.81 1292 |  UIC
1259  LeJuan Watts              =  +0.39      162  |   +0.97  612 |   -0.58 2293 |   +6.77  987 |  Washington
1260  Dylan James               =  +0.39      134  |   -1.54 2942 |   +1.92   85 |  +12.25  658 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Jeremiah Anderson         =  +0.39       94  |   -0.28 1911 |   +0.67  748 |   -3.39 1802 |  Merrimack
1262  Matija Samar              =  +0.39      121  |   +0.52 1025 |   -0.14 1731 |   +2.98 1278 |  Kansas City
1263  Arrinten Page             =  +0.39      117  |   -0.23 1848 |   +0.61  807 |   +5.19 1104 |  Providence
1264  Jasiah Cannady            =  +0.38      114  |   -0.69 2379 |   +1.08  410 |   +3.48 1247 |  UMass Lowell
1265  Davian Williams           =  +0.38      113  |   -0.12 1726 |   +0.51  925 |  -10.30 2314 |  Prairie View
1266  Tristan Burth             =  +0.38      128  |   -0.78 2471 |   +1.17  340 |   -1.99 1700 |  New Haven
1267  Adam Harakow              =  +0.38      120  |   -0.56 2215 |   +0.94  514 |   +6.68  995 |  Western Mich.
1268  Cam Scott                 =  +0.37      210  |   +1.67  222 |   -1.29 2848 |   -0.03 1532 |  Temple
1269  Deke Cooper Jr            =  +0.37       67  |   +0.18 1398 |   +0.19 1312 |   +0.70 1459 |  Army West Point
1270  Blake Forrest             =  +0.37      101  |   +0.44 1106 |   -0.07 1643 |   -6.09 2001 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Tristian Ford             =  +0.37      209  |   +1.16  456 |   -0.80 2499 |   +4.20 1172 |  Dayton
1272  Mikehi Williams           =  +0.37      120  |   +0.07 1520 |   +0.30 1178 |   +2.15 1352 |  Cornell
1273  Ryan Beasley              =  +0.37      204  |   +0.67  855 |   -0.30 1977 |   +6.23 1030 |  Washington
1274  Trey Miller               =  +0.37      102  |   -0.01 1612 |   +0.38 1065 |   -6.60 2036 |  Alabama St.
1275  Bilal Abdur-Rahman        =  +0.36      102  |   -0.35 1978 |   +0.72  698 |   +2.75 1297 |  Alabama A&M
1276  Kaden Magwood             =  +0.36       73  |   -0.24 1861 |   +0.60  817 |   +8.76  882 |  Murray St.
1277  Rylie Marshall            =  +0.36       82  |   -0.21 1829 |   +0.57  844 |   -2.44 1738 |  Central Ark.
1278  Jaion Pitt                =  +0.36      177  |   +0.53 1015 |   -0.17 1782 |   +5.27 1097 |  Pacific
1279  Gabe Weis                 =  +0.36       66  |   +0.41 1129 |   -0.05 1626 |   +6.15 1035 |  Western Ky.
1280  Luke Winkel               =  +0.36      171  |   +0.20 1371 |   +0.15 1367 |   +1.21 1418 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Kenyon DeMuynck           =  +0.36      152  |   +0.24 1325 |   +0.11 1428 |   -8.95 2222 |  Idaho St.
1282  Christian Doerr           =  +0.36      173  |   +0.34 1203 |   +0.02 1545 |   +5.35 1091 |  Towson
1283  Kyle Evans                =  +0.35      123  |   -0.25 1886 |   +0.61  809 |  +11.82  685 |  NC State
1284  Josh Lowe                 =  +0.35      111  |   +0.11 1485 |   +0.25 1244 |   -1.84 1689 |  Eastern Ky.
1285  Jeff Nwankwo              =  +0.35      195  |   +0.02 1567 |   +0.33 1131 |   -3.29 1791 |  Youngstown St.
1286  Caden Pierce              =  +0.35      166  |   -0.28 1916 |   +0.63  787 |   +6.67  997 |  Purdue
1287  Khani Rooths              =  +0.35      156  |   +0.05 1535 |   +0.30 1186 |   +7.57  946 |  Oklahoma
1288  Dominykas Pleta           =  +0.35      104  |   -0.24 1868 |   +0.59  823 |  +11.59  693 |  Iowa St.
1289  Myles Rigsby              =  +0.35      184  |   -0.88 2552 |   +1.23  305 |   +2.82 1290 |  Tulsa
1290  Harrison Beauchamp        =  +0.35       99  |   +0.90  655 |   -0.55 2264 |   -5.54 1965 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jahki Gupton              =  +0.34       84  |   +1.87  149 |   -1.53 2950 |   -8.04 2134 |  Norfolk St.
1292  Ponce James               =  +0.34      141  |   -0.73 2411 |   +1.07  414 |   +0.85 1447 |  N.C. A&T
1293  Sebastian Akins           =  +0.34      109  |   -0.31 1936 |   +0.65  767 |   +0.00 1525 |  Washington St.
1294  Matai Baptiste            =  +0.34      129  |   +0.38 1163 |   -0.04 1611 |   +4.01 1192 |  Boston U.
1295  Evan Sterck               =  +0.34      120  |   -0.13 1728 |   +0.46  976 |   -7.69 2115 |  Jacksonville
1296  Cam McDaniels             =  +0.34      139  |   -0.03 1623 |   +0.36 1092 |  +13.78  556 |  UTEP
1297  Josiah Moore              =  +0.33      148  |   +0.00 1594 |   +0.33 1126 |   -1.79 1682 |  Tulane
1298  Hudson Franz              =  +0.33      155  |   -1.00 2630 |   +1.33  260 |   -4.12 1858 |  Maine
1299  Bryce Quinet              =  +0.33      218  |   +0.40 1136 |   -0.07 1650 |   -2.53 1749 |  Evansville
1300  Mynor Strong              =  +0.33      215  |   -0.08 1683 |   +0.41 1023 |   +0.05 1515 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Christopher Parker        =  +0.33       96  |   -0.75 2445 |   +1.08  408 |   -2.51 1745 |  South Carolina St.
1302  Jordan Clayton            =  +0.33      154  |   +0.21 1366 |   +0.12 1417 |   +4.66 1144 |  Massachusetts
1303  Josiah Johnson            =  +0.32      106  |   -0.76 2450 |   +1.08  409 |   -0.37 1560 |  UC Irvine
1304  Gavin Ripp                =  +0.32      171  |   -0.09 1688 |   +0.42 1022 |   +5.60 1074 |  Pacific
1305  Katrelle Harmon           =  +0.32      142  |   -0.20 1821 |   +0.52  909 |   +9.25  844 |  Creighton
1306  Alex Egbuonu              =  +0.32       78  |   +0.27 1276 |   +0.05 1505 |  +12.21  661 |  Marquette
1307  Josiah Shackelford        =  +0.32      170  |   +1.32  375 |   -1.00 2662 |   +5.73 1064 |  Bowling Green
1308  Tiernan Stynes            =  +0.32       99  |   +0.61  927 |   -0.29 1960 |   -4.18 1863 |  Cal St. Fullerton
1309  Kyle Jorgensen            =  +0.32      194  |   +0.27 1281 |   +0.05 1510 |   +1.81 1374 |  Colorado St.
1310  Josh Ojianwuna            =  +0.31       83  |   +0.66  863 |   -0.35 2030 |   +8.51  900 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Lovro Urbiha              =  +0.31      149  |   +0.45 1085 |   -0.14 1735 |   +9.11  861 |  George Washington
1312  Alex Atkinson             =  +0.31      103  |   -1.35 2857 |   +1.66  147 |   +5.68 1069 |  Towson
1313  Cade Kelderman            =  +0.31      223  |   +0.01 1591 |   +0.31 1164 |   +0.57 1469 |  South Dakota
1314  Jadis Jones               =  +0.31       91  |   -0.34 1966 |   +0.65  763 |  +10.69  752 |  Southern California
1315  Jack Daugherty            =  +0.31       73  |   -0.17 1786 |   +0.49  949 |   +0.29 1495 |  NIU
1316  Xavier Brown              =  +0.31       67  |   +0.08 1515 |   +0.23 1270 |   +7.25  961 |  UNCW
1317  Ace Buckner               =  +0.31      251  |   +1.65  231 |   -1.34 2871 |   +3.90 1205 |  Clemson
1318  Bo Aldridge               =  +0.31      152  |   +0.58  950 |   -0.28 1938 |   -4.02 1851 |  East Texas A&M
1319  Damarion Bonds            =  +0.31      122  |   +0.45 1086 |   -0.15 1752 |   -8.53 2181 |  Alabama St.
1320  Al Amadou                 =  +0.30       69  |   +0.91  649 |   -0.60 2323 |   -9.33 2247 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Daemon Ely                =  +0.30       62  |   +0.17 1408 |   +0.13 1394 |   +2.98 1277 |  North Dakota
1322  Caden Bell                =  +0.30       96  |   -0.18 1788 |   +0.48  957 |   -2.12 1711 |  UTRGV
1323  LJ Smith                  =  +0.30      123  |   +0.24 1331 |   +0.06 1486 |   +8.54  899 |  Ohio St.
1324  Cole Certa                =  +0.30      242  |   +0.72  809 |   -0.42 2109 |   +4.14 1179 |  Clemson
1325  Riley Jacobs              =  +0.30      174  |   +0.38 1168 |   -0.08 1652 |   -8.03 2133 |  UMBC
1326  Vladimir Khryapa          =  +0.30       64  |   -0.04 1629 |   +0.33 1124 |   +2.52 1318 |  UT Martin
1327  Lazar Milosevic           =  +0.30      115  |   +0.56  976 |   -0.27 1926 |   -3.14 1782 |  Longwood
1328  Camden Cerese             =  +0.30       62  |   -0.54 2198 |   +0.84  577 |   -0.03 1533 |  Southern Miss.
1329  Shey Eberwein             =  +0.29      110  |   +0.55  996 |   -0.26 1915 |   +2.31 1337 |  UTSA
1330  Cam Thrower               =  +0.29      113  |   +0.64  888 |   -0.35 2039 |   -1.86 1693 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Trent Sisley              =  +0.29       72  |   +0.46 1077 |   -0.18 1794 |  +13.79  553 |  Indiana
1332  Brad Longcor III          =  +0.29      202  |   +0.42 1115 |   -0.14 1732 |   +4.39 1160 |  Santa Clara
1333  Jaxon Richardson          =  +0.28      110  |   +0.38 1157 |   -0.10 1690 |   +9.28  843 |  Alabama
1334  Andre Mills               =  +0.28      159  |   +0.39 1147 |   -0.11 1706 |   +6.74  992 |  Maryland
1335  Jhett Carter              =  +0.27      106  |   +1.41  336 |   -1.14 2758 |   +1.04 1435 |  Wofford
1336  Christian Williams        =  +0.27      122  |   +0.57  972 |   -0.30 1963 |   -3.61 1816 |  Cal St. Fullerton
1337  Mike Williams III         =  +0.27       77  |   -0.41 2043 |   +0.68  732 |   +1.04 1438 |  Tulsa
1338  Brycen Blaine             =  +0.27      217  |   -1.27 2816 |   +1.54  175 |   +3.84 1210 |  East Carolina
1339  Jayden Dawson             =  +0.27      154  |   +0.01 1583 |   +0.26 1230 |   +4.14 1178 |  Loyola Chicago
1340  Jayden Fort               =  +0.27       62  |   +1.43  328 |   -1.16 2770 |   +2.91 1286 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Caden Powell              =  +0.27      122  |   -0.68 2361 |   +0.95  501 |  +11.45  705 |  Baylor
1342  Malachi Richmond          =  +0.27       96  |   +0.09 1511 |   +0.18 1328 |   -8.34 2162 |  Eastern Wash.
1343  Cole Cloer                =  +0.27      151  |   -0.17 1785 |   +0.44  995 |   +9.77  814 |  Alabama
1344  Filip Borovicanin         =  +0.26      185  |   -0.46 2098 |   +0.72  694 |   +9.96  801 |  Xavier
1345  Cal Liston                =  +0.26       76  |   -0.07 1668 |   +0.33 1130 |   +3.70 1224 |  VMI
1346  Kai Rogers                =  +0.26       95  |   +0.13 1465 |   +0.13 1392 |   +6.61 1001 |  Oklahoma
1347  Afan Trnka                =  +0.26      166  |   -0.22 1847 |   +0.48  952 |   -8.42 2173 |  Southern Ind.
1348  Josiah Sanders            =  +0.26      197  |   -0.75 2444 |   +1.01  466 |   +1.23 1417 |  Colorado
1349  Jackson Crawford          =  +0.26      170  |   +0.13 1457 |   +0.12 1412 |   -2.50 1744 |  Charleston So.
1350  Milhan Charles            =  +0.26       94  |   +0.27 1278 |   -0.01 1572 |   +5.13 1111 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Petar Majstorovic         =  +0.26      143  |   +0.77  763 |   -0.51 2219 |   +0.69 1460 |  Pepperdine
1352  Gabe Cupps                =  +0.26      149  |   -0.24 1863 |   +0.49  940 |   +2.41 1327 |  UIC
1353  Dallis Dillard            =  +0.26      132  |   +0.58  963 |   -0.32 1990 |   -0.91 1608 |  Temple
1354  Jabez Jenkins             =  +0.25      136  |   -0.05 1650 |   +0.31 1168 |   +1.50 1398 |  Belmont
1355  Josh Pickett              =  +0.25      173  |   -0.71 2387 |   +0.96  492 |   -4.86 1912 |  LIU
1356  Nils Cooper               =  +0.25      115  |   -0.40 2025 |   +0.65  771 |   -1.42 1649 |  UC Irvine
1357  Preston Fowler            =  +0.25      169  |   +0.74  795 |   -0.49 2196 |   +5.92 1052 |  James Madison
1358  Shaun Wysocki             =  +0.25      154  |   +0.15 1435 |   +0.10 1448 |   -8.31 2159 |  Denver
1359  Peter Kramer              =  +0.24       98  |   +0.90  658 |   -0.66 2371 |   +3.57 1240 |  Lehigh
1360  Jon Mekonnen              =  +0.24      132  |   +0.84  695 |   -0.60 2321 |   +3.21 1259 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Sammie Yeanay             =  +0.24      128  |   +0.02 1573 |   +0.22 1275 |   +9.32  840 |  California
1362  Malachi Johnson           =  +0.24      165  |   -0.41 2044 |   +0.65  770 |   -8.69 2195 |  Idaho St.
1363  Kerem Konan               =  +0.24      186  |   +0.49 1056 |   -0.25 1907 |   +3.02 1272 |  Duquesne
1364  Kaseem Watson             =  +0.24      222  |   -0.84 2526 |   +1.07  412 |   +4.13 1181 |  East Carolina
1365  Oliver Kanden             =  +0.24       92  |   +1.18  450 |   -0.94 2630 |   -0.09 1537 |  Pepperdine
1366  Kyle Waltz                =  +0.24      113  |   +1.09  502 |   -0.86 2551 |   +6.04 1044 |  Miami (OH)
1367  Mateen Rafiq              =  +0.23      153  |   -0.25 1877 |   +0.48  953 |   +1.26 1415 |  Cornell
1368  Dezdrick Lindsay          =  +0.23      110  |   +0.16 1419 |   +0.07 1474 |   +1.01 1440 |  Kansas St.
1369  Anton Strelnikov          =  +0.23       90  |   +0.03 1564 |   +0.20 1296 |   +3.55 1241 |  Dartmouth
1370  Moussa Konare             =  +0.23       80  |   -0.67 2340 |   +0.90  535 |   +3.90 1206 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Chancellor Perkins        =  +0.23       71  |   +0.45 1093 |   -0.22 1863 |   -3.32 1794 |  Grambling
1372  Justin Moore              =  +0.23      116  |   -0.24 1860 |   +0.47  971 |   -3.80 1836 |  Hofstra
1373  Mantas Kocanas            =  +0.23      100  |   +0.36 1178 |   -0.13 1721 |   +5.99 1047 |  California
1374  Elijah Gertrude           =  +0.23      137  |   +0.23 1348 |   +0.00 1562 |  +13.84  548 |  Virginia
1375  Nolan Winter              =  +0.23      172  |   +0.29 1248 |   -0.06 1634 |   +9.19  855 |  Wisconsin
1376  Rory Hawke                =  +0.23       92  |   +0.98  598 |   -0.75 2458 |  +13.44  580 |  Saint Mary's (CA)
1377  Anthony Parker            =  +0.23      144  |   -0.40 2028 |   +0.62  794 |   -4.96 1917 |  Delaware St.
1378  Will James, Jr.           =  +0.23      125  |   -0.41 2046 |   +0.64  784 |   +0.63 1463 |  Toledo
1379  Brandon Garrison          =  +0.23      140  |   +1.05  540 |   -0.82 2526 |  +10.72  749 |  Alabama
1380  JRob Croy                 =  +0.23      137  |   +0.71  813 |   -0.49 2192 |  +13.32  589 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Kalen Garry               =  +0.22       73  |   -0.64 2312 |   +0.87  558 |   +1.10 1429 |  South Dakota St.
1382  Sash Gavalyugov           =  +0.22      226  |   +0.61  928 |   -0.38 2077 |   +4.32 1165 |  Santa Clara
1383  Dylan Ducommun            =  +0.22      125  |   -0.14 1750 |   +0.36 1083 |   -5.82 1985 |  Buffalo
1384  Tre Powell                =  +0.22       85  |   +0.89  669 |   -0.67 2385 |   -8.64 2193 |  Alabama St.
1385  Abdramane Siby            =  +0.22       90  |   +0.60  933 |   -0.38 2073 |  +10.82  742 |  Syracuse
1386  Levi Ball                 =  +0.22      153  |   -0.03 1624 |   +0.24 1249 |   +2.63 1308 |  Kennesaw St.
1387  Jayce Nathaniel           =  +0.22      120  |   -0.19 1803 |   +0.40 1041 |   +0.65 1461 |  UIC
1388  Kevon Vanderhorst         =  +0.22      245  |   -1.29 2834 |   +1.51  183 |   -0.93 1610 |  Iona
1389  Camarion Bead             =  +0.21       61  |   +0.28 1263 |   -0.07 1641 |   -4.47 1887 |  Central Ark.
1390  Jaden Slaughter           =  +0.21      123  |   +0.73  799 |   -0.52 2232 |   -2.13 1712 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Joe Sayler                =  +0.21      164  |   +0.65  879 |   -0.44 2147 |   +2.66 1307 |  South Dakota St.
1392  Joseph Hunter             =  +0.21       95  |   +0.15 1433 |   +0.06 1490 |  -15.52 2615 |  Southern U.
1393  Benjamin Thornbrue        =  +0.21      136  |   -0.36 1984 |   +0.57  843 |   -1.18 1633 |  Bradley
1394  Cooper Noard              =  +0.21      180  |   +0.73  800 |   -0.52 2237 |   +0.55 1472 |  Samford
1395  Yoav Vitlem               =  +0.20      188  |   -0.85 2533 |   +1.05  422 |   +3.81 1214 |  San Francisco
1396  Antonio Dorn              =  +0.20       60  |   +0.25 1316 |   -0.04 1613 |  +13.84  549 |  Wake Forest
1397  Eric Parnell              =  +0.20      108  |   +0.75  785 |   -0.55 2256 |   +4.68 1143 |  Georgia St.
1398  David Wilson              =  +0.20      127  |   -0.06 1659 |   +0.26 1227 |   -8.40 2171 |  SIUE
1399  Omer Mayer                =  +0.20      106  |   -0.88 2554 |   +1.08  407 |   +6.42 1012 |  Purdue
1400  Michael Belle             =  +0.20      113  |   +0.42 1122 |   -0.22 1858 |   +3.54 1242 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Dillon Tingler            =  +0.20       98  |   +0.55  988 |   -0.36 2041 |   +0.93 1442 |  Drexel
1402  Mikhail Pocknett          =  +0.20      139  |   +0.30 1240 |   -0.10 1687 |  -14.75 2579 |  Gardner-Webb
1403  Lathan Sommerville        =  +0.20      112  |   +0.13 1458 |   +0.06 1482 |   +6.11 1036 |  Washington
1404  Matt Dann                 =  +0.20       57  |   +0.09 1510 |   +0.11 1432 |   -7.42 2087 |  Sam Houston
1405  Mari Jordan               =  +0.20      136  |   +0.63  900 |   -0.43 2133 |  -10.57 2331 |  Bethune-Cookman
1406  Ivan Juric                =  +0.20      199  |   +0.38 1165 |   -0.18 1799 |   +8.15  916 |  Penn St.
1407  Victory Onuetu            =  +0.20       88  |   -1.14 2739 |   +1.34  253 |   +9.81  810 |  Wisconsin
1408  Caleb Sanders             =  +0.20      173  |   +1.30  387 |   -1.10 2734 |   +1.35 1408 |  Tennessee Tech
1409  Jarred Hall               =  +0.19       97  |   +0.68  851 |   -0.48 2188 |   +1.04 1437 |  Middle Tenn.
1410  Larry Johnson             =  +0.19       95  |   +0.45 1094 |   -0.26 1916 |   -3.80 1835 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Elijah Duval              =  +0.19      142  |   +0.31 1229 |   -0.13 1719 |   +3.03 1271 |  UAB
1412  Jaden Jackson             =  +0.19      244  |   +0.52 1022 |   -0.33 2008 |   +2.66 1306 |  Georgia St.
1413  Mike Broxton jr           =  +0.19       87  |   +0.51 1028 |   -0.32 1994 |   +2.70 1301 |  UTSA
1414  Jahvin Carter             =  +0.19      212  |   +0.71  819 |   -0.52 2235 |   +0.22 1500 |  Middle Tenn.
1415  Mike Evbagharu            =  +0.19      116  |   +0.76  775 |   -0.57 2285 |   -7.22 2070 |  North Ala.
1416  Brian Harris              =  +0.18       79  |   -0.06 1664 |   +0.25 1243 |   -1.53 1659 |  South Carolina St.
1417  Aaron Bradshaw            =  +0.18       81  |   -0.23 1853 |   +0.41 1032 |  -11.87 2399 |  Tennessee St.
1418  Aidan McDowell            =  +0.17      191  |   -0.12 1719 |   +0.29 1197 |   -6.05 1999 |  Sam Houston
1419  Nigel James Jr.           =  +0.17      169  |   -1.80 3018 |   +1.97   74 |   +8.55  898 |  Marquette
1420  Tyran Mason               =  +0.17      135  |   -0.78 2467 |   +0.95  503 |   -1.48 1655 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Conrad Martinez           =  +0.16       89  |   -0.16 1763 |   +0.32 1150 |   +8.98  872 |  High Point
1422  Marcus McDonald           =  +0.16       80  |   -0.21 1836 |   +0.38 1066 |  -11.53 2381 |  LSU New Orleans
1423  Dontrez Williams          =  +0.16      171  |   +0.13 1463 |   +0.04 1522 |   +1.35 1409 |  UNLV
1424  Frank Oguche              =  +0.16      125  |   +0.56  980 |   -0.40 2088 |   +2.53 1316 |  Charlotte
1425  Aaron Clark               =  +0.16      172  |   +0.50 1039 |   -0.34 2026 |   -1.81 1684 |  Little Rock
1426  Ethan Taylor              =  +0.16       81  |   -0.19 1814 |   +0.35 1100 |  +11.34  710 |  Michigan St.
1427  Gasper Kocevar            =  +0.16       66  |   -0.17 1782 |   +0.33 1127 |   +3.63 1231 |  Howard
1428  Saxton Simley             =  +0.16       81  |   -0.18 1787 |   +0.33 1125 |   +1.45 1403 |  N.C. A&T
1429  Kaden Cooper              =  +0.16      123  |   +0.25 1308 |   -0.10 1685 |   +6.47 1010 |  East Carolina
1430  Amire Robinson            =  +0.15       68  |   +0.16 1418 |   -0.01 1566 |   -2.80 1763 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  BJ Ranson                 =  +0.15      194  |   -0.36 1981 |   +0.51  923 |   +4.76 1136 |  Saint Joseph's
1432  Roi Behar                 =  +0.15      176  |   -0.73 2410 |   +0.88  549 |   -5.72 1979 |  Bryant
1433  Liutauras Lelevicius      =  +0.15      200  |   +0.82  713 |   -0.67 2389 |   +4.16 1174 |  Clemson
1434  Andrew Meadow             =  +0.15      126  |   +0.80  742 |   -0.65 2364 |   +4.99 1119 |  Oregon
1435  Josh Ahayere              =  +0.15      106  |   +0.67  859 |   -0.52 2233 |   -7.29 2078 |  Colgate
1436  Khaafiq Myers             =  +0.15      203  |   -0.10 1704 |   +0.25 1239 |   +4.51 1154 |  Saint Joseph's
1437  Sean Logan                =  +0.15      182  |   -1.23 2794 |   +1.38  232 |   +5.07 1115 |  Saint Joseph's
1438  Rykan Woo                 =  +0.15       74  |   -0.04 1632 |   +0.18 1322 |   +1.57 1394 |  Brown
1439  Carl Daughtery Jr.        =  +0.14      144  |   +0.45 1101 |   -0.30 1967 |   -0.78 1598 |  Kansas City
1440  Joson Sanon               =  +0.14      109  |   +0.57  968 |   -0.43 2119 |   +7.87  933 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Jamie Kaiser, Jr.         =  +0.14      214  |   -0.09 1694 |   +0.24 1258 |   +2.04 1357 |  Richmond
1442  Malchiah Marable          =  +0.14       93  |   -0.45 2092 |   +0.60  821 |   -4.28 1870 |  Central Ark.
1443  Jerry Ashley Jr.          =  +0.14      153  |   +0.35 1188 |   -0.20 1838 |   -4.36 1879 |  Navy
1444  Jalen Kampen              =  +0.14      127  |   +0.75  778 |   -0.61 2333 |   -2.48 1741 |  Central Mich.
1445  Danny Delgardo III        =  +0.14      138  |   -0.56 2216 |   +0.70  713 |   +0.29 1496 |  N.C. A&T
1446  Cale Barclay              =  +0.14      131  |   +0.49 1049 |   -0.35 2040 |  -10.44 2319 |  Southern Utah
1447  Torrey Brooks Jr          =  +0.14      103  |   -0.40 2026 |   +0.54  898 |   -7.74 2117 |  Monmouth
1448  Ty Pence                  =  +0.14      160  |   -0.58 2239 |   +0.72  696 |   +4.48 1156 |  Akron
1449  Dallas Hobbs              =  +0.14      143  |   +0.38 1156 |   -0.25 1906 |   -0.49 1572 |  Rice
1450  Edir Ortiz                =  +0.13      100  |   +0.24 1324 |   -0.11 1700 |   -1.67 1672 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Fynn Lastring             =  +0.13       90  |   +0.29 1243 |   -0.17 1775 |   +3.63 1230 |  New Mexico
1452  Joshua Skinner            =  +0.13      105  |   -0.77 2459 |   +0.90  536 |   -6.42 2025 |  LIU
1453  Devon Pryor               =  +0.13      123  |   -0.11 1712 |   +0.24 1260 |   -1.59 1664 |  UTRGV
1454  Will McClendon            =  +0.13      118  |   +0.18 1402 |   -0.05 1624 |   +1.66 1386 |  Pepperdine
1455  Manasseh Stackhouse       =  +0.13      117  |   +0.76  770 |   -0.63 2349 |   +2.60 1309 |  IU Indy
1456  Papa Amadou Kante         =  +0.13      115  |   +0.15 1430 |   -0.03 1592 |   -2.28 1726 |  Little Rock
1457  Malik Mack                =  +0.13      242  |   +0.23 1345 |   -0.10 1691 |   +3.13 1261 |  Providence
1458  RJ Nance                  =  +0.12      133  |   -0.92 2578 |   +1.04  429 |   -1.81 1685 |  Portland
1459  Wei Lin                   =  +0.12       99  |   +0.71  821 |   -0.59 2299 |   +5.27 1098 |  Oregon
1460  Luka Savanovic            =  +0.12       69  |   +0.66  864 |   -0.54 2253 |   -2.22 1719 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Elijah Flowers            =  +0.12       79  |   -0.30 1927 |   +0.42 1021 |   -5.61 1973 |  Holy Cross
1462  Darryl Simmons II         =  +0.12       64  |   +0.26 1290 |   -0.15 1751 |  +12.59  625 |  Villanova
1463  Dwayne Aristode           =  +0.12       79  |   +0.79  745 |   -0.68 2391 |   +4.16 1175 |  Oregon
1464  Latief Lorenzano-White    =  +0.11      168  |   +0.06 1530 |   +0.06 1493 |   -0.64 1585 |  Drexel
1465  Jaden Johnson             =  +0.11      142  |   +1.35  359 |   -1.24 2822 |   -2.72 1759 |  La Salle
1466  Deng Deng                 =  +0.11       62  |   +0.49 1052 |   -0.38 2071 |   +1.20 1420 |  Utah Valley
1467  Gavin Headings            =  +0.11       96  |   +0.67  856 |   -0.56 2272 |   -6.10 2003 |  Cleveland St.
1468  Aleks Szymczyk            =  +0.11       66  |   +0.00 1596 |   +0.11 1437 |   +3.63 1229 |  UC Davis
1469  Niko Bundalo              =  +0.11      101  |   -0.68 2363 |   +0.79  622 |   +1.20 1421 |  UT Arlington
1470  Owen Bronston, Jr.        =  +0.11       85  |   +0.56  973 |   -0.46 2169 |   -6.04 1998 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Markus Pastorcic-Straun   =  +0.11       97  |   +0.51 1035 |   -0.40 2092 |   +3.34 1252 |  IU Indy
1472  Dellquan Warren           =  +0.11       81  |   +1.04  548 |   -0.93 2621 |   -4.07 1854 |  McNeese
1473  Nyk Lewis                 =  +0.11      207  |   +0.33 1215 |   -0.22 1861 |   +3.93 1203 |  VCU
1474  Courtland Muldrew         =  +0.11       87  |   -0.47 2106 |   +0.57  847 |  +10.09  794 |  Georgia Tech
1475  Shane Cherry              =  +0.10      139  |   +0.34 1192 |   -0.24 1888 |   -6.23 2015 |  Mercer
1476  Alex Godley               =  +0.10      130  |   +0.46 1079 |   -0.36 2045 |   -3.48 1807 |  West Florida
1477  Jonas Boulefaa            =  +0.10       88  |   +0.77  761 |   -0.67 2379 |   +9.50  825 |  Murray St.
1478  Justin Johnson            =  +0.10      178  |   -0.76 2449 |   +0.86  565 |   -6.73 2042 |  LIU
1479  Josh Jones                =  +0.10      140  |   -0.45 2089 |   +0.55  877 |   +0.30 1494 |  North Dakota
1480  Kaleb Banks               =  +0.10      100  |   -0.33 1956 |   +0.43 1003 |   +0.45 1483 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Jaylen Fenner             =  +0.10      197  |   -0.45 2083 |   +0.55  886 |   +5.89 1055 |  Louisiana Tech
1482  Jonathan Moss             =  +0.10       70  |   -0.66 2333 |   +0.76  642 |   -0.98 1619 |  App State
1483  Triston Wilson            =  +0.10      165  |   +0.58  956 |   -0.49 2190 |   -9.65 2270 |  Presbyterian
1484  KJ Martin Jr.             =  +0.09      138  |   +0.67  857 |   -0.57 2287 |   +4.82 1128 |  San Jose St.
1485  Xander Alarie             =  +0.09       85  |   -1.25 2802 |   +1.34  252 |   +0.54 1475 |  Bradley
1486  Devyn Martin              =  +0.09       92  |   -0.27 1906 |   +0.36 1084 |   -1.39 1647 |  Lipscomb
1487  Jack Collins              =  +0.09      166  |   -0.31 1935 |   +0.40 1038 |  -11.07 2362 |  Monmouth
1488  Michael Walz              =  +0.09      144  |   -0.20 1822 |   +0.29 1190 |   +3.46 1249 |  Charlotte
1489  Roddie Anderson III       =  +0.09      157  |   +0.29 1242 |   -0.20 1835 |   +4.83 1125 |  Seton Hall
1490  Adam Oumiddoch            =  +0.09      102  |   +0.83  706 |   -0.74 2449 |  +10.36  781 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Leif Moeller              =  +0.09      194  |   -0.15 1762 |   +0.25 1247 |   +9.68  820 |  UTEP
1492  Johnny Kinziger           =  +0.09      217  |   +0.95  624 |   -0.86 2553 |   -3.36 1796 |  Illinois St.
1493  Davaughn Hueitt           =  +0.09       61  |   -0.16 1769 |   +0.25 1236 |   +0.12 1507 |  South Alabama
1494  Max Pikaar                =  +0.09      184  |   +0.75  780 |   -0.67 2378 |   +1.09 1430 |  Southern Ill.
1495  Taye Moore                =  +0.09       90  |   -0.89 2559 |   +0.98  484 |   -1.25 1638 |  Western Ill.
1496  Kelvin Odih               =  +0.09      118  |   -0.33 1957 |   +0.42 1017 |   +2.75 1296 |  Fordham
1497  Luke Hunger               =  +0.09      121  |   +1.02  570 |   -0.93 2617 |  +11.35  709 |  Boston College
1498  Junjie Wang               =  +0.09      134  |   -0.52 2166 |   +0.60  815 |   +4.24 1171 |  Massachusetts
1499  Emanuel Richards          =  +0.09      128  |   -0.24 1869 |   +0.33 1132 |   +2.51 1319 |  Eastern Mich.
1500  Melvin Bell Jr.           =  +0.08      146  |   -0.49 2142 |   +0.58  841 |   -4.56 1894 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Sheek Pearson             =  +0.08       68  |   +0.11 1473 |   -0.03 1598 |   +5.48 1083 |  Saint Louis
1502  Jake West                 =  +0.08      222  |   +0.78  752 |   -0.70 2412 |   +2.91 1285 |  Northwestern
1503  Amar Amkou                =  +0.08       67  |   -1.02 2651 |   +1.10  397 |   -0.87 1605 |  North Texas
1504  Jaiden Martin             =  +0.08      107  |   +0.29 1244 |   -0.21 1846 |   +0.07 1513 |  Eastern Mich.
1505  Luca Ace-Nasteski         =  +0.08       83  |   +0.06 1528 |   +0.02 1540 |   -4.30 1872 |  Harvard
1506  David Simonovic           =  +0.08      162  |   +0.58  955 |   -0.50 2211 |   -1.55 1662 |  Drexel
1507  Charlie Dimmock           =  +0.08       68  |   +0.19 1387 |   -0.11 1703 |   -6.28 2021 |  Denver
1508  Abdullah Ahmed            =  +0.07       81  |   -1.40 2882 |   +1.47  191 |   +3.63 1233 |  Massachusetts
1509  Vasileious Pourlidas      =  +0.07       72  |   +0.06 1531 |   +0.02 1543 |   +1.69 1383 |  N.C. A&T
1510  Karter Knox               =  +0.07      139  |   +0.48 1062 |   -0.41 2095 |   +3.89 1207 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jace Posey                =  +0.07      127  |   +0.26 1291 |   -0.19 1816 |   -1.61 1667 |  UTRGV
1512  Morris Ugusuk             =  +0.07      108  |   +1.29  391 |   -1.21 2803 |   -0.37 1561 |  Stony Brook
1513  Jabri Fitzpatrick         =  +0.07      150  |   +0.51 1032 |   -0.44 2144 |   +1.60 1391 |  Eastern Mich.
1514  James O'Donnell           =  +0.07       99  |   -0.16 1765 |   +0.23 1271 |   -2.00 1701 |  Portland
1515  Evan Stinson              =  +0.07      115  |   +0.04 1548 |   +0.03 1528 |   +4.16 1176 |  Stanford
1516  Jayson Peterson           =  +0.07      108  |   -0.58 2232 |   +0.65  776 |   +2.21 1344 |  UTSA
1517  Martay Barnes             =  +0.07       79  |   +0.17 1403 |   -0.11 1695 |  +15.81  439 |  Florida St.
1518  Tey Barbour               =  +0.07      189  |   +1.10  496 |   -1.03 2681 |   -4.40 1882 |  Harvard
1519  Brenden Moss              =  +0.07       69  |   +0.00 1595 |   +0.06 1487 |   -5.49 1955 |  Kent St.
1520  Alex Constanza            =  +0.06       96  |   +0.64  887 |   -0.58 2292 |   +0.51 1479 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Tony Duckett              =  +0.06      159  |   +0.19 1392 |   -0.12 1714 |   -1.78 1681 |  UC Riverside
1522  Khalil London             =  +0.06      144  |   +0.55  989 |   -0.49 2197 |  -16.93 2679 |  ULM
1523  Sherman Weatherspoon IV   =  +0.06       61  |   +0.10 1501 |   -0.03 1600 |   +3.05 1265 |  Utah Valley
1524  Zack Davidson             =  +0.06      136  |   +0.11 1480 |   -0.05 1619 |   +2.43 1325 |  Hawaii
1525  Cole Crissman             =  +0.06       77  |   -0.68 2365 |   +0.74  665 |   -0.56 1578 |  Ga. Southern
1526  Amael L'Etang             =  +0.06      169  |   +0.44 1107 |   -0.38 2076 |   +3.93 1204 |  Dayton
1527  Adante’ Holiman           =  +0.06      143  |   +0.75  790 |   -0.69 2402 |   +6.28 1023 |  Old Dominion
1528  Nick Townsend             =  +0.06      259  |   +0.20 1374 |   -0.14 1734 |   +5.79 1061 |  Stanford
1529  Assane Diop               =  +0.06      174  |   +0.39 1148 |   -0.33 2009 |   -0.27 1548 |  Kansas City
1530  Chad Moodie               =  +0.06      161  |   +0.08 1514 |   -0.02 1588 |   +0.02 1517 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Ryan Blount               =  +0.06       99  |   -0.42 2051 |   +0.48  959 |   -5.65 1977 |  Tulane
1532  Ryan Curry                =  +0.06      219  |   -0.25 1885 |   +0.31 1161 |   -5.42 1951 |  Army West Point
1533  Louis Hutchinson          =  +0.05      104  |   -0.21 1839 |   +0.27 1219 |  -11.98 2407 |  West Ga.
1534  Malick Diallo             =  +0.05       91  |   -0.83 2520 |   +0.88  545 |   +1.92 1365 |  Loyola Chicago
1535  Hamoudy Mashhour          =  +0.05      112  |   -0.00 1597 |   +0.05 1500 |  -13.96 2535 |  Oakland
1536  Chaze Harris              =  +0.05      122  |   +0.21 1364 |   -0.16 1764 |   +0.79 1451 |  Charlotte
1537  Bruce Branch III          =  +0.05      227  |   -0.37 1994 |   +0.42 1009 |   +9.43  831 |  BYU
1538  Guillaume Grotzinger      =  +0.05      175  |   -0.04 1633 |   +0.09 1460 |   +2.69 1303 |  Loyola Chicago
1539  Elías Pálsson             =  +0.05       74  |   +0.21 1362 |   -0.16 1769 |  -11.10 2365 |  Detroit Mercy
1540  Darius Washington III     =  +0.05      157  |   -0.27 1909 |   +0.32 1141 |   -7.62 2107 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Isaiah Miranda            =  +0.05       83  |   -0.53 2177 |   +0.57  842 |  -11.02 2358 |  Grambling
1542  Josiah LeGree             =  +0.04      107  |   +0.58  954 |   -0.54 2249 |   +0.80 1449 |  UTSA
1543  JJ Gray                   =  +0.04      118  |   +0.42 1117 |   -0.38 2070 |   -8.94 2220 |  Long Beach St.
1544  Jacob Meyer               =  +0.04      240  |   +0.04 1555 |   +0.01 1557 |   +2.21 1346 |  Georgia St.
1545  Brandon Jennings          =  +0.04      173  |   +1.04  555 |   -1.00 2658 |   +1.97 1363 |  VCU
1546  Will Shaver               =  +0.04      130  |   +0.06 1529 |   -0.02 1573 |   +0.42 1490 |  Samford
1547  Julius Thedford           =  +0.04       89  |   +0.15 1434 |   -0.11 1702 |   +3.83 1212 |  Memphis
1548  Ian Inman                 =  +0.04      162  |   -0.21 1838 |   +0.25 1238 |   +1.17 1424 |  Colorado
1549  Jaden Tengan              =  +0.04      186  |   +1.30  386 |   -1.26 2833 |   -7.78 2119 |  Long Beach St.
1550  Bo Ogden                  =  +0.04       81  |   -0.08 1674 |   +0.11 1431 |  +20.60  249 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Tyus Parrish-Tillman      =  +0.04      174  |   -0.69 2371 |   +0.72  693 |   -1.37 1645 |  UC Riverside
1552  Sean Cusano               =  +0.04       85  |   +0.63  908 |   -0.59 2303 |   +0.78 1452 |  Chattanooga
1553  Dante Censori-Hercules    =  +0.04      113  |   -0.47 2113 |   +0.50  928 |   -2.08 1705 |  Portland
1554  Michael Eley              =  +0.03      140  |   -0.67 2343 |   +0.70  711 |  -14.60 2566 |  Prairie View
1555  Jason Singleton           =  +0.03      138  |   +0.18 1397 |   -0.15 1759 |   -3.86 1841 |  Harvard
1556  Avery Thomas II           =  +0.03      146  |   +0.04 1543 |   -0.02 1575 |   +0.27 1497 |  Kennesaw St.
1557  Gioacchino Panzini        =  +0.03       70  |   -0.37 1998 |   +0.40 1040 |   +0.57 1471 |  Cornell
1558  Kareem Watson             =  +0.03      112  |   -0.25 1880 |   +0.28 1212 |  -16.16 2637 |  Wagner
1559  Tiger Cuff                =  +0.03       82  |   -0.71 2393 |   +0.73  671 |   +1.89 1369 |  Hawaii
1560  Je'Shawn Stevenson        =  +0.02      134  |   +0.45 1084 |   -0.43 2123 |   +0.11 1510 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Tianhao (Howie) Wu        =  +0.02       65  |   +0.38 1155 |   -0.36 2050 |  -17.49 2703 |  Mississippi Val.
1562  Mason Blazer              =  +0.02      133  |   +0.37 1171 |   -0.35 2034 |   +2.70 1302 |  FIU
1563  Misha Bednostin           =  +0.02       72  |   -0.44 2077 |   +0.47  970 |   -9.52 2260 |  Lafayette
1564  Erwann Bussing            =  +0.02      100  |   -0.31 1937 |   +0.34 1117 |   -0.81 1601 |  UAlbany
1565  Kendyl Sanders            =  +0.02       66  |   +0.34 1202 |   -0.31 1983 |   +7.16  965 |  Mississippi St.
1566  Noah Mendy                =  +0.02      147  |   -0.14 1745 |   +0.16 1353 |   +4.28 1169 |  FIU
1567  Dace Pleasant             =  +0.02       78  |   -1.10 2698 |   +1.12  374 |   -9.02 2229 |  Omaha
1568  Makuei Riek               =  +0.02      150  |   -1.08 2682 |   +1.10  395 |   -1.60 1666 |  Evansville
1569  Paul Jones III            =  +0.02      131  |   -0.12 1718 |   +0.14 1391 |   +4.01 1190 |  James Madison
1570  Eli Pippins               =  +0.02      140  |   -0.18 1796 |   +0.21 1294 |  -18.94 2757 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Pape N'Diaye              =  +0.02       89  |   -0.54 2196 |   +0.56  861 |   -0.84 1603 |  Kansas St.
1572  Mike Price                =  +0.02      197  |   +1.31  378 |   -1.29 2845 |  -11.55 2382 |  Chicago St.
1573  Zoom Diallo               =  +0.02      166  |   -0.00 1599 |   +0.02 1544 |   +2.95 1281 |  Kentucky
1574  Trey Brown                =  +0.02      145  |   -1.13 2725 |   +1.14  359 |  -10.21 2308 |  N.C. Central
1575  Bryce Ruglass Dortch      =  +0.02       84  |   -0.40 2035 |   +0.42 1019 |   +7.25  960 |  Notre Dame
1576  Chidi Chiakwelu           =  +0.01      115  |   +0.26 1295 |   -0.25 1905 |   -8.59 2187 |  Presbyterian
1577  Filip Malesevic           =  +0.01       77  |   +0.58  962 |   -0.56 2279 |  +12.37  645 |  Arizona St.
1578  Mister Dean               =  +0.01       62  |   -0.48 2134 |   +0.49  936 |   -5.25 1935 |  UCF
1579  Oskar Stumer              =  +0.01      121  |   -0.04 1637 |   +0.05 1501 |   -8.93 2217 |  Denver
1580  Jamarion Batemon          =  +0.01      152  |   -0.04 1634 |   +0.05 1506 |   +8.70  889 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Cole McCormick            =  +0.01      138  |   +0.03 1558 |   -0.02 1585 |   -5.13 1924 |  Central Ark.
1582  Isaiah Buckley            =  +0.01       56  |   -1.14 2737 |   +1.15  355 |   -9.73 2274 |  N.C. Central
1583  Thomas Bassong            =  +0.01      147  |   -0.48 2135 |   +0.49  939 |   +6.59 1004 |  Mississippi St.
1584  Nedas Raupelis            =  +0.01      127  |   +0.24 1321 |   -0.24 1886 |   +9.29  842 |  Rhode Island
1585  Sano Rutatika             =  +0.01      120  |   +0.46 1078 |   -0.45 2167 |   -2.10 1710 |  West Florida
1586  Jeremiah Quigley          =  +0.01      222  |   -0.12 1727 |   +0.13 1398 |   -1.13 1628 |  Binghamton
1587  Chad Cook                 =  +0.01       87  |   -1.41 2889 |   +1.42  219 |   +0.46 1482 |  Richmond
1588  Jaden Bailes              =  +0.01       95  |   -0.12 1725 |   +0.13 1407 |   +5.48 1082 |  Seattle U
1589  Ethan Simmon              =  +0.01       68  |   -1.13 2722 |   +1.13  368 |   -0.32 1554 |  Stony Brook
1590  Mathieu Grujicic          =  +0.00      136  |   -0.10 1700 |   +0.10 1446 |   -7.39 2083 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Jaylen Colon              =  +0.00      223  |   -0.04 1635 |   +0.04 1516 |   -0.25 1546 |  App State
1592  Veniamin Abosi            =  +0.00      100  |   -1.20 2772 |   +1.20  322 |   +5.70 1067 |  UC Davis
1593  JaVaughn Hannah           =  +0.00      217  |   +0.57  969 |   -0.57 2283 |   +4.78 1132 |  San Jose St.
1594  Luke Laczkowski           =  +0.00       67  |   -0.05 1644 |   +0.05 1504 |   +2.42 1326 |  Saint Louis
1595  Boden Williams            =  +0.00      180  |   +0.13 1459 |   -0.13 1727 |   -6.49 2030 |  Oral Roberts
1596  Tan Yildizoglu            =  -0.00      169  |   +0.15 1432 |   -0.15 1761 |   +1.70 1382 |  Siena
1597  Ethan Croley              =  -0.00      177  |   +1.22  426 |   -1.22 2807 |   -4.45 1886 |  Jacksonville St.
1598  Jarne Elouna Eyenga       =  -0.00       82  |   +1.04  547 |   -1.04 2690 |   -1.78 1680 |  Rice
1599  Chendall Weaver           =  -0.00       80  |   +0.76  767 |   -0.77 2469 |   +4.80 1131 |  Houston
1600  Devin Brown               =  -0.00       75  |   -0.87 2545 |   +0.86  561 |   -0.65 1586 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Oskar Giltay              =  -0.00      101  |   -0.65 2319 |   +0.65  773 |   +4.75 1137 |  UConn
1602  Francis Chukwudebelu      =  -0.00       73  |   -0.33 1948 |   +0.32 1148 |   +2.73 1299 |  Santa Clara
1603  Quinn Costello            =  -0.01      168  |   +0.70  828 |   -0.71 2418 |   -0.73 1592 |  Michigan
1604  Simeon Wilcher            =  -0.01      150  |   -0.66 2335 |   +0.66  761 |   +5.55 1077 |  Seton Hall
1605  Beau Billingsley          =  -0.01       70  |   -0.66 2326 |   +0.65  769 |  -10.89 2349 |  A&M-Corpus Christi
1606  JJ Kelly                  =  -0.01      150  |   -0.38 2008 |   +0.37 1078 |   +1.90 1368 |  UTSA
1607  Jaxson Ford               =  -0.02       92  |   -0.76 2452 |   +0.74  659 |   -4.43 1885 |  East Texas A&M
1608  Julian Bowie              =  -0.02       68  |   +0.42 1121 |   -0.43 2131 |   +2.08 1355 |  Boise St.
1609  Anthony Thompson          =  -0.02      137  |   -0.18 1797 |   +0.17 1344 |   +6.36 1016 |  Ohio St.
1610  Tijan Saine Jr.           =  -0.02      198  |   +0.08 1516 |   -0.10 1684 |   +3.24 1258 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Brendan Coyle             =  -0.02      213  |   +0.34 1190 |   -0.36 2054 |   +0.61 1464 |  Siena
1612  Eren Banks                =  -0.03      178  |   +0.14 1447 |   -0.17 1784 |   +0.00 1526 |  App State
1613  Braydon Hawthorne         =  -0.03       91  |   +0.48 1068 |   -0.51 2215 |   +3.89 1208 |  Kentucky
1614  Isaiah Walter             =  -0.03      128  |   -0.26 1894 |   +0.23 1267 |   +1.26 1416 |  UMass Lowell
1615  Noah Feddersen            =  -0.03      200  |   -0.36 1982 |   +0.33 1136 |   -0.01 1528 |  Colorado
1616  Kennedy Okpara            =  -0.03       70  |   +0.33 1213 |   -0.36 2052 |   -2.21 1718 |  Lipscomb
1617  Kevin Overton             =  -0.03      141  |   -0.72 2401 |   +0.68  729 |   +3.98 1198 |  Auburn
1618  Josiah Dotzler            =  -0.03      196  |   +0.66  860 |   -0.70 2408 |   +0.47 1481 |  South Dakota
1619  Bryce Ford                =  -0.03      101  |   +0.76  769 |   -0.80 2502 |   +9.11  862 |  Arizona St.
1620  Tristan Thompson          =  -0.04      156  |   -0.58 2235 |   +0.54  891 |   -8.71 2198 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Isaiah Langham            =  -0.04      131  |   +0.14 1453 |   -0.17 1791 |   -1.16 1630 |  Brown
1622  Terron Garrett            =  -0.04      113  |   +0.56  987 |   -0.59 2308 |   +1.82 1372 |  Valparaiso
1623  Derek Rollins             =  -0.04       83  |   +0.19 1383 |   -0.23 1879 |  -10.55 2328 |  Lindenwood
1624  Sebastian Mack            =  -0.04      229  |   +0.47 1070 |   -0.52 2230 |   -0.66 1587 |  UNLV
1625  EJ Vernon                 =  -0.04      103  |   -0.74 2434 |   +0.70  712 |   +1.92 1366 |  Boston U.
1626  Martin Giant              =  -0.04       60  |   +0.66  865 |   -0.70 2415 |   -5.11 1923 |  UNC Greensboro
1627  Korbin Dixon              =  -0.04       66  |   -0.39 2021 |   +0.35 1102 |   -1.84 1691 |  Elon
1628  Jamal Sumlin              =  -0.04      129  |   +0.18 1399 |   -0.22 1868 |   -6.54 2033 |  Kent St.
1629  Howie Keene               =  -0.04      141  |   -0.42 2050 |   +0.37 1070 |   -3.49 1809 |  Montana St.
1630  Chansey Willis Jr.        =  -0.05      150  |   +0.22 1353 |   -0.27 1924 |   -6.13 2004 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Pace Prosser              =  -0.05      267  |   +1.02  565 |   -1.07 2712 |   +1.07 1432 |  Siena
1632  Yaroslav Nikonov          =  -0.05      205  |   +0.03 1562 |   -0.08 1658 |   -8.00 2131 |  Portland St.
1633  Jalen Langsy              =  -0.05      266  |   +0.44 1104 |   -0.50 2203 |   +0.04 1516 |  South Alabama
1634  Sam Donald                =  -0.05      240  |   +1.21  432 |   -1.26 2830 |   -7.68 2113 |  Bellarmine
1635  Sawyer Dotson             =  -0.06       81  |   -0.40 2023 |   +0.34 1113 |  -10.97 2354 |  Lipscomb
1636  James Graham              =  -0.06      179  |   -0.09 1696 |   +0.04 1520 |   +0.18 1504 |  Alabama A&M
1637  Hudson Ward               =  -0.06      130  |   +0.90  656 |   -0.96 2642 |   -4.89 1915 |  Idaho
1638  Josh Pascarelli           =  -0.06      242  |   +0.53 1016 |   -0.59 2301 |   -0.62 1582 |  Colorado St.
1639  Alton Hamilton IV         =  -0.06      172  |   -0.47 2110 |   +0.41 1036 |  -10.09 2301 |  Eastern Wash.
1640  Demarion Burch            =  -0.06       70  |   +0.14 1450 |   -0.20 1830 |  -10.45 2321 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kaleb Glenn               =  -0.06      103  |   -1.13 2724 |   +1.06  418 |  +10.48  769 |  Michigan St.
1642  Jaiden Glover-Toscano     =  -0.06      180  |   -0.66 2329 |   +0.60  820 |   +5.80 1060 |  Saint Joseph's
1643  Quentin Heady             =  -0.06      106  |   +1.23  415 |   -1.30 2850 |  -12.33 2425 |  Bethune-Cookman
1644  AJ Casey                  =  -0.06      105  |   +0.07 1518 |   -0.13 1729 |   +0.86 1446 |  Evansville
1645  Josh Smith                =  -0.06      128  |   +0.42 1125 |   -0.48 2184 |  -10.17 2306 |  Southern Ind.
1646  Jaden Daughtry            =  -0.07       98  |   +0.39 1151 |   -0.45 2166 |   -0.79 1599 |  Stony Brook
1647  Tim Franks                =  -0.07      178  |   +0.12 1467 |   -0.19 1820 |   +1.33 1411 |  St. Thomas (MN)
1648  Tayeshaun Smith           =  -0.07       83  |   -0.31 1931 |   +0.24 1256 |   -7.11 2064 |  Western Caro.
1649  Tyrell Ward               =  -0.07       64  |   -0.27 1898 |   +0.20 1308 |   +3.12 1263 |  VCU
1650  B.B. Knight               =  -0.08       83  |   -0.19 1812 |   +0.12 1425 |   -1.52 1658 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Gage Lattimore            =  -0.08       91  |   -0.89 2560 |   +0.82  596 |   +1.31 1412 |  James Madison
1652  Jase Butler               =  -0.08      258  |   +0.58  965 |   -0.65 2367 |   -0.76 1596 |  Colorado St.
1653  Kevin Paul Jr.            =  -0.08       88  |   +0.19 1386 |   -0.27 1927 |   +2.21 1345 |  Alabama A&M
1654  Eli Wilborn               =  -0.08       79  |   -0.76 2453 |   +0.68  734 |   -6.59 2035 |  Merrimack
1655  Damarion Winston          =  -0.08       76  |   -1.54 2941 |   +1.46  199 |  -11.72 2390 |  A&M-Corpus Christi
1656  Samson Reilly             =  -0.08      117  |   +0.86  691 |   -0.94 2624 |   -8.09 2138 |  Sacred Heart
1657  Fola Sodipo               =  -0.08       56  |   +0.75  781 |   -0.83 2535 |   -7.55 2098 |  Western Caro.
1658  Mookie Cook               =  -0.08      118  |   +0.63  906 |   -0.71 2419 |   +2.34 1335 |  San Jose St.
1659  Youssouf Traore           =  -0.08      120  |   +0.32 1223 |   -0.40 2089 |  +10.20  788 |  UTEP
1660  BJ Omot                   =  -0.08      149  |   -0.44 2074 |   +0.36 1097 |   -4.82 1910 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  DeShawn Harris-Smith      =  -0.09      165  |   -0.15 1756 |   +0.06 1484 |   -5.59 1970 |  Delaware
1662  Youssouf Singare          =  -0.09      105  |   -1.21 2778 |   +1.12  375 |  -18.89 2755 |  Wagner
1663  Eze Wali                  =  -0.09      144  |   -0.05 1646 |   -0.04 1612 |   -2.40 1734 |  West Florida
1664  Quintero Barnett          =  -0.09      223  |   -0.26 1889 |   +0.17 1349 |   -0.97 1617 |  Middle Tenn.
1665  Max Alexander             =  -0.09      127  |   +0.16 1422 |   -0.25 1908 |   +3.89 1209 |  Houston Christian
1666  Ethan Sage                =  -0.09      110  |   +0.18 1394 |   -0.27 1933 |   +0.11 1511 |  Belmont
1667  Ryan Sabol                =  -0.09       60  |   +0.11 1478 |   -0.21 1840 |   +7.25  962 |  Providence
1668  Gabriel Ferreira          =  -0.09       89  |   -0.94 2587 |   +0.84  573 |   -8.70 2196 |  Radford
1669  Kordrick Turner           =  -0.09      127  |   -0.47 2105 |   +0.37 1074 |   -7.26 2072 |  Northwestern St.
1670  Zamoku Weluche-Ume        =  -0.10       87  |   -0.40 2024 |   +0.30 1176 |   +0.42 1489 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Deuce Jones               =  -0.10      186  |   +0.33 1210 |   -0.43 2116 |   +3.03 1270 |  UAB
1672  Steele Venters            =  -0.10      131  |   +0.77  762 |   -0.87 2560 |   +4.01 1193 |  Washington
1673  Leroy Kelly IV            =  -0.10      169  |   -0.51 2153 |   +0.41 1035 |   -5.15 1926 |  Tarleton St.
1674  Eternity Eguagie          =  -0.10      158  |   +0.31 1232 |   -0.41 2096 |   +0.34 1493 |  Rice
1675  Jordan Marsh              =  -0.10      106  |   -0.39 2014 |   +0.28 1203 |   +0.76 1453 |  Temple
1676  Timotej Malovec           =  -0.10      114  |   -0.03 1628 |   -0.07 1644 |   -3.19 1785 |  Kansas St.
1677  Brett Freeman             =  -0.10       85  |   -0.09 1690 |   -0.01 1570 |   -4.33 1876 |  Tarleton St.
1678  Jordan Stiemke            =  -0.10      219  |   +0.50 1045 |   -0.60 2320 |   -5.00 1920 |  Jacksonville St.
1679  Jeremiah Cherry           =  -0.10      168  |   +0.62  915 |   -0.72 2435 |   +7.13  967 |  San Diego St.
1680  Elhadji Diallo            =  -0.11       71  |   -0.88 2555 |   +0.77  633 |   +0.20 1502 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Kai Simpson               =  -0.11      189  |   -0.30 1926 |   +0.19 1315 |   -8.70 2197 |  Northwestern St.
1682  Kellen Robinson           =  -0.11       71  |   -0.33 1953 |   +0.22 1276 |   -8.95 2224 |  Lindenwood
1683  Cutter Sisk               =  -0.11      133  |   +0.62  918 |   -0.73 2436 |   -6.16 2008 |  Wofford
1684  Drew Haffner              =  -0.11       88  |   +0.52 1021 |   -0.64 2350 |   -5.37 1943 |  Abilene Christian
1685  Trey Boyd III             =  -0.11       71  |   -0.18 1792 |   +0.07 1477 |   -7.86 2126 |  Hofstra
1686  Parker Jones              =  -0.11      115  |   +0.52 1026 |   -0.63 2348 |   -9.78 2280 |  Colgate
1687  Curtis Stinson Jr.        =  -0.12      178  |   -0.89 2561 |   +0.78  631 |   -9.21 2240 |  Cleveland St.
1688  Amari McCottry            =  -0.12      203  |   -1.12 2719 |   +1.00  467 |   +1.19 1422 |  Saint Louis
1689  Chudi Dioramma            =  -0.12       85  |   +0.79  743 |   -0.91 2595 |   +1.71 1380 |  CSU Bakersfield
1690  Justin McBride            =  -0.12       79  |   +0.22 1356 |   -0.34 2015 |   +2.16 1351 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Ali Diouf                 =  -0.12       81  |   +0.45 1098 |   -0.57 2282 |   -6.87 2051 |  Quinnipiac
1692  Christian Winborne        =  -0.12      138  |   +0.21 1360 |   -0.34 2011 |   -3.45 1805 |  Nicholls
1693  Julen Iturbe              =  -0.12      126  |   +0.43 1114 |   -0.55 2261 |   -3.57 1812 |  American
1694  Rashaan Mbemba            =  -0.12      125  |   -0.40 2036 |   +0.28 1211 |   -1.17 1631 |  Colorado St.
1695  Reid Ducharme             =  -0.12      200  |   +0.09 1512 |   -0.21 1849 |   +0.81 1448 |  Siena
1696  RJ Greer                  =  -0.13      139  |   +0.82  716 |   -0.95 2633 |   -3.75 1833 |  UNC Greensboro
1697  Daylon Dickerson          =  -0.13      122  |   -0.01 1605 |   -0.12 1710 |   -2.16 1715 |  West Florida
1698  Roddy Gayle Jr.           =  -0.13      195  |   +0.02 1580 |   -0.14 1741 |   -0.42 1566 |  Michigan
1699  Justin Hinds              =  -0.13       87  |   +0.45 1099 |   -0.58 2290 |   -3.46 1806 |  Air Force
1700  Treyson Anderson          =  -0.13      142  |   +0.58  958 |   -0.71 2424 |   +6.32 1018 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Babacar Faye              =  -0.13       70  |   -0.60 2260 |   +0.47  968 |   +1.06 1433 |  Utah
1702  Tyler Rolison             =  -0.13      220  |   +0.42 1120 |   -0.55 2262 |  -11.78 2391 |  Southeastern La.
1703  Preston Turner            =  -0.13      116  |   -1.64 2978 |   +1.51  185 |   +0.87 1445 |  UTSA
1704  Jaden Ghoreishi           =  -0.14       66  |   -1.05 2669 |   +0.92  524 |   +3.96 1200 |  Colorado St.
1705  Jonathan Griman           =  -0.14       57  |   -0.22 1845 |   +0.09 1459 |   -2.89 1769 |  Arizona St.
1706  Yohann Sissoko            =  -0.14       74  |   -0.60 2262 |   +0.46  972 |   -5.43 1952 |  Long Beach St.
1707  Lucas Hobin               =  -0.14      178  |   +1.05  544 |   -1.18 2786 |   -3.63 1818 |  Air Force
1708  Tom Beattie               =  -0.14       99  |   +0.70  833 |   -0.84 2537 |   -3.96 1847 |  UC San Diego
1709  Ebenezer Ogoh             =  -0.14       57  |   -0.07 1672 |   -0.07 1642 |  -15.31 2603 |  UMES
1710  Abijah Franklin           =  -0.14      145  |   -0.12 1722 |   -0.02 1583 |   +5.73 1063 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jerimiyah Smith           =  -0.14       75  |   -0.39 2019 |   +0.25 1246 |   +2.71 1300 |  UT Arlington
1712  Logan Woods               =  -0.15      166  |   +0.22 1350 |   -0.37 2062 |   -8.96 2225 |  Niagara
1713  Rodrigo Farias            =  -0.15       95  |   +0.02 1578 |   -0.17 1776 |   -2.10 1709 |  West Florida
1714  Amaree Abram              =  -0.15      145  |   -0.47 2121 |   +0.32 1139 |   -2.44 1735 |  Drexel
1715  Marqus Marion             =  -0.15      121  |   -0.30 1925 |   +0.14 1381 |   -4.03 1852 |  ETSU
1716  Gus Etchison              =  -0.15      144  |   +0.50 1040 |   -0.65 2369 |   -0.04 1534 |  IU Indy
1717  Malik Olafioye            =  -0.15      121  |   -0.31 1938 |   +0.16 1355 |  -10.25 2310 |  Chicago St.
1718  Brandon Rechsteiner       =  -0.16      235  |   +0.11 1474 |   -0.27 1929 |   -0.95 1612 |  Kansas St.
1719  Bryson Lucas              =  -0.16      183  |   +1.40  343 |   -1.56 2965 |   -6.25 2018 |  FGCU
1720  Malik Messina-Moore       =  -0.16      187  |   +1.06  524 |   -1.22 2810 |   -3.44 1804 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Nino Carter-Smith         =  -0.16       73  |   +0.29 1253 |   -0.45 2159 |   -4.23 1865 |  NIU
1722  Tylis Jordan              =  -0.16      237  |   +0.76  773 |   -0.92 2610 |   +6.90  978 |  Georgia Tech
1723  Devin Williams            =  -0.16      113  |   +0.22 1357 |   -0.38 2074 |   +1.09 1431 |  Seton Hall
1724  Yuto Yamanouchi-Williams  =  -0.17       92  |   -0.50 2150 |   +0.34 1116 |  -10.87 2347 |  Southern Ind.
1725  Brice Dessert             =  -0.17      141  |   -0.12 1724 |   -0.04 1617 |  +12.28  654 |  LSU
1726  Eli Sancomb               =  -0.17      196  |   +1.02  568 |   -1.19 2787 |   -0.18 1541 |  Liberty
1727  Chris Morgan              =  -0.17       85  |   -0.09 1689 |   -0.08 1654 |   -2.94 1771 |  Purdue Fort Wayne
1728  Rickey Bradley            =  -0.17      189  |   -0.53 2186 |   +0.37 1082 |   +0.22 1501 |  VMI
1729  Aaron Womack III          =  -0.17      105  |   -1.02 2648 |   +0.84  574 |  -11.80 2392 |  Milwaukee
1730  Sami Pissis               =  -0.17      178  |   -0.09 1686 |   -0.09 1667 |   -0.30 1553 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Ruey Ruey                 =  -0.18      112  |   -0.21 1837 |   +0.03 1524 |   -8.55 2182 |  Niagara
1732  TJ Nadeau                 =  -0.18      199  |   -0.14 1735 |   -0.05 1620 |   -4.25 1869 |  Tulane
1733  Trevor Polite             =  -0.18      145  |   +1.57  267 |   -1.75 3008 |   -2.22 1720 |  NIU
1734  Ashley Sims, II           =  -0.18      173  |   +0.20 1369 |   -0.39 2078 |  -12.32 2424 |  Southeastern La.
1735  Chase Konieczny           =  -0.18      186  |   +0.70  836 |   -0.88 2565 |   -6.01 1995 |  FGCU
1736  Caden Harris              =  -0.18       86  |   -0.09 1693 |   -0.09 1677 |  -11.19 2368 |  North Ala.
1737  Derrick Green             =  -0.19      104  |   -1.09 2689 |   +0.90  529 |   -8.47 2177 |  Coastal Carolina
1738  Didier Maleng             =  -0.19       57  |   -0.82 2507 |   +0.63  790 |  -11.86 2397 |  Southern Ind.
1739  Brock Vice                =  -0.19      152  |   +0.52 1024 |   -0.71 2422 |   -2.10 1708 |  Kansas St.
1740  Troy Henderson            =  -0.19       88  |   -0.11 1710 |   -0.08 1659 |   +8.64  892 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Preston Vandermyde        =  -0.19       95  |   -0.05 1645 |   -0.14 1738 |  -15.19 2595 |  Utah Tech
1742  Connor Teasley            =  -0.19       79  |   +0.24 1329 |   -0.43 2127 |  -15.91 2626 |  Bethune-Cookman
1743  Keegan Harvey             =  -0.19      209  |   -1.94 3043 |   +1.75  128 |   -5.49 1954 |  Bryant
1744  Tate McCubbin             =  -0.19      153  |   +1.10  493 |   -1.30 2849 |   -5.51 1960 |  UNI
1745  Jordan Pickett            =  -0.19      145  |   -0.59 2246 |   +0.40 1048 |  -11.81 2393 |  SIUE
1746  Myles Walker              =  -0.19       96  |   -0.24 1864 |   +0.04 1515 |   +0.02 1519 |  Nevada
1747  JT Pettigrew              =  -0.20      139  |   +0.45 1100 |   -0.64 2354 |   +1.18 1423 |  Valparaiso
1748  Issac Williamson          =  -0.20      130  |   -1.21 2776 |   +1.01  465 |   -3.37 1800 |  UNLV
1749  Rashawn Inglemon          =  -0.20      227  |   +1.17  455 |   -1.37 2882 |   -3.68 1820 |  Campbell
1750  Fallou Diagne             =  -0.20       66  |   +0.66  861 |   -0.86 2556 |   -4.36 1880 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Kameron Tinsley           =  -0.20      145  |   +0.42 1124 |   -0.62 2337 |   +0.12 1509 |  IU Indy
1752  Dwayne Pierce             =  -0.20      167  |   +0.58  948 |   -0.78 2486 |   -8.44 2175 |  Grambling
1753  Max Iversen               =  -0.20      174  |   +0.50 1042 |   -0.70 2411 |   -5.20 1933 |  North Dakota St.
1754  Shadrak Lasu              =  -0.20      112  |   -0.08 1678 |   -0.12 1712 |   -4.65 1899 |  Eastern Ky.
1755  Alex Mack                 =  -0.20      105  |   -0.58 2236 |   +0.38 1062 |   -9.88 2290 |  Canisius
1756  Malek Gomma               =  -0.20      122  |   -0.20 1824 |   +0.00 1560 |   +1.64 1388 |  Utah
1757  Jack Riley                =  -0.20      190  |   +0.01 1589 |   -0.21 1844 |   -5.40 1947 |  Western Ill.
1758  Evan Haywood              =  -0.20      154  |   +0.41 1127 |   -0.62 2339 |   -1.44 1650 |  Pepperdine
1759  Jayden Thomas             =  -0.20       70  |   +0.16 1424 |   -0.36 2053 |   -6.10 2002 |  North Dakota
1760  Kajus Kublickas           =  -0.21      194  |   -0.08 1677 |   -0.13 1720 |   -2.63 1753 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Jermaine Washington       =  -0.21      169  |   -0.02 1617 |   -0.19 1810 |   -7.13 2066 |  New Mexico St.
1762  Jacob Beccles             =  -0.21      132  |   -0.08 1675 |   -0.13 1724 |   +0.73 1456 |  Cornell
1763  Landon Vanderwarker       =  -0.21       69  |   -0.67 2351 |   +0.47  969 |   -6.95 2056 |  Kent St.
1764  Rashaad Williams          =  -0.21      102  |   -0.51 2155 |   +0.30 1185 |   +0.02 1521 |  Ga. Southern
1765  Josh Scott                =  -0.21      121  |   -0.14 1741 |   -0.07 1647 |   -8.56 2183 |  Lipscomb
1766  Aaron Ekwere              =  -0.21      159  |   -0.10 1702 |   -0.11 1705 |   -0.21 1544 |  The Citadel
1767  Peyton Smith              =  -0.21       94  |   -1.21 2777 |   +0.99  476 |   -4.08 1855 |  Fairfield
1768  O'Marion Harvey           =  -0.21       70  |   -0.11 1708 |   -0.11 1699 |  -12.03 2410 |  Monmouth
1769  Tiefing Diawara           =  -0.22       70  |   +0.74  796 |   -0.95 2637 |   +5.68 1068 |  South Fla.
1770  Ryan Kalambay             =  -0.22       95  |   -0.83 2518 |   +0.61  806 |   +2.95 1280 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Stephaun Walker           =  -0.22      158  |   -0.82 2504 |   +0.60  816 |   -0.52 1576 |  Alabama A&M
1772  Junseok Yeo               =  -0.22      175  |   -1.39 2879 |   +1.18  334 |   +6.84  982 |  Seattle U
1773  Kota Suttle Jr.           =  -0.22      102  |   -0.51 2159 |   +0.29 1189 |   -3.08 1780 |  UNLV
1774  Christian Green           =  -0.22      118  |   -1.25 2803 |   +1.03  448 |   -0.73 1591 |  SFA
1775  Maxim Logue               =  -0.22       72  |   -0.48 2136 |   +0.26 1228 |   -0.69 1589 |  Memphis
1776  Felipe Minzer             =  -0.22      109  |   -0.99 2625 |   +0.77  637 |   -6.00 1994 |  Austin Peay
1777  Kwame Evans Jr.           =  -0.23      123  |   -0.96 2597 |   +0.73  678 |   +6.76  989 |  Villanova
1778  Ben Shtolzberg            =  -0.23       89  |   +0.31 1231 |   -0.53 2247 |   +9.56  824 |  Murray St.
1779  Drew Steffe               =  -0.23      142  |   +0.07 1521 |   -0.29 1962 |   -8.26 2157 |  Buffalo
1780  Jotham Nweke              =  -0.23       88  |   +0.11 1483 |   -0.34 2012 |   +4.32 1164 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Najimi George             =  -0.23       72  |   -0.10 1699 |   -0.13 1725 |   -1.77 1679 |  Samford
1782  Jurian Dixon              =  -0.23       59  |   +0.26 1299 |   -0.49 2194 |  +12.20  662 |  Virginia
1783  RJ Jones                  =  -0.23       67  |   +0.32 1217 |   -0.56 2268 |   -4.41 1883 |  Washington St.
1784  Kaiden Bailey             =  -0.23       65  |   +0.24 1334 |   -0.47 2174 |   +6.84  980 |  Georgia Tech
1785  David Torresani           =  -0.23       76  |   -1.77 3011 |   +1.54  174 |   +6.89  979 |  San Diego St.
1786  Drew Harris               =  -0.23      150  |   -0.05 1649 |   -0.18 1806 |   -0.98 1618 |  Howard
1787  Amarri Monroe             =  -0.24      133  |   +0.68  844 |   -0.92 2600 |   +5.21 1102 |  Syracuse
1788  Luke Susko                =  -0.24      106  |   +0.03 1566 |   -0.26 1921 |   -0.92 1609 |  Southern Ill.
1789  Momo Nkugwa               =  -0.24      117  |   +0.75  788 |   -0.99 2654 |   -1.55 1660 |  Vermont
1790  KaiMani Murdock           =  -0.24       82  |   -0.74 2429 |   +0.50  934 |  -10.72 2335 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Isaac Taveras             =  -0.24      186  |   -0.80 2486 |   +0.56  873 |   -2.85 1766 |  Southern Miss.
1792  Landon Clark              =  -0.24      150  |   +0.38 1154 |   -0.63 2344 |   -1.40 1648 |  Princeton
1793  Filip Brankovic           =  -0.25       80  |   -0.69 2375 |   +0.44  992 |   +5.06 1116 |  High Point
1794  CJ Happy                  =  -0.25       66  |   -0.63 2293 |   +0.38 1064 |   -0.59 1580 |  Princeton
1795  Juan Cranford, Jr.        =  -0.25      101  |   +0.63  901 |   -0.88 2571 |   +0.97 1441 |  Bowling Green
1796  Todd Brogna               =  -0.25      128  |   -0.50 2146 |   +0.25 1241 |   -8.43 2174 |  Merrimack
1797  Ore Odutayo               =  -0.25      195  |   -0.40 2027 |   +0.15 1380 |   -2.46 1740 |  Iona
1798  Gabrielius Jokubauskas    =  -0.25      114  |   +0.04 1550 |   -0.29 1961 |   -9.72 2273 |  Northern Ky.
1799  Jacob Huggins             =  -0.25      113  |   +0.03 1556 |   -0.29 1958 |   -1.84 1690 |  Princeton
1800  Babacar Sane              =  -0.26       71  |   -0.01 1610 |   -0.24 1899 |   +9.21  852 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Alexander Daushvili       =  -0.26      146  |   -0.40 2039 |   +0.15 1378 |   -1.68 1673 |  VMI
1802  Ty Tabales                =  -0.26      146  |   -0.48 2130 |   +0.22 1277 |   -4.91 1916 |  Bryant
1803  Turk Brown                =  -0.26      132  |   +0.58  964 |   -0.84 2538 |   -7.61 2104 |  FGCU
1804  Oliver Spence             =  -0.26       82  |   -0.11 1716 |   -0.15 1754 |   -4.87 1913 |  Morgan St.
1805  Jacobe Whitted            =  -0.26       75  |   -0.14 1738 |   -0.12 1716 |   -8.58 2185 |  North Ala.
1806  Nasir Mann                =  -0.26      249  |   +2.03  106 |   -2.29 3079 |   -7.80 2122 |  Queens (NC)
1807  Ladji Coulibaly           =  -0.26       79  |   -0.55 2211 |   +0.29 1194 |   +3.52 1244 |  Seattle U
1808  Zach Kinziger             =  -0.26       86  |   +0.25 1315 |   -0.51 2221 |   +6.56 1007 |  Wisconsin
1809  Robert Jennings           =  -0.27       76  |   -0.50 2148 |   +0.23 1264 |   +4.18 1173 |  Maryland
1810  Isaiah Coleman            =  -0.27      146  |   +0.65  881 |   -0.92 2603 |   +2.27 1340 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Noah Williams             =  -0.27      153  |   -1.27 2820 |   +1.00  469 |   -3.21 1787 |  Bradley
1812  Eddrin Bronson            =  -0.27      146  |   -0.48 2125 |   +0.21 1295 |   -0.81 1602 |  The Citadel
1813  Braelon Green             =  -0.27      157  |   -0.63 2301 |   +0.36 1093 |   +0.25 1498 |  Eastern Mich.
1814  Chuck Love III            =  -0.27      102  |   -0.58 2233 |   +0.30 1172 |   -5.52 1962 |  Austin Peay
1815  Edwin Daniel              =  -0.28       71  |   -1.00 2636 |   +0.73  681 |   -1.22 1636 |  SFA
1816  Aiden Disu                =  -0.28      140  |   -1.11 2702 |   +0.83  586 |   -0.87 1604 |  Iona
1817  Stefanos Spartalis        =  -0.28      187  |   -0.95 2594 |   +0.67  741 |  -12.64 2453 |  Monmouth
1818  Aeneas Alexander          =  -0.28       72  |   +0.35 1189 |   -0.63 2342 |   -1.10 1624 |  North Texas
1819  Yakhya Diop               =  -0.28      123  |   -0.67 2350 |   +0.39 1051 |   -6.79 2045 |  Mount St. Mary's
1820  Evan Mahaffey             =  -0.28      173  |   -0.90 2566 |   +0.62  799 |   +2.53 1317 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  PHOENIX.WOODSON           =  -0.29       76  |   +0.02 1568 |   -0.31 1979 |   -7.00 2059 |  New Mexico St.
1822  Willan Marie-Anais        =  -0.29      121  |   +0.36 1176 |   -0.65 2368 |   -5.60 1972 |  Abilene Christian
1823  Jaylen Thompson           =  -0.29      110  |   -0.99 2620 |   +0.70  715 |   +2.54 1314 |  Pacific
1824  David Thomas              =  -0.29      217  |   +0.42 1119 |   -0.71 2425 |   +1.82 1373 |  Georgia St.
1825  Ashton Williamson         =  -0.29       73  |   -0.07 1670 |   -0.22 1867 |   -6.94 2055 |  Purdue Fort Wayne
1826  Nehemiah Reedus           =  -0.29      106  |   -0.86 2537 |   +0.56  864 |   -9.79 2283 |  Delaware St.
1827  Quinton Perkins II        =  -0.29      202  |   +0.62  909 |   -0.92 2601 |   -8.94 2221 |  Mercer
1828  Bradyn Hubbard            =  -0.29      130  |   +0.39 1149 |   -0.69 2401 |   -3.73 1830 |  Little Rock
1829  Jordan Watford            =  -0.29      198  |   +1.76  186 |   -2.06 3055 |   -8.91 2214 |  Queens (NC)
1830  Jalik Dunkley             =  -0.30      115  |   +0.76  771 |   -1.06 2699 |  -13.00 2476 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Andy Sigiscar             =  -0.30      121  |   -0.55 2205 |   +0.25 1234 |   +3.67 1226 |  LMU (CA)
1832  DeShawn Gory              =  -0.30      213  |   -0.09 1691 |   -0.20 1832 |  +13.02  600 |  Oregon St.
1833  Carlos Varela             =  -0.30      153  |   +0.13 1460 |   -0.43 2130 |   -9.64 2269 |  UMBC
1834  Ryan Mela                 =  -0.30      159  |   -0.43 2054 |   +0.13 1406 |   -2.30 1728 |  Providence
1835  Max Langenfeld            =  -0.30      191  |   +0.02 1581 |   -0.32 1989 |   -4.99 1919 |  Evansville
1836  Kosy Akametu              =  -0.31      110  |   -0.48 2131 |   +0.17 1338 |   -6.17 2009 |  Iona
1837  David Simon               =  -0.31      103  |   -0.05 1652 |   -0.25 1914 |  -13.94 2534 |  West Ga.
1838  Frederik Erichsen         =  -0.31      135  |   -0.87 2548 |   +0.56  868 |   -8.87 2207 |  Radford
1839  Tristan Gross             =  -0.31      144  |   -0.72 2408 |   +0.41 1029 |   -9.16 2237 |  Radford
1840  Leandro Gysel             =  -0.32      129  |   -0.44 2073 |   +0.12 1410 |  -12.67 2454 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Colt Langdon              =  -0.32       79  |   -0.37 1996 |   +0.06 1495 |   -0.49 1573 |  Marshall
1842  Stephen Williams          =  -0.32      217  |   +0.86  687 |   -1.18 2784 |   -0.34 1557 |  South Alabama
1843  D'Aundre Samuels          =  -0.32       81  |   -0.69 2380 |   +0.37 1071 |   +1.48 1399 |  Houston Christian
1844  Jackson Hicke             =  -0.32      201  |   -1.20 2769 |   +0.88  552 |   -1.00 1621 |  Princeton
1845  Gustav Knudsen            =  -0.32      230  |   -0.96 2598 |   +0.63  786 |   +2.43 1324 |  San Francisco
1846  Max Ortega                =  -0.32       60  |   -0.64 2303 |   +0.31 1160 |  -13.20 2485 |  Loyola Maryland
1847  Jaylen Curry              =  -0.32      165  |   -0.44 2067 |   +0.11 1430 |   +8.75  883 |  Virginia Tech
1848  Tate Laczkowski           =  -0.32      146  |   -0.08 1682 |   -0.24 1892 |   -8.20 2148 |  Army West Point
1849  Elias Obenyah             =  -0.33       71  |   -0.60 2270 |   +0.28 1209 |   -1.14 1629 |  Stanford
1850  Miles Rose                =  -0.33       95  |   +1.15  464 |   -1.47 2926 |   -2.22 1721 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  KK Robinson               =  -0.33       84  |   -0.23 1858 |   -0.09 1680 |   -9.57 2265 |  New Mexico St.
1852  Owen Larson               =  -0.33      169  |   -0.47 2114 |   +0.14 1388 |   +2.98 1276 |  Drake
1853  Cam'Ron Fletcher          =  -0.33      119  |   -0.91 2572 |   +0.58  834 |   +9.44  830 |  High Point
1854  Ben Brown                 =  -0.33       90  |   -0.53 2178 |   +0.20 1303 |   +0.90 1443 |  Dartmouth
1855  Jon Mani                  =  -0.34      157  |   -0.57 2224 |   +0.23 1265 |   -6.55 2034 |  UNC Greensboro
1856  Josh Harris               =  -0.34      149  |   +0.53 1011 |   -0.87 2563 |   +3.68 1225 |  Fla. Atlantic
1857  Grant Best                =  -0.34      192  |   -0.38 2002 |   +0.04 1521 |   -4.47 1888 |  Air Force
1858  Ian Imegwu                =  -0.34       74  |   -0.19 1810 |   -0.15 1757 |   -2.66 1756 |  Cornell
1859  Mohamed Diakite           =  -0.34      197  |   +0.44 1108 |   -0.78 2482 |   -6.32 2023 |  East Texas A&M
1860  Owen Mackay               =  -0.35      154  |   +0.11 1482 |   -0.45 2163 |  -14.76 2581 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jacob Furphy              =  -0.35       71  |   +0.58  951 |   -0.93 2613 |   +5.67 1071 |  Boston College
1862  Mambourou Mara            =  -0.35      115  |   -0.17 1780 |   -0.18 1801 |   +2.78 1295 |  Houston Christian
1863  Amir Lindsey              =  -0.35      172  |   +0.13 1462 |   -0.48 2181 |   +2.55 1313 |  Fordham
1864  Marvin Christie III       =  -0.35       67  |   -1.10 2695 |   +0.75  648 |   -6.15 2005 |  Jacksonville St.
1865  Binael Basil              =  -0.35       99  |   -0.75 2440 |   +0.40 1047 |  -11.71 2389 |  A&M-Corpus Christi
1866  Tyler Wagner              =  -0.35       60  |   -0.59 2248 |   +0.24 1255 |   -4.56 1893 |  North Dakota
1867  Caleb Hollenbeck          =  -0.35      137  |   +1.06  533 |   -1.41 2912 |   +0.58 1468 |  Tennessee Tech
1868  SAM.SIMMONS               =  -0.36       72  |   +0.11 1477 |   -0.47 2176 |   -3.97 1849 |  Richmond
1869  Justin Burns              =  -0.36       84  |   -0.38 2010 |   +0.02 1532 |   +4.64 1145 |  Drake
1870  Michelangelo Oberti       =  -0.36      178  |   +0.90  653 |   -1.26 2834 |   +0.20 1503 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Zion Sensley              =  -0.36      231  |   -0.01 1607 |   -0.35 2037 |   +4.00 1194 |  LMU (CA)
1872  Jordan Gabriel            =  -0.36      147  |   -0.15 1760 |   -0.21 1843 |   +0.00 1527 |  Marist
1873  Joshua Obiora             =  -0.36      146  |   +0.17 1405 |   -0.54 2250 |   -6.47 2027 |  Delaware St.
1874  Kristian Gonzalez         =  -0.36      104  |   -0.49 2140 |   +0.12 1411 |   -5.31 1938 |  Idaho
1875  Mason Lee                 =  -0.37      138  |   -0.16 1766 |   -0.21 1841 |   -5.25 1934 |  North Florida
1876  Ethan Greenberg           =  -0.37      110  |   +0.11 1488 |   -0.47 2177 |   -7.24 2071 |  Air Force
1877  Mac Wrecke                =  -0.37       62  |   -1.08 2681 |   +0.71  704 |  -14.42 2560 |  Green Bay
1878  Brandon Arnold            =  -0.37       77  |   -0.85 2532 |   +0.47  962 |   -0.59 1579 |  Marist
1879  Caleb Jones               =  -0.37      177  |   +2.16   85 |   -2.53 3094 |   -9.50 2256 |  Queens (NC)
1880  Kachi Nzeh                =  -0.37      131  |   -0.53 2184 |   +0.16 1357 |   -7.63 2108 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Rashad King               =  -0.37      252  |   +0.40 1137 |   -0.78 2479 |   -7.13 2067 |  Northeastern
1882  Roger Fabrega Urpina      =  -0.37      191  |   +0.63  898 |   -1.01 2666 |   -1.65 1669 |  Fresno St.
1883  Jaeden Roberts            =  -0.37      127  |   -0.13 1730 |   -0.25 1909 |   -8.35 2166 |  Western Caro.
1884  Chase Cormier             =  -0.38      114  |   -0.68 2353 |   +0.30 1179 |   -2.09 1706 |  The Citadel
1885  Tyler Kropp               =  -0.38       97  |   -0.82 2503 |   +0.44  997 |   -4.11 1857 |  Washington St.
1886  Cameron Love              =  -0.38       58  |   +0.24 1332 |   -0.61 2335 |   -4.59 1896 |  Kansas City
1887  Vincent Delano            =  -0.38      130  |   -0.62 2283 |   +0.24 1251 |  -10.77 2341 |  Northern Colo.
1888  Andrew Alekseyenko        =  -0.38      130  |   -0.79 2477 |   +0.41 1024 |  -10.77 2339 |  Colgate
1889  Samuel Nosakhare          =  -0.38      130  |   -0.55 2203 |   +0.17 1348 |  -17.47 2700 |  Gardner-Webb
1890  Miguel Allen              =  -0.38       66  |   -0.39 2018 |   +0.01 1556 |   -1.69 1674 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Kedrick Curtis            =  -0.38      143  |   +1.13  474 |   -1.51 2939 |   -7.21 2069 |  Sacred Heart
1892  Jalen Harper              =  -0.38       76  |   +0.26 1296 |   -0.64 2357 |   +7.84  934 |  Rhode Island
1893  Linus Holmstrom           =  -0.38      143  |   +0.26 1294 |   -0.65 2360 |   -7.50 2094 |  Youngstown St.
1894  Zyree Collins             =  -0.38      127  |   -0.96 2599 |   +0.58  839 |   -5.74 1981 |  Austin Peay
1895  Riley Massey              =  -0.39      162  |   -0.43 2064 |   +0.05 1508 |   -6.19 2012 |  North Dakota St.
1896  Grant Chamberlain         =  -0.39       62  |   +0.27 1272 |   -0.66 2374 |  -21.17 2843 |  ULM
1897  Jaylen Benard             =  -0.39      188  |   +0.01 1586 |   -0.40 2087 |   -6.18 2011 |  Longwood
1898  Jeremiah Evans            =  -0.39       66  |   -0.62 2284 |   +0.23 1269 |  -13.87 2528 |  Louisiana
1899  Benicio Leons             =  -0.39       60  |   +0.51 1030 |   -0.90 2587 |   -8.23 2152 |  Stonehill
1900  Dayton Williams           =  -0.39       65  |   -0.54 2199 |   +0.15 1374 |   -0.02 1530 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Teshaun Steele            =  -0.39      196  |   -1.24 2797 |   +0.85  569 |   -6.99 2058 |  New Haven
1902  Rene D'Amelio             =  -0.39      105  |   -0.52 2170 |   +0.13 1408 |   -6.01 1996 |  California Baptist
1903  Alessandro Perotti        =  -0.39       93  |   -0.62 2282 |   +0.22 1274 |   -8.24 2154 |  USC Upstate
1904  John Squire               =  -0.40      167  |   -0.74 2425 |   +0.34 1112 |   -2.29 1727 |  New Hampshire
1905  Aidan Losiewicz           =  -0.40       89  |   +0.02 1574 |   -0.42 2105 |   -9.46 2253 |  New Haven
1906  Ashton Reynolds           =  -0.40      100  |   -0.48 2126 |   +0.08 1468 |  -10.28 2312 |  Central Conn. St.
1907  Carson Johnson            =  -0.40      168  |   -0.71 2396 |   +0.31 1158 |  -10.48 2323 |  Denver
1908  Easton Reagan             =  -0.40      112  |   -1.26 2813 |   +0.86  562 |   -1.80 1683 |  UC Riverside
1909  Cam Ryans                 =  -0.40       65  |   -0.24 1866 |   -0.16 1768 |   -6.80 2047 |  Austin Peay
1910  Zsombor Maronka           =  -0.40       96  |   +0.56  983 |   -0.96 2643 |   +9.80  811 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jaheem Webber             =  -0.41      118  |   -0.54 2190 |   +0.13 1395 |   -1.29 1639 |  Southern Ill.
1912  Clayton Parker            =  -0.41      127  |   +1.21  431 |   -1.61 2975 |  -14.69 2573 |  Morehead St.
1913  Sentinel Moore            =  -0.41      134  |   +0.00 1592 |   -0.41 2102 |   -5.32 1939 |  Campbell
1914  Dayton Forsythe           =  -0.41       83  |   -0.49 2145 |   +0.08 1464 |   +3.75 1217 |  Oklahoma
1915  Gasper Skorjanc           =  -0.41      168  |   -1.63 2973 |   +1.22  309 |   -6.22 2014 |  East Texas A&M
1916  Donovan Oday              =  -0.41      206  |   +0.84  697 |   -1.26 2828 |   -4.03 1853 |  Troy
1917  Dre Kindell               =  -0.41      173  |   -0.09 1685 |   -0.33 2002 |   +2.41 1328 |  Drake
1918  Sir Mohammed              =  -0.42       89  |   -0.51 2164 |   +0.10 1450 |   -6.73 2041 |  Penn
1919  Marin Petkov              =  -0.42       71  |   -0.60 2264 |   +0.18 1320 |   -2.85 1767 |  Ohio
1920  Olivier Rioux             =  -0.42       83  |   -0.34 1967 |   -0.08 1651 |   -5.49 1957 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Nehemiah Lawrence         =  -0.42       89  |   -1.10 2701 |   +0.68  730 |  -10.77 2340 |  Hampton
1922  Cornelius Robinson Jr.    =  -0.42       75  |   -0.72 2399 |   +0.30 1182 |  -12.37 2432 |  Hampton
1923  Tyler Mrus                =  -0.42      133  |   -0.55 2206 |   +0.13 1404 |   -0.60 1581 |  The Citadel
1924  Keshawn Fisher            =  -0.42      234  |   +0.98  599 |   -1.40 2905 |   -7.11 2065 |  Winthrop
1925  Patrick Tivnan Jr.        =  -0.42       76  |   -0.44 2076 |   +0.02 1538 |   -0.49 1574 |  Dartmouth
1926  Makai Kvamme              =  -0.42      209  |   +0.28 1268 |   -0.70 2409 |   -5.16 1929 |  Western Ill.
1927  Brandin Cummings          =  -0.42       79  |   +0.91  647 |   -1.33 2868 |   -4.80 1909 |  Memphis
1928  Elijah Saunders           =  -0.42       71  |   -0.19 1809 |   -0.23 1878 |   -5.60 1971 |  Providence
1929  Jaquan Womack             =  -0.42      203  |   -0.03 1625 |   -0.39 2084 |   +1.61 1390 |  Towson
1930  Samu Adler                =  -0.43      127  |   -1.96 3046 |   +1.53  177 |   +4.73 1140 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Jack Smiley               =  -0.43      198  |   -0.23 1849 |   -0.20 1829 |   -1.18 1632 |  Belmont
1932  Izaiah Day                =  -0.43       87  |   +0.82  714 |   -1.25 2826 |  -14.94 2586 |  Morehead St.
1933  Ty Davis                  =  -0.43      149  |   +0.90  659 |   -1.32 2862 |   -1.89 1696 |  Samford
1934  Anderson Diaz             =  -0.43      102  |   +0.01 1584 |   -0.44 2146 |   +5.89 1054 |  Alabama
1935  Nes Emeneke               =  -0.43       68  |   -0.93 2584 |   +0.51  927 |   -5.50 1958 |  UC Irvine
1936  MJ Williams               =  -0.43      178  |   +0.62  912 |   -1.05 2693 |   -6.82 2049 |  Longwood
1937  Myles Mayfield            =  -0.43      198  |   +0.13 1461 |   -0.56 2277 |  -10.14 2304 |  UNC Asheville
1938  Landyn Colyer             =  -0.43      147  |   -0.71 2392 |   +0.28 1213 |   -2.44 1737 |  Middle Tenn.
1939  Mikey Williams            =  -0.43       98  |   -1.48 2922 |   +1.04  428 |   -7.64 2109 |  Sacramento St.
1940  TJ Johnson                =  -0.43      197  |   -0.40 2037 |   -0.03 1596 |   -0.41 1565 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Hugo Tidare               =  -0.44      175  |   +0.68  846 |   -1.12 2740 |   -8.84 2205 |  Lipscomb
1942  Jaquan Johnson            =  -0.44      112  |   -0.07 1671 |   -0.37 2060 |   +3.63 1232 |  Iowa St.
1943  Chace Watley              =  -0.44      199  |   +0.33 1214 |   -0.77 2467 |   -6.51 2031 |  Wofford
1944  Jordan Clark              =  -0.44      120  |   -0.63 2296 |   +0.19 1314 |  -12.34 2427 |  Montana
1945  Fredy-Salam Sylla         =  -0.44      127  |   -0.55 2201 |   +0.11 1439 |  -11.02 2359 |  Southern Ind.
1946  SIMMMARTEN.SAADI          =  -0.44       71  |   +0.50 1041 |   -0.94 2626 |   -9.07 2232 |  Central Ark.
1947  Pharrel Payne             =  -0.44      172  |   -0.41 2047 |   -0.03 1594 |   +1.99 1362 |  Maryland
1948  Cbo Newton                =  -0.44      103  |   -0.20 1820 |   -0.25 1902 |   -7.31 2079 |  Tennessee Tech
1949  Kilian Brockhoff          =  -0.44       74  |   -0.24 1867 |   -0.20 1831 |   -4.79 1908 |  Eastern Mich.
1950  Baboucarr Njie            =  -0.45      129  |   -0.74 2424 |   +0.29 1193 |   -2.26 1724 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Krystian Lewis            =  -0.45      240  |   -0.19 1807 |   -0.26 1917 |   -4.24 1867 |  Tulane
1952  Ousmane Ndour             =  -0.45       85  |   +0.34 1197 |   -0.79 2487 |   -4.43 1884 |  North Texas
1953  Quentin Duncan            =  -0.45       78  |   -0.79 2474 |   +0.34 1114 |  -13.82 2524 |  NJIT
1954  Jose Roberto Tanchyn      =  -0.45      113  |   -0.01 1601 |   -0.45 2153 |   +2.51 1320 |  San Diego
1955  Takai Simpkins            =  -0.45      221  |   +0.59  946 |   -1.04 2687 |   -8.09 2137 |  Lipscomb
1956  Cameron Wallace           =  -0.45      152  |   +0.29 1246 |   -0.75 2453 |   -4.54 1891 |  Southern Miss.
1957  Jared Taylor              =  -0.46       98  |   -1.14 2733 |   +0.68  733 |   -9.83 2286 |  Nicholls
1958  Keller Hanson             =  -0.46       60  |   -1.26 2810 |   +0.80  609 |   -7.47 2090 |  NIU
1959  Osmar Garcia-Araujo       =  -0.46       80  |   -0.23 1851 |   -0.23 1875 |   -5.97 1993 |  Liberty
1960  U-Mier Graham             =  -0.46      216  |   -0.52 2174 |   +0.07 1481 |   -2.02 1702 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Randall Pettus II         =  -0.46      176  |   -0.61 2278 |   +0.15 1369 |   -4.77 1905 |  Elon
1962  Connor Dubsky             =  -0.46      146  |   +1.06  527 |   -1.52 2948 |   -9.81 2284 |  UNC Asheville
1963  ND Okafor                 =  -0.46      102  |   -1.13 2728 |   +0.67  739 |   +3.98 1197 |  Mississippi St.
1964  Kam Burton                =  -0.46      139  |   +1.12  485 |   -1.58 2967 |   -6.27 2020 |  La Salle
1965  Eian Elmer                =  -0.46      148  |   -1.11 2712 |   +0.65  766 |   +7.55  948 |  Wisconsin
1966  Jasraj Gill               =  -0.46      140  |   -0.44 2080 |   -0.02 1579 |  -10.83 2345 |  Lafayette
1967  Mikhail Dulkay            =  -0.46       62  |   -0.57 2229 |   +0.11 1433 |  -18.06 2723 |  Louisiana
1968  Farouk Muntari            =  -0.46       72  |   -0.94 2585 |   +0.47  965 |   -6.15 2006 |  Delaware St.
1969  Jackson Paveletzke        =  -0.47      194  |   +0.38 1167 |   -0.84 2544 |   +1.11 1427 |  Ohio
1970  JoJo Wallace              =  -0.47       96  |   +0.45 1091 |   -0.92 2597 |   -7.35 2080 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Ethan Marten-Coney        =  -0.47       67  |   -0.44 2075 |   -0.02 1589 |  -14.86 2584 |  Bucknell
1972  Quinn Gibson              =  -0.47      152  |   +0.61  924 |   -1.08 2718 |   -2.39 1733 |  Cornell
1973  DJ Shine                  =  -0.47      177  |   -0.45 2087 |   -0.02 1580 |   -3.63 1817 |  West Florida
1974  Uriah Tenette             =  -0.47      171  |   -0.19 1804 |   -0.28 1948 |   +6.07 1040 |  New Mexico
1975  Jamar Livingston          =  -0.47       96  |   -0.76 2451 |   +0.29 1199 |   -8.35 2164 |  Youngstown St.
1976  Amani Lyles               =  -0.47       77  |   -0.27 1903 |   -0.20 1834 |   +3.61 1236 |  Cincinnati
1977  Daniil Glazkov            =  -0.48       68  |   -1.05 2666 |   +0.57  848 |   -5.28 1936 |  Vermont
1978  Isaac Dye                 =  -0.48      145  |   +0.91  645 |   -1.39 2897 |   -6.18 2010 |  Abilene Christian
1979  Felipe Quinones           =  -0.48      177  |   +0.59  943 |   -1.07 2707 |   +1.48 1401 |  Fla. Atlantic
1980  Tamaje Izuagbe            =  -0.48       78  |   +1.07  522 |   -1.54 2958 |   -4.69 1902 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  ArDarius Grayson          =  -0.48      149  |   +0.80  735 |   -1.28 2841 |  -14.39 2558 |  Weber St.
1982  Ndewedo Newbury           =  -0.48       99  |   -1.03 2658 |   +0.55  881 |   +3.03 1269 |  San Francisco
1983  Peyton Heiss              =  -0.48      125  |   -0.68 2359 |   +0.20 1305 |   -1.37 1643 |  IU Indy
1984  Cole Kirouac              =  -0.48       73  |   -0.47 2108 |   -0.02 1574 |   +0.60 1465 |  Georgia Tech
1985  Declan Wucherpfennig      =  -0.48      170  |   -1.31 2838 |   +0.83  589 |   -3.87 1843 |  Fairfield
1986  Jack Payne                =  -0.48      215  |   -0.44 2068 |   -0.05 1621 |   -8.90 2210 |  Long Beach St.
1987  Jalen Lyn                 =  -0.48      125  |   +0.45 1096 |   -0.93 2622 |   -5.83 1987 |  Little Rock
1988  Armonii Benjamin          =  -0.48       65  |   -0.54 2192 |   +0.05 1499 |  -22.85 2903 |  Southern U.
1989  Brock Felder              =  -0.49       66  |   +1.02  564 |   -1.51 2937 |  -13.87 2529 |  Weber St.
1990  Trey Campbell             =  -0.49      201  |   -0.74 2433 |   +0.26 1231 |   +0.80 1450 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Michael Collins           =  -0.49       73  |   +0.14 1445 |   -0.63 2347 |   -0.41 1564 |  Lamar University
1992  Micah Smith               =  -0.49       91  |   -0.25 1883 |   -0.24 1887 |  -12.00 2408 |  West Ga.
1993  Jalyke Gaines-Wyatt       =  -0.49      254  |   +0.60  935 |   -1.09 2724 |   -4.36 1878 |  Southern Miss.
1994  Ralfs Rudusans            =  -0.49       69  |   -0.67 2349 |   +0.18 1326 |   -4.08 1856 |  Lehigh
1995  DeAndre Craig             =  -0.50      149  |   +0.58  961 |   -1.07 2715 |   -3.70 1823 |  Purdue Fort Wayne
1996  Jalen Haynes              =  -0.50       66  |   -0.64 2305 |   +0.14 1389 |   -1.87 1694 |  Dayton
1997  Brooklyn Hicks            =  -0.50      145  |   -0.60 2259 |   +0.10 1444 |   -4.75 1904 |  CSUN
1998  MJ Russell                =  -0.50      122  |   -0.33 1951 |   -0.17 1788 |   -1.11 1625 |  SFA
1999  Duran Parish              =  -0.50       62  |   -1.14 2741 |   +0.64  782 |  -22.01 2874 |  Southern U.
2000  Duor Duor                 =  -0.50      108  |   -0.81 2496 |   +0.31 1166 |  -11.88 2400 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Ky Pernell                =  -0.50       59  |   +0.02 1572 |   -0.52 2238 |   +8.99  869 |  Texas St.
2002  Cameron Holmes            =  -0.51      121  |   +0.18 1395 |   -0.69 2403 |   +4.39 1159 |  Arizona
2003  Victor Valdes             =  -0.51      141  |   +0.23 1346 |   -0.74 2445 |   +5.25 1099 |  Georgia Tech
2004  Ayden Johnson             =  -0.51      119  |   -0.54 2187 |   +0.03 1529 |   -9.14 2236 |  Merrimack
2005  Bol Dengdit               =  -0.51      161  |   -0.30 1928 |   -0.21 1852 |   -0.05 1535 |  Hawaii
2006  Austin Ball               =  -0.51       67  |   -0.67 2341 |   +0.15 1376 |   -8.32 2160 |  Eastern Ky.
2007  Cameron Grant             =  -0.52      179  |   +0.28 1269 |   -0.79 2493 |   -6.81 2048 |  UNC Greensboro
2008  Ogbe Uagboe               =  -0.52       94  |   -0.54 2193 |   +0.02 1534 |  -10.53 2325 |  Cleveland St.
2009  Nick Jefferson            =  -0.52      119  |   -1.02 2655 |   +0.50  930 |   -8.74 2199 |  Hofstra
2010  Jamari Piercy             =  -0.52      131  |   -1.43 2896 |   +0.91  525 |  -17.39 2696 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Tama Isaac                =  -0.52      125  |   -0.71 2394 |   +0.19 1316 |   -5.15 1927 |  UC Irvine
2012  Jackson Kiss              =  -0.52      132  |   -0.45 2086 |   -0.07 1646 |   -2.73 1760 |  UNLV
2013  Kjay Bradley              =  -0.52      166  |   +0.16 1425 |   -0.68 2392 |   -0.35 1558 |  CSU Bakersfield
2014  Noah Treadwell            =  -0.52      153  |   -0.60 2256 |   +0.08 1471 |   -5.49 1956 |  South Carolina St.
2015  Rickey Ballard            =  -0.52      155  |   +1.19  440 |   -1.72 2999 |   -8.60 2190 |  Queens (NC)
2016  Brandon McCreesh          =  -0.52      184  |   -1.23 2790 |   +0.71  709 |  -12.62 2449 |  UIW
2017  Arop Arop                 =  -0.52       59  |   -0.01 1611 |   -0.51 2223 |  -10.75 2337 |  Nicholls
2018  Andrej Shoshkikj          =  -0.53      141  |   +0.27 1283 |   -0.79 2495 |   +5.12 1112 |  South Fla.
2019  Jah Hatchett              =  -0.53      129  |   -0.11 1713 |   -0.42 2108 |   -4.00 1850 |  Fairfield
2020  Erik Taylor               =  -0.53       94  |   -0.20 1823 |   -0.33 1999 |  -12.71 2456 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Eoin Dillon               =  -0.53      108  |   -0.37 1992 |   -0.16 1765 |   -2.65 1755 |  Belmont
2022  Lyndell Buckingham Jr.    =  -0.53       77  |   -0.25 1881 |   -0.28 1942 |  -15.39 2606 |  Jacksonville
2023  Ray Adams                 =  -0.53       78  |   +0.20 1375 |   -0.73 2437 |   +2.27 1339 |  Seattle U
2024  Sebastian Robinson        =  -0.53      117  |   +0.94  625 |   -1.47 2925 |  -12.28 2419 |  A&M-Corpus Christi
2025  Bryson Wheatfall          =  -0.53       80  |   -0.85 2535 |   +0.32 1151 |  -12.53 2441 |  A&M-Corpus Christi
2026  Jaden Zimmerman           =  -0.53       81  |   +0.14 1452 |   -0.67 2380 |   +5.93 1051 |  Grand Canyon
2027  Isaiah Wilks              =  -0.53       72  |   -0.82 2508 |   +0.29 1195 |  -17.64 2709 |  Louisiana
2028  Bobby Montgomery Jr.      =  -0.53      155  |   -1.09 2688 |   +0.56  869 |   -4.67 1900 |  Binghamton
2029  Cam Gillus                =  -0.53      205  |   -0.89 2562 |   +0.36 1088 |   -1.37 1644 |  Howard
2030  PJ Farmer                 =  -0.53      100  |   +0.86  683 |   -1.40 2902 |   -8.36 2168 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Huascar Cuevas            =  -0.53       63  |   -0.74 2426 |   +0.20 1300 |   -1.87 1695 |  FIU
2032  Tim Hall Jr.              =  -0.53       78  |   -1.02 2654 |   +0.49  950 |   -7.28 2077 |  West Florida
2033  Mason Fuentes             =  -0.54       57  |   -0.82 2512 |   +0.29 1198 |  -20.23 2800 |  Stetson
2034  Spencer Ahrens            =  -0.54      165  |   +0.56  977 |   -1.10 2732 |   +2.11 1354 |  Boise St.
2035  Julian Adigun             =  -0.54       57  |   -0.17 1779 |   -0.37 2065 |  -11.29 2374 |  Harvard
2036  Felipe Patino             =  -0.54      102  |   -0.38 2003 |   -0.17 1773 |  -15.80 2621 |  Stonehill
2037  Malachi Moreno            =  -0.54      163  |   +0.93  632 |   -1.48 2928 |   +1.43 1404 |  Kentucky
2038  Thomas Zorbas             =  -0.55       67  |   -0.19 1798 |   -0.36 2049 |  -12.36 2430 |  Oral Roberts
2039  Caleb Zhu                 =  -0.55      106  |   -0.82 2509 |   +0.28 1214 |   -4.54 1892 |  Elon
2040  Jordan Brathwaite         =  -0.55      208  |   -0.70 2382 |   +0.15 1379 |   -7.66 2111 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Dalton Scantlebury        =  -0.55       93  |   +0.05 1533 |   -0.61 2327 |   -4.32 1874 |  Penn
2042  Aiden Derkack             =  -0.55      211  |   -0.16 1772 |   -0.39 2081 |   +2.34 1334 |  Dayton
2043  Anthony Brown Jr          =  -0.56       97  |   -0.72 2402 |   +0.16 1356 |   +9.46  829 |  Vanderbilt
2044  Xavier Booker             =  -0.56       67  |   -0.53 2183 |   -0.03 1591 |   +1.11 1428 |  UCLA
2045  Seth Amunrud              =  -0.56       59  |   -0.83 2513 |   +0.27 1224 |   -6.07 2000 |  Montana St.
2046  Dylan Bordon              =  -0.56      210  |   -0.76 2457 |   +0.20 1297 |   +1.90 1367 |  San Francisco
2047  Larry Hughes II           =  -0.56       96  |   -1.08 2680 |   +0.51  919 |  -10.56 2329 |  Sacramento St.
2048  Demar Burton              =  -0.57       66  |   -0.28 1913 |   -0.29 1956 |  -30.44 3041 |  Eastern Ill.
2049  Doyel Cockrill III        =  -0.57      189  |   -0.66 2327 |   +0.09 1455 |   -7.41 2085 |  Nicholls
2050  Jeremiah Jenkins          =  -0.57      205  |   -0.45 2088 |   -0.12 1713 |   -2.17 1716 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Zach Matulu               =  -0.57      150  |   -0.01 1613 |   -0.56 2270 |   -1.84 1692 |  UAlbany
2052  Max Gaspa                 =  -0.57      136  |   -0.47 2107 |   -0.11 1694 |   -4.13 1859 |  Bradley
2053  Trey Beamer               =  -0.58      204  |   -0.44 2072 |   -0.13 1730 |   +1.30 1413 |  FIU
2054  Chance Puryear            =  -0.58      138  |   -0.10 1703 |   -0.48 2182 |   -5.51 1961 |  Indiana St.
2055  Lewis Walker              =  -0.58      116  |   +0.55  992 |   -1.13 2754 |   +0.45 1484 |  UCF
2056  Jackson Cooper            =  -0.58      169  |   -0.40 2038 |   -0.18 1804 |   -4.73 1903 |  Indiana St.
2057  Justin Houser             =  -0.59      115  |   -0.00 1600 |   -0.58 2296 |   -8.24 2155 |  FGCU
2058  Derek Goodman             =  -0.59      186  |   +0.11 1486 |   -0.69 2407 |  -10.82 2344 |  Mercer
2059  Demetrius Lilley          =  -0.59      186  |   +0.25 1319 |   -0.83 2532 |   -2.09 1707 |  Binghamton
2060  Samuel Mbingazo           =  -0.59       88  |   -0.24 1870 |   -0.35 2028 |  -14.64 2570 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Danilo Jovanovich         =  -0.59      195  |   -0.24 1871 |   -0.35 2027 |  -13.73 2513 |  Milwaukee
2062  Truman Claytor IV         =  -0.59      282  |   -0.99 2623 |   +0.40 1044 |   -2.23 1722 |  Ga. Southern
2063  Abdou Toure               =  -0.59       85  |   -0.23 1855 |   -0.36 2048 |   +7.19  964 |  Arkansas
2064  Bukky Oboye               =  -0.59      120  |   +0.15 1428 |   -0.75 2454 |   +2.82 1291 |  Auburn
2065  Evan Ramsey               =  -0.59       92  |   -0.66 2334 |   +0.07 1476 |  -11.00 2356 |  Wofford
2066  Alec Squires              =  -0.59       95  |   +0.29 1245 |   -0.88 2574 |   -0.30 1551 |  South Dakota St.
2067  AJ Clark                  =  -0.59       58  |   -0.51 2154 |   -0.09 1665 |   -5.53 1964 |  VMI
2068  Jordan Cain               =  -0.60       71  |   -1.22 2785 |   +0.62  797 |   -8.18 2147 |  Western Ill.
2069  Anquan Boldin Jr.         =  -0.60      118  |   +0.06 1532 |   -0.65 2366 |  -12.15 2416 |  Stonehill
2070  Matthew Hampton           =  -0.60      190  |   -0.41 2042 |   -0.19 1813 |   -0.90 1607 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Freddie Dilione V         =  -0.60      124  |   -1.43 2899 |   +0.84  579 |   +7.11  968 |  Georgia
2072  Solomon Ominu             =  -0.60       78  |   -1.02 2652 |   +0.42 1016 |  -13.89 2530 |  LSU New Orleans
2073  Jordan Ellerbee           =  -0.60      121  |   -0.97 2605 |   +0.37 1072 |   +2.93 1282 |  Butler
2074  Dalman Alexander          =  -0.60      119  |   -0.27 1905 |   -0.33 2003 |  -14.77 2582 |  Morehead St.
2075  Michael Montano           =  -0.60       62  |   -0.29 1919 |   -0.31 1982 |  -12.28 2421 |  Southern Miss.
2076  Kelvin Amoako             =  -0.60      159  |   -0.19 1811 |   -0.41 2098 |   -7.65 2110 |  Youngstown St.
2077  Jordyn Buchanan           =  -0.60      125  |   -0.44 2071 |   -0.16 1770 |   -1.61 1668 |  East Carolina
2078  Jacob Daniels             =  -0.60      173  |   +0.19 1390 |   -0.79 2494 |   -6.27 2019 |  Wofford
2079  Trey Lewis                =  -0.61      112  |   -0.06 1657 |   -0.55 2258 |  -12.32 2423 |  Ball St.
2080  Da'Mori Lytch             =  -0.61      109  |   +0.01 1590 |   -0.61 2331 |   -4.52 1890 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  John Broom                =  -0.61      180  |   +1.11  487 |   -1.72 3002 |   -0.19 1543 |  Vermont
2082  Bradey Henige             =  -0.61      146  |   +0.29 1247 |   -0.90 2583 |   -3.42 1803 |  Fresno St.
2083  Japhet Moupadele          =  -0.61      118  |   -0.73 2416 |   +0.12 1415 |   -9.82 2285 |  Youngstown St.
2084  Ja'Corey Lipkins          =  -0.61      149  |   -0.47 2122 |   -0.13 1726 |  -10.57 2330 |  UNC Asheville
2085  Davis Kern                =  -0.61      145  |   +0.24 1327 |   -0.85 2547 |   -0.90 1606 |  South Dakota St.
2086  Trey Harris III           =  -0.61      101  |   +0.23 1338 |   -0.84 2543 |   -5.91 1992 |  Tarleton St.
2087  Malik Ferguson            =  -0.61      133  |   -0.47 2115 |   -0.14 1739 |  -21.33 2849 |  Southern U.
2088  Trevion LaBeaux           =  -0.61       94  |   +0.15 1439 |   -0.76 2462 |   -2.85 1765 |  Western Ky.
2089  Ryan Agarwal              =  -0.61      166  |   -0.75 2439 |   +0.13 1397 |   +0.02 1518 |  Loyola Chicago
2090  AJ Patterson              =  -0.62      104  |   -0.05 1653 |   -0.56 2276 |   -8.59 2189 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Bennett Basich            =  -0.62      108  |   -0.57 2226 |   -0.04 1618 |   -5.51 1959 |  NIU
2092  Zion Wilburn              =  -0.62       61  |   -0.18 1795 |   -0.44 2141 |   -1.46 1654 |  Georgia St.
2093  Jack Medalie              =  -0.62       67  |   -0.19 1800 |   -0.44 2136 |  -13.74 2514 |  Stonehill
2094  Isaiah Alexander          =  -0.62      162  |   -0.52 2175 |   -0.10 1688 |   -3.72 1827 |  West Florida
2095  Brady Shoulders           =  -0.62      219  |   +0.19 1382 |   -0.82 2519 |   -9.93 2294 |  Mercer
2096  Raúl Villar               =  -0.63      153  |   -0.16 1764 |   -0.47 2175 |   -6.29 2022 |  Elon
2097  Seth Hubbard              =  -0.63       97  |   -0.23 1859 |   -0.40 2086 |  -12.80 2463 |  Hampton
2098  Shareef Jackson           =  -0.63      124  |   -0.30 1929 |   -0.33 2001 |  -11.71 2388 |  Lafayette
2099  Jaevian Alston            =  -0.63       59  |   -0.36 1979 |   -0.27 1934 |  -16.26 2644 |  Coastal Carolina
2100  Mason Watkins             =  -0.63      177  |   -1.80 3020 |   +1.17  337 |  -10.90 2351 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Colin Smith               =  -0.63       96  |   -1.27 2819 |   +0.64  783 |   -1.66 1670 |  Northwestern
2102  DaCory Porter             =  -0.63       59  |   +0.09 1509 |   -0.72 2430 |   -3.19 1784 |  Eastern Mich.
2103  Amar Hot                  =  -0.63      101  |   +0.34 1196 |   -0.98 2650 |  -11.56 2384 |  East Texas A&M
2104  Tyrin Jones               =  -0.64      239  |   +0.11 1479 |   -0.74 2451 |   -2.14 1713 |  UNLV
2105  Bryson Cokley             =  -0.64      167  |   -0.22 1842 |   -0.42 2110 |   -5.19 1931 |  Elon
2106  Nic Codie                 =  -0.64       90  |   -1.34 2853 |   +0.70  717 |   +2.23 1341 |  SMU
2107  Cole Scherer              =  -0.65      168  |   -0.41 2045 |   -0.23 1881 |  -12.36 2429 |  Eastern Wash.
2108  Chance Trujillo           =  -0.65      186  |   -0.86 2543 |   +0.21 1286 |   -0.42 1567 |  Hawaii
2109  Jozohn Price              =  -0.65       72  |   -0.21 1834 |   -0.44 2138 |  -16.22 2640 |  N.C. Central
2110  Alier Maluk               =  -0.65       58  |   -0.09 1684 |   -0.56 2278 |  -11.56 2383 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Jeremiah Kwarteng         =  -0.65      148  |   -0.95 2593 |   +0.30 1184 |   -5.38 1944 |  Morgan St.
2112  Dusan Eric                =  -0.65       77  |   -0.71 2388 |   +0.05 1498 |  -10.79 2342 |  Manhattan
2113  Cameron Williams          =  -0.65       78  |   +0.59  945 |   -1.24 2821 |  -10.89 2350 |  Kent St.
2114  Luka Skoric               =  -0.66      106  |   -0.69 2374 |   +0.03 1526 |   +3.02 1273 |  San Diego St.
2115  Cade Bennett              =  -0.66       83  |   +0.83  705 |   -1.49 2933 |  -15.79 2620 |  Northern Ariz.
2116  Noah Shelby               =  -0.66      194  |   +0.01 1585 |   -0.67 2388 |   +0.54 1474 |  UT Arlington
2117  Noah Collier              =  -0.66      133  |   +0.29 1249 |   -0.95 2635 |   -5.29 1937 |  La Salle
2118  Lucas Toukam              =  -0.66      150  |   -0.07 1666 |   -0.60 2316 |  -14.36 2557 |  Northern Ariz.
2119  Desmond Bellot Jr         =  -0.67       63  |   -1.13 2723 |   +0.46  974 |   -5.53 1963 |  Fordham
2120  JaJuan Nicholls           =  -0.67      142  |   -0.99 2621 |   +0.32 1144 |  -14.70 2575 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  AJ Abrams                 =  -0.67      134  |   -0.39 2022 |   -0.27 1931 |  -22.77 2901 |  Mississippi Val.
2122  Tristan Vukotic           =  -0.67       56  |   -0.25 1888 |   -0.42 2104 |   -7.84 2124 |  Rice
2123  Will Shortt               =  -0.67      131  |   -0.73 2421 |   +0.06 1489 |  -12.15 2415 |  Northern Ky.
2124  Levi Valdo                =  -0.68      127  |   +0.23 1343 |   -0.91 2591 |   -9.77 2278 |  UNI
2125  Ross Candelino            =  -0.68      193  |   +0.24 1323 |   -0.92 2606 |   -2.34 1730 |  Fresno St.
2126  DJ Dudley                 =  -0.68      146  |   -0.60 2257 |   -0.08 1661 |  -12.08 2413 |  New Mexico St.
2127  Dhani Miller              =  -0.68      140  |   -0.90 2565 |   +0.22 1281 |   -8.25 2156 |  Kent St.
2128  Kaiden Myers              =  -0.68       59  |   -0.33 1958 |   -0.35 2035 |   -6.78 2044 |  Rice
2129  Andrew Alia               =  -0.68      134  |   +0.42 1116 |   -1.11 2736 |   -0.24 1545 |  Drake
2130  Demari Williams           =  -0.69       73  |   +0.16 1415 |   -0.85 2549 |   -3.96 1848 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Nick Coval                =  -0.69       72  |   -1.19 2765 |   +0.50  933 |   +0.52 1478 |  Davidson
2132  Josh Akpovwa              =  -0.69       64  |   -1.06 2674 |   +0.37 1077 |  -26.38 2990 |  Texas Southern
2133  Jackson Holcombe          =  -0.69      163  |   -1.27 2823 |   +0.58  832 |   -0.50 1575 |  Utah
2134  Cheick Sylla              =  -0.69       64  |   -0.28 1914 |   -0.41 2099 |   -2.49 1743 |  Massachusetts
2135  Samuel Obenjo             =  -0.69      148  |   -0.82 2511 |   +0.13 1399 |  -15.19 2594 |  Robert Morris
2136  Justin McCarter           =  -0.70       90  |   -0.34 1961 |   -0.36 2046 |   -8.42 2172 |  Eastern Ky.
2137  Jaylan Ouwinga            =  -0.70      188  |   -1.07 2675 |   +0.37 1080 |   -3.19 1783 |  Toledo
2138  Dalen Davis               =  -0.70      120  |   -0.61 2271 |   -0.09 1681 |   -5.34 1941 |  Princeton
2139  Quaran McPherson          =  -0.70      121  |   -0.68 2357 |   -0.02 1587 |  -14.18 2551 |  ULM
2140  Daniel Rouzan             =  -0.70      112  |   +0.04 1552 |   -0.74 2446 |  -17.73 2713 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Tyler McKinley            =  -0.70       87  |   -0.60 2263 |   -0.10 1689 |   -1.32 1640 |  Charlotte
2142  Abdou Khadre Kébé         =  -0.70      192  |   +0.05 1541 |   -0.75 2457 |   -9.78 2279 |  Mount St. Mary's
2143  Tyler Weaver              =  -0.71       72  |   -0.08 1681 |   -0.62 2341 |   -5.86 1989 |  Utah Valley
2144  Colby Garland             =  -0.71      186  |   -0.92 2577 |   +0.21 1287 |   +3.04 1266 |  Georgia Tech
2145  Elijah Brooks             =  -0.71      109  |   -0.39 2020 |   -0.32 1988 |   -8.65 2194 |  FGCU
2146  Tuscan Onuoha             =  -0.71       63  |   -0.83 2521 |   +0.12 1419 |  -24.12 2933 |  Florida A&M
2147  Anthony Gause             =  -0.71       86  |   -0.15 1759 |   -0.56 2274 |  -23.04 2909 |  Prairie View
2148  Jeremy Nyakundi           =  -0.71       64  |   -0.57 2223 |   -0.14 1743 |  -29.86 3031 |  Ark.-Pine Bluff
2149  Noah Otshudi              =  -0.72      248  |   -0.69 2378 |   -0.02 1582 |   -0.32 1555 |  Marshall
2150  Julius Halaifonua         =  -0.72      149  |   -0.25 1878 |   -0.47 2173 |   +4.47 1158 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Mateo Esmeraldo           =  -0.72      257  |   +0.36 1179 |   -1.07 2714 |   -9.31 2246 |  Lipscomb
2152  Richie Rosa               =  -0.72      108  |   -1.27 2821 |   +0.55  874 |  -17.10 2686 |  Rider
2153  Stef van Bussel           =  -0.72      132  |   +0.66  870 |   -1.37 2883 |   -3.04 1775 |  South Dakota
2154  Jaden Newell              =  -0.72       70  |   +0.35 1185 |   -1.07 2713 |  -17.80 2716 |  Jacksonville
2155  Cameron Elwer             =  -0.72      102  |   +0.14 1442 |   -0.87 2558 |   +1.41 1406 |  Furman
2156  Axton Perry               =  -0.72       87  |   +0.40 1139 |   -1.12 2745 |  -11.03 2360 |  Southeast Mo. St.
2157  Kevin Kearney             =  -0.72       81  |   -0.23 1854 |   -0.49 2201 |  -16.23 2642 |  Manhattan
2158  Arterio Morris            =  -0.72       80  |   -0.74 2437 |   +0.02 1542 |  -19.42 2771 |  Tennessee St.
2159  Matthew Zobrist           =  -0.73       84  |   -0.19 1816 |   -0.53 2248 |   -5.84 1988 |  Belmont
2160  Mathis Courbon            =  -0.73      101  |   -1.09 2687 |   +0.36 1096 |   +5.89 1053 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kenyon Goodin             =  -0.73      216  |   -0.39 2016 |   -0.34 2020 |   -9.87 2289 |  Bellarmine
2162  Tucker Anderson           =  -0.73       98  |   -0.17 1781 |   -0.56 2273 |   -9.23 2244 |  Central Ark.
2163  Thomas Batties II         =  -0.73      186  |   -1.21 2781 |   +0.48  958 |   -7.35 2082 |  Harvard
2164  Damone King               =  -0.73      100  |   -0.59 2243 |   -0.15 1755 |   -7.93 2129 |  Eastern Ky.
2165  Davee Flowers             =  -0.73      109  |   -0.38 2001 |   -0.36 2044 |  -11.59 2386 |  Western Ill.
2166  Malik Abdullahi           =  -0.74      116  |   -0.63 2300 |   -0.10 1692 |   -3.71 1826 |  Princeton
2167  Charles Barnes            =  -0.74      126  |   +0.04 1554 |   -0.77 2473 |   -8.01 2132 |  UNC Greensboro
2168  James Morrow              =  -0.74      104  |   -0.50 2151 |   -0.23 1884 |  -14.50 2563 |  Jacksonville
2169  Ty-Laur Johnson           =  -0.74      105  |   -0.40 2033 |   -0.34 2017 |  -17.44 2698 |  Tennessee St.
2170  Jaden Winston             =  -0.74      170  |   -0.60 2258 |   -0.14 1736 |   +1.59 1393 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Cristian Sanon            =  -0.74      131  |   -1.01 2642 |   +0.27 1221 |  -13.72 2512 |  N.C. Central
2172  Tim Walker                =  -0.74      128  |   -0.84 2527 |   +0.10 1449 |   -9.04 2231 |  New Haven
2173  Marcus Whitlock           =  -0.74      136  |   +0.47 1071 |   -1.22 2805 |   -3.83 1839 |  Middle Tenn.
2174  CJ Geathers               =  -0.75       74  |   +1.36  357 |   -2.11 3060 |   -3.01 1774 |  Arkansas St.
2175  Gregory Lawson            =  -0.75       62  |   -0.57 2222 |   -0.18 1805 |   -6.47 2028 |  Eastern Mich.
2176  Zoumana Traore            =  -0.75      156  |   -2.05 3059 |   +1.30  272 |   -8.82 2204 |  New Haven
2177  Meechie White             =  -0.75       94  |   -0.45 2084 |   -0.30 1968 |   -7.26 2074 |  Indiana St.
2178  Ethan Griffin             =  -0.75       93  |   -1.25 2806 |   +0.50  931 |  -24.00 2929 |  Alcorn
2179  Javon Bennett             =  -0.75       63  |   +0.23 1342 |   -0.98 2652 |   -0.74 1593 |  Gonzaga
2180  Jaiun Simon               =  -0.75       80  |   -0.73 2414 |   -0.03 1590 |   -1.46 1653 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Nathan Kirk               =  -0.75       65  |   -0.38 2000 |   -0.38 2069 |   -6.74 2043 |  Iona
2182  Liam Koelsch              =  -0.76       98  |   +0.26 1288 |   -1.02 2678 |   -9.98 2296 |  Northeastern
2183  Julius King, Jr.          =  -0.76       57  |   +0.06 1527 |   -0.82 2521 |  -10.43 2318 |  West Florida
2184  Will Feagles              =  -0.76       87  |   +0.19 1381 |   -0.95 2636 |   -1.91 1697 |  William & Mary
2185  Gage Howard               =  -0.76      104  |   -0.78 2469 |   +0.02 1539 |  -11.85 2396 |  Loyola Maryland
2186  Sasha Savkov              =  -0.76      176  |   -0.37 1989 |   -0.39 2085 |   -1.21 1635 |  UT Martin
2187  Nas Hart                  =  -0.76      153  |   -0.27 1899 |   -0.50 2206 |   -3.68 1821 |  Quinnipiac
2188  Tylon Chatman             =  -0.77      163  |   -0.49 2139 |   -0.28 1943 |   -9.79 2282 |  UNC Asheville
2189  Elton James               =  -0.77       83  |   +0.23 1349 |   -0.99 2655 |   -7.28 2076 |  Ga. Southern
2190  Lucas Lueth               =  -0.77      180  |   -0.21 1826 |   -0.56 2275 |   -5.55 1967 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Lukas Bojovic             =  -0.77       59  |   -1.34 2852 |   +0.57  852 |   +2.78 1294 |  Wake Forest
2192  Uchenna Amene             =  -0.77       63  |   -0.65 2321 |   -0.12 1708 |  -10.30 2313 |  Central Mich.
2193  Cameron Ward              =  -0.77      135  |   -0.11 1711 |   -0.67 2382 |   +5.64 1073 |  Michigan St.
2194  Davis Molnar              =  -0.78       65  |   -1.54 2947 |   +0.77  638 |   -2.52 1748 |  Furman
2195  Jalin Holland             =  -0.78      162  |   -0.91 2568 |   +0.13 1403 |   -2.45 1739 |  Colorado
2196  Hassan Washington         =  -0.78       82  |   -0.35 1973 |   -0.43 2121 |  -11.09 2364 |  Grambling
2197  Isaiah Sullivan           =  -0.78      122  |   +0.57  967 |   -1.35 2877 |   -6.61 2037 |  Delaware St.
2198  Mason Santiago            =  -0.78       60  |   -1.06 2670 |   +0.28 1215 |  -19.21 2764 |  Saint Peter's
2199  Lucius Gibson-Savadel     =  -0.78      150  |   -0.60 2266 |   -0.18 1800 |  -21.35 2851 |  UMES
2200  Brian Amuneke             =  -0.78      156  |   +0.61  923 |   -1.39 2899 |   -2.74 1761 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Trevor Best               =  -0.78      198  |   -0.80 2487 |   +0.02 1550 |   +0.41 1491 |  East Carolina
2202  Julius Clark              =  -0.79       66  |   -1.00 2631 |   +0.21 1288 |  -14.27 2554 |  North Ala.
2203  Clayton Jewell            =  -0.79       92  |   -0.38 2012 |   -0.40 2093 |  -13.99 2539 |  Southeast Mo. St.
2204  Timo George               =  -0.79      134  |   -0.01 1609 |   -0.78 2480 |   -6.45 2026 |  Portland
2205  Alex Harper               =  -0.79       70  |   -0.67 2342 |   -0.12 1715 |  -12.52 2440 |  Charleston So.
2206  Maurice Vassel            =  -0.79       70  |   -1.09 2691 |   +0.30 1175 |  -18.54 2741 |  N.C. Central
2207  Tyrese Lacey              =  -0.79      117  |   +0.14 1443 |   -0.93 2623 |   -7.78 2120 |  Little Rock
2208  Jae'Coby Osborne          =  -0.79      182  |   -0.28 1915 |   -0.51 2218 |  -10.76 2338 |  New Mexico St.
2209  Lincoln Goodwin           =  -0.79      157  |   +0.73  802 |   -1.52 2947 |   -1.57 1663 |  Kansas City
2210  Jean Paul Ndong           =  -0.79       97  |   -0.68 2355 |   -0.12 1709 |  -12.37 2433 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Nasir Whitlock            =  -0.79      150  |   -0.43 2056 |   -0.37 2061 |   +2.87 1287 |  Georgia Tech
2212  Reece Robinson            =  -0.80      109  |   +0.02 1570 |   -0.82 2520 |   -5.37 1942 |  North Texas
2213  Jayden Williams           =  -0.80      164  |   +0.24 1330 |   -1.04 2685 |   -3.70 1822 |  Ga. Southern
2214  Dennis Johnson III        =  -0.80      173  |   +0.13 1466 |   -0.92 2608 |  -10.52 2324 |  Portland St.
2215  Darius Adams              =  -0.80      143  |   -0.99 2619 |   +0.19 1318 |   +7.78  938 |  NC State
2216  Rashund Washington Jr     =  -0.80      164  |   -0.26 1895 |   -0.54 2251 |   -1.23 1637 |  UIC
2217  Mason Jones               =  -0.80      125  |   -0.79 2482 |   -0.01 1567 |  -11.15 2367 |  Ball St.
2218  EJ Mosley                 =  -0.80      129  |   -0.22 1846 |   -0.58 2295 |   -5.41 1949 |  Purdue Fort Wayne
2219  Caden Diggs               =  -0.80       85  |   -0.07 1667 |   -0.74 2444 |  -10.30 2316 |  Troy
2220  Alec Anigbata             =  -0.80      167  |   -1.36 2864 |   +0.55  878 |   -0.53 1577 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Trey Moss                 =  -0.80      119  |   -0.13 1734 |   -0.67 2387 |   -7.73 2116 |  La Salle
2222  Max Garcia-Plata          =  -0.81       90  |   -0.53 2182 |   -0.28 1941 |  -18.32 2732 |  UIW
2223  Ryan Tolliver             =  -0.81      103  |   -0.66 2336 |   -0.15 1747 |  -16.29 2646 |  Northern Ky.
2224  Makhai Valentine          =  -0.81      144  |   -0.56 2219 |   -0.25 1901 |   +6.95  973 |  George Mason
2225  Dayan Nessah              =  -0.81      150  |   -0.65 2320 |   -0.16 1762 |   -0.16 1540 |  Loyola Chicago
2226  Eli Rice                  =  -0.81       56  |   -0.99 2617 |   +0.17 1337 |  -12.80 2461 |  Middle Tenn.
2227  Stevie Elam               =  -0.82      125  |   +0.07 1519 |   -0.89 2575 |   +0.70 1457 |  Miami (OH)
2228  Sublime Gbiegba           =  -0.82       68  |   +0.34 1201 |   -1.15 2769 |   -6.38 2024 |  Vermont
2229  Anthony Ruffolo           =  -0.82      191  |   -0.75 2448 |   -0.06 1636 |   -5.42 1950 |  Charleston So.
2230  Clen David Jacob Moore    =  -0.82       71  |   -0.09 1695 |   -0.72 2434 |  -13.80 2522 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Christian Jones           =  -0.82      108  |   -0.32 1939 |   -0.50 2210 |  -11.50 2380 |  Long Beach St.
2232  Desmond Williams          =  -0.82       70  |   -0.08 1676 |   -0.74 2450 |   -5.33 1940 |  South Alabama
2233  Mason Blackwood           =  -0.82       77  |   -0.48 2127 |   -0.34 2024 |   -3.06 1777 |  St. Bonaventure
2234  Bangot Dak                =  -0.82      100  |   -0.79 2473 |   -0.03 1603 |   +8.81  878 |  Vanderbilt
2235  Cameron Simpson           =  -0.82       63  |   -0.56 2214 |   -0.27 1922 |  -15.27 2598 |  Nicholls
2236  Kerrington Kiel           =  -0.82      158  |   +0.33 1208 |   -1.15 2767 |   -7.58 2100 |  Troy
2237  Kyle Marshall             =  -0.82      116  |   -0.63 2297 |   -0.19 1818 |  -15.45 2607 |  Bucknell
2238  Jaylin Craine             =  -0.82       57  |   -1.00 2629 |   +0.17 1339 |  -29.26 3024 |  Alcorn
2239  Corey Caulker             =  -0.83      169  |   -0.18 1791 |   -0.65 2362 |   -0.71 1590 |  FIU
2240  Jack Whitbourn            =  -0.83      142  |   -0.21 1841 |   -0.61 2330 |   -1.12 1626 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Dom Aekins                =  -0.83      193  |   -0.82 2505 |   -0.01 1569 |   -8.47 2176 |  Youngstown St.
2242  Dylan Godfrey             =  -0.83      175  |   +0.05 1534 |   -0.89 2577 |   -3.95 1846 |  Binghamton
2243  Jordi Rodriguez-Stegemeij =  -0.84       67  |   -0.76 2455 |   -0.08 1657 |   -3.58 1815 |  Charlotte
2244  Alfredo Addesa            =  -0.84       59  |   -0.54 2188 |   -0.30 1976 |   -9.02 2230 |  Lehigh
2245  Jarron Talley             =  -0.84       60  |   -0.52 2171 |   -0.32 1992 |  -21.31 2847 |  North Ala.
2246  Colby Duggan              =  -0.85      121  |   -0.98 2611 |   +0.13 1400 |   +9.22  849 |  Boston College
2247  Hassan Koureissi          =  -0.85      125  |   -1.30 2836 |   +0.46  981 |   -2.59 1751 |  Fordham
2248  Josh Dixon                =  -0.85      125  |   +1.11  489 |   -1.96 3045 |   -4.97 1918 |  Ga. Southern
2249  Isaiah Brown              =  -0.86       64  |   -0.17 1784 |   -0.68 2400 |  -18.38 2733 |  North Florida
2250  Anthony Smith lll         =  -0.86      232  |   +1.29  390 |   -2.15 3065 |   -8.34 2161 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Keith Richard             =  -0.86      165  |   -1.28 2826 |   +0.42 1013 |   -4.59 1897 |  Morgan St.
2252  Keyon Kensie Jr.          =  -0.86       66  |   +0.03 1557 |   -0.89 2580 |   -7.49 2093 |  Nevada
2253  BB.WASHINGTON             =  -0.86       68  |   +0.27 1284 |   -1.13 2748 |  -12.05 2411 |  FGCU
2254  Gio Sanford               =  -0.86      108  |   -0.58 2231 |   -0.29 1954 |  -14.61 2569 |  Southeastern La.
2255  Christian Alston          =  -0.86       74  |   +0.53 1019 |   -1.39 2894 |  -21.99 2872 |  Tennessee St.
2256  Hunter Vaughn             =  -0.86      147  |   -1.01 2639 |   +0.14 1384 |   -6.80 2046 |  Western Ill.
2257  Jadin Collins-Roberts     =  -0.86      184  |   -0.53 2179 |   -0.34 2013 |   -0.68 1588 |  Marist
2258  Kam Sanders               =  -0.87      208  |   +1.13  478 |   -1.99 3049 |   -6.87 2052 |  Air Force
2259  Caleb Middleton           =  -0.87       90  |   -0.03 1626 |   -0.83 2533 |  -14.09 2544 |  Coastal Carolina
2260  DJ Daniel                 =  -0.87       67  |   -0.22 1844 |   -0.64 2358 |  -20.33 2804 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  KC Ugwuakazi              =  -0.87       95  |   -0.51 2161 |   -0.36 2043 |  -18.04 2722 |  Robert Morris
2262  Brandon Stores Jr.        =  -0.87      198  |   -0.71 2391 |   -0.16 1771 |  -13.74 2516 |  NJIT
2263  Thomas Ndong              =  -0.88       82  |   -0.43 2062 |   -0.44 2148 |   +4.83 1126 |  Saint Mary's (CA)
2264  Jayme Mitchell Jr.        =  -0.88       85  |   -1.21 2782 |   +0.33 1121 |  -13.99 2538 |  Hampton
2265  Connor Dow                =  -0.88       57  |   -0.42 2052 |   -0.45 2165 |  -18.23 2727 |  Oral Roberts
2266  Aaron Bliss               =  -0.88       83  |   -0.21 1835 |   -0.67 2383 |  -19.66 2781 |  Utah Tech
2267  Cade Orness               =  -0.88       94  |   -1.26 2815 |   +0.38 1060 |  -13.47 2496 |  Mount St. Mary's
2268  Mason Nicholson           =  -0.88       96  |   +0.11 1475 |   -1.00 2659 |   -4.37 1881 |  Georgia St.
2269  Alex Bruskotter           =  -0.88      117  |   -0.80 2483 |   -0.09 1671 |  -15.71 2618 |  Cleveland St.
2270  Treysen Eaglestaff        =  -0.88      124  |   +0.65  878 |   -1.54 2957 |   -8.92 2215 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Cam Lowe                  =  -0.88      140  |   +0.65  884 |   -1.53 2952 |  -12.55 2443 |  Wofford
2272  Pedro Santos              =  -0.88      104  |   -0.72 2407 |   -0.16 1767 |   -8.48 2178 |  UAlbany
2273  Leon Horner               =  -0.89      172  |   +0.83  704 |   -1.72 3000 |   -6.67 2040 |  Jacksonville St.
2274  Dywane Chess              =  -0.89      182  |   -0.27 1902 |   -0.62 2336 |   -1.13 1627 |  Marist
2275  Nicholas Errica           =  -0.89       72  |   -0.51 2157 |   -0.38 2068 |  -11.63 2387 |  Charleston So.
2276  Steven Reynolds III       =  -0.89      117  |   -0.71 2390 |   -0.18 1797 |   -8.59 2186 |  California Baptist
2277  Raphel Laurent            =  -0.89      142  |   +0.20 1368 |   -1.10 2731 |   -9.52 2259 |  Central Conn. St.
2278  Sebastian Hartmann        =  -0.89      165  |   -0.16 1768 |   -0.73 2439 |   -4.58 1895 |  Kansas City
2279  Bryson Wilson             =  -0.90       94  |   -1.19 2763 |   +0.29 1196 |  -15.51 2614 |  Saint Peter's
2280  Robbie Long III           =  -0.90      126  |   -0.83 2519 |   -0.07 1639 |  -11.43 2379 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  McCaden Adams             =  -0.90      203  |   +0.15 1438 |   -1.05 2691 |   -9.59 2268 |  Long Beach St.
2282  Jerry Guerrero            =  -0.90      106  |   +0.17 1407 |   -1.07 2711 |  -11.98 2405 |  Canisius
2283  Christian Henry           =  -0.90      113  |   -0.75 2447 |   -0.15 1750 |  -10.30 2315 |  Kent St.
2284  Owen Kelly                =  -0.90      133  |   -0.85 2536 |   -0.05 1623 |  -12.61 2446 |  Lafayette
2285  Jael Martin               =  -0.90      129  |   -0.07 1665 |   -0.84 2539 |   -8.27 2158 |  CSUN
2286  Derek Edmond              =  -0.91      192  |   -0.83 2517 |   -0.08 1655 |  -10.20 2307 |  USC Upstate
2287  Wilguens Junior Exacte    =  -0.91      175  |   -0.50 2149 |   -0.41 2094 |  -11.25 2371 |  Mount St. Mary's
2288  Carmelo Adkins            =  -0.91      195  |   -0.48 2132 |   -0.43 2120 |   -3.28 1790 |  Rice
2289  Doyle Brown               =  -0.91       57  |   -0.75 2438 |   -0.17 1774 |  -21.75 2865 |  Northwestern St.
2290  Assane Mbaye              =  -0.92       76  |   -0.40 2034 |   -0.52 2229 |  -23.12 2915 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Nick Petronio             =  -0.92      162  |   -0.40 2032 |   -0.52 2231 |   -8.92 2216 |  Delaware
2292  Nate Malosa               =  -0.92      141  |   -1.23 2789 |   +0.31 1169 |  -16.52 2657 |  Milwaukee
2293  EESHER.SINGH.SARAI        =  -0.92       98  |   +0.40 1135 |   -1.32 2863 |  -15.28 2599 |  Winthrop
2294  Wyatt Triestman           =  -0.92       78  |   -1.16 2751 |   +0.24 1250 |  -12.33 2426 |  Maine
2295  Chase DeGraffenried       =  -0.92      117  |   -0.64 2304 |   -0.29 1957 |  -14.89 2585 |  Southern Utah
2296  Neo Avdalas               =  -0.92       99  |   -0.15 1753 |   -0.78 2477 |   +2.33 1336 |  North Carolina
2297  Ante Beljan               =  -0.92       70  |   -0.18 1789 |   -0.75 2456 |   -9.89 2291 |  UNC Greensboro
2298  Kent Jackson              =  -0.92      197  |   -1.41 2887 |   +0.48  955 |  -10.58 2332 |  North Florida
2299  Aidan Braccia             =  -0.93       61  |   -0.25 1874 |   -0.68 2393 |   -5.39 1945 |  San Francisco
2300  Christian Gibson          =  -0.93      155  |   +0.63  907 |   -1.55 2961 |  -16.95 2681 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Christian Matos           =  -0.93       97  |   +0.32 1221 |   -1.25 2825 |   -7.47 2089 |  Chattanooga
2302  Chris Lockett Jr.         =  -0.93      227  |   +0.28 1262 |   -1.21 2802 |   -6.83 2050 |  Jacksonville St.
2303  Jackson Ball              =  -0.93       62  |   +0.03 1561 |   -0.96 2641 |   -3.54 1811 |  Wisconsin
2304  Ebo Wilson                =  -0.93       69  |   -0.75 2441 |   -0.19 1808 |  -23.09 2913 |  Jackson St.
2305  Azmar Abdullah            =  -0.93      208  |   -0.77 2458 |   -0.17 1778 |   -0.75 1595 |  Boston U.
2306  Brannon Martinsen         =  -0.93       64  |   -0.71 2398 |   -0.22 1862 |   -3.73 1829 |  San Diego
2307  Jaelon Germany            =  -0.94      177  |   -1.04 2661 |   +0.10 1447 |  -10.16 2305 |  Holy Cross
2308  Kellen Hampton            =  -0.94       80  |   -0.46 2094 |   -0.48 2185 |   -7.41 2084 |  Hawaii
2309  Matt Mbole                =  -0.94       74  |   -0.95 2595 |   +0.01 1551 |   -4.35 1877 |  UAB
2310  Elijah Hayeems            =  -0.94       66  |   -1.67 2988 |   +0.73  677 |   -9.53 2263 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Justin Menard             =  -0.94      180  |   +0.29 1251 |   -1.23 2812 |   -3.48 1808 |  Colorado St.
2312  Hunter Te Ratana          =  -0.94      142  |   -1.16 2746 |   +0.22 1283 |  -15.25 2597 |  Mercyhurst
2313  Xavier Shegog             =  -0.94       67  |   -1.34 2849 |   +0.39 1049 |  -20.63 2816 |  West Ga.
2314  Always Wright             =  -0.94       60  |   -0.35 1976 |   -0.59 2307 |  -13.25 2488 |  UTRGV
2315  Jacob Hogarth             =  -0.95       78  |   -0.67 2338 |   -0.28 1947 |   -5.57 1968 |  James Madison
2316  Jake Blackburn            =  -0.95      105  |   -0.68 2360 |   -0.27 1928 |   -6.16 2007 |  Binghamton
2317  Akbar Waheed III          =  -0.95       70  |   -1.11 2711 |   +0.16 1350 |   -1.75 1677 |  St. Bonaventure
2318  Yaniel Rivera             =  -0.95      148  |   -0.63 2291 |   -0.32 1998 |   -9.45 2252 |  Abilene Christian
2319  Ryan Abelman              =  -0.95      156  |   +1.39  347 |   -2.34 3084 |  -15.50 2611 |  Northern Ariz.
2320  Kaidon Rayfield           =  -0.96       95  |   -0.67 2352 |   -0.28 1945 |  -14.26 2553 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Riley Kugel               =  -0.96      143  |   +0.17 1411 |   -1.12 2744 |   -2.32 1729 |  UCF
2322  Tanner Thomas             =  -0.96      127  |   -1.09 2693 |   +0.14 1390 |  -10.09 2300 |  Hofstra
2323  Lucas Scroggins           =  -0.96      114  |   -0.75 2443 |   -0.21 1842 |   -3.89 1845 |  UIC
2324  Ahmad Henderson II        =  -0.96      117  |   -1.31 2841 |   +0.35 1099 |   -3.07 1778 |  UIC
2325  Maksim Brnovic            =  -0.96       87  |   +0.28 1267 |   -1.24 2817 |   -0.30 1552 |  Arizona
2326  Ahmed Nedal Abdelrahman   =  -0.96      130  |   +0.02 1575 |   -0.98 2651 |  -19.63 2779 |  Texas Southern
2327  Courtney Wallace          =  -0.96      200  |   -0.64 2306 |   -0.32 1997 |   -6.89 2053 |  Yale
2328  Jaiden Haynes             =  -0.96      227  |   -0.80 2485 |   -0.17 1777 |   -8.76 2200 |  Youngstown St.
2329  Jameel Brown              =  -0.96       72  |   -1.73 2998 |   +0.77  639 |  -14.10 2546 |  Delaware
2330  Marcus Wilson             =  -0.96       97  |   -1.04 2664 |   +0.08 1469 |  -12.00 2409 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  KJ Tenner                 =  -0.96      216  |   -0.36 1980 |   -0.61 2326 |   -0.19 1542 |  UTSA
2332  Trevor Frank              =  -0.96       58  |   -0.93 2582 |   -0.03 1597 |  -18.66 2746 |  Portland St.
2333  Ognjen Stankovic          =  -0.96      173  |   -0.99 2628 |   +0.03 1527 |  -11.07 2361 |  Manhattan
2334  Jayden Cooper             =  -0.97      110  |   -1.74 3004 |   +0.78  628 |   -9.42 2251 |  ETSU
2335  Miikka Muurinen           =  -0.97      129  |   -0.48 2128 |   -0.49 2193 |   +4.60 1148 |  Arkansas
2336  Anthony Igiede            =  -0.97      238  |   +0.14 1448 |   -1.11 2737 |   -5.59 1969 |  Southern Miss.
2337  Mike White                =  -0.97       94  |   -0.70 2381 |   -0.27 1935 |  -20.50 2811 |  ULM
2338  Josh Baldwin              =  -0.97      128  |   -0.37 1990 |   -0.60 2322 |   -8.36 2167 |  William & Mary
2339  Duce Paschal              =  -0.97       91  |   -0.78 2464 |   -0.19 1822 |   -9.22 2242 |  Indiana St.
2340  Jonathan Sanderson        =  -0.97      106  |   -0.51 2158 |   -0.46 2171 |   -0.38 1562 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Hunter Adam               =  -0.98      222  |   -0.38 2006 |   -0.59 2311 |   -4.87 1914 |  Portland
2342  Zion Stanford             =  -0.98      203  |   -0.78 2468 |   -0.19 1823 |   +0.39 1492 |  Towson
2343  Louis Bond                =  -0.98      240  |   +0.05 1539 |   -1.03 2680 |   -8.61 2192 |  Northeastern
2344  Andrew Hilman             =  -0.98      117  |   -0.53 2180 |   -0.45 2157 |   -1.92 1698 |  San Francisco
2345  Abdoulaye Fall            =  -0.98      171  |   -1.53 2939 |   +0.55  884 |   -5.82 1986 |  UAlbany
2346  Josiah Sabino             =  -0.98      199  |   -0.66 2328 |   -0.32 1993 |  -11.43 2378 |  Manhattan
2347  Darnez Slater             =  -0.98       97  |   -1.53 2937 |   +0.55  889 |  -11.09 2363 |  Montana St.
2348  Bobby Crawford Jr         =  -0.98       80  |   -0.68 2362 |   -0.30 1973 |   -7.53 2096 |  UTRGV
2349  Christian Valarezo        =  -0.98       88  |   +0.10 1500 |   -1.08 2721 |   -9.21 2241 |  West Florida
2350  Makhi Myles               =  -0.99       98  |   +0.54 1007 |   -1.53 2949 |  -20.97 2835 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Mathok Majok              =  -0.99       75  |   -0.20 1818 |   -0.79 2490 |  -13.44 2495 |  Charleston So.
2352  Riley Parker              =  -0.99      187  |   +0.03 1563 |   -1.02 2675 |   -5.54 1966 |  Portland
2353  Marcus Banks              =  -0.99      137  |   -1.33 2844 |   +0.34 1119 |   -3.54 1810 |  The Citadel
2354  Jalen StClair             =  -0.99       67  |   -0.33 1952 |   -0.66 2377 |  -12.63 2451 |  Delaware St.
2355  Jeromy Davis              =  -0.99      158  |   -0.29 1922 |   -0.70 2414 |   -4.67 1901 |  Ga. Southern
2356  Antoine Almuttar          =  -0.99      178  |   -0.15 1761 |   -0.84 2545 |  -12.35 2428 |  Northwestern St.
2357  Greyson Uelmen            =  -1.00      208  |   +0.81  732 |   -1.81 3017 |   -8.91 2211 |  UNI
2358  Junior Sileu              =  -1.00       56  |   -1.40 2885 |   +0.41 1037 |  -17.09 2685 |  Nicholls
2359  Lenni Kunzewitsch         =  -1.00      149  |   +1.09  503 |   -2.09 3058 |   -3.80 1837 |  South Alabama
2360  Leo Ricketts              =  -1.00      165  |   -0.45 2082 |   -0.55 2263 |  -12.80 2464 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  John Carter               =  -1.00       99  |   -1.19 2764 |   +0.19 1319 |   +0.75 1454 |  Davidson
2362  Julius Price              =  -1.00      254  |   +0.05 1538 |   -1.05 2698 |   +2.91 1283 |  Stanford
2363  Alfred Worrell Jr.        =  -1.00      197  |   -1.31 2837 |   +0.30 1171 |   -5.63 1974 |  Morgan St.
2364  Lionel Larvadain          =  -1.01       83  |   -0.98 2615 |   -0.02 1584 |  -25.98 2978 |  Southern U.
2365  Elijah Perkins            =  -1.01       80  |   -1.48 2925 |   +0.48  960 |  -16.74 2666 |  Saint Peter's
2366  Ismail Habib              =  -1.01      182  |   -0.73 2417 |   -0.28 1940 |  -12.73 2458 |  UIW
2367  Josh Hayes                =  -1.01       98  |   -0.38 2007 |   -0.63 2345 |   -8.91 2212 |  Tarleton St.
2368  DeVontes Cobbs            =  -1.01       80  |   -0.13 1731 |   -0.89 2576 |   -7.48 2091 |  Alabama A&M
2369  AJ Rodriguez              =  -1.01      114  |   -0.84 2531 |   -0.17 1779 |  -23.08 2911 |  Wagner
2370  Cameron Hiatt             =  -1.01      117  |   -0.22 1843 |   -0.79 2492 |   -7.77 2118 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Shay Stephens             =  -1.01      111  |   -0.81 2494 |   -0.21 1839 |   -9.00 2228 |  Western Ill.
2372  Ras Elijah Godbolt        =  -1.01      104  |   -1.16 2748 |   +0.14 1383 |  -16.45 2654 |  FDU
2373  Jaylen Robinson           =  -1.02      127  |   -0.31 1932 |   -0.71 2421 |   -7.82 2123 |  Sacred Heart
2374  Ozgur Cengiz              =  -1.02       83  |   -0.59 2252 |   -0.42 2114 |   -8.12 2142 |  Stony Brook
2375  Jahki Howard              =  -1.02      137  |   +0.61  926 |   -1.63 2981 |   -8.96 2226 |  LIU
2376  Aaron Davis               =  -1.02       76  |   -1.01 2641 |   -0.01 1571 |  -17.39 2697 |  Hampton
2377  Ylan Esso Essis           =  -1.02      132  |   -0.79 2476 |   -0.23 1877 |   -2.15 1714 |  UC Davis
2378  Jordan Wright             =  -1.03       59  |   -1.14 2736 |   +0.11 1429 |   -8.05 2135 |  Eastern Mich.
2379  TJ Coulter                =  -1.03       87  |   -0.37 1993 |   -0.66 2372 |   -1.32 1641 |  Nevada
2380  Thiago Sucatzky           =  -1.03      164  |   -0.11 1709 |   -0.92 2607 |  -19.81 2788 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Noah Pagotto              =  -1.03      212  |   -0.32 1943 |   -0.71 2423 |  -10.91 2352 |  Northern Ky.
2382  Carson Schwieger          =  -1.03      137  |   +0.14 1449 |   -1.17 2778 |   -5.63 1975 |  Tulane
2383  K'Jei Parker              =  -1.04       76  |   -1.55 2955 |   +0.51  918 |  -12.62 2448 |  Ball St.
2384  Khalil Badru              =  -1.04       98  |   -0.21 1825 |   -0.84 2540 |   -6.02 1997 |  Vermont
2385  Ziyade Ndancky            =  -1.04      147  |   -0.51 2165 |   -0.53 2245 |  -18.48 2739 |  ULM
2386  Aidan Able                =  -1.05      206  |   -0.60 2261 |   -0.45 2151 |  -12.22 2417 |  UMBC
2387  Cooper Kesler             =  -1.05      172  |   -0.68 2366 |   -0.37 2059 |  -13.04 2478 |  Lafayette
2388  Daivion Traylor           =  -1.05      168  |   -0.05 1654 |   -1.00 2660 |   -9.22 2243 |  Western Ill.
2389  Darrion Baker             =  -1.05      101  |   -0.45 2093 |   -0.60 2319 |  -16.63 2662 |  SIUE
2390  Bastien Rieber            =  -1.06      150  |   -0.68 2354 |   -0.38 2072 |  -13.83 2526 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  All Wright                =  -1.06      209  |   -0.14 1747 |   -0.92 2596 |   +1.81 1375 |  LMU (CA)
2392  Jayden Thomas             =  -1.06       93  |   +0.10 1490 |   -1.16 2774 |  -18.30 2731 |  UIW
2393  Tayeshawn Cunningham-Pemb =  -1.06      162  |   -0.38 2011 |   -0.68 2390 |   -6.65 2039 |  Quinnipiac
2394  Robert Hinton             =  -1.06      186  |   +0.26 1304 |   -1.32 2859 |   -8.13 2143 |  Harvard
2395  Kaden Brown               =  -1.06      184  |   -1.36 2867 |   +0.30 1181 |  -12.64 2452 |  Southern Ind.
2396  Tycen McDaniels           =  -1.06      130  |   -0.81 2499 |   -0.25 1910 |   -2.48 1742 |  UT Arlington
2397  Alessio Calamita          =  -1.06       97  |   -0.72 2409 |   -0.34 2021 |   -9.90 2292 |  Indiana St.
2398  JaQualon "JQ" Roberts     =  -1.07       81  |   -0.81 2497 |   -0.26 1920 |   -1.50 1656 |  Davidson
2399  Terry Coner Jr.           =  -1.08      219  |   -0.25 1882 |   -0.82 2527 |   -6.24 2016 |  California Baptist
2400  Dan Civello               =  -1.08       79  |   -0.25 1872 |   -0.83 2531 |  -10.42 2317 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Drew Fuquay               =  -1.08       89  |   -1.09 2690 |   +0.01 1552 |  -16.31 2647 |  Coastal Carolina
2402  KJ Garris Jr              =  -1.08      180  |   -0.21 1840 |   -0.87 2559 |  -15.87 2623 |  Robert Morris
2403  Antoine Shannon           =  -1.08       84  |   -0.61 2277 |   -0.47 2178 |  -15.33 2604 |  Grambling
2404  Dionjahe Thomas           =  -1.09       87  |   -0.57 2228 |   -0.51 2226 |  -16.85 2677 |  Northwestern St.
2405  Ryan Bewley               =  -1.09      125  |   -0.70 2384 |   -0.39 2080 |  -14.42 2559 |  LIU
2406  Travis Perry              =  -1.09       94  |   -0.73 2422 |   -0.36 2042 |   -3.72 1828 |  Dayton
2407  Evan Morton               =  -1.09      105  |   -0.18 1793 |   -0.91 2594 |  -15.24 2596 |  UMBC
2408  Parker Seithel            =  -1.09       69  |   -0.83 2515 |   -0.27 1923 |  -19.80 2787 |  Lindenwood
2409  Justin Bolis              =  -1.09      166  |   -0.19 1815 |   -0.90 2586 |  -13.51 2500 |  Omaha
2410  Eli Greenberg             =  -1.10       97  |   -0.87 2551 |   -0.22 1866 |  -20.67 2820 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Cam Amboree               =  -1.10       77  |   -0.89 2557 |   -0.21 1848 |  -26.55 2993 |  Southern U.
2412  Donovan Hunter            =  -1.10      126  |   -0.49 2138 |   -0.61 2329 |  -16.55 2659 |  Southern Ind.
2413  Victor Yimga Moukouri     =  -1.10       85  |   -0.02 1622 |   -1.07 2716 |  -12.75 2459 |  Abilene Christian
2414  Kevin de Kovachich        =  -1.10       73  |   -0.94 2591 |   -0.16 1763 |   -8.77 2201 |  Middle Tenn.
2415  Jyi Dawkins               =  -1.10       83  |   +0.04 1547 |   -1.14 2761 |  -13.68 2508 |  Wofford
2416  Dylan Sanders             =  -1.10      141  |   -0.12 1717 |   -0.99 2653 |  -17.00 2683 |  Southern Utah
2417  Che Brogan                =  -1.10       60  |   -0.51 2152 |   -0.60 2314 |  -10.74 2336 |  Ohio
2418  Jake DiMichele            =  -1.11       98  |   -0.53 2185 |   -0.58 2289 |   -7.03 2061 |  Duquesne
2419  Elijah Kelly              =  -1.11      102  |   -1.37 2873 |   +0.26 1229 |  -11.96 2404 |  Longwood
2420  Tyler Jones               =  -1.12      279  |   -1.66 2986 |   +0.55  885 |   -3.87 1844 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Osiris Grady              =  -1.12       80  |   -1.44 2906 |   +0.33 1133 |  -15.07 2590 |  Sacramento St.
2422  Jamese Jordan             =  -1.12       80  |   -0.44 2065 |   -0.68 2397 |  -22.12 2881 |  Norfolk St.
2423  Collin Tanner             =  -1.12       67  |   -1.01 2645 |   -0.11 1698 |   -9.53 2261 |  Richmond
2424  Rahmir Barno              =  -1.12      137  |   +0.21 1367 |   -1.33 2864 |   -7.44 2088 |  UC San Diego
2425  Josiah Lawson             =  -1.12      117  |   -0.63 2302 |   -0.49 2191 |   -4.83 1911 |  Howard
2426  Ryder Bradley             =  -1.12      180  |   -0.05 1641 |   -1.08 2717 |  -18.67 2747 |  Oakland
2427  Peyton White              =  -1.12      154  |   -0.31 1934 |   -0.81 2516 |   +0.08 1512 |  Nevada
2428  Jacob Hudson              =  -1.13       75  |   -1.34 2850 |   +0.21 1292 |  -28.68 3017 |  Gardner-Webb
2429  Redd Thompson Jr.         =  -1.13      196  |   -0.00 1598 |   -1.13 2751 |  -10.80 2343 |  Mount St. Mary's
2430  Jasteven Walker           =  -1.13       62  |   -0.45 2090 |   -0.68 2394 |  -22.40 2890 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Kyle Grill                =  -1.14      101  |   -0.80 2489 |   -0.33 2010 |   -7.57 2099 |  Bradley
2432  Ashton Williams           =  -1.14       64  |   -0.59 2247 |   -0.55 2260 |  -24.74 2947 |  Florida A&M
2433  DeAndre Lewis             =  -1.14       88  |   -0.13 1729 |   -1.01 2672 |   -8.87 2208 |  Purdue Fort Wayne
2434  Phoenix Gill              =  -1.14      119  |   -1.01 2646 |   -0.13 1722 |   -3.73 1831 |  Northwestern
2435  Jaylen Jones              =  -1.14      135  |   +0.27 1280 |   -1.41 2911 |  -17.81 2717 |  Bethune-Cookman
2436  Ashton Walker             =  -1.14      150  |   -0.59 2250 |   -0.55 2259 |  -15.94 2627 |  Monmouth
2437  Rajan Roberts             =  -1.14       97  |   -0.26 1897 |   -0.88 2568 |   -5.15 1928 |  Valparaiso
2438  Samuel Dada               =  -1.14       93  |   +0.22 1355 |   -1.36 2880 |  -13.23 2487 |  Western Caro.
2439  Caleb Crawford            =  -1.14       91  |   -0.70 2383 |   -0.45 2154 |  -11.89 2401 |  Maine
2440  Keon Mitchell             =  -1.15      105  |   -0.59 2249 |   -0.56 2266 |  -18.50 2740 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Chris Tshibola            =  -1.15      128  |   -1.68 2989 |   +0.53  902 |   -3.73 1832 |  Lehigh
2442  Caleb Walker              =  -1.15      192  |   +0.25 1307 |   -1.40 2906 |   -7.91 2128 |  Air Force
2443  Robert Davis Jr.          =  -1.15      150  |   +0.33 1207 |   -1.49 2932 |  -10.64 2333 |  Troy
2444  JJ Chaikovsky             =  -1.15       79  |   -1.06 2672 |   -0.10 1683 |  -14.60 2567 |  Long Beach St.
2445  Javion Guy-King           =  -1.16       70  |   -1.14 2734 |   -0.02 1581 |  -14.09 2545 |  Ball St.
2446  Kieran Mullen             =  -1.16       87  |   -0.73 2412 |   -0.43 2128 |   -3.32 1793 |  Fla. Atlantic
2447  Alex Doyle                =  -1.16      132  |   -0.39 2013 |   -0.77 2475 |  -21.03 2838 |  Stetson
2448  Aleksander Pachucki       =  -1.16      234  |   -0.21 1833 |   -0.95 2634 |  -15.11 2591 |  Bucknell
2449  Deuce Drake               =  -1.16       89  |   +0.18 1396 |   -1.35 2874 |   -9.38 2248 |  Temple
2450  Cameron Brown             =  -1.17       95  |   -0.38 1999 |   -0.79 2488 |  -13.41 2494 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Rich Barron               =  -1.17       84  |   -0.73 2415 |   -0.44 2142 |  -12.89 2468 |  Toledo
2452  Malachi Brown             =  -1.17      133  |   -1.01 2647 |   -0.15 1760 |  -11.92 2402 |  Western Caro.
2453  Jacob Zhu                 =  -1.17      110  |   +0.04 1545 |   -1.21 2801 |  -13.14 2482 |  Western Caro.
2454  Samuel Shoptaw            =  -1.17      124  |   -0.67 2347 |   -0.50 2204 |   -4.78 1906 |  South Alabama
2455  JT Rock                   =  -1.17       58  |   -0.65 2322 |   -0.52 2234 |  -13.39 2493 |  Kansas St.
2456  Gianni Cobb               =  -1.18      147  |   -1.45 2909 |   +0.27 1217 |  -14.42 2561 |  SIUE
2457  Ryan Pettis               =  -1.18       97  |   -1.03 2656 |   -0.15 1758 |  -23.42 2919 |  Wagner
2458  Clayton Mpiana            =  -1.18       77  |   -0.12 1720 |   -1.06 2706 |  -20.36 2806 |  Montana
2459  Brennan Miller            =  -1.19      116  |   -0.29 1923 |   -0.89 2581 |  -16.74 2667 |  SIUE
2460  Jaxson Whitaker           =  -1.19      161  |   +1.19  445 |   -2.37 3086 |   -9.51 2257 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  EJ Ryans                  =  -1.19      152  |   +0.04 1549 |   -1.23 2814 |   -3.11 1781 |  South Dakota St.
2462  Omer Hamama               =  -1.19       60  |   -0.38 2004 |   -0.81 2517 |  -14.10 2547 |  Eastern Ky.
2463  Kam Martin                =  -1.19      134  |   -0.76 2456 |   -0.43 2125 |  -14.01 2542 |  Denver
2464  Andrin Njock              =  -1.19       68  |   -1.51 2934 |   +0.32 1153 |  -12.69 2455 |  App State
2465  Devon Malcolm             =  -1.19      110  |   -2.65 3093 |   +1.45  203 |   -9.47 2254 |  UC Riverside
2466  Dragos Lungu              =  -1.19      161  |   +0.28 1261 |   -1.48 2929 |   -4.23 1866 |  Fresno St.
2467  N'famara Dabo             =  -1.20      191  |   -0.63 2294 |   -0.57 2281 |   -4.20 1864 |  Brown
2468  Connor Sevilla            =  -1.20      139  |   -1.18 2756 |   -0.02 1576 |   +0.54 1473 |  UC Davis
2469  Narit Chotikavanic        =  -1.20      157  |   -0.62 2286 |   -0.57 2286 |   -2.78 1762 |  SFA
2470  Luke Walsh                =  -1.20       57  |   -0.46 2099 |   -0.74 2447 |  -13.37 2492 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Thomas Duchamp            =  -1.20      137  |   -0.92 2576 |   -0.28 1944 |  -11.38 2376 |  East Texas A&M
2472  Jalyn Patterson           =  -1.20      178  |   -1.55 2951 |   +0.35 1107 |  -12.37 2431 |  USC Upstate
2473  Josiah Davis              =  -1.20      173  |   -0.87 2546 |   -0.33 2007 |   -8.35 2165 |  CSUN
2474  Amare Hereford            =  -1.21      177  |   -0.24 1862 |   -0.97 2647 |  -15.90 2625 |  Milwaukee
2475  Camaren Sparrow           =  -1.21      189  |   -1.66 2987 |   +0.45  985 |  -18.83 2752 |  Coppin St.
2476  Jovan Jester Jr.          =  -1.21      111  |   -0.16 1775 |   -1.05 2692 |   -9.10 2234 |  UC Irvine
2477  Joshua DeCady             =  -1.21       93  |   -1.12 2721 |   -0.09 1668 |  -12.87 2466 |  Hofstra
2478  Mike Williams             =  -1.21      219  |   -1.12 2716 |   -0.09 1678 |  -19.35 2769 |  Jackson St.
2479  Franck Emmou              =  -1.22      175  |   -0.68 2367 |   -0.53 2246 |   -7.42 2086 |  Tarleton St.
2480  Cole Edelen               =  -1.22       92  |   -1.57 2959 |   +0.36 1095 |   -9.13 2235 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kayden Fish               =  -1.22       62  |   -0.46 2096 |   -0.76 2460 |  -12.08 2412 |  Belmont
2482  Vinny Sigona              =  -1.22      131  |   -0.63 2289 |   -0.59 2309 |  -16.72 2663 |  Canisius
2483  Eltramon Smith            =  -1.22      268  |   -0.63 2295 |   -0.59 2306 |   -3.36 1797 |  Ga. Southern
2484  Trevor Roe                =  -1.22      142  |   -1.11 2704 |   -0.11 1704 |  -18.86 2753 |  Le Moyne
2485  Damien King               =  -1.22      107  |   -0.54 2195 |   -0.68 2396 |  -19.72 2783 |  Le Moyne
2486  Jerrell Barron Jr.        =  -1.22       70  |   -0.61 2273 |   -0.61 2334 |   -8.53 2180 |  Brown
2487  Darren Williams           =  -1.22      163  |   -0.79 2472 |   -0.44 2143 |   -9.86 2288 |  FGCU
2488  Ethan Potter              =  -1.23      157  |   -0.14 1744 |   -1.09 2726 |  -18.64 2745 |  Utah Tech
2489  Johann Pautsch            =  -1.23       83  |   -0.44 2069 |   -0.79 2498 |  -20.37 2808 |  Southern Ind.
2490  Baasil Saunders           =  -1.24      148  |   -2.18 3069 |   +0.94  507 |  -20.48 2810 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Antonio Shannon           =  -1.24      125  |   +0.15 1431 |   -1.39 2895 |  -13.26 2489 |  Grambling
2492  Justyn Fernandez          =  -1.24      135  |   -1.24 2795 |   +0.00 1563 |   -0.63 1584 |  UAB
2493  Jovani Ruff               =  -1.24       87  |   -1.34 2856 |   +0.10 1442 |   -3.22 1789 |  California
2494  Ben Eisendrath            =  -1.24      177  |   -0.62 2287 |   -0.62 2338 |   -8.78 2202 |  Harvard
2495  Mazi Mosley               =  -1.24      190  |   -0.96 2602 |   -0.28 1936 |   +1.42 1405 |  LMU (CA)
2496  Zyree Brown               =  -1.24       61  |   -0.74 2427 |   -0.50 2214 |  -13.67 2506 |  Kennesaw St.
2497  Jayden Williams           =  -1.24      199  |   -0.36 1985 |   -0.88 2570 |  -15.62 2616 |  Bucknell
2498  Jayden Joseph             =  -1.24      116  |   -0.65 2323 |   -0.59 2305 |  -20.97 2834 |  Florida A&M
2499  MJ Thomas                 =  -1.24       87  |   -0.43 2061 |   -0.81 2512 |  -11.15 2366 |  UNLV
2500  Karmani Gregory           =  -1.25      202  |   -0.58 2240 |   -0.66 2376 |   -6.54 2032 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Ben Ndour                 =  -1.25      132  |   -1.45 2910 |   +0.20 1302 |  -22.18 2884 |  Florida A&M
2502  Mykolaus Ivanauskas       =  -1.25       60  |   -0.81 2500 |   -0.44 2137 |  -17.53 2706 |  NIU
2503  Jaylen Cross              =  -1.26      151  |   -1.00 2632 |   -0.26 1918 |  -12.96 2473 |  Coastal Carolina
2504  Miles Goodman             =  -1.26       76  |   -0.35 1977 |   -0.90 2588 |   -8.84 2206 |  UT Arlington
2505  Ayuba Bryant Jr.          =  -1.26      151  |   -1.35 2860 |   +0.09 1457 |  -12.98 2475 |  North Florida
2506  Collin Kuhl               =  -1.26      162  |   +0.51 1038 |   -1.77 3013 |  -20.87 2828 |  Stetson
2507  Jermaurhiyun Anderson     =  -1.27      102  |   -1.40 2880 |   +0.13 1401 |  -13.76 2519 |  UNC Asheville
2508  Emil Skytta               =  -1.27      109  |   -0.77 2462 |   -0.50 2202 |  -13.97 2536 |  Portland St.
2509  Deke Thompson             =  -1.27      154  |   -1.43 2895 |   +0.16 1362 |  -16.09 2633 |  Omaha
2510  D'Andre Harrison          =  -1.27      138  |   -0.84 2528 |   -0.43 2132 |  -16.17 2638 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Braden Housley            =  -1.28      125  |   -0.61 2274 |   -0.67 2384 |   -5.74 1980 |  Utah Valley
2512  Shia Francis              =  -1.28       70  |   +0.33 1212 |   -1.61 2972 |  -33.36 3067 |  Eastern Ill.
2513  Isaiah Griffin            =  -1.28      199  |   -0.94 2588 |   -0.34 2016 |  -19.84 2791 |  UMES
2514  Niko Abusara              =  -1.29      100  |   +0.01 1587 |   -1.29 2847 |  -10.95 2353 |  Dartmouth
2515  Akira Jacobs              =  -1.29      166  |   -0.52 2169 |   -0.77 2470 |   -1.36 1642 |  Fordham
2516  Cham Okey                 =  -1.29      110  |   -1.38 2875 |   +0.08 1463 |  -13.79 2521 |  LSU New Orleans
2517  Bishop Boswell            =  -1.29      129  |   -1.10 2699 |   -0.19 1819 |   -2.18 1717 |  Maryland
2518  Mason Abittan             =  -1.30      144  |   +0.25 1311 |   -1.55 2959 |  -15.89 2624 |  Weber St.
2519  Cameron Johnson           =  -1.30      196  |   -1.43 2898 |   +0.13 1393 |  -12.87 2467 |  Mercyhurst
2520  Kaleb Siler               =  -1.30      129  |   -0.97 2606 |   -0.33 2000 |   -6.21 2013 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Nikola Janicic            =  -1.30       83  |   -0.79 2481 |   -0.51 2216 |   -9.30 2245 |  UT Martin
2522  Kole Hanson               =  -1.30      142  |   -0.98 2612 |   -0.32 1996 |  -13.19 2484 |  Holy Cross
2523  De'Undrae Perteete        =  -1.31       92  |   -1.78 3014 |   +0.48  961 |  -10.67 2334 |  UC Riverside
2524  Stephen Osei              =  -1.31       87  |   -0.86 2539 |   -0.45 2155 |  -22.09 2879 |  Monmouth
2525  Karon Boyd                =  -1.31      236  |   -0.86 2538 |   -0.45 2158 |  -10.45 2322 |  Mercer
2526  Alex Chaikin              =  -1.31       92  |   +1.12  481 |   -2.43 3089 |  -12.62 2447 |  UC San Diego
2527  Carey Booth               =  -1.31      239  |   +0.11 1476 |   -1.42 2913 |   -3.66 1819 |  Colorado St.
2528  RJ Smith                  =  -1.31      102  |   -1.75 3005 |   +0.44  999 |  -12.38 2434 |  La Salle
2529  TJ.COPE                   =  -1.32      124  |   -0.25 1875 |   -1.07 2710 |  -12.96 2472 |  Tarleton St.
2530  Landon Williams           =  -1.32      118  |   -0.31 1933 |   -1.01 2668 |   -8.93 2219 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Dionte Neal               =  -1.32      177  |   -0.55 2204 |   -0.77 2471 |   -9.49 2255 |  UNC Greensboro
2532  Bowyn Beatty              =  -1.32       69  |   -0.74 2428 |   -0.58 2294 |  -17.37 2694 |  La Salle
2533  Davis Bynum               =  -1.32      112  |   -0.67 2346 |   -0.65 2363 |  -22.47 2893 |  Prairie View
2534  Keith McKnight            =  -1.32      187  |   -0.52 2176 |   -0.79 2496 |   -7.52 2095 |  Quinnipiac
2535  TRE.BLASSINGAME           =  -1.32      136  |   -0.71 2397 |   -0.60 2324 |   -8.56 2184 |  William & Mary
2536  Arius Alijosius           =  -1.32      162  |   -1.23 2793 |   -0.09 1673 |  -11.87 2398 |  Holy Cross
2537  David Bolden              =  -1.32      278  |   -1.37 2872 |   +0.05 1503 |  -14.10 2548 |  NJIT
2538  Will Harper III           =  -1.32       59  |   -1.15 2745 |   -0.17 1783 |  -12.26 2418 |  Richmond
2539  Ace Meeks                 =  -1.33       78  |   -1.62 2970 |   +0.30 1187 |   -8.23 2153 |  James Madison
2540  Kayden Allen              =  -1.33       84  |   -0.81 2492 |   -0.52 2241 |   -5.13 1925 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Khalon Hudson             =  -1.33       56  |   -0.47 2120 |   -0.86 2554 |  -25.63 2970 |  Presbyterian
2542  Kaelen Destin             =  -1.33       62  |   -0.24 1865 |   -1.09 2729 |  -20.94 2833 |  Youngstown St.
2543  Kyler D'Augustino         =  -1.34       84  |   -0.99 2618 |   -0.35 2031 |   -8.90 2209 |  Ohio
2544  Tarris Bouie              =  -1.34       83  |   -0.43 2057 |   -0.91 2592 |   +0.43 1486 |  Alabama
2545  Lance Carr                =  -1.34      175  |   -1.03 2657 |   -0.31 1980 |  -18.91 2756 |  ULM
2546  Jeremy Lorenz             =  -1.34      206  |   -0.21 1830 |   -1.13 2750 |   -1.82 1688 |  St. Thomas (MN)
2547  Daeshun Ruffin            =  -1.34      114  |   -1.16 2750 |   -0.18 1793 |  -24.90 2950 |  Jackson St.
2548  Erik Oliver-Bush          =  -1.34      147  |   -2.37 3085 |   +1.03  443 |   -7.27 2075 |  New Hampshire
2549  Seifeldin Hendawy         =  -1.34      198  |   -0.73 2419 |   -0.61 2328 |   -9.42 2249 |  Winthrop
2550  John Bol                  =  -1.34      129  |   -1.16 2749 |   -0.18 1798 |   -5.05 1921 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Malek Archie              =  -1.34       82  |   -0.72 2405 |   -0.62 2340 |  -25.76 2973 |  Lindenwood
2552  Darius Kane               =  -1.34      140  |   -0.21 1827 |   -1.13 2756 |  -16.15 2636 |  N.C. Central
2553  Trey Pettigrew            =  -1.34       73  |   -1.36 2869 |   +0.02 1541 |  -13.74 2515 |  Morgan St.
2554  Bryce Eaton               =  -1.34      198  |   -2.30 3080 |   +0.96  493 |  -13.05 2479 |  Saint Peter's
2555  Dylan Anderson            =  -1.35       77  |   -1.00 2633 |   -0.35 2029 |  -25.00 2954 |  Northern Ariz.
2556  Diego Roman               =  -1.35      181  |   -1.01 2638 |   -0.34 2025 |   -3.58 1814 |  South Alabama
2557  Spence Wewe               =  -1.35       71  |   -1.13 2729 |   -0.22 1856 |  -18.56 2743 |  Hofstra
2558  Gavin Griffiths           =  -1.35      196  |   -0.58 2234 |   -0.77 2474 |   -5.08 1922 |  Temple
2559  Clarence Payia            =  -1.35       96  |   -0.39 2015 |   -0.97 2645 |  -16.87 2678 |  Green Bay
2560  Ryan Archey               =  -1.35       71  |   -0.55 2209 |   -0.80 2506 |  -22.11 2880 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  William Kassi             =  -1.36       91  |   +0.20 1378 |   -1.55 2960 |  -24.07 2931 |  Oakland
2562  Zaxton King               =  -1.36       76  |   -0.90 2564 |   -0.46 2168 |  -13.67 2504 |  Illinois St.
2563  Trey Simmons              =  -1.36       84  |   -1.27 2825 |   -0.09 1666 |   -7.03 2060 |  Bowling Green
2564  Luke Kearney              =  -1.36      132  |   +0.24 1336 |   -1.60 2971 |  -15.29 2601 |  Portland St.
2565  Xavier Thomas             =  -1.36      193  |   -2.64 3092 |   +1.28  285 |  -13.75 2517 |  Saint Peter's
2566  Casmir Chavis             =  -1.36      128  |   -1.33 2845 |   -0.03 1601 |   -6.91 2054 |  North Texas
2567  Omer Suljanovic           =  -1.37       76  |   -0.57 2221 |   -0.80 2504 |   -5.66 1978 |  UC Davis
2568  Joshua Ingram             =  -1.37      149  |   -0.14 1736 |   -1.23 2816 |   -4.25 1868 |  Lehigh
2569  Cal Furnish               =  -1.37      162  |   -0.19 1799 |   -1.19 2788 |  -11.26 2372 |  Oral Roberts
2570  Tameron Ferguson          =  -1.37      190  |   -0.19 1802 |   -1.19 2789 |   +0.74 1455 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Gavin Lowe                =  -1.37      163  |   -0.49 2144 |   -0.88 2572 |  -16.94 2680 |  Weber St.
2572  Jaylin Payne              =  -1.38       68  |   -0.86 2541 |   -0.52 2227 |   -8.16 2144 |  FIU
2573  Jamil Miller              =  -1.38      188  |   -1.21 2775 |   -0.17 1787 |  -15.06 2589 |  Eastern Wash.
2574  Isaac Johnson             =  -1.38      109  |   -1.18 2753 |   -0.20 1836 |  -13.93 2532 |  Manhattan
2575  Bryan Ndjonga             =  -1.38      117  |   -0.45 2085 |   -0.93 2618 |   -7.49 2092 |  Stony Brook
2576  DJ Hubbard                =  -1.38      184  |   -1.14 2735 |   -0.24 1894 |   -8.11 2139 |  Charleston So.
2577  Taj Walters               =  -1.38      124  |   -0.25 1879 |   -1.13 2755 |  -11.98 2406 |  Little Rock
2578  Joao Panzo                =  -1.38       65  |   -1.40 2884 |   +0.02 1546 |  -14.75 2578 |  VMI
2579  Jaden Ellis               =  -1.39       95  |   -0.79 2479 |   -0.59 2310 |  -14.23 2552 |  Army West Point
2580  Novak Manojlovic          =  -1.39      102  |   -0.81 2491 |   -0.58 2297 |  -16.84 2676 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Nehemiah Turner           =  -1.39       72  |   -1.14 2743 |   -0.24 1897 |  -20.70 2822 |  Jacksonville
2582  Darius Livingston         =  -1.39      188  |   -0.88 2553 |   -0.51 2220 |  -16.75 2670 |  Robert Morris
2583  Andre Wright Jr.          =  -1.39      221  |   -0.29 1917 |   -1.10 2735 |   -8.52 2179 |  Campbell
2584  Delyle Williams           =  -1.39      149  |   -0.72 2400 |   -0.67 2386 |  -19.35 2768 |  Jackson St.
2585  Darius Lopes              =  -1.39      140  |   -2.03 3055 |   +0.63  789 |  -13.70 2510 |  Maine
2586  T.J. Caldwell             =  -1.40      161  |   -0.01 1603 |   -1.39 2900 |   -3.70 1825 |  UAB
2587  Mobi Ikegwuruka           =  -1.40      107  |   -0.36 1986 |   -1.03 2684 |  -12.30 2422 |  Troy
2588  Jacob Taylor              =  -1.40      179  |   -1.63 2972 |   +0.23 1273 |   -7.61 2105 |  Charleston So.
2589  Isaiah Manning            =  -1.40      113  |   -1.25 2804 |   -0.15 1756 |  -13.08 2481 |  Western Caro.
2590  Delang Muon               =  -1.40      152  |   -0.61 2280 |   -0.79 2489 |   -3.05 1776 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Bencao Vungo              =  -1.40      212  |   -0.97 2603 |   -0.44 2139 |  -20.18 2798 |  Texas Southern
2592  Aaron Gutman              =  -1.41      164  |   -1.26 2812 |   -0.15 1746 |   -9.75 2276 |  Evansville
2593  Timeo Pons                =  -1.41      126  |   +0.30 1237 |   -1.71 2997 |  -12.28 2420 |  Abilene Christian
2594  Mike Loughnane            =  -1.41      247  |   -0.48 2129 |   -0.93 2620 |   -9.85 2287 |  Northeastern
2595  Jordan Mathews            =  -1.42      106  |   -0.99 2616 |   -0.43 2124 |  -19.60 2777 |  Saint Peter's
2596  Jalen Carruth             =  -1.42       64  |   +0.34 1193 |   -1.76 3010 |  -12.90 2470 |  Alabama A&M
2597  Trevor Hennig             =  -1.42      108  |   -0.36 1983 |   -1.06 2704 |  -11.01 2357 |  ETSU
2598  Justas Stonkus            =  -1.42      170  |   -0.68 2356 |   -0.75 2452 |   -8.22 2150 |  California Baptist
2599  Travis Torain             =  -1.42      183  |   -0.13 1733 |   -1.29 2843 |  -16.01 2629 |  FDU
2600  Jeremiah Johnson          =  -1.42       59  |   -0.93 2581 |   -0.49 2199 |  -18.23 2728 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Chris Komin               =  -1.43      171  |   +0.88  676 |   -2.30 3080 |  -16.39 2651 |  Northern Ariz.
2602  Iker Garmendia            =  -1.43       87  |   -0.98 2614 |   -0.45 2152 |  -13.69 2509 |  Elon
2603  Isaiah Dorceus            =  -1.43       77  |   -1.18 2759 |   -0.25 1904 |  -22.82 2902 |  Milwaukee
2604  AJ Dent                   =  -1.43      198  |   -1.81 3021 |   +0.39 1057 |   -9.74 2275 |  Nicholls
2605  Aleix Sempere             =  -1.43       65  |   -1.24 2800 |   -0.19 1812 |  -24.61 2942 |  West Ga.
2606  Nedas Cholevinskas        =  -1.43       62  |   -0.79 2475 |   -0.64 2355 |  -17.49 2704 |  Quinnipiac
2607  Ethan Connery             =  -1.44      138  |   -0.51 2160 |   -0.93 2611 |   -9.78 2281 |  William & Mary
2608  Oswin Erhunmwunse         =  -1.44       91  |   -0.57 2220 |   -0.87 2562 |   +0.16 1506 |  Creighton
2609  Isaiah Rogers             =  -1.44      106  |   -0.72 2404 |   -0.72 2431 |   -0.77 1597 |  Stanford
2610  Abdullah Amzil            =  -1.44      106  |   -1.09 2692 |   -0.35 2033 |  -17.34 2692 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Zion Pipkin               =  -1.44      142  |   -1.36 2868 |   -0.08 1660 |  -13.81 2523 |  Sam Houston
2612  Geoff Sprouse             =  -1.44      209  |   -0.99 2624 |   -0.45 2164 |  -13.61 2503 |  Mercyhurst
2613  Khalil Williams           =  -1.45       94  |   -1.14 2740 |   -0.30 1970 |  -22.93 2906 |  Le Moyne
2614  John Awoke                =  -1.45      130  |   +0.01 1588 |   -1.45 2922 |   -9.54 2264 |  Morgan St.
2615  EJ McQuillan              =  -1.45       75  |   -1.36 2866 |   -0.09 1672 |  -14.33 2555 |  Indiana St.
2616  Max Frazier               =  -1.45      120  |   -1.21 2780 |   -0.23 1882 |  -16.35 2649 |  Hampton
2617  Ricky Liburd              =  -1.45      115  |   -0.27 1904 |   -1.18 2780 |   -8.91 2213 |  Michigan
2618  Ian Smikle                =  -1.45       89  |   +0.10 1491 |   -1.55 2962 |  -17.57 2708 |  UNI
2619  Dylan Faulkner            =  -1.46      205  |   +0.63  903 |   -2.09 3057 |   -0.63 1583 |  Clemson
2620  Jaxson Fugate             =  -1.46       61  |   -0.38 2009 |   -1.08 2719 |  -15.49 2610 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Cameron McNamee           =  -1.46      128  |   -0.10 1706 |   -1.36 2879 |   -8.60 2191 |  Dartmouth
2622  Noah Amenhauser           =  -1.46      131  |   +0.10 1502 |   -1.56 2963 |  -14.73 2576 |  Long Beach St.
2623  Matheo Coffi              =  -1.47      200  |   -0.72 2403 |   -0.75 2455 |  -15.15 2592 |  NJIT
2624  Jonny Jordan Jr.          =  -1.47      147  |   -1.24 2799 |   -0.22 1869 |  -16.01 2628 |  Omaha
2625  Dramane Camara            =  -1.47      110  |   -0.47 2109 |   -1.00 2664 |  -21.71 2861 |  Norfolk St.
2626  RJ Taylor                 =  -1.47      147  |   -0.61 2279 |   -0.86 2552 |  -21.96 2870 |  Oakland
2627  Ben Tweedy                =  -1.48      134  |   -1.11 2708 |   -0.37 2057 |  -15.85 2622 |  Manhattan
2628  Miles Klapper             =  -1.48      138  |   -0.66 2337 |   -0.81 2513 |  -11.21 2370 |  Idaho
2629  Macarhy Morris            =  -1.48      215  |   -0.44 2070 |   -1.04 2688 |  -15.05 2588 |  Idaho St.
2630  Trevor Manhertz           =  -1.48       78  |   -0.44 2066 |   -1.05 2694 |   -0.95 1611 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Dom Clay                  =  -1.49      120  |   -1.76 3007 |   +0.27 1218 |  -17.65 2710 |  Lindenwood
2632  Naas Cunningham           =  -1.49      165  |   -0.34 1964 |   -1.15 2765 |  -11.36 2375 |  Jacksonville St.
2633  Trenton Walters           =  -1.49       67  |   -0.99 2626 |   -0.50 2208 |  -22.70 2899 |  Niagara
2634  Belal El Shakery          =  -1.50       81  |   -0.23 1852 |   -1.27 2836 |  -26.79 2994 |  Oakland
2635  Hayden Wood               =  -1.50      159  |   -0.37 1991 |   -1.13 2749 |  -13.52 2501 |  Jacksonville
2636  Joven Dulay               =  -1.50       74  |   +0.48 1063 |   -1.98 3047 |  -21.92 2868 |  Idaho St.
2637  Deshawn Jean-Charles      =  -1.50       78  |   -0.67 2348 |   -0.83 2530 |  -16.06 2630 |  LIU
2638  Isaac Ondekane            =  -1.50      113  |   +0.20 1379 |   -1.70 2996 |  -20.73 2823 |  Omaha
2639  Shamiere Green            =  -1.51      169  |   -1.44 2903 |   -0.07 1645 |  -13.97 2537 |  Lindenwood
2640  Ja'Corey Robinson         =  -1.51       93  |   -1.33 2847 |   -0.18 1792 |  -20.63 2815 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Bobby Gardner             =  -1.51      215  |   -1.44 2907 |   -0.06 1635 |  -20.80 2826 |  UMES
2642  Luke Flynn                =  -1.51      102  |   -0.15 1752 |   -1.36 2881 |  -22.17 2883 |  Wofford
2643  Martins Kilups            =  -1.51       95  |   -0.32 1946 |   -1.19 2790 |  -17.73 2712 |  Oral Roberts
2644  Marsai Mason              =  -1.51      140  |   -1.82 3024 |   +0.30 1170 |  -16.76 2671 |  Lindenwood
2645  RChaun King               =  -1.51      115  |   -1.54 2943 |   +0.02 1535 |  -26.15 2984 |  Southern U.
2646  Isaiah Campbell-Finch     =  -1.51       98  |   -0.68 2364 |   -0.84 2536 |   -8.93 2218 |  Samford
2647  Bradley Ballinger         =  -1.52       59  |   -0.35 1975 |   -1.16 2775 |  -22.71 2900 |  New Haven
2648  EJ Smith                  =  -1.52       97  |   +0.26 1302 |   -1.77 3014 |  -20.29 2803 |  Presbyterian
2649  Tafara Gapare             =  -1.52      182  |   -1.89 3031 |   +0.37 1073 |  -19.87 2792 |  Coppin St.
2650  Marquintez Dixon          =  -1.52       90  |   -1.02 2649 |   -0.50 2213 |  -21.60 2855 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Tre Norman                =  -1.52      164  |   -0.51 2163 |   -1.01 2667 |  -17.86 2719 |  Milwaukee
2652  Halon Rawlins             =  -1.52      125  |   -1.35 2862 |   -0.17 1789 |  -10.03 2298 |  Fairfield
2653  Drey Carter               =  -1.53       90  |   -0.14 1748 |   -1.38 2891 |  -18.27 2729 |  North Ala.
2654  Jahni Summers             =  -1.53      161  |   -0.64 2307 |   -0.89 2578 |   -5.18 1930 |  South Dakota
2655  Connor Dick               =  -1.53       67  |   -1.19 2766 |   -0.34 2014 |  -24.97 2953 |  Montana
2656  Chip Brunt                =  -1.53       99  |   -1.46 2914 |   -0.07 1637 |  -23.84 2925 |  Jackson St.
2657  Logan Threatt             =  -1.53       68  |   -0.61 2275 |   -0.92 2605 |  -23.23 2917 |  Denver
2658  Qadir Martin              =  -1.53       75  |   -0.68 2368 |   -0.85 2546 |  -16.54 2658 |  Fairfield
2659  Mikkel Tyne               =  -1.53      104  |   -0.43 2060 |   -1.10 2733 |  -13.90 2531 |  Buffalo
2660  Yoda Oke                  =  -1.54      137  |   +0.19 1391 |   -1.72 3003 |  -14.55 2565 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Luke Jungers              =  -1.54      130  |   -1.50 2932 |   -0.04 1606 |  -10.12 2303 |  Iona
2662  Trey Patterson            =  -1.54      146  |   -1.50 2931 |   -0.04 1610 |  -16.73 2665 |  Saint Peter's
2663  Daquan Davis              =  -1.54      281  |   -1.24 2796 |   -0.30 1972 |  -11.27 2373 |  LIU
2664  Kingston McKoy            =  -1.55       86  |   -1.55 2956 |   +0.01 1559 |  -20.92 2832 |  Colgate
2665  Sean Morgan               =  -1.55       96  |   -0.74 2432 |   -0.81 2508 |  -25.68 2971 |  Stetson
2666  Amir Taylor               =  -1.55      142  |   -0.94 2590 |   -0.61 2325 |   -7.95 2130 |  Kennesaw St.
2667  Myles Parker              =  -1.55      100  |   -1.18 2761 |   -0.37 2055 |   -7.59 2103 |  Marist
2668  Fidel Rotta               =  -1.56      118  |   -1.11 2710 |   -0.44 2150 |  -17.32 2690 |  Niagara
2669  Zion Walker               =  -1.56       75  |   -0.43 2055 |   -1.13 2753 |  -20.34 2805 |  Radford
2670  Julius Gizzi              =  -1.56      124  |   -0.43 2053 |   -1.14 2757 |  -15.77 2619 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Elijah Mitchell           =  -1.56      172  |   -1.49 2926 |   -0.08 1653 |  -20.67 2819 |  Prairie View
2672  Nathan Amoran             =  -1.56      142  |   -1.35 2859 |   -0.22 1855 |  -17.38 2695 |  Idaho St.
2673  Carson Vis                =  -1.56      216  |   +0.12 1469 |   -1.69 2993 |  -10.54 2327 |  UNI
2674  Seth Joba                 =  -1.57       98  |   -0.39 2017 |   -1.18 2779 |  -13.17 2483 |  Idaho
2675  Rob Diaz III              =  -1.57      160  |   -0.91 2569 |   -0.66 2373 |  -11.96 2403 |  North Dakota St.
2676  Jhace Johnson             =  -1.57      134  |   -0.55 2210 |   -1.02 2677 |  -13.68 2507 |  Central Conn. St.
2677  Cole Farrell              =  -1.57      114  |   -1.25 2807 |   -0.32 1986 |  -19.33 2767 |  Niagara
2678  Sebastien Emenalo         =  -1.58      100  |   -1.53 2940 |   -0.04 1614 |  -19.67 2782 |  Loyola Maryland
2679  Brandon Hardy             =  -1.58      159  |   +0.05 1542 |   -1.63 2980 |  -12.15 2414 |  Grambling
2680  Tony Williams             =  -1.58      123  |   -1.34 2854 |   -0.24 1889 |   -9.76 2277 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Jon Carroll               =  -1.59      144  |   -0.50 2147 |   -1.09 2725 |   -2.90 1770 |  Drake
2682  Wyatt Nausadis            =  -1.59       97  |   -1.42 2892 |   -0.17 1781 |  -13.67 2505 |  American
2683  Mihailo Stijovic          =  -1.59       72  |   -1.79 3016 |   +0.20 1301 |  -30.45 3042 |  Florida A&M
2684  Chandler Davis            =  -1.59      113  |   -0.54 2191 |   -1.05 2696 |  -24.25 2936 |  Florida A&M
2685  Will Lovings-Watts        =  -1.59      169  |   -0.06 1662 |   -1.53 2953 |  -17.03 2684 |  Chicago St.
2686  De'Vion Lavergne          =  -1.59      109  |   -1.02 2650 |   -0.58 2288 |  -18.79 2750 |  Louisiana
2687  Elijah Garner             =  -1.59      134  |   -0.78 2466 |   -0.81 2514 |  -17.45 2699 |  Idaho St.
2688  Trey Simpson              =  -1.60      100  |   -1.54 2946 |   -0.05 1627 |  -12.80 2462 |  Kennesaw St.
2689  David Burnett             =  -1.60      167  |   -0.95 2596 |   -0.65 2361 |  -12.47 2437 |  Navy
2690  Justin Redmond            =  -1.60      123  |   -0.66 2325 |   -0.94 2631 |  -21.27 2845 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Daniel Ntambwe            =  -1.60       84  |   -0.70 2385 |   -0.90 2582 |  -30.79 3046 |  Eastern Ill.
2692  Jake Lemelman             =  -1.60      229  |   -0.57 2225 |   -1.03 2683 |  -13.78 2520 |  Mercyhurst
2693  Jordan Lowery             =  -1.61      135  |   -0.69 2372 |   -0.92 2602 |  -19.84 2790 |  Cleveland St.
2694  Garrett Shoemaker         =  -1.61      132  |   +0.02 1577 |   -1.62 2978 |  -18.15 2725 |  Southeastern La.
2695  Lucas Sekasi              =  -1.61      203  |   -0.96 2600 |   -0.64 2356 |   -7.85 2125 |  Quinnipiac
2696  Lohan Stephane Djiya      =  -1.61       68  |   -1.01 2644 |   -0.60 2318 |  -29.98 3036 |  Chicago St.
2697  Bobby Cannon              =  -1.61      113  |   -1.27 2817 |   -0.34 2023 |  -30.39 3040 |  Alcorn
2698  Samuele Miccoli           =  -1.61      157  |   -1.65 2979 |   +0.04 1519 |  -14.76 2580 |  Niagara
2699  Ibrahima Traore           =  -1.61      139  |   -1.83 3026 |   +0.22 1280 |   -8.80 2203 |  Morgan St.
2700  Marcus Hall               =  -1.61      211  |   -0.34 1962 |   -1.27 2838 |  -13.05 2480 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Spence Sims               =  -1.62      242  |   -0.11 1715 |   -1.51 2938 |   -7.80 2121 |  Winthrop
2702  Jaden Schutt              =  -1.62      224  |   -0.64 2313 |   -0.98 2649 |   -4.64 1898 |  Kansas St.
2703  Oliver Sassella           =  -1.62       76  |   -1.21 2784 |   -0.41 2097 |  -14.13 2549 |  Iona
2704  Aidan Hadaway             =  -1.63       68  |   -2.02 3053 |   +0.39 1053 |  -26.10 2982 |  Green Bay
2705  Levi Beckwith             =  -1.63      132  |   -0.82 2502 |   -0.81 2511 |  -23.97 2928 |  UMES
2706  Atuka Bakhtadze           =  -1.63      103  |   -1.04 2663 |   -0.59 2302 |  -12.54 2442 |  Kansas City
2707  Tyler Thompson            =  -1.63      124  |   -0.91 2570 |   -0.72 2429 |  -18.17 2726 |  Montana
2708  Dennis Evans              =  -1.63       89  |   -1.20 2768 |   -0.43 2129 |   +1.69 1384 |  Oregon St.
2709  Andrew Nagy               =  -1.63      128  |   -1.18 2760 |   -0.45 2156 |  -14.69 2572 |  North Dakota St.
2710  DeAndre Williams          =  -1.63      192  |   -1.46 2913 |   -0.17 1790 |  -12.49 2438 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Ace Flagg                 =  -1.64      186  |   -1.55 2953 |   -0.09 1669 |  -12.44 2436 |  Maine
2712  Jayden Mott               =  -1.64      104  |   -0.97 2604 |   -0.67 2381 |  -16.81 2674 |  Central Conn. St.
2713  Trent Edwards             =  -1.64      194  |   -2.27 3075 |   +0.63  792 |   -7.04 2062 |  Morgan St.
2714  Jacoby Hill               =  -1.64      139  |   -1.36 2865 |   -0.29 1955 |   -6.63 2038 |  Kennesaw St.
2715  Austin Goode              =  -1.65      105  |   -1.07 2678 |   -0.58 2291 |  -19.19 2763 |  Cal Poly
2716  Carl Parrish              =  -1.65      157  |   -0.12 1721 |   -1.53 2954 |  -16.52 2656 |  Presbyterian
2717  Campbell Blogg            =  -1.65       62  |   -1.98 3049 |   +0.32 1137 |  -27.71 3002 |  Northern Colo.
2718  Isaiah Vick               =  -1.65      163  |   -1.71 2994 |   +0.06 1494 |  -14.02 2543 |  Northwestern St.
2719  Caleb Thomas              =  -1.65       57  |   -0.83 2522 |   -0.82 2525 |  -20.37 2807 |  Lehigh
2720  Maguire Mitchell          =  -1.65      195  |   -1.37 2871 |   -0.29 1953 |   -8.22 2151 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  DaJohn Craig              =  -1.66       83  |   -1.55 2949 |   -0.11 1697 |  -19.18 2762 |  Coastal Carolina
2722  David Castillo            =  -1.66      178  |   -0.60 2268 |   -1.06 2701 |   -3.20 1786 |  Santa Clara
2723  JJ Starling               =  -1.66      135  |   -1.46 2916 |   -0.20 1825 |  -14.48 2562 |  Buffalo
2724  Tybo Bailey               =  -1.67      118  |   -1.11 2706 |   -0.56 2269 |  -17.67 2711 |  Southeastern La.
2725  Riley Fox                 =  -1.67      235  |   -0.74 2430 |   -0.93 2614 |   -8.95 2223 |  Yale
2726  Aleksa Ristic             =  -1.67       98  |   -0.74 2431 |   -0.93 2615 |  -12.40 2435 |  Belmont
2727  Keziah Ekissi             =  -1.67      130  |   +0.09 1504 |   -1.77 3012 |  -10.01 2297 |  CSUN
2728  Daveyon Lydner            =  -1.67       84  |   -0.87 2549 |   -0.80 2507 |  -24.21 2934 |  Coppin St.
2729  Alphonzo Billups III      =  -1.68      208  |   -0.46 2102 |   -1.21 2799 |   -9.70 2272 |  Longwood
2730  Brock Scholl              =  -1.68       68  |   -0.84 2523 |   -0.84 2541 |  -25.98 2979 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Chris Walker              =  -1.68      147  |   -1.43 2894 |   -0.25 1912 |  -21.50 2853 |  Norfolk St.
2732  Xavier Abreu              =  -1.68      104  |   -0.25 1884 |   -1.43 2914 |   -8.17 2146 |  Col. of Charleston
2733  Zack Parks                =  -1.68      161  |   -1.12 2720 |   -0.56 2271 |   -7.58 2102 |  North Dakota
2734  Chase Rawlins             =  -1.68      132  |   -1.09 2686 |   -0.60 2317 |   -4.79 1907 |  UC Davis
2735  Emmett Marquardt          =  -1.69      175  |   -0.83 2516 |   -0.86 2555 |  -16.08 2631 |  Eastern Wash.
2736  Makoi Mabor Makoi         =  -1.69      176  |   -0.90 2563 |   -0.80 2503 |  -14.74 2577 |  Mercer
2737  Magnus Entenmann          =  -1.70      161  |   -0.65 2314 |   -1.05 2697 |  -22.54 2894 |  Stetson
2738  Jack Sullivan             =  -1.70      201  |   -0.82 2510 |   -0.88 2564 |  -10.06 2299 |  Yale
2739  Victor Ezeh               =  -1.71      114  |   -1.25 2805 |   -0.45 2162 |  -24.26 2937 |  UMES
2740  James Evans Jr.           =  -1.71       73  |   -1.90 3035 |   +0.19 1313 |  -16.27 2645 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  LoLo Rudolph              =  -1.71       63  |   -0.65 2316 |   -1.07 2708 |  -25.04 2956 |  Montana
2742  Justin Page               =  -1.72      124  |   -0.33 1949 |   -1.39 2896 |  -26.48 2991 |  Southern U.
2743  Adrame Diongue            =  -1.72       92  |   -0.78 2463 |   -0.94 2629 |  -21.35 2850 |  New Mexico St.
2744  Yesan Warren              =  -1.72       64  |   -1.70 2992 |   -0.02 1586 |  -28.07 3009 |  Southern Ind.
2745  Dan Mukuna                =  -1.72      150  |   -1.51 2935 |   -0.21 1845 |  -17.12 2687 |  A&M-Corpus Christi
2746  Anthony Breland           =  -1.73       90  |   -1.04 2662 |   -0.69 2404 |  -24.49 2940 |  Southern Utah
2747  Anton Safin               =  -1.74       70  |   -0.34 1965 |   -1.40 2903 |  -18.77 2748 |  California Baptist
2748  Iliam Fevry               =  -1.74       69  |   -0.69 2373 |   -1.05 2695 |  -12.50 2439 |  South Dakota
2749  Devin Dinkins             =  -1.74       64  |   -1.21 2779 |   -0.53 2244 |  -21.73 2862 |  Delaware
2750  Chol Machot               =  -1.74       81  |   -1.38 2877 |   -0.36 2051 |   -5.91 1991 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Mason Porter-Brown        =  -1.74      110  |   -0.77 2460 |   -0.97 2646 |   -8.34 2163 |  Fla. Atlantic
2752  Mekhi Connor              =  -1.74      133  |   -1.31 2840 |   -0.43 2126 |  -17.47 2701 |  UIW
2753  Darrae Goodwin            =  -1.74      174  |   -1.55 2950 |   -0.19 1821 |  -16.98 2682 |  UIW
2754  Jayden Teat               =  -1.74      127  |   -0.66 2324 |   -1.08 2722 |  -21.66 2858 |  Le Moyne
2755  Mark Brown                =  -1.74      143  |   -0.29 1918 |   -1.46 2923 |  -22.46 2892 |  Utah Tech
2756  Xander Wedlow             =  -1.75       87  |   -1.25 2808 |   -0.49 2198 |  -26.36 2988 |  Texas Southern
2757  David Terrell Jr.         =  -1.75      152  |   -0.58 2241 |   -1.16 2773 |   +2.57 1312 |  SMU
2758  Hunter Caldwell           =  -1.75      138  |   -1.51 2933 |   -0.24 1891 |  -16.78 2672 |  Northern Colo.
2759  Sean Blake                =  -1.75      123  |   -1.48 2921 |   -0.27 1932 |  -16.60 2661 |  Ball St.
2760  David Jevtic              =  -1.75      155  |   -0.63 2299 |   -1.12 2741 |  -18.86 2754 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jayden Wright             =  -1.75      100  |   -1.28 2827 |   -0.47 2180 |  -32.32 3058 |  Eastern Ill.
2762  Villiam Garcia Adsten     =  -1.75      151  |   -1.84 3028 |   +0.09 1456 |  -13.47 2497 |  Maine
2763  Alexander Lesburt Jr.     =  -1.75      156  |   -1.20 2770 |   -0.56 2267 |  -13.93 2533 |  Merrimack
2764  Fontaine Williams, Jr.    =  -1.76      138  |   -1.46 2915 |   -0.30 1965 |  -15.51 2613 |  Southeast Mo. St.
2765  Cayden Ward               =  -1.76      137  |   -0.32 1947 |   -1.44 2916 |  -17.76 2714 |  Cal Poly
2766  Harrison Pickett          =  -1.76      120  |   -1.77 3010 |   +0.01 1558 |  -35.23 3078 |  Ark.-Pine Bluff
2767  Will Gerdes               =  -1.76       77  |   -0.52 2173 |   -1.24 2819 |  -19.33 2766 |  UNI
2768  Sidi Gueye                =  -1.76       73  |   +0.10 1492 |   -1.86 3026 |  -12.62 2450 |  Santa Clara
2769  Ace Talbert               =  -1.77      115  |   -1.28 2829 |   -0.48 2189 |  -24.07 2932 |  Gardner-Webb
2770  Leo Beath                 =  -1.77      146  |   -0.29 1921 |   -1.48 2930 |  -10.99 2355 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Danny Young               =  -1.77      135  |   -1.61 2966 |   -0.17 1772 |  -13.99 2540 |  New Haven
2772  Casey Jones               =  -1.77       80  |   -1.13 2726 |   -0.65 2359 |  -16.50 2655 |  Washington St.
2773  Duane Thompson            =  -1.77      184  |   -0.65 2318 |   -1.12 2743 |  -12.84 2465 |  Bryant
2774  Cam Cole                  =  -1.77      159  |   -2.35 3084 |   +0.58  837 |  -14.77 2583 |  Navy
2775  Terrence Hampton Jr.      =  -1.78      101  |   -0.57 2227 |   -1.20 2795 |  -21.94 2869 |  Alabama St.
2776  Jalen Calloway            =  -1.78      104  |   -0.34 1959 |   -1.44 2919 |  -34.01 3071 |  Eastern Ill.
2777  Josh Townley-Thomas       =  -1.79       97  |   -0.98 2610 |   -0.81 2509 |  -13.83 2525 |  South Dakota
2778  Will Fowler               =  -1.79      100  |   -1.79 3015 |   +0.00 1561 |  -18.29 2730 |  Canisius
2779  Anastasios Rozakeas       =  -1.79       91  |   -1.41 2888 |   -0.38 2075 |  -19.75 2784 |  Mount St. Mary's
2780  Maleek Arington           =  -1.79      161  |   -1.08 2684 |   -0.71 2417 |   +0.06 1514 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Jah'Likai King            =  -1.79      195  |   +0.11 1484 |   -1.90 3034 |   -8.40 2170 |  Little Rock
2782  Adam Tokpah               =  -1.79      119  |   -1.43 2901 |   -0.36 2047 |  -29.96 3035 |  Alcorn
2783  Liam McChesney            =  -1.79       95  |   -0.52 2167 |   -1.28 2839 |  -21.06 2841 |  Manhattan
2784  Christian Jones           =  -1.80      152  |   -1.03 2659 |   -0.76 2465 |   -5.81 1984 |  UMass Lowell
2785  Ace Valentine             =  -1.80      190  |   -0.71 2395 |   -1.09 2728 |  -17.54 2707 |  Robert Morris
2786  Fazl Oshodi               =  -1.80      128  |   -1.29 2833 |   -0.51 2217 |   -8.11 2140 |  Marshall
2787  Jamai Felt                =  -1.81       74  |   -0.66 2330 |   -1.15 2763 |  -16.80 2673 |  Little Rock
2788  Papa Kounta               =  -1.81       67  |   -0.75 2442 |   -1.06 2705 |  -16.09 2632 |  UAlbany
2789  Tristen Wilson            =  -1.81      207  |   -2.16 3067 |   +0.34 1108 |  -13.37 2491 |  Holy Cross
2790  Julien Smith              =  -1.82       64  |   -2.75 3095 |   +0.93  515 |  -24.42 2939 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Clem Edomwonyin           =  -1.82       81  |   -0.67 2345 |   -1.15 2768 |  -18.13 2724 |  Drexel
2792  Oliver Kullamäe           =  -1.82       93  |   -0.01 1614 |   -1.81 3018 |   -8.08 2136 |  San Jose St.
2793  Joel Cwik                 =  -1.82      101  |   -1.10 2697 |   -0.72 2433 |  -21.63 2856 |  Winthrop
2794  Latif Diouf               =  -1.82      128  |   -0.63 2290 |   -1.20 2792 |  -14.51 2564 |  Kent St.
2795  Gideon Ekukwai            =  -1.83       87  |   -1.01 2640 |   -0.82 2524 |  -17.93 2720 |  Delaware St.
2796  Paul McMillan IV          =  -1.83      160  |   -0.88 2556 |   -0.94 2627 |  -18.39 2735 |  Alabama St.
2797  Jordan Pennick            =  -1.83      157  |   -0.74 2435 |   -1.09 2723 |  -10.44 2320 |  Navy
2798  Guzman Vasilic            =  -1.84      148  |   -0.86 2542 |   -0.98 2648 |  -16.75 2669 |  Cal Poly
2799  Eli DeLaurier             =  -1.84      105  |   -0.17 1783 |   -1.66 2987 |  -10.22 2309 |  East Carolina
2800  Zavier Fitch              =  -1.84      121  |   -0.02 1615 |   -1.82 3019 |  -14.70 2574 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Justin Jones              =  -1.84      108  |   -0.92 2574 |   -0.92 2609 |  -24.02 2930 |  Norfolk St.
2802  Jaiden Feroah             =  -1.85      193  |   -0.84 2524 |   -1.01 2671 |  -17.80 2715 |  Southern Utah
2803  Anthony Finkley           =  -1.85      144  |   -0.60 2265 |   -1.25 2824 |  -10.26 2311 |  La Salle
2804  Jaxon Olvera              =  -1.85      187  |   -0.47 2117 |   -1.38 2886 |   -8.11 2141 |  Portland
2805  JR Jacobs                 =  -1.85      165  |   -1.22 2788 |   -0.63 2346 |  -18.41 2736 |  FDU
2806  Andrija Radojevic         =  -1.85       73  |   -0.44 2079 |   -1.41 2909 |  -20.46 2809 |  North Dakota
2807  Jonas Zilinskas           =  -1.85      114  |   -0.55 2208 |   -1.30 2854 |  -13.70 2511 |  California Baptist
2808  Camden Thompson           =  -1.86      152  |   -0.47 2112 |   -1.39 2893 |  -22.05 2877 |  Oakland
2809  Elijah Crispin            =  -1.86      105  |   -2.10 3062 |   +0.24 1248 |  -19.94 2795 |  Bryant
2810  Griffin Barrouk           =  -1.86      150  |   +0.55  994 |   -2.41 3088 |  -13.48 2498 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Deondrea Lindsey          =  -1.87       92  |   -1.14 2742 |   -0.72 2432 |  -25.22 2962 |  Tennessee St.
2812  Chamberlain Burgess       =  -1.87      109  |   -1.41 2886 |   -0.46 2172 |  -19.08 2761 |  Weber St.
2813  Treyvon Maddox            =  -1.87       57  |   -0.48 2137 |   -1.39 2892 |  -15.50 2612 |  UNCW
2814  Kendall Blue              =  -1.87      104  |   -0.37 1987 |   -1.51 2936 |   -9.17 2238 |  St. Thomas (MN)
2815  Vophcy Prophete           =  -1.88      100  |   -0.82 2506 |   -1.06 2700 |  -23.52 2921 |  FDU
2816  Landren Blocker           =  -1.88       59  |   -0.92 2575 |   -0.96 2638 |  -28.38 3012 |  Southeast Mo. St.
2817  Caleb McAbee              =  -1.88       84  |   -0.94 2592 |   -0.93 2616 |  -19.24 2765 |  Campbell
2818  Angel Montas Jr.          =  -1.88      148  |   -0.48 2133 |   -1.40 2901 |  -11.38 2377 |  Toledo
2819  Olavi Suutela             =  -1.88       82  |   +0.03 1565 |   -1.90 3035 |  -16.26 2643 |  UC San Diego
2820  Jordan Briggs             =  -1.88      138  |   -1.11 2713 |   -0.76 2466 |  -23.78 2922 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Kobe Butler               =  -1.88       73  |   -1.03 2660 |   -0.85 2548 |  -29.92 3032 |  Jackson St.
2822  Isaac Palmer              =  -1.90       68  |   -0.78 2465 |   -1.12 2742 |  -30.63 3045 |  Idaho St.
2823  Christian Barnes          =  -1.90       77  |   -1.58 2962 |   -0.32 1984 |  -22.34 2887 |  South Carolina St.
2824  Kam Wylie                 =  -1.90       64  |   -1.10 2700 |   -0.80 2505 |  -31.55 3051 |  Rider
2825  Ibrahim Olajuwon          =  -1.91       60  |   -1.24 2798 |   -0.66 2375 |  -36.75 3082 |  Southern U.
2826  Josh Holloway             =  -1.91       75  |   -0.67 2339 |   -1.24 2823 |  -17.34 2693 |  Memphis
2827  Keyshawn Mitchell         =  -1.92      166  |   -1.79 3017 |   -0.12 1717 |  -10.86 2346 |  Iona
2828  Or Ashkenazi              =  -1.92       68  |   -0.60 2269 |   -1.32 2860 |  -28.23 3010 |  Lipscomb
2829  Yanis Ndjonga             =  -1.92      152  |   -1.00 2635 |   -0.92 2604 |  -17.31 2688 |  Southeastern La.
2830  Treven Raymon             =  -1.93       85  |   -1.01 2643 |   -0.92 2598 |  -19.88 2793 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Ladji Dembele             =  -1.93      100  |   -0.16 1776 |   -1.76 3011 |  -15.64 2617 |  Washington St.
2832  Carter Evanson            =  -1.93      189  |   -0.59 2245 |   -1.34 2872 |   -7.58 2101 |  North Dakota
2833  Spencer Elliott           =  -1.93       64  |   -0.97 2608 |   -0.96 2640 |  -15.48 2609 |  UNCW
2834  Jonathan Noudjihidi       =  -1.93       72  |   -1.48 2920 |   -0.46 2170 |  -25.03 2955 |  Saint Peter's
2835  Josh Pratt                =  -1.93      134  |   -1.43 2897 |   -0.50 2212 |   -1.19 1634 |  Columbia
2836  Rontavious Blackshear     =  -1.94       58  |   -0.92 2579 |   -1.01 2673 |  -30.22 3039 |  Niagara
2837  Roderick Williams Jr      =  -1.94      107  |   -0.56 2217 |   -1.38 2887 |  -13.31 2490 |  South Alabama
2838  Kean Webb                 =  -1.95       68  |   -1.40 2883 |   -0.54 2255 |  -25.22 2961 |  UAlbany
2839  Tyler Ringgold            =  -1.95      193  |   -0.73 2418 |   -1.22 2804 |   -9.53 2262 |  Tulane
2840  Travelle Bryson           =  -1.95       84  |   -1.35 2863 |   -0.59 2313 |  -20.99 2836 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Iverson King              =  -1.95       95  |   -0.32 1942 |   -1.63 2984 |  -21.28 2846 |  Presbyterian
2842  Josh Smith                =  -1.95      104  |   -1.24 2801 |   -0.71 2420 |  -11.57 2385 |  Duquesne
2843  Deandre Jones             =  -1.96      115  |   -1.71 2993 |   -0.25 1913 |  -22.18 2885 |  Cleveland St.
2844  Amont'e Allen-Johnson     =  -1.96      209  |   -0.80 2484 |   -1.17 2777 |  -14.00 2541 |  USC Upstate
2845  Hussain Williams          =  -1.98      105  |   -1.55 2952 |   -0.43 2117 |  -24.68 2946 |  Coppin St.
2846  Josiah Coleman            =  -1.98      162  |   -3.22 3102 |   +1.24  300 |   -8.98 2227 |  New Hampshire
2847  Jason Kimbrough Jr.       =  -1.98      208  |   -0.68 2358 |   -1.30 2851 |  -21.55 2854 |  Texas Southern
2848  Ryan Williams             =  -1.98       79  |   -0.45 2091 |   -1.53 2951 |  -24.65 2944 |  Northeastern
2849  Jaylen Peterson           =  -1.99      165  |   -0.69 2369 |   -1.30 2852 |  -18.77 2749 |  Presbyterian
2850  LeBron Thomas             =  -2.00       64  |   -1.22 2786 |   -0.78 2478 |  -29.94 3033 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Rayzhon Bergersen         =  -2.00       88  |   -1.42 2890 |   -0.59 2304 |   -8.20 2149 |  Boise St.
2852  Donovan Rakotonanahary    =  -2.01      148  |   -0.91 2571 |   -1.10 2730 |  -16.40 2652 |  Northern Ky.
2853  Cortez Graham-Howard      =  -2.01       77  |   -0.99 2627 |   -1.02 2674 |  -25.39 2964 |  North Ala.
2854  Kase Wynott               =  -2.01      137  |   -0.84 2530 |   -1.17 2776 |  -12.93 2471 |  Idaho
2855  Teon Tindal               =  -2.02       78  |   -1.11 2707 |   -0.91 2590 |  -20.62 2813 |  South Carolina St.
2856  Ralph Martino Jr.         =  -2.02      106  |   -0.87 2547 |   -1.15 2762 |  -28.37 3011 |  Florida A&M
2857  Tajae Jones               =  -2.02       98  |   -1.49 2928 |   -0.53 2242 |  -32.47 3060 |  Wagner
2858  Jamias Ferere             =  -2.02      117  |   +0.27 1279 |   -2.29 3078 |  -25.79 2974 |  Gardner-Webb
2859  Parrish Edmond, Jr.       =  -2.02       98  |   -0.79 2480 |   -1.23 2811 |  -13.21 2486 |  Siena
2860  Jovan Ristic              =  -2.03      175  |   -1.69 2990 |   -0.33 2006 |  -16.72 2664 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Vasean Allette            =  -2.03      229  |   -1.35 2858 |   -0.68 2399 |  -14.18 2550 |  LIU
2862  Reece Hagy                =  -2.03       75  |   -1.32 2842 |   -0.71 2428 |  -15.48 2608 |  IU Indy
2863  Jalen Griffith            =  -2.04      104  |   -1.22 2787 |   -0.81 2515 |  -23.13 2916 |  Eastern Wash.
2864  Ollie Engen               =  -2.04      311  |   -1.26 2811 |   -0.78 2481 |   -5.41 1948 |  UAlbany
2865  Nasir Muhammad            =  -2.04      125  |   -1.18 2754 |   -0.86 2557 |  -11.20 2369 |  Delaware St.
2866  Andre Pasha               =  -2.04      191  |   -1.82 3023 |   -0.22 1871 |  -12.59 2445 |  Bryant
2867  Nick Richart              =  -2.04       91  |   -1.00 2637 |   -1.04 2686 |  -14.61 2568 |  California Baptist
2868  Derrian Ford              =  -2.05      199  |   -0.71 2389 |   -1.34 2869 |   -7.67 2112 |  Temple
2869  Adrian Petkovic           =  -2.05       56  |   -1.48 2923 |   -0.57 2284 |  -21.98 2871 |  Drexel
2870  Darrion Sutton            =  -2.05       95  |   -1.28 2828 |   -0.77 2476 |  -21.03 2839 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Keenan Garner             =  -2.06      164  |   +0.20 1376 |   -2.25 3073 |  -12.58 2444 |  Central Mich.
2872  Cam Estevez               =  -2.06      127  |   -2.00 3051 |   -0.06 1633 |  -29.15 3023 |  Wagner
2873  Quincy Allen              =  -2.07      147  |   -0.43 2063 |   -1.63 2982 |  -20.19 2799 |  Southeastern La.
2874  Carson Smith              =  -2.07       56  |   +0.21 1363 |   -2.28 3077 |  -33.49 3068 |  North Dakota St.
2875  Manning Shareef           =  -2.08      112  |   -0.87 2550 |   -1.21 2796 |  -21.31 2848 |  Northern Colo.
2876  Jacoi Hutchinson          =  -2.08      189  |   -1.38 2878 |   -0.70 2413 |  -11.82 2395 |  Troy
2877  Petar Ivancic             =  -2.09       75  |   -0.87 2544 |   -1.22 2809 |  -14.95 2587 |  CSU Bakersfield
2878  Michael Wilson Jr.        =  -2.09      242  |   -1.13 2731 |   -0.96 2639 |  -13.75 2518 |  Canisius
2879  DJ Davis                  =  -2.09      125  |   -0.57 2230 |   -1.52 2944 |  -26.37 2989 |  Jackson St.
2880  Greg Grays Jr.            =  -2.09       95  |   -0.62 2285 |   -1.48 2927 |  -27.85 3006 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Matar Diop                =  -2.11       73  |   -1.37 2874 |   -0.74 2448 |  -31.96 3053 |  Lindenwood
2882  Dani Pounds               =  -2.12       90  |   -1.44 2904 |   -0.68 2395 |  -23.08 2910 |  Louisiana
2883  Dante Kearse              =  -2.12      122  |   +0.14 1451 |   -2.26 3074 |  -21.00 2837 |  Queens (NC)
2884  Dehrio McCaskill          =  -2.13      133  |   -1.29 2831 |   -0.83 2534 |  -20.26 2802 |  SIUE
2885  Chuck Hare                =  -2.14      150  |   -0.81 2498 |   -1.33 2867 |  -17.85 2718 |  Holy Cross
2886  Jacen Holloway            =  -2.14      203  |   -1.55 2948 |   -0.60 2315 |  -12.79 2460 |  Army West Point
2887  Coen Collier              =  -2.15      110  |   -1.74 3003 |   -0.41 2100 |  -19.64 2780 |  USC Upstate
2888  Ashton Hardaway           =  -2.18       60  |   -1.76 3008 |   -0.42 2107 |  -33.56 3069 |  Coastal Carolina
2889  Shaedon Simpson           =  -2.18       75  |   -1.45 2908 |   -0.74 2442 |  -27.76 3004 |  Saint Peter's
2890  Noah Limol                =  -2.18       74  |   -1.17 2752 |   -1.01 2670 |  -25.47 2967 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Luca Soroa Schaller       =  -2.19      207  |   -0.58 2238 |   -1.61 2973 |  -18.96 2759 |  Bucknell
2892  Jacob Wassler             =  -2.20      171  |   -0.35 1971 |   -1.85 3023 |  -16.35 2648 |  Bellarmine
2893  Brendan Johnson           =  -2.20      234  |   -2.02 3054 |   -0.18 1795 |  -20.81 2827 |  Coppin St.
2894  Dyllan Thompson           =  -2.21      102  |   -0.69 2376 |   -1.52 2943 |  -24.97 2952 |  Weber St.
2895  Zach Kraft                =  -2.21      175  |   -0.69 2370 |   -1.52 2946 |   -9.70 2271 |  North Dakota
2896  Adam Boyd                 =  -2.21      103  |   -1.84 3027 |   -0.37 2058 |   -7.68 2114 |  Louisiana Tech
2897  Jeremiah Hammond          =  -2.21      113  |   -0.54 2197 |   -1.67 2988 |  -19.49 2773 |  Northern Colo.
2898  Je'kel Cotton             =  -2.21       88  |   -0.02 1616 |   -2.19 3068 |  -28.96 3022 |  Detroit Mercy
2899  Rich Brisco               =  -2.21      167  |   -1.05 2668 |   -1.16 2771 |  -22.94 2907 |  Rider
2900  Aris Rodriguez            =  -2.21      117  |   -0.81 2493 |   -1.41 2908 |  -25.52 2968 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Braylon Jackson           =  -2.22       63  |   -1.38 2876 |   -0.84 2542 |  -28.59 3015 |  South Carolina St.
2902  Favour Aire               =  -2.23       80  |   -1.42 2891 |   -0.81 2518 |  -33.01 3065 |  Coppin St.
2903  KJ Greene                 =  -2.24      224  |   -1.29 2832 |   -0.94 2628 |   -9.07 2233 |  Tulane
2904  Kyrell Shaw               =  -2.24       73  |   -1.20 2771 |   -1.04 2689 |  -30.59 3044 |  Morehead St.
2905  Ewan Steele               =  -2.25       83  |   -1.61 2967 |   -0.64 2352 |  -31.51 3050 |  Stonehill
2906  Kedrick Osby              =  -2.25      128  |   -1.23 2792 |   -1.02 2676 |  -20.66 2818 |  LSU New Orleans
2907  Raysean Johnson           =  -2.25      129  |   -1.47 2917 |   -0.78 2484 |  -21.90 2867 |  FDU
2908  Gavin Welch               =  -2.25      147  |   -0.78 2470 |   -1.47 2924 |  -33.24 3066 |  Eastern Ill.
2909  Rex Stirling              =  -2.25       79  |   -1.44 2905 |   -0.81 2510 |  -32.07 3056 |  Jacksonville
2910  Caleb Cameron             =  -2.26      179  |   -0.32 1940 |   -1.94 3039 |  -27.50 2999 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Quincy Wadley             =  -2.26       67  |   -0.60 2267 |   -1.66 2985 |  -16.11 2634 |  Oklahoma
2912  Chase Dawson              =  -2.26      152  |   -0.54 2194 |   -1.73 3004 |  -21.71 2860 |  Morehead St.
2913  Titas Sargiunas           =  -2.27      220  |   -1.11 2705 |   -1.16 2772 |  -13.02 2477 |  Lipscomb
2914  Zine Eddine Bedri         =  -2.27       94  |   -0.56 2218 |   -1.71 2998 |  -11.81 2394 |  San Jose St.
2915  Kyle Morgan               =  -2.27      157  |   -1.07 2677 |   -1.21 2797 |  -15.33 2605 |  Winthrop
2916  Vince Dawson III          =  -2.28      122  |   -0.53 2181 |   -1.75 3007 |  -23.80 2923 |  Morehead St.
2917  Christian Richardson      =  -2.29      100  |   -0.65 2317 |   -1.63 2983 |  -38.59 3086 |  Alcorn
2918  Rokas Zilys               =  -2.29      112  |   -1.58 2963 |   -0.70 2416 |  -13.56 2502 |  VMI
2919  Geon Hutchins             =  -2.29      112  |   -1.56 2957 |   -0.73 2440 |  -20.03 2797 |  UNI
2920  Kelcy Phipps              =  -2.31      156  |   -1.49 2927 |   -0.82 2523 |  -19.46 2772 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Nate Fouts                =  -2.31      176  |   -0.86 2540 |   -1.45 2921 |  -16.13 2635 |  Canisius
2922  John St. Germain III      =  -2.31      119  |   -2.07 3060 |   -0.24 1885 |  -20.92 2831 |  Holy Cross
2923  Shelton Henton            =  -2.31       66  |   -1.00 2634 |   -1.31 2858 |  -30.55 3043 |  Lafayette
2924  Mike James                =  -2.31      121  |   -0.90 2567 |   -1.41 2910 |  -25.11 2958 |  Alabama St.
2925  Mekhi Fitts               =  -2.32      132  |   -1.50 2930 |   -0.82 2522 |  -19.83 2789 |  Grambling
2926  Maxime Carrio             =  -2.32       82  |   -1.21 2774 |   -1.11 2738 |  -22.36 2889 |  East Texas A&M
2927  Sayed Sayed               =  -2.32      110  |   -1.92 3037 |   -0.40 2091 |  -27.17 2996 |  Texas Southern
2928  Kaden Stuckey             =  -2.32       87  |   -0.49 2143 |   -1.83 3021 |  -34.15 3073 |  Le Moyne
2929  Pearse McGuinn            =  -2.32      104  |   -0.46 2100 |   -1.86 3025 |  -25.82 2975 |  Stonehill
2930  Jaylen Wharton            =  -2.33       87  |   -0.93 2580 |   -1.40 2907 |  -33.68 3070 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Mark Lavrenov             =  -2.34      161  |   -0.99 2622 |   -1.35 2878 |  -18.56 2744 |  New Mexico St.
2932  Juok Riak                 =  -2.35       85  |   -0.84 2525 |   -1.51 2942 |  -29.65 3028 |  Southern Utah
2933  John Roland               =  -2.35       74  |   -0.48 2124 |   -1.87 3030 |  -23.12 2914 |  William & Mary
2934  Tanner Cuff               =  -2.35      133  |   -1.06 2671 |   -1.29 2846 |   -9.58 2267 |  Hawaii
2935  Luke Mayberry             =  -2.36       70  |   -1.62 2969 |   -0.74 2443 |  -27.97 3008 |  Navy
2936  Kevin McCarthy            =  -2.36      160  |   -1.15 2744 |   -1.21 2800 |  -15.18 2593 |  Army West Point
2937  Brady Loughlin            =  -2.36      198  |   -1.72 2997 |   -0.64 2353 |   -7.88 2127 |  Brown
2938  Khayri Dunn               =  -2.37      146  |   -0.47 2123 |   -1.89 3033 |  -20.24 2801 |  UNC Asheville
2939  Jude Haigh                =  -2.37      101  |   -1.18 2757 |   -1.19 2791 |  -25.39 2963 |  Holy Cross
2940  Kahlil Singleton          =  -2.37      128  |   -2.04 3056 |   -0.33 2004 |  -20.64 2817 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jamie Phillips Jr.        =  -2.37      174  |   +0.13 1464 |   -2.50 3093 |  -18.44 2737 |  Jacksonville
2942  Taison Chatman            =  -2.38      117  |   -1.73 2999 |   -0.65 2365 |  -10.88 2348 |  Utah
2943  Sean Griffin              =  -2.38       87  |   -1.88 3029 |   -0.50 2209 |  -25.20 2960 |  Navy
2944  Steven Huan               =  -2.39       68  |   -2.16 3068 |   -0.22 1870 |  -30.82 3047 |  UMBC
2945  Patrick O'Brien           =  -2.39      128  |   -1.89 3032 |   -0.50 2207 |  -24.79 2948 |  Bucknell
2946  Tayshaun Wells            =  -2.40      134  |   -1.06 2673 |   -1.34 2870 |  -26.15 2983 |  Gardner-Webb
2947  Aaron Powell              =  -2.41      101  |   -1.32 2843 |   -1.09 2727 |  -24.67 2945 |  Weber St.
2948  Jess Esso Essis           =  -2.42      144  |   -2.20 3071 |   -0.22 1857 |  -19.41 2770 |  Cal Poly
2949  Nassim Mashhour           =  -2.42      261  |   -0.47 2103 |   -1.96 3044 |  -21.73 2863 |  Oakland
2950  Chris Fields Jr.          =  -2.42      256  |   -0.55 2212 |   -1.87 3027 |  -21.65 2857 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Daniel Johnson            =  -2.43      151  |   -0.64 2308 |   -1.79 3015 |  -23.09 2912 |  Bethune-Cookman
2952  Nigel Thomas              =  -2.43      100  |   -0.84 2529 |   -1.59 2968 |  -36.41 3079 |  Alcorn
2953  Seth Brown                =  -2.43      159  |   -1.70 2991 |   -0.73 2441 |  -24.39 2938 |  Gardner-Webb
2954  Ethan Duncan              =  -2.44      147  |   -1.13 2730 |   -1.30 2855 |  -12.73 2457 |  California Baptist
2955  Daniel Michelini-Jackson  =  -2.44      167  |   -1.14 2732 |   -1.31 2857 |  -18.80 2751 |  A&M-Corpus Christi
2956  Armani Mighty             =  -2.44       60  |   -1.65 2982 |   -0.79 2491 |  -15.29 2600 |  Pittsburgh
2957  Jayden Kelsey             =  -2.45      140  |   -0.92 2573 |   -1.53 2956 |  -12.96 2474 |  Binghamton
2958  Eddie Cooke III           =  -2.45      119  |   -2.34 3083 |   -0.11 1701 |  -24.86 2949 |  Robert Morris
2959  Truman Byrne              =  -2.45      161  |   -0.65 2315 |   -1.80 3016 |  -18.99 2760 |  Lipscomb
2960  Ty Francis                =  -2.45      127  |   -1.55 2954 |   -0.90 2585 |  -23.91 2927 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Eddie Placer              =  -2.47      135  |   -0.94 2589 |   -1.53 2955 |  -19.60 2776 |  North Florida
2962  Kaden Rickard             =  -2.47       98  |   -1.60 2965 |   -0.87 2561 |  -13.48 2499 |  Kennesaw St.
2963  Jah-Mel Bruce             =  -2.48      112  |   -1.72 2996 |   -0.77 2468 |  -20.77 2825 |  Nicholls
2964  Grant Stubblefield        =  -2.48      197  |   -1.48 2924 |   -1.00 2665 |  -17.48 2702 |  Omaha
2965  Jayden Moore              =  -2.49      116  |   -1.27 2818 |   -1.22 2806 |  -16.57 2660 |  North Dakota
2966  Jo Van Buggenhout         =  -2.50       92  |   -1.37 2870 |   -1.13 2747 |  -21.80 2866 |  Sacred Heart
2967  Ethan Blackmon            =  -2.50       70  |   -1.35 2861 |   -1.15 2764 |  -21.05 2840 |  Louisiana Tech
2968  Anthony Arrington, Jr.    =  -2.51      156  |   -1.12 2718 |   -1.38 2889 |  -17.95 2721 |  Mount St. Mary's
2969  Devon Arlington           =  -2.51      117  |   -1.16 2747 |   -1.35 2876 |  -23.36 2918 |  Stonehill
2970  Luke Soden                =  -2.52      134  |   -0.35 1972 |   -2.17 3067 |  -22.69 2898 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Jordan Skyers             =  -2.53      182  |   -1.04 2665 |   -1.49 2931 |  -21.75 2864 |  Norfolk St.
2972  Royal Blue Smith          =  -2.53      121  |   -0.58 2237 |   -1.95 3041 |  -10.54 2326 |  Arkansas St.
2973  Phillip Tillman           =  -2.53      230  |   -1.90 3033 |   -0.63 2343 |  -22.02 2875 |  ULM
2974  Roman Miller              =  -2.54       71  |   -0.80 2490 |   -1.74 3005 |  -37.45 3083 |  Stetson
2975  J.C. Riley Jr.            =  -2.55       79  |   -0.60 2255 |   -1.95 3043 |  -31.98 3054 |  Norfolk St.
2976  Deven Bates               =  -2.55       80  |   -1.29 2830 |   -1.26 2832 |  -20.89 2829 |  Louisiana Tech
2977  Jamyron Keller            =  -2.56      118  |   -1.64 2977 |   -0.93 2612 |  -22.02 2876 |  Louisiana
2978  Nick Jones                =  -2.58       81  |   -1.45 2911 |   -1.13 2752 |  -26.28 2987 |  LSU New Orleans
2979  Jakai Sanders             =  -2.59      124  |   -1.07 2679 |   -1.51 2940 |  -25.46 2966 |  Monmouth
2980  Sadiku Ibine Ayo          =  -2.59      145  |   -0.97 2607 |   -1.61 2976 |  -13.84 2527 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Godswill Erheriene        =  -2.61      174  |   -1.78 3013 |   -0.83 2529 |  -19.78 2785 |  UIW
2982  Robert Cowherd            =  -2.63      112  |   -0.80 2488 |   -1.83 3020 |  -29.54 3026 |  ULM
2983  JR Bartelus               =  -2.65      131  |   -2.22 3072 |   -0.43 2118 |  -23.85 2926 |  North Florida
2984  Josiah Dunham             =  -2.65      129  |   -2.12 3063 |   -0.53 2243 |  -23.50 2920 |  Southern Ind.
2985  Ty Bevins                 =  -2.67      184  |   -0.66 2332 |   -2.00 3051 |  -22.93 2905 |  Rider
2986  Kehlin Farooq             =  -2.68      180  |   +0.14 1444 |   -2.82 3099 |  -25.54 2969 |  Texas Southern
2987  Caden Hawkins             =  -2.69       58  |   -0.81 2501 |   -1.87 3029 |  -29.74 3030 |  Southern Ill.
2988  Xavier Istomin-Monroe     =  -2.69      131  |   -1.31 2839 |   -1.38 2885 |  -30.16 3038 |  Detroit Mercy
2989  Brett Wright              =  -2.69      127  |   -0.41 2041 |   -2.28 3076 |  -20.74 2824 |  Long Beach St.
2990  Flash Burton              =  -2.69      188  |   -2.18 3070 |   -0.51 2225 |  -19.61 2778 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Andrew Crawford           =  -2.70      141  |   -2.30 3079 |   -0.39 2082 |  -22.17 2882 |  Northern Colo.
2992  Kyle Pock                 =  -2.70       72  |   -1.13 2727 |   -1.57 2966 |  -27.29 2997 |  UNI
2993  Willie Foster             =  -2.70      221  |   -1.42 2893 |   -1.28 2840 |  -16.23 2641 |  Northern Ky.
2994  Caleb Williams            =  -2.71      152  |   -0.83 2514 |   -1.89 3031 |  -21.68 2859 |  Jacksonville
2995  Aaron Hall                =  -2.71       79  |   -1.66 2983 |   -1.06 2703 |  -37.65 3084 |  Southern U.
2996  Drew McKenna              =  -2.73      146  |   -3.46 3103 |   +0.73  672 |  -16.18 2639 |  New Hampshire
2997  Nikk Williams             =  -2.74      126  |   -1.97 3047 |   -0.77 2472 |  -29.50 3025 |  Jackson St.
2998  Dylan Warlick             =  -2.74      186  |   -1.47 2918 |   -1.27 2837 |  -22.40 2891 |  Weber St.
2999  London Maiden             =  -2.76      171  |   -1.54 2944 |   -1.22 2808 |  -25.19 2959 |  Detroit Mercy
3000  Everett Barnes            =  -2.76      115  |   -1.76 3009 |   -1.00 2657 |  -25.98 2980 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Preist Ryan               =  -2.76      225  |   -1.65 2980 |   -1.11 2739 |  -15.29 2602 |  Canisius
3002  Devin Davenport           =  -2.77       95  |   -1.07 2676 |   -1.70 2994 |  -41.24 3092 |  Eastern Ill.
3003  Daniel Dormu              =  -2.79      151  |   -1.27 2824 |   -1.52 2945 |  -29.60 3027 |  Southern U.
3004  Jackson Seastrunk         =  -2.80       81  |   -1.12 2715 |   -1.68 2990 |  -23.83 2924 |  Bradley
3005  Langston Reynolds         =  -2.82      159  |   -2.27 3074 |   -0.55 2257 |  -19.91 2794 |  Northern Colo.
3006  Augustine Ekwe            =  -2.82      194  |   -1.58 2961 |   -1.24 2818 |  -21.45 2852 |  Weber St.
3007  Victor Vanderstraeten     =  -2.82      254  |   -1.33 2848 |   -1.49 2934 |  -18.44 2738 |  NJIT
3008  Dayjaun Anderson          =  -2.82      259  |   -1.21 2783 |   -1.61 2974 |  -21.21 2844 |  ULM
3009  Nathan Ojukwu             =  -2.83      108  |   -0.73 2413 |   -2.11 3062 |  -27.63 3001 |  Northwestern St.
3010  Kenneth Chime             =  -2.84      152  |   -0.77 2461 |   -2.07 3056 |  -24.63 2943 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Tory James Jr.            =  -2.84      139  |   -1.66 2985 |   -1.18 2782 |  -32.31 3057 |  Mississippi Val.
3012  Quron Elliott             =  -2.85      120  |   -0.96 2601 |   -1.89 3032 |  -23.01 2908 |  Manhattan
3013  Deraje Agbaosi            =  -2.85      182  |   -2.43 3086 |   -0.42 2115 |  -19.54 2774 |  Mercyhurst
3014  Saxby Sunderland          =  -2.86      167  |   -1.92 3040 |   -0.94 2625 |  -31.05 3049 |  Alcorn
3015  Dorian McMillian          =  -2.86      244  |   -2.15 3065 |   -0.71 2427 |  -22.29 2886 |  Jackson St.
3016  Elijah Elliott            =  -2.88      149  |   -1.26 2814 |   -1.62 2977 |  -20.63 2814 |  North Florida
3017  Daniel Thomas             =  -2.90      192  |   -0.85 2534 |   -2.05 3054 |  -18.55 2742 |  UNC Asheville
3018  Gabriel Martinez          =  -2.90      178  |   -1.18 2758 |   -1.72 3001 |  -30.13 3037 |  Mississippi Val.
3019  Davius Loury              =  -2.91       98  |   -1.73 3000 |   -1.18 2781 |  -31.82 3052 |  Chicago St.
3020  James Jones               =  -2.95      140  |   -1.81 3022 |   -1.14 2760 |  -19.79 2786 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Vince Buzelis             =  -2.96      203  |   -1.58 2960 |   -1.38 2890 |   -9.42 2250 |  South Dakota
3022  Devin Ceaser              =  -2.97      161  |   -1.98 3050 |   -0.99 2656 |  -20.89 2830 |  UMBC
3023  Jermaine Coleman          =  -2.98      101  |   -1.66 2984 |   -1.32 2861 |  -27.62 3000 |  Youngstown St.
3024  Tymias Williams           =  -2.99      205  |   -1.14 2738 |   -1.85 3024 |  -28.74 3019 |  Mississippi Val.
3025  Antonio Baker Jr.         =  -2.99       64  |   -1.12 2714 |   -1.87 3028 |  -46.50 3098 |  Florida A&M
3026  Miles Webb                =  -3.00      136  |   -1.10 2696 |   -1.90 3036 |  -22.63 2896 |  USC Upstate
3027  Jackson Furman            =  -3.01      166  |   -1.33 2846 |   -1.68 2992 |  -22.00 2873 |  Southeastern La.
3028  Jinwoo Kim                =  -3.02      193  |   -1.62 2968 |   -1.40 2904 |  -16.41 2653 |  Navy
3029  Cahmai Crosby             =  -3.02      177  |   -1.08 2683 |   -1.94 3038 |  -22.35 2888 |  Omaha
3030  Devin Booker              =  -3.02      128  |   -2.09 3061 |   -0.93 2619 |  -20.67 2821 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Tyrell Bowles             =  -3.02      198  |   -2.88 3096 |   -0.14 1737 |  -16.75 2668 |  LIU
3032  Tayvion Tangiora          =  -3.02       72  |   -1.40 2881 |   -1.63 2979 |  -38.38 3085 |  Morehead St.
3033  Ayden Carter              =  -3.03      168  |   -0.28 1912 |   -2.75 3097 |  -25.46 2965 |  Detroit Mercy
3034  Ta'Zir Smith              =  -3.04      122  |   -1.90 3034 |   -1.14 2759 |  -28.46 3014 |  Robert Morris
3035  Jalen Brown               =  -3.04       97  |   -1.45 2912 |   -1.59 2970 |  -29.66 3029 |  Montana
3036  Danny Stephens            =  -3.06      157  |   -2.28 3077 |   -0.78 2483 |  -16.82 2675 |  Western Ill.
3037  Rocco Awad                =  -3.08      147  |   -2.73 3094 |   -0.35 2036 |  -25.10 2957 |  NJIT
3038  Ben Kalonji               =  -3.10      138  |   -1.43 2900 |   -1.67 2989 |  -26.15 2985 |  Chicago St.
3039  Warren Marshall IV        =  -3.10      159  |   -1.80 3019 |   -1.30 2853 |  -27.74 3003 |  Oakland
3040  Armari Carraway           =  -3.12       89  |   -1.02 2653 |   -2.10 3059 |  -34.84 3076 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Ken Walker                =  -3.12      107  |   -1.77 3012 |   -1.35 2875 |  -27.85 3005 |  Saint Peter's
3042  Mark Butler               =  -3.14      165  |   -1.88 3030 |   -1.26 2829 |  -27.88 3007 |  Rider
3043  Trey Thomas               =  -3.14      182  |   -1.71 2995 |   -1.43 2915 |  -30.92 3048 |  Alcorn
3044  Calvin Sirmans            =  -3.15      192  |   -1.12 2717 |   -2.03 3053 |  -32.96 3063 |  Alcorn
3045  Tanner Vogel              =  -3.16      124  |   -0.89 2558 |   -2.28 3075 |  -40.86 3091 |  Eastern Ill.
3046  Matt Anglo                =  -3.18      131  |   -1.23 2791 |   -1.95 3042 |  -34.52 3074 |  Mississippi Val.
3047  Aidan Richard             =  -3.20      220  |   -2.32 3081 |   -0.88 2566 |  -17.31 2689 |  Holy Cross
3048  Jahmari Hamilton-Brown    =  -3.20       77  |   -1.64 2975 |   -1.56 2964 |  -54.59 3102 |  Ark.-Pine Bluff
3049  Braylon Johnson           =  -3.20       83  |   -1.82 3025 |   -1.38 2888 |  -48.84 3101 |  Ark.-Pine Bluff
3050  Rocco Lamuno              =  -3.20      195  |   -1.76 3006 |   -1.44 2920 |  -22.63 2897 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Tai Hamilton              =  -3.20       99  |   -1.92 3039 |   -1.29 2842 |  -28.45 3013 |  Winthrop
3052  Trey Perry                =  -3.23      180  |   -1.73 3001 |   -1.49 2935 |  -19.58 2775 |  Coastal Carolina
3053  Juaquin Dixon             =  -3.25      120  |   -2.04 3058 |   -1.21 2798 |  -28.92 3021 |  West Ga.
3054  Brandon Weston            =  -3.25      131  |   -1.27 2822 |   -1.98 3048 |  -18.95 2758 |  Southern Miss.
3055  Chris Arias               =  -3.26      181  |   -0.49 2141 |   -2.77 3098 |  -16.36 2650 |  Wofford
3056  Ben Pearce                =  -3.26      229  |   -2.25 3073 |   -1.01 2669 |  -17.49 2705 |  Manhattan
3057  Carter Berg-McLean        =  -3.27      180  |   -1.97 3048 |   -1.29 2844 |  -20.59 2812 |  Loyola Maryland
3058  Josh Powell               =  -3.28      118  |   -1.95 3044 |   -1.33 2865 |  -38.99 3088 |  Alcorn
3059  Saadiq Moore              =  -3.28      131  |   -1.94 3042 |   -1.34 2873 |  -32.03 3055 |  UMES
3060  Taj Bryant                =  -3.30      135  |   -3.01 3100 |   -0.28 1951 |  -34.05 3072 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Braylhan Thomas           =  -3.30      138  |   -1.64 2976 |   -1.66 2986 |  -34.87 3077 |  Alcorn
3062  Alvin Cole                =  -3.30      152  |   -2.88 3097 |   -0.42 2103 |  -29.96 3034 |  UMES
3063  Killian Gribben           =  -3.31      143  |   -2.04 3057 |   -1.26 2835 |  -22.07 2878 |  Maine
3064  Denver Anglin             =  -3.31      130  |   -1.18 2755 |   -2.14 3064 |  -22.56 2895 |  Merrimack
3065  Marqueas Bell             =  -3.33      119  |   -1.74 3002 |   -1.59 2969 |  -24.92 2951 |  Southeast Mo. St.
3066  John Kelly                =  -3.34      178  |   -2.58 3090 |   -0.76 2463 |  -24.21 2935 |  NJIT
3067  B.J. Davis-Ray            =  -3.34      232  |   -1.95 3045 |   -1.39 2898 |  -17.32 2691 |  Northern Ky.
3068  Lance Stone               =  -3.34      176  |   -0.98 2613 |   -2.36 3085 |  -26.96 2995 |  Detroit Mercy
3069  Kalli Johnson             =  -3.35      127  |   -1.34 2851 |   -2.02 3052 |  -42.04 3095 |  Ark.-Pine Bluff
3070  Rayvon Griffith           =  -3.38      154  |   -0.20 1819 |   -3.18 3102 |  -24.55 2941 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Chas Lewless              =  -3.40      154  |   -2.49 3088 |   -0.91 2589 |  -26.27 2986 |  West Ga.
3072  Pavle Stosic              =  -3.41       98  |   -1.65 2981 |   -1.76 3009 |  -36.74 3081 |  FDU
3073  Khalil Farmer             =  -3.42      189  |   -1.08 2685 |   -2.34 3082 |  -26.03 2981 |  Rider
3074  CJ Smith                  =  -3.46      169  |   -1.63 2971 |   -1.83 3022 |  -39.34 3089 |  Ark.-Pine Bluff
3075  Xavier Spencer            =  -3.50      177  |   -2.62 3091 |   -0.88 2573 |  -22.90 2904 |  Lindenwood
3076  Micah Bell                =  -3.50      125  |   -2.27 3076 |   -1.23 2813 |  -32.91 3062 |  Prairie View
3077  Bahsil Laster             =  -3.51      178  |   -1.30 2835 |   -2.21 3071 |  -25.83 2976 |  Norfolk St.
3078  Clarence Massamba         =  -3.53      123  |   -2.16 3066 |   -1.38 2884 |  -14.36 2556 |  UC Davis
3079  Bryce Baker               =  -3.54      205  |   -1.11 2703 |   -2.43 3090 |  -25.96 2977 |  Rider
3080  Gabe Pickens              =  -3.55       72  |   -1.05 2667 |   -2.50 3092 |  -40.11 3090 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Bryan Akanmu              =  -3.58       66  |   -1.20 2773 |   -2.38 3087 |  -48.80 3100 |  Chicago St.
3082  Mario Tatum, Jr.          =  -3.60      225  |   -1.50 2929 |   -2.11 3061 |  -21.15 2842 |  NJIT
3083  Jackson Skipper           =  -3.62      123  |   -1.92 3038 |   -1.70 2995 |  -32.44 3059 |  Gardner-Webb
3084  Grant Whitaker            =  -3.64      101  |   -1.47 2919 |   -2.17 3066 |  -32.99 3064 |  Bellarmine
3085  Tyler Spratt              =  -3.64      207  |   -1.52 2936 |   -2.12 3063 |  -26.54 2992 |  Detroit Mercy
3086  Trenton Ruth              =  -3.73      131  |   -1.26 2809 |   -2.48 3091 |  -28.88 3020 |  Stonehill
3087  Jalen Tatum               =  -3.74      215  |   -2.30 3078 |   -1.44 2917 |  -36.54 3080 |  Ark.-Pine Bluff
3088  Nicholas McLean           =  -3.75      135  |   -1.54 2945 |   -2.21 3069 |  -27.50 2998 |  Queens (NC)
3089  Ries Naugle               =  -3.86      203  |   -1.53 2938 |   -2.33 3081 |  -19.97 2796 |  USC Upstate
3090  Karris Bilal              =  -3.87      235  |   -1.93 3041 |   -1.94 3040 |  -25.75 2972 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Jordan Muller             =  -3.90      209  |   -1.91 3036 |   -1.99 3050 |  -14.68 2571 |  California Baptist
3092  Clinton Efinda            =  -3.93      233  |   -1.59 2964 |   -2.34 3083 |  -18.39 2734 |  Canisius
3093  MACALEAB.RICH             =  -4.07      134  |   -2.13 3064 |   -1.93 3037 |  -44.53 3097 |  Ark.-Pine Bluff
3094  Jaden Miller              =  -4.09      141  |   -0.94 2586 |   -3.16 3101 |  -41.56 3094 |  Eastern Ill.
3095  Malek Robinson            =  -4.19      163  |   -1.63 2974 |   -2.55 3095 |  -28.60 3016 |  Chicago St.
3096  Jahseem Felton            =  -4.21      135  |   -2.00 3052 |   -2.21 3070 |  -41.26 3093 |  Alcorn
3097  Jesse Mcintosh            =  -4.31      109  |   -0.59 2242 |   -3.72 3103 |  -28.71 3018 |  William & Mary
3098  Jaden Kempson             =  -4.40      180  |   -2.44 3087 |   -1.96 3046 |  -32.75 3061 |  Florida A&M
3099  Markus Blackwell          =  -4.44       72  |   -2.92 3098 |   -1.51 2941 |  -60.48 3103 |  Eastern Ill.
3100  Jai’chaunn Hayes          =  -4.57      168  |   -2.33 3082 |   -2.24 3072 |  -43.65 3096 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ma'Kye Taylor             =  -4.61      169  |   -2.93 3099 |   -1.68 2991 |  -38.92 3087 |  Alcorn
3102  Daisean Williford         =  -5.22      177  |   -2.50 3089 |   -2.72 3096 |  -34.59 3075 |  Florida A&M
3103  Creed Williamson          =  -6.19      196  |   -3.18 3101 |   -3.01 3100 |  -48.03 3099 |  Ark.-Pine Bluff
```
