# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-11. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 11 Friday, 1728 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 75+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 70.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +6.83      316  |   +3.25   26 |   +3.58    6 |  +31.27   14 |  Vanderbilt
   2  Quinn Ellis               =  +6.57      372  |   +3.54   15 |   +3.03   14 |  +24.94   75 |  St. John's (NY)
   3  Dedan Thomas Jr.          =  +6.21      341  |   +3.60   14 |   +2.61   33 |  +26.95   50 |  Houston
   4  Andrej Stojakovic         =  +6.16      304  |   +5.42    1 |   +0.74  800 |  +30.68   20 |  Illinois
   5  Quentin Coleman           =  +5.81      274  |   +4.43    2 |   +1.38  344 |  +29.58   26 |  Illinois
   6  Motiejus Krivas           =  +5.74      296  |   +3.32   20 |   +2.42   49 |  +22.20  136 |  Arizona
   7  Austin Goosby             =  +5.46      275  |   +1.61  340 |   +3.85    2 |  +31.25   16 |  Texas
   8  Brady Koehler             =  +5.35      347  |   +3.97    5 |   +1.39  339 |  +18.72  232 |  Notre Dame
   9  Pryce Sandfort            =  +5.30      316  |   +4.23    3 |   +1.07  531 |  +22.53  129 |  Nebraska
  10  Tounde Yessoufou          =  +5.30      289  |   +1.71  300 |   +3.58    5 |  +26.30   57 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Joseph Tugler             =  +5.17      284  |   +3.10   29 |   +2.07   93 |  +26.44   56 |  Houston
  12  Tre White                 =  +5.16      290  |   +2.31  118 |   +2.85   22 |  +22.70  122 |  Kansas
  13  Jaeden Mustaf             =  +5.04      288  |   +2.19  149 |   +2.85   23 |  +27.49   43 |  Indiana
  14  Asim Djulovic             =  +5.00      279  |   +3.70    9 |   +1.30  388 |  +19.83  201 |  Butler
  15  Eric Dailey Jr.           =  +4.96      291  |   +2.52   88 |   +2.44   46 |  +24.90   77 |  UCLA
  16  Cayden Boozer             =  +4.95      232  |   +1.92  217 |   +3.03   15 |  +23.40  103 |  Duke
  17  Zavier Zens               =  +4.95      244  |   +3.31   23 |   +1.64  218 |  +30.46   22 |  Illinois
  18  Tre Singleton             =  +4.92      289  |   +1.61  341 |   +3.30   10 |  +20.61  177 |  Iowa St.
  19  Brayden Shorter           =  +4.91      271  |   +2.31  116 |   +2.60   34 |  +28.35   34 |  Murray St.
  20  Thijs De Ridder           =  +4.90      303  |   +3.01   33 |   +1.89  136 |  +24.35   86 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Tyran Stokes              =  +4.85      224  |   +1.92  221 |   +2.93   17 |  +24.97   74 |  Kansas
  22  Dallin Hall               =  +4.83      334  |   +3.70   10 |   +1.13  496 |  +25.75   63 |  Utah St.
  23  Donovan Dent              =  +4.80      354  |   +2.21  143 |   +2.58   35 |  +22.52  130 |  LSU
  24  Darren Harris             =  +4.80      293  |   +3.90    7 |   +0.90  656 |  +26.50   55 |  Indiana
  25  Caleb Holt                =  +4.79      327  |   +2.74   59 |   +2.05  100 |  +18.49  244 |  Arizona
  26  Mason Falslev             =  +4.73      322  |   +3.40   18 |   +1.33  367 |  +26.14   59 |  Utah St.
  27  Ace Glass III             =  +4.72      245  |   +2.78   50 |   +1.94  123 |  +31.30   13 |  Vanderbilt
  28  Urban Klavzar             =  +4.71      238  |   +2.79   47 |   +1.93  126 |  +21.24  156 |  Florida
  29  Jeremy Dent-Smith         =  +4.71      299  |   +3.62   13 |   +1.10  513 |  +15.79  359 |  Saint Mary's (CA)
  30  Narcisse Ngoy             =  +4.71      144  |   +1.36  473 |   +3.35    8 |  +31.74   10 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Shelton Henderson         =  +4.68      327  |   +1.01  692 |   +3.67    3 |  +26.15   58 |  Miami (FL)
  32  Jaylen Petty              =  +4.67      280  |   +2.24  134 |   +2.43   48 |  +24.50   84 |  UCLA
  33  Sebastian Williams-Adams  =  +4.66      243  |   +2.79   48 |   +1.88  142 |  +31.26   15 |  Vanderbilt
  34  Simon Majok               =  +4.64      156  |   +1.64  328 |   +3.00   16 |  +28.70   29 |  Nevada
  35  Amari Allen               =  +4.63      310  |   +2.58   81 |   +2.05   99 |  +10.92  652 |  Alabama
  36  David Punch               =  +4.58      277  |   +2.70   61 |   +1.88  141 |  +27.85   39 |  Texas
  37  Toni Bryant               =  +4.58      266  |   +2.20  147 |   +2.38   56 |  +26.82   51 |  Missouri
  38  Peter Bandelj             =  +4.53      237  |   +1.63  337 |   +2.90   20 |  +20.70  172 |  Nevada
  39  J.P. Estrella             =  +4.49      311  |   +3.42   17 |   +1.07  532 |  +11.68  611 |  Michigan
  40  Ben Henshall              =  +4.45      223  |   +2.27  128 |   +2.18   73 |  +25.04   73 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Adrien Stevens            =  +4.44      288  |   +2.58   79 |   +1.85  146 |  +21.71  149 |  Marquette
  42  Tomislav Ivisic           =  +4.43      242  |   +3.24   27 |   +1.19  457 |  +30.69   19 |  Illinois
  43  Lincoln Williams          =  +4.39      157  |   +3.36   19 |   +1.03  563 |  +33.57    7 |  Illinois
  44  Michael Ruzic             =  +4.37      235  |   +2.44  101 |   +1.93  124 |  +28.29   36 |  LSU
  45  Jacob Walker              =  +4.37      274  |   +2.94   37 |   +1.43  317 |  +21.80  146 |  Oklahoma St.
  46  Alijah Arenas             =  +4.31      371  |   +1.97  205 |   +2.34   59 |  +17.44  294 |  Southern California
  47  Tamin Lipsey              =  +4.29      300  |   -0.04 1702 |   +4.33    1 |  +19.76  205 |  Iowa St.
  48  Isaac Asuma               =  +4.29      306  |   +2.23  139 |   +2.07   94 |  +15.99  350 |  Minnesota
  49  Dovydas Butka             =  +4.28      303  |   +2.13  161 |   +2.15   79 |  +15.18  393 |  Boise St.
  50  Royce Parham              =  +4.26      303  |   +2.55   84 |   +1.72  184 |  +21.37  154 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Ethan Brown               =  +4.26      290  |   +2.73   60 |   +1.53  262 |  +27.58   41 |  Illinois
  52  Josh Clark                =  +4.26      150  |   +2.68   63 |   +1.58  238 |  +32.15    9 |  Marquette
  53  Cruz Davis                =  +4.24      307  |   +0.86  813 |   +3.38    7 |  +22.66  124 |  Texas Tech
  54  Collin Chandler           =  +4.21      268  |   +3.65   12 |   +0.55  996 |  +19.36  214 |  BYU
  55  Jalen Shelley             =  +4.19      246  |   +2.74   57 |   +1.45  304 |  +22.55  128 |  Texas A&M
  56  Adam Clark                =  +4.19      293  |   +1.82  250 |   +2.36   57 |  +20.64  176 |  Ole Miss
  57  Kashie Natt               =  +4.16      272  |   +2.80   44 |   +1.36  358 |  +20.99  164 |  Oklahoma St.
  58  Layden Blocker            =  +4.15      278  |   +1.07  642 |   +3.08   12 |  +20.28  187 |  DePaul
  59  Jermaine O'Neal Jr.       =  +4.15      143  |   +2.46   98 |   +1.69  190 |  +35.83    4 |  SMU
  60  Sam Lewis                 =  +4.14      306  |   +1.81  255 |   +2.32   63 |  +22.13  137 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Moustapha Thiam           =  +4.11      229  |   +2.59   77 |   +1.52  267 |  +15.20  392 |  Michigan
  62  Jeremy Fears Jr.          =  +4.11      292  |   +1.88  232 |   +2.23   69 |  +17.13  310 |  Michigan St.
  63  Vincent Iwuchukwu         =  +4.10      245  |   +3.91    6 |   +0.20 1409 |  +21.40  153 |  Georgetown
  64  Joe Philon III            =  +4.09      202  |   +2.07  179 |   +2.02  106 |  +28.47   31 |  UCLA
  65  Luka Bogavac              =  +4.09      147  |   +2.34  111 |   +1.75  172 |  +29.00   28 |  Oklahoma St.
  66  Ben Hammond               =  +4.08      302  |   +2.52   87 |   +1.56  246 |  +18.01  266 |  Virginia Tech
  67  Kevair Kennedy            =  +4.07      359  |   +2.89   40 |   +1.18  459 |  +17.22  305 |  Wake Forest
  68  Tae Simmons               =  +4.07      224  |   +3.31   22 |   +0.76  784 |  +20.89  168 |  San Diego St.
  69  Jake Hall                 =  +4.06      254  |   +2.02  193 |   +2.04  102 |  +17.02  319 |  New Mexico
  70  Kael Combs                =  +4.04      187  |   +2.48   92 |   +1.55  249 |  +21.80  147 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Damarion Dennis           =  +4.03      183  |   +1.12  615 |   +2.91   18 |  +29.97   23 |  Texas Tech
  72  Cale Jacobsen             =  +4.00      274  |   +1.23  541 |   +2.77   27 |  +20.10  190 |  Nebraska
  73  Mercy Miller              =  +3.98      309  |   +3.01   32 |   +0.96  600 |  +24.04   91 |  Houston
  74  Brent Bland               =  +3.98      178  |   +2.45   99 |   +1.53  261 |  +30.67   21 |  Miami (FL)
  75  Solomon Callaghan         =  +3.97      302  |   +2.74   58 |   +1.23  428 |  +25.57   65 |  Utah St.
  76  Blake Barkley             =  +3.96      233  |   +2.22  142 |   +1.75  176 |  +19.93  199 |  Grand Canyon
  77  Martin Somerville         =  +3.96      202  |   +2.26  129 |   +1.70  189 |  +23.12  110 |  West Virginia
  78  Chandler Bing             =  +3.96      256  |   +2.67   66 |   +1.30  389 |  +28.31   35 |  Vanderbilt
  79  Jacob Cofie               =  +3.95      252  |   +1.12  616 |   +2.84   24 |  +20.92  165 |  Southern California
  80  Bryce Lindsay             =  +3.94      261  |   +2.77   51 |   +1.17  471 |  +24.22   89 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Thomas Dowd               =  +3.94      228  |   +0.77  873 |   +3.16   11 |  +20.00  195 |  Auburn
  82  Caleb Gaskins             =  +3.93      231  |   +1.40  447 |   +2.53   41 |  +31.55   11 |  Miami (FL)
  83  Jayden Ross               =  +3.91      261  |   +1.74  295 |   +2.18   75 |  +19.00  222 |  UConn
  84  Brandon Williams          =  +3.88      174  |   +2.18  153 |   +1.71  187 |  +32.64    8 |  UCLA
  85  Thomas Haugh              =  +3.87      316  |   +2.89   38 |   +0.98  596 |  +14.06  446 |  Florida
  86  Matas Vokietaitis         =  +3.87      263  |   +1.15  595 |   +2.72   28 |  +27.37   44 |  Texas
  87  Chase Foster              =  +3.87      311  |   +2.59   78 |   +1.27  397 |  +16.08  348 |  Pittsburgh
  88  Keanu Dawes               =  +3.86      216  |   +1.97  204 |   +1.89  137 |  +23.47  102 |  Kansas
  89  Miles Sadler              =  +3.84      275  |   +2.43  103 |   +1.41  325 |  +18.37  249 |  West Virginia
  90  Trey Kaufman-Renn         =  +3.83      262  |   +0.92  762 |   +2.91   19 |  +21.10  159 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Robert Fields             =  +3.83      267  |   +2.28  126 |   +1.55  252 |  +22.79  119 |  Texas St.
  92  Sananda Fru               =  +3.83      254  |   +0.50 1131 |   +3.32    9 |  +22.82  118 |  Marquette
  93  Nojus Indrusaitis         =  +3.82      265  |   +2.62   70 |   +1.20  452 |  +13.94  457 |  California
  94  Berke Buyuktuncel         =  +3.82      250  |   +2.74   55 |   +1.07  533 |  +27.17   48 |  Vanderbilt
  95  David Iweze               =  +3.81      103  |   +2.35  109 |   +1.47  291 |  +35.81    5 |  Cincinnati
  96  Mason Williams            =  +3.81      241  |   +1.93  214 |   +1.88  138 |  +18.63  236 |  Seattle U
  97  Jalil Bethea              =  +3.77      206  |   +2.04  186 |   +1.74  180 |  +19.67  207 |  Pittsburgh
  98  Jason Rivera-Torres       =  +3.77      217  |   +1.36  466 |   +2.41   53 |  +21.06  163 |  High Point
  99  Jordan Scott              =  +3.77      240  |   +1.80  265 |   +1.97  116 |  +16.28  344 |  Michigan St.
 100  Elijah Perryman           =  +3.74      167  |   +2.54   85 |   +1.21  441 |  +24.85   78 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Damon Wilkinson           =  +3.73      177  |   +1.82  253 |   +1.92  128 |  +25.29   69 |  Nebraska
 102  Chance Gladden            =  +3.73      270  |   +4.00    4 |   -0.28 1976 |  +17.06  317 |  San Diego St.
 103  Damarius Owens            =  +3.71      168  |   +1.54  377 |   +2.17   77 |  +28.38   32 |  Marquette
 104  Ivan Kharchenkov          =  +3.70      324  |   +2.23  137 |   +1.47  290 |  +14.73  412 |  Arizona
 105  Nikos Chitikoudis         =  +3.69      182  |   +1.02  682 |   +2.67   29 |  +22.87  115 |  Xavier
 106  Abdi Bashir Jr.           =  +3.69      252  |   +2.42  105 |   +1.27  402 |  +25.14   71 |  LSU
 107  Sam Alexis                =  +3.68      177  |   +2.32  115 |   +1.36  357 |  +27.91   37 |  Indiana
 108  Trevin Jirak              =  +3.67      171  |   +3.00   34 |   +0.68  865 |  +22.89  114 |  Iowa
 109  Patrick Ngongba           =  +3.67      275  |   +1.54  373 |   +2.13   81 |  +18.04  264 |  Duke
 110  Isaiah Johnson            =  +3.67      282  |   +1.80  266 |   +1.87  144 |  +23.92   95 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ryder Frost               =  +3.64      160  |   +1.81  261 |   +1.84  149 |  +30.93   17 |  George Washington
 112  Na'jai Hines              =  +3.64      212  |   +2.60   76 |   +1.04  558 |  +21.12  158 |  UConn
 113  Javan Buchanan            =  +3.63      188  |   +1.57  359 |   +2.06   95 |  +22.68  123 |  West Virginia
 114  Ryan Prather Jr.          =  +3.63      296  |   +1.67  312 |   +1.96  120 |  +18.12  262 |  Iowa St.
 115  Mihailo Petrovic          =  +3.62      194  |   +1.16  585 |   +2.46   45 |  +18.99  223 |  Seton Hall
 116  John Mobley Jr.           =  +3.61      322  |   +2.60   75 |   +1.01  574 |  +12.74  527 |  Ohio St.
 117  Braylon Mullins           =  +3.61      240  |   +2.61   73 |   +1.00  579 |  +18.83  228 |  UConn
 118  Jamichael Stillwell       =  +3.60      180  |   +1.05  656 |   +2.56   37 |  +25.29   68 |  Texas Tech
 119  Mo Dioubate               =  +3.58      248  |   +1.91  222 |   +1.67  200 |  +23.23  106 |  LSU
 120  Hampton Sanders           =  +3.57      244  |   +2.76   52 |   +0.81  735 |  +15.80  357 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Warren Keel               =  +3.51      223  |   +2.30  120 |   +1.22  434 |   +7.93  867 |  Radford
 122  Seth Trimble              =  +3.51      246  |   +1.90  225 |   +1.61  225 |  +11.23  633 |  Louisville
 123  Dra Gibbs-Lawhorn         =  +3.51      242  |   +1.30  507 |   +2.20   72 |  +22.94  113 |  Texas Tech
 124  Juke Harris               =  +3.51      278  |   +1.19  568 |   +2.32   64 |  +12.78  525 |  Tennessee
 125  Adonis Ratliff            =  +3.50      206  |   +1.74  292 |   +1.76  168 |  +24.01   92 |  Southern California
 126  Leroy Blyden Jr.          =  +3.48      291  |   +0.95  747 |   +2.53   40 |  +19.09  219 |  Kansas
 127  Leon Bond III             =  +3.47      147  |   +1.40  448 |   +2.07   92 |  +22.56  127 |  Iowa St.
 128  Paul Djobet               =  +3.47      320  |   +2.25  132 |   +1.22  429 |  +20.67  173 |  Texas St.
 129  Kellen Pickett            =  +3.47      283  |   +2.29  124 |   +1.18  462 |  +14.67  414 |  Wright St.
 130  Quentin Jones             =  +3.46      320  |   +2.39  107 |   +1.07  536 |  +13.87  462 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Zak Smrekar               =  +3.46      333  |   +2.27  127 |   +1.19  453 |  +16.62  332 |  Boston College
 132  Kur Teng                  =  +3.46      155  |   +2.67   64 |   +0.78  757 |  +24.22   90 |  Michigan St.
 133  Preston Edmead            =  +3.46      327  |   +3.67   11 |   -0.21 1907 |  +18.86  227 |  NC State
 134  Baba Oladotun             =  +3.46      192  |   +1.37  464 |   +2.09   88 |  +14.79  411 |  Maryland
 135  Sonny Wilson              =  +3.45      359  |   +2.89   39 |   +0.56  990 |  +14.08  441 |  South Fla.
 136  Chance Mallory            =  +3.45      314  |   +2.88   42 |   +0.57  979 |  +20.37  185 |  Virginia
 137  Brandon Benjamin          =  +3.45      222  |   +1.06  649 |   +2.39   54 |  +22.05  139 |  Boston College
 138  Robert Wright III         =  +3.45      191  |   +3.26   25 |   +0.19 1418 |  +19.99  196 |  BYU
 139  Johann Grünloh            =  +3.45      334  |   +1.22  550 |   +2.23   68 |  +20.01  194 |  Virginia
 140  Keyshawn Hall             =  +3.44      345  |   +2.25  133 |   +1.19  455 |  +20.65  175 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Daniel Freitag            =  +3.43      288  |   +3.02   31 |   +0.42 1146 |  +20.74  171 |  Oregon St.
 142  Davi Remagen              =  +3.42      256  |   +2.09  172 |   +1.33  371 |  +11.22  635 |  UT Martin
 143  DJ Hall                   =  +3.41      303  |   +2.56   82 |   +0.85  696 |  +20.41  182 |  Texas St.
 144  Baye Ndongo               =  +3.41      326  |   +1.76  286 |   +1.65  210 |  +14.36  433 |  Pittsburgh
 145  Alex Condon               =  +3.40      286  |   +1.83  244 |   +1.56  245 |  +14.34  434 |  Florida
 146  Jamichael Davis           =  +3.39      179  |   +2.79   49 |   +0.60  945 |  +17.67  286 |  Rutgers
 147  Xavion Staton             =  +3.37      270  |   +2.79   46 |   +0.58  968 |  +22.24  135 |  Oregon St.
 148  Braedan Lue               =  +3.37      165  |   +1.43  430 |   +1.94  122 |  +18.38  248 |  Tennessee
 149  Corey Hadnot II           =  +3.36      189  |   +1.33  491 |   +2.03  105 |  +27.88   38 |  Houston
 150  Cooper Koch               =  +3.36      255  |   +2.14  160 |   +1.22  433 |  +17.07  314 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Chase McCarty             =  +3.33      181  |   +0.87  800 |   +2.46   44 |  +24.69   81 |  Houston
 152  Dame Sarr                 =  +3.33      273  |   +1.29  512 |   +2.04  101 |  +17.41  295 |  Duke
 153  Amadou Seini              =  +3.32      137  |   +1.24  536 |   +2.08   89 |  +26.55   54 |  West Virginia
 154  Stefan Vaaks              =  +3.31      259  |   +2.63   68 |   +0.68  853 |  +25.91   61 |  Illinois
 155  Jonathan Powell           =  +3.31      392  |   +1.22  547 |   +2.09   87 |  +13.16  498 |  Pittsburgh
 156  Omari Witherspoon         =  +3.30      238  |   +0.63 1003 |   +2.66   30 |  +24.67   82 |  George Washington
 157  DJ Thomas                 =  +3.29      248  |   +0.39 1244 |   +2.90   21 |  +18.73  231 |  TCU
 158  Rodney Rice               =  +3.29      342  |   +1.83  246 |   +1.46  298 |  +17.24  304 |  Southern California
 159  Thierry Darlan            =  +3.29      227  |   +3.12   28 |   +0.16 1454 |  +12.88  516 |  Santa Clara
 160  Acaden Lewis              =  +3.29      360  |   +1.39  450 |   +1.89  135 |  +23.25  105 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Jackson Shelstad          =  +3.28      332  |   +1.66  320 |   +1.63  221 |   +9.87  729 |  Louisville
 162  Andrija Jelavic           =  +3.27      241  |   +2.02  195 |   +1.26  410 |  +15.07  400 |  Ohio St.
 163  Arafan Diane              =  +3.27      160  |   +1.28  515 |   +1.99  111 |  +29.74   24 |  Houston
 164  Jordan Burks              =  +3.26      236  |   +2.80   45 |   +0.47 1092 |  +20.21  189 |  Oklahoma St.
 165  Sadiq White Jr.           =  +3.26      228  |   +1.61  346 |   +1.65  212 |  +15.09  398 |  Syracuse
 166  Braden Huff               =  +3.25      281  |   +2.31  117 |   +0.95  614 |  +13.20  493 |  Gonzaga
 167  Santiago Trouet           =  +3.25      190  |   +1.20  564 |   +2.06   96 |  +24.00   93 |  Ole Miss
 168  MJ Collins                =  +3.25      267  |   +1.77  282 |   +1.48  287 |  +17.82  278 |  Cincinnati
 169  Somto Cyril               =  +3.24      224  |   +0.90  779 |   +2.34   60 |  +27.65   40 |  Miami (FL)
 170  William Berg              =  +3.23      269  |   +1.81  254 |   +1.41  326 |  +14.98  406 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Abass Bodija              =  +3.22      262  |   +0.87  805 |   +2.35   58 |  +13.88  460 |  Fordham
 172  Nasir Meyer               =  +3.22      300  |   +1.56  361 |   +1.66  209 |  +14.93  407 |  Wyoming
 173  Ethan Roberts             =  +3.20      289  |   +1.21  553 |   +1.99  112 |  +17.10  312 |  Notre Dame
 174  Justin Ray                =  +3.19      291  |   +3.43   16 |   -0.24 1939 |  +17.07  315 |  Wake Forest
 175  Churchill Abass           =  +3.18      141  |   +2.68   62 |   +0.50 1055 |  +18.89  226 |  UCF
 176  Lucas Morillo             =  +3.18       81  |   +1.77  284 |   +1.42  322 |  +44.70    1 |  Illinois
 177  Flory Bidunga             =  +3.18      279  |   +2.74   56 |   +0.44 1125 |  +10.50  688 |  Louisville
 178  Rylan Griffen             =  +3.17      238  |   +0.37 1263 |   +2.80   26 |  +17.84  274 |  Texas A&M
 179  Samet Yigitoglu           =  +3.17      218  |   +1.54  376 |   +1.63  220 |  +25.74   64 |  Indiana
 180  JJ Mandaquit              =  +3.16      322  |   +1.36  471 |   +1.80  155 |  +14.52  427 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ahmad Nowell              =  +3.16      189  |   +2.76   53 |   +0.40 1169 |  +18.33  252 |  VCU
 182  Elijah Williams           =  +3.16      206  |   +2.30  119 |   +0.86  695 |  +20.48  181 |  Baylor
 183  RJ Keene                  =  +3.16      113  |   +1.91  223 |   +1.25  415 |  +29.60   25 |  NC State
 184  Coen Carr                 =  +3.16      214  |   +1.35  475 |   +1.81  153 |  +17.51  291 |  Michigan St.
 185  JJ Andrews                =  +3.15      190  |   +1.95  207 |   +1.21  439 |  +20.53  179 |  Arkansas
 186  Isiah Harwell             =  +3.15      256  |   +2.48   93 |   +0.67  870 |  +14.47  429 |  Gonzaga
 187  Jordan Butler             =  +3.15      141  |   +1.50  397 |   +1.64  216 |  +19.31  216 |  Furman
 188  Trent Pierce              =  +3.14      249  |   +1.83  247 |   +1.31  380 |  +22.02  140 |  Missouri
 189  BJ Davis                  =  +3.13      302  |   +0.99  706 |   +2.15   80 |   +9.97  723 |  Creighton
 190  Luke Almodovar            =  +3.13      254  |   +2.47   96 |   +0.66  878 |   +8.01  858 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Tyler Boston              =  +3.12      293  |   +0.05 1613 |   +3.07   13 |  +15.51  376 |  Seattle U
 192  Armelo Boone              =  +3.11      230  |   +0.64  995 |   +2.48   42 |   +6.63  970 |  Western Ky.
 193  Amari Evans               =  +3.11      193  |   +2.62   71 |   +0.49 1064 |  +29.33   27 |  Texas
 194  Antwone Woolfolk          =  +3.10      186  |   +0.93  755 |   +2.17   76 |  +16.78  328 |  Miami (OH)
 195  Oziyah Sellers            =  +3.10      332  |   +1.15  597 |   +1.95  121 |  +15.14  396 |  SMU
 196  Nikola Kusturica          =  +3.09      296  |   +1.77  281 |   +1.32  373 |  +19.78  204 |  UCLA
 197  Dante Allen               =  +3.09      306  |   +1.58  357 |   +1.51  268 |  +22.79  120 |  Miami (FL)
 198  Michael Gray Jr.          =  +3.09      191  |   +0.97  714 |   +2.12   84 |  +15.95  354 |  Wichita St.
 199  Brock Harding             =  +3.09      341  |   +2.19  150 |   +0.90  652 |  +14.46  430 |  TCU
 200  Jaylen Crocker-Johnson    =  +3.09      272  |   +2.54   86 |   +0.55 1000 |  +13.70  466 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jesse McCulloch           =  +3.08       90  |   +1.76  285 |   +1.32  377 |  +28.67   30 |  Michigan St.
 202  Trevan Leonhardt          =  +3.08      189  |   +2.17  155 |   +0.91  644 |  +23.88   96 |  Nebraska
 203  Parker Gerrits            =  +3.07      251  |   +1.45  418 |   +1.62  224 |  +16.65  331 |  Wyoming
 204  Kyler Theophile           =  +3.05      246  |   +1.86  237 |   +1.20  448 |  +12.03  584 |  Kennesaw St.
 205  François Wibaut           =  +3.04      175  |   +1.46  410 |   +1.58  240 |  +17.91  270 |  Penn St.
 206  Josiah Lake II            =  +3.04      332  |   +2.42  104 |   +0.62  932 |  +19.34  215 |  Oregon St.
 207  Tyler Tejada              =  +3.04      248  |   +2.21  144 |   +0.83  719 |  +17.74  285 |  Cincinnati
 208  Derek Dixon               =  +3.03      328  |   +1.66  319 |   +1.37  355 |  +14.36  432 |  Arizona
 209  Tristan Reed              =  +3.02      175  |   +1.81  258 |   +1.21  435 |  +17.41  296 |  Mississippi St.
 210  Anthony Robinson II       =  +3.01      230  |   +1.89  228 |   +1.12  500 |  +20.38  184 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Lovro Urbiha              =  +3.00      247  |   +1.60  347 |   +1.40  333 |  +22.82  116 |  George Washington
 212  Joel Foxwell              =  +2.99      335  |   +1.19  565 |   +1.80  156 |  +15.60  372 |  Arizona St.
 213  Nick Janowski             =  +2.99      336  |   +1.75  288 |   +1.24  422 |  +15.35  383 |  Davidson
 214  Chauncey Wiggins          =  +2.99      133  |   +2.16  156 |   +0.83  716 |  +18.77  229 |  Gonzaga
 215  Dylan Mingo               =  +2.99      248  |   +1.33  487 |   +1.66  207 |  +17.90  271 |  Baylor
 216  Rodney Brown Jr.          =  +2.99      167  |   +0.96  734 |   +2.03  103 |  +19.65  208 |  Seton Hall
 217  Dimp Pernell              =  +2.99      265  |   +0.96  726 |   +2.03  104 |  +22.64  125 |  Texas St.
 218  Isaac Garrett             =  +2.99      250  |   +2.12  163 |   +0.87  678 |  +18.52  242 |  High Point
 219  Jayden Leverett           =  +2.98       85  |   +1.15  592 |   +1.83  150 |  +36.78    2 |  Vanderbilt
 220  Rowan Brumbaugh           =  +2.98      213  |   +1.39  452 |   +1.59  236 |  +18.00  268 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Brandon Bass Jr.          =  +2.97      167  |   +2.29  121 |   +0.68  863 |  +23.74   99 |  Florida St.
 222  Gustav Winther            =  +2.97      189  |   +2.11  170 |   +0.86  685 |  +10.51  686 |  Evansville
 223  Tim Ibukunoluwa           =  +2.97      405  |   +2.63   69 |   +0.34 1243 |   +7.62  890 |  Siena
 224  Colin Porter              =  +2.97      121  |   +2.03  189 |   +0.93  623 |  +26.07   60 |  Marquette
 225  Juan Fernández            =  +2.94      230  |   +1.25  534 |   +1.69  192 |  +16.39  337 |  South Carolina
 226  Delrecco Gillespie        =  +2.94      246  |   +1.17  578 |   +1.77  164 |  +21.56  151 |  Houston
 227  Tyshawn Archie            =  +2.94      123  |   +1.28  516 |   +1.66  205 |  +34.47    6 |  Texas A&M
 228  Jack Stanton              =  +2.93      230  |   +1.84  241 |   +1.09  518 |   +8.46  828 |  Princeton
 229  Gavin Hightower           =  +2.93      210  |   -0.66 2401 |   +3.59    4 |  +15.99  351 |  Providence
 230  Jason Schofield           =  +2.92      191  |   +1.97  203 |   +0.95  609 |  +13.65  470 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Miles Heide               =  +2.92      174  |   +0.91  774 |   +2.02  107 |  +20.09  191 |  Virginia Tech
 232  Seydou Traore             =  +2.92      181  |   +1.33  492 |   +1.59  235 |  +19.59  209 |  West Virginia
 233  Kimani Hamilton           =  +2.92      250  |   +1.53  383 |   +1.39  338 |  +13.65  469 |  Mississippi St.
 234  Marcus Scurry             =  +2.91      186  |   +2.32  113 |   +0.59  958 |  +13.42  480 |  SFA
 235  Aaron McGee               =  +2.91      244  |   +1.52  390 |   +1.39  335 |  +14.64  420 |  Arkansas St.
 236  Garrett Sundra            =  +2.90      260  |   +1.57  360 |   +1.33  368 |  +11.59  616 |  James Madison
 237  Jasper Johnson            =  +2.89      159  |   +1.01  691 |   +1.88  140 |  +15.74  362 |  Oregon
 238  Markus Burton             =  +2.88      283  |   +2.06  185 |   +0.82  724 |  +22.31  133 |  Indiana
 239  KJ Lewis                  =  +2.88      275  |   +1.26  529 |   +1.62  222 |  +18.46  245 |  Southern California
 240  Josh Hubbard              =  +2.86      324  |   +1.81  256 |   +1.05  548 |  +11.52  622 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Luke Ertel                =  +2.86      223  |   +2.21  146 |   +0.65  890 |  +11.26  632 |  Purdue
 242  Jason Crowe Jr            =  +2.85      315  |   +1.95  206 |   +0.91  643 |  +19.57  210 |  Missouri
 243  Evan Ipsaro               =  +2.85      210  |   +1.75  287 |   +1.09  515 |  +15.11  397 |  Miami (OH)
 244  Isaiah Denis              =  +2.85      113  |   +1.45  417 |   +1.39  336 |  +21.29  155 |  North Carolina
 245  Kenny Noland              =  +2.84      136  |   +0.87  802 |   +1.98  114 |  +18.02  265 |  Michigan
 246  Dior Johnson              =  +2.84      328  |   +1.93  210 |   +0.91  645 |   +9.81  731 |  UCF
 247  Caden Hinker              =  +2.84      255  |   +2.88   41 |   -0.05 1697 |  +12.84  520 |  Lamar University
 248  Jeremiah Wilkinson        =  +2.84      194  |   +0.62 1012 |   +2.22   71 |  +21.20  157 |  Arkansas
 249  Jakai Newton              =  +2.83      298  |   +0.65  982 |   +2.18   74 |   +6.84  950 |  UMass Lowell
 250  Paul McNeil, Jr.          =  +2.82      346  |   +2.11  169 |   +0.71  826 |  +16.65  330 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Aiden Sherrell            =  +2.81      289  |   +1.85  240 |   +0.97  599 |  +23.48  101 |  Indiana
 252  Malik Presley             =  +2.80      133  |   +1.37  462 |   +1.43  313 |  +24.93   76 |  George Mason
 253  Benjamin Bill             =  +2.80      273  |   +2.23  138 |   +0.57  976 |  +14.20  439 |  St. Bonaventure
 254  Mike McNair, Jr.          =  +2.80      284  |   +2.29  125 |   +0.51 1043 |   +8.32  834 |  Maryland
 255  Silas Demary Jr.          =  +2.79      268  |   +1.77  277 |   +1.01  570 |  +15.22  391 |  UConn
 256  Mason Williams            =  +2.78      191  |   +2.10  171 |   +0.68  855 |  +14.67  416 |  Kentucky
 257  Efrem Johnson             =  +2.78      186  |   +2.11  168 |   +0.67  872 |  +17.26  303 |  Virginia Tech
 258  Robert Miller III         =  +2.77      183  |   +1.59  352 |   +1.18  461 |  +25.84   62 |  Miami (FL)
 259  Latrell Allmond           =  +2.77      138  |   +1.27  520 |   +1.50  276 |  +25.49   66 |  Oklahoma St.
 260  Connor May                =  +2.75      141  |   +0.86  807 |   +1.88  139 |  +10.81  659 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kellen Thames             =  +2.74      229  |   +1.02  685 |   +1.73  181 |  +16.90  324 |  Saint Louis
 262  Shaun Arnold              =  +2.74      186  |   +1.07  644 |   +1.67  197 |  +15.01  405 |  Tennessee Tech
 263  Isaac Carr                =  +2.74      257  |   +1.26  524 |   +1.47  288 |  +16.12  347 |  Wake Forest
 264  Jacobe Coleman            =  +2.74      245  |   +0.66  975 |   +2.07   91 |   +2.38 1357 |  Sam Houston
 265  Aidan Mahaney             =  +2.74      184  |   +2.08  176 |   +0.65  885 |  +18.29  254 |  UC Santa Barbara
 266  Xaivian Lee               =  +2.73      224  |   +0.17 1483 |   +2.57   36 |  +14.64  421 |  Gonzaga
 267  George Kimble III         =  +2.73      165  |   +1.53  384 |   +1.21  442 |  +18.55  239 |  Auburn
 268  Gavin Walsh               =  +2.73      282  |   +2.67   65 |   +0.06 1575 |  +11.68  612 |  UNCW
 269  Armoni Zeigler            =  +2.71      341  |   +1.12  614 |   +1.59  233 |  +14.67  415 |  Boston College
 270  Ilias Kamardine           =  +2.71      250  |   +0.08 1586 |   +2.63   31 |  +18.75  230 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Daniel Culberson          =  +2.71      123  |   +1.44  427 |   +1.27  400 |  +13.45  479 |  CSUN
 272  Taj DeGourville           =  +2.70      171  |   +1.38  461 |   +1.32  374 |  +20.78  170 |  Nebraska
 273  Taylen Kinney             =  +2.69      263  |   +1.45  422 |   +1.25  416 |  +18.44  246 |  Kansas
 274  Isaiah West               =  +2.69      209  |   +0.28 1375 |   +2.41   51 |   +9.59  746 |  Belmont
 275  Martin Carrere            =  +2.69      107  |   +1.54  372 |   +1.14  489 |  +31.43   12 |  Virginia
 276  Trent Perry               =  +2.68      275  |   +0.22 1432 |   +2.46   43 |  +20.88  169 |  UCLA
 277  Christian Bliss           =  +2.68      211  |   +0.56 1085 |   +2.12   82 |  +14.62  423 |  Stanford
 278  Anthony Felesi            =  +2.68      268  |   +0.35 1289 |   +2.33   61 |  +17.74  284 |  Oklahoma St.
 279  Tomislav Buljan           =  +2.67      232  |   +2.09  175 |   +0.59  965 |  +10.56  682 |  Maryland
 280  Luigi Suigo               =  +2.67      228  |   +0.87  803 |   +1.80  154 |  +11.93  590 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Gabriel Pozzato           =  +2.67      193  |   +1.92  220 |   +0.75  790 |  +19.93  198 |  Xavier
 282  Isaac Williams            =  +2.67      236  |   +0.90  776 |   +1.76  167 |  +17.84  275 |  Baylor
 283  Karson Templin            =  +2.66      230  |   +1.88  231 |   +0.78  758 |  +23.22  107 |  Utah St.
 284  Wes Enis                  =  +2.66      327  |   +2.19  148 |   +0.47 1089 |   +8.61  823 |  Creighton
 285  John Blackwell            =  +2.65      284  |   +0.69  945 |   +1.96  117 |  +15.06  401 |  Duke
 286  Brian Carter Jr.          =  +2.65      256  |   +1.25  532 |   +1.40  332 |   +4.84 1135 |  William & Mary
 287  Zymicah Wilkins           =  +2.65      163  |   +3.29   24 |   -0.64 2396 |  +23.35  104 |  NC State
 288  Keitenn Bristow           =  +2.65      147  |   +1.22  543 |   +1.43  315 |  +16.93  323 |  Alabama
 289  Brooks Bahr               =  +2.64      150  |   +1.64  326 |   +1.00  582 |  +18.53  240 |  BYU
 290  Sebastian Wilkins         =  +2.64      174  |   +0.96  729 |   +1.68  194 |  +18.18  257 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Matas Deniusas            =  +2.64      217  |   +1.72  298 |   +0.92  634 |  +19.78  203 |  Rhode Island
 292  Kamai Samuels             =  +2.63      220  |   +2.01  197 |   +0.62  926 |  +13.95  453 |  Tennessee Tech
 293  Eduardo Klafke            =  +2.63      301  |   +2.75   54 |   -0.12 1806 |  +13.97  450 |  Butler
 294  Alex Samodurov            =  +2.63      109  |   +1.15  594 |   +1.47  289 |  +21.69  150 |  North Carolina
 295  Pavle Nikolic             =  +2.62      151  |   +0.70  935 |   +1.93  127 |  +24.56   83 |  Murray St.
 296  Chris Tadjo               =  +2.62      196  |   +0.73  910 |   +1.90  134 |  +15.37  382 |  Santa Clara
 297  Ismaila Diagne            =  +2.62      205  |   +1.38  457 |   +1.23  425 |  +10.90  655 |  San Francisco
 298  Christian Collins         =  +2.62      162  |   +1.22  545 |   +1.40  334 |  +20.55  178 |  Southern California
 299  Cole Franklin             =  +2.61      208  |   +1.30  509 |   +1.31  378 |  +10.98  649 |  North Texas
 300  Kingston Tosi             =  +2.61      263  |   +1.36  470 |   +1.25  413 |  +22.10  138 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Will Hornseth             =  +2.60      262  |   +2.03  188 |   +0.56  985 |  +23.99   94 |  Utah St.
 302  Carmelo Pacheco           =  +2.59      198  |   +2.96   36 |   -0.37 2084 |  +12.07  578 |  UCF
 303  Benjamin Ahmed            =  +2.59      122  |   +1.00  702 |   +1.60  232 |  +27.25   46 |  Oklahoma St.
 304  Adam Olsen                =  +2.58      209  |   +1.28  517 |   +1.30  383 |  +16.06  349 |  Auburn
 305  Riley Allenspach          =  +2.58      121  |   +2.50   91 |   +0.09 1538 |  +23.87   97 |  Cincinnati
 306  Talis Soulhac             =  +2.58      255  |   +0.67  972 |   +1.91  130 |  +21.95  141 |  Murray St.
 307  Arden Conyers             =  +2.58      163  |   +1.39  451 |   +1.19  456 |  +17.75  283 |  Charlotte
 308  Jordan Pope               =  +2.58      272  |   +1.69  307 |   +0.89  669 |  +17.75  282 |  Texas A&M
 309  Dillon Battie             =  +2.57      260  |   +2.13  162 |   +0.44 1117 |  +12.67  537 |  Wichita St.
 310  Jayden Reid               =  +2.57      386  |   +1.41  439 |   +1.15  482 |   +5.70 1062 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jackson McAndrew          =  +2.56      193  |   +2.62   72 |   -0.06 1718 |  +13.32  485 |  Creighton
 312  London Jemison            =  +2.56      158  |   +2.60   74 |   -0.04 1692 |  +17.27  302 |  Alabama
 313  Kolby King                =  +2.55      160  |   +1.70  302 |   +0.84  705 |  +17.86  273 |  Auburn
 314  Kayden Mingo              =  +2.54      287  |   +1.58  356 |   +0.96  601 |  +13.96  452 |  Baylor
 315  Ege Demir                 =  +2.54      173  |   +1.21  554 |   +1.33  370 |  +15.63  368 |  Duquesne
 316  Fredrick King             =  +2.54      128  |   +1.93  212 |   +0.60  942 |  +14.90  408 |  Creighton
 317  Rubén Prey                =  +2.54      290  |   +1.00  700 |   +1.54  260 |  +19.05  221 |  St. John's (NY)
 318  Blake Harper              =  +2.53      266  |   +1.93  215 |   +0.60  947 |  +11.67  613 |  VCU
 319  Gavin Ward                =  +2.53      234  |   +1.80  268 |   +0.73  809 |   +4.98 1125 |  William & Mary
 320  Eemeli Yalaho             =  +2.52      165  |   +2.39  108 |   +0.14 1483 |  +20.91  166 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Semaj Stampley            =  +2.52      176  |   +2.97   35 |   -0.45 2173 |  +13.95  454 |  South Dakota St.
 322  Damari Wheeler-Thomas     =  +2.52      300  |   +2.11  166 |   +0.41 1162 |  +11.10  639 |  Boise St.
 323  Kristian Payne            =  +2.52      123  |   +0.80  855 |   +1.71  185 |  +14.30  437 |  CSU Bakersfield
 324  Kahmare Holmes            =  +2.50      167  |   +1.81  257 |   +0.69  842 |  +22.39  132 |  DePaul
 325  Vangelis Zougris          =  +2.49      308  |   +2.56   83 |   -0.07 1740 |  +11.60  615 |  Saint Mary's (CA)
 326  Torey Alston              =  +2.48      216  |   +3.31   21 |   -0.83 2558 |  +14.64  422 |  VCU
 327  Tru Washington            =  +2.47      312  |   +1.10  622 |   +1.37  354 |  +12.95  510 |  Xavier
 328  Jared Turner              =  +2.47      223  |   +1.66  317 |   +0.81  734 |  +11.61  614 |  Old Dominion
 329  Trey Parker               =  +2.46      209  |   +0.50 1136 |   +1.96  118 |  +15.26  387 |  Seton Hall
 330  Jalen Reece               =  +2.46      147  |   +1.10  625 |   +1.36  360 |  +25.32   67 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Landen Joseph             =  +2.45      238  |   +1.02  684 |   +1.43  309 |  +10.50  689 |  Dayton
 332  Kamrin Oriol              =  +2.45      140  |   +1.64  327 |   +0.80  739 |  +17.09  313 |  Akron
 333  Myles Colvin              =  +2.45      184  |   +1.36  468 |   +1.09  522 |  +18.19  256 |  Cincinnati
 334  Tom Koppens               =  +2.45      210  |   +2.22  141 |   +0.23 1373 |   +8.71  816 |  CSU Bakersfield
 335  Latrell Davis             =  +2.44      289  |   +2.11  165 |   +0.33 1249 |  +13.24  491 |  San Diego St.
 336  Joe Sterling              =  +2.43      137  |   +1.58  355 |   +0.85  703 |  +28.37   33 |  Texas
 337  Nick Dorn                 =  +2.42      209  |   +1.16  590 |   +1.27  403 |  +23.82   98 |  Miami (FL)
 338  Garwey Dual               =  +2.42      156  |   +1.64  331 |   +0.78  766 |  +11.87  599 |  Syracuse
 339  Darrion Williams          =  +2.41      225  |   +1.46  414 |   +0.95  611 |  +18.67  234 |  Texas Tech
 340  Darin Smith, Jr.          =  +2.40      169  |   +2.43  102 |   -0.02 1665 |  +16.37  339 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Jacob Patrick             =  +2.40       97  |   +1.48  404 |   +0.93  629 |  +24.45   85 |  SMU
 342  Jonah Hinton              =  +2.40      266  |   +1.71  299 |   +0.69  848 |  +17.28  300 |  Rhode Island
 343  Chance Westry             =  +2.39      194  |   +1.36  469 |   +1.03  559 |  +17.89  272 |  Xavier
 344  Mackenzie Mgbako          =  +2.39      277  |   +0.54 1093 |   +1.85  147 |  +17.75  281 |  Texas A&M
 345  Dylan Grant               =  +2.39      192  |   +0.72  912 |   +1.67  198 |  +15.26  388 |  Charlotte
 346  Mason Bendinger           =  +2.39      155  |   +2.07  182 |   +0.32 1272 |  +13.17  496 |  Western Mich.
 347  Jaylon Dean-Vines         =  +2.38      163  |   +1.27  522 |   +1.11  505 |  +13.34  483 |  McNeese
 348  Kalek House               =  +2.38      219  |   +0.80  858 |   +1.58  242 |  +14.06  447 |  Xavier
 349  Divine Ugochukwu          =  +2.37      211  |   +0.59 1051 |   +1.78  163 |  +22.82  117 |  LSU
 350  Ryan Moesch               =  +2.36      249  |   +1.27  519 |   +1.09  519 |  +12.54  548 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Lateef Patrick Jr         =  +2.36      305  |   +3.04   30 |   -0.67 2409 |  +11.31  629 |  Fordham
 352  Christian Gurdak          =  +2.35      199  |   +2.18  152 |   +0.17 1438 |  +12.73  529 |  Rutgers
 353  Gavin Sykes               =  +2.34      234  |   +0.91  769 |   +1.43  312 |  +14.34  435 |  TCU
 354  Kyan Evans                =  +2.34      300  |   +1.47  409 |   +0.87  676 |  +11.53  621 |  Minnesota
 355  Felix Kossaras            =  +2.34      210  |   +0.69  940 |   +1.64  215 |  +24.78   79 |  George Washington
 356  Aziz Olajuwon             =  +2.34      254  |   +1.68  311 |   +0.66  877 |  +10.92  653 |  Stanford
 357  Davion Thompson           =  +2.34      268  |   +2.15  159 |   +0.19 1416 |  +14.47  428 |  Arkansas
 358  DeShawn Harris-Smith      =  +2.34      298  |   +0.90  781 |   +1.44  307 |   +7.65  888 |  Delaware
 359  Andrija Grbovic           =  +2.33      133  |   +0.95  736 |   +1.38  348 |  +21.08  160 |  Oklahoma St.
 360  Ben Roseborough           =  +2.33      243  |   +1.92  216 |   +0.41 1164 |  +10.52  685 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jalen Cox                 =  +2.32      137  |   +0.42 1211 |   +1.90  132 |  +24.26   88 |  Southern California
 362  Ousmane Ndiaye            =  +2.31      162  |   +1.80  262 |   +0.51 1045 |  +13.27  488 |  Kentucky
 363  Jalen Haynes              =  +2.31      294  |   +1.66  318 |   +0.65  891 |   +9.08  783 |  Southern Ill.
 364  Keyshuan Tillery          =  +2.30      324  |   +1.92  219 |   +0.38 1190 |   +9.55  749 |  Charlotte
 365  Baraka Okojie             =  +2.30      270  |   +0.45 1179 |   +1.85  145 |  +16.46  336 |  George Mason
 366  Elijah Fisher             =  +2.30      267  |   +1.26  525 |   +1.04  556 |  +12.61  542 |  Seton Hall
 367  Aaron Bradshaw            =  +2.30      193  |   +0.88  789 |   +1.41  324 |   +5.81 1049 |  Tennessee St.
 368  Alvaro Folgueiras         =  +2.30      256  |   +2.06  184 |   +0.23 1369 |   +9.43  760 |  Louisville
 369  Kash Polk                 =  +2.29      166  |   +0.84  827 |   +1.45  302 |   +7.00  936 |  Jacksonville St.
 370  Blake Ellwein             =  +2.29       85  |   +0.86  812 |   +1.43  316 |  +21.93  142 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Dillan Shaw               =  +2.29      341  |   +1.36  467 |   +0.92  632 |  +14.07  445 |  Arizona St.
 372  Roko Prkačin              =  +2.29      247  |   +1.64  333 |   +0.65  889 |  +12.57  544 |  Penn St.
 373  Antwane Daniels           =  +2.27      147  |   +0.18 1468 |   +2.09   86 |  +13.23  492 |  Kennesaw St.
 374  Trent Lincoln             =  +2.27      140  |   +0.52 1116 |   +1.75  170 |  +23.13  109 |  TCU
 375  Rihards Vavers            =  +2.26      330  |   +1.54  374 |   +0.72  824 |   +5.90 1038 |  Memphis
 376  Franck Kepnang            =  +2.26       91  |   -0.12 1801 |   +2.38   55 |  +19.46  213 |  Kentucky
 377  Matthew Willenborg        =  +2.26      231  |   +1.75  290 |   +0.51 1044 |  +10.05  717 |  Cal St. Fullerton
 378  Kam Williams              =  +2.25      129  |   +0.37 1262 |   +1.88  143 |  +13.08  500 |  Kentucky
 379  Harry Bates               =  +2.25      198  |   +0.58 1062 |   +1.67  201 |   +3.79 1235 |  Denver
 380  Drew Fielder              =  +2.25      215  |   +2.22  140 |   +0.02 1618 |   +8.22  843 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Brayden Gross             =  +2.24      187  |   +2.51   89 |   -0.27 1975 |   +7.93  866 |  NIU
 382  Nordin Kapic              =  +2.24      271  |   +1.48  406 |   +0.76  781 |   +3.27 1289 |  Campbell
 383  Donovan Atwell            =  +2.23      224  |   +0.07 1594 |   +2.17   78 |  +17.48  293 |  Texas Tech
 384  Mantas Juzenas            =  +2.23      378  |   +2.02  196 |   +0.21 1385 |   +9.89  728 |  Saint Mary's (CA)
 385  Braden East               =  +2.23      125  |   +1.06  652 |   +1.17  470 |  +27.16   49 |  Houston
 386  Brenen Lorient            =  +2.22      237  |   +1.81  260 |   +0.42 1151 |  +16.12  346 |  West Virginia
 387  Elijah Crawford           =  +2.21      295  |   +1.44  425 |   +0.77  777 |  +10.41  694 |  Villanova
 388  Aleksas Bieliauskas       =  +2.20      217  |   +0.45 1183 |   +1.76  169 |  +14.68  413 |  South Carolina
 389  Jahnathan Lamothe         =  +2.20      220  |   +0.75  889 |   +1.44  305 |  +10.75  662 |  UNCW
 390  RJ Smith                  =  +2.19      164  |   +0.37 1265 |   +1.82  151 |  +17.62  288 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Zayden High               =  +2.19      270  |   +0.88  787 |   +1.30  384 |  +15.18  394 |  South Fla.
 392  Tyler Betsey              =  +2.19      283  |   +2.02  194 |   +0.17 1448 |  +12.31  564 |  BYU
 393  Josiah Moseley            =  +2.18      145  |   -0.44 2175 |   +2.62   32 |  +25.16   70 |  Texas Tech
 394  Jordan Ross               =  +2.18      254  |   +1.48  405 |   +0.70  839 |   +9.35  764 |  California
 395  Layne Taylor              =  +2.18      345  |   +1.13  608 |   +1.05  551 |   +7.86  873 |  Arkansas St.
 396  Marcus Millender          =  +2.17      281  |   +1.82  252 |   +0.36 1221 |   +9.09  782 |  Georgia
 397  Josh Scovens              =  +2.17      353  |   +1.16  587 |   +1.01  573 |  +13.69  468 |  Davidson
 398  Bryson Tiller             =  +2.17      273  |   +1.06  648 |   +1.11  506 |  +18.35  251 |  Missouri
 399  Shon Abaev                =  +2.17      191  |   +0.96  725 |   +1.20  446 |  +21.88  144 |  Florida St.
 400  Andrew Phillips           =  +2.16      172  |   +1.86  234 |   +0.30 1291 |  +23.18  108 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Kaspar Sepp               =  +2.16      220  |   +1.32  502 |   +0.84  709 |   +8.87  803 |  Cornell
 402  Mading Kuany              =  +2.16       97  |   +0.75  892 |   +1.41  328 |  +18.68  233 |  Georgia
 403  Christian Brown           =  +2.15       80  |   +1.16  591 |   +1.00  583 |  +30.85   18 |  Ole Miss
 404  Jake Ensminger            =  +2.15      317  |   +0.64  988 |   +1.50  273 |   +9.20  773 |  Santa Clara
 405  Ari Fulton                =  +2.15      263  |   +1.11  618 |   +1.03  560 |  +13.64  471 |  St. Bonaventure
 406  Sebastian Rancik          =  +2.14      305  |   +2.50   90 |   -0.35 2068 |  +16.85  326 |  Florida St.
 407  CJ Worsham                =  +2.14      157  |   +1.64  330 |   +0.50 1053 |   +6.11 1026 |  A&M-Corpus Christi
 408  Jeremiah Anderson         =  +2.14      204  |   +0.98  709 |   +1.16  477 |   +5.36 1090 |  Merrimack
 409  Enel St. Bernard          =  +2.14      225  |   +1.30  508 |   +0.84  712 |   +1.68 1427 |  Sam Houston
 410  Logan Carey               =  +2.14      167  |   +1.13  605 |   +1.00  577 |  +12.32  562 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Emmanuel Manyuon          =  +2.14      280  |   +0.08 1583 |   +2.05   98 |   +9.43  761 |  Marshall
 412  Michael Cooper            =  +2.13      266  |   +1.61  344 |   +0.52 1027 |   +8.25  840 |  California
 413  Cam Hutson                =  +2.13      169  |   +1.84  242 |   +0.29 1303 |  +18.62  237 |  Saint Louis
 414  Leonardo Marangon         =  +2.13      165  |   +0.53 1102 |   +1.60  229 |  +13.08  501 |  Providence
 415  Marcus Spears Jr.         =  +2.13      222  |   +0.63 1009 |   +1.50  271 |  +22.77  121 |  Texas
 416  Bol Agu                   =  +2.13      206  |   +0.96  731 |   +1.17  474 |   +2.69 1327 |  FDU
 417  Jaden Henley              =  +2.13      320  |   -0.20 1909 |   +2.33   62 |  +11.73  608 |  Grand Canyon
 418  Braden Hausen             =  +2.13      256  |   +0.64  993 |   +1.49  281 |  +15.28  385 |  High Point
 419  Jahari Williamson         =  +2.12      272  |   +0.81  846 |   +1.31  382 |   +6.98  941 |  Pepperdine
 420  Caleb Williams            =  +2.12      219  |   +1.94  208 |   +0.18 1432 |  +16.80  327 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Jalen Stokes              =  +2.12      262  |   +0.98  710 |   +1.14  492 |   +7.69  884 |  UC Davis
 422  Gallagher Placide         =  +2.12      225  |   +0.91  766 |   +1.21  444 |  +17.37  298 |  Wake Forest
 423  Noah Taitz                =  +2.12      153  |   +0.78  867 |   +1.34  365 |   +3.14 1301 |  Lindenwood
 424  Jahari Long               =  +2.12      290  |   +0.47 1164 |   +1.65  211 |  +11.87  598 |  Wichita St.
 425  Ian Jackson               =  +2.11      291  |   +0.96  727 |   +1.15  481 |  +18.62  238 |  St. John's (NY)
 426  Zacch Wiggins             =  +2.11      277  |   +1.05  653 |   +1.06  545 |   +9.00  795 |  Old Dominion
 427  Isaiah Elohim             =  +2.11      231  |   +1.61  343 |   +0.50 1059 |  +15.07  399 |  Virginia Tech
 428  Jason Jakstys             =  +2.10       79  |   +1.55  369 |   +0.55  997 |  +36.27    3 |  Illinois
 429  Jakub Nečas               =  +2.10      219  |   +1.24  538 |   +0.86  688 |  +16.86  325 |  South Carolina
 430  Tahj Staveskie            =  +2.09      215  |   +0.29 1359 |   +1.80  158 |  +11.73  609 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Evan Sterck               =  +2.09      202  |   +1.40  446 |   +0.69  847 |   -3.77 1963 |  Jacksonville
 432  Andrea Holden             =  +2.09      240  |   +1.09  627 |   +1.00  578 |  +12.70  532 |  Wright St.
 433  Christian Hammond         =  +2.09      258  |   +1.67  315 |   +0.42 1138 |  +17.07  316 |  NC State
 434  Gabe Oldham               =  +2.09      199  |   +0.59 1054 |   +1.50  274 |   +6.22 1009 |  Drake
 435  Elias Rapieque            =  +2.09      145  |   -0.18 1884 |   +2.27   66 |  +10.06  716 |  Loyola Chicago
 436  Yanis Bamba               =  +2.08      161  |   -0.34 2067 |   +2.42   50 |   +3.13 1304 |  Maine
 437  Quel'Ron House            =  +2.08      210  |   +1.36  472 |   +0.72  817 |  +17.37  297 |  Texas St.
 438  Gavin Placide             =  +2.08      326  |   +0.97  721 |   +1.12  503 |  +14.07  442 |  Wake Forest
 439  Jojo McIver               =  +2.07      252  |   +0.80  852 |   +1.27  401 |   +6.66  966 |  Colorado St.
 440  Decarl Payne              =  +2.07       89  |   +0.97  713 |   +1.10  510 |  +19.80  202 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Eric Dibami               =  +2.07      142  |   +1.02  681 |   +1.05  550 |  +18.14  259 |  UC Santa Barbara
 442  Bryson Howard             =  +2.06       78  |   +0.58 1068 |   +1.48  284 |  +24.70   80 |  Duke
 443  Finley Bizjack            =  +2.06      249  |   +1.03  669 |   +1.02  565 |  +15.54  375 |  West Virginia
 444  Maper Maker               =  +2.05       94  |   +2.25  130 |   -0.20 1899 |  +24.32   87 |  Arkansas
 445  Zaide Lowery              =  +2.05      165  |   -0.17 1873 |   +2.22   70 |  +12.38  559 |  Dayton
 446  Barrington Hargress       =  +2.04      290  |   +0.97  718 |   +1.07  534 |   +7.20  924 |  Colorado
 447  Austin Rapp               =  +2.04      210  |   +1.42  437 |   +0.62  919 |  +10.20  705 |  Wisconsin
 448  Jacob Lanier              =  +2.03      101  |   +1.07  639 |   +0.96  603 |  +27.49   42 |  Nebraska
 449  Tylik Weeks               =  +2.03      335  |   +0.87  796 |   +1.16  480 |   +5.50 1079 |  Memphis
 450  Caleb Williams            =  +2.03      161  |   +1.73  296 |   +0.30 1285 |  +15.06  402 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Isaiah Brown              =  +2.02      121  |   +1.31  504 |   +0.71  830 |  +17.01  320 |  Florida
 452  Dez White                 =  +2.02      142  |   +1.42  433 |   +0.60  946 |   +7.97  862 |  Temple
 453  Zvonimir Ivisic           =  +2.02      115  |   +0.37 1267 |   +1.66  208 |  +27.24   47 |  Illinois
 454  David Douglas Jr.         =  +2.02      281  |   +2.47   95 |   -0.45 2168 |   +6.65  968 |  NIU
 455  Alex Lloyd                =  +2.02       95  |   +1.46  416 |   +0.56  989 |  +25.10   72 |  Florida
 456  Brandon Lee               =  +2.01      268  |   +2.11  167 |   -0.10 1776 |   +8.92  801 |  James Madison
 457  Trey Green                =  +2.01      289  |   +2.12  164 |   -0.11 1792 |  +10.74  664 |  Saint Louis
 458  Owen Foxwell              =  +2.01      293  |   +0.94  748 |   +1.06  542 |   +7.52  900 |  Wisconsin
 459  Courterius Scott          =  +2.00      107  |   -0.01 1676 |   +2.01  109 |  +15.42  379 |  SFA
 460  Peyton Law                =  +1.99      195  |   +0.49 1145 |   +1.50  272 |   +9.23  769 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Tre Holloman              =  +1.99      293  |   +1.07  641 |   +0.92  633 |  +10.15  707 |  Grand Canyon
 462  Tristan Beckford          =  +1.99      235  |   +1.66  316 |   +0.33 1255 |   +7.49  903 |  Bowling Green
 463  Dusty Stromer             =  +1.98      348  |   +1.61  342 |   +0.37 1201 |   +9.08  785 |  San Diego
 464  Aleksa Milenkovic         =  +1.98      109  |   +1.08  630 |   +0.90  657 |   +9.53  753 |  California Baptist
 465  Jean Aranguren            =  +1.98      234  |   +1.32  494 |   +0.66  884 |  +21.08  161 |  George Washington
 466  Will Heimbrodt            =  +1.98      302  |   +0.13 1532 |   +1.85  148 |  +13.35  482 |  Seattle U
 467  ROBBIE.AVILA              =  +1.98      109  |   +1.65  324 |   +0.33 1262 |  +13.89  458 |  TCU
 468  Jevon Hill                =  +1.98      228  |   +2.03  190 |   -0.05 1706 |  +11.89  596 |  San Diego
 469  Brett Decker Jr.          =  +1.97      232  |   +1.68  309 |   +0.29 1302 |  +17.02  318 |  Baylor
 470  Eric Mahaffey             =  +1.96      166  |   +0.69  943 |   +1.27  395 |  +15.77  361 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Sam Hughes                =  +1.96      308  |   +0.74  902 |   +1.23  427 |   +3.95 1221 |  Boston U.
 472  Jake Fiegen               =  +1.96      319  |   +0.21 1445 |   +1.75  171 |   +9.80  732 |  Villanova
 473  Azavier Robinson          =  +1.95      177  |   +2.34  110 |   -0.39 2110 |  +21.82  145 |  UCLA
 474  Austin Maurer             =  +1.95      251  |   -0.60 2338 |   +2.55   38 |   +9.21  772 |  Stanford
 475  PJ Haggerty               =  +1.95      291  |   +0.24 1408 |   +1.71  188 |  +13.03  505 |  Texas A&M
 476  Jayden Thomas             =  +1.95      129  |   +1.03  673 |   +0.92  639 |   +6.46  982 |  North Dakota
 477  Imanuel Zorgvol           =  +1.94      172  |   +0.49 1141 |   +1.45  303 |   +2.60 1335 |  Hofstra
 478  Mekhi Wallace             =  +1.94       85  |   +1.05  660 |   +0.90  660 |   +6.51  975 |  A&M-Corpus Christi
 479  Martin Kalu               =  +1.94      206  |   +1.30  510 |   +0.64  899 |   +6.27 1000 |  Col. of Charleston
 480  Caleb Sanders             =  +1.94      288  |   +2.29  122 |   -0.35 2067 |   +8.08  853 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Roman Siulepa             =  +1.94      138  |   +0.25 1400 |   +1.69  193 |  +21.44  152 |  Ole Miss
 482  Rueben Chinyelu           =  +1.94      234  |   +2.47   94 |   -0.54 2279 |  +12.91  514 |  Florida
 483  Jackson Fields            =  +1.94      260  |   +1.84  243 |   +0.10 1525 |   +9.68  739 |  Georgia Tech
 484  Lino Mark                 =  +1.93      244  |   +1.80  270 |   +0.14 1480 |  +10.85  657 |  Rutgers
 485  Kalu Anya                 =  +1.93      137  |   +0.34 1296 |   +1.59  237 |  +20.66  174 |  Virginia
 486  Justin Neely              =  +1.93      167  |   +2.58   80 |   -0.66 2400 |  +10.66  669 |  Colorado
 487  ZZ Clark                  =  +1.93      204  |   +1.13  603 |   +0.79  750 |   +4.40 1183 |  William & Mary
 488  Brigham Rogers            =  +1.92      296  |   +0.12 1539 |   +1.80  157 |  +19.70  206 |  Murray St.
 489  Arminas Vilkas            =  +1.92      204  |   +1.19  566 |   +0.73  815 |   +8.66  820 |  UT Martin
 490  Bobby Durkin              =  +1.91      252  |   +1.05  657 |   +0.86  684 |  +12.03  582 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Reed Bailey               =  +1.91      123  |   +0.36 1270 |   +1.54  256 |  +22.50  131 |  St. John's (NY)
 492  Preston Squire            =  +1.91      226  |   +0.31 1338 |   +1.60  230 |   +7.78  879 |  Bowling Green
 493  Efe Demirel               =  +1.90      264  |   +0.54 1094 |   +1.36  359 |  +11.80  604 |  Grand Canyon
 494  Miles Byrd                =  +1.90      320  |   +0.17 1484 |   +1.74  179 |   +9.00  796 |  Providence
 495  Max Weisbrod              =  +1.90      304  |   +3.76    8 |   -1.86 3153 |   +5.81 1048 |  NIU
 496  Denzel Aberdeen           =  +1.88      271  |   +1.86  235 |   +0.02 1616 |  +10.90  654 |  Florida
 497  Renars Sondors            =  +1.88      167  |   +2.32  112 |   -0.44 2159 |  +13.88  459 |  Wyoming
 498  Fred Payne                =  +1.88      248  |   +2.84   43 |   -0.96 2673 |   +5.72 1058 |  Oregon
 499  Legend Smiley             =  +1.88      289  |   +2.44  100 |   -0.56 2303 |  +17.83  277 |  Oregon St.
 500  Luca Vincini              =  +1.88      133  |   +0.84  833 |   +1.05  553 |  +17.35  299 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  C.J. Cox                  =  +1.88      297  |   +2.25  131 |   -0.37 2094 |   +8.17  847 |  Purdue
 502  Khaden Bennett            =  +1.88      294  |   +1.56  362 |   +0.32 1273 |  +12.40  556 |  Wyoming
 503  Jarin Stevenson           =  +1.87      232  |   +0.60 1039 |   +1.27  399 |   +8.79  807 |  North Carolina
 504  Billy Richmond III        =  +1.87      313  |   +1.39  453 |   +0.48 1073 |  +11.93  589 |  Arkansas
 505  Jaxon Kohler              =  +1.86      242  |   +2.23  136 |   -0.37 2087 |  +12.69  536 |  BYU
 506  Ilija Milijasevic         =  +1.86      252  |   +1.23  539 |   +0.63  914 |  +11.58  617 |  Wright St.
 507  Cameron Williams          =  +1.86       79  |   +0.54 1091 |   +1.32  376 |  +26.67   52 |  Duke
 508  Jaden Bailes              =  +1.86      172  |   +0.77  877 |   +1.09  521 |  +15.37  381 |  Seattle U
 509  Thomas Bassong            =  +1.86      211  |   +0.74  900 |   +1.12  501 |  +12.38  560 |  Mississippi St.
 510  Junior County             =  +1.85      150  |   +1.42  435 |   +0.43 1127 |  +15.71  364 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Braden Pierce             =  +1.85      177  |   +0.47 1155 |   +1.38  346 |   +9.07  786 |  Col. of Charleston
 512  Styles Phipps             =  +1.85      252  |   +0.33 1317 |   +1.52  263 |  +12.54  547 |  Nevada
 513  Justin Pippen             =  +1.85      278  |   +1.90  226 |   -0.05 1701 |   +9.58  747 |  Ohio St.
 514  Sekou Konneh              =  +1.85      212  |   +1.80  269 |   +0.05 1585 |  +12.96  507 |  San Diego
 515  Anthony Ponga             =  +1.84      228  |   +1.53  385 |   +0.32 1270 |   +8.07  854 |  Cal St. Fullerton
 516  Tajh Ariza                =  +1.84      149  |   +0.68  952 |   +1.16  479 |   +7.13  930 |  Oregon
 517  Amani Hansberry           =  +1.84      292  |   +2.16  157 |   -0.32 2024 |  +12.92  513 |  Virginia Tech
 518  Koree Cotton              =  +1.84      245  |   +0.23 1414 |   +1.61  228 |  +15.66  366 |  DePaul
 519  Rakim Chaney              =  +1.84      276  |   +0.85  820 |   +0.99  589 |   +4.44 1177 |  Valparaiso
 520  Hudson Greer              =  +1.84      192  |   +0.28 1363 |   +1.55  250 |   +9.74  735 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Chris Davis Jr            =  +1.83      315  |   +1.79  273 |   +0.04 1595 |  +11.73  610 |  South Fla.
 522  Jaxon Prunty              =  +1.83      108  |   +1.23  542 |   +0.60  944 |   +8.61  824 |  Western Caro.
 523  Daniel Jacobsen           =  +1.83      314  |   +1.69  305 |   +0.13 1486 |   +7.99  859 |  Purdue
 524  Kobi Pearson              =  +1.82      123  |   +0.84  832 |   +0.98  592 |  +13.29  486 |  SFA
 525  Ofri Naveh                =  +1.82      253  |   +0.97  715 |   +0.84  708 |   +3.70 1241 |  Middle Tenn.
 526  Zach Philipkoski          =  +1.82      286  |   +1.52  389 |   +0.30 1292 |  +12.07  579 |  St. Bonaventure
 527  Khadim Mboup              =  +1.81      173  |   +0.24 1405 |   +1.57  243 |  +14.00  449 |  BYU
 528  Denton Forsythe           =  +1.81      117  |   +0.72  917 |   +1.10  509 |  +16.38  338 |  Tulsa
 529  Trent Perry               =  +1.81      126  |   +2.29  123 |   -0.47 2213 |  +18.14  258 |  Kansas
 530  DANIEL.JAMES              =  +1.81      112  |   +0.64  999 |   +1.18  464 |  +11.10  638 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Elzie Harrington          =  +1.81      284  |   +1.17  576 |   +0.64  898 |  +12.27  566 |  San Diego St.
 532  Jaden Toombs              =  +1.81      273  |   +1.53  382 |   +0.28 1309 |  +14.82  410 |  SMU
 533  Jax Kerr                  =  +1.81      150  |   +1.63  335 |   +0.17 1440 |  +18.37  250 |  Saint Louis
 534  Curtis Givens III         =  +1.81      103  |   +0.52 1108 |   +1.28  393 |  +18.12  261 |  Ohio St.
 535  Chris Howell              =  +1.80      161  |   +1.31  503 |   +0.49 1065 |  +13.71  465 |  New Mexico
 536  Dominick Stewart          =  +1.80      292  |   +1.02  678 |   +0.78  769 |   +6.34  991 |  Richmond
 537  Magoon Gwath              =  +1.80      186  |   -0.12 1800 |   +1.92  129 |  +17.58  290 |  DePaul
 538  Terry Copeland Jr.        =  +1.80      133  |   +0.13 1521 |   +1.66  203 |  +17.22  306 |  Seton Hall
 539  Patton Pinkins            =  +1.80      236  |   +0.51 1126 |   +1.29  390 |  +17.93  269 |  Ole Miss
 540  Blue Cain                 =  +1.80      317  |   +0.94  750 |   +0.86  692 |   +7.43  910 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jasen Green               =  +1.79      170  |   +1.60  350 |   +0.20 1404 |   +8.39  831 |  Creighton
 542  KJ Younger                =  +1.79      165  |   +0.39 1239 |   +1.40  331 |  +18.12  260 |  Texas St.
 543  Jahmere Tripp             =  +1.79      196  |   +1.63  334 |   +0.16 1458 |  +17.79  279 |  Rhode Island
 544  Jack Benter               =  +1.79      270  |   +1.34  480 |   +0.45 1109 |   +9.02  788 |  Purdue
 545  Jaland Lowe               =  +1.79      343  |   +2.07  180 |   -0.28 1980 |  +12.53  549 |  Georgetown
 546  Fawaz "Tacko" Ifaola      =  +1.79      159  |   +1.90  224 |   -0.11 1796 |  +10.59  675 |  Fla. Atlantic
 547  Derin Saran               =  +1.79      306  |   +2.64   67 |   -0.85 2568 |   +6.24 1006 |  Richmond
 548  DeWayne Brown II          =  +1.79      298  |   +0.14 1512 |   +1.65  213 |   +6.99  939 |  Tennessee
 549  Patrick Wessler           =  +1.79      283  |   +1.81  259 |   -0.02 1667 |   +9.65  741 |  UNCW
 550  Malique Ewin              =  +1.78      199  |   +1.77  280 |   +0.01 1627 |   +6.25 1004 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Jace Whiting              =  +1.78      218  |   +1.44  423 |   +0.34 1245 |  +10.35  697 |  UTEP
 552  Jaden Brown               =  +1.78      119  |   +0.16 1492 |   +1.62  223 |  +12.65  539 |  Fairfield
 553  Niccolo Moretti           =  +1.77      291  |   +1.41  438 |   +0.36 1223 |  +10.60  674 |  Lamar University
 554  Teodor Simic              =  +1.77      165  |   +0.87  804 |   +0.90  650 |   +6.50  977 |  UT Arlington
 555  Chris Loofe               =  +1.77      193  |   +0.65  984 |   +1.12  502 |  +11.42  626 |  Tulsa
 556  Ade Popoola               =  +1.77      245  |   +0.87  806 |   +0.90  653 |  +14.07  444 |  DePaul
 557  Brayden Fagbemi           =  +1.76       97  |   +0.22 1429 |   +1.54  257 |  +16.53  335 |  UC Davis
 558  Alex Steen                =  +1.76      165  |   +2.32  114 |   -0.56 2299 |  +18.96  224 |  Florida St.
 559  Mike Nwoko                =  +1.76      243  |   +0.50 1134 |   +1.26  409 |  +12.99  506 |  Xavier
 560  CJ Shaw                   =  +1.76      185  |   +0.62 1013 |   +1.13  493 |  +15.71  363 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Money Williams            =  +1.76      259  |   +1.34  481 |   +0.41 1154 |  +11.87  597 |  Boston College
 562  Nate Pickens              =  +1.75      155  |   +0.71  926 |   +1.05  554 |  +15.62  369 |  BYU
 563  Marcus Johnson            =  +1.75      220  |   +1.56  365 |   +0.19 1414 |  +12.15  573 |  South Carolina
 564  Grayson Grove             =  +1.75      200  |   +1.82  251 |   -0.07 1744 |  +12.85  519 |  Minnesota
 565  Shane Pendergrass         =  +1.75      150  |   +0.83  840 |   +0.92  631 |  +18.42  247 |  George Mason
 566  Ben Waller                =  +1.74      137  |   +1.58  354 |   +0.16 1455 |   +5.33 1092 |  UC Riverside
 567  Brant Byers               =  +1.74      221  |   +0.37 1264 |   +1.37  353 |  +10.21  704 |  Penn St.
 568  Derwin Hodge              =  +1.74      160  |   +0.59 1045 |   +1.15  486 |   +4.31 1195 |  South Carolina St.
 569  Jaylen Lawal              =  +1.74      233  |   +0.56 1073 |   +1.18  465 |  +10.13  710 |  Tulsa
 570  Zach Bleshoy              =  +1.74      223  |   +1.75  291 |   -0.01 1646 |   +7.55  894 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Braydon Hawthorne         =  +1.74      147  |   +1.14  601 |   +0.60  952 |  +12.25  568 |  Kentucky
 572  Kyle Jorgensen            =  +1.73      321  |   +0.63 1001 |   +1.10  508 |   +5.62 1069 |  Colorado St.
 573  Jake Wilkins              =  +1.73      234  |   +1.12  612 |   +0.61  936 |   +8.75  809 |  California
 574  Jonathan Barton           =  +1.73      165  |   -0.68 2416 |   +2.41   52 |  +10.49  690 |  Towson
 575  Pharaoh Compton           =  +1.73      123  |   +1.69  308 |   +0.04 1599 |   +9.54  750 |  Oregon
 576  Lefteris Liotopoulos      =  +1.72      177  |   +0.43 1198 |   +1.29  391 |  +18.25  255 |  St. John's (NY)
 577  Nikola Dzepina            =  +1.72      294  |   +1.04  664 |   +0.68  858 |   +7.51  901 |  Washington
 578  Promis N'Landu            =  +1.72      186  |   +0.61 1029 |   +1.11  504 |  +21.90  143 |  George Washington
 579  Lamine Niang              =  +1.72       81  |   +0.48 1154 |   +1.24  420 |  +12.74  528 |  CSUN
 580  Isaia Howard              =  +1.72      220  |   +1.48  402 |   +0.23 1368 |  +12.00  585 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Isaiah Henry              =  +1.71      308  |   +1.25  531 |   +0.46 1099 |   -2.55 1843 |  Queens (NC)
 582  Iyran Francis Jr.         =  +1.71      182  |   +1.07  640 |   +0.64  900 |   +8.99  797 |  Louisiana Tech
 583  Jacolb Fredson-Cole       =  +1.71      300  |   +1.77  279 |   -0.06 1726 |   +5.92 1037 |  Georgia St.
 584  Chase Thompson            =  +1.71      267  |   +0.62 1015 |   +1.09  520 |   +7.52  899 |  Clemson
 585  Peyton McCollum           =  +1.71      128  |   +1.88  229 |   -0.18 1869 |  +19.05  220 |  Iowa
 586  Dorian Finister           =  +1.71      204  |   -0.00 1664 |   +1.71  186 |  +10.19  706 |  Charlotte
 587  Joey Chammaa              =  +1.71      343  |   +0.83  835 |   +0.87  673 |   +6.72  962 |  San Jose St.
 588  Ayden Evans               =  +1.71      236  |   +0.11 1554 |   +1.60  231 |   +1.17 1460 |  Maine
 589  DeMarcus Surratt          =  +1.70      201  |   +0.96  730 |   +0.74  792 |   +0.01 1569 |  Bellarmine
 590  Emmanuel Kanga            =  +1.70      189  |   +0.35 1283 |   +1.35  362 |  +16.34  341 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  RJ Johnson                =  +1.70      247  |   +0.32 1324 |   +1.38  349 |  +10.37  696 |  Mississippi St.
 592  Chris Johnson             =  +1.70      257  |   +1.46  413 |   +0.24 1362 |  +17.61  289 |  Oregon St.
 593  Corey Stephenson          =  +1.70      238  |   -0.07 1744 |   +1.77  165 |  +16.68  329 |  Ole Miss
 594  Micah Robinson            =  +1.69      335  |   +1.72  297 |   -0.03 1673 |  +11.80  605 |  TCU
 595  Aleks Alston              =  +1.69      182  |   +0.76  884 |   +0.93  626 |   +8.34  833 |  UAB
 596  Skyy Clark                =  +1.69      327  |   +1.74  293 |   -0.05 1699 |  +16.98  321 |  LSU
 597  Tavari Johnson            =  +1.69      264  |   +1.38  460 |   +0.31 1277 |   +5.41 1086 |  Col. of Charleston
 598  Tristan Vukotic           =  +1.69      106  |   +1.21  552 |   +0.48 1077 |  +13.55  475 |  Rice
 599  Jimmy Oladokun Jr.        =  +1.69      245  |   +0.17 1482 |   +1.52  264 |   +7.55  895 |  Rice
 600  T.O. Barrett              =  +1.69      130  |   -0.37 2100 |   +2.05   97 |  +23.01  112 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Johan Munch               =  +1.69      177  |   +0.84  834 |   +0.85  698 |  +14.29  438 |  SMU
 602  Nolan Minessale           =  +1.68      184  |   -0.01 1677 |   +1.69  191 |  +19.13  218 |  Marquette
 603  Ishan Sharma              =  +1.68      297  |   +1.75  289 |   -0.07 1742 |  +10.87  656 |  Saint Louis
 604  Jovan Milicevic           =  +1.67      277  |   +0.50 1137 |   +1.18  466 |  +12.69  534 |  Xavier
 605  Ty Owens                  =  +1.67      237  |   +1.41  443 |   +0.26 1341 |   +9.01  789 |  Tennessee Tech
 606  Elisee Assui              =  +1.66      214  |   +1.32  500 |   +0.35 1231 |  +15.61  370 |  Florida St.
 607  Filip Petkovski           =  +1.66      221  |   +0.66  976 |   +1.00  580 |   +7.45  908 |  UT Martin
 608  Will Felton               =  +1.66      187  |   +0.18 1474 |   +1.48  282 |  +10.06  715 |  N.C. A&T
 609  Sharron Young             =  +1.66      262  |   +0.46 1167 |   +1.20  451 |   +1.05 1471 |  Western Ky.
 610  Mekhi Mason               =  +1.66      329  |   +1.16  584 |   +0.49 1063 |   +7.16  928 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Miro Little               =  +1.66      167  |   +0.64  992 |   +1.02  569 |  +15.39  380 |  UC Santa Barbara
 612  Efeosa Oliogu-Elabor      =  +1.66      208  |   +0.65  987 |   +1.01  572 |  +16.94  322 |  George Mason
 613  Darius Bivins             =  +1.66      287  |   +1.17  582 |   +0.49 1067 |   +9.75  734 |  Saint Mary's (CA)
 614  James Scott               =  +1.65      275  |   +1.21  558 |   +0.44 1119 |   +8.04  856 |  Georgia
 615  Max Vanlaningham          =  +1.64      112  |   +0.22 1435 |   +1.43  318 |   +3.95 1220 |  Long Beach St.
 616  Connor Igoe               =  +1.64      326  |   -0.08 1754 |   +1.72  182 |   +7.25  919 |  Columbia
 617  Braeden Smith             =  +1.64      354  |   +1.93  211 |   -0.29 1999 |  +11.81  603 |  Notre Dame
 618  Koren Johnson             =  +1.64      144  |   +0.26 1387 |   +1.38  350 |   +9.94  724 |  Portland St.
 619  Ben Kopetzki              =  +1.64      281  |   +0.69  950 |   +0.96  607 |   +2.34 1362 |  App State
 620  Massamba Diop             =  +1.64      222  |   +1.51  392 |   +0.12 1502 |  +11.83  602 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Kaden Gumbs               =  +1.63      226  |   +0.89  784 |   +0.75  789 |  +19.53  211 |  Texas St.
 622  Justin Nordin             =  +1.63      126  |   +0.21 1447 |   +1.42  319 |   +0.96 1477 |  Navy
 623  Kameron Taylor            =  +1.63      286  |   +1.67  314 |   -0.04 1688 |  +15.57  373 |  Florida St.
 624  Giannos Xanthopoulos      =  +1.63       96  |   -0.49 2240 |   +2.12   83 |   +7.07  933 |  New Hampshire
 625  Kanon Catchings           =  +1.62      289  |   +0.37 1259 |   +1.25  414 |   +6.79  956 |  Georgia
 626  Brewer Carruth            =  +1.62      111  |   -0.06 1722 |   +1.68  195 |   +4.35 1189 |  Southern Miss.
 627  Juslin Bodo Bodo          =  +1.62      150  |   +1.14  600 |   +0.47 1079 |  +18.11  263 |  Baylor
 628  Mark Mitchell             =  +1.61      222  |   +1.53  379 |   +0.08 1545 |  +18.89  225 |  Missouri
 629  Jackson Keith             =  +1.61      216  |   +0.82  843 |   +0.79  747 |  +13.70  467 |  Davidson
 630  Andrew Meadow             =  +1.61      230  |   +1.47  408 |   +0.14 1475 |   +4.68 1153 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Cade Norris               =  +1.61      252  |   +1.90  227 |   -0.29 1992 |   +2.39 1355 |  Samford
 632  Jakub Szumert             =  +1.61      233  |   +0.07 1595 |   +1.54  258 |  +16.30  343 |  SMU
 633  Isaiah Sy                 =  +1.61      203  |   -0.14 1835 |   +1.75  173 |  +12.65  538 |  San Diego St.
 634  Dominick Nelson           =  +1.61      259  |   +0.83  838 |   +0.78  767 |   +5.22 1105 |  Utah Valley
 635  Terrence Hill Jr.         =  +1.60      284  |   +0.04 1631 |   +1.57  244 |   +7.62  889 |  Tennessee
 636  Nolan Adekunle            =  +1.60      242  |   +1.21  551 |   +0.39 1185 |  +18.31  253 |  Virginia
 637  Josh Pascarelli           =  +1.60      364  |   +0.36 1278 |   +1.24  419 |   +3.59 1253 |  Colorado St.
 638  Jalen Jackson             =  +1.60      332  |   +1.08  632 |   +0.52 1033 |  +10.57  679 |  Butler
 639  Aiden Argabright          =  +1.60      296  |   +0.77  876 |   +0.83  718 |   +6.31  994 |  Richmond
 640  Ben Defty                 =  +1.60      178  |   +0.34 1301 |   +1.26  408 |  +17.78  280 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Jaxson Thompson           =  +1.59      292  |   +1.51  396 |   +0.09 1540 |   +6.17 1014 |  Rice
 642  Tahaad Pettiford          =  +1.59      212  |   +1.51  393 |   +0.08 1548 |  +12.03  583 |  Auburn
 643  BJ Plummer                =  +1.59      191  |   +0.04 1618 |   +1.55  255 |   -0.84 1651 |  North Florida
 644  Adrian Myers              =  +1.58      257  |   +0.49 1146 |   +1.09  516 |   +7.99  861 |  James Madison
 645  Jelani Hamilton           =  +1.58      202  |   +1.87  233 |   -0.28 1988 |   +6.97  943 |  Fla. Atlantic
 646  Tyler Perkins             =  +1.58      321  |   -0.06 1724 |   +1.64  219 |   +8.10  852 |  Villanova
 647  Austin Herro              =  +1.58      198  |   +1.41  442 |   +0.17 1443 |   +5.97 1035 |  St. Thomas (MN)
 648  Matt Able                 =  +1.58      250  |   +1.70  304 |   -0.12 1805 |   +7.44  909 |  North Carolina
 649  Alex Dickeson             =  +1.58      252  |   +0.96  724 |   +0.61  934 |   +7.76  880 |  Colorado
 650  Luke Wilson               =  +1.58      195  |   +0.96  728 |   +0.62  929 |  +10.94  650 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Davante Hackett           =  +1.57      167  |   +0.71  919 |   +0.86  691 |  +12.31  563 |  Tennessee Tech
 652  Joshua Dent               =  +1.57      374  |   +1.92  218 |   -0.35 2064 |   +8.73  812 |  Saint Mary's (CA)
 653  Ruben Dominguez           =  +1.57      191  |   -0.44 2182 |   +2.01  108 |  +15.98  352 |  Xavier
 654  Christian Jeffrey         =  +1.57      182  |   -0.44 2174 |   +2.00  110 |   +8.86  804 |  Loyola Chicago
 655  Sam Brown                 =  +1.57      319  |   +0.84  830 |   +0.73  812 |  +12.30  565 |  Davidson
 656  Alex Mack                 =  +1.57      163  |   +0.01 1649 |   +1.55  248 |   -1.50 1728 |  Canisius
 657  Makaih Williams           =  +1.56      173  |   +1.18  572 |   +0.38 1187 |  +15.92  355 |  Grand Canyon
 658  Eetu Heinonen             =  +1.56      108  |   +0.13 1538 |   +1.44  308 |  +20.01  193 |  Davidson
 659  Dorian Grosber            =  +1.56      389  |   +1.03  674 |   +0.53 1012 |   +0.08 1561 |  Northeastern
 660  Davion Hill               =  +1.56      240  |   +2.07  178 |   -0.51 2256 |  +10.75  663 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Xavier Edmonds            =  +1.56      244  |   +1.13  610 |   +0.43 1128 |  +13.47  478 |  TCU
 662  Ahmere Carson             =  +1.56      258  |   +1.03  668 |   +0.52 1032 |   -0.09 1584 |  Green Bay
 663  Jordan Frison             =  +1.55      254  |   +1.64  329 |   -0.09 1759 |  +10.69  668 |  Wichita St.
 664  Drayton Jones             =  +1.55      241  |   +0.82  844 |   +0.73  803 |  +12.80  523 |  Butler
 665  Colben Landrew            =  +1.55      256  |   +0.45 1175 |   +1.10  512 |  +11.49  625 |  UConn
 666  Fedor Zugic               =  +1.55      213  |   +0.43 1203 |   +1.12  497 |  +10.58  676 |  Santa Clara
 667  Elliot Cadeau             =  +1.55      348  |   +0.31 1343 |   +1.24  423 |   +6.33  992 |  Michigan
 668  Jamari McDowell           =  +1.54      251  |   +2.17  154 |   -0.63 2378 |  +12.79  524 |  Wake Forest
 669  Grant Randall             =  +1.54      282  |   +1.18  570 |   +0.36 1211 |   +7.68  886 |  Dayton
 670  Chuck Bailey III          =  +1.54      240  |   +1.04  667 |   +0.51 1041 |   +9.14  777 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jayden Jones              =  +1.54      187  |   -0.10 1780 |   +1.65  214 |   +1.95 1400 |  Tennessee St.
 672  Amare Bynum               =  +1.54      318  |   +1.83  245 |   -0.29 1994 |   +8.81  806 |  Ohio St.
 673  Tyler Johnson             =  +1.54      224  |   +0.28 1370 |   +1.26  406 |  +12.71  531 |  Virginia Tech
 674  Elyjah Freeman            =  +1.54      232  |   +0.71  927 |   +0.83  714 |  +22.28  134 |  Texas
 675  CJ Brown                  =  +1.54      247  |   +0.61 1026 |   +0.93  625 |  +14.66  417 |  High Point
 676  Kory Mincy                =  +1.54      256  |   +0.54 1097 |   +1.00  576 |  +12.65  540 |  South Carolina
 677  Tariq Francis             =  +1.54      240  |   +1.41  441 |   +0.13 1494 |   +9.45  758 |  Rutgers
 678  Tyler Bike                =  +1.54      336  |   -0.12 1804 |   +1.66  204 |   +0.71 1501 |  New Hampshire
 679  King Grace                =  +1.54      184  |   +1.77  283 |   -0.23 1931 |  +11.75  607 |  Mississippi St.
 680  Jaquay Randolph           =  +1.54      320  |   +1.26  528 |   +0.28 1317 |   +0.49 1524 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Rikus Schulte             =  +1.53      177  |   +1.05  655 |   +0.48 1072 |  +12.95  512 |  Fordham
 682  AJ Levine                 =  +1.53      127  |   +0.43 1197 |   +1.10  511 |   +8.95  800 |  Penn
 683  Neiko Mundey              =  +1.52       83  |   +0.62 1018 |   +0.90  647 |  +26.65   53 |  Texas A&M
 684  Josh Gatete               =  +1.52      189  |   +0.96  722 |   +0.56  993 |   +5.66 1064 |  Air Force
 685  Eli Herbert               =  +1.52      228  |   +1.53  378 |   -0.01 1654 |   +4.53 1168 |  Liberty
 686  Michael Mora              =  +1.52      202  |   +0.64  990 |   +0.87  674 |  +13.39  481 |  Wyoming
 687  Eli Shetlar               =  +1.52      200  |   +0.31 1334 |   +1.20  445 |   +6.15 1018 |  Drake
 688  Rashad King               =  +1.52      386  |   +0.75  895 |   +0.77  776 |   -0.05 1578 |  Northeastern
 689  JaQualon "JQ" Roberts     =  +1.51      133  |   +0.44 1186 |   +1.07  535 |  +16.58  334 |  Davidson
 690  Brogan Madson             =  +1.50      205  |   +1.24  537 |   +0.26 1336 |   +7.17  927 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Marcis Ponder             =  +1.50      200  |   +0.95  744 |   +0.55 1001 |  +17.10  311 |  Florida St.
 692  Mike James                =  +1.50      289  |   -0.31 2032 |   +1.81  152 |  +12.23  571 |  South Fla.
 693  CJ Luster                 =  +1.49      256  |   +1.77  278 |   -0.28 1979 |   +9.01  792 |  UNCW
 694  Cooper Bowser             =  +1.49      266  |   -0.10 1776 |   +1.59  234 |  +12.61  541 |  Arkansas
 695  Brady Dunlap              =  +1.49      163  |   +0.25 1404 |   +1.25  417 |  +10.57  680 |  Georgia
 696  Bubz Alvarez              =  +1.49      187  |   +0.74  899 |   +0.75  787 |   +7.46  907 |  Houston Christian
 697  Jaydon Young              =  +1.49      140  |   +0.96  735 |   +0.53 1013 |  +12.03  581 |  North Carolina
 698  CJ O'Hara                 =  +1.49      266  |   +0.75  887 |   +0.73  810 |  +10.43  692 |  Wright St.
 699  Chadlyn Traylor           =  +1.49      226  |   +0.95  737 |   +0.53 1016 |  +12.48  552 |  Wright St.
 700  Mervedi Miteo             =  +1.48       88  |   +1.10  623 |   +0.39 1186 |  +17.84  276 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Dominic Eason             =  +1.48      219  |   +1.18  574 |   +0.31 1280 |   +8.19  845 |  Lamar University
 702  Pop Isaacs                =  +1.48      271  |   +0.33 1312 |   +1.15  485 |   +9.74  736 |  Oklahoma
 703  Kobe McDowell-White       =  +1.48      267  |   +1.56  363 |   -0.08 1754 |   +5.18 1107 |  Chattanooga
 704  Jordy Barnes              =  +1.48      259  |   +0.68  959 |   +0.80  741 |   +5.16 1109 |  Utah Valley
 705  Lathan Sommerville        =  +1.48      163  |   +1.60  348 |   -0.13 1808 |   +9.30  765 |  Washington
 706  Jan Vide                  =  +1.48       98  |   +0.09 1569 |   +1.38  340 |  +20.39  183 |  Virginia
 707  Dominik Robinson          =  +1.48      131  |   +1.32  497 |   +0.15 1465 |   +4.35 1188 |  Washington St.
 708  Mekhi Lowery              =  +1.48      219  |   +0.52 1118 |   +0.96  606 |   +8.62  822 |  UIC
 709  Tylen Riley               =  +1.47      176  |   +0.91  770 |   +0.56  983 |  +12.69  535 |  Cincinnati
 710  Xzayvier Brown            =  +1.47      241  |   +0.19 1459 |   +1.28  394 |   +8.26  839 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Michael Zanoni            =  +1.47      367  |   +1.48  403 |   -0.01 1650 |   +3.90 1228 |  Penn
 712  Josiah Sanders            =  +1.46       99  |   +1.34  486 |   +0.12 1499 |   -0.00 1576 |  Montana
 713  M.J. Wardlow              =  +1.46      171  |   +1.55  368 |   -0.09 1762 |   +9.13  779 |  Lamar University
 714  Garrett Johnson           =  +1.46      262  |   +1.85  238 |   -0.39 2112 |  +11.76  606 |  South Fla.
 715  Davion Hannah             =  +1.46      116  |   -0.04 1705 |   +1.50  277 |  +19.97  197 |  South Carolina
 716  Kaia Isaac                =  +1.45      219  |   -0.48 2220 |   +1.93  125 |   +0.74 1498 |  Portland
 717  B.J. Edwards              =  +1.45      278  |   +1.38  459 |   +0.07 1561 |   +8.91  802 |  Oklahoma
 718  Tristian Ford             =  +1.45      284  |   +1.94  209 |   -0.49 2235 |   +7.55  896 |  Dayton
 719  Trey McKenney             =  +1.45      367  |   +2.21  145 |   -0.76 2494 |   +5.10 1112 |  Michigan
 720  Jachai Cantave            =  +1.44       78  |   -0.11 1789 |   +1.55  253 |  +10.27  701 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Michael Marcus Jr.        =  +1.44       85  |   +1.01  694 |   +0.43 1130 |  +23.05  111 |  George Mason
 722  Avantae Parker            =  +1.44      281  |   +0.63 1008 |   +0.81  736 |   -1.22 1692 |  Queens (NC)
 723  Boden Kapke               =  +1.43      195  |   +1.35  476 |   +0.08 1550 |  +15.95  353 |  Nebraska
 724  Frankquon Sherman         =  +1.42      181  |   +0.49 1142 |   +0.93  628 |  +14.82  409 |  High Point
 725  Jermaine Washington       =  +1.42      259  |   +0.69  951 |   +0.73  806 |   -2.35 1821 |  New Mexico St.
 726  Jaden Matingou            =  +1.42      157  |   +0.22 1426 |   +1.19  454 |   +6.35  990 |  Hawaii
 727  LJ Smith                  =  +1.41      159  |   +1.27  521 |   +0.15 1470 |  +12.95  511 |  Ohio St.
 728  Darren Buchanan Jr.       =  +1.41      232  |   +0.82  842 |   +0.59  959 |   +9.13  778 |  Rutgers
 729  Joson Sanon               =  +1.41      187  |   +1.35  479 |   +0.06 1571 |  +15.15  395 |  West Virginia
 730  Quan Lax                  =  +1.41      142  |   +1.42  436 |   -0.01 1651 |   -1.80 1765 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Arness Lawson             =  +1.40      178  |   +0.98  712 |   +0.42 1139 |  +10.41  695 |  Duquesne
 732  Roor Akhuar               =  +1.40      199  |   +0.33 1316 |   +1.07  530 |  +11.27  631 |  Fordham
 733  DaKari Spear              =  +1.40      127  |   -1.40 2953 |   +2.80   25 |  +23.66  100 |  Texas Tech
 734  Ernas Valauskas           =  +1.40      100  |   +0.63 1000 |   +0.77  778 |  +11.57  618 |  Dartmouth
 735  Victor Payne              =  +1.40      141  |   +0.87  797 |   +0.53 1025 |   +5.30 1097 |  Central Conn. St.
 736  Darrel Yepdo              =  +1.40      163  |   +1.04  666 |   +0.36 1215 |   +4.11 1211 |  Vermont
 737  Uzziah Buntyn             =  +1.40      170  |   +1.66  323 |   -0.26 1957 |   +7.48  905 |  NIU
 738  Halvine Dzellat           =  +1.40      257  |   +0.10 1568 |   +1.30  387 |  +12.60  543 |  Seattle U
 739  Nils Cooper               =  +1.39      242  |   +0.37 1260 |   +1.02  567 |   +5.72 1057 |  UC Irvine
 740  Kavien Jones              =  +1.39      138  |   +0.40 1233 |   +0.99  588 |   +6.09 1028 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Tate Sage                 =  +1.39      196  |   +0.84  826 |   +0.55 1005 |  +13.13  499 |  Iowa
 742  Martin Kheil              =  +1.39      153  |   -0.40 2126 |   +1.78  162 |   +7.75  881 |  Iona
 743  Jonovan Wilkinson         =  +1.38      181  |   +1.09  629 |   +0.30 1290 |   +7.18  925 |  St. Thomas (MN)
 744  Elijah Jones              =  +1.38      196  |   +0.33 1314 |   +1.05  546 |  +15.51  377 |  George Mason
 745  Amael L'Etang             =  +1.38      252  |   +0.80  854 |   +0.58  973 |   +7.74  882 |  Dayton
 746  Kobi Williams             =  +1.38      197  |   +0.93  758 |   +0.45 1103 |   +9.13  781 |  Tulsa
 747  Devin Royal               =  +1.38      315  |   +0.49 1144 |   +0.89  668 |   +8.74  811 |  Villanova
 748  Khoi Thurmon              =  +1.38      137  |   +0.08 1591 |   +1.30  385 |  +10.25  703 |  Old Dominion
 749  Taylor Bol Bowen          =  +1.38      122  |   +0.99  703 |   +0.38 1188 |  +12.57  546 |  Oregon
 750  Kam Craft                 =  +1.38      327  |   +1.43  431 |   -0.05 1705 |   +8.29  837 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Malik Reneau              =  +1.38      190  |   +1.20  563 |   +0.18 1431 |  +18.53  241 |  Miami (FL)
 752  Kachi Nzeh                =  +1.38      252  |   +0.36 1268 |   +1.01  571 |   +6.51  974 |  Delaware
 753  Pietro Iannuzzi           =  +1.38       77  |   +0.31 1340 |   +1.07  538 |  +12.49  551 |  CSU Bakersfield
 754  Salim London              =  +1.38      319  |   +0.75  893 |   +0.63  917 |   +4.43 1179 |  UAB
 755  Willie Piggott Jr         =  +1.37       79  |   +0.56 1078 |   +0.81  731 |   +7.17  926 |  Troy
 756  EJ Horton                 =  +1.37      103  |   -1.07 2726 |   +2.44   47 |  +14.37  431 |  North Texas
 757  Alex Wilkins              =  +1.37      247  |   +1.37  465 |   +0.00 1633 |   +6.80  954 |  Kentucky
 758  Ben Bradford              =  +1.37      261  |   +0.67  966 |   +0.70  841 |   +4.73 1150 |  Col. of Charleston
 759  Drew Cooper               =  +1.37      131  |   +0.86  811 |   +0.50 1049 |   -2.40 1827 |  Southeast Mo. St.
 760  David Tubek               =  +1.37      223  |   +0.52 1110 |   +0.84  707 |   -1.63 1743 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Christian Reeves          =  +1.37      103  |   +1.56  364 |   -0.19 1892 |  +18.00  267 |  Kansas
 762  Jaxon Johnson             =  +1.37      135  |   +0.75  896 |   +0.62  927 |   +8.23  842 |  Utah
 763  Braeden Shrewsberry       =  +1.36      338  |   +2.04  187 |   -0.67 2410 |  +10.57  678 |  Notre Dame
 764  Kaleb Banks               =  +1.36      136  |   -0.06 1725 |   +1.42  321 |  +10.32  698 |  Tulsa
 765  Rob Dockery               =  +1.36      216  |   +0.20 1451 |   +1.16  476 |   +6.13 1021 |  La Salle
 766  Nathan De Sousa           =  +1.36      146  |   +1.83  248 |   -0.47 2205 |  +11.06  645 |  Gonzaga
 767  Donovan Criss             =  +1.36      145  |   +0.35 1285 |   +1.01  575 |  +13.80  464 |  UTEP
 768  Michael Phillips II       =  +1.36      123  |   +0.68  954 |   +0.67  869 |  +22.58  126 |  Marquette
 769  Austin Parks              =  +1.36      226  |   +0.36 1275 |   +1.00  584 |   +4.45 1176 |  Toledo
 770  Arne Osojnik              =  +1.36      105  |   -0.28 2001 |   +1.64  217 |   +1.93 1401 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Bruno Alocen              =  +1.36      141  |   +0.21 1438 |   +1.14  490 |   +5.83 1044 |  Valparaiso
 772  Corneilous Williams       =  +1.35      183  |   +2.18  151 |   -0.82 2547 |   +5.33 1094 |  Memphis
 773  Riccardo Greppi           =  +1.35      153  |   -0.23 1946 |   +1.58  239 |   +1.02 1473 |  Sam Houston
 774  Tunde Vahlberg Fasasi     =  +1.35      220  |   +0.68  960 |   +0.67  868 |  +11.93  588 |  New Mexico
 775  Tanner Davis              =  +1.35       93  |   +1.08  634 |   +0.27 1324 |  +12.96  509 |  Utah Valley
 776  Cooper Campbell           =  +1.35      250  |   +1.41  440 |   -0.06 1719 |   +3.97 1218 |  Liberty
 777  Braeden Carrington        =  +1.35      282  |   +0.91  773 |   +0.45 1112 |   +6.09 1029 |  Wisconsin
 778  Kennard Davis Jr.         =  +1.35      275  |   +0.43 1199 |   +0.92  638 |  +14.58  426 |  Missouri
 779  Troy Plumtree             =  +1.35      117  |   +2.09  174 |   -0.74 2475 |   +0.43 1537 |  Cal Poly
 780  Brad Longcor III          =  +1.34      281  |   +1.51  394 |   -0.17 1857 |   +8.17  848 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Malachi Moreno            =  +1.34      251  |   +2.40  106 |   -1.06 2745 |   +7.00  937 |  Kentucky
 782  Kolton Mitchell           =  +1.34      228  |   +1.53  381 |   -0.19 1887 |   +7.00  935 |  Ohio
 783  Mason Klabo               =  +1.34      221  |   +1.74  294 |   -0.40 2119 |   +5.60 1070 |  Illinois St.
 784  Trey Pearson              =  +1.33      107  |   -0.07 1743 |   +1.40  330 |  +20.36  186 |  High Point
 785  Ryan Jackson, Jr.         =  +1.33      109  |   +0.94  753 |   +0.40 1172 |  +12.72  530 |  UTEP
 786  Jacob Bannarbie           =  +1.33      224  |   +0.44 1187 |   +0.89  667 |   +8.75  810 |  Providence
 787  Jimmie Williams           =  +1.33      198  |   +0.89  786 |   +0.44 1116 |   +9.99  721 |  Ohio St.
 788  Rene D'Amelio             =  +1.33      163  |   +0.27 1386 |   +1.06  543 |   +4.03 1215 |  California Baptist
 789  Christian Martin          =  +1.33       97  |   +0.51 1128 |   +0.82  729 |   +8.31  835 |  Massachusetts
 790  Elijah Price              =  +1.32      272  |   +1.01  696 |   +0.32 1267 |   +9.98  722 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Will Shaver               =  +1.32      193  |   +0.70  933 |   +0.62  924 |   +2.78 1326 |  Samford
 792  Jonah Butler              =  +1.32       95  |   +0.36 1281 |   +0.96  605 |  +15.24  389 |  Stony Brook
 793  Josh Irving               =  +1.30      141  |   -0.08 1752 |   +1.38  343 |  +18.65  235 |  Texas A&M
 794  Caden Powell              =  +1.30      190  |   +0.64  989 |   +0.66  880 |  +13.07  502 |  Baylor
 795  Reid Cason                =  +1.30      132  |   +0.57 1070 |   +0.72  819 |  +11.85  601 |  UTEP
 796  Gabriel Landeira          =  +1.30      134  |   +0.96  732 |   +0.34 1246 |  +15.56  374 |  Georgetown
 797  Qayden Samuels            =  +1.29      203  |   +1.32  501 |   -0.02 1668 |   +5.48 1081 |  Alabama
 798  Andrew Alekseyenko        =  +1.29      234  |   +0.09 1572 |   +1.20  449 |   +1.22 1456 |  Colgate
 799  Rolyns Aligbe             =  +1.29      165  |   -0.23 1948 |   +1.52  266 |  +15.06  404 |  Xavier
 800  Dallas Washington         =  +1.29      117  |   -0.17 1865 |   +1.46  297 |   +4.36 1186 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  AJ Bates                  =  +1.29      114  |   +0.17 1478 |   +1.12  498 |  +21.77  148 |  Utah St.
 802  Parker Robinson           =  +1.29      115  |   +1.13  609 |   +0.16 1456 |  +21.07  162 |  Oklahoma St.
 803  Beau Billingsley          =  +1.29      121  |   -0.32 2046 |   +1.61  227 |   +4.32 1192 |  A&M-Corpus Christi
 804  JRob Croy                 =  +1.28      185  |   +1.66  322 |   -0.38 2097 |  +17.17  307 |  Arizona St.
 805  Aaron McBride             =  +1.28      251  |   +0.32 1321 |   +0.95  608 |   +6.17 1015 |  LMU (CA)
 806  Chaz Watson               =  +1.28      223  |   +1.21  557 |   +0.07 1564 |   +7.93  864 |  Arkansas St.
 807  Jevon Porter              =  +1.27      313  |   +1.44  424 |   -0.17 1862 |   +4.78 1142 |  LMU (CA)
 808  Lachlan Crate             =  +1.27      214  |   -0.14 1824 |   +1.41  329 |  +18.52  243 |  Murray St.
 809  Logan Imes                =  +1.27      227  |   +0.32 1323 |   +0.95  615 |   +9.92  725 |  Notre Dame
 810  Justin Kirby              =  +1.27      205  |   +0.39 1241 |   +0.88  672 |  +10.29  700 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Justin Begg               =  +1.27      202  |   +0.86  809 |   +0.40 1167 |   -1.30 1707 |  Sam Houston
 812  Evan Chatman              =  +1.26      170  |   -0.82 2526 |   +2.08   90 |  +14.60  425 |  Baylor
 813  Joaquim Boumtje Boumtje   =  +1.26      231  |   +0.20 1456 |   +1.07  540 |  +11.92  592 |  Duke
 814  Caleb Foster              =  +1.26      210  |   +0.53 1103 |   +0.73  808 |  +11.56  619 |  Duke
 815  Mark Morano               =  +1.26      163  |   +0.48 1152 |   +0.78  760 |  +15.60  371 |  Syracuse
 816  Kayde Dotson              =  +1.26      120  |   +0.23 1419 |   +1.03  561 |   +3.19 1297 |  UC San Diego
 817  Armandas Bancevicius      =  +1.26      120  |   +0.18 1473 |   +1.08  524 |   +9.01  791 |  UT Martin
 818  Ven-Allen Lubin           =  +1.26      310  |   +0.71  929 |   +0.55  998 |  +14.05  448 |  NC State
 819  Samis Calderon            =  +1.26      242  |   +0.00 1658 |   +1.25  412 |   +9.61  743 |  Butler
 820  Shane Kirker              =  +1.26      204  |   +1.22  548 |   +0.04 1605 |   -3.86 1968 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Ilia Ermakov              =  +1.25      272  |   +1.06  651 |   +0.20 1407 |  +10.53  684 |  St. Bonaventure
 822  Deron Rippey Jr.          =  +1.25      109  |   -0.18 1879 |   +1.43  311 |  +17.28  301 |  Duke
 823  Dylan Ducommun            =  +1.25      204  |   +0.63 1004 |   +0.62  921 |   -2.39 1825 |  Buffalo
 824  Brayden O'Connor          =  +1.25      290  |   -0.49 2239 |   +1.74  177 |  +13.48  477 |  George Mason
 825  Todd Brogna               =  +1.25      252  |   -0.14 1828 |   +1.39  337 |   -0.97 1661 |  Merrimack
 826  Marqus Marion             =  +1.25      207  |   +0.34 1295 |   +0.91  642 |   +3.19 1296 |  ETSU
 827  Vaughn Weems              =  +1.24      254  |   +0.96  723 |   +0.28 1313 |  +10.07  714 |  Nevada
 828  Myles Rigsby              =  +1.24      229  |   -0.21 1923 |   +1.45  300 |   +8.21  844 |  Tulsa
 829  Jayden Tyler              =  +1.24      120  |   +0.21 1444 |   +1.04  557 |   +4.32 1194 |  Youngstown St.
 830  Joah Chappelle            =  +1.24      163  |   +0.52 1117 |   +0.72  823 |   +4.73 1149 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Mouhamed Sylla            =  +1.24      180  |   +0.68  962 |   +0.56  991 |  +13.33  484 |  West Virginia
 832  Jerrell Colbert           =  +1.23      118  |   +0.38 1251 |   +0.85  699 |  +12.25  569 |  McNeese
 833  Anthony Brown Jr          =  +1.23      160  |   +0.05 1616 |   +1.19  458 |  +19.52  212 |  Vanderbilt
 834  Sir Issac Herron          =  +1.23      101  |   +0.50 1129 |   +0.73  814 |   +5.69 1063 |  Temple
 835  Paulius Murauskas         =  +1.23      354  |   +0.98  711 |   +0.25 1352 |  +12.42  555 |  Arizona St.
 836  Lase Olalere              =  +1.22      234  |   +0.11 1549 |   +1.11  507 |   +2.55 1339 |  Charleston So.
 837  Shane Cherry              =  +1.22      208  |   +0.89  782 |   +0.33 1259 |   -1.29 1705 |  Mercer
 838  Drae Vasser               =  +1.22       80  |   +0.52 1107 |   +0.69  845 |   +3.96 1219 |  Eastern Ky.
 839  Fynn Lastring             =  +1.21      137  |   +0.70  934 |   +0.51 1037 |   +9.27  767 |  New Mexico
 840  Damarien Yates            =  +1.21      116  |   -0.05 1713 |   +1.26  405 |   -1.05 1672 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Noah Barnett              =  +1.21      278  |   +2.24  135 |   -1.02 2714 |   +0.21 1554 |  Vermont
 842  Will Garlock              =  +1.21      154  |   +0.58 1059 |   +0.63  915 |   +6.79  958 |  Wisconsin
 843  Jayden Riley              =  +1.21      104  |   +0.27 1381 |   +0.94  619 |   +3.47 1271 |  SIUE
 844  Ted Neal                  =  +1.21      153  |   +0.13 1523 |   +1.07  529 |   +4.23 1202 |  App State
 845  Brandon Fussell           =  +1.20      112  |   +1.30  511 |   -0.09 1768 |   +5.59 1072 |  Samford
 846  Tyler Doyle               =  +1.20      328  |   +1.03  675 |   +0.18 1436 |   -4.40 2019 |  Bellarmine
 847  TJ Drain                  =  +1.20      110  |   +1.02  677 |   +0.18 1430 |   +7.91  868 |  Liberty
 848  Kayvaun Mulready          =  +1.20      321  |   +2.16  158 |   -0.95 2665 |  +12.07  580 |  Georgetown
 849  Seven Spurlock            =  +1.20      117  |   +1.35  477 |   -0.15 1833 |   +5.50 1078 |  Oregon
 850  Maxim Klitschko           =  +1.20      143  |   +0.65  985 |   +0.55  999 |   +7.60  891 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Kyran Tilley              =  +1.20      260  |   +0.02 1640 |   +1.18  467 |   +5.38 1088 |  Louisiana Tech
 852  Timothy Bollin            =  +1.20      255  |   -0.02 1691 |   +1.22  430 |   +2.37 1359 |  Brown
 853  Torian Lee                =  +1.20      111  |   +0.30 1358 |   +0.90  649 |   +9.42  763 |  UC Irvine
 854  Jameel Brown              =  +1.20      167  |   -0.29 2007 |   +1.48  283 |   +8.64  821 |  Delaware
 855  London Praytor            =  +1.20      122  |   +0.27 1378 |   +0.93  627 |   +1.98 1395 |  Montana St.
 856  Jordan Smith Jr           =  +1.19      275  |   +1.86  236 |   -0.67 2407 |   +9.46  757 |  Arkansas
 857  Anthony Nimani            =  +1.19      246  |   +0.41 1226 |   +0.78  764 |   +5.59 1071 |  Cornell
 858  Adrian Wooley             =  +1.19      289  |   +1.52  388 |   -0.33 2045 |   +6.29  996 |  Louisville
 859  Kendyl Sanders            =  +1.18       97  |   +1.17  583 |   +0.02 1624 |  +15.86  356 |  Mississippi St.
 860  Malik Mack                =  +1.18      340  |   +0.69  946 |   +0.49 1062 |   +6.44  983 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Bubu Benjamin             =  +1.18      225  |   +0.32 1327 |   +0.86  686 |   +8.01  857 |  Old Dominion
 862  Tanner Toolson            =  +1.17      270  |   +2.01  198 |   -0.84 2562 |  +12.57  545 |  TCU
 863  Josiah Sanders            =  +1.17      254  |   +0.28 1366 |   +0.89  664 |   +6.38  986 |  Colorado
 864  Desmond Kent Jr.          =  +1.17      148  |   +0.91  768 |   +0.26 1342 |   +0.45 1532 |  A&M-Corpus Christi
 865  Kruz McClure              =  +1.17      221  |   -0.82 2527 |   +1.99  113 |  +13.95  455 |  DePaul
 866  Jack Janicki              =  +1.17      104  |   +0.70  939 |   +0.47 1083 |  +13.49  476 |  Wisconsin
 867  Bangot Dak                =  +1.17      148  |   +0.44 1188 |   +0.72  816 |  +20.24  188 |  Vanderbilt
 868  Caleb Embeya              =  +1.16      176  |   +1.08  637 |   +0.08 1541 |   +8.06  855 |  Towson
 869  Vincent Neugebauer        =  +1.16      219  |   -0.17 1861 |   +1.33  369 |   +3.65 1244 |  Belmont
 870  Hayden Tibbits            =  +1.16      375  |   +1.46  411 |   -0.30 2011 |   +3.81 1234 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Devin Williams            =  +1.16      181  |   +0.69  947 |   +0.47 1086 |  +11.27  630 |  Seton Hall
 872  Jalen Pitre               =  +1.16      123  |   +0.88  791 |   +0.27 1318 |   -0.77 1649 |  Buffalo
 873  Miles Rubin               =  +1.16      240  |   +0.63 1007 |   +0.53 1021 |   +7.50  902 |  Tennessee
 874  Roman Domon               =  +1.15      378  |   +0.42 1208 |   +0.73  805 |  +16.36  340 |  Murray St.
 875  Brian Harris              =  +1.15       97  |   +0.47 1159 |   +0.69  849 |   +4.50 1173 |  South Carolina St.
 876  Damon Howard Jr           =  +1.15       89  |   -0.34 2063 |   +1.49  279 |  +11.97  586 |  Tennessee St.
 877  Jeremiah Jackson          =  +1.15      294  |   +1.39  455 |   -0.24 1940 |   +6.17 1013 |  Southern Ill.
 878  Arrinten Page             =  +1.15      194  |   +0.30 1355 |   +0.85  702 |   +7.90  869 |  Providence
 879  Riley Kugel               =  +1.15      228  |   +1.55  370 |   -0.40 2120 |   +8.68  817 |  UCF
 880  Zach Halligan             =  +1.15      148  |   -0.17 1862 |   +1.31  379 |  +10.58  677 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Aden Holloway             =  +1.14      241  |   +1.03  672 |   +0.12 1508 |   +2.51 1343 |  Alabama
 882  RaSheed Jones             =  +1.14      160  |   +0.55 1087 |   +0.59  956 |   +9.66  740 |  Rutgers
 883  Beckett Currie            =  +1.14      313  |   +0.82  841 |   +0.32 1268 |   +0.18 1556 |  Lafayette
 884  Xabi Lopez                =  +1.14       80  |   +1.43  432 |   -0.29 1993 |   +7.31  917 |  Abilene Christian
 885  Isaac Hawkins             =  +1.14      161  |   +1.25  533 |   -0.11 1799 |   +4.51 1171 |  Utah Valley
 886  Trent Mosquera            =  +1.14      251  |   +0.50 1132 |   +0.63  904 |   +8.17  849 |  Tennessee Tech
 887  Teagan Moore              =  +1.13      248  |   +0.19 1465 |   +0.95  616 |   +0.66 1508 |  Western Ky.
 888  Luke Laczkowski           =  +1.13       87  |   +0.31 1341 |   +0.83  722 |  +15.66  365 |  Saint Louis
 889  Landon Vanderwarker       =  +1.13      140  |   -0.66 2394 |   +1.79  160 |   +5.45 1082 |  Kent St.
 890  Augustinas Kiudulas       =  +1.13      196  |   -0.62 2363 |   +1.75  175 |   +7.37  912 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Samson Aletan             =  +1.13       86  |   -0.25 1965 |   +1.38  347 |  +13.58  472 |  Providence
 892  Owen Freeman              =  +1.13      126  |   +2.03  192 |   -0.90 2610 |  +12.51  550 |  Auburn
 893  Kevin Patton Jr.          =  +1.13      200  |   +1.15  593 |   -0.03 1676 |   -5.07 2076 |  Bethune-Cookman
 894  Tamiel Green              =  +1.12      149  |   +0.88  794 |   +0.24 1357 |   -0.47 1617 |  Northern Ariz.
 895  Sader Servilus            =  +1.12       92  |   +0.33 1309 |   +0.78  759 |   +6.46  980 |  Valparaiso
 896  Nick Townsend             =  +1.12      351  |   +0.61 1024 |   +0.51 1048 |   +7.35  913 |  Stanford
 897  Javan Simmons             =  +1.11      240  |   +0.99  707 |   +0.13 1495 |   +5.35 1091 |  Ohio
 898  Obinna Ekezie Jr.         =  +1.11      141  |   +0.48 1150 |   +0.63  908 |   +9.54  752 |  Louisville
 899  Kenyon Giles              =  +1.11      293  |   +1.41  444 |   -0.29 2001 |  +10.50  687 |  Wichita St.
 900  Jaylen Benard             =  +1.11      290  |   +0.75  890 |   +0.36 1219 |   +1.49 1438 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Darnell Lloyd IV          =  +1.11      153  |   -0.86 2552 |   +1.97  115 |   +5.63 1067 |  Boston U.
 902  Peyton Marshall           =  +1.11      109  |   +0.95  741 |   +0.16 1453 |  +13.17  495 |  Charlotte
 903  Zach Clemence             =  +1.11      208  |   +1.21  555 |   -0.10 1779 |  +13.26  489 |  Texas A&M
 904  Cam Miles                 =  +1.11      302  |   +1.37  463 |   -0.26 1965 |   +2.39 1356 |  UNLV
 905  Khaafiq Myers             =  +1.11      299  |   +0.52 1112 |   +0.59  963 |   +5.86 1042 |  Saint Joseph's
 906  Austin Swartz             =  +1.10      278  |   +0.34 1293 |   +0.76  783 |   +5.44 1083 |  Creighton
 907  Panagiotis Pagonis        =  +1.10      192  |   +0.70  937 |   +0.40 1168 |   +1.54 1435 |  Drexel
 908  Keoni Sacco               =  +1.10       85  |   +1.28  514 |   -0.18 1878 |  +13.28  487 |  Saint Joseph's
 909  Rashaud Marshall          =  +1.10      187  |   -0.20 1908 |   +1.30  386 |   +0.22 1553 |  Austin Peay
 910  LeJuan Watts              =  +1.09      286  |   +0.92  764 |   +0.18 1433 |   +6.13 1023 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Luke Winkel               =  +1.09      242  |   +0.96  733 |   +0.14 1479 |   +2.31 1367 |  North Dakota
 912  Kaden Johnson             =  +1.09      168  |   +0.19 1460 |   +0.90  654 |   +3.57 1256 |  Eastern Mich.
 913  Taj Au-Duke               =  +1.09      299  |   +0.30 1346 |   +0.79  753 |  +10.00  720 |  St. Bonaventure
 914  Morris Ugusuk             =  +1.09      204  |   +1.22  549 |   -0.13 1813 |   +7.58  892 |  Stony Brook
 915  Damien Mayo Jr.           =  +1.08      272  |   +1.18  573 |   -0.09 1772 |   +6.84  951 |  Southern Ill.
 916  Keelan Steele             =  +1.08      108  |   +0.64  998 |   +0.45 1111 |   +4.15 1209 |  Mercer
 917  Davian Williams           =  +1.08      193  |   +0.08 1581 |   +1.00  585 |  -10.82 2579 |  Prairie View
 918  Noah Meeusen              =  +1.08      239  |   +0.94  751 |   +0.14 1471 |  +12.40  557 |  DePaul
 919  Isaiah Lewis              =  +1.08      132  |   -0.07 1739 |   +1.14  487 |   +1.83 1411 |  A&M-Corpus Christi
 920  Boubacar Djigo            =  +1.08      112  |   +0.32 1331 |   +0.76  782 |  +11.07  642 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Vincent Delano            =  +1.08      190  |   +0.73  907 |   +0.35 1230 |   -3.98 1977 |  Northern Colo.
 922  Colin White               =  +1.07      107  |   +0.27 1382 |   +0.81  737 |  +10.77  661 |  Akron
 923  Dylan Williamson          =  +1.07      259  |   +0.39 1238 |   +0.68  859 |  +14.07  443 |  Rhode Island
 924  Acen Jimenez              =  +1.07      118  |   +0.90  777 |   +0.17 1444 |   +6.15 1017 |  Dartmouth
 925  Parker Jones              =  +1.07      258  |   +1.61  345 |   -0.54 2280 |   -0.33 1605 |  Colgate
 926  Tama Isaac                =  +1.07      242  |   +0.34 1291 |   +0.72  820 |   +4.44 1178 |  UC Irvine
 927  Eric Michaels             =  +1.07      215  |   +0.24 1406 |   +0.82  725 |   +0.44 1534 |  American
 928  Emmanuel Okorafor         =  +1.07      113  |   +0.85  815 |   +0.21 1387 |  +10.43  693 |  Wichita St.
 929  Brock Mendoza             =  +1.07      152  |   +0.95  742 |   +0.12 1506 |   -0.99 1666 |  Central Mich.
 930  Gicarri Harris            =  +1.06      235  |   +1.31  505 |   -0.25 1951 |   +6.80  955 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Hunter Harding            =  +1.06      128  |   +1.41  445 |   -0.34 2054 |   +0.36 1546 |  Elon
 932  Caleb Steger              =  +1.06       87  |   +0.79  862 |   +0.28 1315 |  +17.13  309 |  Texas St.
 933  Ryan Beasley              =  +1.06      334  |   +0.75  898 |   +0.32 1271 |   +5.89 1039 |  Washington
 934  Jaden Daughtry            =  +1.06      180  |   +0.72  916 |   +0.34 1236 |   +7.95  863 |  Stony Brook
 935  Nick Allen                =  +1.06       98  |   +0.63 1002 |   +0.43 1136 |   +9.02  787 |  Illinois St.
 936  Hayden Jones              =  +1.06      107  |   +0.50 1138 |   +0.56  986 |   +5.70 1061 |  Wisconsin
 937  Dax Hall                  =  +1.06      153  |   +1.78  275 |   -0.72 2453 |  +13.58  473 |  New Mexico
 938  Jaylen Alexander          =  +1.05      217  |   -1.18 2810 |   +2.23   67 |   +0.39 1543 |  Kansas St.
 939  Cavin Holden              =  +1.05      265  |   +1.20  559 |   -0.15 1839 |   -1.92 1771 |  Montana St.
 940  Trevon Carter-Givens      =  +1.05       92  |   -0.36 2088 |   +1.41  327 |  +13.95  456 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Kaden House               =  +1.05      231  |   +1.06  647 |   -0.01 1652 |   +4.54 1166 |  Maryland
 942  Bryce Slay                =  +1.05      321  |   +0.61 1025 |   +0.44 1120 |   +6.46  981 |  Marshall
 943  Spencer Mahoney           =  +1.05      113  |   +0.31 1335 |   +0.74  798 |   +1.40 1445 |  Denver
 944  Rob Lee Jr.               =  +1.05      196  |   +0.68  953 |   +0.36 1210 |   +6.10 1027 |  Western Mich.
 945  Jerrin Samuel             =  +1.05      113  |   +0.20 1450 |   +0.84  706 |  +10.63  671 |  Furman
 946  Gavin Ripp                =  +1.04      254  |   +0.64  991 |   +0.40 1170 |   +4.83 1137 |  Pacific
 947  Petar Majstorovic         =  +1.04      268  |   +0.95  739 |   +0.09 1531 |   +4.77 1145 |  Pepperdine
 948  Louie Semona              =  +1.04      131  |   +0.78  869 |   +0.26 1335 |   +7.69  885 |  Illinois St.
 949  Roddie Anderson III       =  +1.04      243  |   +0.25 1396 |   +0.79  751 |  +11.18  636 |  Seton Hall
 950  Dylan Darling             =  +1.04      323  |   -0.75 2470 |   +1.79  159 |  +10.03  719 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jayson Petty              =  +1.04      233  |   +0.28 1371 |   +0.76  780 |   -2.24 1808 |  Central Mich.
 952  Jalen Vazquez             =  +1.04      228  |   +0.95  743 |   +0.09 1530 |   +3.91 1227 |  Lehigh
 953  Sage Mateo                =  +1.04       82  |   +0.71  923 |   +0.33 1257 |   +9.71  737 |  Cornell
 954  Jaylen Harrell            =  +1.04      282  |   +2.07  181 |   -1.03 2721 |   -1.10 1675 |  Washington St.
 955  Alonzo Dodd               =  +1.04      266  |   +1.13  606 |   -0.09 1773 |   -5.14 2084 |  East Texas A&M
 956  Chansey Willis Jr.        =  +1.04      253  |   +0.71  924 |   +0.33 1260 |   +1.44 1439 |  Kent St.
 957  Reid Ducharme             =  +1.03      304  |   +1.50  398 |   -0.47 2208 |   +4.74 1148 |  Siena
 958  Amarion Dickerson         =  +1.03      229  |   +1.26  527 |   -0.23 1930 |   +7.84  875 |  Grand Canyon
 959  Luka Savanovic            =  +1.03       97  |   +0.60 1043 |   +0.43 1126 |   +4.55 1164 |  Campbell
 960  Trevor Mullin             =  +1.03      314  |   +1.13  607 |   -0.10 1778 |   -2.72 1859 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Dellquan Warren           =  +1.03      208  |   +1.26  523 |   -0.23 1936 |   +8.15  850 |  McNeese
 962  Camden Heide              =  +1.03      227  |   +1.02  683 |   +0.01 1630 |  +10.25  702 |  South Carolina
 963  Justin Román              =  +1.03      182  |   -0.05 1710 |   +1.08  525 |   +5.87 1040 |  FIU
 964  Zoom Diallo               =  +1.03      251  |   +0.40 1230 |   +0.63  918 |   +6.72  964 |  Kentucky
 965  Preston Fowler            =  +1.02      300  |   +1.78  276 |   -0.75 2483 |   +6.36  987 |  James Madison
 966  Kanaan Carlyle            =  +1.02      304  |   +0.95  745 |   +0.08 1552 |   +4.29 1196 |  Fla. Atlantic
 967  Kamden McGilveary         =  +1.02      141  |   +1.17  577 |   -0.15 1836 |   -2.10 1792 |  Ball St.
 968  Gasper Kocevar            =  +1.02       91  |   +0.16 1496 |   +0.86  694 |   +9.24  768 |  Howard
 969  Blake Buchanan            =  +1.01      191  |   -0.52 2263 |   +1.54  259 |  +13.97  451 |  Iowa St.
 970  Jasai Miles               =  +1.01      311  |   +0.59 1047 |   +0.42 1148 |   +4.08 1212 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Foday Sheriff             =  +1.01      189  |   +1.63  338 |   -0.62 2372 |   -5.05 2072 |  Chicago St.
 972  Conrad Luczynski          =  +1.00      131  |   +0.64  996 |   +0.37 1205 |   -2.26 1811 |  Central Mich.
 973  Billy White III           =  +1.00      204  |   +1.71  301 |   -0.70 2436 |  +11.91  593 |  SMU
 974  Korbin Dixon              =  +0.99       75  |   -0.28 1994 |   +1.27  396 |   +6.43  985 |  Elon
 975  Gregory Dunson Jr         =  +0.99      143  |   +0.86  808 |   +0.13 1489 |   +5.63 1066 |  Colorado St.
 976  Connor Dubsky             =  +0.99      219  |   +2.07  183 |   -1.07 2756 |   -1.79 1763 |  UNC Asheville
 977  Macon Emory               =  +0.99      162  |   +0.52 1106 |   +0.47 1091 |   +9.64  742 |  Tulsa
 978  Elijah Moore              =  +0.99      232  |   +1.08  635 |   -0.09 1764 |   +6.77  960 |  McNeese
 979  Montana Wheeler           =  +0.99      155  |   +1.07  643 |   -0.08 1756 |   +3.91 1225 |  Kansas St.
 980  Elton James               =  +0.98      131  |   +1.06  650 |   -0.07 1748 |   +3.60 1250 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Walter Campbell           =  +0.98       90  |   +0.17 1477 |   +0.81  732 |   -0.90 1656 |  LSU New Orleans
 982  Matthieu Biembongo        =  +0.98      112  |   -0.93 2608 |   +1.91  131 |   -0.22 1596 |  Western Ill.
 983  Noah Cleveland            =  +0.98      197  |   -0.30 2025 |   +1.28  392 |   +4.32 1193 |  Illinois St.
 984  Jalen Wilson              =  +0.98      159  |   -0.45 2190 |   +1.43  314 |   -3.20 1907 |  UNI
 985  Gabe Weis                 =  +0.97      120  |   +0.85  821 |   +0.13 1496 |   +3.43 1274 |  Western Ky.
 986  Max Pikaar                =  +0.97      272  |   +0.67  973 |   +0.31 1279 |   +6.13 1022 |  Southern Ill.
 987  Jemai Lake                =  +0.97      151  |   +0.97  719 |   +0.00 1634 |  +17.49  292 |  Oregon St.
 988  Nino Carter-Smith         =  +0.97       89  |   +0.89  783 |   +0.08 1542 |   +7.52  897 |  NIU
 989  Izan Almansa              =  +0.97      193  |   +0.00 1659 |   +0.97  598 |   +7.52  898 |  Gonzaga
 990  Diego Trejo-Delgado       =  +0.97      129  |   +0.56 1084 |   +0.41 1160 |   +2.11 1386 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Isaiah Johnson-Arigu      =  +0.96      261  |   +1.88  230 |   -0.92 2626 |   -4.14 1994 |  UNI
 992  Seydina N'Diaye           =  +0.96      171  |   +0.10 1564 |   +0.86  687 |   +5.74 1055 |  FIU
 993  Isaiah Williams           =  +0.96      133  |   +0.34 1306 |   +0.63  916 |  +10.14  708 |  Wright St.
 994  Marqui Worthy             =  +0.96      264  |   +1.52  387 |   -0.56 2301 |   +7.87  870 |  San Diego
 995  Robert Vaihola            =  +0.96      269  |   +0.31 1337 |   +0.65  888 |   +7.16  929 |  San Jose St.
 996  Aidan McDowell            =  +0.96      252  |   +0.43 1196 |   +0.52 1028 |   -2.09 1791 |  Sam Houston
 997  Tyus Parrish-Tillman      =  +0.95      210  |   +0.13 1537 |   +0.83  721 |   -0.76 1646 |  UC Riverside
 998  Jalen Haralson            =  +0.95      181  |   +1.20  560 |   -0.26 1954 |   +5.03 1119 |  Tennessee
 999  Kenyon DeMuynck           =  +0.95      215  |   +0.95  746 |   +0.00 1640 |   -5.73 2131 |  Idaho St.
1000  Ben Oosterbaan            =  +0.94      195  |   -0.23 1947 |   +1.17  473 |   +8.18  846 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Emmanuel Innocenti        =  +0.94      152  |   +0.27 1380 |   +0.68  867 |  +11.09  641 |  Arizona St.
1002  Kris Keinys               =  +0.94      136  |   +0.40 1229 |   +0.54 1008 |   +8.68  818 |  Houston Christian
1003  Diing Maiwen              =  +0.94       95  |   +0.34 1299 |   +0.60  943 |   +2.37 1360 |  FDU
1004  Yonatan Levy              =  +0.94      189  |   +0.65  983 |   +0.29 1304 |   +4.98 1124 |  Chattanooga
1005  Marley Zeller             =  +0.94      119  |   +0.58 1067 |   +0.36 1212 |   +7.47  906 |  Cal St. Fullerton
1006  Trevon Payton             =  +0.94      254  |   -0.72 2449 |   +1.66  206 |   -0.88 1655 |  Bradley
1007  Cedric Taylor III         =  +0.94      351  |   -0.32 2048 |   +1.26  407 |   +1.27 1453 |  Howard
1008  LA Pratt                  =  +0.94      304  |   +1.00  701 |   -0.06 1724 |   +0.67 1505 |  Northwestern
1009  Caden Wilkins             =  +0.93      203  |   +0.91  765 |   +0.02 1622 |   +4.81 1140 |  St. Thomas (MN)
1010  Lazar Milosevic           =  +0.93      176  |   +1.68  310 |   -0.75 2481 |   +1.73 1421 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Cade Phillips             =  +0.93      102  |   -0.28 1992 |   +1.21  440 |  +27.31   45 |  Texas A&M
1012  Isaiah Brown              =  +0.93      113  |   +0.42 1205 |   +0.50 1050 |   +5.29 1098 |  Howard
1013  Derek Rollins             =  +0.93      110  |   +0.60 1040 |   +0.33 1258 |   -1.08 1674 |  Lindenwood
1014  Nigel James Jr.           =  +0.93      273  |   -1.19 2821 |   +2.12   85 |  +15.22  390 |  Marquette
1015  TreVaun Clark             =  +0.92      117  |   +0.28 1368 |   +0.65  892 |   +4.07 1214 |  UT Arlington
1016  Josh Bowman               =  +0.92      101  |   +1.26  530 |   -0.34 2048 |   +8.51  826 |  Chattanooga
1017  Alex Zakheim              =  +0.92      141  |   +1.01  688 |   -0.10 1777 |   +5.77 1052 |  Boston U.
1018  Elijah Parker             =  +0.92      129  |   +0.22 1437 |   +0.70  837 |   +2.79 1324 |  Central Conn. St.
1019  Elijah Duval              =  +0.92      182  |   +1.02  680 |   -0.11 1790 |   +5.78 1051 |  UAB
1020  Milan Momcilovic          =  +0.91      320  |   +1.16  589 |   -0.25 1947 |   +4.84 1134 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Davis Fogle               =  +0.91      301  |   +0.25 1399 |   +0.66  876 |   +7.49  904 |  Gonzaga
1022  Caden Pierce              =  +0.91      255  |   +0.48 1151 |   +0.43 1131 |   +5.37 1089 |  Purdue
1023  Kamari Jones              =  +0.91      111  |   +0.30 1347 |   +0.61  938 |   -3.71 1953 |  LIU
1024  Adam Harakow              =  +0.91      209  |   +0.01 1655 |   +0.90  651 |   +6.13 1020 |  Western Mich.
1025  Brayden Boe               =  +0.91      125  |   +0.75  894 |   +0.16 1457 |  +20.49  180 |  Utah St.
1026  Grant Neal                =  +0.91      160  |   +0.46 1170 |   +0.45 1110 |   -3.18 1904 |  Bellarmine
1027  Tayshawn Comer            =  +0.90      246  |   -0.48 2222 |   +1.38  342 |   +5.24 1100 |  Washington
1028  Sam Wright                =  +0.90      221  |   +1.02  686 |   -0.11 1797 |   +0.43 1536 |  Colgate
1029  Aginaldo Neto             =  +0.90      321  |   +0.85  819 |   +0.05 1584 |   +6.99  938 |  Boise St.
1030  Jackson Rasmussen         =  +0.90       91  |   +0.55 1086 |   +0.35 1229 |  +19.90  200 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Trevon Lewis              =  +0.90       91  |   +0.16 1497 |   +0.74  793 |  -11.35 2620 |  Texas Southern
1032  Cooper Schwieger          =  +0.90      129  |   +0.42 1212 |   +0.48 1071 |  +17.16  308 |  Florida St.
1033  Joshua Dalton             =  +0.90      249  |   +0.53 1098 |   +0.37 1209 |   -2.04 1787 |  Elon
1034  Gavin Doty                =  +0.90      189  |   +0.78  864 |   +0.11 1513 |  +12.24  570 |  Syracuse
1035  Amadou Doumbia            =  +0.89      199  |   -0.09 1766 |   +0.98  593 |   +7.09  932 |  Arkansas St.
1036  Christopher Kirkpatrick   =  +0.89      249  |   +0.95  738 |   -0.06 1721 |   +2.40 1354 |  Princeton
1037  Tyrell Ward               =  +0.89       92  |   +0.84  828 |   +0.05 1589 |  +15.64  367 |  VCU
1038  Aidan Hadaway             =  +0.89      161  |   -0.61 2352 |   +1.50  275 |   -1.24 1695 |  Green Bay
1039  Ali Assran                =  +0.89      113  |   -0.00 1668 |   +0.89  665 |   -3.05 1893 |  Cal Poly
1040  Hank Alvey                =  +0.89      258  |   +0.47 1161 |   +0.42 1144 |   +2.17 1381 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Josh Ward                 =  +0.89      271  |   +0.93  757 |   -0.04 1689 |   +4.51 1172 |  Cal St. Fullerton
1042  Guillaume Grotzinger      =  +0.88      238  |   +0.30 1349 |   +0.58  972 |   +5.22 1103 |  Loyola Chicago
1043  Josh Omojafo              =  +0.88      218  |   +0.78  863 |   +0.09 1528 |   +9.51  754 |  South Fla.
1044  CHRIS.JONES               =  +0.87      143  |   +0.05 1611 |   +0.82  726 |   +8.68  819 |  Georgia St.
1045  Kevin Overton             =  +0.87      183  |   -0.46 2204 |   +1.34  366 |  +10.92  651 |  Auburn
1046  Jurian Dixon              =  +0.87       83  |   +0.76  885 |   +0.11 1514 |  +20.05  192 |  Virginia
1047  William Whorton           =  +0.87      110  |   +1.00  698 |   -0.13 1817 |   +7.04  934 |  Memphis
1048  Braden Frager             =  +0.87      290  |   +1.03  676 |   -0.16 1846 |  +13.88  461 |  Nebraska
1049  Gediminas Alisas          =  +0.87      184  |   +1.80  267 |   -0.93 2642 |   +4.78 1143 |  SFA
1050  Danny Delgardo III        =  +0.87      216  |   -0.20 1899 |   +1.07  541 |   +6.29  997 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Dhani Miller              =  +0.87      223  |   -0.33 2059 |   +1.20  450 |   +1.65 1432 |  Kent St.
1052  Karim Rtail               =  +0.87      158  |   +2.09  173 |   -1.22 2872 |   +2.57 1337 |  Campbell
1053  Moussa Konare             =  +0.87      137  |   -0.22 1938 |   +1.08  523 |   +1.76 1419 |  Western Ky.
1054  Julien Gomez              =  +0.86      168  |   +0.45 1177 |   +0.41 1153 |   +6.25 1005 |  Western Mich.
1055  Conrad Martinez           =  +0.86      141  |   +0.23 1413 |   +0.63  913 |  +14.15  440 |  High Point
1056  Alier Maluk               =  +0.86      161  |   +0.80  859 |   +0.07 1568 |   +8.72  815 |  McNeese
1057  Luke Moore                =  +0.86      193  |   -0.04 1707 |   +0.90  655 |   -4.99 2066 |  Central Ark.
1058  Jacob Dar                 =  +0.86      287  |   +0.38 1249 |   +0.47 1082 |   +3.35 1281 |  Rice
1059  Buddy Hammer Jr.          =  +0.86      133  |   +0.03 1635 |   +0.83  720 |   +9.61  744 |  Akron
1060  Dusan Makitan             =  +0.85      270  |   +1.47  407 |   -0.62 2375 |   +5.15 1111 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Ladji Coulibaly           =  +0.85      115  |   +0.23 1418 |   +0.62  922 |  +12.88  515 |  Seattle U
1062  Amarri Monroe             =  +0.85      185  |   +1.32  495 |   -0.48 2218 |   +9.08  784 |  Syracuse
1063  Brandon Garrison          =  +0.85      198  |   +1.80  263 |   -0.96 2670 |   +5.39 1087 |  Alabama
1064  Ian Inman                 =  +0.84      199  |   +0.68  961 |   +0.17 1450 |   +6.26 1003 |  Colorado
1065  Bo Ogden                  =  +0.84      126  |   +0.11 1547 |   +0.73  813 |  +20.90  167 |  Texas
1066  Eternity Eguagie          =  +0.84      221  |   +1.29  513 |   -0.45 2177 |   +6.06 1030 |  Rice
1067  Riley Jacobs              =  +0.84      294  |   +0.23 1416 |   +0.61  940 |   -4.89 2056 |  UMBC
1068  Jaen Chatman              =  +0.84       77  |   +0.99  705 |   -0.15 1842 |  +17.62  287 |  Rhode Island
1069  Dai Dai Ames              =  +0.83      230  |   +0.58 1066 |   +0.25 1349 |   +5.21 1106 |  Tennessee
1070  Orlando Lovejoy           =  +0.83      298  |   +0.30 1353 |   +0.53 1018 |   -1.41 1717 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  John Carter               =  +0.83      183  |   -0.55 2294 |   +1.38  345 |  +11.55  620 |  Davidson
1072  Cameron Lomax             =  +0.83      111  |   +1.65  325 |   -0.82 2545 |  +15.06  403 |  SMU
1073  Bilal Abdur-Rahman        =  +0.83      155  |   -0.20 1900 |   +1.03  564 |   +0.78 1493 |  Alabama A&M
1074  Garret Dutro              =  +0.83      101  |   +0.44 1194 |   +0.39 1181 |   -1.68 1747 |  Montana
1075  Jaylin Stewart            =  +0.82      113  |   +1.45  421 |   -0.62 2374 |   +6.27  999 |  SMU
1076  Kaleb Glenn               =  +0.82      144  |   -0.27 1989 |   +1.09  514 |  +12.48  553 |  Michigan St.
1077  Jaylen Smith              =  +0.82      318  |   +1.17  575 |   -0.35 2065 |   +2.85 1320 |  Kansas City
1078  Jaxson Bell               =  +0.82       79  |   +0.22 1424 |   +0.60  949 |   +9.22  771 |  Furman
1079  Nikas Stuknys             =  +0.82      165  |   +0.88  795 |   -0.06 1712 |   +5.04 1117 |  UT Martin
1080  Aidan Rice                =  +0.82      182  |   -0.00 1662 |   +0.82  727 |   +0.66 1510 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Ashley Sims, II           =  +0.82      249  |   +0.14 1514 |   +0.68  861 |   -7.86 2324 |  Southeastern La.
1082  Devin Vanterpool          =  +0.82       91  |   -0.33 2051 |   +1.14  488 |  +10.45  691 |  Providence
1083  Chandler Jackson          =  +0.81      240  |   +1.35  478 |   -0.53 2270 |   -9.89 2511 |  Milwaukee
1084  Rory Hawke                =  +0.81       94  |   +1.34  482 |   -0.53 2266 |  +13.57  474 |  Saint Mary's (CA)
1085  D.J. Wagner               =  +0.81      274  |   +0.61 1022 |   +0.20 1402 |   +4.18 1205 |  Maryland
1086  Jayce Nathaniel           =  +0.81      171  |   +0.44 1184 |   +0.37 1204 |   +6.03 1033 |  UIC
1087  Kendall Campbell          =  +0.81      163  |   +0.41 1218 |   +0.40 1171 |   +4.85 1133 |  ETSU
1088  Lee Dort                  =  +0.81       85  |   +0.52 1114 |   +0.29 1301 |   +6.94  946 |  California
1089  Cobi Campbell             =  +0.81       88  |   +1.52  391 |   -0.71 2438 |   +6.33  993 |  Liberty
1090  Jacob Bascom              =  +0.81      123  |   -0.26 1971 |   +1.07  539 |   +0.99 1474 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Luke Gray                 =  +0.81      186  |   +0.42 1204 |   +0.38 1191 |   -1.58 1737 |  Oral Roberts
1092  Bruce Branch III          =  +0.80      289  |   -0.09 1763 |   +0.89  663 |   +9.44  759 |  BYU
1093  Parker Friedrichsen       =  +0.80      133  |   +0.60 1037 |   +0.20 1403 |   +7.68  887 |  Washington
1094  Onyx Nnani                =  +0.80      293  |   -0.35 2081 |   +1.15  483 |   -4.25 2007 |  Bryant
1095  Aidan Cammann             =  +0.80      154  |   +0.61 1023 |   +0.19 1417 |  +10.05  718 |  Stanford
1096  Clyde Walters             =  +0.80       92  |   -0.01 1681 |   +0.81  730 |  +12.22  572 |  Providence
1097  Curtis Williams Jr.       =  +0.80      216  |   +0.15 1507 |   +0.65  887 |  +12.96  508 |  High Point
1098  Jibbe Sicking             =  +0.80      234  |   -0.81 2521 |   +1.61  226 |   +3.78 1236 |  Kansas City
1099  Nolan Groves              =  +0.79      141  |   -1.50 3001 |   +2.29   65 |  +12.12  575 |  Minnesota
1100  Julius Thedford           =  +0.79      185  |   +0.87  799 |   -0.08 1755 |   +4.41 1182 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Abdramane Siby            =  +0.78      125  |   +0.46 1168 |   +0.32 1265 |  +11.93  591 |  Syracuse
1102  Noah Feddersen            =  +0.78      243  |   -0.64 2376 |   +1.42  323 |   +4.94 1128 |  Colorado
1103  Martay Barnes             =  +0.78      133  |   +0.51 1127 |   +0.27 1321 |  +15.50  378 |  Florida St.
1104  IJ Ezuma                  =  +0.78       76  |   -0.02 1689 |   +0.80  742 |   -4.75 2048 |  Bethune-Cookman
1105  Chase Walker              =  +0.78      169  |   +2.01  200 |   -1.23 2873 |   +4.57 1162 |  Illinois St.
1106  Chris Riddle              =  +0.78       92  |   +0.92  759 |   -0.14 1828 |   +1.18 1459 |  Toledo
1107  Dontrez Williams          =  +0.78      221  |   +0.60 1042 |   +0.18 1427 |   +2.81 1322 |  UNLV
1108  KJ LaMonte                =  +0.77      240  |   +0.32 1330 |   +0.46 1101 |   -3.62 1943 |  Mercer
1109  Douglas Langford          =  +0.77      207  |   +0.73  906 |   +0.03 1607 |   +7.29  918 |  Columbia
1110  Siebe Ledegen             =  +0.76      229  |   +1.33  489 |   -0.57 2311 |   +5.32 1095 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  K.J. Windham              =  +0.76      291  |   +0.69  944 |   +0.07 1560 |   +6.01 1034 |  James Madison
1112  Terrence Brown            =  +0.76      261  |   +0.42 1209 |   +0.34 1241 |   +5.32 1096 |  North Carolina
1113  Gage Lattimore            =  +0.76      129  |   +0.01 1657 |   +0.75  786 |   +4.07 1213 |  James Madison
1114  Akai Fleming              =  +0.76       96  |   +0.51 1123 |   +0.25 1355 |  +15.30  384 |  Cincinnati
1115  Tyler King                =  +0.75      132  |   -0.63 2373 |   +1.38  341 |   +4.59 1161 |  SIUE
1116  Benicio Leons             =  +0.75      157  |   +0.12 1544 |   +0.63  909 |   -4.10 1992 |  Stonehill
1117  Al Amadou                 =  +0.74       99  |   +1.38  456 |   -0.64 2392 |   -7.51 2293 |  Milwaukee
1118  Maxim Logue               =  +0.74       87  |   -0.21 1920 |   +0.95  613 |   +5.00 1122 |  Memphis
1119  Josiah Shackelford        =  +0.74      244  |   +1.46  415 |   -0.72 2449 |   +4.42 1180 |  Bowling Green
1120  Jackson Holt              =  +0.74      142  |   +0.04 1630 |   +0.70  840 |   -5.13 2083 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Elmarko Jackson           =  +0.74      314  |   +1.99  201 |   -1.25 2889 |  +10.71  666 |  Georgetown
1122  Antione West              =  +0.74      294  |   +0.47 1165 |   +0.27 1327 |   +5.52 1076 |  Purdue
1123  Omarr Smith               =  +0.74       76  |   +0.58 1065 |   +0.16 1461 |   +0.07 1562 |  New Mexico St.
1124  Solomon Ominu             =  +0.73      141  |   +0.08 1587 |   +0.65  886 |   -6.54 2205 |  LSU New Orleans
1125  Sam Orme                  =  +0.73      177  |   +0.46 1171 |   +0.28 1316 |  +12.46  554 |  Nebraska
1126  Brooklyn Hicks            =  +0.73      261  |   +0.22 1433 |   +0.51 1036 |   -0.93 1659 |  CSUN
1127  Langston Redfield         =  +0.73      124  |   +0.56 1075 |   +0.17 1442 |   +4.76 1147 |  UC Irvine
1128  Ponce James               =  +0.73      221  |   -1.03 2698 |   +1.77  166 |   +6.20 1010 |  N.C. A&T
1129  TJ Nadeau                 =  +0.73      264  |   +0.34 1300 |   +0.39 1180 |   +1.09 1464 |  Tulane
1130  Isaiah Sutherland         =  +0.73      171  |   +0.64  997 |   +0.09 1532 |   -1.26 1697 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  AJ Clark                  =  +0.73       80  |   +0.28 1364 |   +0.44 1115 |   +3.59 1251 |  VMI
1132  Andy Sigiscar             =  +0.73      170  |   -0.04 1703 |   +0.76  779 |   +4.69 1152 |  LMU (CA)
1133  Dasonte Bowen             =  +0.72      293  |   +1.02  687 |   -0.29 1996 |   +7.74  883 |  Penn St.
1134  Jeremiah Cherry           =  +0.72      248  |   +0.88  790 |   -0.16 1847 |   +9.86  730 |  San Diego St.
1135  Pearson Carmichael        =  +0.72      210  |   +0.20 1455 |   +0.53 1026 |   +7.86  874 |  Boise St.
1136  Sean Jones                =  +0.72      347  |   +0.22 1431 |   +0.50 1052 |   -0.10 1585 |  Toledo
1137  Jamie Kaiser, Jr.         =  +0.72      308  |   +0.92  760 |   -0.20 1895 |   +3.73 1239 |  Richmond
1138  Naithan George            =  +0.72      357  |   -0.07 1742 |   +0.79  755 |   +9.20  774 |  Pittsburgh
1139  Jadis Jones               =  +0.72      151  |   -0.75 2464 |   +1.46  293 |  +10.83  658 |  Southern California
1140  Will James, Jr.           =  +0.72      226  |   -0.27 1988 |   +0.99  591 |   +1.06 1468 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Alonzo Clawson-Smith      =  +0.72      207  |   +0.78  870 |   -0.06 1727 |   -8.23 2356 |  Southeast Mo. St.
1142  Jason Clarke Jr.          =  +0.71      151  |   +0.18 1470 |   +0.53 1015 |   +2.17 1382 |  IU Indy
1143  Isaiah Mbeng              =  +0.71      178  |   +0.58 1058 |   +0.13 1491 |   -0.32 1603 |  Elon
1144  Taj Manning               =  +0.71      139  |   +0.04 1628 |   +0.68  864 |  +15.78  360 |  Iowa St.
1145  Johnny Kinziger           =  +0.71      311  |   +1.11  620 |   -0.39 2109 |   +2.30 1369 |  Illinois St.
1146  Kaseem Watson             =  +0.71      291  |   +0.26 1391 |   +0.45 1102 |   +3.15 1300 |  East Carolina
1147  Zander Carter             =  +0.71      254  |   +0.79  861 |   -0.08 1751 |   +2.48 1347 |  Liberty
1148  Ryan Zan                  =  +0.71      316  |   -0.34 2070 |   +1.05  547 |   -0.17 1590 |  New Hampshire
1149  Dallas Thomas             =  +0.71      208  |   +0.15 1503 |   +0.56  987 |   +4.77 1146 |  Clemson
1150  Antonio Dorn              =  +0.70      107  |   +0.62 1017 |   +0.08 1543 |  +12.86  518 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Kai Shinholster           =  +0.70      121  |   -0.01 1678 |   +0.71  829 |   +4.36 1187 |  Minnesota
1152  Derrick Green             =  +0.70      177  |   -0.85 2546 |   +1.55  247 |   -1.41 1718 |  Coastal Carolina
1153  Dallas Gardner            =  +0.70      375  |   +0.69  942 |   +0.01 1629 |   +0.15 1559 |  Ga. Southern
1154  Ryan Burbach              =  +0.70      152  |   -0.17 1863 |   +0.87  677 |   +4.61 1159 |  Cornell
1155  Xavier McKinney           =  +0.70      133  |   +1.56  366 |   -0.86 2573 |   -0.22 1598 |  Cleveland St.
1156  Josiah Cunningham         =  +0.70      222  |   +1.05  654 |   -0.36 2071 |   +7.41  911 |  Columbia
1157  Cam Scott                 =  +0.70      271  |   +2.01  199 |   -1.31 2919 |   -0.93 1660 |  Temple
1158  Jake DiMichele            =  +0.70      163  |   +0.77  882 |   -0.07 1745 |   +7.87  872 |  Duquesne
1159  Trent Egbiremolen         =  +0.69      396  |   +1.22  544 |   -0.52 2265 |   +3.82 1233 |  Siena
1160  Ace Buckner               =  +0.69      311  |   +1.61  339 |   -0.92 2632 |   +3.54 1262 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Kris Parker               =  +0.69      158  |   -1.22 2837 |   +1.90  133 |   +8.59  825 |  Kennesaw St.
1162  Noah Lewis                =  +0.69      123  |   +0.32 1320 |   +0.36 1213 |  +10.14  709 |  Wright St.
1163  Jamarion Davis-Fleming    =  +0.69      103  |   -0.78 2490 |   +1.46  294 |   +5.77 1053 |  Alabama
1164  Jalin Holland             =  +0.69      219  |   -0.62 2370 |   +1.31  381 |   +5.48 1080 |  Colorado
1165  Oscar Goodman             =  +0.69      109  |   +0.33 1308 |   +0.35 1227 |   +9.91  726 |  Michigan
1166  Bradley Floyd             =  +0.68      174  |   -0.99 2666 |   +1.67  196 |   -1.25 1696 |  Austin Peay
1167  Malachi Richmond          =  +0.68      171  |   +0.63 1006 |   +0.05 1583 |   -7.59 2303 |  Eastern Wash.
1168  Jonas Nichols             =  +0.68      100  |   +1.14  602 |   -0.46 2183 |   +6.52  972 |  Houston Christian
1169  Lance Waddles             =  +0.68      326  |   +1.69  306 |   -1.01 2702 |   -1.18 1684 |  Campbell
1170  Gavin Gores               =  +0.68      193  |   -0.53 2274 |   +1.21  437 |  +10.74  665 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Boogie Fland              =  +0.68      121  |   +0.41 1222 |   +0.27 1328 |   +3.91 1226 |  Florida
1172  Brett Freeman             =  +0.68      140  |   -0.54 2289 |   +1.22  432 |   -1.66 1745 |  Tarleton St.
1173  Amon Dörries              =  +0.68      249  |   +2.08  177 |   -1.40 2977 |   +4.26 1199 |  Richmond
1174  Elijah Mahi               =  +0.68      244  |   +0.94  752 |   -0.26 1964 |   +6.26 1002 |  Santa Clara
1175  Jeremy Foumena            =  +0.68      128  |   +0.66  974 |   +0.01 1628 |   +4.19 1204 |  UNLV
1176  Kajus Kublickas           =  +0.68      239  |   -0.17 1870 |   +0.85  701 |   -0.81 1650 |  South Dakota
1177  Matt Dann                 =  +0.67       80  |   +0.30 1356 |   +0.37 1200 |   -1.22 1690 |  Sam Houston
1178  Fabian Flores             =  +0.67      159  |   -0.36 2090 |   +1.03  562 |  +13.03  504 |  DePaul
1179  Dylan James               =  +0.67      238  |   -0.54 2283 |   +1.21  438 |  +19.13  217 |  George Washington
1180  Bryce Quinet              =  +0.67      329  |   +0.74  901 |   -0.07 1734 |   +1.40 1443 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jeremy Clayville          =  +0.67      101  |   -0.31 2031 |   +0.98  594 |   -2.76 1861 |  Le Moyne
1182  Ian Platteeuw             =  +0.67      270  |   -0.13 1818 |   +0.80  743 |  +10.62  672 |  Davidson
1183  Martin Giant              =  +0.66      121  |   +0.80  851 |   -0.14 1829 |   -3.35 1918 |  UNC Greensboro
1184  Sean Pouedet              =  +0.66       89  |   -0.20 1902 |   +0.86  690 |   +6.79  957 |  CSU Bakersfield
1185  Mike Broxton jr           =  +0.66      129  |   +1.43  429 |   -0.77 2505 |   -0.91 1657 |  UTSA
1186  Abou Magassa              =  +0.66      138  |   +1.12  613 |   -0.47 2197 |   -2.16 1798 |  UNC Asheville
1187  Chendall Weaver           =  +0.65      171  |   +0.36 1279 |   +0.30 1298 |  +16.61  333 |  Houston
1188  Tylis Jordan              =  +0.65      341  |   +1.85  239 |   -1.20 2850 |   +6.99  940 |  Georgia Tech
1189  Dillon Watt               =  +0.65      279  |   +0.61 1031 |   +0.04 1600 |   -0.75 1642 |  Army West Point
1190  Caden Symons              =  +0.65      255  |   +0.55 1090 |   +0.10 1520 |   +1.77 1416 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Triston Wilson            =  +0.64      283  |   +1.23  540 |   -0.58 2330 |   -6.17 2172 |  Presbyterian
1192  Evan Boisdur              =  +0.64      208  |   +0.18 1471 |   +0.46 1093 |   -1.19 1685 |  Abilene Christian
1193  Trevian Carson            =  +0.64      104  |   +0.36 1282 |   +0.29 1307 |  +12.86  517 |  Cincinnati
1194  Chandler Watts            =  +0.64      151  |   +0.41 1223 |   +0.23 1371 |   -3.16 1901 |  Southern Miss.
1195  Lazar Djokovic            =  +0.64      245  |   -0.25 1969 |   +0.89  662 |   +7.99  860 |  VCU
1196  Cole Certa                =  +0.64      304  |   +0.21 1439 |   +0.43 1133 |   +3.63 1247 |  Clemson
1197  De'Ante Green             =  +0.64      249  |   +0.34 1294 |   +0.30 1289 |   +7.79  878 |  Tennessee Tech
1198  Kameron Foman             =  +0.64      250  |   +0.58 1057 |   +0.06 1577 |   -6.83 2228 |  Chicago St.
1199  Ethan Elliott             =  +0.64      159  |   -0.10 1771 |   +0.74  802 |   +5.29 1099 |  Northern Ky.
1200  Chike Ndefo               =  +0.64      113  |   -1.91 3165 |   +2.54   39 |   +8.39  832 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Griffen Goodbary          =  +0.63       86  |   +0.28 1372 |   +0.36 1220 |   +6.12 1024 |  Drake
1202  A'lahn Sumler             =  +0.63      327  |   +0.59 1050 |   +0.04 1598 |   +9.28  766 |  Pittsburgh
1203  Anton Bonke               =  +0.63      122  |   -0.16 1847 |   +0.78  763 |  +12.12  576 |  Michigan St.
1204  Jorke Aav                 =  +0.63      147  |   -0.45 2191 |   +1.07  527 |   +1.08 1465 |  Longwood
1205  Uriyah Rojas              =  +0.62      243  |   +1.32  496 |   -0.70 2433 |   +9.19  775 |  Wyoming
1206  Avery Thomas II           =  +0.62      226  |   -0.25 1967 |   +0.87  675 |   +5.65 1065 |  Kennesaw St.
1207  Dominykas Daubaris        =  +0.62      135  |   +1.14  599 |   -0.52 2262 |   +8.97  798 |  California
1208  Kaleb Popotte             =  +0.62       83  |   -0.56 2306 |   +1.18  460 |   -5.53 2110 |  Chicago St.
1209  Jake Holmes               =  +0.62      159  |   +0.97  717 |   -0.35 2069 |   -2.48 1837 |  UC San Diego
1210  Blake Forrest             =  +0.62      199  |   +0.11 1552 |   +0.51 1046 |   -1.26 1698 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Adriel Nyorha             =  +0.62      307  |   +0.78  866 |   -0.17 1855 |   +3.36 1280 |  Pacific
1212  Khalil London             =  +0.62      239  |   +0.77  880 |   -0.15 1841 |  -12.66 2715 |  ULM
1213  Boden Williams            =  +0.61      249  |   +0.73  904 |   -0.12 1803 |   -3.39 1922 |  Oral Roberts
1214  Peteris Pinnis            =  +0.61      116  |   -0.04 1708 |   +0.66  881 |  +15.80  358 |  Oregon St.
1215  Adlan Elamin              =  +0.61      115  |   +0.24 1411 |   +0.38 1194 |  +11.87  600 |  Cincinnati
1216  Stefanos Spartalis        =  +0.61      304  |   -0.63 2372 |   +1.24  421 |   -8.41 2373 |  Monmouth
1217  Jazz Gardner              =  +0.61      147  |   -0.38 2108 |   +0.99  587 |   +8.48  827 |  Saint Mary's (CA)
1218  Nehemiah Pollard          =  +0.61       94  |   +0.64  994 |   -0.03 1672 |   +3.28 1288 |  Portland St.
1219  Ben Shtolzberg            =  +0.61      150  |   +0.44 1191 |   +0.17 1441 |  +15.27  386 |  Murray St.
1220  Bryce Heard               =  +0.61      234  |   -0.10 1772 |   +0.71  833 |   +8.72  814 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Aaron Goldstein           =  +0.61      125  |   +1.11  619 |   -0.50 2238 |   +2.46 1349 |  South Alabama
1222  Oliver Junker             =  +0.61      103  |   +0.38 1250 |   +0.22 1380 |   -1.16 1680 |  North Dakota St.
1223  Kyle Evans                =  +0.61      144  |   -0.26 1978 |   +0.87  682 |  +13.25  490 |  NC State
1224  Jordan Watford            =  +0.61      319  |   +1.78  274 |   -1.18 2833 |   -4.15 1995 |  Queens (NC)
1225  Khaman Maker              =  +0.61      155  |   -0.10 1783 |   +0.71  831 |   +7.25  920 |  Marshall
1226  Gerard O'Keefe            =  +0.61      318  |   +0.73  903 |   -0.13 1814 |   +5.42 1085 |  Columbia
1227  Tyler Jackson             =  +0.61      109  |   +0.66  978 |   -0.05 1707 |   -9.17 2440 |  Hampton
1228  Evan Stinson              =  +0.60      175  |   -0.56 2299 |   +1.16  478 |   +4.36 1185 |  Stanford
1229  Nic Codie                 =  +0.60      124  |   -0.91 2593 |   +1.51  269 |  +10.62  673 |  SMU
1230  Jake Wahlin               =  +0.60      220  |   +0.30 1357 |   +0.30 1287 |   +8.72  813 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Derrion Reid              =  +0.60      264  |   -0.09 1761 |   +0.68  851 |   +8.27  838 |  Oklahoma
1232  Dominykas Pleta           =  +0.60      175  |   -0.19 1894 |   +0.79  754 |  +11.93  587 |  Iowa St.
1233  Kai Rogers                =  +0.59      166  |   -0.29 2008 |   +0.88  671 |   +6.47  979 |  Oklahoma
1234  Jackson Williams          =  +0.59       81  |   +0.13 1527 |   +0.46 1096 |  +12.37  561 |  Duquesne
1235  Ryan Hunt                 =  +0.59      122  |   +0.71  928 |   -0.12 1800 |  +13.04  503 |  TCU
1236  Jahki Gupton              =  +0.59      121  |   +2.46   97 |   -1.87 3157 |   -6.80 2224 |  Norfolk St.
1237  Kiyan Anthony             =  +0.59      185  |   -0.08 1751 |   +0.66  875 |   +7.33  914 |  Syracuse
1238  Josh Goodwin              =  +0.58       90  |   -0.05 1715 |   +0.63  907 |   +2.23 1377 |  Northeastern
1239  Rylie Marshall            =  +0.58       83  |   -0.10 1777 |   +0.68  860 |   -1.93 1772 |  Central Ark.
1240  Kole Williams             =  +0.58      160  |   +0.34 1298 |   +0.24 1366 |   -3.18 1905 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Arturo Dean               =  +0.58      260  |   +0.38 1258 |   +0.20 1405 |   +4.94 1127 |  UCF
1242  Jonas Boulefaa            =  +0.58      149  |   +0.71  921 |   -0.14 1818 |  +14.65  419 |  Murray St.
1243  Bryce Ruglass Dortch      =  +0.57      127  |   -0.21 1924 |   +0.78  761 |  +11.13  637 |  Notre Dame
1244  Jeff Nwankwo              =  +0.57      254  |   -0.15 1844 |   +0.72  818 |   +0.02 1566 |  Youngstown St.
1245  Braylon Wenger            =  +0.57      276  |   -0.30 2021 |   +0.87  681 |   +3.48 1270 |  Louisiana Tech
1246  Kaiden Bailey             =  +0.57      127  |   +0.05 1615 |   +0.52 1030 |  +11.37  627 |  Georgia Tech
1247  Jalyn Collingwood         =  +0.57       90  |   +0.22 1425 |   +0.34 1234 |   +8.96  799 |  Mississippi St.
1248  Precious Idiaru           =  +0.57      231  |   +0.97  716 |   -0.40 2124 |   +0.29 1552 |  IU Indy
1249  Josiah Parker             =  +0.57      187  |   +0.85  818 |   -0.28 1985 |  +10.07  713 |  Georgetown
1250  Jaiden Glover-Toscano     =  +0.57      284  |   -0.01 1680 |   +0.58  970 |   +6.05 1032 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Sean Logan                =  +0.57      276  |   -0.87 2561 |   +1.44  306 |   +5.07 1113 |  Saint Joseph's
1252  Matija Samar              =  +0.57      171  |   +1.45  420 |   -0.88 2596 |   +4.82 1138 |  Kansas City
1253  Harrison Beauchamp        =  +0.56      100  |   +1.07  645 |   -0.50 2239 |   -5.50 2108 |  Central Ark.
1254  Ousseynou Sambe           =  +0.56      134  |   -0.28 1998 |   +0.85  704 |   +3.38 1279 |  UT Martin
1255  Jaziah Harper             =  +0.56      161  |   +1.79  272 |   -1.23 2874 |   -2.65 1853 |  North Dakota St.
1256  Isaac Celiscar            =  +0.56      235  |   -0.17 1867 |   +0.73  804 |  +10.69  667 |  Baylor
1257  Tyler Harris              =  +0.56       84  |   -0.89 2573 |   +1.45  301 |   +5.85 1043 |  UNLV
1258  Zack Davidson             =  +0.56      178  |   +0.13 1534 |   +0.44 1122 |   +3.19 1298 |  Hawaii
1259  Jaidyn Coon               =  +0.56       93  |   +0.37 1261 |   +0.18 1424 |  +14.60  424 |  Iowa
1260  Sayon Keita               =  +0.56      189  |   +0.67  967 |   -0.11 1798 |   +4.52 1169 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Linus Holmstrom           =  +0.56      216  |   +0.61 1021 |   -0.06 1715 |   +0.03 1565 |  Youngstown St.
1262  Kerem Konan               =  +0.56      270  |   +0.13 1533 |   +0.43 1134 |   +6.83  953 |  Duquesne
1263  Jonathan Sanderson        =  +0.55      170  |   +0.66  977 |   -0.10 1787 |   +8.45  829 |  Notre Dame
1264  Lenny Anigbata            =  +0.55      229  |   +0.59 1046 |   -0.04 1687 |   +3.10 1307 |  Chattanooga
1265  Bryson Lucas              =  +0.55      274  |   +1.67  313 |   -1.12 2792 |   -2.61 1851 |  FGCU
1266  Mekai Johnson             =  +0.55      111  |   -0.57 2311 |   +1.12  499 |   +6.06 1031 |  Saint Joseph's
1267  Christian Williams        =  +0.55      246  |   +0.87  798 |   -0.32 2036 |   +4.18 1206 |  Cal St. Fullerton
1268  Jay Rodgers               =  +0.55       93  |   +0.22 1434 |   +0.33 1252 |  +10.53  683 |  Penn St.
1269  Milhan Charles            =  +0.55      124  |   +0.48 1153 |   +0.07 1562 |   +6.11 1025 |  Fla. Atlantic
1270  Nes Emeneke               =  +0.55      142  |   -0.24 1956 |   +0.79  752 |   +4.52 1170 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jay Tyler                 =  +0.55      196  |   +0.38 1253 |   +0.17 1445 |   +3.06 1309 |  Louisiana Tech
1272  Chase Martin              =  +0.55      162  |   -0.15 1837 |   +0.69  844 |   -0.66 1633 |  Oral Roberts
1273  Jon Mekonnen              =  +0.54      227  |   +1.46  412 |   -0.92 2635 |   +5.22 1102 |  South Dakota St.
1274  Tai Turnage               =  +0.54      212  |   +0.85  814 |   -0.32 2025 |   -1.99 1780 |  Quinnipiac
1275  Terry McMorris            =  +0.54      204  |   -0.63 2374 |   +1.17  475 |   +4.69 1151 |  San Diego
1276  Jason Fontenet II         =  +0.53      241  |   +0.39 1236 |   +0.13 1487 |  +12.13  574 |  Rhode Island
1277  Antoine Hurns             =  +0.53      114  |   -0.65 2387 |   +1.17  469 |   +9.80  733 |  N.C. A&T
1278  Makhan Diouf              =  +0.53      160  |   -0.33 2062 |   +0.86  689 |   -2.23 1807 |  Lindenwood
1279  RJ Jones                  =  +0.52      141  |   +0.50 1139 |   +0.03 1611 |   +0.85 1487 |  Washington St.
1280  Paulius Narvilas          =  +0.52      248  |   +0.84  829 |   -0.32 2026 |   +2.12 1385 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Ryan Lafferty             =  +0.52      139  |   -0.07 1738 |   +0.59  961 |   +0.35 1548 |  Idaho
1282  Isaiah Howard             =  +0.52      281  |   -0.11 1796 |   +0.64  901 |   -2.71 1856 |  Grambling
1283  Felipe Quinones           =  +0.52      290  |   +1.55  371 |   -1.02 2715 |   +3.18 1299 |  Fla. Atlantic
1284  Ernest Shelton            =  +0.52      240  |   +0.77  883 |   -0.25 1952 |  +12.78  526 |  Boston College
1285  Cameron Fens              =  +0.52       75  |   +0.25 1398 |   +0.27 1331 |   +9.01  790 |  North Carolina
1286  Tyrin Jones               =  +0.52      324  |   +1.10  621 |   -0.59 2334 |   +0.16 1557 |  UNLV
1287  Jhett Carter              =  +0.51      208  |   +0.77  875 |   -0.26 1956 |   -1.05 1671 |  Wofford
1288  Gus Yalden                =  +0.51      101  |   +0.49 1148 |   +0.03 1614 |   +3.75 1238 |  Vermont
1289  Mohammad Habhab           =  +0.51      267  |   +0.14 1519 |   +0.38 1198 |   +1.34 1448 |  Eastern Mich.
1290  Ethan Croley              =  +0.51      252  |   +1.50  399 |   -0.99 2689 |   -2.72 1858 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Maruan Cicic              =  +0.51      122  |   +1.01  689 |   -0.50 2240 |   -1.55 1732 |  Green Bay
1292  Elijah Gertrude           =  +0.51      196  |   -0.05 1712 |   +0.56  988 |  +13.18  494 |  Virginia
1293  Jeremy Lorenz             =  +0.51      312  |   +1.22  546 |   -0.71 2442 |   +3.03 1312 |  St. Thomas (MN)
1294  Deywilk Tavarez           =  +0.51      124  |   +1.10  624 |   -0.59 2336 |   -3.92 1972 |  Hofstra
1295  Chad Cook                 =  +0.51      114  |   -1.24 2846 |   +1.75  174 |   +3.52 1265 |  Richmond
1296  TJ Power                  =  +0.51      367  |   +0.51 1125 |   -0.00 1641 |   +1.88 1406 |  Penn
1297  Oskar Giltay              =  +0.50      134  |   -0.45 2192 |   +0.95  612 |   +9.54  751 |  UConn
1298  Sean Cusano               =  +0.50      114  |   +1.09  628 |   -0.59 2338 |   +4.57 1163 |  Chattanooga
1299  Spencer Ahrens            =  +0.50      294  |   +1.80  264 |   -1.30 2915 |   +6.19 1012 |  Boise St.
1300  Jayden Pretty             =  +0.50      111  |   +0.16 1499 |   +0.34 1238 |   +0.77 1496 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Tianhao (Howie) Wu        =  +0.50      124  |   +0.26 1390 |   +0.24 1361 |  -14.58 2828 |  Mississippi Val.
1302  Stas Sivka                =  +0.50      172  |   +0.70  931 |   -0.21 1903 |   -0.05 1579 |  William & Mary
1303  Jamarion Batemon          =  +0.50      230  |   +0.14 1510 |   +0.35 1225 |  +12.38  558 |  Iowa St.
1304  Brady MacAdams            =  +0.50       99  |   -0.34 2064 |   +0.83  717 |   +2.38 1358 |  Marist
1305  Wei Lin                   =  +0.49      130  |   +0.71  922 |   -0.22 1913 |   +4.62 1157 |  Oregon
1306  Eren Banks                =  +0.49      179  |   +0.30 1352 |   +0.19 1415 |   +0.00 1570 |  App State
1307  Brandon Jennings          =  +0.49      221  |   +1.44  428 |   -0.94 2660 |   +6.84  952 |  VCU
1308  Erik Makke                =  +0.49      215  |   +1.26  526 |   -0.77 2502 |   +3.03 1311 |  SFA
1309  LaDricus Pittman          =  +0.49      237  |   +0.71  918 |   -0.23 1922 |   -0.48 1620 |  Drexel
1310  Jayden Ndjigue            =  +0.49       82  |   -0.22 1934 |   +0.70  835 |   -1.08 1673 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Alon Michaeli             =  +0.49      131  |   -0.19 1889 |   +0.68  866 |   +7.83  876 |  Saint Louis
1312  Oliver Kanden             =  +0.48      109  |   +1.35  474 |   -0.87 2586 |   +1.79 1414 |  Pepperdine
1313  Andrew Osasuyi            =  +0.48       95  |   -0.29 2013 |   +0.78  770 |   +7.23  923 |  Georgia
1314  Augustus Gerhart          =  +0.48      218  |   +0.41 1219 |   +0.07 1566 |   +3.20 1294 |  Penn
1315  Jamier Jones              =  +0.48      207  |   +0.25 1395 |   +0.23 1376 |  +11.04  646 |  Missouri
1316  Howie Keene               =  +0.48      200  |   +0.34 1304 |   +0.14 1472 |   -2.03 1786 |  Montana St.
1317  Marcus Kell               =  +0.47      233  |   +0.66  980 |   -0.19 1879 |   +5.52 1077 |  Furman
1318  David Terrell Jr.         =  +0.47      226  |   -0.13 1817 |   +0.60  948 |  +11.01  648 |  SMU
1319  Ethan Taylor              =  +0.47      118  |   +0.49 1140 |   -0.03 1674 |  +11.50  624 |  Michigan St.
1320  Jordan Pyke               =  +0.46      278  |   +0.93  754 |   -0.47 2198 |   +7.93  865 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Tom Stoiber               =  +0.46       78  |   -0.67 2408 |   +1.13  495 |  +10.65  670 |  Davidson
1322  Dante Censori-Hercules    =  +0.46      144  |   -0.07 1741 |   +0.53 1020 |   -0.76 1645 |  Portland
1323  Jayden Harrington         =  +0.46      111  |   -0.81 2519 |   +1.27  398 |   -1.12 1678 |  Colgate
1324  Jerimiyah Smith           =  +0.46      103  |   +0.03 1633 |   +0.43 1135 |   +2.36 1361 |  UT Arlington
1325  Baye Fall                 =  +0.46      108  |   +0.04 1624 |   +0.42 1150 |   +3.52 1263 |  Fresno St.
1326  Christophe Pare           =  +0.46      105  |   -1.00 2676 |   +1.46  296 |   -7.99 2341 |  UIW
1327  Sam Walters               =  +0.45      185  |   +0.48 1149 |   -0.03 1680 |   -2.78 1865 |  Troy
1328  Cam Thrower               =  +0.45      130  |   +0.35 1286 |   +0.10 1519 |   -0.99 1667 |  Elon
1329  Angelo Brizzi             =  +0.45       85  |   +0.38 1257 |   +0.07 1555 |   +9.00  794 |  North Carolina
1330  Okku Federiko             =  +0.45      250  |   +0.03 1636 |   +0.42 1143 |   -0.14 1587 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Armon Almuttar            =  +0.45       89  |   -0.12 1799 |   +0.56  982 |   -4.00 1982 |  Northwestern St.
1332  Dominic Pangonis          =  +0.45      111  |   +0.65  981 |   -0.21 1904 |  +11.50  623 |  Wright St.
1333  Malick Kordel             =  +0.45      131  |   +0.10 1565 |   +0.35 1232 |   +9.16  776 |  Minnesota
1334  Shane Blakeney            =  +0.45      129  |   +0.45 1181 |   +0.00 1639 |  +11.06  643 |  South Carolina
1335  Jaden Tengan              =  +0.45      321  |   +1.98  202 |   -1.53 3040 |   -5.79 2139 |  Long Beach St.
1336  Marcus Adams Jr.          =  +0.44       99  |   -0.79 2497 |   +1.23  426 |   +0.43 1535 |  Hawaii
1337  Nikola Janicic            =  +0.44      159  |   -0.35 2084 |   +0.79  749 |   +4.26 1198 |  UT Martin
1338  Logan Duncomb             =  +0.44      281  |   +1.70  303 |   -1.26 2897 |  +11.10  640 |  Notre Dame
1339  Evan Ashe                 =  +0.44      174  |   +0.21 1440 |   +0.23 1372 |   -1.15 1679 |  Binghamton
1340  Mikehi Williams           =  +0.44      179  |   +0.90  780 |   -0.46 2185 |   +3.51 1267 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  LJ Hackman                =  +0.44      189  |   +0.73  905 |   -0.30 2003 |   -1.22 1691 |  Western Ky.
1342  Cade Bennett              =  +0.43      160  |   +1.17  581 |   -0.73 2468 |   -3.80 1965 |  Northern Ariz.
1343  Hudson Mayes              =  +0.43      214  |   +1.13  604 |   -0.70 2437 |   +8.76  808 |  New Mexico
1344  Olivier Rioux             =  +0.42      161  |   +0.38 1255 |   +0.04 1594 |   +2.97 1316 |  UC Irvine
1345  Fallou Diagne             =  +0.42       96  |   +0.56 1077 |   -0.14 1821 |   -2.04 1788 |  Southern Miss.
1346  Ashton Simmons            =  +0.42       87  |   +0.60 1036 |   -0.18 1875 |   +6.97  944 |  SFA
1347  Luke Skaljac              =  +0.42      182  |   +0.29 1360 |   +0.13 1493 |   +6.35  989 |  Miami (OH)
1348  Gavin Lowe                =  +0.42      295  |   +0.72  914 |   -0.30 2012 |   -7.46 2289 |  Weber St.
1349  Jaeden Roberts            =  +0.42      185  |   +0.30 1354 |   +0.12 1507 |   -2.90 1879 |  Western Caro.
1350  Mookie Cook               =  +0.42      185  |   +0.58 1063 |   -0.16 1854 |   +4.24 1201 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Terrance Arceneaux        =  +0.41      145  |   +0.21 1446 |   +0.21 1393 |  +16.32  342 |  George Washington
1352  Isaiah Chappell           =  +0.41      246  |   +0.23 1421 |   +0.18 1423 |   +3.59 1252 |  UC Davis
1353  Kevin Paul Jr.            =  +0.41      137  |   +0.47 1163 |   -0.06 1717 |   +0.95 1479 |  Alabama A&M
1354  Jonathan Griman           =  +0.41      102  |   -0.11 1791 |   +0.52 1034 |   +6.72  965 |  Arizona St.
1355  Jean Lafleur              =  +0.41       91  |   -0.14 1834 |   +0.55 1004 |  -13.20 2748 |  ULM
1356  Kristian Gonzalez         =  +0.40      216  |   +0.54 1096 |   -0.13 1816 |   -0.72 1640 |  Idaho
1357  Kendrick De Luna          =  +0.40      143  |   +0.24 1410 |   +0.17 1446 |   +5.05 1115 |  Cal St. Fullerton
1358  Jeremy Elyzee             =  +0.40      288  |   +1.39  454 |   -0.98 2686 |   +2.80 1323 |  UAB
1359  Kai Simpson               =  +0.40      246  |   +0.09 1578 |   +0.31 1275 |   -7.06 2250 |  Northwestern St.
1360  Devon Pryor               =  +0.40      226  |   -0.16 1857 |   +0.56  984 |   -2.30 1814 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Ronnie Harrison           =  +0.40      242  |   +0.33 1313 |   +0.07 1563 |   -1.43 1720 |  Washington St.
1362  Sebastian Mack            =  +0.40      280  |   +0.46 1174 |   -0.06 1711 |   +0.73 1500 |  UNLV
1363  Erich Harding             =  +0.40      162  |   -1.12 2771 |   +1.52  265 |   +3.51 1266 |  Marshall
1364  Brandon Rechsteiner       =  +0.40      362  |   +0.06 1603 |   +0.34 1242 |   -2.15 1797 |  Kansas St.
1365  Cole Cloer                =  +0.40      219  |   +0.14 1516 |   +0.26 1344 |   +2.58 1336 |  Alabama
1366  Jeremiah Jones            =  +0.39      248  |   +0.54 1092 |   -0.15 1840 |   +7.13  931 |  Lamar University
1367  Luke Jack                 =  +0.39      125  |   -0.67 2413 |   +1.06  544 |   -5.71 2129 |  Lipscomb
1368  Owen Bronston, Jr.        =  +0.39      134  |   +0.16 1493 |   +0.23 1374 |   -3.28 1912 |  Cleveland St.
1369  Marin Petkov              =  +0.39      101  |   -0.35 2075 |   +0.73  807 |   +3.56 1259 |  Ohio
1370  Landon Clark              =  +0.38      246  |   +0.47 1162 |   -0.08 1757 |   +0.62 1514 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Kevon Vanderhorst         =  +0.38      356  |   -0.96 2639 |   +1.34  363 |   +0.02 1567 |  Iona
1372  Vasileious Pourlidas      =  +0.38      137  |   +0.85  823 |   -0.47 2193 |   +5.92 1036 |  N.C. A&T
1373  Charles Johnston          =  +0.38      238  |   +1.48  400 |   -1.11 2781 |   +4.83 1136 |  Furman
1374  Izaiah Pasha              =  +0.38      193  |   -0.29 2012 |   +0.67  871 |   +7.23  922 |  Duquesne
1375  Malick Diallo             =  +0.38      133  |   -0.64 2382 |   +1.02  568 |   +2.54 1341 |  Loyola Chicago
1376  Tijan Saine Jr.           =  +0.38      268  |   +0.93  756 |   -0.55 2296 |   +2.66 1331 |  FIU
1377  Mason Jones               =  +0.38      240  |   -0.97 2643 |   +1.34  364 |   -4.70 2042 |  Ball St.
1378  Federico Grani            =  +0.37       97  |   -0.02 1684 |   +0.39 1178 |  +11.06  644 |  New Mexico
1379  Trey Williams Jr          =  +0.37      131  |   +0.06 1607 |   +0.32 1269 |   +0.93 1481 |  Missouri St.
1380  Daemon Ely                =  +0.37      103  |   -0.14 1825 |   +0.51 1040 |   +0.86 1486 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Brycen Blaine             =  +0.37      328  |   -1.00 2673 |   +1.37  352 |   +2.68 1329 |  East Carolina
1382  Pace Prosser              =  +0.37      417  |   +1.51  395 |   -1.14 2806 |   +3.00 1314 |  Siena
1383  Chace Holley              =  +0.37      183  |   -0.42 2153 |   +0.80  745 |   +4.81 1139 |  San Diego
1384  Elias Obenyah             =  +0.37      123  |   -0.01 1672 |   +0.38 1197 |   +3.92 1224 |  Stanford
1385  Kaden Magwood             =  +0.37      125  |   -0.35 2076 |   +0.72  825 |  +10.57  681 |  Murray St.
1386  Victor Okojie             =  +0.37      347  |   +0.06 1598 |   +0.31 1282 |   +0.10 1560 |  UMass Lowell
1387  Darius Ratliff            =  +0.37      213  |   +0.44 1189 |   -0.07 1746 |  +14.65  418 |  Southern California
1388  Nick Petronio             =  +0.37      281  |   +0.46 1172 |   -0.09 1763 |   +3.29 1285 |  Delaware
1389  Michael Belle             =  +0.37      144  |   +0.36 1269 |   +0.00 1635 |   +6.89  948 |  VCU
1390  Tajuan Simpkins           =  +0.36      202  |   +1.53  380 |   -1.17 2825 |   +7.57  893 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Zach Kinziger             =  +0.36      117  |   +0.78  871 |   -0.41 2139 |   +5.57 1073 |  Wisconsin
1392  Darius Adams              =  +0.36      187  |   -0.27 1983 |   +0.63  911 |  +12.81  522 |  NC State
1393  Timoty van der Knaap      =  +0.36      175  |   -1.09 2742 |   +1.45  299 |   -2.38 1824 |  Bradley
1394  Damarion Winston          =  +0.36      109  |   -1.15 2791 |   +1.51  270 |   -2.99 1886 |  A&M-Corpus Christi
1395  Caden Bell                =  +0.36      212  |   +0.39 1247 |   -0.03 1678 |   -2.93 1882 |  UTRGV
1396  Yoav Berman               =  +0.36      269  |   +0.50 1135 |   -0.14 1827 |   +5.87 1041 |  Duquesne
1397  Nedas Raupelis            =  +0.35      165  |   +0.62 1010 |   -0.27 1970 |  +10.08  712 |  Rhode Island
1398  Tre Powell                =  +0.35      110  |   +0.92  763 |   -0.56 2307 |  -10.86 2587 |  Alabama St.
1399  Benny Gealer              =  +0.35      212  |   +0.31 1342 |   +0.05 1591 |   +5.06 1114 |  UIC
1400  Issac Williamson          =  +0.35      188  |   -1.11 2758 |   +1.46  292 |   -0.21 1595 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  JT Pettigrew              =  +0.35      230  |   +0.42 1210 |   -0.07 1736 |   +1.91 1403 |  Valparaiso
1402  Karl Poom                 =  +0.35      148  |   +1.04  665 |   -0.69 2426 |   -4.40 2020 |  North Dakota St.
1403  Bailey Nunn               =  +0.35      184  |   +0.27 1376 |   +0.07 1559 |   +5.33 1093 |  Cal St. Fullerton
1404  John Bol                  =  +0.35      209  |   -0.08 1753 |   +0.43 1137 |   +6.27 1001 |  UCF
1405  Elijah Brooks             =  +0.35      177  |   +0.26 1393 |   +0.09 1535 |   -1.73 1755 |  FGCU
1406  Manie Joses               =  +0.35       94  |   -0.58 2321 |   +0.93  630 |   +1.68 1425 |  Hawaii
1407  Jeremiah Davis            =  +0.34      227  |   +1.55  367 |   -1.21 2863 |   -3.57 1939 |  Montana St.
1408  Joshua Skinner            =  +0.34      146  |   -1.33 2909 |   +1.67  199 |   -7.96 2337 |  LIU
1409  BJ Ranson                 =  +0.34      286  |   -0.32 2039 |   +0.66  882 |   +4.62 1158 |  Saint Joseph's
1410  Trap Johnson              =  +0.34      265  |   -0.29 2011 |   +0.63  910 |   +1.32 1449 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Mike Williams III         =  +0.34       83  |   -0.66 2397 |   +1.00  586 |   +3.89 1230 |  Tulsa
1412  Brock Vice                =  +0.34      259  |   +0.88  793 |   -0.54 2291 |   -2.81 1867 |  Kansas St.
1413  Jayden Dawson             =  +0.33      209  |   -0.20 1907 |   +0.53 1017 |   +3.64 1246 |  Loyola Chicago
1414  CJ Jones                  =  +0.33      267  |   -0.54 2278 |   +0.87  683 |   +1.96 1397 |  Pacific
1415  Saliou Niang              =  +0.32      257  |   +0.47 1157 |   -0.15 1838 |  +13.84  463 |  LSU
1416  Jordan Clayton            =  +0.32      303  |   +0.09 1570 |   +0.23 1379 |   -0.39 1611 |  Massachusetts
1417  Tristan Burth             =  +0.32      213  |   -0.77 2489 |   +1.09  517 |   -1.95 1776 |  New Haven
1418  Jaden Steppe              =  +0.32      195  |   +0.68  957 |   -0.36 2081 |   -2.90 1876 |  Montana St.
1419  Ryan Mela                 =  +0.32      191  |   -0.24 1954 |   +0.56  992 |   +1.65 1431 |  Providence
1420  Vice Zanki                =  +0.32       99  |   +0.18 1469 |   +0.13 1484 |   -0.06 1581 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Myles Mayfield            =  +0.31      295  |   +0.52 1115 |   -0.20 1900 |   -4.74 2045 |  UNC Asheville
1422  Michael Madueme           =  +0.31      165  |   -1.16 2800 |   +1.48  286 |   +5.15 1110 |  Columbia
1423  Terron Garrett            =  +0.31      198  |   +0.72  913 |   -0.41 2131 |   +2.13 1384 |  Valparaiso
1424  Anton Strelnikov          =  +0.31      135  |   +0.19 1466 |   +0.12 1505 |   +1.76 1418 |  Dartmouth
1425  Kam Burton                =  +0.31      237  |   +1.79  271 |   -1.49 3022 |   -0.21 1594 |  La Salle
1426  Ethan Simmon              =  +0.31      147  |   -1.19 2817 |   +1.49  278 |   +6.30  995 |  Stony Brook
1427  Jaxson Ford               =  +0.31      146  |   -0.33 2053 |   +0.63  903 |   -5.62 2122 |  East Texas A&M
1428  Dwayne Pierce             =  +0.31      258  |   +0.23 1422 |   +0.08 1544 |   -4.63 2039 |  Grambling
1429  Jacob McFarland           =  +0.31       79  |   +0.59 1048 |   -0.28 1986 |   +3.83 1232 |  Pacific
1430  Luke Rasmussen            =  +0.31      229  |   -0.22 1940 |   +0.53 1024 |   +3.67 1243 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Isaiah Malone             =  +0.30      160  |   +0.78  868 |   -0.48 2217 |   +3.10 1308 |  UCF
1432  Ethan Lin                 =  +0.30      197  |   +0.99  704 |   -0.69 2429 |   +2.26 1372 |  Penn
1433  Anthony Isaac Jr.         =  +0.30      216  |   +0.10 1561 |   +0.20 1412 |   -1.86 1768 |  Purdue Fort Wayne
1434  Xavier Amos               =  +0.29      117  |   -0.50 2246 |   +0.79  748 |   +5.16 1108 |  Loyola Chicago
1435  Josiah Moore              =  +0.29      243  |   +0.08 1582 |   +0.21 1388 |   +1.27 1452 |  Tulane
1436  Mathieu Grujicic          =  +0.29      253  |   +0.17 1479 |   +0.12 1503 |   -1.94 1773 |  Radford
1437  Kyle Waltz                =  +0.29      145  |   +1.07  646 |   -0.78 2511 |   +6.66  967 |  Miami (OH)
1438  Jayden Harris             =  +0.29      278  |   +0.20 1449 |   +0.09 1539 |   -0.31 1602 |  UMass Lowell
1439  Sheek Pearson             =  +0.29      103  |   +0.30 1351 |   -0.01 1656 |   +9.46  755 |  Saint Louis
1440  Cale Barclay              =  +0.29      190  |   +0.42 1214 |   -0.13 1812 |   -9.07 2433 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Nolan Winter              =  +0.28      253  |   +0.04 1621 |   +0.24 1364 |   +3.62 1248 |  Wisconsin
1442  Victory Onuetu            =  +0.28       99  |   -1.27 2871 |   +1.55  251 |   +5.80 1050 |  Wisconsin
1443  Ose Okojie                =  +0.28       79  |   +0.09 1576 |   +0.19 1413 |   +3.54 1261 |  Howard
1444  Jabez Jenkins             =  +0.28      214  |   -0.69 2423 |   +0.97  597 |   +1.50 1436 |  Belmont
1445  Noah Mendy                =  +0.28      202  |   +0.58 1061 |   -0.30 2014 |   +3.46 1272 |  FIU
1446  Quentin Duncan            =  +0.28      152  |   -0.11 1797 |   +0.39 1176 |   -6.86 2231 |  NJIT
1447  Brayden Young             =  +0.28      205  |   -1.20 2826 |   +1.48  285 |   -1.17 1682 |  Northeastern
1448  Joshua Obiora             =  +0.28      280  |   +0.60 1041 |   -0.32 2035 |   -0.97 1664 |  Delaware St.
1449  Oliver Kullamäe           =  +0.27      172  |   +0.45 1176 |   -0.18 1877 |   +4.64 1155 |  San Jose St.
1450  Malik Shackleford         =  +0.26       83  |   +0.71  925 |   -0.45 2166 |  -12.85 2726 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Yaroslav Nikonov          =  +0.26      316  |   +0.62 1016 |   -0.36 2079 |   -1.95 1774 |  Portland St.
1452  CJ Beaumont               =  +0.26       97  |   -0.10 1782 |   +0.36 1216 |   +6.20 1011 |  Kennesaw St.
1453  Andrija Vukovic           =  +0.25       77  |   +1.27  518 |   -1.02 2709 |  +16.24  345 |  George Washington
1454  Isaiah Watts              =  +0.25      259  |   -0.00 1663 |   +0.26 1345 |   -3.66 1948 |  UTSA
1455  EJ Vernon                 =  +0.25      155  |   -0.75 2465 |   +1.00  581 |   +2.07 1389 |  Boston U.
1456  Abdullah Ahmed            =  +0.25      171  |   -1.41 2960 |   +1.67  202 |   -0.70 1637 |  Massachusetts
1457  Carlos Varela             =  +0.25      222  |   -0.82 2524 |   +1.07  537 |   -5.78 2138 |  UMBC
1458  Aaron Ekwere              =  +0.25      288  |   -0.47 2214 |   +0.72  822 |   -3.72 1955 |  The Citadel
1459  Japhet Moupadele          =  +0.25      162  |   -0.29 2009 |   +0.54 1010 |   -2.26 1809 |  Youngstown St.
1460  Donovan Williams Jr.      =  +0.25       92  |   +1.03  670 |   -0.79 2518 |   +9.13  780 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Justin McBride            =  +0.25      106  |   +0.22 1427 |   +0.02 1617 |   +6.23 1008 |  Kentucky
1462  Justin Bolis              =  +0.24      240  |   +0.41 1220 |   -0.17 1860 |   -7.13 2257 |  Omaha
1463  Makhi Leach               =  +0.24      262  |   +1.17  579 |   -0.93 2638 |   +3.23 1291 |  Bowling Green
1464  Filip Malesevic           =  +0.24       82  |   +0.58 1060 |   -0.34 2058 |  +14.31  436 |  Arizona St.
1465  Elijah Flowers            =  +0.24       80  |   -0.18 1876 |   +0.41 1155 |   -5.55 2114 |  Holy Cross
1466  Tristan Hankins           =  +0.24      290  |   +0.65  986 |   -0.41 2137 |   -0.68 1635 |  UT Arlington
1467  Brock Felder              =  +0.23      106  |   +1.42  434 |   -1.19 2840 |   -6.09 2167 |  Weber St.
1468  Dallas Hobbs              =  +0.23      206  |   +0.03 1638 |   +0.20 1398 |   +0.56 1520 |  Rice
1469  Ty-Laur Johnson           =  +0.23      237  |   -0.69 2421 |   +0.92  640 |   -2.36 1823 |  Tennessee St.
1470  Jaylen Thompson           =  +0.23      178  |   -0.66 2405 |   +0.89  666 |   +1.58 1434 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Uriah Tenette             =  +0.23      232  |   -0.05 1719 |   +0.28 1311 |   +6.96  945 |  New Mexico
1472  Erwann Bussing            =  +0.23      146  |   -0.61 2348 |   +0.83  715 |   -2.18 1801 |  UAlbany
1473  Carlos Medlock Jr.        =  +0.23      118  |   +0.56 1081 |   -0.33 2046 |   +9.58  748 |  Michigan St.
1474  Dayton Williams           =  +0.22       85  |   +0.01 1647 |   +0.21 1389 |   +5.22 1104 |  Loyola Chicago
1475  Jackson Kiss              =  +0.22      176  |   -0.39 2114 |   +0.61  937 |   +0.48 1525 |  UNLV
1476  Rahmir Barno              =  +0.22      171  |   +1.14  598 |   -0.92 2629 |   -1.99 1781 |  UC San Diego
1477  Jalen Langsy              =  +0.22      308  |   +0.51 1120 |   -0.29 2000 |   +1.59 1433 |  South Alabama
1478  Shaun Wysocki             =  +0.22      352  |   +0.52 1111 |   -0.30 2010 |   -3.63 1946 |  Denver
1479  Angelo Ciaravino          =  +0.22      277  |   +0.26 1392 |   -0.04 1686 |   -0.16 1588 |  Northwestern
1480  Jaylen Fenner             =  +0.22      287  |   -0.20 1910 |   +0.42 1140 |   +2.95 1318 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Dennis Parker, Jr.        =  +0.22      123  |   +0.90  778 |   -0.68 2422 |   +7.87  871 |  Kansas
1482  Brenden Moss              =  +0.22      114  |   -0.26 1974 |   +0.48 1078 |   -0.06 1580 |  Kent St.
1483  Tristen Guillouette       =  +0.22       81  |   +0.49 1147 |   -0.27 1971 |   -0.45 1616 |  FGCU
1484  Krisnan-Cole Ioane        =  +0.22      156  |   -0.17 1869 |   +0.39 1182 |  -10.98 2596 |  UIW
1485  Owen Larson               =  +0.22      315  |   -0.03 1699 |   +0.25 1350 |   +1.82 1412 |  Drake
1486  Isaac Davis               =  +0.22      208  |   +0.36 1277 |   -0.14 1826 |   +1.92 1402 |  Utah Valley
1487  Dragos Lungu              =  +0.21      292  |   +0.90  775 |   -0.69 2427 |   +2.33 1364 |  Fresno St.
1488  Malchiah Marable          =  +0.21      101  |   -0.72 2451 |   +0.94  620 |   -6.35 2186 |  Central Ark.
1489  James Morrow              =  +0.21      170  |   +0.32 1325 |   -0.11 1791 |   -8.44 2375 |  Jacksonville
1490  Christian Alston          =  +0.21      168  |   +0.99  708 |   -0.78 2510 |   -1.28 1703 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Edward Onyia              =  +0.21      169  |   -0.25 1964 |   +0.46 1100 |   -1.17 1683 |  Marist
1492  Cal Liston                =  +0.21      106  |   +0.26 1389 |   -0.05 1703 |   +1.68 1428 |  VMI
1493  Jackson Hicke             =  +0.21      334  |   -0.28 1997 |   +0.49 1070 |   +0.01 1568 |  Princeton
1494  James O'Donnell           =  +0.21      127  |   -0.49 2232 |   +0.69  846 |   -0.00 1575 |  Portland
1495  Cooper Haynes             =  +0.20       85  |   +0.02 1642 |   +0.18 1425 |   +1.83 1410 |  Belmont
1496  Kylan Howze               =  +0.20      192  |   -0.14 1833 |   +0.34 1235 |   +5.71 1060 |  Old Dominion
1497  Jarne Elouna Eyenga       =  +0.20      135  |   +1.25  535 |   -1.05 2734 |   +0.48 1527 |  Rice
1498  Ty Pence                  =  +0.20      184  |   -0.40 2132 |   +0.60  941 |   +6.28  998 |  Akron
1499  Jalen Lyn                 =  +0.20      176  |   +0.52 1109 |   -0.32 2038 |   -3.67 1950 |  Little Rock
1500  Christian Jones           =  +0.20      217  |   +0.25 1397 |   -0.05 1709 |  +12.69  533 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Demar Burton              =  +0.20      148  |   +0.70  932 |   -0.50 2241 |  -16.73 2932 |  Eastern Ill.
1502  Preston Turner            =  +0.20      138  |   -1.17 2806 |   +1.37  356 |   -1.49 1727 |  UTSA
1503  Danny Carbuccia           =  +0.20      255  |   -1.16 2801 |   +1.36  361 |   +1.06 1469 |  Massachusetts
1504  Alex Atkinson             =  +0.20      129  |   -1.35 2925 |   +1.55  254 |   +5.05 1116 |  Towson
1505  Jack Graham               =  +0.19      274  |   -0.40 2130 |   +0.59  953 |   -1.61 1741 |  Marist
1506  Matt Mayock               =  +0.19      283  |   +1.08  636 |   -0.89 2600 |   -2.56 1844 |  American
1507  Ognjen Stankovic          =  +0.19      263  |   -0.44 2181 |   +0.63  905 |   -4.42 2022 |  Manhattan
1508  Connor Teasley            =  +0.19      108  |   -0.11 1786 |   +0.30 1293 |  -12.54 2710 |  Bethune-Cookman
1509  Hamad Mousa               =  +0.19      229  |   +0.70  938 |   -0.51 2250 |   -8.27 2357 |  Cal Poly
1510  Cooper Noard              =  +0.19      264  |   +1.34  484 |   -1.15 2819 |   -1.12 1677 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Deke Cooper Jr            =  +0.18      171  |   +0.61 1034 |   -0.42 2147 |   +1.38 1446 |  Army West Point
1512  Anthony Parker            =  +0.18      261  |   -0.53 2270 |   +0.71  832 |   -1.67 1746 |  Delaware St.
1513  Isaiah Miranda            =  +0.18       83  |   -0.14 1832 |   +0.32 1266 |  -10.94 2592 |  Grambling
1514  Eric Parnell              =  +0.18      123  |   +0.68  958 |   -0.50 2245 |   +3.38 1278 |  Georgia St.
1515  Jack Browder              =  +0.18       94  |   +0.81  849 |   -0.63 2385 |   +0.70 1502 |  Campbell
1516  Oskar Stumer              =  +0.17      288  |   +0.13 1528 |   +0.04 1592 |   -3.47 1930 |  Denver
1517  Cameron Holmes            =  +0.17      157  |   +0.41 1221 |   -0.24 1941 |   +9.46  756 |  Arizona
1518  Makuei Riek               =  +0.17      254  |   -0.51 2254 |   +0.68  857 |   +1.77 1415 |  Evansville
1519  Reese Miller              =  +0.17      246  |   -0.57 2314 |   +0.74  796 |   +5.53 1075 |  UTEP
1520  Jordan Marsh              =  +0.17      149  |   +0.36 1274 |   -0.19 1888 |   -0.10 1586 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Chidi Chiakwelu           =  +0.17      204  |   +0.06 1604 |   +0.11 1515 |   -6.75 2219 |  Presbyterian
1522  Elidjah Savane            =  +0.16      212  |   -1.06 2721 |   +1.22  431 |   -0.57 1625 |  Ga. Southern
1523  Josh Smith                =  +0.16      206  |   +0.62 1014 |   -0.46 2184 |   -5.69 2127 |  Southern Ind.
1524  Lucas Toukam              =  +0.16      242  |   +0.23 1412 |   -0.07 1743 |   -6.71 2214 |  Northern Ariz.
1525  Tanner Hayhurst           =  +0.16      225  |   -0.73 2458 |   +0.89  661 |   +3.20 1295 |  Western Mich.
1526  Dylan Benner              =  +0.16      180  |   +0.27 1377 |   -0.11 1793 |   -2.29 1813 |  Army West Point
1527  Blake Nettles             =  +0.16      111  |   +0.23 1420 |   -0.07 1733 |  -11.86 2659 |  Jackson St.
1528  Karter Knox               =  +0.16      264  |   +0.44 1185 |   -0.29 1990 |   +2.50 1344 |  Louisville
1529  Luke Isaak                =  +0.16       84  |   -0.48 2225 |   +0.64  902 |   +5.71 1059 |  UC Irvine
1530  Mantas Kocanas            =  +0.15      103  |   +0.33 1319 |   -0.17 1864 |   +5.04 1118 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Ne'quan Brown             =  +0.15      207  |   +0.70  936 |   -0.54 2286 |   -2.15 1796 |  Green Bay
1532  Anthony Pacciarelli       =  +0.15       75  |   +0.21 1442 |   -0.06 1713 |   +0.50 1523 |  Manhattan
1533  Julius Price              =  +0.15      357  |   +0.43 1195 |   -0.28 1983 |   +5.24 1101 |  Stanford
1534  Marcus McDonald           =  +0.15      139  |   -0.06 1721 |   +0.21 1391 |   -9.88 2507 |  LSU New Orleans
1535  Jayden Fort               =  +0.15       80  |   +1.52  386 |   -1.37 2960 |   +2.66 1330 |  Charlotte
1536  Del Jones                 =  +0.15       98  |   -0.90 2584 |   +1.05  549 |   +9.00  793 |  Seton Hall
1537  Jefferson McLamb          =  +0.15      195  |   -0.07 1745 |   +0.22 1384 |   -2.48 1836 |  Charleston So.
1538  Kanye Clary               =  +0.15       89  |   +0.11 1550 |   +0.03 1609 |   +3.48 1268 |  Oklahoma St.
1539  Cauã Pacheco              =  +0.14      210  |   -0.33 2055 |   +0.47 1085 |   -2.78 1864 |  Troy
1540  Freddie Dilione V         =  +0.14      195  |   -1.81 3135 |   +1.96  119 |   +5.74 1056 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Ryan Blount               =  +0.14      194  |   +0.15 1506 |   -0.00 1642 |   -0.28 1599 |  Tulane
1542  Kany Musungay Tchanda     =  +0.14      125  |   +0.67  965 |   -0.53 2272 |   -3.05 1892 |  Longwood
1543  Josh Hayes                =  +0.14      149  |   -0.94 2616 |   +1.08  526 |   -1.92 1770 |  Tarleton St.
1544  Devyn Martin              =  +0.14       93  |   -0.20 1905 |   +0.34 1248 |   -1.38 1713 |  Lipscomb
1545  Madison Durr              =  +0.14      249  |   -0.21 1918 |   +0.34 1239 |   -9.95 2515 |  Monmouth
1546  Chance Trujillo           =  +0.13      256  |   -0.72 2445 |   +0.85  700 |   +0.78 1494 |  Hawaii
1547  Ali Diouf                 =  +0.13      103  |   +1.05  662 |   -0.91 2620 |   -3.82 1966 |  Quinnipiac
1548  Brennan Miller            =  +0.13      219  |   +0.53 1105 |   -0.39 2111 |   -4.20 2004 |  SIUE
1549  Akir Souare               =  +0.13      139  |   -0.21 1927 |   +0.34 1240 |   +8.42  830 |  Pittsburgh
1550  Samuel Dada               =  +0.13      131  |   +0.91  772 |   -0.77 2508 |   -2.51 1839 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Dontae Russo-Nance        =  +0.13      144  |   -0.51 2252 |   +0.64  896 |   +6.17 1016 |  Pepperdine
1552  Jackson Cooper            =  +0.13      228  |   -0.31 2037 |   +0.45 1113 |   +0.00 1571 |  Indiana St.
1553  Billy Smith               =  +0.13      277  |   +1.08  631 |   -0.96 2671 |   +0.47 1529 |  IU Indy
1554  Roddy Gayle Jr.           =  +0.12      256  |   -0.01 1682 |   +0.14 1482 |   +1.07 1466 |  Michigan
1555  Dallis Dillard            =  +0.12      147  |   +0.27 1385 |   -0.15 1831 |   -2.70 1855 |  Temple
1556  David Torresani           =  +0.12      107  |   -1.46 2987 |   +1.58  241 |   +9.42  762 |  San Diego St.
1557  Katrelle Harmon           =  +0.12      205  |   +0.16 1486 |   -0.05 1695 |   +4.01 1216 |  Creighton
1558  Joe Sayler                =  +0.12      263  |   +0.55 1088 |   -0.43 2152 |   +3.93 1223 |  South Dakota St.
1559  Chris Uwayo Jr            =  +0.12      108  |   -0.50 2247 |   +0.62  928 |   +0.00 1572 |  UTRGV
1560  Levi Ball                 =  +0.11      199  |   -0.57 2313 |   +0.68  850 |   +5.43 1084 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Quintero Barnett          =  +0.11      284  |   -0.38 2107 |   +0.49 1069 |   -1.48 1724 |  Middle Tenn.
1562  Gavin Headings            =  +0.11      115  |   +0.34 1297 |   -0.23 1925 |   -4.83 2051 |  Cleveland St.
1563  Madden Collins            =  +0.11      332  |   +1.60  349 |   -1.49 3026 |   -3.28 1913 |  American
1564  Didier Maleng             =  +0.11       78  |   -0.22 1942 |   +0.33 1254 |   -5.12 2081 |  Southern Ind.
1565  Ethan Sabec               =  +0.10       85  |   -0.37 2103 |   +0.48 1075 |   +0.92 1482 |  Princeton
1566  Riley Massey              =  +0.10      331  |   +1.01  697 |   -0.90 2612 |   -5.05 2073 |  North Dakota St.
1567  Jake Davis                =  +0.10      120  |   -1.11 2756 |   +1.21  436 |   -6.00 2155 |  Cal Poly
1568  Austin Williford          =  +0.10      210  |   -0.80 2517 |   +0.90  646 |   +5.53 1074 |  Saint Joseph's
1569  B.B. Knight               =  +0.10       83  |   -0.22 1937 |   +0.32 1274 |   -1.51 1730 |  UTRGV
1570  BJ Omot                   =  +0.10      175  |   -0.23 1951 |   +0.33 1250 |   -3.44 1927 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Izzy Miles                =  +0.10       94  |   +0.01 1648 |   +0.08 1546 |   -6.79 2223 |  Northwestern St.
1572  Antoine Lorick III        =  +0.10      193  |   -0.20 1903 |   +0.29 1300 |   -5.02 2068 |  Buffalo
1573  Bradyn Hubbard            =  +0.09      175  |   +1.20  562 |   -1.10 2778 |   -4.16 1996 |  Little Rock
1574  Ty'Reek Coleman           =  +0.09      141  |   +0.61 1033 |   -0.51 2254 |  +10.31  699 |  Iowa
1575  Tyran Mason               =  +0.09      266  |   -0.32 2043 |   +0.41 1163 |   +0.77 1495 |  ETSU
1576  Kent Jackson              =  +0.09      266  |   -0.48 2229 |   +0.58  974 |   -6.47 2200 |  North Florida
1577  Jaheem Webber             =  +0.09      190  |   -0.03 1692 |   +0.12 1509 |   +4.95 1126 |  Southern Ill.
1578  Elhadji Diallo            =  +0.09      133  |   -1.70 3095 |   +1.78  161 |   +0.07 1563 |  UMass Lowell
1579  Shawn Simmons II          =  +0.09       83  |   +0.13 1524 |   -0.04 1693 |   +4.91 1130 |  Houston Christian
1580  Justin Houser             =  +0.08      173  |   -0.16 1859 |   +0.25 1354 |   -3.63 1945 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Lincoln Goodwin           =  +0.08      290  |   +1.58  358 |   -1.50 3032 |   +3.32 1282 |  Kansas City
1582  Jackson Holcombe          =  +0.08      244  |   -0.51 2250 |   +0.58  967 |   +1.65 1429 |  Utah
1583  Tony Williams             =  +0.08      266  |   -0.04 1704 |   +0.11 1510 |   +0.46 1531 |  Fairfield
1584  Xander Pintelon           =  +0.08      168  |   -0.38 2113 |   +0.46 1094 |   +6.97  942 |  Wake Forest
1585  Jacob Meyer               =  +0.08      349  |   -0.11 1788 |   +0.18 1421 |   +2.27 1370 |  Georgia St.
1586  Colin Hardrick            =  +0.08      171  |   +0.47 1156 |   -0.40 2117 |   +1.20 1457 |  NIU
1587  Greg Jones                =  +0.08      239  |   +0.37 1266 |   -0.29 2002 |   -2.75 1860 |  American
1588  Tyler Nelson              =  +0.07      235  |   +1.66  321 |   -1.58 3062 |   +5.83 1045 |  UNCW
1589  CJ Happy                  =  +0.07      117  |   -0.61 2354 |   +0.68  854 |   +0.99 1475 |  Princeton
1590  Rashaad Williams          =  +0.07      194  |   +0.34 1302 |   -0.27 1968 |   +0.81 1490 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Eli Pippins               =  +0.07      253  |   -0.38 2111 |   +0.45 1104 |  -19.49 3027 |  Mississippi Val.
1592  MJ Williams               =  +0.07      268  |   +1.08  633 |   -1.01 2705 |   -0.87 1653 |  Longwood
1593  Dalton Scantlebury        =  +0.07      129  |   +0.11 1551 |   -0.04 1691 |   +0.90 1483 |  Penn
1594  Courtland Muldrew         =  +0.07      114  |   -0.20 1898 |   +0.26 1332 |  +10.12  711 |  Georgia Tech
1595  Josh Reed                 =  +0.07      270  |   +0.31 1332 |   -0.25 1946 |   +5.75 1054 |  Penn St.
1596  Nyk Lewis                 =  +0.07      251  |   +0.67  968 |   -0.60 2356 |   +6.89  949 |  VCU
1597  Arterio Morris            =  +0.07      177  |   -0.43 2169 |   +0.50 1054 |   -2.26 1810 |  Tennessee St.
1598  Elijah Hulsewe            =  +0.07       77  |   +0.30 1350 |   -0.24 1938 |   +7.83  877 |  UCF
1599  Tristan Thompson          =  +0.07      260  |   -1.37 2937 |   +1.43  310 |   -5.16 2087 |  Coastal Carolina
1600  Noah Pagotto              =  +0.07      321  |   -0.30 2027 |   +0.37 1203 |   -2.87 1873 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Khani Rooths              =  +0.07      214  |   -0.69 2422 |   +0.75  785 |   +6.58  971 |  Oklahoma
1602  Jabri Fitzpatrick         =  +0.06      226  |   +0.54 1095 |   -0.47 2212 |   +0.34 1550 |  Eastern Mich.
1603  Myles Blackley            =  +0.06      217  |   -0.83 2533 |   +0.90  658 |   -3.23 1909 |  New Hampshire
1604  Kaden Tate                =  +0.06      173  |   -1.65 3076 |   +1.72  183 |   -6.22 2177 |  North Dakota St.
1605  Ryan Agarwal              =  +0.06      224  |   -0.44 2172 |   +0.50 1058 |   +2.32 1365 |  Loyola Chicago
1606  Gioacchino Panzini        =  +0.06      119  |   -0.45 2195 |   +0.51 1038 |   +3.04 1310 |  Cornell
1607  Ethan Kizer               =  +0.06      101  |   +0.16 1491 |   -0.10 1780 |   +0.67 1506 |  South Dakota
1608  Josh Harris               =  +0.06      241  |   +0.68  963 |   -0.62 2369 |   +3.28 1287 |  Fla. Atlantic
1609  Ivan Juric                =  +0.05      277  |   +0.11 1557 |   -0.06 1716 |   +5.63 1068 |  Penn St.
1610  Amir Taylor               =  +0.05      218  |   -0.21 1922 |   +0.26 1340 |   +3.29 1286 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Louis Hutchinson          =  +0.05      125  |   -0.21 1921 |   +0.26 1343 |   -9.27 2447 |  West Ga.
1612  Baboucarr Njie            =  +0.05      153  |   -0.08 1748 |   +0.12 1498 |   -0.65 1632 |  Temple
1613  Thomas Allard             =  +0.05      271  |   +1.08  638 |   -1.03 2719 |   +6.79  959 |  Penn St.
1614  AJ Abrams                 =  +0.05      193  |   -0.33 2054 |   +0.38 1199 |  -19.71 3030 |  Mississippi Val.
1615  Mitchell Taylor           =  +0.05      189  |   -0.70 2428 |   +0.74  795 |   -2.33 1817 |  South Carolina St.
1616  Tiger Cuff                =  +0.04       83  |   -0.52 2264 |   +0.57  981 |   +1.88 1407 |  Hawaii
1617  Assane Diop               =  +0.04      293  |   +1.32  499 |   -1.28 2904 |   +2.24 1375 |  Kansas City
1618  Alton Hamilton IV         =  +0.04      267  |   -0.46 2200 |   +0.50 1056 |  -10.98 2597 |  Eastern Wash.
1619  Brendan Coyle             =  +0.04      348  |   -0.11 1795 |   +0.15 1466 |   +2.33 1363 |  Siena
1620  Jonathan Moss             =  +0.04      128  |   -0.60 2346 |   +0.64  897 |   -1.58 1735 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Diego Garavaglia          =  +0.03       89  |   +0.56 1074 |   -0.53 2267 |   +9.90  727 |  Rutgers
1622  RJ Greer                  =  +0.03      140  |   +0.86  810 |   -0.83 2556 |   -3.73 1956 |  UNC Greensboro
1623  Wyatt DeGraaf             =  +0.03      106  |   +0.13 1536 |   -0.09 1771 |   -0.45 1614 |  Brown
1624  Jameel Morris             =  +0.03      196  |   -0.20 1912 |   +0.24 1367 |  -12.09 2677 |  Bethune-Cookman
1625  Will McClendon            =  +0.03      220  |   +0.80  856 |   -0.77 2501 |   +2.78 1325 |  Pepperdine
1626  Bowyn Beatty              =  +0.03      112  |   +0.51 1122 |   -0.48 2223 |   -2.18 1802 |  La Salle
1627  Dylan Bordon              =  +0.03      304  |   -0.33 2056 |   +0.35 1226 |   +3.01 1313 |  San Francisco
1628  Isaiah Manning            =  +0.02      158  |   -0.43 2171 |   +0.46 1098 |   -3.00 1887 |  Western Caro.
1629  Will Lovings-Watts        =  +0.02      255  |   +0.97  720 |   -0.94 2658 |   -8.50 2384 |  Chicago St.
1630  Brandon Ivery             =  +0.02       81  |   -0.83 2531 |   +0.85  697 |   +3.14 1303 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Brandon Hall              =  +0.02       75  |   +0.24 1407 |   -0.22 1915 |   +4.33 1191 |  Duquesne
1632  Aeneas Alexander          =  +0.02      184  |   -0.57 2312 |   +0.59  960 |   +3.22 1292 |  North Texas
1633  Deng Garang               =  +0.02       84  |   +0.77  874 |   -0.75 2486 |   +1.05 1472 |  Illinois St.
1634  Chaze Harris              =  +0.01      194  |   +0.88  788 |   -0.87 2587 |   +4.16 1207 |  Charlotte
1635  Tyler Wagner              =  +0.01      146  |   -0.51 2253 |   +0.52 1031 |   -2.98 1884 |  North Dakota
1636  Mister Dean               =  +0.01       78  |   -0.16 1853 |   +0.17 1439 |   -1.58 1736 |  UCF
1637  Jaiden Martin             =  +0.01      178  |   +0.61 1028 |   -0.60 2355 |   -0.18 1592 |  Eastern Mich.
1638  Je'Shawn Stevenson        =  +0.01      295  |   +0.27 1384 |   -0.26 1960 |   +1.84 1409 |  North Texas
1639  Tom House                 =  +0.01      267  |   +0.73  908 |   -0.72 2454 |   +4.64 1156 |  Furman
1640  Cian Medley               =  +0.00      350  |   -0.64 2377 |   +0.64  895 |   +1.71 1422 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Denis Badalau             =  +0.00       85  |   -0.47 2207 |   +0.47 1087 |   +3.30 1284 |  Towson
1642  EESHER.SINGH.SARAI        =  +0.00      126  |   +0.45 1178 |   -0.45 2167 |   -8.52 2386 |  Winthrop
1643  Dillon Tingler            =  +0.00      161  |   -0.25 1970 |   +0.26 1346 |   -1.47 1722 |  Drexel
1644  Bradey Henige             =  +0.00      246  |   +1.18  571 |   -1.18 2832 |   +1.29 1450 |  Fresno St.
1645  Tyler Kropp               =  -0.00      183  |   -0.96 2638 |   +0.96  604 |   -3.93 1973 |  Washington St.
1646  Markus Maxwell-Grimes     =  -0.00      105  |   +0.44 1192 |   -0.44 2163 |   -7.28 2267 |  Mercyhurst
1647  Latief Lorenzano-White    =  -0.00      236  |   -0.08 1760 |   +0.08 1547 |   -1.98 1779 |  Drexel
1648  Brice Dessert             =  -0.01      181  |   +0.06 1608 |   -0.06 1725 |  +12.26  567 |  LSU
1649  Phat Phat Brooks          =  -0.01      292  |   +1.00  699 |   -1.01 2701 |   -5.78 2137 |  Central Mich.
1650  Javion Guy-King           =  -0.01      157  |   -0.59 2333 |   +0.58  966 |   -2.31 1816 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  TJ Burch                  =  -0.01      187  |   -0.41 2136 |   +0.39 1175 |   +0.90 1484 |  Utah
1652  Mikah Ballew              =  -0.01      248  |   +0.57 1071 |   -0.59 2333 |   -3.16 1900 |  CSUN
1653  Liam McChesney            =  -0.01      184  |   +0.35 1288 |   -0.36 2082 |   -4.98 2065 |  Manhattan
1654  Jarred Hall               =  -0.01      135  |   +0.71  930 |   -0.72 2452 |   -1.46 1721 |  Middle Tenn.
1655  Cole Crissman             =  -0.01       88  |   -0.93 2615 |   +0.92  635 |   -1.85 1767 |  Ga. Southern
1656  Maki Johnson              =  -0.02      200  |   +1.44  426 |   -1.45 2996 |   +1.68 1426 |  ETSU
1657  Samuel Hincapie           =  -0.02      264  |   -0.20 1901 |   +0.18 1429 |   -1.28 1701 |  North Dakota
1658  Jaden Johnson             =  -0.02      240  |   +1.54  375 |   -1.56 3052 |   -1.02 1669 |  La Salle
1659  Adrian Shackleton         =  -0.02      182  |   -0.23 1949 |   +0.21 1394 |   -3.48 1932 |  Tarleton St.
1660  Tayeshaun Smith           =  -0.02      123  |   -0.62 2362 |   +0.59  955 |   -4.17 2001 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Max Majerle               =  -0.03      144  |   +1.34  483 |   -1.37 2957 |   -9.80 2498 |  Northern Ariz.
1662  Eian Elmer                =  -0.03      206  |   -0.45 2194 |   +0.42 1142 |   +3.90 1229 |  Wisconsin
1663  Sasa Ciani                =  -0.03      111  |   -0.10 1784 |   +0.07 1554 |   -7.93 2333 |  Sacramento St.
1664  Christopher Parker        =  -0.03      159  |   -1.20 2830 |   +1.17  472 |   -4.53 2028 |  South Carolina St.
1665  Maximo Adams              =  -0.03      217  |   -0.97 2653 |   +0.94  618 |   +4.25 1200 |  North Carolina
1666  Charlie Dimmock           =  -0.04       97  |   -0.33 2050 |   +0.29 1305 |   -5.72 2130 |  Denver
1667  Youssouf Singare          =  -0.04      170  |   -1.06 2720 |   +1.02  566 |  -21.52 3085 |  Wagner
1668  Chudi Dioramma            =  -0.04      160  |   +0.06 1606 |   -0.10 1774 |   +2.48 1346 |  CSU Bakersfield
1669  Jasraj Gill               =  -0.04      281  |   +0.23 1417 |   -0.27 1972 |   -2.34 1819 |  Lafayette
1670  Quentin Heady             =  -0.04      132  |   +1.31  506 |   -1.35 2945 |   -9.89 2510 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Julian Bowie              =  -0.04      170  |   +1.20  561 |   -1.24 2886 |   +2.43 1351 |  Boise St.
1672  Kedrick Curtis            =  -0.04      263  |   +1.58  353 |   -1.63 3083 |   -1.96 1777 |  Sacred Heart
1673  Terry Coner Jr.           =  -0.04      314  |   +0.36 1280 |   -0.40 2121 |   -1.69 1750 |  California Baptist
1674  Isaiah Walter             =  -0.04      280  |   +0.17 1476 |   -0.22 1914 |   -1.77 1760 |  UMass Lowell
1675  Luka Toews                =  -0.04      204  |   -0.40 2131 |   +0.36 1218 |   +4.46 1175 |  Furman
1676  Micah Smith               =  -0.05      154  |   -0.16 1849 |   +0.11 1512 |   -5.24 2093 |  West Ga.
1677  Jack Payne                =  -0.05      312  |   -0.18 1883 |   +0.14 1476 |   -6.32 2183 |  Long Beach St.
1678  Demetrius Lilley          =  -0.05      258  |   +0.06 1609 |   -0.10 1782 |   -1.19 1686 |  Binghamton
1679  Cam'Ron Fletcher          =  -0.05      185  |   -1.00 2672 |   +0.95  610 |  +11.90  595 |  High Point
1680  Trevor Manhertz           =  -0.05      124  |   +0.58 1055 |   -0.64 2388 |  +12.81  521 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Tyler Behrend             =  -0.05      163  |   +0.20 1448 |   -0.26 1958 |   +6.51  973 |  Grand Canyon
1682  Hudson Franz              =  -0.06      309  |   -0.44 2187 |   +0.39 1184 |   -4.79 2050 |  Maine
1683  Jaion Pitt                =  -0.06      272  |   -0.13 1807 |   +0.07 1565 |   +1.41 1441 |  Pacific
1684  Truman Claytor IV         =  -0.06      379  |   -0.80 2511 |   +0.74  794 |   -1.32 1709 |  Ga. Southern
1685  Sasha Savkov              =  -0.06      270  |   -0.44 2176 |   +0.38 1193 |   +2.63 1333 |  UT Martin
1686  TJ Robinson               =  -0.06      195  |   -0.14 1826 |   +0.08 1551 |   -1.20 1689 |  Longwood
1687  Abdou Toure               =  -0.06      111  |   +0.08 1579 |   -0.15 1832 |  +12.11  577 |  Arkansas
1688  Caleb Hollenbeck          =  -0.06      198  |   +1.15  596 |   -1.21 2858 |   +3.84 1231 |  Tennessee Tech
1689  Zsombor Maronka           =  -0.06      119  |   +1.01  693 |   -1.07 2757 |  +11.03  647 |  St. John's (NY)
1690  Cade Kelderman            =  -0.07      351  |   +0.27 1383 |   -0.33 2042 |   -2.17 1800 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Mayar Wol                 =  -0.07       81  |   -0.77 2486 |   +0.71  834 |   +9.60  745 |  Seton Hall
1692  Eric Acker                =  -0.07      339  |   -0.20 1913 |   +0.14 1481 |   -4.26 2008 |  Northern Ky.
1693  Takai Simpkins            =  -0.07      223  |   +0.85  817 |   -0.92 2628 |   -8.03 2343 |  Lipscomb
1694  Liutauras Lelevicius      =  -0.07      258  |   +0.25 1402 |   -0.32 2028 |   +3.12 1306 |  Clemson
1695  Eli Sancomb               =  -0.07      259  |   +0.71  920 |   -0.78 2513 |   +0.38 1544 |  Liberty
1696  Clayton Parker            =  -0.07      249  |   +1.63  336 |   -1.71 3108 |   -7.31 2272 |  Morehead St.
1697  Michael Walz              =  -0.07      187  |   -0.66 2403 |   +0.59  962 |   +4.37 1184 |  Charlotte
1698  Victor Valdes             =  -0.08      246  |   +0.17 1480 |   -0.24 1944 |   +3.64 1245 |  Georgia Tech
1699  Kareem Thomas             =  -0.08       78  |   -1.82 3138 |   +1.74  178 |  +11.91  594 |  Seton Hall
1700  Roger Fabrega Urpina      =  -0.08      294  |   +0.83  837 |   -0.91 2614 |   +2.46 1350 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Mert Kocagozoglu          =  -0.08      127  |   +0.76  886 |   -0.84 2566 |   -7.79 2320 |  Bucknell
1702  Mason Ritter              =  -0.08      263  |   +0.39 1240 |   -0.47 2214 |   +3.97 1217 |  Columbia
1703  Ramel Bethea              =  -0.08       85  |   -0.50 2242 |   +0.42 1147 |   -5.24 2094 |  The Citadel
1704  Bryson Wilson             =  -0.08      124  |   -0.47 2215 |   +0.39 1179 |   -5.83 2140 |  Saint Peter's
1705  Ryan Sabol                =  -0.09       87  |   +0.15 1504 |   -0.23 1935 |   +9.22  770 |  Providence
1706  Jeremiah Jenkins          =  -0.09      342  |   -0.09 1767 |   +0.00 1632 |   -1.68 1748 |  Brown
1707  Carter Bjerke             =  -0.09      311  |   +0.28 1367 |   -0.37 2088 |   +2.08 1388 |  St. Thomas (MN)
1708  Collin O'Connor           =  -0.09      123  |   +0.14 1513 |   -0.23 1933 |   +1.70 1423 |  Stony Brook
1709  Camden Cerese             =  -0.09       78  |   -0.32 2045 |   +0.23 1375 |   -5.04 2071 |  Southern Miss.
1710  Timotej Malovec           =  -0.09      206  |   +0.79  860 |   -0.88 2595 |   -4.85 2052 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Nate Guerengomba          =  -0.10      117  |   +0.39 1243 |   -0.49 2227 |   -7.83 2321 |  Quinnipiac
1712  Dean Shepherd             =  -0.10      130  |   -0.02 1690 |   -0.07 1747 |   +0.62 1515 |  Delaware St.
1713  Chuck Love III            =  -0.10      179  |   -0.06 1734 |   -0.04 1690 |   -6.21 2176 |  Austin Peay
1714  Trey Harris III           =  -0.10      154  |   +0.16 1489 |   -0.26 1967 |   -3.39 1920 |  Tarleton St.
1715  Carson Johnson            =  -0.10      384  |   -0.18 1878 |   +0.07 1557 |   -4.07 1990 |  Denver
1716  BJ Ward                   =  -0.10      274  |   +0.33 1311 |   -0.44 2158 |   -0.98 1665 |  ETSU
1717  Youssouf Traore           =  -0.10      167  |   +1.01  695 |   -1.11 2785 |   +4.79 1141 |  UTEP
1718  Mier Panoam               =  -0.11      294  |   +0.69  949 |   -0.79 2524 |   -1.64 1744 |  UT Arlington
1719  Papa Amadou Kante         =  -0.11      145  |   +0.20 1454 |   -0.30 2016 |   -4.86 2053 |  Little Rock
1720  Christian King            =  -0.11      196  |   +0.58 1064 |   -0.69 2423 |   -4.25 2006 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jaden Slaughter           =  -0.11      212  |   +0.15 1501 |   -0.26 1962 |   -2.55 1841 |  Sacred Heart
1722  KK Robinson               =  -0.11      132  |   -0.31 2036 |   +0.20 1399 |   -7.30 2270 |  New Mexico St.
1723  James Graham              =  -0.11      241  |   -0.41 2135 |   +0.29 1299 |   -2.00 1783 |  Alabama A&M
1724  Alliou Fall               =  -0.11      144  |   -1.37 2936 |   +1.25  411 |   -0.22 1597 |  Iona
1725  Elías Pálsson             =  -0.12       82  |   +0.20 1452 |   -0.32 2029 |  -11.00 2598 |  Detroit Mercy
1726  Ashton Reynolds           =  -0.12      141  |   -0.32 2041 |   +0.20 1406 |   -6.96 2242 |  Central Conn. St.
1727  Tiefing Diawara           =  -0.12       97  |   +1.03  671 |   -1.15 2816 |   +6.24 1007 |  South Fla.
1728  Ricky Liburd              =  -0.12      200  |   +0.04 1622 |   -0.16 1853 |   +2.94 1319 |  Michigan
1729  Cameron Jackson           =  -0.12      157  |   +1.16  586 |   -1.29 2907 |   -1.78 1762 |  Radford
1730  Tahlan Pettway            =  -0.13      303  |   +1.59  351 |   -1.72 3112 |   +4.88 1131 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jaquan Womack             =  -0.13      264  |   +0.31 1336 |   -0.44 2161 |   +3.39 1277 |  Towson
1732  Sami Pissis               =  -0.13      228  |   +0.26 1388 |   -0.39 2108 |   -1.49 1726 |  Alabama A&M
1733  Dwayne Aristode           =  -0.13      122  |   +0.83  839 |   -0.96 2672 |   -2.30 1815 |  Oregon
1734  Louis OKeefe              =  -0.13      120  |   -1.29 2886 |   +1.15  484 |   -1.23 1693 |  Princeton
1735  Jack Medalie              =  -0.15      102  |   -0.62 2368 |   +0.48 1074 |   -9.75 2488 |  Stonehill
1736  Tyler Lundblade           =  -0.15      207  |   -0.76 2477 |   +0.62  933 |   +5.01 1121 |  Tennessee
1737  Isaiah Abraham            =  -0.15      262  |   +0.08 1589 |   -0.22 1921 |   -1.29 1704 |  Kansas St.
1738  Amaree Abram              =  -0.15      247  |   -0.93 2607 |   +0.78  768 |   -2.41 1828 |  Drexel
1739  Hayden Johns              =  -0.15      183  |   -0.42 2156 |   +0.27 1320 |   -5.64 2124 |  Vermont
1740  Noah Williams             =  -0.15      159  |   -1.33 2913 |   +1.18  463 |   -4.56 2034 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Zaxton King               =  -0.15      123  |   -1.47 2994 |   +1.32  375 |   +0.97 1476 |  Illinois St.
1742  Jackson Paveletzke        =  -0.15      269  |   +0.36 1276 |   -0.51 2253 |   +2.68 1328 |  Ohio
1743  Anthony Ruffolo           =  -0.15      339  |   +0.02 1643 |   -0.17 1867 |   -0.67 1634 |  Charleston So.
1744  Aliou Maiga               =  -0.16      103  |   +0.25 1394 |   -0.41 2135 |   +5.02 1120 |  Arkansas St.
1745  Sebastian Akins           =  -0.16      228  |   -0.51 2255 |   +0.35 1224 |   -3.16 1902 |  Washington St.
1746  Josh Ahayere              =  -0.16      246  |   +0.91  771 |   -1.07 2753 |   -3.01 1890 |  Colgate
1747  Jaxson Terry              =  -0.16      111  |   +0.69  941 |   -0.86 2570 |   -1.19 1687 |  Boston U.
1748  Francis Chukwudebelu      =  -0.16       86  |   -0.45 2193 |   +0.29 1306 |   +1.90 1404 |  Santa Clara
1749  Mikey Williams            =  -0.16       99  |   -1.41 2955 |   +1.25  418 |   -7.58 2302 |  Sacramento St.
1750  Justin Moore              =  -0.16      290  |   -0.42 2146 |   +0.25 1348 |   -6.81 2226 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Anthony Robinson          =  -0.17      216  |   +1.18  569 |   -1.35 2944 |   +2.21 1379 |  Pepperdine
1752  Stephen Williams          =  -0.17      251  |   +0.89  785 |   -1.05 2742 |   +1.16 1462 |  South Alabama
1753  Ogbe Uagboe               =  -0.17      151  |   -0.22 1941 |   +0.05 1582 |   -5.24 2092 |  Cleveland St.
1754  Eli Wilborn               =  -0.17      168  |   -1.63 3065 |   +1.46  295 |   -2.88 1875 |  Merrimack
1755  Cameron Elwer             =  -0.17      191  |   +0.94  749 |   -1.11 2790 |   +4.53 1167 |  Furman
1756  Mathis Courbon            =  -0.17      115  |   -0.49 2241 |   +0.32 1264 |  +10.79  660 |  Murray St.
1757  Hudson Ward               =  -0.17      216  |   +1.09  626 |   -1.26 2896 |   -3.08 1897 |  Idaho
1758  Marshal Destremau         =  -0.17       80  |   -0.98 2656 |   +0.81  738 |   -8.74 2404 |  West Ga.
1759  Nehemiah Lawrence         =  -0.17      106  |   -0.80 2516 |   +0.63  912 |  -12.79 2720 |  Hampton
1760  Ja'Corey Lipkins          =  -0.17      225  |   -0.12 1802 |   -0.05 1710 |   -5.41 2105 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Ty Robinson               =  -0.18      179  |   -0.34 2068 |   +0.16 1451 |   -9.16 2439 |  Central Ark.
1762  Mari Jordan               =  -0.18      212  |   -0.40 2129 |   +0.22 1381 |  -12.10 2678 |  Bethune-Cookman
1763  Marcus Jackson            =  -0.18      106  |   -0.75 2467 |   +0.57  977 |   -7.31 2271 |  Mercyhurst
1764  George Natsvlishvili      =  -0.18      152  |   +0.51 1124 |   -0.69 2424 |   -3.17 1903 |  Winthrop
1765  EJ Walker                 =  -0.18      148  |   -0.06 1733 |   -0.12 1804 |   -3.75 1959 |  Western Ky.
1766  Emmanuel Stephen          =  -0.18       75  |   +0.36 1273 |   -0.54 2285 |   -5.16 2088 |  CSUN
1767  Eoin Dillon               =  -0.19      141  |   -0.42 2143 |   +0.23 1370 |   -2.55 1842 |  Belmont
1768  Sawyer Dotson             =  -0.19      121  |   -0.58 2318 |   +0.39 1174 |  -11.02 2600 |  Lipscomb
1769  Jase Butler               =  -0.19      380  |   +1.21  556 |   -1.40 2974 |   +0.57 1519 |  Colorado St.
1770  Ryan Kalambay             =  -0.19      123  |   -1.15 2792 |   +0.96  602 |   +2.25 1374 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Sash Gavalyugov           =  -0.19      228  |   +0.52 1119 |   -0.71 2439 |   +4.29 1197 |  Santa Clara
1772  Jasiah Jervis             =  -0.19      246  |   -0.64 2384 |   +0.45 1108 |   +8.12  851 |  Michigan St.
1773  Mynor Strong              =  -0.19      352  |   -0.30 2019 |   +0.11 1517 |   -1.78 1761 |  Toledo
1774  Declan Wucherpfennig      =  -0.19      255  |   -1.61 3060 |   +1.42  320 |   +2.30 1368 |  Fairfield
1775  Maksim Brnovic            =  -0.19      135  |   +0.40 1232 |   -0.59 2342 |   +6.92  947 |  Arizona
1776  Jamal Sumlin              =  -0.19      217  |   +0.43 1201 |   -0.62 2370 |   -1.58 1734 |  Kent St.
1777  KJ Martin Jr.             =  -0.19      197  |   +0.67  971 |   -0.86 2575 |   +2.83 1321 |  San Jose St.
1778  Josiah Johnson            =  -0.19      192  |   -0.66 2402 |   +0.47 1088 |   +1.24 1454 |  UC Irvine
1779  Ayden Johnson             =  -0.20      294  |   -0.03 1695 |   -0.17 1858 |   -3.01 1889 |  Merrimack
1780  Zamoku Weluche-Ume        =  -0.20       88  |   -0.26 1979 |   +0.07 1567 |   +0.42 1540 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Tyler Mason               =  -0.20      240  |   -0.93 2613 |   +0.74  799 |   -9.35 2452 |  N.C. Central
1782  Jayshayne Woodard         =  -0.20       95  |   -0.33 2061 |   +0.14 1478 |   +0.43 1538 |  East Carolina
1783  DeShawn Gory              =  -0.20      324  |   +0.32 1329 |   -0.51 2257 |  +13.16  497 |  Oregon St.
1784  Jaden Jackson             =  -0.20      357  |   +0.49 1143 |   -0.69 2430 |   +1.77 1417 |  Georgia St.
1785  Jah Hatchett              =  -0.20      282  |   -0.47 2210 |   +0.27 1326 |   -0.28 1600 |  Fairfield
1786  Ndewedo Newbury           =  -0.20      164  |   -0.94 2617 |   +0.74  801 |   +4.11 1210 |  San Francisco
1787  Jaylen Colon              =  -0.20      294  |   +0.24 1409 |   -0.44 2164 |   -2.28 1812 |  App State
1788  Terrell Wright            =  -0.20      155  |   -0.50 2245 |   +0.30 1297 |   -4.69 2040 |  UTRGV
1789  Colton Watson             =  -0.20       91  |   -0.34 2074 |   +0.14 1473 |   -3.51 1933 |  Lehigh
1790  Carmelo Adkins            =  -0.21      301  |   -0.11 1794 |   -0.09 1767 |   +1.86 1408 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jaylen Washington         =  -0.21      241  |   -0.62 2360 |   +0.41 1161 |   +2.65 1332 |  Western Mich.
1792  Almar Atlason             =  -0.21      194  |   +0.28 1369 |   -0.49 2226 |   +4.66 1154 |  Miami (OH)
1793  Gabriel Ferreira          =  -0.21      131  |   -1.26 2858 |   +1.05  555 |   -6.18 2173 |  Radford
1794  KC Ibekwe                 =  -0.21      172  |   -0.86 2550 |   +0.64  894 |   -2.57 1846 |  Portland St.
1795  Nate Malosa               =  -0.22      200  |   -1.45 2982 |   +1.24  424 |  -13.41 2764 |  Milwaukee
1796  Jed Miller                =  -0.22      226  |   +0.18 1472 |   -0.40 2123 |   -4.30 2012 |  Montana St.
1797  KC Ugwuakazi              =  -0.22      201  |   -0.79 2501 |   +0.57  980 |  -11.16 2613 |  Robert Morris
1798  Josiah Lawson             =  -0.23      189  |   -0.33 2060 |   +0.11 1516 |   +0.42 1539 |  Howard
1799  Braelon Green             =  -0.23      244  |   -0.43 2166 |   +0.20 1401 |   -0.49 1621 |  Eastern Mich.
1800  Marcus Overstreet         =  -0.23       82  |   -0.11 1790 |   -0.12 1807 |   -7.21 2263 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Sheridan Sharp            =  -0.23      272  |   -0.89 2578 |   +0.66  879 |  -10.16 2530 |  Nicholls
1802  Yoav Vitlem               =  -0.23      283  |   -1.22 2838 |   +0.99  590 |   +2.26 1373 |  San Francisco
1803  Aaron Gutman              =  -0.23      242  |   -0.47 2217 |   +0.24 1359 |   -1.30 1706 |  Evansville
1804  Ousmane Ndour             =  -0.23      169  |   -0.13 1820 |   -0.10 1784 |   +0.21 1555 |  North Texas
1805  Aiden Disu                =  -0.23      234  |   -0.79 2499 |   +0.56  995 |   +0.34 1549 |  Iona
1806  Ruey Ruey                 =  -0.23      250  |   -0.29 2014 |   +0.06 1576 |   -2.53 1840 |  Niagara
1807  Julian Adigun             =  -0.24       92  |   -0.19 1888 |   -0.05 1702 |  -10.49 2556 |  Harvard
1808  Kosy Akametu              =  -0.24      111  |   -0.57 2307 |   +0.33 1256 |   -6.13 2171 |  Iona
1809  AJ Casey                  =  -0.24      106  |   -0.13 1813 |   -0.11 1794 |   +0.86 1485 |  Evansville
1810  Alec Squires              =  -0.24      148  |   +0.18 1475 |   -0.42 2140 |   +3.45 1273 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Colt Langdon              =  -0.24      106  |   +0.07 1596 |   -0.31 2018 |   +1.89 1405 |  Marshall
1812  LJ Wells                  =  -0.24       92  |   +0.10 1566 |   -0.34 2051 |   +1.99 1394 |  Louisville
1813  Kareem Stagg              =  -0.24      200  |   +1.33  488 |   -1.58 3060 |   +2.03 1391 |  Georgia
1814  Osmar Garcia-Araujo       =  -0.24      115  |   -0.30 2024 |   +0.06 1578 |   -3.39 1921 |  Liberty
1815  Nick Jefferson            =  -0.25      268  |   +0.34 1305 |   -0.58 2328 |   -6.77 2220 |  Hofstra
1816  Trashaun Combs-Pierce     =  -0.25       87  |   -0.45 2197 |   +0.21 1396 |   -6.43 2195 |  Louisiana Tech
1817  Kheni Briggs              =  -0.25       76  |   -0.34 2072 |   +0.09 1527 |   -4.74 2044 |  New Haven
1818  Alessandro Perotti        =  -0.25      152  |   -0.96 2642 |   +0.71  827 |   -4.18 2003 |  USC Upstate
1819  Jasiah Cannady            =  -0.25      270  |   -0.83 2530 |   +0.58  971 |   -1.48 1725 |  UMass Lowell
1820  Mikhail Dulkay            =  -0.25      137  |   -0.90 2579 |   +0.64  893 |   -7.75 2317 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Aleks Szymczyk            =  -0.25       76  |   -0.32 2038 |   +0.06 1569 |   -1.04 1670 |  UC Davis
1822  Luka Skoric               =  -0.25      141  |   -0.95 2626 |   +0.70  838 |   +6.50  976 |  San Diego St.
1823  Julen Iturbe              =  -0.25      285  |   +0.08 1592 |   -0.33 2041 |   -3.47 1931 |  American
1824  Curtis Stinson Jr.        =  -0.25      235  |   -1.17 2803 |   +0.91  641 |   -7.84 2322 |  Cleveland St.
1825  Malek Gomma               =  -0.26      125  |   -0.51 2258 |   +0.26 1339 |   +0.64 1512 |  Utah
1826  Adante’ Holiman           =  -0.26      216  |   +0.75  888 |   -1.01 2706 |   +4.49 1174 |  Old Dominion
1827  Quincy Wadley             =  -0.26      107  |   +0.84  825 |   -1.10 2777 |   +3.52 1264 |  Oklahoma
1828  Tylon Chatman             =  -0.26      210  |   -1.01 2679 |   +0.75  788 |   -4.75 2047 |  UNC Asheville
1829  Owen Kelly                =  -0.26      290  |   -0.32 2044 |   +0.06 1574 |   -2.63 1852 |  Lafayette
1830  Malik Ferguson            =  -0.26      169  |   -0.57 2310 |   +0.30 1284 |  -19.82 3034 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Marvin McGhee IV          =  -0.27      140  |   +0.77  879 |   -1.04 2729 |   +7.33  915 |  UC Santa Barbara
1832  Filip Borovicanin         =  -0.27      280  |   -0.21 1925 |   -0.06 1728 |   +7.24  921 |  Xavier
1833  Marvin Christie III       =  -0.28       82  |   -0.87 2557 |   +0.59  957 |   -5.86 2143 |  Jacksonville St.
1834  EJ King                   =  -0.28       82  |   +0.67  964 |   -0.95 2663 |  -10.44 2551 |  North Ala.
1835  Tony Duckett              =  -0.28      201  |   -0.60 2344 |   +0.33 1261 |   -2.60 1849 |  UC Riverside
1836  Frederik Erichsen         =  -0.28      247  |   -0.89 2576 |   +0.61  935 |   -3.73 1957 |  Radford
1837  Anthony Gause             =  -0.28       88  |   -0.13 1819 |   -0.15 1837 |  -23.30 3132 |  Prairie View
1838  Quante Berry              =  -0.28      279  |   +0.59 1052 |   -0.87 2589 |   +4.77 1144 |  Lamar University
1839  Caleb Jones               =  -0.28      320  |   +2.03  191 |   -2.31 3234 |   -8.42 2374 |  Queens (NC)
1840  Dimitri Clerc             =  -0.29       83  |   -0.27 1987 |   -0.02 1663 |   -0.97 1663 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Deng Deng                 =  -0.29       86  |   -0.53 2269 |   +0.24 1360 |   -1.42 1719 |  Utah Valley
1842  Tristan Gross             =  -0.29      264  |   -0.61 2353 |   +0.32 1263 |   -3.64 1947 |  Radford
1843  Amar Hot                  =  -0.29      101  |   +0.53 1104 |   -0.82 2544 |  -11.48 2630 |  East Texas A&M
1844  Momo Nkugwa               =  -0.29      247  |   +0.66  979 |   -0.95 2662 |   -5.75 2133 |  Vermont
1845  Jacoby Hill               =  -0.29      247  |   -0.70 2434 |   +0.41 1157 |   +3.72 1240 |  Kennesaw St.
1846  Mikhail Pocknett          =  -0.29      185  |   -0.11 1785 |   -0.18 1873 |  -12.41 2697 |  Gardner-Webb
1847  Dace Pleasant             =  -0.29      152  |   -1.47 2991 |   +1.18  468 |  -10.50 2557 |  Omaha
1848  Alex Egbuonu              =  -0.29       98  |   +0.16 1498 |   -0.45 2174 |  +11.33  628 |  Marquette
1849  Josiah Dotzler            =  -0.29      294  |   +0.10 1562 |   -0.39 2113 |   -2.14 1795 |  South Dakota
1850  Saxton Simley             =  -0.29      127  |   +0.20 1457 |   -0.49 2230 |   +1.99 1392 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Stevie Elam               =  -0.29      183  |   +0.34 1307 |   -0.63 2384 |   +4.15 1208 |  Miami (OH)
1852  Cole McCormick            =  -0.29      160  |   -0.19 1897 |   -0.10 1783 |   -9.66 2479 |  Central Ark.
1853  Lazerek Houston           =  -0.30      294  |   +1.11  617 |   -1.41 2980 |   -3.94 1975 |  Washington St.
1854  RJ Nance                  =  -0.30      199  |   -1.18 2814 |   +0.88  670 |   -4.02 1985 |  Portland
1855  Jack Daugherty            =  -0.30       84  |   -0.30 2023 |   +0.00 1637 |   -2.06 1789 |  NIU
1856  Pape N'Diaye              =  -0.30      122  |   -1.02 2687 |   +0.72  821 |   -4.61 2037 |  Kansas St.
1857  Daniel Rouzan             =  -0.30      137  |   +0.61 1027 |   -0.91 2619 |  -14.15 2805 |  Bethune-Cookman
1858  Tey Barbour               =  -0.30      265  |   +0.17 1485 |   -0.47 2191 |   -7.76 2318 |  Harvard
1859  Dean Hogans               =  -0.30      122  |   +0.02 1646 |   -0.32 2027 |   -4.93 2063 |  American
1860  Drew Fuquay               =  -0.30      149  |   -1.11 2753 |   +0.80  740 |   -7.61 2307 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Cameron Ward              =  -0.31      190  |   +0.15 1505 |   -0.45 2178 |   +7.32  916 |  Michigan St.
1862  Jovan Jester Jr.          =  -0.31      220  |   -0.14 1830 |   -0.17 1861 |   +0.50 1522 |  UC Irvine
1863  Makhai Valentine          =  -0.31      215  |   -0.20 1904 |   -0.11 1795 |   +9.70  738 |  George Mason
1864  Zach Howell               =  -0.31      254  |   +0.75  891 |   -1.06 2748 |   +1.49 1437 |  Bowling Green
1865  Jack Karasinski           =  -0.31      196  |   +0.19 1461 |   -0.51 2248 |   -2.91 1881 |  Northwestern
1866  Turk Brown                =  -0.32      210  |   +0.78  865 |   -1.10 2773 |   -5.68 2126 |  FGCU
1867  Dayan Nessah              =  -0.32      197  |   -0.52 2260 |   +0.20 1400 |   +2.27 1371 |  Loyola Chicago
1868  Amir Lindsey              =  -0.32      283  |   -0.16 1852 |   -0.16 1848 |   +4.92 1129 |  Fordham
1869  Jared Taylor              =  -0.32      161  |   -1.40 2952 |   +1.07  528 |  -10.27 2540 |  Nicholls
1870  Kota Suttle Jr.           =  -0.32      115  |   -0.48 2221 |   +0.15 1467 |   -3.06 1894 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Souleymane Sylla          =  -0.33       80  |   -0.61 2350 |   +0.28 1308 |  -21.44 3081 |  UMES
1872  Chase Cormier             =  -0.33      221  |   -0.68 2419 |   +0.35 1228 |   -5.99 2154 |  The Citadel
1873  Romari Robinson           =  -0.33      102  |   +0.04 1626 |   -0.37 2092 |   -9.77 2494 |  Sacramento St.
1874  Junjie Wang               =  -0.34      263  |   -1.17 2809 |   +0.83  713 |   -1.74 1756 |  Massachusetts
1875  Noah Treadwell            =  -0.34      218  |   -0.70 2432 |   +0.36 1217 |   -5.15 2085 |  South Carolina St.
1876  Simeon Wilcher            =  -0.34      176  |   -0.43 2157 |   +0.09 1537 |   +6.36  988 |  Seton Hall
1877  Alexander Leeth           =  -0.34      139  |   -0.88 2567 |   +0.54 1007 |   -1.38 1715 |  Rice
1878  Samuel Nosakhare          =  -0.34      192  |   +0.06 1599 |   -0.41 2127 |  -11.38 2623 |  Gardner-Webb
1879  David Thomas              =  -0.34      303  |   +0.60 1044 |   -0.94 2654 |   +1.65 1430 |  Georgia St.
1880  Lucius Gibson-Savadel     =  -0.34      233  |   -0.65 2389 |   +0.30 1286 |  -20.24 3049 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Gerlouis Tokody           =  -0.35       81  |   -0.47 2211 |   +0.13 1497 |  -19.87 3036 |  UMES
1882  Matai Baptiste            =  -0.35      181  |   +0.39 1235 |   -0.74 2474 |   -1.02 1668 |  Boston U.
1883  Tiernan Stynes            =  -0.35      220  |   +1.04  663 |   -1.39 2972 |   +2.03 1390 |  Cal St. Fullerton
1884  Edwin Daniel              =  -0.35       96  |   -1.27 2869 |   +0.92  636 |   +0.81 1491 |  SFA
1885  Chance Puryear            =  -0.35      181  |   -0.04 1706 |   -0.31 2022 |   -2.00 1782 |  Indiana St.
1886  Jeremiah Johnson          =  -0.35       99  |   -0.28 2003 |   -0.07 1735 |   +1.23 1455 |  Tulsa
1887  Connor Dow                =  -0.35      116  |   +0.12 1543 |   -0.47 2200 |   -5.86 2142 |  Oral Roberts
1888  Mike Price                =  -0.36      291  |   +0.56 1076 |   -0.92 2627 |  -11.16 2614 |  Chicago St.
1889  Andrew Urosevic           =  -0.36       91  |   -0.35 2080 |   -0.01 1647 |   -4.92 2061 |  Lehigh
1890  Juan Cranford, Jr.        =  -0.36      152  |   +0.32 1326 |   -0.68 2419 |   -1.24 1694 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Elijah Garner             =  -0.36      200  |   +0.45 1180 |   -0.81 2537 |   -9.38 2455 |  Idaho St.
1892  Luca Ace-Nasteski         =  -0.36      142  |   -1.10 2748 |   +0.74  797 |   -8.81 2414 |  Harvard
1893  Darius Washington III     =  -0.36      246  |   -0.77 2483 |   +0.41 1166 |   -6.01 2156 |  Coastal Carolina
1894  Anquan Boldin Jr.         =  -0.36      178  |   +0.04 1619 |   -0.41 2134 |  -10.11 2525 |  Stonehill
1895  Krystian Lewis            =  -0.37      349  |   +0.15 1502 |   -0.52 2260 |   -0.52 1622 |  Tulane
1896  Axton Perry               =  -0.37      148  |   +0.77  872 |   -1.14 2809 |  -11.06 2605 |  Southeast Mo. St.
1897  Malik Abdullahi           =  -0.37      196  |   -0.55 2293 |   +0.18 1435 |   -1.51 1729 |  Princeton
1898  Troy Henderson            =  -0.37      111  |   +0.08 1588 |   -0.45 2170 |   +2.50 1345 |  Tennessee
1899  Zack Parks                =  -0.37      217  |   -0.14 1831 |   -0.23 1932 |   -2.06 1790 |  North Dakota
1900  Filip Brankovic           =  -0.37      101  |   -0.90 2590 |   +0.53 1014 |   +6.72  963 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jackson Crawford          =  -0.37      277  |   +0.00 1660 |   -0.37 2093 |   -1.95 1775 |  Charleston So.
1902  Drew Steffe               =  -0.37      242  |   +0.06 1601 |   -0.43 2154 |   -7.38 2281 |  Buffalo
1903  Lenni Kunzewitsch         =  -0.37      182  |   +1.45  419 |   -1.83 3145 |   +0.82 1488 |  South Alabama
1904  Musa Sagnia               =  -0.37      113  |   -0.34 2071 |   -0.03 1679 |   +4.60 1160 |  Virginia Tech
1905  Jules Isebaert            =  -0.37       75  |   -0.90 2588 |   +0.53 1023 |  -10.64 2563 |  UNI
1906  JaVaughn Hannah           =  -0.38      274  |   +0.62 1019 |   -0.99 2693 |   +2.42 1352 |  San Jose St.
1907  Shareef Jackson           =  -0.38      254  |   -0.59 2329 |   +0.21 1386 |   -3.08 1896 |  Lafayette
1908  Samson Reilly             =  -0.38      232  |   +1.83  249 |   -2.20 3219 |   -4.02 1984 |  Sacred Heart
1909  Deshaun Jackson Jr.       =  -0.38      260  |   -0.91 2591 |   +0.53 1019 |   -4.31 2014 |  South Carolina St.
1910  Mason Lee                 =  -0.38      189  |   +0.19 1462 |   -0.57 2317 |   -4.12 1993 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Semetri (TT) Carr         =  -0.38      195  |   -0.10 1779 |   -0.28 1978 |   +3.39 1276 |  California
1912  Isak Homelius             =  -0.38      168  |   +0.81  845 |   -1.20 2848 |  -12.38 2692 |  Eastern Wash.
1913  Grant Best                =  -0.38      314  |   -0.52 2262 |   +0.14 1474 |   -2.59 1848 |  Air Force
1914  Joe Hurlburt              =  -0.38      247  |   +0.55 1089 |   -0.93 2644 |   -5.76 2134 |  The Citadel
1915  Cameron Grant             =  -0.39      274  |   +0.73  909 |   -1.11 2791 |   -7.43 2286 |  UNC Greensboro
1916  Noah Otshudi              =  -0.39      339  |   -0.81 2520 |   +0.42 1141 |   +2.47 1348 |  Marshall
1917  Bryson Bahl               =  -0.39       78  |   +0.40 1234 |   -0.79 2517 |   -2.47 1835 |  Drake
1918  Lionel Larvadain          =  -0.39      119  |   -1.01 2682 |   +0.62  930 |  -20.09 3046 |  Southern U.
1919  Kordrick Turner           =  -0.40      177  |   -0.62 2366 |   +0.22 1382 |   -8.57 2393 |  Northwestern St.
1920  Jacob Zhu                 =  -0.40      143  |   +0.63 1005 |   -1.03 2718 |   -5.35 2101 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  AJ Rodriguez              =  -0.40      151  |   -0.79 2500 |   +0.39 1177 |  -20.86 3070 |  Wagner
1922  Jaden Winston             =  -0.40      200  |   -0.43 2165 |   +0.03 1608 |   +3.56 1258 |  Pacific
1923  Treyson Anderson          =  -0.40      169  |   +0.40 1228 |   -0.80 2534 |   +3.94 1222 |  Butler
1924  Rodrigo Farias            =  -0.40      127  |   -0.31 2034 |   -0.09 1761 |   -6.94 2239 |  West Florida
1925  Jacob Beccles             =  -0.40      210  |   -0.53 2266 |   +0.12 1500 |   +2.11 1387 |  Cornell
1926  Max Alexander             =  -0.40      242  |   +1.02  679 |   -1.43 2986 |   +0.79 1492 |  Houston Christian
1927  Leif Moeller              =  -0.40      225  |   -0.35 2078 |   -0.06 1714 |   +3.21 1293 |  UTEP
1928  Miikka Muurinen           =  -0.40      187  |   +0.05 1617 |   -0.45 2176 |   +8.30  836 |  Arkansas
1929  Tate McCubbin             =  -0.41      178  |   +1.32  498 |   -1.73 3118 |   -6.08 2162 |  UNI
1930  Emondrek Erkins-Ford      =  -0.41      153  |   -0.05 1711 |   -0.36 2073 |   -4.75 2049 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Vernon Collins Jr.        =  -0.41      117  |   -1.03 2696 |   +0.62  920 |   -9.91 2513 |  UNC Greensboro
1932  James Brown               =  -0.41      288  |   -0.44 2185 |   +0.03 1606 |   -1.38 1714 |  Howard
1933  David Fuchs               =  -0.41      159  |   -0.57 2308 |   +0.16 1462 |   +0.69 1503 |  Clemson
1934  Trey Lewis                =  -0.41      236  |   +0.43 1200 |   -0.84 2563 |   -7.76 2319 |  Ball St.
1935  Aaron Clark               =  -0.41      234  |   -0.00 1667 |   -0.41 2129 |   -5.54 2112 |  Little Rock
1936  Leroy Kelly IV            =  -0.41      242  |   -1.25 2855 |   +0.84  710 |   -5.12 2080 |  Tarleton St.
1937  Jahvin Carter             =  -0.41      284  |   +0.04 1620 |   -0.46 2186 |   -2.51 1838 |  Middle Tenn.
1938  Christian Green           =  -0.41      183  |   -0.47 2208 |   +0.05 1581 |   -0.53 1624 |  SFA
1939  Samuel Mbingazo           =  -0.42      124  |   +0.03 1632 |   -0.45 2172 |  -12.91 2729 |  Jacksonville
1940  Jacob Furphy              =  -0.42      112  |   -0.24 1959 |   -0.17 1868 |   +4.55 1165 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Dezdrick Lindsay          =  -0.42      156  |   +0.19 1458 |   -0.62 2367 |   -5.55 2113 |  Kansas St.
1942  Trent Sisley              =  -0.42      100  |   +0.35 1284 |   -0.77 2509 |  +11.22  634 |  Indiana
1943  Josh Lowe                 =  -0.42      188  |   -0.00 1669 |   -0.42 2142 |   -9.45 2464 |  Eastern Ky.
1944  Alec Anigbata             =  -0.42      251  |   -1.24 2849 |   +0.82  728 |   +0.16 1558 |  Utah
1945  Ethan Potter              =  -0.42      250  |   -0.13 1809 |   -0.30 2005 |   -9.97 2517 |  Utah Tech
1946  Isaiah Wilks              =  -0.43      126  |   -1.32 2908 |   +0.90  659 |   -9.44 2462 |  Louisiana
1947  Oliver Spence             =  -0.43      110  |   +0.17 1481 |   -0.59 2344 |   -8.93 2424 |  Morgan St.
1948  Elliot Tulip              =  -0.43      108  |   -0.01 1675 |   -0.42 2143 |   -3.07 1895 |  Southern Miss.
1949  Lucas Lueth               =  -0.43      306  |   +0.25 1403 |   -0.68 2411 |   -0.45 1615 |  Penn
1950  Tyler Rolison             =  -0.43      338  |   +0.81  848 |   -1.24 2884 |  -10.52 2558 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Trevor Polite             =  -0.43      146  |   +1.38  458 |   -1.82 3137 |   -2.21 1805 |  NIU
1952  Keshawn Fisher            =  -0.44      304  |   +1.64  332 |   -2.07 3198 |   -6.92 2236 |  Winthrop
1953  Ross Candelino            =  -0.44      331  |   +0.81  847 |   -1.25 2888 |   +0.41 1542 |  Fresno St.
1954  Quinn Gibson              =  -0.44      207  |   +0.83  836 |   -1.27 2899 |   +0.35 1547 |  Cornell
1955  Patrick Tivnan Jr.        =  -0.44      117  |   -0.30 2028 |   -0.14 1819 |   -1.68 1749 |  Dartmouth
1956  Aidan Able                =  -0.45      314  |   -1.04 2706 |   +0.59  954 |   -8.18 2354 |  UMBC
1957  Duce Paschal              =  -0.45      140  |   -1.11 2762 |   +0.67  874 |   -1.73 1754 |  Indiana St.
1958  Christian Doerr           =  -0.45      193  |   -0.36 2089 |   -0.09 1766 |   +3.55 1260 |  Towson
1959  Colin Smith               =  -0.45      138  |   -0.83 2535 |   +0.38 1189 |   -4.06 1989 |  Northwestern
1960  Bol Dengdit               =  -0.45      208  |   -0.39 2115 |   -0.06 1729 |   -0.61 1629 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Jerry Ashley Jr.          =  -0.45      238  |   -0.36 2087 |   -0.09 1770 |   -7.34 2278 |  Navy
1962  Chancellor Perkins        =  -0.46      101  |   -0.28 2002 |   -0.17 1866 |   -7.91 2331 |  Grambling
1963  Tim Hall Jr.              =  -0.46      114  |   -0.91 2596 |   +0.46 1097 |   -9.43 2461 |  West Florida
1964  MJ Thomas                 =  -0.46      140  |   +0.14 1509 |   -0.60 2351 |   -3.30 1914 |  UNLV
1965  Najimi George             =  -0.46      100  |   -0.38 2110 |   -0.08 1750 |   -4.56 2033 |  Samford
1966  Anthony Thompson          =  -0.46      183  |   -0.70 2429 |   +0.24 1365 |   +5.83 1046 |  Ohio St.
1967  Andrew Ball               =  -0.46      151  |   +0.29 1362 |   -0.75 2480 |   -0.69 1636 |  Richmond
1968  Elijah Saunders           =  -0.46      126  |   +0.42 1215 |   -0.88 2591 |   +0.93 1480 |  Providence
1969  Jaden Alexander           =  -0.46      294  |   +0.13 1530 |   -0.59 2335 |   +1.06 1467 |  CSU Bakersfield
1970  Gabe Cupps                =  -0.46      194  |   -0.04 1700 |   -0.42 2148 |   +2.24 1376 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  TJ Coulter                =  -0.46      125  |   +0.21 1443 |   -0.67 2406 |   +4.22 1203 |  Nevada
1972  Desmond Bellot Jr         =  -0.46       88  |   -1.26 2863 |   +0.80  746 |   -0.77 1647 |  Fordham
1973  Tan Yildizoglu            =  -0.46      245  |   -0.46 2206 |   +0.00 1638 |   +1.99 1393 |  Siena
1974  Derek Goodman             =  -0.46      270  |   +0.59 1053 |   -1.05 2740 |   -9.37 2454 |  Mercer
1975  Randall Pettus II         =  -0.47      245  |   -0.28 1993 |   -0.19 1884 |   -6.08 2163 |  Elon
1976  Gasper Skorjanc           =  -0.47      246  |   -1.51 3017 |   +1.05  552 |   -8.90 2419 |  East Texas A&M
1977  Julius Clark              =  -0.47      113  |   -0.97 2648 |   +0.51 1047 |  -10.69 2569 |  North Ala.
1978  Dayton Forsythe           =  -0.47      121  |   -0.19 1886 |   -0.28 1982 |   +3.58 1254 |  Oklahoma
1979  Abijah Franklin           =  -0.47      220  |   +0.01 1651 |   -0.48 2220 |   +2.96 1317 |  Furman
1980  Emanuel Richards          =  -0.47      214  |   -0.42 2151 |   -0.05 1696 |   -1.31 1708 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Clen David Jacob Moore    =  -0.47      158  |   +0.75  897 |   -1.22 2866 |   -4.04 1988 |  Merrimack
1982  Taye Moore                =  -0.47      187  |   -1.30 2894 |   +0.82  723 |   -7.93 2334 |  Western Ill.
1983  Robbie Long III           =  -0.47      141  |   -0.81 2522 |   +0.34 1244 |  -10.20 2532 |  Loyola Maryland
1984  Justin Redmond            =  -0.47      200  |   -0.01 1679 |   -0.46 2190 |   -8.65 2399 |  West Ga.
1985  Bishop Boswell            =  -0.48      218  |   -0.61 2356 |   +0.14 1477 |   -0.71 1638 |  Maryland
1986  Melakih Cunningham        =  -0.48      169  |   +0.51 1121 |   -0.99 2690 |   -5.57 2118 |  Missouri St.
1987  Shey Eberwein             =  -0.48      193  |   -0.13 1815 |   -0.35 2061 |   -7.52 2294 |  UTSA
1988  Ty Davis                  =  -0.48      218  |   +1.33  493 |   -1.80 3134 |   -3.02 1891 |  Samford
1989  Felipe Minzer             =  -0.48      260  |   -1.03 2699 |   +0.56  994 |   -6.48 2201 |  Austin Peay
1990  McCaden Adams             =  -0.48      335  |   +0.29 1361 |   -0.77 2496 |   -6.94 2238 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jake West                 =  -0.48      329  |   +0.69  948 |   -1.17 2827 |   -2.44 1834 |  Northwestern
1992  Amari McCottry            =  -0.48      270  |   -1.26 2867 |   +0.78  762 |   +3.69 1242 |  Saint Louis
1993  Kyrone Alexander          =  -0.48      350  |   -0.56 2303 |   +0.08 1553 |   -0.76 1643 |  Boston U.
1994  Preston Vandermyde        =  -0.48      133  |   +0.09 1574 |   -0.57 2319 |  -13.29 2756 |  Utah Tech
1995  TJ Crumble                =  -0.48      105  |   -1.32 2906 |   +0.84  711 |   +1.19 1458 |  North Texas
1996  Jordan Clark              =  -0.48      222  |   -1.05 2712 |   +0.57  978 |  -11.01 2599 |  Montana
1997  Logan Woods               =  -0.49      344  |   +0.67  969 |   -1.15 2820 |   -4.17 1997 |  Niagara
1998  Ante Beljan               =  -0.49      142  |   +0.42 1207 |   -0.91 2617 |   -6.36 2187 |  UNC Greensboro
1999  Alex Harper               =  -0.49      157  |   +0.11 1555 |   -0.60 2347 |   -2.85 1870 |  Charleston So.
2000  Adrame Diongue            =  -0.49      128  |   -0.92 2601 |   +0.43 1129 |   -8.75 2405 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Alexander Daushvili       =  -0.49      215  |   -0.80 2504 |   +0.31 1281 |   -1.56 1733 |  VMI
2002  DJ Hubbard                =  -0.49      280  |   -1.04 2705 |   +0.55 1003 |   -2.17 1799 |  Charleston So.
2003  Zion Ibekwe               =  -0.49       75  |   -0.09 1768 |   -0.40 2116 |  -13.83 2785 |  Hampton
2004  Hassan Washington         =  -0.49      131  |   -0.90 2586 |   +0.41 1156 |   -6.41 2191 |  Grambling
2005  Kevin Gad                 =  -0.49       75  |   +0.22 1428 |   -0.71 2447 |   -0.18 1591 |  Saint Mary's (CA)
2006  Davide Poser              =  -0.49       76  |   -1.17 2807 |   +0.68  862 |  -10.38 2548 |  New Hampshire
2007  Cutter Sisk               =  -0.50      157  |   +0.61 1030 |   -1.10 2780 |   -7.59 2304 |  Wofford
2008  Anderson Diaz             =  -0.50      155  |   -0.31 2030 |   -0.19 1886 |   -1.73 1752 |  Alabama
2009  Drew Harris               =  -0.50      236  |   -0.75 2463 |   +0.25 1353 |   -2.39 1826 |  Howard
2010  Karon Boyd                =  -0.50      305  |   -0.35 2082 |   -0.15 1830 |   -7.16 2260 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Alex Charlotin            =  -0.50       87  |   -0.68 2420 |   +0.18 1422 |   -5.04 2070 |  Marshall
2012  T.J. Caldwell             =  -0.50      216  |   +0.38 1256 |   -0.88 2592 |   +0.48 1528 |  UAB
2013  TJ Johnson                =  -0.50      295  |   -0.16 1850 |   -0.34 2056 |   -0.97 1662 |  VMI
2014  Amari Owens               =  -0.50       77  |   -0.50 2243 |   -0.00 1645 |  -13.61 2778 |  Eastern Ky.
2015  Travis Perry              =  -0.50      117  |   -0.15 1839 |   -0.36 2072 |   +2.53 1342 |  Dayton
2016  Jamari Phillips           =  -0.51      226  |   -0.54 2288 |   +0.04 1602 |   -3.31 1915 |  Washington St.
2017  Lucas Hobin               =  -0.51      307  |   +0.53 1101 |   -1.04 2725 |   -2.43 1833 |  Air Force
2018  Will Feagles              =  -0.51      132  |   +0.53 1099 |   -1.04 2732 |   -3.43 1923 |  William & Mary
2019  Anthony Smith lll         =  -0.51      283  |   +1.93  213 |   -2.44 3243 |   -7.48 2291 |  Winthrop
2020  Kole Hanson               =  -0.51      216  |   -0.93 2609 |   +0.42 1149 |   -9.44 2463 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Darius Carr               =  -0.51      102  |   -0.64 2378 |   +0.12 1501 |   -7.41 2284 |  UTRGV
2022  Samu Adler                =  -0.52      188  |   -1.30 2895 |   +0.78  765 |   +4.88 1132 |  Butler
2023  Hunter Carter             =  -0.52      116  |   -0.36 2094 |   -0.15 1843 |  -10.66 2568 |  Nicholls
2024  Luke Susko                =  -0.52      173  |   +0.34 1290 |   -0.86 2579 |   +2.22 1378 |  Southern Ill.
2025  Justin Burns              =  -0.52      140  |   -0.18 1881 |   -0.34 2052 |   +1.29 1451 |  Drake
2026  Kwame Evans Jr.           =  -0.52      203  |   -0.82 2525 |   +0.30 1295 |   +2.18 1380 |  Villanova
2027  Deuce Jones               =  -0.52      268  |   -0.06 1730 |   -0.46 2188 |   +0.66 1507 |  UAB
2028  Cheick Sylla              =  -0.52       95  |   -0.55 2290 |   +0.02 1619 |   -3.75 1961 |  Massachusetts
2029  Dennis Johnson III        =  -0.53      262  |   +0.85  816 |   -1.38 2964 |   -3.87 1969 |  Portland St.
2030  Christian Nitu            =  -0.53      120  |   -0.25 1962 |   -0.28 1981 |   +1.36 1447 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Heri Bukinga              =  -0.53       86  |   -1.02 2691 |   +0.50 1060 |  -13.90 2791 |  Omaha
2032  DJ Sandi                  =  -0.53      114  |   -1.07 2734 |   +0.54 1006 |   -7.70 2313 |  American
2033  Seth Amunrud              =  -0.53       75  |   -0.89 2571 |   +0.36 1222 |   -5.29 2095 |  Montana St.
2034  Brian Amuneke             =  -0.53      295  |   +1.17  580 |   -1.70 3106 |   +0.57 1518 |  Fresno St.
2035  Eze Wali                  =  -0.53      183  |   -0.21 1930 |   -0.32 2031 |   -7.52 2295 |  West Florida
2036  Jaiden Haynes             =  -0.53      302  |   -0.58 2324 |   +0.05 1587 |   -3.93 1974 |  Youngstown St.
2037  Michael Eley              =  -0.53      221  |   -1.06 2717 |   +0.52 1029 |  -18.17 2991 |  Prairie View
2038  Bo Aldridge               =  -0.53      232  |   +0.14 1511 |   -0.68 2413 |   -9.70 2483 |  East Texas A&M
2039  Mambourou Mara            =  -0.54      183  |   -0.02 1686 |   -0.52 2259 |   +0.68 1504 |  Houston Christian
2040  Daniel Ogunyemi           =  -0.54      246  |   +0.05 1610 |   -0.59 2343 |   -6.58 2207 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Bryce Ford                =  -0.54      115  |   +0.67  970 |   -1.21 2864 |   +6.48  978 |  Arizona St.
2042  Markus Pastorcic-Straun   =  -0.55      157  |   +0.30 1345 |   -0.85 2569 |   -2.86 1871 |  IU Indy
2043  Kaden Cooper              =  -0.55      170  |   -0.10 1773 |   -0.45 2179 |   +1.40 1444 |  East Carolina
2044  Mason Blazer              =  -0.55      167  |   +0.22 1430 |   -0.77 2500 |   -0.75 1641 |  FIU
2045  Binael Basil              =  -0.55      131  |   -1.05 2714 |   +0.50 1051 |   -7.96 2338 |  A&M-Corpus Christi
2046  Segun Ezekiel Obe         =  -0.55       97  |   +0.68  956 |   -1.23 2880 |  -20.04 3043 |  Rider
2047  Stefan Marjanovic         =  -0.55      115  |   -1.02 2692 |   +0.47 1084 |  -11.04 2603 |  Monmouth
2048  Darnez Slater             =  -0.55      130  |   -0.99 2667 |   +0.44 1121 |   -8.34 2364 |  Montana St.
2049  Peyton Heiss              =  -0.55      220  |   -0.53 2271 |   -0.02 1669 |   -2.00 1784 |  IU Indy
2050  Jinup Dobuol              =  -0.56      110  |   -1.82 3137 |   +1.27  404 |  -13.12 2746 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Isaac Dye                 =  -0.56      189  |   +0.40 1227 |   -0.96 2674 |   -5.38 2103 |  Abilene Christian
2052  Rickey Ballard            =  -0.56      279  |   -0.01 1674 |   -0.55 2297 |   -7.54 2298 |  Queens (NC)
2053  Aleksander Pachucki       =  -0.56      397  |   -0.03 1694 |   -0.53 2271 |  -10.79 2575 |  Bucknell
2054  Matt Mbole                =  -0.56       90  |   -1.16 2796 |   +0.60  951 |   -0.87 1654 |  UAB
2055  Michael Montano           =  -0.56      112  |   -0.19 1887 |   -0.38 2098 |  -11.94 2664 |  Southern Miss.
2056  Sammie Yeanay             =  -0.56      205  |   -0.61 2357 |   +0.05 1588 |   +4.42 1181 |  California
2057  Myles Walker              =  -0.56      101  |   -0.42 2155 |   -0.14 1823 |   -1.16 1681 |  Nevada
2058  David Simon               =  -0.57      119  |   -0.21 1919 |   -0.36 2074 |  -13.49 2770 |  West Ga.
2059  Tate Laczkowski           =  -0.57      256  |   -0.88 2569 |   +0.31 1276 |   -4.53 2027 |  Army West Point
2060  Eric Chatfield Jr         =  -0.57      178  |   +0.13 1529 |   -0.70 2434 |   -9.18 2441 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Jyi Dawkins               =  -0.57      121  |   -0.21 1915 |   -0.37 2086 |   -7.94 2335 |  Wofford
2062  Isaiah Langham            =  -0.57      200  |   +0.02 1641 |   -0.60 2349 |   -3.59 1941 |  Brown
2063  Tim Franks                =  -0.57      253  |   -0.31 2033 |   -0.26 1966 |   -0.38 1610 |  St. Thomas (MN)
2064  Mason Nicholson           =  -0.57      111  |   -0.06 1731 |   -0.52 2258 |   -2.42 1831 |  Georgia St.
2065  Gabe Hornberger           =  -0.58       80  |   +0.60 1038 |   -1.18 2834 |   +0.77 1497 |  Columbia
2066  Neo Avdalas               =  -0.58      100  |   -0.02 1683 |   -0.56 2308 |   +2.31 1366 |  North Carolina
2067  Chase Konieczny           =  -0.58      292  |   +0.88  792 |   -1.46 3005 |   -5.07 2075 |  FGCU
2068  Will Occomy               =  -0.58       81  |   -1.79 3128 |   +1.21  443 |  -12.06 2674 |  Robert Morris
2069  JaVar Daniel              =  -0.58       78  |   -0.41 2141 |   -0.17 1863 |   -7.74 2316 |  Tarleton St.
2070  Keyon Kensie Jr.          =  -0.58       96  |   -0.37 2104 |   -0.21 1908 |   -0.76 1644 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Regimantas Ciunys         =  -0.59      112  |   -1.49 2997 |   +0.90  648 |  -10.36 2546 |  UMBC
2072  Nehemiah Reedus           =  -0.59      107  |   -0.95 2628 |   +0.37 1207 |   -9.72 2485 |  Delaware St.
2073  Amir Danforth             =  -0.59       79  |   +0.95  740 |   -1.54 3044 |   -9.52 2467 |  North Dakota St.
2074  Sir Mohammed              =  -0.59       90  |   -0.68 2415 |   +0.09 1536 |   -6.69 2213 |  Penn
2075  Cameron Williams          =  -0.59      129  |   +0.45 1182 |   -1.04 2726 |   -4.56 2032 |  Kent St.
2076  Deke Thompson             =  -0.59      239  |   -0.42 2154 |   -0.17 1859 |  -10.36 2547 |  Omaha
2077  Mike Evbagharu            =  -0.59      198  |   +1.05  658 |   -1.64 3086 |  -13.00 2735 |  North Ala.
2078  Carter Evanson            =  -0.60      249  |   -0.28 1995 |   -0.32 2030 |   -2.42 1830 |  North Dakota
2079  Peyton White              =  -0.60      205  |   -0.06 1735 |   -0.53 2275 |   +3.77 1237 |  Nevada
2080  Kareem Watson             =  -0.60      179  |   -0.67 2412 |   +0.07 1558 |  -21.23 3076 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Bryce Cofield             =  -0.60      247  |   -1.03 2700 |   +0.44 1124 |   +0.37 1545 |  CSU Bakersfield
2082  Pedro Santos              =  -0.60      200  |   -0.44 2178 |   -0.16 1850 |   -7.65 2310 |  UAlbany
2083  Darryl Simmons II         =  -0.60       93  |   -0.34 2073 |   -0.26 1961 |   +1.74 1420 |  Villanova
2084  Rashund Washington Jr     =  -0.60      222  |   -0.19 1895 |   -0.41 2138 |   +2.15 1383 |  UIC
2085  Paul Jones III            =  -0.61      210  |   -0.49 2237 |   -0.12 1801 |   +0.64 1513 |  James Madison
2086  Edouard Benoit            =  -0.61      216  |   +0.39 1245 |   -1.00 2696 |   -1.36 1711 |  Lehigh
2087  Novak Manojlovic          =  -0.61      119  |   -0.56 2302 |   -0.05 1704 |   -9.77 2493 |  Manhattan
2088  Jordyn Kee                =  -0.61      101  |   -1.12 2770 |   +0.51 1039 |   -6.78 2222 |  Radford
2089  Ryder Bradley             =  -0.61      297  |   +0.31 1333 |   -0.92 2636 |  -16.04 2891 |  Oakland
2090  Jayson Peterson           =  -0.61      201  |   -1.06 2718 |   +0.44 1114 |   -7.15 2258 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Spence Wewe               =  -0.61      138  |   -0.25 1968 |   -0.36 2080 |  -10.28 2541 |  Hofstra
2092  Owen Mackay               =  -0.61      258  |   -0.23 1950 |   -0.38 2103 |   -9.53 2468 |  Utah Tech
2093  Neil Summers              =  -0.62       85  |   +0.61 1032 |   -1.23 2876 |   +3.48 1269 |  Wyoming
2094  Miguel Allen              =  -0.62       77  |   -0.29 2006 |   -0.34 2049 |   -2.77 1863 |  Charlotte
2095  Justin Johnson            =  -0.62      247  |   -1.41 2956 |   +0.79  756 |  -12.00 2670 |  LIU
2096  Carl Daughtery Jr.        =  -0.62      208  |   -0.22 1935 |   -0.41 2133 |   -1.28 1700 |  Kansas City
2097  Keegan Harvey             =  -0.63      301  |   -1.44 2975 |   +0.81  733 |   -7.56 2300 |  Bryant
2098  Jaylen Robinson           =  -0.63      195  |   +0.14 1515 |   -0.77 2504 |   -1.77 1759 |  Sacred Heart
2099  Elijah Perkins            =  -0.63      142  |   -1.00 2675 |   +0.37 1206 |   -6.73 2217 |  Saint Peter's
2100  Amire Robinson            =  -0.64       90  |   -0.09 1764 |   -0.54 2288 |   -8.76 2408 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Christian Jones           =  -0.64      170  |   -1.12 2772 |   +0.49 1068 |   -7.54 2297 |  Long Beach St.
2102  Yvens Paul                =  -0.64      149  |   -0.62 2359 |   -0.02 1666 |  -11.75 2651 |  Eastern Ky.
2103  Amar Amkou                =  -0.64      147  |   -1.18 2812 |   +0.54 1009 |   -1.58 1739 |  North Texas
2104  Holden Pierre-Louis       =  -0.64       83  |   -1.00 2674 |   +0.36 1214 |  -12.06 2675 |  Quinnipiac
2105  Jadin Collins-Roberts     =  -0.64      274  |   -1.37 2941 |   +0.73  811 |   -2.60 1850 |  Marist
2106  Carl Thompson III         =  -0.65      160  |   -0.04 1701 |   -0.61 2361 |   -5.06 2074 |  Purdue Fort Wayne
2107  Akbar Waheed III          =  -0.65       85  |   -0.98 2661 |   +0.34 1247 |   -0.48 1618 |  St. Bonaventure
2108  Caleb Shaw                =  -0.65       77  |   +0.61 1035 |   -1.25 2890 |   -0.48 1619 |  Grand Canyon
2109  Maurice Vassel            =  -0.65      120  |   -1.05 2708 |   +0.40 1173 |  -13.07 2742 |  N.C. Central
2110  Clayton Jewell            =  -0.65       93  |   -0.43 2170 |   -0.22 1911 |  -13.89 2789 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Xavier Booker             =  -0.65      147  |   -0.08 1750 |   -0.57 2321 |   +4.34 1190 |  UCLA
2112  Zion Stanford             =  -0.65      267  |   -0.56 2301 |   -0.09 1769 |   +2.40 1353 |  Towson
2113  Jacob Taylor              =  -0.65      307  |   -1.25 2853 |   +0.60  950 |   -2.21 1806 |  Charleston So.
2114  Jamar Livingston          =  -0.66      118  |   -1.21 2834 |   +0.55 1002 |   -7.12 2255 |  Youngstown St.
2115  Ryan Curry                =  -0.66      361  |   +0.20 1453 |   -0.86 2572 |   -4.17 2000 |  Army West Point
2116  Evan Ramsey               =  -0.66      195  |   -0.27 1984 |   -0.39 2107 |   -7.57 2301 |  Wofford
2117  Malachi Johnson           =  -0.66      259  |   -0.43 2164 |   -0.23 1934 |   -9.57 2473 |  Idaho St.
2118  Cbo Newton                =  -0.66      103  |   -0.20 1914 |   -0.46 2187 |   -7.26 2265 |  Tennessee Tech
2119  Landon Williams           =  -0.67      175  |   -0.07 1740 |   -0.60 2357 |   -6.20 2175 |  Dartmouth
2120  Jordan Pickett            =  -0.67      260  |   -0.78 2491 |   +0.11 1518 |   -7.07 2251 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Kenyata Carbon            =  -0.67      136  |   +0.33 1318 |   -1.00 2698 |   -6.43 2194 |  Morehead St.
2122  Willan Marie-Anais        =  -0.68      169  |   +0.08 1585 |   -0.76 2490 |   -5.69 2128 |  Abilene Christian
2123  Osiris Grady              =  -0.68      169  |   -0.96 2632 |   +0.28 1312 |  -10.86 2586 |  Sacramento St.
2124  Jovani Ruff               =  -0.68      134  |   -1.45 2980 |   +0.77  771 |   -0.32 1604 |  California
2125  Isaiah Carroll            =  -0.68      100  |   -0.78 2492 |   +0.10 1522 |   -5.98 2153 |  Penn
2126  Vukasin Todorovic         =  -0.68       99  |   -1.13 2776 |   +0.45 1107 |   -6.45 2196 |  Niagara
2127  Peter Kramer              =  -0.68      116  |   +0.41 1225 |   -1.09 2767 |   -3.20 1906 |  Lehigh
2128  Jaden Newell              =  -0.68      101  |   +0.56 1082 |   -1.24 2883 |  -17.24 2954 |  Jacksonville
2129  Trey Miller               =  -0.68      151  |   -0.89 2575 |   +0.21 1395 |  -16.36 2908 |  Alabama St.
2130  Carter Hopoi              =  -0.68      236  |   -0.67 2409 |   -0.02 1662 |   -0.18 1593 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  KJ Torbert                =  -0.69       94  |   +1.05  659 |   -1.73 3121 |   -5.00 2067 |  Bowling Green
2132  Adam Oumiddoch            =  -0.69      113  |   +0.35 1287 |   -1.04 2727 |   +3.27 1290 |  Villanova
2133  Marcus Eaves              =  -0.69      170  |   +0.77  881 |   -1.45 2998 |  -13.23 2751 |  Southeast Mo. St.
2134  Brannon Martinsen         =  -0.69      116  |   -1.46 2983 |   +0.77  774 |   +0.65 1511 |  San Diego
2135  Louis Bond                =  -0.69      367  |   +0.85  822 |   -1.53 3043 |   -3.76 1962 |  Northeastern
2136  Josiah LeGree             =  -0.69      159  |   +0.33 1310 |   -1.02 2711 |   -8.50 2382 |  UTSA
2137  Chad Moodie               =  -0.69      215  |   -0.21 1929 |   -0.48 2222 |   -4.26 2009 |  App State
2138  Trey Boyd III             =  -0.69       81  |   -0.62 2358 |   -0.08 1752 |  -12.41 2696 |  Hofstra
2139  Parrish Edmond, Jr.       =  -0.69      169  |   +0.32 1322 |   -1.02 2708 |   -1.47 1723 |  Siena
2140  Sherman Weatherspoon IV   =  -0.70      112  |   -0.75 2468 |   +0.05 1580 |   -1.10 1676 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Dan Mukuna                =  -0.70      202  |   -0.57 2309 |   -0.13 1815 |   -6.99 2245 |  A&M-Corpus Christi
2142  Connor Lyons              =  -0.70       88  |   -1.32 2904 |   +0.62  925 |  -13.10 2744 |  Bryant
2143  Liam Koelsch              =  -0.70      118  |   +0.28 1373 |   -0.97 2682 |   -7.23 2264 |  Northeastern
2144  Matheo Coffi              =  -0.70      323  |   -0.75 2473 |   +0.05 1579 |  -10.03 2519 |  NJIT
2145  KiJan Robinson            =  -0.70      119  |   -1.07 2733 |   +0.37 1202 |   -4.69 2041 |  Binghamton
2146  Damarion Bonds            =  -0.70      165  |   -0.54 2279 |   -0.16 1852 |  -16.71 2929 |  Alabama St.
2147  Raúl Villar               =  -0.71      213  |   -0.09 1765 |   -0.61 2365 |   -7.00 2247 |  Elon
2148  Jalen Harper              =  -0.71       97  |   +0.12 1541 |   -0.83 2555 |   +5.81 1047 |  Rhode Island
2149  Caleb Smith               =  -0.71       85  |   -0.14 1836 |   -0.56 2306 |   -8.54 2388 |  CSUN
2150  JoJo Wallace              =  -0.71      153  |   -0.13 1812 |   -0.58 2324 |   -2.99 1885 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Marcus Whitlock           =  -0.71      200  |   +0.44 1193 |   -1.15 2813 |   -4.17 1999 |  Middle Tenn.
2152  Luca Soroa Schaller       =  -0.71      384  |   +0.04 1629 |   -0.75 2479 |  -10.93 2591 |  Bucknell
2153  Evan Mahaffey             =  -0.71      202  |   -1.20 2828 |   +0.49 1061 |   +3.14 1302 |  Akron
2154  Steven Reynolds III       =  -0.71      179  |   -0.86 2551 |   +0.15 1469 |   -5.37 2102 |  California Baptist
2155  Armonii Benjamin          =  -0.71       87  |   -0.61 2349 |   -0.10 1781 |  -25.61 3168 |  Southern U.
2156  Parker Seithel            =  -0.71       97  |   -0.44 2173 |   -0.28 1977 |  -10.27 2539 |  Lindenwood
2157  DaCory Porter             =  -0.71       78  |   +0.06 1605 |   -0.77 2499 |   -4.87 2054 |  Eastern Mich.
2158  Ethan Griffin             =  -0.71      111  |   -0.81 2523 |   +0.10 1521 |  -24.02 3140 |  Alcorn
2159  Will Davies               =  -0.71      358  |   +1.33  490 |   -2.04 3193 |   -4.17 2002 |  Vermont
2160  Jaylen Hunter-Coleman     =  -0.71       75  |   -0.23 1943 |   -0.49 2229 |   -3.53 1937 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Trey Campbell             =  -0.71      298  |   -0.49 2235 |   -0.23 1926 |   -0.01 1577 |  Utah
2162  Julius Halaifonua         =  -0.71      218  |   +0.06 1602 |   -0.77 2506 |   +8.23  841 |  Oklahoma St.
2163  Ethan Sage                =  -0.72      182  |   -0.06 1727 |   -0.66 2402 |   -2.11 1794 |  Belmont
2164  Chris Morgan              =  -0.72      165  |   -0.43 2158 |   -0.29 1997 |   -5.15 2086 |  Purdue Fort Wayne
2165  Bryson Wheatfall          =  -0.72       81  |   -1.01 2684 |   +0.30 1296 |  -12.44 2700 |  A&M-Corpus Christi
2166  Fredy-Salam Sylla         =  -0.72      181  |   -0.67 2407 |   -0.05 1708 |   -8.62 2398 |  Southern Ind.
2167  Larry Johnson             =  -0.72      206  |   +0.47 1160 |   -1.19 2843 |   +1.70 1424 |  McNeese
2168  Josh Jones                =  -0.72      178  |   -0.95 2622 |   +0.23 1378 |   -2.90 1878 |  North Dakota
2169  Deuce Drake               =  -0.73      115  |   +0.56 1083 |   -1.28 2905 |   -6.10 2168 |  Temple
2170  Malik Olafioye            =  -0.73      137  |   -0.59 2330 |   -0.14 1820 |  -11.47 2627 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Levi Valdo                =  -0.73      161  |   -0.16 1854 |   -0.57 2315 |  -10.31 2543 |  UNI
2172  Alex Godley               =  -0.73      171  |   +0.58 1056 |   -1.32 2922 |   -9.84 2504 |  West Florida
2173  DJ Shine                  =  -0.73      232  |   -0.40 2133 |   -0.33 2040 |   -8.05 2344 |  West Florida
2174  PHOENIX.WOODSON           =  -0.73       82  |   -0.19 1890 |   -0.55 2292 |   -7.39 2282 |  New Mexico St.
2175  KJ Garris Jr              =  -0.74      218  |   -0.13 1811 |   -0.61 2360 |  -14.48 2824 |  Robert Morris
2176  Jacobe Whitted            =  -0.74      139  |   -0.23 1945 |   -0.51 2252 |  -11.10 2610 |  North Ala.
2177  Matthew Zobrist           =  -0.74      151  |   -0.36 2091 |   -0.38 2100 |   -3.77 1964 |  Belmont
2178  Maguire Mitchell          =  -0.74      250  |   -1.15 2795 |   +0.41 1152 |   -2.88 1874 |  Indiana St.
2179  Amani Lyles               =  -0.74      100  |   -0.73 2455 |   -0.01 1653 |   +3.57 1255 |  Cincinnati
2180  Christian Gibson          =  -0.74      252  |   +0.92  761 |   -1.66 3091 |  -10.02 2518 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Abdou Yadd                =  -0.74      141  |   -0.53 2275 |   -0.21 1905 |   -6.68 2212 |  Sacred Heart
2182  Jason Singleton           =  -0.74      206  |   +0.06 1600 |   -0.81 2536 |   -8.57 2391 |  Harvard
2183  Rylan Parsley             =  -0.74      107  |   -0.21 1932 |   -0.53 2268 |   -2.71 1857 |  Fresno St.
2184  Zyree Collins             =  -0.74      297  |   -1.01 2683 |   +0.27 1330 |   -6.73 2216 |  Austin Peay
2185  Niko Bundalo              =  -0.75      147  |   -0.55 2292 |   -0.20 1898 |   -6.09 2166 |  UT Arlington
2186  Ben Brown                 =  -0.75      126  |   -0.96 2636 |   +0.21 1392 |   -1.58 1738 |  Dartmouth
2187  Frank Oguche              =  -0.75      176  |   +0.05 1614 |   -0.80 2528 |   -0.06 1582 |  Charlotte
2188  BB.WASHINGTON             =  -0.75      122  |   +0.21 1441 |   -0.96 2675 |   -6.99 2244 |  FGCU
2189  Alex Constanza            =  -0.75      163  |   +0.28 1365 |   -1.03 2722 |   -1.28 1702 |  Pepperdine
2190  Zion Sensley              =  -0.75      355  |   -0.21 1916 |   -0.55 2294 |   +0.46 1530 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Jayden Cooper             =  -0.76      156  |   -1.69 3093 |   +0.94  622 |   -5.89 2145 |  ETSU
2192  Sano Rutatika             =  -0.76      171  |   +0.39 1242 |   -1.15 2815 |   -9.32 2450 |  West Florida
2193  Aleix Sempere             =  -0.76      128  |   -0.70 2431 |   -0.06 1723 |   -9.06 2431 |  West Ga.
2194  Joshua Osayanrhion        =  -0.76      112  |   -0.03 1693 |   -0.73 2461 |  -12.77 2718 |  Queens (NC)
2195  Fynn Schott               =  -0.76       79  |   +0.81  850 |   -1.56 3053 |   -7.87 2325 |  Utah
2196  Kayden Allen              =  -0.76      125  |   -0.13 1822 |   -0.63 2377 |   +0.41 1541 |  Georgia Tech
2197  Pharrel Payne             =  -0.76      298  |   +0.03 1634 |   -0.79 2522 |   -0.71 1639 |  Maryland
2198  Ronald Jessamy            =  -0.76      122  |   -0.73 2460 |   -0.03 1677 |   +8.84  805 |  Texas St.
2199  Jordan Ellerbee           =  -0.76      161  |   -1.28 2881 |   +0.51 1035 |   +3.41 1275 |  Butler
2200  Isaiah Barganier          =  -0.77      111  |   -1.02 2690 |   +0.25 1347 |  -19.83 3035 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Josh Ojianwuna            =  -0.77      112  |   +0.16 1494 |   -0.93 2643 |   +1.95 1399 |  Ohio St.
2202  Justus McNair             =  -0.77      200  |   -0.17 1868 |   -0.60 2353 |   -1.98 1778 |  Valparaiso
2203  De'Vion Lavergne          =  -0.77      198  |   -0.81 2518 |   +0.04 1604 |   -9.10 2437 |  Louisiana
2204  Larry Hughes II           =  -0.77      184  |   -1.04 2707 |   +0.27 1322 |  -11.09 2608 |  Sacramento St.
2205  EJ Ryans                  =  -0.77      249  |   +0.41 1224 |   -1.18 2839 |   +1.40 1442 |  South Dakota St.
2206  Trevor Roe                =  -0.77      312  |   -0.73 2454 |   -0.05 1694 |  -10.24 2534 |  Le Moyne
2207  Christian Henry           =  -0.77      171  |   -0.47 2216 |   -0.30 2008 |   -4.29 2011 |  Kent St.
2208  Peyton Smith              =  -0.78      204  |   -0.98 2663 |   +0.21 1390 |   -2.95 1883 |  Fairfield
2209  Kenneth Francis Jr.       =  -0.78      111  |   +0.36 1271 |   -1.14 2808 |   -5.96 2149 |  Brown
2210  Ethan Marten-Coney        =  -0.78       75  |   -0.64 2379 |   -0.14 1825 |  -15.33 2858 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  AT Manyuon                =  -0.78      163  |   -1.26 2860 |   +0.48 1076 |  -19.91 3039 |  Jackson St.
2212  JJ Chaikovsky             =  -0.78      124  |   -0.30 2018 |   -0.48 2225 |   -9.23 2444 |  Long Beach St.
2213  Joseph Hunter             =  -0.78      125  |   -0.21 1933 |   -0.57 2314 |  -21.11 3073 |  Southern U.
2214  Rickey Bradley            =  -0.79      281  |   -0.71 2443 |   -0.07 1749 |   -1.73 1753 |  VMI
2215  Xavier Thomas             =  -0.79      239  |   -1.99 3175 |   +1.20  447 |   -8.16 2351 |  Saint Peter's
2216  Isaiah Sullivan           =  -0.79      220  |   -0.39 2118 |   -0.40 2122 |   -2.91 1880 |  Delaware St.
2217  Duane Thompson            =  -0.79      252  |   -0.16 1848 |   -0.63 2386 |   -8.11 2348 |  Bryant
2218  Mykolaus Ivanauskas       =  -0.79      112  |   -0.45 2189 |   -0.35 2060 |   -2.20 1803 |  NIU
2219  Rollie Castineyra         =  -0.79       82  |   -1.38 2944 |   +0.59  964 |   -6.08 2161 |  Massachusetts
2220  Michelangelo Oberti       =  -0.79      245  |   +0.72  915 |   -1.51 3035 |   -2.41 1829 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Stef van Bussel           =  -0.80      196  |   -0.39 2123 |   -0.41 2126 |   -4.38 2015 |  South Dakota
2222  Jaren Curtis              =  -0.80       91  |   -0.05 1714 |   -0.74 2478 |  -24.13 3144 |  Wagner
2223  Martin Minarovjech        =  -0.80       93  |   -0.60 2341 |   -0.20 1893 |   -3.75 1960 |  Lamar University
2224  John Squire               =  -0.80      268  |   -0.82 2529 |   +0.03 1615 |   -4.40 2018 |  New Hampshire
2225  Chris Mubiru              =  -0.80      222  |   +0.80  857 |   -1.60 3071 |   -0.08 1583 |  Houston Christian
2226  Erik Taylor               =  -0.80      196  |   -0.03 1697 |   -0.77 2498 |   -9.61 2476 |  Presbyterian
2227  Hamoudy Mashhour          =  -0.80      157  |   +0.12 1542 |   -0.92 2630 |  -18.07 2988 |  Oakland
2228  Mason Watkins             =  -0.80      223  |   -1.74 3103 |   +0.94  621 |  -10.57 2560 |  North Florida
2229  Kole Grandison            =  -0.80       89  |   -0.13 1821 |   -0.67 2408 |   +6.64  969 |  Texas St.
2230  RJ Smith                  =  -0.80      165  |   -1.44 2970 |   +0.63  906 |   -5.10 2078 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Matt Bewley               =  -0.80       76  |   -0.90 2581 |   +0.09 1529 |  -18.32 2999 |  LIU
2232  Trevor Best               =  -0.81      291  |   -1.07 2732 |   +0.26 1334 |   +0.00 1573 |  East Carolina
2233  Bencao Vungo              =  -0.81      278  |   -0.54 2277 |   -0.27 1974 |  -18.30 2996 |  Texas Southern
2234  Michael Parrotta          =  -0.81      120  |   -0.55 2297 |   -0.26 1955 |   -7.61 2306 |  Quinnipiac
2235  Quinton Perkins II        =  -0.81      299  |   -0.10 1774 |   -0.71 2446 |   -9.37 2453 |  Mercer
2236  Malik Messina-Moore       =  -0.81      244  |   +0.46 1173 |   -1.27 2898 |   -1.72 1751 |  Illinois St.
2237  Jayden Williams           =  -0.81      177  |   -0.28 1991 |   -0.54 2277 |   -4.20 2005 |  Ga. Southern
2238  Vuk Boskovic              =  -0.82      222  |   -1.69 3087 |   +0.87  679 |  -14.63 2832 |  Bethune-Cookman
2239  Kaan Onat                 =  -0.82      169  |   -0.88 2566 |   +0.06 1570 |   -1.35 1710 |  UT Martin
2240  David Bolden              =  -0.82      415  |   -0.95 2624 |   +0.13 1488 |  -10.90 2589 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Taj Walters               =  -0.82      146  |   +0.11 1553 |   -0.93 2641 |   -9.55 2469 |  Little Rock
2242  Filip Radaković           =  -0.82      107  |   -0.68 2417 |   -0.14 1824 |   -2.87 1872 |  Lamar University
2243  Colby Duggan              =  -0.82      212  |   -1.26 2861 |   +0.44 1123 |   +6.43  984 |  Boston College
2244  Jae'Coby Osborne          =  -0.82      273  |   -0.75 2471 |   -0.07 1737 |   -8.18 2355 |  New Mexico St.
2245  Samuel Obenjo             =  -0.82      223  |   -1.28 2878 |   +0.45 1106 |  -13.82 2784 |  Robert Morris
2246  Izaiah Day                =  -0.82      111  |   +0.84  824 |   -1.67 3096 |  -13.25 2752 |  Morehead St.
2247  Afan Trnka                =  -0.82      230  |   -1.01 2681 |   +0.19 1419 |   -9.06 2432 |  Southern Ind.
2248  Hassan Koureissi          =  -0.83      188  |   -1.68 3085 |   +0.86  693 |   +0.61 1516 |  Fordham
2249  Derek Edmond              =  -0.83      299  |   -1.44 2977 |   +0.62  931 |   -6.01 2157 |  USC Upstate
2250  Torrey Brooks Jr          =  -0.83      163  |   -0.60 2339 |   -0.23 1924 |  -11.06 2606 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Matthew Hampton           =  -0.83      255  |   -0.36 2093 |   -0.47 2196 |   +0.53 1521 |  Chattanooga
2252  Ray Cuevas                =  -0.83      208  |   -2.21 3205 |   +1.38  351 |   -4.91 2060 |  Brown
2253  Kerrington Kiel           =  -0.83      256  |   -0.10 1778 |   -0.73 2458 |   -6.50 2204 |  Troy
2254  Josiah Sabino             =  -0.83      337  |   -0.24 1955 |   -0.59 2341 |   -5.58 2119 |  Manhattan
2255  Anthony Finkley           =  -0.83      244  |   -0.37 2096 |   -0.47 2201 |   -2.79 1866 |  La Salle
2256  Mateen Rafiq              =  -0.84      219  |   -0.26 1972 |   -0.58 2323 |   -0.63 1630 |  Cornell
2257  Isaiah Rogers             =  -0.84      133  |   -0.84 2537 |   +0.00 1636 |   +3.61 1249 |  Stanford
2258  Ray Adams                 =  -0.84      117  |   +0.05 1612 |   -0.89 2601 |   +3.56 1257 |  Seattle U
2259  Jake Blackburn            =  -0.84      115  |   -0.44 2183 |   -0.40 2114 |   -5.63 2123 |  Binghamton
2260  Mohamed Sankhe            =  -0.84      118  |   -1.11 2761 |   +0.27 1319 |   -8.17 2352 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Max Garcia-Plata          =  -0.84      104  |   -0.55 2295 |   -0.29 1998 |  -18.05 2987 |  UIW
2262  Misha Bednostin           =  -0.84      110  |   -0.84 2536 |   -0.01 1648 |   -9.76 2490 |  Lafayette
2263  Mihailo Stijovic          =  -0.85       94  |   -1.34 2916 |   +0.49 1066 |  -19.89 3038 |  Florida A&M
2264  Jaylin Craine             =  -0.85       85  |   -1.31 2898 |   +0.46 1095 |  -26.68 3189 |  Alcorn
2265  Jasir Rencher             =  -0.85       84  |   -0.85 2542 |   -0.00 1643 |   -2.34 1818 |  Washington
2266  Iliam Fevry               =  -0.85      172  |   +0.01 1656 |   -0.86 2574 |   -4.17 1998 |  South Dakota
2267  Chiante Tramble           =  -0.85       90  |   -0.23 1944 |   -0.63 2382 |   -9.93 2514 |  Northern Colo.
2268  Chamberlain Burgess       =  -0.86      177  |   -1.12 2766 |   +0.26 1338 |  -10.15 2529 |  Weber St.
2269  Jaylan Ouwinga            =  -0.86      311  |   -0.97 2651 |   +0.11 1511 |   -3.33 1917 |  Toledo
2270  Keyshawn Mitchell         =  -0.86      261  |   -0.71 2439 |   -0.15 1844 |   -3.53 1936 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Demari Williams           =  -0.86      107  |   +0.16 1490 |   -1.02 2713 |   -8.50 2381 |  UTSA
2272  Timo George               =  -0.86      202  |   -0.28 1999 |   -0.58 2325 |   -6.60 2208 |  Portland
2273  KaiMani Murdock           =  -0.87      133  |   -1.56 3033 |   +0.69  843 |   -8.02 2342 |  Lafayette
2274  Tomas Valentiny           =  -0.87       90  |   -0.83 2534 |   -0.04 1685 |   +0.00 1574 |  Stony Brook
2275  Yohandry Ortiz            =  -0.87      147  |   +0.16 1495 |   -1.03 2717 |  -14.65 2834 |  LSU New Orleans
2276  Jack Whitbourn            =  -0.87      216  |   +0.12 1540 |   -0.99 2692 |   +1.42 1440 |  Fordham
2277  Chase DeGraffenried       =  -0.87      181  |   -0.80 2513 |   -0.07 1738 |  -11.52 2632 |  Southern Utah
2278  Isaiah Kalala             =  -0.87       87  |   -1.33 2910 |   +0.45 1105 |   -8.80 2412 |  Longwood
2279  Jordan Stiemke            =  -0.88      309  |   -0.15 1841 |   -0.73 2457 |   -6.04 2159 |  Jacksonville St.
2280  Belal El Shakery          =  -0.88      125  |   +0.38 1254 |   -1.26 2893 |  -20.24 3050 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Rashawn Inglemon          =  -0.88      321  |   +1.34  485 |   -2.22 3220 |   -4.28 2010 |  Campbell
2282  Cameron Hiatt             =  -0.88      177  |   -0.06 1728 |   -0.82 2549 |   -7.11 2253 |  Dartmouth
2283  Quinn Costello            =  -0.88      222  |   +0.19 1467 |   -1.07 2751 |   -0.36 1609 |  Michigan
2284  Jack Riley                =  -0.88      290  |   -0.54 2287 |   -0.34 2053 |   -9.04 2429 |  Western Ill.
2285  Casmir Chavis             =  -0.88      271  |   -1.46 2985 |   +0.57  975 |   -0.59 1628 |  North Texas
2286  Jose Roberto Tanchyn      =  -0.88      200  |   -1.35 2927 |   +0.47 1090 |   +0.60 1517 |  San Diego
2287  Charles Barnes            =  -0.88      184  |   -0.46 2202 |   -0.42 2146 |   -9.88 2508 |  UNC Greensboro
2288  Justin Menard             =  -0.89      237  |   -0.13 1816 |   -0.76 2489 |   -1.20 1688 |  Colorado St.
2289  Travis Torain             =  -0.89      288  |   +0.46 1169 |   -1.34 2938 |   -8.49 2380 |  FDU
2290  David Wilson              =  -0.89      165  |   -0.63 2371 |   -0.26 1959 |   -9.65 2478 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Trent Middleton Jr.       =  -0.89      110  |   -0.71 2438 |   -0.18 1872 |   -8.72 2401 |  Louisiana
2292  Jaiun Simon               =  -0.89       96  |   -0.90 2583 |   +0.01 1626 |   +0.44 1533 |  Dayton
2293  Ian Imegwu                =  -0.89      110  |   -0.42 2150 |   -0.47 2199 |   -3.58 1940 |  Cornell
2294  Davion Cunningham         =  -0.89      119  |   +0.04 1625 |   -0.93 2648 |  -10.65 2565 |  Morehead St.
2295  Carey Booth               =  -0.89      350  |   +0.23 1423 |   -1.12 2797 |   -0.33 1606 |  Colorado St.
2296  Rashaad Davis             =  -0.90      260  |   +0.56 1080 |   -1.45 2999 |  -13.02 2739 |  Southern Utah
2297  Leo Beath                 =  -0.90      238  |   -0.11 1793 |   -0.78 2515 |   -6.42 2193 |  UC San Diego
2298  Zach Matulu               =  -0.90      241  |   +0.04 1627 |   -0.94 2653 |   -5.97 2150 |  UAlbany
2299  Clem Edomwonyin           =  -0.90      147  |   -0.58 2319 |   -0.32 2032 |   -6.81 2227 |  Drexel
2300  Trey Moss                 =  -0.90      186  |   +0.39 1246 |   -1.29 2910 |   -3.99 1979 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Andre Mills               =  -0.90      212  |   -0.36 2086 |   -0.54 2290 |   +1.17 1461 |  Maryland
2302  Kelvin Odih               =  -0.90      169  |   -0.53 2272 |   -0.37 2091 |   -0.36 1608 |  Fordham
2303  Thomas Batties II         =  -0.90      288  |   -1.67 3082 |   +0.77  773 |   -9.29 2449 |  Harvard
2304  Austin Goode              =  -0.90      161  |   -1.10 2749 |   +0.20 1410 |  -12.87 2727 |  Cal Poly
2305  Isaac Taveras             =  -0.90      310  |   -1.84 3143 |   +0.93  624 |   -6.35 2185 |  Southern Miss.
2306  DJ Daniel                 =  -0.90      123  |   -0.17 1872 |   -0.73 2462 |  -11.20 2615 |  Gardner-Webb
2307  Dre Kindell               =  -0.90      303  |   +0.42 1216 |   -1.32 2925 |   -0.42 1612 |  Drake
2308  Donovan Oday              =  -0.90      306  |   +0.91  767 |   -1.82 3139 |   -5.30 2096 |  Troy
2309  Nick Coval                =  -0.91      111  |   -1.62 3062 |   +0.71  828 |   +2.55 1340 |  Davidson
2310  Jack Smiley               =  -0.91      237  |   -0.27 1986 |   -0.64 2391 |   -3.36 1919 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Elijah Hayeems            =  -0.91       92  |   -1.44 2972 |   +0.53 1022 |   -8.46 2377 |  Bryant
2312  Ilja Kurucs               =  -0.91       83  |   -0.00 1671 |   -0.90 2613 |   -4.43 2025 |  Georgia Tech
2313  Augusto Cassia            =  -0.91      203  |   -1.83 3140 |   +0.92  637 |   +1.96 1398 |  UTEP
2314  Josh Townley-Thomas       =  -0.91      164  |   -0.43 2167 |   -0.48 2219 |   -6.46 2198 |  South Dakota
2315  Logan Rodriguez           =  -0.92       80  |   -1.86 3152 |   +0.94  617 |  -12.03 2673 |  Marist
2316  Justas Stonkus            =  -0.92      257  |   +0.03 1637 |   -0.94 2659 |   -3.59 1942 |  California Baptist
2317  Chace Watley              =  -0.92      314  |   +0.13 1522 |   -1.05 2739 |   -7.34 2277 |  Wofford
2318  Justin Payne              =  -0.92       92  |   -0.63 2375 |   -0.29 1991 |  -15.73 2874 |  Morehead St.
2319  Stephaun Walker           =  -0.92      219  |   -0.80 2506 |   -0.13 1809 |   -4.61 2036 |  Alabama A&M
2320  Mac Wrecke                =  -0.93       82  |   -1.90 3164 |   +0.98  595 |  -14.27 2814 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  AJ McPeters               =  -0.93       81  |   +0.50 1130 |   -1.43 2988 |  -17.89 2980 |  Nicholls
2322  Brandin Cummings          =  -0.93      132  |   +0.41 1217 |   -1.34 2936 |   -5.59 2120 |  Memphis
2323  Felipe Patino             =  -0.93      167  |   -1.11 2752 |   +0.18 1434 |  -11.72 2649 |  Stonehill
2324  Dom Aekins                =  -0.93      260  |   -0.83 2532 |   -0.10 1775 |   -4.74 2046 |  Youngstown St.
2325  Victor Yimga Moukouri     =  -0.93      125  |   -0.29 2010 |   -0.64 2390 |   -8.47 2378 |  Abilene Christian
2326  Patrick McDonough         =  -0.93       87  |   -0.60 2336 |   -0.33 2047 |   -7.38 2280 |  Army West Point
2327  Jaylen Jones              =  -0.93      162  |   +0.61 1020 |   -1.55 3047 |  -14.33 2816 |  Bethune-Cookman
2328  Farouk Muntari            =  -0.93       88  |   -1.68 3083 |   +0.74  791 |   -6.48 2203 |  Delaware St.
2329  Da'Mori Lytch             =  -0.93      150  |   +0.13 1535 |   -1.06 2747 |   -6.09 2164 |  App State
2330  Aaron Womack III          =  -0.93      194  |   -0.09 1770 |   -0.84 2567 |  -15.23 2855 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kelvin Amoako             =  -0.94      201  |   -0.60 2345 |   -0.33 2044 |   -5.46 2107 |  Youngstown St.
2332  David Jevtic              =  -0.94      262  |   +0.42 1206 |   -1.36 2955 |   -8.92 2423 |  FDU
2333  Uchenna Amene             =  -0.94       81  |   -0.78 2494 |   -0.16 1849 |  -11.03 2602 |  Central Mich.
2334  Cameron Love              =  -0.94      132  |   +0.11 1546 |   -1.06 2743 |   -1.86 1769 |  Kansas City
2335  Xavier Shegog             =  -0.94       76  |   -1.35 2929 |   +0.41 1158 |  -17.15 2948 |  West Ga.
2336  Caden Diggs               =  -0.94      107  |   +0.27 1379 |   -1.21 2862 |  -10.85 2585 |  Troy
2337  Bryan Ndjonga             =  -0.94      193  |   -0.72 2446 |   -0.23 1928 |   +0.81 1489 |  Stony Brook
2338  Andrew Hilman             =  -0.95      210  |   -0.26 1981 |   -0.68 2420 |   +0.32 1551 |  San Francisco
2339  AJ Patterson              =  -0.95      145  |   -0.47 2219 |   -0.47 2209 |   -6.64 2210 |  Air Force
2340  Taison Chatman            =  -0.95      206  |   -0.19 1896 |   -0.76 2491 |   -1.81 1766 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Bobby Crawford Jr         =  -0.95      167  |   -0.35 2083 |   -0.60 2346 |   -6.39 2188 |  UTRGV
2342  Tamaje Izuagbe            =  -0.95      137  |   -0.13 1810 |   -0.82 2550 |   -3.89 1971 |  Purdue Fort Wayne
2343  Robert Jennings           =  -0.95      119  |   -1.11 2760 |   +0.16 1459 |   -2.76 1862 |  Maryland
2344  Davis Kern                =  -0.95      214  |   +0.16 1488 |   -1.12 2795 |   +0.48 1526 |  South Dakota St.
2345  Isaiah Brown              =  -0.96       90  |   +0.11 1548 |   -1.07 2755 |  -16.48 2914 |  North Florida
2346  O'Marion Harvey           =  -0.96      112  |   -0.15 1840 |   -0.81 2540 |  -14.62 2831 |  Monmouth
2347  Desmond Williams          =  -0.96       84  |   -0.59 2332 |   -0.37 2090 |   -4.54 2031 |  South Alabama
2348  Kyler D'Augustino         =  -0.96      109  |   -1.23 2840 |   +0.26 1333 |   -4.00 1980 |  Ohio
2349  Kaidon Rayfield           =  -0.96      142  |   -1.24 2850 |   +0.28 1310 |  -11.54 2634 |  Northern Colo.
2350  Roi Behar                 =  -0.97      274  |   -1.10 2744 |   +0.13 1492 |   -8.78 2410 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Dalen Davis               =  -0.97      151  |   -1.44 2973 |   +0.47 1081 |   -5.55 2115 |  Princeton
2352  AJ Dixon                  =  -0.97       82  |   -0.58 2320 |   -0.39 2105 |   -6.85 2229 |  Utah Valley
2353  Easton Reagan             =  -0.97      190  |   -1.67 3081 |   +0.70  836 |   -4.41 2021 |  UC Riverside
2354  Kase Wynott               =  -0.97      270  |   -0.10 1781 |   -0.87 2582 |   -4.42 2024 |  Idaho
2355  Gage Howard               =  -0.97      143  |   -0.78 2496 |   -0.19 1881 |  -13.98 2799 |  Loyola Maryland
2356  Jack Collins              =  -0.97      288  |   -1.14 2782 |   +0.17 1449 |  -11.79 2653 |  Monmouth
2357  Devin Brown               =  -0.97      112  |   -0.96 2633 |   -0.01 1657 |   -8.90 2420 |  Alabama A&M
2358  Carson Schwieger          =  -0.97      166  |   -0.66 2398 |   -0.31 2021 |   -2.20 1804 |  Tulane
2359  Ryan Tolliver             =  -0.97      171  |   -0.58 2323 |   -0.39 2106 |   -9.10 2436 |  Northern Ky.
2360  Ian Smikle                =  -0.97      132  |   +0.36 1272 |   -1.33 2933 |  -11.63 2641 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Grant Stubblefield        =  -0.97      274  |   -0.90 2587 |   -0.07 1739 |   -9.32 2451 |  Omaha
2362  LoLo Rudolph              =  -0.98      113  |   -0.39 2121 |   -0.58 2329 |  -13.94 2793 |  Montana
2363  Ismail Habib              =  -0.98      302  |   -0.60 2335 |   -0.38 2101 |  -13.26 2753 |  UIW
2364  Dwayne Wimbley, Jr.       =  -0.98      294  |   -1.51 3016 |   +0.54 1011 |   -2.36 1822 |  Massachusetts
2365  Ashton Walker             =  -0.98      252  |   -0.93 2612 |   -0.05 1700 |  -12.08 2676 |  Monmouth
2366  Ben Ndour                 =  -0.98      223  |   -2.12 3191 |   +1.13  494 |  -17.49 2963 |  Florida A&M
2367  Rashaan Mbemba            =  -0.99      181  |   -0.39 2117 |   -0.60 2350 |   -3.52 1935 |  Colorado St.
2368  Veniamin Abosi            =  -0.99      151  |   -1.86 3151 |   +0.87  680 |   -1.61 1740 |  UC Davis
2369  Bennett Basich            =  -0.99      146  |   -1.17 2804 |   +0.18 1428 |   -3.83 1967 |  NIU
2370  Junseok Yeo               =  -0.99      225  |   -1.77 3115 |   +0.77  772 |   +6.76  961 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Mike White                =  -0.99      148  |   +0.16 1487 |   -1.16 2821 |  -17.83 2977 |  ULM
2372  Jaxon Richardson          =  -0.99      156  |   -0.00 1661 |   -0.99 2695 |   -3.44 1926 |  Alabama
2373  Dylan Faulkner            =  -1.00      260  |   +0.62 1011 |   -1.62 3080 |   +1.05 1470 |  Clemson
2374  Jotham Nweke              =  -1.00      108  |   -0.16 1856 |   -0.84 2561 |   -0.58 1626 |  Old Dominion
2375  Kenyon Aguino             =  -1.00       83  |   -0.73 2456 |   -0.27 1969 |  -17.22 2953 |  Montana
2376  Luke Flynn                =  -1.00      173  |   -0.12 1803 |   -0.88 2593 |  -12.29 2687 |  Wofford
2377  TJ.COPE                   =  -1.00      183  |   -0.98 2660 |   -0.02 1658 |   -9.39 2457 |  Tarleton St.
2378  Caleb Walker              =  -1.00      345  |   +0.09 1573 |   -1.09 2770 |   -3.72 1954 |  Air Force
2379  Babacar Sane              =  -1.01      119  |   -0.32 2047 |   -0.68 2421 |   +6.15 1019 |  St. John's (NY)
2380  Brandon Stores Jr.        =  -1.01      262  |   -1.16 2798 |   +0.15 1468 |  -12.22 2685 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Gabrielius Jokubauskas    =  -1.01      144  |   +0.19 1463 |   -1.20 2849 |   -9.71 2484 |  Northern Ky.
2382  Eli DeLaurier             =  -1.01      153  |   -0.37 2098 |   -0.64 2395 |   -3.44 1925 |  East Carolina
2383  Lureon Walker             =  -1.01       87  |   -1.03 2697 |   +0.02 1620 |  -16.14 2900 |  Monmouth
2384  Tarris Bouie              =  -1.01      100  |   -0.77 2487 |   -0.24 1942 |   -2.01 1785 |  Alabama
2385  Jordan Brathwaite         =  -1.01      267  |   -0.76 2478 |   -0.25 1953 |   -8.38 2369 |  Yale
2386  Abdoulaye Fall            =  -1.02      185  |   -1.79 3126 |   +0.77  775 |   -7.30 2269 |  UAlbany
2387  Teshaun Steele            =  -1.02      311  |   -1.45 2979 |   +0.43 1132 |   -6.34 2184 |  New Haven
2388  Tanner Thomas             =  -1.03      265  |   -0.53 2267 |   -0.50 2237 |   -8.73 2403 |  Hofstra
2389  Jayden Teat               =  -1.03      265  |   -0.42 2149 |   -0.60 2359 |  -10.71 2571 |  Le Moyne
2390  Jacob Hudson              =  -1.03       76  |   -1.23 2842 |   +0.20 1397 |  -28.48 3209 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Ore Odutayo               =  -1.03      271  |   -1.00 2678 |   -0.03 1675 |   -3.69 1951 |  Iona
2392  Redd Thompson Jr.         =  -1.03      337  |   -0.66 2395 |   -0.37 2095 |   -6.89 2235 |  Mount St. Mary's
2393  Ras Elijah Godbolt        =  -1.03      129  |   -1.29 2890 |   +0.26 1337 |  -12.47 2704 |  FDU
2394  Josh Holloway             =  -1.03      134  |   -0.58 2317 |   -0.46 2182 |   -6.11 2169 |  Memphis
2395  Yakhya Diop               =  -1.03      225  |   -1.07 2735 |   +0.04 1603 |   -6.41 2190 |  Mount St. Mary's
2396  Robert Cowherd            =  -1.04      166  |   +0.19 1464 |   -1.22 2871 |  -17.31 2956 |  ULM
2397  Kade Sebastian            =  -1.04      125  |   -0.12 1805 |   -0.91 2621 |  -11.44 2625 |  American
2398  Malachi Brown             =  -1.04      187  |   -0.85 2547 |   -0.19 1885 |   -7.98 2339 |  Western Caro.
2399  Jackson Furman            =  -1.05      242  |   -0.34 2065 |   -0.71 2441 |  -11.88 2660 |  Southeastern La.
2400  Jalen Haynes              =  -1.05      117  |   -0.80 2508 |   -0.25 1949 |   -2.82 1868 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Alessio Calamita          =  -1.05      135  |   -0.80 2515 |   -0.24 1945 |   -5.33 2098 |  Indiana St.
2402  Jeremiah Quigley          =  -1.05      326  |   -0.43 2159 |   -0.62 2373 |   -3.99 1978 |  Binghamton
2403  Braden Housley            =  -1.05      204  |   -0.12 1798 |   -0.93 2647 |   -2.10 1793 |  Utah Valley
2404  Caden Harris              =  -1.05      156  |   -0.34 2066 |   -0.71 2445 |  -16.44 2910 |  North Ala.
2405  Antoine Almuttar          =  -1.06      215  |   -0.28 2000 |   -0.77 2507 |  -11.33 2619 |  Northwestern St.
2406  Manasseh Stackhouse       =  -1.06      208  |   -0.47 2218 |   -0.58 2327 |   -3.21 1908 |  IU Indy
2407  Aiden Derkack             =  -1.06      297  |   -0.62 2367 |   -0.43 2155 |   +1.80 1413 |  Dayton
2408  Bukky Oboye               =  -1.06      152  |   +0.56 1079 |   -1.62 3078 |   +2.63 1334 |  Auburn
2409  Thomas Zorbas             =  -1.06       99  |   -0.32 2049 |   -0.73 2469 |  -12.40 2695 |  Oral Roberts
2410  Tyler Mrus                =  -1.06      270  |   -0.14 1823 |   -0.92 2634 |   -6.98 2243 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Jordan Cain               =  -1.06       98  |   -1.47 2992 |   +0.41 1165 |  -10.79 2574 |  Western Ill.
2412  Gregory Lawson            =  -1.06       81  |   -1.26 2856 |   +0.20 1411 |   -8.60 2396 |  Eastern Mich.
2413  Tyler Thompson            =  -1.06      216  |   -1.04 2702 |   -0.02 1670 |  -12.46 2702 |  Montana
2414  Shia Francis              =  -1.06       79  |   +0.10 1559 |   -1.17 2824 |  -30.15 3224 |  Eastern Ill.
2415  Gavin Edwards             =  -1.06       76  |   -0.33 2058 |   -0.74 2471 |  -24.84 3158 |  Wagner
2416  Abdou Khadre Kébé         =  -1.06      335  |   -0.87 2555 |   -0.20 1894 |   -7.17 2261 |  Mount St. Mary's
2417  Elijah Kelly              =  -1.06      177  |   -1.37 2939 |   +0.31 1283 |   -4.92 2062 |  Longwood
2418  DeVontes Cobbs            =  -1.06       80  |   -0.18 1877 |   -0.89 2599 |   -7.42 2285 |  Alabama A&M
2419  Ethan Greenberg           =  -1.07      178  |   +0.43 1202 |   -1.49 3028 |   -5.74 2132 |  Air Force
2420  Sam Donald                =  -1.07      328  |   +0.42 1213 |   -1.49 3023 |   -8.83 2416 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Daylon Dickerson          =  -1.07      175  |   -0.42 2147 |   -0.65 2398 |  -10.14 2527 |  West Florida
2422  Narit Chotikavanic        =  -1.07      223  |   -0.25 1961 |   -0.83 2553 |   -0.29 1601 |  SFA
2423  Hunter Te Ratana          =  -1.07      156  |   -1.12 2769 |   +0.05 1586 |  -16.89 2937 |  Mercyhurst
2424  Samuel Shoptaw            =  -1.07      153  |   -0.48 2224 |   -0.59 2345 |   -1.79 1764 |  South Alabama
2425  Courtney Wallace          =  -1.07      238  |   -0.85 2545 |   -0.22 1918 |   -6.95 2240 |  Yale
2426  Yaniel Rivera             =  -1.07      210  |   -1.58 3044 |   +0.51 1042 |   -7.45 2287 |  Abilene Christian
2427  Kellen Hampton            =  -1.07       81  |   -0.51 2256 |   -0.56 2305 |   -7.32 2274 |  Hawaii
2428  Leo Ricketts              =  -1.08      220  |   -0.55 2296 |   -0.52 2264 |  -14.31 2815 |  Loyola Maryland
2429  Kingston McKoy            =  -1.08      210  |   -0.89 2577 |   -0.19 1882 |   -6.27 2181 |  Colgate
2430  Malik Johnson             =  -1.08       86  |   -0.15 1842 |   -0.93 2639 |  -15.63 2871 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Amari Jedkins             =  -1.08       83  |   -0.54 2280 |   -0.54 2283 |  -17.38 2960 |  Montana
2432  Dusan Eric                =  -1.08       82  |   -1.12 2768 |   +0.04 1596 |  -12.01 2672 |  Manhattan
2433  Eddrin Bronson            =  -1.08      198  |   -0.75 2469 |   -0.33 2043 |   -5.84 2141 |  The Citadel
2434  Mooda Gittens             =  -1.08      132  |   -0.39 2119 |   -0.69 2431 |   -9.09 2435 |  Sacred Heart
2435  Bryson Cokley             =  -1.09      219  |   +0.03 1639 |   -1.11 2787 |   -7.49 2292 |  Elon
2436  Deion Ware                =  -1.09       87  |   -0.16 1855 |   -0.93 2637 |  -17.49 2964 |  Louisiana
2437  Franck Emmou              =  -1.09      213  |   -0.50 2244 |   -0.59 2339 |   -3.88 1970 |  Tarleton St.
2438  T'Johnn Brown             =  -1.10       95  |   -0.51 2251 |   -0.59 2337 |  -11.02 2601 |  UTRGV
2439  SIMMMARTEN.SAADI          =  -1.10       93  |   +0.08 1580 |   -1.18 2835 |  -17.81 2976 |  Central Ark.
2440  Tucker Anderson           =  -1.10      113  |   -0.76 2476 |   -0.34 2050 |  -13.94 2794 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Trey Patterson            =  -1.10      183  |   -0.70 2436 |   -0.40 2115 |   -9.81 2499 |  Saint Peter's
2442  Mohamed Diakite           =  -1.10      289  |   +0.11 1556 |   -1.21 2857 |  -10.28 2542 |  East Texas A&M
2443  Hunter Adam               =  -1.10      318  |   -0.49 2231 |   -0.62 2366 |   -5.42 2106 |  Portland
2444  David Simonovic           =  -1.10      202  |   -0.05 1718 |   -1.05 2736 |   -6.22 2178 |  Drexel
2445  Melvin Bell Jr.           =  -1.10      318  |   +0.39 1248 |   -1.49 3024 |   -7.64 2308 |  North Dakota St.
2446  Darius Kane               =  -1.10      211  |   -0.90 2585 |   -0.20 1901 |  -12.54 2707 |  N.C. Central
2447  TRE.BLASSINGAME           =  -1.11      186  |   -0.74 2462 |   -0.37 2085 |   -9.69 2481 |  William & Mary
2448  Cam McDaniels             =  -1.11      186  |   -0.00 1670 |   -1.10 2776 |   +2.56 1338 |  UTEP
2449  Josh Scott                =  -1.11      182  |   -0.79 2498 |   -0.32 2033 |  -11.85 2657 |  Lipscomb
2450  Aidan Braccia             =  -1.11       95  |   -0.48 2227 |   -0.63 2383 |   -4.39 2017 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  All Wright                =  -1.11      313  |   -0.46 2198 |   -0.65 2399 |   -0.16 1589 |  LMU (CA)
2452  Makhi Myles               =  -1.11      126  |   +1.05  661 |   -2.16 3213 |  -22.75 3120 |  Stetson
2453  Evan Morton               =  -1.11      210  |   -0.42 2148 |   -0.69 2428 |  -10.84 2581 |  UMBC
2454  Kevin de Kovachich        =  -1.11       82  |   -1.11 2755 |   -0.00 1644 |   -8.75 2406 |  Middle Tenn.
2455  Jeremiah Evans            =  -1.11       88  |   -1.29 2889 |   +0.18 1437 |  -16.13 2899 |  Louisiana
2456  Jamari Piercy             =  -1.11      200  |   -1.72 3099 |   +0.61  939 |  -14.36 2817 |  Coppin St.
2457  Yuto Yamanouchi-Williams  =  -1.12      131  |   -1.14 2787 |   +0.03 1613 |  -12.81 2723 |  Southern Ind.
2458  Samuele Miccoli           =  -1.12      307  |   -0.61 2351 |   -0.51 2249 |   -5.60 2121 |  Niagara
2459  Ashton Williamson         =  -1.12      117  |   -0.56 2304 |   -0.56 2300 |  -10.06 2522 |  Purdue Fort Wayne
2460  JR Jacobs                 =  -1.12      274  |   -0.31 2035 |   -0.81 2535 |   -8.91 2421 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  MJ Russell                =  -1.12      189  |   -0.39 2116 |   -0.73 2465 |   -2.57 1845 |  SFA
2462  Alexander Lesburt Jr.     =  -1.12      349  |   -0.65 2391 |   -0.47 2204 |   -4.42 2023 |  Merrimack
2463  ND Okafor                 =  -1.12      141  |   -1.26 2857 |   +0.13 1490 |   +1.11 1463 |  Mississippi St.
2464  Jaevian Alston            =  -1.13      104  |   -0.29 2005 |   -0.84 2564 |  -12.63 2714 |  Coastal Carolina
2465  Donovan Rakotonanahary    =  -1.13      195  |   -0.45 2188 |   -0.68 2418 |   -7.70 2314 |  Northern Ky.
2466  Ralfs Rudusans            =  -1.13      107  |   -1.06 2716 |   -0.07 1741 |   -8.58 2394 |  Lehigh
2467  Isaiah Buckley            =  -1.13      106  |   -1.10 2750 |   -0.02 1671 |  -15.90 2882 |  N.C. Central
2468  Collin Kuhl               =  -1.13      194  |   +0.72  911 |   -1.85 3151 |  -21.75 3095 |  Stetson
2469  Cameron Brown             =  -1.13      105  |   -0.33 2057 |   -0.80 2531 |  -13.38 2762 |  Little Rock
2470  Kam Martin                =  -1.13      302  |   -0.43 2161 |   -0.70 2435 |   -6.29 2182 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Lance Carr                =  -1.13      225  |   -1.41 2957 |   +0.28 1314 |  -17.35 2959 |  ULM
2472  Tim Walker                =  -1.13      210  |   -1.50 3005 |   +0.37 1208 |   -7.65 2309 |  New Haven
2473  Carson Vis                =  -1.13      317  |   +0.15 1500 |   -1.29 2906 |   -8.72 2402 |  UNI
2474  Nasir Mann                =  -1.13      415  |   +1.19  567 |   -2.32 3237 |   -7.91 2330 |  Queens (NC)
2475  Taj Glover                =  -1.13       81  |   -0.49 2238 |   -0.64 2397 |  -15.77 2875 |  Sacramento St.
2476  Trey Pettigrew            =  -1.13      108  |   -1.12 2765 |   -0.02 1661 |  -12.59 2712 |  Morgan St.
2477  Kaiden Myers              =  -1.14       89  |   -0.39 2125 |   -0.74 2476 |   -6.39 2189 |  Rice
2478  Shadrak Lasu              =  -1.14      147  |   -1.20 2825 |   +0.06 1573 |  -11.45 2626 |  Eastern Ky.
2479  Chris Komin               =  -1.14      274  |   +0.77  878 |   -1.91 3171 |   -9.57 2472 |  Northern Ariz.
2480  Amare Hereford            =  -1.14      296  |   +0.34 1303 |   -1.48 3017 |  -14.53 2826 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Tyler Weaver              =  -1.14       99  |   -0.37 2106 |   -0.77 2497 |   -6.71 2215 |  Utah Valley
2482  Jacob Hogarth             =  -1.14      135  |   -0.53 2273 |   -0.61 2363 |   -4.88 2055 |  James Madison
2483  Xander Alarie             =  -1.14      155  |   -1.37 2940 |   +0.23 1377 |   -7.08 2252 |  Bradley
2484  Mathok Majok              =  -1.15      127  |   -0.43 2160 |   -0.72 2450 |   -9.24 2445 |  Charleston So.
2485  Thomas Ndong              =  -1.15       95  |   -0.42 2152 |   -0.72 2455 |   -0.35 1607 |  Saint Mary's (CA)
2486  Vince Dawson III          =  -1.15      238  |   +0.09 1575 |   -1.24 2882 |  -10.27 2538 |  Morehead St.
2487  JJ Gray                   =  -1.15      189  |   +0.30 1344 |   -1.45 2997 |  -11.38 2622 |  Long Beach St.
2488  Sean Stewart              =  -1.15       83  |   -0.34 2069 |   -0.81 2538 |   -2.90 1877 |  Oregon
2489  Johann Pautsch            =  -1.15      134  |   -0.42 2142 |   -0.73 2466 |  -12.84 2724 |  Southern Ind.
2490  Kilian Brockhoff          =  -1.16      119  |   -0.78 2493 |   -0.38 2099 |   -7.39 2283 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Phoenix Gill              =  -1.16      180  |   -1.40 2951 |   +0.24 1363 |   -6.67 2211 |  Northwestern
2492  Cal Furnish               =  -1.16      214  |   -0.20 1906 |   -0.96 2668 |   -8.12 2350 |  Oral Roberts
2493  Bastien Rieber            =  -1.16      317  |   -0.15 1838 |   -1.01 2704 |   -6.41 2192 |  Niagara
2494  Caleb Zhu                 =  -1.16      132  |   -1.14 2783 |   -0.02 1664 |   -8.91 2422 |  Elon
2495  Max Iversen               =  -1.16      360  |   +1.40  449 |   -2.56 3249 |   -7.32 2275 |  North Dakota St.
2496  Jayden Wright             =  -1.16      211  |   -0.03 1698 |   -1.13 2802 |  -19.29 3026 |  Eastern Ill.
2497  Junior Sileu              =  -1.17       97  |   -1.05 2709 |   -0.12 1802 |  -18.94 3021 |  Nicholls
2498  Isaac Johnson             =  -1.17      144  |   -0.95 2621 |   -0.22 1916 |   -7.18 2262 |  Manhattan
2499  Austin Ball               =  -1.17      153  |   -0.76 2480 |   -0.41 2130 |  -13.89 2788 |  Eastern Ky.
2500  Vinny Sigona              =  -1.17      184  |   -0.62 2365 |   -0.55 2298 |  -12.78 2719 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Daeshun Ruffin            =  -1.17      159  |   -1.84 3146 |   +0.67  873 |  -24.99 3159 |  Jackson St.
2502  U-Mier Graham             =  -1.18      284  |   -0.73 2459 |   -0.44 2165 |   -7.31 2273 |  UAlbany
2503  Kai McGrew                =  -1.18       80  |   -0.77 2488 |   -0.40 2125 |  -14.05 2800 |  Ball St.
2504  Kevin Kearney             =  -1.18      133  |   -0.35 2079 |   -0.83 2559 |  -12.89 2728 |  Manhattan
2505  Jalyke Gaines-Wyatt       =  -1.18      398  |   -0.14 1829 |   -1.04 2733 |   -6.93 2237 |  Southern Miss.
2506  Clayton Mpiana            =  -1.18      144  |   -0.65 2392 |   -0.53 2269 |  -16.08 2892 |  Montana
2507  Seth Joba                 =  -1.18      195  |   +0.13 1525 |   -1.31 2921 |   -5.94 2147 |  Idaho
2508  RJ Taylor                 =  -1.18      251  |   -0.07 1747 |   -1.11 2783 |  -18.23 2993 |  Oakland
2509  Andre Ngomabie            =  -1.18      135  |   -0.64 2386 |   -0.54 2282 |   -8.31 2362 |  South Carolina St.
2510  Colby Garland             =  -1.19      276  |   -0.75 2466 |   -0.44 2162 |   -0.85 1652 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jeremiah Hammond          =  -1.19      169  |   +0.13 1531 |   -1.32 2923 |  -11.62 2640 |  Northern Colo.
2512  Nedas Cholevinskas        =  -1.19       90  |   -0.47 2213 |   -0.72 2451 |  -12.19 2682 |  Quinnipiac
2513  Cole Kirouac              =  -1.19      123  |   -1.46 2989 |   +0.27 1323 |   -0.64 1631 |  Georgia Tech
2514  Cooper Kesler             =  -1.19      324  |   -0.46 2199 |   -0.73 2464 |   -5.55 2116 |  Lafayette
2515  Ahmad Henderson II        =  -1.19      156  |   -1.49 2999 |   +0.30 1288 |   -0.77 1648 |  UIC
2516  DJ Dudley                 =  -1.20      221  |   -1.53 3024 |   +0.33 1253 |  -11.06 2604 |  New Mexico St.
2517  Ozgur Cengiz              =  -1.20      111  |   -0.58 2316 |   -0.62 2376 |   -5.38 2104 |  Stony Brook
2518  Eric Mejia                =  -1.20      111  |   -0.85 2543 |   -0.35 2070 |  -10.05 2520 |  Fairfield
2519  Isaiah Alexander          =  -1.20      196  |   -0.71 2440 |   -0.50 2236 |   -8.80 2413 |  West Florida
2520  Hunter Vaughn             =  -1.21      173  |   -1.14 2788 |   -0.06 1720 |   -8.76 2407 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Drew Haffner              =  -1.21      120  |   -0.26 1980 |   -0.94 2657 |   -9.72 2486 |  Abilene Christian
2522  Donovan Hunter            =  -1.21      155  |   -0.42 2145 |   -0.79 2520 |  -14.22 2810 |  Southern Ind.
2523  Jaquan Johnson            =  -1.21      169  |   -0.32 2040 |   -0.89 2602 |   +3.13 1305 |  Iowa St.
2524  Andre Wright Jr.          =  -1.21      320  |   +0.14 1520 |   -1.35 2941 |   -5.52 2109 |  Campbell
2525  Isaiah Campbell-Finch     =  -1.22      119  |   -0.26 1976 |   -0.96 2666 |   -7.67 2311 |  Samford
2526  Raphel Laurent            =  -1.22      224  |   -0.44 2186 |   -0.77 2503 |   -7.46 2288 |  Central Conn. St.
2527  Max Green                 =  -1.22      228  |   -0.97 2650 |   -0.24 1943 |   -2.34 1820 |  Col. of Charleston
2528  Melian Martinez           =  -1.22       89  |   -0.67 2411 |   -0.54 2289 |  -21.48 3083 |  Bethune-Cookman
2529  Shamiere Green            =  -1.22      235  |   -1.30 2893 |   +0.08 1549 |   -8.35 2365 |  Lindenwood
2530  Kaleb Siler               =  -1.22      173  |   -1.31 2899 |   +0.09 1533 |   -6.02 2158 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Ben Tweedy                =  -1.22      197  |   -0.80 2509 |   -0.42 2145 |   -8.36 2366 |  Manhattan
2532  Jacob Huggins             =  -1.22      169  |   -0.31 2029 |   -0.91 2623 |   -5.53 2111 |  Princeton
2533  Dylan Rowe                =  -1.22      133  |   +0.01 1653 |   -1.23 2877 |   -9.62 2477 |  Missouri St.
2534  Quincy Allen              =  -1.22      236  |   -0.05 1717 |   -1.17 2826 |  -12.91 2730 |  Southeastern La.
2535  Kellen Robinson           =  -1.23      104  |   -0.93 2606 |   -0.30 2009 |  -12.66 2716 |  Lindenwood
2536  Kjay Bradley              =  -1.23      263  |   -0.72 2452 |   -0.50 2246 |   -0.91 1658 |  CSU Bakersfield
2537  Jayden Hastings           =  -1.23       79  |   -0.80 2505 |   -0.43 2156 |   -3.09 1898 |  Cincinnati
2538  Langston Hackworth        =  -1.23       94  |   -0.66 2404 |   -0.57 2310 |  -16.54 2919 |  Presbyterian
2539  Ladji Dembele             =  -1.23      165  |   +0.25 1401 |   -1.48 3020 |   -9.75 2487 |  Washington St.
2540  Yoda Oke                  =  -1.24      189  |   +0.53 1100 |   -1.77 3132 |   -9.77 2492 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Dylan Godfrey             =  -1.25      243  |   -0.24 1957 |   -1.00 2700 |   -5.20 2089 |  Binghamton
2542  Chris Walker              =  -1.25      244  |   -1.50 3013 |   +0.25 1351 |  -15.88 2880 |  Norfolk St.
2543  Nehemiah Turner           =  -1.26      125  |   -0.87 2560 |   -0.38 2104 |  -14.82 2838 |  Jacksonville
2544  Jean Paul Ndong           =  -1.26      109  |   -0.88 2568 |   -0.37 2096 |  -15.04 2847 |  UMBC
2545  Karmani Gregory           =  -1.26      271  |   -1.17 2805 |   -0.09 1760 |   -3.25 1911 |  Indiana St.
2546  Sentinel Moore            =  -1.26      178  |   -0.64 2383 |   -0.62 2368 |   -7.93 2332 |  Campbell
2547  Ja'Caiden Cone            =  -1.26      100  |   -0.60 2337 |   -0.66 2404 |  -11.28 2617 |  South Carolina St.
2548  Gio Sanford               =  -1.26      178  |   -1.24 2847 |   -0.02 1659 |  -13.53 2772 |  Southeastern La.
2549  Chandler Thomas           =  -1.26       80  |   -0.30 2017 |   -0.96 2676 |  -17.89 2981 |  N.C. Central
2550  Dionjahe Thomas           =  -1.26      109  |   -0.92 2599 |   -0.34 2059 |  -15.38 2861 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Omer Mayer                =  -1.27      150  |   -1.92 3167 |   +0.66  883 |   -3.46 1929 |  Purdue
2552  Jace Posey                =  -1.27      242  |   +0.38 1252 |   -1.65 3089 |   -6.86 2232 |  UTRGV
2553  Josh Pickett              =  -1.27      244  |   -1.65 3074 |   +0.38 1196 |  -13.08 2743 |  LIU
2554  Julian Greer              =  -1.27       77  |   -0.51 2257 |   -0.76 2492 |  -32.74 3242 |  Southern U.
2555  Delyle Williams           =  -1.28      163  |   -0.41 2138 |   -0.87 2585 |  -19.11 3024 |  Jackson St.
2556  Zoumana Traore            =  -1.28      253  |   -2.77 3252 |   +1.49  280 |   -7.87 2326 |  New Haven
2557  Peter Da Cruz             =  -1.28      147  |   -1.13 2779 |   -0.15 1834 |  -16.82 2934 |  Hampton
2558  EJ Mosley                 =  -1.28      246  |   -0.21 1917 |   -1.07 2759 |   -5.10 2077 |  Purdue Fort Wayne
2559  Naas Cunningham           =  -1.28      253  |   -0.46 2203 |   -0.82 2546 |   -7.72 2315 |  Jacksonville St.
2560  Alijah Curry              =  -1.28       78  |   -2.42 3230 |   +1.14  491 |  -16.83 2935 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Harrison Pickett          =  -1.28      121  |   -1.69 3094 |   +0.41 1159 |  -34.98 3249 |  Ark.-Pine Bluff
2562  Jerry Guerrero            =  -1.28      126  |   +0.44 1190 |   -1.72 3115 |  -15.11 2853 |  Canisius
2563  Alex Cotton               =  -1.28      261  |   -1.55 3029 |   +0.27 1329 |   -4.53 2029 |  Howard
2564  Jordyn Buchanan           =  -1.28      172  |   -1.06 2724 |   -0.22 1917 |   -3.94 1976 |  East Carolina
2565  Spencer Elliott           =  -1.29      111  |   -0.88 2564 |   -0.41 2136 |   -3.62 1944 |  UNCW
2566  Will Mortimore            =  -1.29      127  |   +0.07 1593 |   -1.36 2956 |   -7.54 2299 |  Col. of Charleston
2567  William Kassi             =  -1.29      138  |   -0.00 1665 |   -1.29 2909 |  -22.05 3102 |  Oakland
2568  RChaun King               =  -1.29      140  |   -1.10 2746 |   -0.19 1889 |  -25.19 3161 |  Southern U.
2569  Jalik Dunkley             =  -1.29      237  |   -0.87 2554 |   -0.43 2150 |  -13.48 2767 |  Robert Morris
2570  Lohan Stephane Djiya      =  -1.29      137  |   -1.32 2907 |   +0.03 1612 |  -17.44 2962 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Lucas Scroggins           =  -1.30      141  |   -0.54 2284 |   -0.75 2488 |   -2.57 1847 |  UIC
2572  DeAndre Lewis             =  -1.30      151  |   -0.40 2127 |   -0.90 2609 |   -7.86 2323 |  Purdue Fort Wayne
2573  Thiago Sucatzky           =  -1.30      191  |   +0.01 1650 |   -1.31 2918 |  -22.03 3101 |  Stetson
2574  Noah Collier              =  -1.30      246  |   -0.07 1737 |   -1.23 2878 |   -3.55 1938 |  La Salle
2575  Jordan Gabriel            =  -1.30      207  |   -1.01 2680 |   -0.29 1995 |   -5.02 2069 |  Marist
2576  Aidan Losiewicz           =  -1.30      132  |   -0.17 1860 |   -1.14 2807 |  -10.24 2535 |  New Haven
2577  Casey Jones               =  -1.30      123  |   -0.98 2655 |   -0.32 2039 |  -10.26 2537 |  Washington St.
2578  Cam Lowe                  =  -1.30      275  |   +1.48  401 |   -2.78 3261 |   -9.27 2448 |  Wofford
2579  Cameron Wallace           =  -1.30      262  |   -0.00 1666 |   -1.30 2914 |   -7.90 2329 |  Southern Miss.
2580  Robert Davis Jr.          =  -1.31      222  |   +0.09 1571 |   -1.40 2975 |   -9.82 2501 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Brady Shoulders           =  -1.31      311  |   -0.11 1792 |   -1.20 2851 |  -10.47 2555 |  Mercer
2582  Camaren Sparrow           =  -1.31      288  |   -1.58 3043 |   +0.27 1325 |  -14.58 2829 |  Coppin St.
2583  Hayden Wood               =  -1.31      204  |   +0.13 1526 |   -1.44 2992 |  -12.38 2693 |  Jacksonville
2584  Makai Kvamme              =  -1.31      326  |   -0.28 1996 |   -1.03 2720 |   -9.21 2442 |  Western Ill.
2585  Zion Wilburn              =  -1.31      107  |   -0.35 2077 |   -0.97 2677 |   -3.74 1958 |  Georgia St.
2586  Fidel Rotta               =  -1.31      216  |   -0.21 1928 |   -1.10 2775 |   -8.86 2418 |  Niagara
2587  Tarik Fadel Mula          =  -1.31       75  |   -1.08 2738 |   -0.23 1937 |  -10.11 2526 |  IU Indy
2588  Kenyon Goodin             =  -1.31      294  |   -1.03 2695 |   -0.28 1987 |   -9.55 2470 |  Bellarmine
2589  Stephen Osei              =  -1.32       98  |   -0.64 2381 |   -0.68 2412 |  -20.43 3057 |  Monmouth
2590  Kam Sanders               =  -1.32      346  |   +0.52 1113 |   -1.84 3147 |   -4.54 2030 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Rokas Zilys               =  -1.32      184  |   -0.06 1732 |   -1.26 2894 |   -5.13 2082 |  VMI
2592  Rich Brisco               =  -1.32      290  |   -1.02 2689 |   -0.30 2006 |  -16.11 2896 |  Rider
2593  Jaxon Olvera              =  -1.32      283  |   -0.28 2004 |   -1.04 2730 |   -6.08 2160 |  Portland
2594  Ayuba Bryant Jr.          =  -1.33      199  |   -1.14 2784 |   -0.18 1874 |  -11.09 2607 |  North Florida
2595  Max Langenfeld            =  -1.33      264  |   -0.07 1736 |   -1.26 2895 |   -3.31 1916 |  Evansville
2596  Kyle Marshall             =  -1.33      119  |   -0.85 2541 |   -0.48 2224 |  -17.40 2961 |  Bucknell
2597  Clayton Everett, Jr       =  -1.33      101  |   -1.11 2754 |   -0.22 1920 |  -12.22 2684 |  South Carolina St.
2598  Mateo Esmeraldo           =  -1.34      329  |   -0.19 1892 |   -1.14 2812 |  -10.81 2576 |  Lipscomb
2599  Josh Akpovwa              =  -1.34      107  |   -1.16 2799 |   -0.18 1871 |  -27.00 3195 |  Texas Southern
2600  Richie Rosa               =  -1.34      149  |   -1.36 2932 |   +0.01 1625 |  -18.48 3005 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  David Castillo            =  -1.34      253  |   -0.43 2168 |   -0.91 2618 |   +0.95 1478 |  Santa Clara
2602  Brandon Hardy             =  -1.35      254  |   -0.26 1975 |   -1.09 2766 |   -7.60 2305 |  Grambling
2603  Benjamin Thornbrue        =  -1.35      192  |   -1.02 2693 |   -0.32 2037 |   -8.78 2409 |  Bradley
2604  Gustav Knudsen            =  -1.35      306  |   -1.69 3092 |   +0.34 1237 |   -0.52 1623 |  San Francisco
2605  Seifeldin Hendawy         =  -1.35      260  |   -0.33 2052 |   -1.02 2712 |   -8.95 2425 |  Winthrop
2606  Tyler McKinley            =  -1.35      117  |   -1.07 2727 |   -0.29 1989 |   -2.66 1854 |  Charlotte
2607  Brandon Arnold            =  -1.35      118  |   -1.36 2933 |   +0.01 1631 |   -9.84 2503 |  Marist
2608  Davee Flowers             =  -1.35      159  |   -0.01 1673 |   -1.35 2942 |  -14.25 2813 |  Western Ill.
2609  Evan Haywood              =  -1.35      272  |   +0.28 1374 |   -1.63 3084 |   -1.36 1712 |  Pepperdine
2610  Bobby Montgomery Jr.      =  -1.35      212  |   -1.83 3141 |   +0.47 1080 |   -7.15 2259 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Will Fowler               =  -1.36      148  |   -1.51 3018 |   +0.15 1464 |  -13.23 2750 |  Canisius
2612  Wilguens Junior Exacte    =  -1.37      301  |   -0.85 2539 |   -0.52 2263 |   -8.53 2387 |  Mount St. Mary's
2613  Isaac Ondekane            =  -1.37      183  |   +0.10 1563 |   -1.47 3015 |  -14.21 2808 |  Omaha
2614  Mekhi Connor              =  -1.37      203  |   -1.57 3037 |   +0.20 1408 |  -15.99 2889 |  UIW
2615  Bryce Eaton               =  -1.37      257  |   -1.95 3170 |   +0.58  969 |   -8.51 2385 |  Saint Peter's
2616  Trey Brown                =  -1.37      235  |   -1.56 3032 |   +0.19 1420 |  -13.47 2766 |  N.C. Central
2617  Duor Duor                 =  -1.37      173  |   -0.66 2400 |   -0.71 2444 |  -12.99 2734 |  N.C. Central
2618  Mekhi Fitts               =  -1.38      222  |   -1.53 3026 |   +0.16 1463 |  -10.46 2552 |  Grambling
2619  Trey Beamer               =  -1.38      267  |   -0.92 2597 |   -0.47 2192 |   -1.63 1742 |  FIU
2620  Corey Caulker             =  -1.38      218  |   -0.70 2437 |   -0.68 2415 |   -3.11 1899 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Jonny Jordan Jr.          =  -1.39      244  |   -0.96 2635 |   -0.43 2151 |  -11.95 2666 |  Omaha
2622  SAM.SIMMONS               =  -1.39      104  |   -0.19 1893 |   -1.20 2847 |   -9.15 2438 |  Richmond
2623  Trevion LaBeaux           =  -1.39      144  |   -0.22 1936 |   -1.17 2828 |   -8.70 2400 |  Western Ky.
2624  Jordan Briggs             =  -1.39      185  |   -1.07 2731 |   -0.32 2034 |  -16.70 2928 |  Detroit Mercy
2625  Vasean Allette            =  -1.39      230  |   -0.90 2580 |   -0.49 2233 |  -14.08 2801 |  LIU
2626  Dylan Sanders             =  -1.39      192  |   -0.08 1758 |   -1.31 2917 |  -16.12 2898 |  Southern Utah
2627  Joshua Ingram             =  -1.39      244  |   -0.56 2300 |   -0.83 2560 |   -4.03 1987 |  Lehigh
2628  Cole Scherer              =  -1.39      216  |   -1.77 3120 |   +0.38 1192 |  -16.15 2901 |  Eastern Wash.
2629  Marcos Gonzales           =  -1.39       87  |   -0.02 1685 |   -1.37 2961 |  -16.69 2927 |  The Citadel
2630  Ylan Esso Essis           =  -1.39      224  |   -0.77 2481 |   -0.63 2379 |   -3.43 1924 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Alex Bruskotter           =  -1.40      148  |   -1.39 2946 |   -0.01 1649 |  -15.10 2852 |  Cleveland St.
2632  Noah Amenhauser           =  -1.40      215  |   +0.32 1328 |   -1.72 3113 |  -10.66 2567 |  Long Beach St.
2633  Jermaurhiyun Anderson     =  -1.40      103  |   -1.50 3009 |   +0.10 1523 |  -13.66 2781 |  UNC Asheville
2634  Joao Panzo                =  -1.40       95  |   -1.65 3072 |   +0.25 1356 |  -10.10 2524 |  VMI
2635  Cristian Sanon            =  -1.40      261  |   -0.93 2611 |   -0.47 2207 |  -12.11 2679 |  N.C. Central
2636  Jamese Jordan             =  -1.41      144  |   -1.00 2671 |   -0.41 2128 |  -18.00 2983 |  Norfolk St.
2637  Isaiah Vick               =  -1.41      216  |   -1.70 3097 |   +0.30 1294 |  -11.66 2644 |  Northwestern St.
2638  Marcus Wilson             =  -1.41      198  |   -0.90 2589 |   -0.50 2242 |  -12.54 2709 |  Sacramento St.
2639  Miles Klapper             =  -1.41      263  |   -0.06 1723 |   -1.35 2948 |   -5.88 2144 |  Idaho
2640  Treysen Eaglestaff        =  -1.41      200  |   -0.08 1755 |   -1.33 2928 |   -9.45 2465 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jaylen Curry              =  -1.41      252  |   -0.94 2618 |   -0.47 2210 |   +3.00 1315 |  Virginia Tech
2642  Etienne Strothers         =  -1.41      212  |   -1.35 2928 |   -0.06 1722 |  -14.88 2840 |  Hampton
2643  Jordan Blair              =  -1.42       90  |   -1.23 2841 |   -0.19 1883 |  -14.70 2835 |  Missouri St.
2644  Sebastian Robinson        =  -1.42      147  |   +0.68  955 |   -2.10 3203 |  -11.60 2637 |  A&M-Corpus Christi
2645  Anastasios Rozakeas       =  -1.43      140  |   -1.81 3136 |   +0.39 1183 |  -11.75 2650 |  Mount St. Mary's
2646  Reece Robinson            =  -1.43      165  |   -0.27 1985 |   -1.16 2822 |   -5.65 2125 |  North Texas
2647  Gus Etchison              =  -1.43      252  |   +0.47 1158 |   -1.90 3169 |   -5.35 2100 |  IU Indy
2648  Parby Kabamba             =  -1.43       98  |   -0.60 2347 |   -0.83 2557 |  -11.51 2631 |  Radford
2649  Noah Shelby               =  -1.44      254  |   +0.11 1558 |   -1.54 3045 |   -4.90 2057 |  UT Arlington
2650  Mason Blackwood           =  -1.44      134  |   -0.55 2298 |   -0.88 2597 |   -4.71 2043 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Iverson King              =  -1.44      145  |   -0.09 1762 |   -1.35 2947 |  -13.01 2737 |  Presbyterian
2652  Connor Sevilla            =  -1.44      187  |   -0.88 2563 |   -0.57 2313 |   -1.27 1699 |  UC Davis
2653  Luke Hunger               =  -1.44      181  |   +0.04 1623 |   -1.49 3021 |   +1.97 1396 |  Boston College
2654  Riley Parker              =  -1.45      282  |   -0.65 2388 |   -0.80 2530 |   -6.80 2225 |  Portland
2655  Jaylen Peterson           =  -1.45      294  |   -0.39 2122 |   -1.06 2744 |  -11.68 2647 |  Presbyterian
2656  N'famara Dabo             =  -1.45      302  |   -0.98 2659 |   -0.47 2195 |   -4.38 2016 |  Brown
2657  Daniel Thomas             =  -1.45      285  |   -0.59 2331 |   -0.86 2577 |   -9.39 2456 |  UNC Asheville
2658  Always Wright             =  -1.45      135  |   -0.02 1688 |   -1.43 2989 |  -11.92 2662 |  UTRGV
2659  Macarhy Morris            =  -1.45      298  |   -0.53 2265 |   -0.93 2640 |  -12.45 2701 |  Idaho St.
2660  Alex Doyle                =  -1.45      138  |   -0.48 2228 |   -0.97 2681 |  -22.62 3115 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Jeremy Nyakundi           =  -1.46       85  |   -0.85 2540 |   -0.61 2362 |  -35.58 3251 |  Ark.-Pine Bluff
2662  Andrija Radojevic         =  -1.46      105  |   -0.23 1952 |   -1.23 2875 |  -12.13 2680 |  North Dakota
2663  Daniil Glazkov            =  -1.46      113  |   -1.43 2964 |   -0.03 1682 |  -13.94 2795 |  Vermont
2664  Ethan Duncan              =  -1.46      201  |   -0.47 2212 |   -0.99 2694 |   -5.96 2148 |  California Baptist
2665  Joven Dulay               =  -1.46      127  |   +0.34 1292 |   -1.81 3135 |  -14.25 2812 |  Idaho St.
2666  Garrett Shoemaker         =  -1.47      246  |   +0.80  853 |   -2.27 3227 |  -13.02 2738 |  Southeastern La.
2667  Chip Brunt                =  -1.47      100  |   -1.26 2859 |   -0.21 1910 |  -23.67 3136 |  Jackson St.
2668  Travelle Bryson           =  -1.47      134  |   -0.55 2291 |   -0.92 2633 |  -11.66 2645 |  Western Caro.
2669  Ebenezer Ogoh             =  -1.47       87  |   -0.72 2447 |   -0.75 2487 |  -25.85 3174 |  UMES
2670  Jayden Thomas             =  -1.47      155  |   -0.14 1827 |   -1.34 2934 |  -17.73 2971 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Danilo Jovanovich         =  -1.47      320  |   +0.14 1517 |   -1.61 3074 |  -15.53 2865 |  Milwaukee
2672  Erik Oliver-Bush          =  -1.48      246  |   -2.80 3254 |   +1.32  372 |   -6.87 2233 |  New Hampshire
2673  JT Rock                   =  -1.48       85  |   -0.70 2433 |   -0.78 2512 |  -14.42 2821 |  Kansas St.
2674  Nasir Whitlock            =  -1.48      217  |   -1.26 2864 |   -0.22 1912 |   +0.74 1499 |  Georgia Tech
2675  Lewis Walker              =  -1.48      139  |   +0.39 1237 |   -1.87 3156 |   -1.54 1731 |  UCF
2676  Greyson Uelmen            =  -1.48      301  |   +0.46 1166 |   -1.94 3179 |   -9.41 2460 |  UNI
2677  Ryan Abelman              =  -1.48      258  |   +0.84  831 |   -2.32 3235 |  -10.53 2559 |  Northern Ariz.
2678  Marcus Banks              =  -1.48      258  |   -0.59 2328 |   -0.90 2607 |   -8.18 2353 |  The Citadel
2679  EJ Smith                  =  -1.49      128  |   +0.33 1315 |   -1.82 3140 |  -16.10 2895 |  Presbyterian
2680  Antonio Shannon           =  -1.49      196  |   -0.08 1757 |   -1.41 2981 |  -10.10 2523 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Vophcy Prophete           =  -1.49      163  |   -0.52 2261 |   -0.97 2680 |  -13.46 2765 |  FDU
2682  Alex Kazanecki            =  -1.50      111  |   -0.96 2631 |   -0.54 2281 |   -8.31 2361 |  Delaware
2683  Jaelon Germany            =  -1.50      284  |   -1.29 2888 |   -0.21 1906 |  -10.85 2584 |  Holy Cross
2684  Hugo Tidare               =  -1.51      231  |   -0.16 1851 |   -1.35 2943 |  -12.54 2708 |  Lipscomb
2685  Brandon McCreesh          =  -1.51      297  |   -1.37 2938 |   -0.14 1822 |  -15.92 2885 |  UIW
2686  Josh Smith                =  -1.51      122  |   -0.72 2444 |   -0.79 2526 |   -4.03 1986 |  Duquesne
2687  Dalman Alexander          =  -1.51      187  |   -1.20 2831 |   -0.31 2017 |  -12.80 2721 |  Morehead St.
2688  Ahmed Nedal Abdelrahman   =  -1.51      181  |   -0.21 1931 |   -1.30 2913 |  -21.37 3078 |  Texas Southern
2689  Tre Norman                =  -1.51      277  |   -0.15 1846 |   -1.36 2950 |  -16.30 2906 |  Milwaukee
2690  Sublime Gbiegba           =  -1.52      165  |   -0.05 1716 |   -1.46 3006 |  -11.59 2636 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  K'Jei Parker              =  -1.52      159  |   -1.61 3058 |   +0.09 1534 |   -9.25 2446 |  Ball St.
2692  Darrion Baker             =  -1.53      180  |   -1.28 2883 |   -0.25 1950 |  -10.46 2553 |  SIUE
2693  Lyndell Buckingham Jr.    =  -1.53      129  |   -0.42 2144 |   -1.11 2788 |  -19.60 3029 |  Jacksonville
2694  Nathan Kirk               =  -1.53      134  |   -0.17 1871 |   -1.36 2952 |   -6.25 2180 |  Iona
2695  Cameron McNamee           =  -1.53      179  |   +0.08 1584 |   -1.61 3076 |   -8.07 2346 |  Dartmouth
2696  Robert Hinton             =  -1.53      284  |   -0.68 2414 |   -0.86 2571 |  -10.84 2582 |  Harvard
2697  Andrew Alia               =  -1.54      258  |   +0.01 1652 |   -1.55 3048 |   -3.00 1888 |  Drake
2698  Landyn Colyer             =  -1.54      192  |   -1.28 2877 |   -0.26 1963 |   -7.47 2290 |  Middle Tenn.
2699  Jalen Kampen              =  -1.54      184  |   -0.08 1756 |   -1.46 3007 |  -10.71 2570 |  Central Mich.
2700  Tameron Ferguson          =  -1.54      307  |   -0.39 2124 |   -1.15 2817 |   +3.31 1283 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Doyel Cockrill III        =  -1.55      272  |   -0.79 2502 |   -0.75 2484 |  -12.62 2713 |  Nicholls
2702  Jaelyn Lee                =  -1.55      161  |   -0.17 1874 |   -1.37 2959 |  -23.16 3127 |  Prairie View
2703  Declan Ryan               =  -1.55      105  |   -0.98 2658 |   -0.57 2312 |  -15.56 2867 |  Holy Cross
2704  Arius Alijosius           =  -1.55      256  |   -1.88 3155 |   +0.33 1251 |  -11.10 2609 |  Holy Cross
2705  Jahki Howard              =  -1.55      235  |   +0.57 1072 |   -2.12 3206 |  -14.47 2823 |  LIU
2706  Ace Flagg                 =  -1.55      310  |   -1.33 2911 |   -0.22 1919 |   -9.02 2428 |  Maine
2707  Gavin Welch               =  -1.55      267  |   -0.03 1696 |   -1.52 3037 |  -21.56 3087 |  Eastern Ill.
2708  Mark Brown                =  -1.55      236  |   -0.10 1775 |   -1.46 3000 |  -13.48 2768 |  Utah Tech
2709  Diego Roman               =  -1.55      192  |   -1.25 2854 |   -0.30 2013 |   -4.00 1981 |  South Alabama
2710  Horace Simmons Jr.        =  -1.55       76  |   -1.12 2764 |   -0.44 2160 |  -23.19 3128 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Mobi Ikegwuruka           =  -1.56      150  |   -0.48 2230 |   -1.07 2754 |  -11.11 2611 |  Troy
2712  Zion Pipkin               =  -1.56      191  |   -1.20 2824 |   -0.36 2078 |  -10.24 2536 |  Sam Houston
2713  Dennis Evans              =  -1.56      131  |   -0.93 2610 |   -0.63 2381 |   +4.99 1123 |  Oregon St.
2714  Adam Tokpah               =  -1.56      148  |   -1.65 3077 |   +0.10 1526 |  -26.48 3184 |  Alcorn
2715  Jake Lemelman             =  -1.56      342  |   -0.53 2276 |   -1.02 2716 |  -11.67 2646 |  Mercyhurst
2716  Ace Talbert               =  -1.56      164  |   -1.08 2740 |   -0.48 2221 |  -15.89 2881 |  Gardner-Webb
2717  Jaden Vance               =  -1.56      121  |   -0.22 1939 |   -1.34 2939 |  -13.61 2777 |  UC San Diego
2718  Nasir Muhammad            =  -1.57      240  |   -1.61 3061 |   +0.05 1590 |   -3.51 1934 |  Delaware St.
2719  Lucas Sekasi              =  -1.57      310  |   -0.93 2605 |   -0.64 2394 |   -7.69 2312 |  Quinnipiac
2720  Josiah Davis              =  -1.57      259  |   -1.19 2818 |   -0.38 2102 |   -7.88 2327 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Cameron Simpson           =  -1.57      129  |   -0.71 2441 |   -0.87 2583 |  -17.99 2982 |  Nicholls
2722  Mason Porter-Brown        =  -1.57      152  |   -1.10 2751 |   -0.47 2202 |   -5.56 2117 |  Fla. Atlantic
2723  Kyle Grill                =  -1.57      155  |   -1.74 3102 |   +0.16 1452 |   -8.55 2390 |  Bradley
2724  Jeremiah Kwarteng         =  -1.58      227  |   -1.07 2730 |   -0.51 2251 |  -10.77 2573 |  Morgan St.
2725  Iker Garmendia            =  -1.58      129  |   -1.57 3036 |   -0.01 1655 |  -13.03 2740 |  Elon
2726  Eli Greenberg             =  -1.58      178  |   -1.80 3133 |   +0.22 1383 |  -15.07 2849 |  Stonehill
2727  Trey Simmons              =  -1.58       92  |   -1.27 2874 |   -0.31 2019 |   -8.57 2392 |  Bowling Green
2728  Malek Archie              =  -1.58      102  |   -0.65 2390 |   -0.93 2650 |  -22.75 3119 |  Lindenwood
2729  Rich Barron               =  -1.58      127  |   -1.55 3028 |   -0.03 1684 |  -11.97 2668 |  Toledo
2730  Darren Williams           =  -1.59      222  |   -1.23 2843 |   -0.35 2063 |   -8.39 2371 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Grant Chamberlain         =  -1.59       77  |   -0.30 2026 |   -1.29 2911 |  -28.60 3211 |  ULM
2732  Ace Meeks                 =  -1.59      131  |   -1.56 3035 |   -0.03 1681 |   -6.12 2170 |  James Madison
2733  Cam Gillus                =  -1.60      344  |   -2.28 3216 |   +0.68  852 |   -3.45 1928 |  Howard
2734  Gavin Griffiths           =  -1.60      264  |   -0.02 1687 |   -1.58 3059 |   -6.09 2165 |  Temple
2735  Levi Beckwith             =  -1.60      178  |   -1.15 2789 |   -0.45 2181 |  -24.20 3147 |  UMES
2736  Mikkel Tyne               =  -1.60      180  |   -0.48 2226 |   -1.12 2799 |  -10.82 2580 |  Buffalo
2737  Oliver Sassella           =  -1.61       79  |   -1.25 2851 |   -0.36 2076 |  -15.26 2856 |  Iona
2738  Jaxson Whitaker           =  -1.61      266  |   +0.59 1049 |   -2.20 3217 |   -9.79 2496 |  Central Mich.
2739  Cam Cole                  =  -1.61      247  |   -2.11 3188 |   +0.50 1057 |  -12.29 2688 |  Navy
2740  Tycen McDaniels           =  -1.61      172  |   -0.80 2510 |   -0.81 2539 |   -7.28 2266 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Daivion Traylor           =  -1.61      210  |   -0.50 2249 |   -1.11 2782 |  -12.36 2691 |  Western Ill.
2742  Elton Smith               =  -1.61       79  |   -0.40 2134 |   -1.21 2854 |  -16.98 2941 |  ETSU
2743  Miles Goodman             =  -1.62       93  |   -0.70 2435 |   -0.91 2624 |  -12.81 2722 |  UT Arlington
2744  Chuck Hare                =  -1.62      161  |   -0.70 2427 |   -0.92 2631 |  -15.66 2872 |  Holy Cross
2745  Griffin Barrouk           =  -1.62      285  |   +1.16  588 |   -2.78 3260 |   -5.77 2136 |  Sacred Heart
2746  Dehrio McCaskill          =  -1.62      216  |   -0.96 2640 |   -0.66 2403 |  -10.22 2533 |  SIUE
2747  Carl Parrish              =  -1.62      295  |   +0.07 1597 |   -1.69 3100 |  -11.42 2624 |  Presbyterian
2748  Dylan Warlick             =  -1.62      325  |   -0.48 2223 |   -1.14 2811 |  -13.00 2736 |  Weber St.
2749  Sidi Gueye                =  -1.62      131  |   +0.30 1348 |   -1.93 3174 |   -4.08 1991 |  Santa Clara
2750  Niko Abusara              =  -1.63      137  |   -0.29 2015 |   -1.33 2929 |  -10.98 2594 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Chris Lockett Jr.         =  -1.63      324  |   -0.18 1880 |   -1.45 2995 |   -7.05 2249 |  Jacksonville St.
2752  Danny Young               =  -1.63      201  |   -1.53 3022 |   -0.10 1788 |   -9.60 2474 |  New Haven
2753  Jael Martin               =  -1.63      201  |   -0.64 2385 |   -0.99 2691 |   -8.83 2415 |  CSUN
2754  David Burnett             =  -1.63      291  |   -0.85 2544 |   -0.78 2516 |  -11.12 2612 |  Navy
2755  Ziyade Ndancky            =  -1.64      210  |   -0.65 2393 |   -0.98 2685 |  -18.11 2989 |  ULM
2756  Yesan Warren              =  -1.64      118  |   -1.10 2743 |   -0.54 2287 |  -15.21 2854 |  Southern Ind.
2757  Tuscan Onuoha             =  -1.64       92  |   -1.34 2919 |   -0.30 2007 |  -26.15 3179 |  Florida A&M
2758  Villiam Garcia Adsten     =  -1.64      152  |   -2.08 3184 |   +0.44 1118 |  -13.38 2761 |  Maine
2759  Damien King               =  -1.64      177  |   -1.46 2986 |   -0.18 1876 |  -15.62 2869 |  Le Moyne
2760  De'Undrae Perteete        =  -1.64      130  |   -1.69 3086 |   +0.04 1597 |  -11.80 2656 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Daniel Michelini-Jackson  =  -1.65      229  |   -0.44 2179 |   -1.20 2853 |   -8.97 2427 |  A&M-Corpus Christi
2762  ArDarius Grayson          =  -1.65      248  |   +0.09 1577 |   -1.74 3122 |  -13.54 2773 |  Weber St.
2763  Chris Tshibola            =  -1.65      221  |   -1.59 3048 |   -0.06 1730 |   -4.91 2059 |  Lehigh
2764  Mazi Mosley               =  -1.65      300  |   -1.07 2728 |   -0.59 2340 |   -1.41 1716 |  LMU (CA)
2765  Christian Barnes          =  -1.66       95  |   -1.14 2785 |   -0.51 2255 |  -16.41 2909 |  South Carolina St.
2766  Jalen StClair             =  -1.66      123  |   -1.11 2763 |   -0.54 2284 |   -9.75 2489 |  Delaware St.
2767  Latif Diouf               =  -1.66      188  |   -0.32 2042 |   -1.34 2935 |   -7.11 2254 |  Kent St.
2768  Edir Ortiz                =  -1.66      189  |   -0.36 2095 |   -1.29 2912 |   -9.55 2471 |  Purdue Fort Wayne
2769  Cam Ryans                 =  -1.66      227  |   -1.15 2794 |   -0.51 2247 |   -9.52 2466 |  Austin Peay
2770  Kayden Fish               =  -1.66      102  |   -0.41 2139 |   -1.25 2887 |  -11.47 2629 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Christian Matos           =  -1.66      125  |   -0.30 2016 |   -1.37 2958 |   -8.11 2349 |  Chattanooga
2772  Jordan Mathews            =  -1.66      143  |   -1.04 2703 |   -0.63 2380 |  -13.96 2798 |  Saint Peter's
2773  Jalyn Patterson           =  -1.67      278  |   -1.77 3118 |   +0.10 1524 |   -8.37 2368 |  USC Upstate
2774  Bobby Cannon              =  -1.67      155  |   -1.31 2902 |   -0.36 2075 |  -27.69 3202 |  Alcorn
2775  Landren Blocker           =  -1.67      125  |   -0.77 2485 |   -0.90 2611 |  -22.57 3113 |  Southeast Mo. St.
2776  Damone King               =  -1.68      180  |   -0.85 2549 |   -0.82 2551 |  -14.16 2806 |  Eastern Ky.
2777  Caleb Cameron             =  -1.68      293  |   -0.62 2364 |   -1.06 2749 |  -23.68 3137 |  Mississippi Val.
2778  John Broom                =  -1.68      303  |   +1.13  611 |   -2.81 3264 |   -4.97 2064 |  Vermont
2779  Jah'Likai King            =  -1.69      260  |   -0.07 1746 |   -1.62 3079 |   -8.79 2411 |  Little Rock
2780  PJ Farmer                 =  -1.69      171  |   +0.31 1339 |   -2.00 3190 |  -16.16 2902 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Treyvon Maddox            =  -1.69      109  |   -0.97 2652 |   -0.72 2448 |   -5.97 2151 |  UNCW
2782  Ibrahim Olajuwon          =  -1.70       75  |   -1.13 2773 |   -0.57 2320 |  -32.37 3239 |  Southern U.
2783  Phillip Tillman           =  -1.70      304  |   -1.28 2884 |   -0.42 2141 |  -17.86 2978 |  ULM
2784  Alfredo Addesa            =  -1.70       86  |   -0.73 2457 |   -0.97 2678 |  -15.08 2850 |  Lehigh
2785  EJ McQuillan              =  -1.70       79  |   -1.35 2924 |   -0.35 2066 |  -15.09 2851 |  Indiana St.
2786  Riley Fox                 =  -1.70      294  |   -1.15 2793 |   -0.55 2295 |   -8.40 2372 |  Yale
2787  Tom Beattie               =  -1.70      183  |   -0.06 1729 |   -1.64 3087 |   -9.79 2497 |  UC San Diego
2788  Josh Dixon                =  -1.71      176  |   -0.08 1759 |   -1.62 3081 |   -7.53 2296 |  Ga. Southern
2789  Chase Rawlins             =  -1.71      203  |   -0.95 2630 |   -0.75 2482 |   -4.62 2038 |  UC Davis
2790  Wyatt Nausadis            =  -1.71      216  |   -1.26 2865 |   -0.45 2171 |   -9.88 2509 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  CJ Geathers               =  -1.71      130  |   +1.01  690 |   -2.72 3256 |   -3.70 1952 |  Arkansas St.
2792  Carson Smith              =  -1.71      109  |   +0.08 1590 |   -1.79 3133 |  -17.34 2958 |  North Dakota St.
2793  Mason Abittan             =  -1.71      273  |   -0.30 2022 |   -1.42 2983 |  -12.21 2683 |  Weber St.
2794  Timeo Pons                =  -1.72      167  |   -0.06 1720 |   -1.66 3092 |  -10.91 2590 |  Abilene Christian
2795  Jayden Williams           =  -1.72      322  |   -1.56 3031 |   -0.17 1856 |  -13.40 2763 |  Bucknell
2796  Omer Suljanovic           =  -1.72      109  |   -0.15 1845 |   -1.57 3056 |   -6.96 2241 |  UC Davis
2797  Or Ashkenazi              =  -1.72       79  |   -0.27 1982 |   -1.46 3003 |  -26.72 3190 |  Lipscomb
2798  Zion Walker               =  -1.73       76  |   -0.58 2325 |   -1.14 2810 |  -20.19 3048 |  Radford
2799  Ryan Williams             =  -1.73       99  |   -0.37 2099 |   -1.36 2953 |  -17.59 2965 |  Northeastern
2800  Bradley Ballinger         =  -1.73       85  |   -0.26 1977 |   -1.47 3012 |  -16.60 2923 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Miles Rose                =  -1.73      155  |   +0.57 1069 |   -2.30 3230 |   -9.07 2434 |  UAlbany
2802  Omer Hamama               =  -1.73      124  |   -0.44 2184 |   -1.29 2908 |  -17.02 2944 |  Eastern Ky.
2803  Nas Hart                  =  -1.73      205  |   -1.61 3056 |   -0.13 1811 |   -8.59 2395 |  Quinnipiac
2804  Adrian Petkovic           =  -1.74       95  |   -0.93 2614 |   -0.80 2532 |  -11.86 2658 |  Drexel
2805  Khalon Hudson             =  -1.74       93  |   -0.53 2268 |   -1.21 2860 |  -20.61 3064 |  Presbyterian
2806  Antoine Shannon           =  -1.74      128  |   -1.43 2968 |   -0.30 2015 |  -15.63 2870 |  Grambling
2807  Amont'e Allen-Johnson     =  -1.74      282  |   -0.49 2233 |   -1.26 2891 |   -8.50 2383 |  USC Upstate
2808  Je'kel Cotton             =  -1.74      111  |   +0.14 1508 |   -1.89 3164 |  -20.82 3068 |  Detroit Mercy
2809  Caleb Crawford            =  -1.75      181  |   -0.37 2097 |   -1.38 2966 |  -10.42 2549 |  Maine
2810  John Awoke                =  -1.75      156  |   -0.09 1769 |   -1.65 3090 |  -11.28 2618 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Gianni Cobb               =  -1.75      249  |   -1.79 3130 |   +0.04 1593 |   -9.81 2500 |  SIUE
2812  Jaden Schutt              =  -1.75      350  |   -1.22 2836 |   -0.53 2273 |   -5.93 2146 |  Kansas St.
2813  Max Gaspa                 =  -1.75      204  |   -1.44 2969 |   -0.31 2023 |   -8.46 2376 |  Bradley
2814  Sean Morgan               =  -1.75      114  |   -0.54 2285 |   -1.21 2861 |  -27.49 3199 |  Stetson
2815  Xinyi Li                  =  -1.75      105  |   -0.72 2448 |   -1.03 2723 |  -22.85 3122 |  LIU
2816  Brady Kennison            =  -1.76       80  |   -0.58 2322 |   -1.17 2830 |  -17.75 2972 |  Idaho
2817  Ethan Connery             =  -1.76      203  |   +0.10 1560 |   -1.86 3155 |  -12.31 2690 |  William & Mary
2818  Nick Richart              =  -1.76      128  |   -0.68 2418 |   -1.08 2761 |   -9.69 2480 |  California Baptist
2819  Martins Kilups            =  -1.76      113  |   -0.17 1866 |   -1.59 3065 |  -16.87 2936 |  Oral Roberts
2820  Dan Civello               =  -1.77      111  |   -0.67 2406 |   -1.10 2779 |  -13.33 2758 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Jon Mani                  =  -1.77      240  |   -1.61 3054 |   -0.16 1851 |  -11.93 2663 |  UNC Greensboro
2822  Spence Sims               =  -1.77      299  |   +0.22 1436 |   -1.98 3187 |   -8.06 2345 |  Winthrop
2823  Tyrese Lacey              =  -1.77      155  |   -0.69 2426 |   -1.08 2760 |  -12.93 2732 |  Little Rock
2824  Mark Lavrenov             =  -1.77      229  |   -1.65 3073 |   -0.13 1810 |  -11.70 2648 |  New Mexico St.
2825  Jaden Zimmerman           =  -1.78      152  |   -0.18 1885 |   -1.59 3066 |   -2.43 1832 |  Grand Canyon
2826  Jon Carroll               =  -1.78      267  |   -0.91 2595 |   -0.86 2581 |   -3.24 1910 |  Drake
2827  Atuka Bakhtadze           =  -1.78      177  |   -0.59 2326 |   -1.19 2844 |   -5.77 2135 |  Kansas City
2828  Clarence Payia            =  -1.78      106  |   -0.80 2514 |   -0.98 2683 |  -16.26 2905 |  Green Bay
2829  Rajan Roberts             =  -1.78      124  |   -0.59 2327 |   -1.19 2845 |   -6.23 2179 |  Valparaiso
2830  Marcus Hall               =  -1.78      350  |   -0.04 1709 |   -1.74 3123 |   -7.36 2279 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Tyler Jones               =  -1.79      337  |   -1.85 3149 |   +0.06 1572 |   -6.77 2221 |  UAlbany
2832  Ayomi Odetoyinbo          =  -1.79       85  |   -1.74 3105 |   -0.05 1698 |  -18.86 3017 |  Colgate
2833  Ty Tabales                =  -1.79      203  |   -0.66 2399 |   -1.13 2801 |  -12.26 2686 |  Bryant
2834  Josh Ibukunoluwa          =  -1.79      119  |   -2.10 3186 |   +0.31 1278 |  -13.93 2792 |  Bradley
2835  Ryan Pettis               =  -1.79      134  |   -1.59 3051 |   -0.20 1897 |  -27.58 3200 |  Wagner
2836  Oswin Erhunmwunse         =  -1.80      124  |   -0.98 2657 |   -0.82 2543 |   -4.45 2026 |  Creighton
2837  KyeRon Lindsay-Martin     =  -1.80      113  |   +0.14 1518 |   -1.94 3177 |  -10.64 2564 |  UAB
2838  Cade Orness               =  -1.80      139  |   -1.88 3154 |   +0.07 1556 |  -13.54 2774 |  Mount St. Mary's
2839  Jayden Joseph             =  -1.80      153  |   -1.28 2885 |   -0.52 2261 |  -21.63 3091 |  Florida A&M
2840  Leandro Gysel             =  -1.81      226  |   -1.61 3057 |   -0.20 1896 |  -13.96 2797 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Christian Winborne        =  -1.81      199  |   -0.61 2355 |   -1.20 2846 |  -12.43 2699 |  Nicholls
2842  Tyler Ringgold            =  -1.81      280  |   +0.02 1645 |   -1.83 3143 |   -4.31 2013 |  Tulane
2843  Greg Grays Jr.            =  -1.81      119  |   -0.87 2556 |   -0.95 2661 |  -21.17 3074 |  Detroit Mercy
2844  Ky Pernell                =  -1.81      105  |   -0.06 1726 |   -1.75 3127 |   -0.44 1613 |  Texas St.
2845  Cameron Johnson           =  -1.82      264  |   -1.97 3173 |   +0.16 1460 |  -13.51 2771 |  Mercyhurst
2846  Joel Cwik                 =  -1.82      129  |   -1.33 2912 |   -0.49 2231 |  -18.47 3003 |  Winthrop
2847  Dylan Anderson            =  -1.82       99  |   -1.07 2737 |   -0.74 2477 |  -22.43 3110 |  Northern Ariz.
2848  Steele Venters            =  -1.82      222  |   -0.25 1966 |   -1.57 3055 |   -0.58 1627 |  Washington
2849  Jordan Wright             =  -1.82       96  |   -1.78 3125 |   -0.03 1683 |  -12.39 2694 |  Eastern Mich.
2850  Akira Jacobs              =  -1.82      216  |   -0.46 2205 |   -1.36 2949 |   -1.75 1757 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Collin Tanner             =  -1.82       92  |   -1.14 2786 |   -0.68 2416 |  -11.80 2654 |  Richmond
2852  Logan Threatt             =  -1.83      130  |   -0.89 2574 |   -0.94 2655 |  -14.12 2804 |  Denver
2853  Azmar Abdullah            =  -1.83      286  |   -0.93 2604 |   -0.91 2616 |   -4.59 2035 |  Boston U.
2854  Qadir Martin              =  -1.83      159  |   -0.50 2248 |   -1.33 2931 |   -8.55 2389 |  Fairfield
2855  Sebastian Hartmann        =  -1.83      220  |   -0.88 2565 |   -0.96 2669 |   -5.35 2099 |  Kansas City
2856  JaJuan Nicholls           =  -1.83      203  |   -1.49 2998 |   -0.34 2057 |  -15.41 2863 |  Southern Utah
2857  Alex Chaikin              =  -1.84      153  |   +0.87  801 |   -2.70 3255 |  -12.70 2717 |  UC San Diego
2858  Cornelius Robinson Jr.    =  -1.84      173  |   -1.28 2879 |   -0.56 2309 |  -18.25 2994 |  Hampton
2859  Ja'Corey Robinson         =  -1.84      194  |   -2.02 3179 |   +0.18 1426 |  -10.96 2593 |  Radford
2860  James Evans Jr.           =  -1.84       92  |   -1.78 3123 |   -0.06 1731 |  -16.48 2912 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  D'Aundre Samuels          =  -1.84      188  |   -0.49 2234 |   -1.36 2951 |   -5.12 2079 |  Houston Christian
2862  Leon Horner               =  -1.85      246  |   +0.50 1133 |   -2.35 3240 |   -8.07 2347 |  Jacksonville St.
2863  Wyatt Triestman           =  -1.85      147  |   -1.76 3113 |   -0.09 1765 |  -13.29 2755 |  Maine
2864  Ben Eisendrath            =  -1.86      260  |   -1.13 2774 |   -0.73 2459 |  -11.53 2633 |  Harvard
2865  Delang Muon               =  -1.86      202  |   -0.96 2641 |   -0.89 2605 |   -1.75 1758 |  Arkansas St.
2866  Matar Diop                =  -1.86       77  |   -1.13 2778 |   -0.73 2456 |  -27.88 3204 |  Lindenwood
2867  Ezenwa Nwakamma           =  -1.86      137  |   -0.62 2369 |   -1.24 2881 |  -17.14 2947 |  LSU New Orleans
2868  Aaron Bliss               =  -1.86      107  |   -0.41 2137 |   -1.46 3001 |  -21.18 3075 |  Utah Tech
2869  Caleb McAbee              =  -1.86       88  |   -1.23 2839 |   -0.64 2387 |  -18.21 2992 |  Campbell
2870  Cayden Ward               =  -1.87      154  |   -0.69 2424 |   -1.17 2829 |  -16.91 2938 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Darius Lopes              =  -1.87      279  |   -1.56 3034 |   -0.31 2020 |   -9.76 2491 |  Maine
2872  Jacob Wassler             =  -1.87      244  |   -0.11 1787 |   -1.76 3130 |  -11.78 2652 |  Bellarmine
2873  Halon Rawlins             =  -1.87      216  |   -1.52 3021 |   -0.35 2062 |   -5.22 2090 |  Fairfield
2874  Hunter Caldwell           =  -1.87      201  |   -0.54 2286 |   -1.33 2930 |  -13.35 2760 |  Northern Colo.
2875  Keon Mitchell             =  -1.88      145  |   -1.28 2875 |   -0.60 2354 |  -21.84 3097 |  Norfolk St.
2876  Kobe Butler               =  -1.88       81  |   -0.78 2495 |   -1.10 2774 |  -29.57 3218 |  Jackson St.
2877  Isaac Palmer              =  -1.88       82  |   -0.95 2620 |   -0.93 2651 |  -25.25 3162 |  Idaho St.
2878  Ryan Bewley               =  -1.88      144  |   -1.29 2887 |   -0.60 2352 |  -19.95 3040 |  LIU
2879  Connor Dick               =  -1.89       99  |   -1.52 3020 |   -0.37 2083 |  -22.72 3117 |  Montana
2880  Reece Hagy                =  -1.89       88  |   -1.13 2775 |   -0.76 2493 |  -15.56 2868 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Julius Gizzi              =  -1.89      161  |   -0.24 1958 |   -1.65 3088 |  -15.80 2878 |  Bellarmine
2882  Seth Brown                =  -1.91      215  |   -1.43 2966 |   -0.48 2215 |  -16.48 2913 |  Gardner-Webb
2883  Andrew Nagy               =  -1.91      240  |   -0.15 1843 |   -1.76 3128 |  -11.95 2665 |  North Dakota St.
2884  Kaden Brown               =  -1.91      248  |   -2.29 3218 |   +0.38 1195 |  -11.65 2643 |  Southern Ind.
2885  Jamai Felt                =  -1.92      111  |   -1.39 2947 |   -0.54 2276 |  -16.10 2894 |  Little Rock
2886  Ollie Engen               =  -1.92      394  |   -1.34 2917 |   -0.59 2332 |   -6.19 2174 |  UAlbany
2887  Max Frazier               =  -1.93      259  |   -1.78 3122 |   -0.15 1845 |  -16.50 2918 |  Hampton
2888  Keziah Ekissi             =  -1.94      214  |   -0.85 2548 |   -1.09 2765 |   -8.36 2367 |  CSUN
2889  Assane Mbaye              =  -1.94      123  |   -1.71 3098 |   -0.23 1923 |  -25.04 3160 |  Florida A&M
2890  Magnus Entenmann          =  -1.94      196  |   -0.40 2128 |   -1.54 3046 |  -24.58 3154 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Darrae Goodwin            =  -1.94      314  |   -1.44 2974 |   -0.50 2244 |  -16.47 2911 |  UIW
2892  Darius Livingston         =  -1.95      321  |   -1.84 3145 |   -0.10 1786 |  -14.82 2837 |  Robert Morris
2893  Kevin Stubblefield Jr     =  -1.95      171  |   -1.75 3108 |   -0.19 1891 |  -11.23 2616 |  Missouri St.
2894  Tafara Gapare             =  -1.95      276  |   -2.08 3183 |   +0.13 1485 |  -15.82 2879 |  Coppin St.
2895  Marquintez Dixon          =  -1.95      125  |   -1.46 2984 |   -0.49 2234 |  -24.20 3148 |  Alabama St.
2896  Will Shortt               =  -1.95      159  |   -1.00 2668 |   -0.96 2667 |  -14.24 2811 |  Northern Ky.
2897  Cam Estevez               =  -1.96      214  |   -1.77 3117 |   -0.19 1880 |  -27.12 3196 |  Wagner
2898  Aleksa Ristic             =  -1.96      142  |   -0.79 2503 |   -1.16 2823 |  -11.62 2639 |  Belmont
2899  Andrej Shoshkikj          =  -1.96      184  |   -0.76 2475 |   -1.20 2852 |   +0.66 1509 |  South Fla.
2900  Jeromy Davis              =  -1.96      200  |   -0.58 2315 |   -1.38 2967 |   -7.95 2336 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Elijah Crispin            =  -1.96      121  |   -2.12 3195 |   +0.17 1447 |  -20.60 3063 |  Bryant
2902  Trey Simpson              =  -1.96      134  |   -1.59 3050 |   -0.37 2089 |   -9.83 2502 |  Kennesaw St.
2903  KJ Tenner                 =  -1.96      344  |   -0.46 2201 |   -1.50 3033 |   -7.34 2276 |  UTSA
2904  Luke Soden                =  -1.97      272  |   +0.01 1654 |   -1.98 3186 |  -13.85 2786 |  Bucknell
2905  DaJohn Craig              =  -1.98      125  |   -1.27 2868 |   -0.71 2440 |  -15.39 2862 |  Coastal Carolina
2906  Jalen Griffith            =  -1.98      160  |   -1.20 2823 |   -0.78 2514 |  -19.73 3032 |  Eastern Wash.
2907  Xander Wedlow             =  -1.99      103  |   -1.50 3006 |   -0.49 2232 |  -25.68 3171 |  Texas Southern
2908  Meechie White             =  -2.00      136  |   -1.06 2715 |   -0.94 2656 |   -9.41 2459 |  Indiana St.
2909  Dywane Chess              =  -2.00      263  |   -0.97 2644 |   -1.03 2724 |   -6.85 2230 |  Marist
2910  Cole Edelen               =  -2.00      125  |   -1.85 3150 |   -0.15 1835 |   -7.00 2246 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kevin McCarthy            =  -2.01      186  |   -0.18 1875 |   -1.84 3148 |  -14.39 2819 |  Army West Point
2912  Emil Skytta               =  -2.02      141  |   -1.77 3119 |   -0.25 1948 |  -12.99 2733 |  Portland St.
2913  Xavier Abreu              =  -2.02      182  |   -0.17 1864 |   -1.85 3152 |   -6.88 2234 |  Col. of Charleston
2914  Kaleb Myers               =  -2.03       83  |   -1.60 3053 |   -0.42 2149 |  -23.01 3124 |  New Hampshire
2915  Jamil Miller              =  -2.03      279  |   -1.42 2961 |   -0.61 2364 |  -16.31 2907 |  Eastern Wash.
2916  Dylan Veillette           =  -2.03       85  |   -0.80 2512 |   -1.23 2879 |  -17.66 2966 |  Merrimack
2917  Justin McCarter           =  -2.03      147  |   -0.54 2281 |   -1.50 3029 |  -16.99 2942 |  Eastern Ky.
2918  Maleek Arington           =  -2.04      162  |   -0.99 2664 |   -1.05 2735 |   +0.06 1564 |  Seattle U
2919  KJ Greene                 =  -2.04      333  |   -0.37 2105 |   -1.66 3094 |   -3.66 1949 |  Tulane
2920  Eltramon Smith            =  -2.04      361  |   -0.49 2236 |   -1.55 3049 |   -4.91 2058 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Jaylen Cross              =  -2.04      266  |   -0.98 2654 |   -1.07 2752 |   -9.60 2475 |  Coastal Carolina
2922  Miles Webb                =  -2.04      230  |   -0.90 2582 |   -1.15 2814 |  -10.65 2566 |  USC Upstate
2923  Nasir Washington          =  -2.05       90  |   -1.18 2815 |   -0.87 2584 |  -30.28 3225 |  Rider
2924  Yoro Diallo               =  -2.05       79  |   -1.59 3049 |   -0.46 2189 |  -11.63 2642 |  Notre Dame
2925  Deandre Jones             =  -2.05      147  |   -1.58 3046 |   -0.47 2206 |  -18.59 3010 |  Cleveland St.
2926  Coen Collier              =  -2.05      154  |   -1.88 3156 |   -0.17 1865 |  -12.47 2705 |  USC Upstate
2927  Anthony Igiede            =  -2.05      349  |   -0.08 1749 |   -1.98 3184 |   -8.60 2397 |  Southern Miss.
2928  Truman Byrne              =  -2.06      191  |   -0.56 2305 |   -1.49 3027 |  -18.29 2995 |  Lipscomb
2929  Keith Richard             =  -2.06      260  |   -1.48 2995 |   -0.58 2322 |   -9.69 2482 |  Morgan St.
2930  Dyllan Thompson           =  -2.06      137  |   +0.12 1545 |   -2.17 3214 |  -18.45 3002 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Yanis Ndjonga             =  -2.06      253  |   -0.94 2619 |   -1.12 2793 |  -13.48 2769 |  Southeastern La.
2932  Rocco Lamuno              =  -2.06      321  |   -1.27 2870 |   -0.79 2525 |  -13.72 2783 |  Bucknell
2933  Zine Eddine Bedri         =  -2.07      135  |   -0.37 2101 |   -1.70 3107 |   -6.74 2218 |  San Jose St.
2934  Jahni Summers             =  -2.07      276  |   -1.08 2739 |   -0.99 2688 |   -6.48 2202 |  South Dakota
2935  Guzman Vasilic            =  -2.07      196  |   -0.25 1960 |   -1.83 3144 |  -15.96 2887 |  Cal Poly
2936  Max Ortega                =  -2.07       85  |   -1.39 2950 |   -0.68 2417 |  -26.92 3193 |  Loyola Maryland
2937  Trey Perry                =  -2.07      287  |   -1.66 3078 |   -0.42 2144 |  -10.32 2545 |  Coastal Carolina
2938  Caleb Middleton           =  -2.07      145  |   -0.16 1858 |   -1.91 3172 |  -15.26 2857 |  Coastal Carolina
2939  Rayzhon Bergersen         =  -2.08      143  |   -1.50 3011 |   -0.58 2326 |   -2.85 1869 |  Boise St.
2940  Angel Montas Jr.          =  -2.08      250  |   -0.60 2342 |   -1.48 3019 |   -8.84 2417 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Baasil Saunders           =  -2.08      229  |   -2.21 3206 |   +0.12 1504 |  -18.01 2984 |  Coppin St.
2942  Maxime Carrio             =  -2.09       91  |   -1.29 2892 |   -0.79 2523 |  -21.46 3082 |  East Texas A&M
2943  Quaran McPherson          =  -2.09      182  |   -1.30 2896 |   -0.79 2519 |  -18.89 3018 |  ULM
2944  Jamie Phillips Jr.        =  -2.10      280  |   +0.40 1231 |   -2.50 3245 |  -15.00 2845 |  Jacksonville
2945  Jalen Carruth             =  -2.10       87  |   +0.02 1644 |   -2.11 3204 |  -17.33 2957 |  Alabama A&M
2946  Miles Newton              =  -2.10       85  |   -1.36 2934 |   -0.74 2473 |  -15.02 2846 |  Northeastern
2947  Sean Blake                =  -2.10      251  |   -2.12 3193 |   +0.02 1621 |  -10.98 2595 |  Ball St.
2948  Alfred Worrell Jr.        =  -2.11      295  |   -1.19 2819 |   -0.92 2625 |  -10.32 2544 |  Morgan St.
2949  Adam Boyd                 =  -2.11      183  |   -1.17 2808 |   -0.94 2652 |   -8.39 2370 |  Louisiana Tech
2950  Deshawn Jean-Charles      =  -2.11      156  |   -1.11 2759 |   -1.00 2697 |  -19.53 3028 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Zavier Fitch              =  -2.11      167  |   -0.89 2572 |   -1.22 2869 |  -15.53 2866 |  UNC Greensboro
2952  Andrej Acimovic           =  -2.11      162  |   -0.77 2482 |   -1.35 2940 |  -12.58 2711 |  Missouri St.
2953  Bobby Gardner             =  -2.12      293  |   -1.36 2935 |   -0.75 2485 |  -22.24 3107 |  UMES
2954  Devin Booker              =  -2.12      223  |   -0.91 2592 |   -1.21 2855 |   -9.21 2443 |  La Salle
2955  Christian Thompson        =  -2.12       76  |   -1.89 3158 |   -0.23 1927 |  -20.52 3058 |  Missouri St.
2956  Chris Arias               =  -2.12      251  |   -0.41 2140 |   -1.71 3109 |  -10.19 2531 |  Wofford
2957  Roderick Williams Jr      =  -2.12      123  |   -0.80 2507 |   -1.33 2926 |  -11.96 2667 |  South Alabama
2958  Abdullah Amzil            =  -2.12      140  |   -1.62 3063 |   -0.50 2243 |  -20.57 3062 |  Loyola Maryland
2959  Daquan Davis              =  -2.14      379  |   -1.50 3003 |   -0.64 2393 |  -14.61 2830 |  LIU
2960  Kieran Mullen             =  -2.14      130  |   -1.91 3166 |   -0.23 1929 |   -8.30 2360 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Josh Baldwin              =  -2.14      202  |   -0.69 2425 |   -1.45 2994 |  -14.11 2803 |  William & Mary
2962  Jasteven Walker           =  -2.15       95  |   -1.04 2704 |   -1.11 2789 |  -29.70 3220 |  Alabama St.
2963  Eddie Placer              =  -2.15      190  |   -0.82 2528 |   -1.33 2927 |  -13.62 2779 |  North Florida
2964  Elijah Hernandez          =  -2.15       94  |   -1.18 2816 |   -0.97 2679 |  -47.41 3270 |  Ark.-Pine Bluff
2965  Hussain Williams          =  -2.15      169  |   -1.50 3002 |   -0.66 2401 |  -17.67 2967 |  Coppin St.
2966  Jaiden Feroah             =  -2.16      286  |   -1.35 2922 |   -0.81 2542 |  -15.77 2876 |  Southern Utah
2967  Shay Stephens             =  -2.17      230  |   -0.86 2553 |   -1.30 2916 |  -13.70 2782 |  Western Ill.
2968  Luke Jungers              =  -2.17      203  |   -1.48 2996 |   -0.69 2425 |   -8.28 2358 |  Iona
2969  Fazl Oshodi               =  -2.18      162  |   -1.17 2802 |   -1.01 2703 |   -6.64 2209 |  Marshall
2970  Justin Jones              =  -2.18      213  |   -2.11 3190 |   -0.07 1732 |  -19.72 3031 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Nathan Amoran             =  -2.18      223  |   -1.74 3106 |   -0.44 2157 |  -14.91 2842 |  Idaho St.
2972  Jordan Muller             =  -2.18      297  |   -0.21 1926 |   -1.97 3183 |   -5.97 2152 |  California Baptist
2973  Olavi Suutela             =  -2.18      112  |   -0.60 2343 |   -1.58 3061 |  -15.36 2859 |  UC San Diego
2974  Kameron Tinsley           =  -2.20      267  |   -0.52 2259 |   -1.68 3099 |   -5.32 2097 |  IU Indy
2975  Isaiah Coleman            =  -2.20      189  |   +0.10 1567 |   -2.29 3228 |  -10.58 2561 |  UTSA
2976  Will Gerdes               =  -2.20      124  |   -1.06 2725 |   -1.14 2805 |  -18.69 3012 |  UNI
2977  Julien Smith              =  -2.20      100  |   -3.00 3260 |   +0.80  744 |  -18.94 3020 |  Mount St. Mary's
2978  Kyrell Shaw               =  -2.20      105  |   -0.88 2570 |   -1.32 2924 |  -22.42 3109 |  Morehead St.
2979  Tayeshawn Cunningham-Pemb =  -2.21      220  |   -1.28 2876 |   -0.93 2649 |  -10.42 2550 |  Quinnipiac
2980  Alex Montes               =  -2.21      104  |   -1.28 2882 |   -0.93 2645 |  -24.60 3156 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Mike Williams             =  -2.21      280  |   -2.19 3202 |   -0.02 1660 |  -23.49 3133 |  Jackson St.
2982  Jayden Mott               =  -2.21      145  |   -1.50 3008 |   -0.71 2443 |  -15.51 2864 |  Central Conn. St.
2983  Ty Bevins                 =  -2.21      303  |   -0.26 1973 |   -1.95 3180 |  -17.72 2969 |  Rider
2984  Josiah Dunham             =  -2.21      177  |   -1.35 2926 |   -0.86 2576 |  -16.72 2930 |  Southern Ind.
2985  Jack Sullivan             =  -2.22      242  |   -1.11 2757 |   -1.11 2786 |  -11.36 2621 |  Yale
2986  Kam Wylie                 =  -2.22      144  |   -1.27 2873 |   -0.95 2664 |  -23.24 3131 |  Rider
2987  Alan Gballou              =  -2.23       77  |   -1.20 2832 |   -1.02 2710 |  -28.49 3210 |  Eastern Wash.
2988  Jacob Daniels             =  -2.23      282  |   -0.54 2282 |   -1.69 3101 |   -9.39 2458 |  Wofford
2989  Mike Loughnane            =  -2.23      354  |   -0.77 2484 |   -1.46 3008 |   -6.54 2206 |  Northeastern
2990  Dionte Neal               =  -2.23      269  |   -0.66 2396 |   -1.58 3058 |  -12.00 2671 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jaylen Wharton            =  -2.23      127  |   -1.02 2686 |   -1.22 2865 |  -30.11 3223 |  Prairie View
2992  Brett Wright              =  -2.24      191  |   -0.39 2120 |   -1.85 3150 |  -13.05 2741 |  Long Beach St.
2993  Manning Shareef           =  -2.24      167  |   -1.13 2781 |   -1.11 2784 |  -16.03 2890 |  Northern Colo.
2994  Myles Parker              =  -2.24      152  |   -2.07 3181 |   -0.18 1870 |  -10.76 2572 |  Marist
2995  Fontaine Williams, Jr.    =  -2.24      261  |   -1.02 2688 |   -1.22 2870 |  -17.79 2974 |  Southeast Mo. St.
2996  Semaj Carter              =  -2.24      100  |   -1.35 2921 |   -0.90 2608 |  -25.58 3167 |  Montana
2997  Andrew Austin             =  -2.25       88  |   -1.77 3121 |   -0.47 2211 |  -32.14 3235 |  Eastern Ill.
2998  Trevor Hennig             =  -2.25      199  |   -0.97 2649 |   -1.28 2903 |   -7.04 2248 |  ETSU
2999  D'Andre Harrison          =  -2.25      180  |   -1.19 2820 |   -1.06 2750 |  -20.25 3051 |  Loyola Maryland
3000  Sayed Sayed               =  -2.25      141  |   -2.60 3242 |   +0.35 1233 |  -24.58 3155 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Dani Pounds               =  -2.26      133  |   -2.16 3196 |   -0.10 1785 |  -18.48 3004 |  Louisiana
3002  Khalil Williams           =  -2.26      245  |   -1.39 2949 |   -0.87 2588 |  -13.90 2790 |  Le Moyne
3003  Andrew Crawford           =  -2.27      209  |   -1.37 2942 |   -0.89 2603 |  -14.54 2827 |  Northern Colo.
3004  Jaylin Payne              =  -2.27       96  |   -1.26 2866 |   -1.00 2699 |  -12.84 2725 |  FIU
3005  Raysean Johnson           =  -2.27      142  |   -1.57 3039 |   -0.70 2432 |  -18.66 3011 |  FDU
3006  Brady Loughlin            =  -2.27      291  |   -1.38 2945 |   -0.88 2598 |   -6.45 2197 |  Brown
3007  Anthony Breland           =  -2.27      159  |   -1.05 2711 |   -1.22 2868 |  -18.93 3019 |  Southern Utah
3008  Marsai Mason              =  -2.27      186  |   -2.17 3199 |   -0.10 1789 |  -15.06 2848 |  Lindenwood
3009  Brock Scholl              =  -2.27       97  |   -1.41 2958 |   -0.86 2578 |  -25.53 3166 |  Omaha
3010  Campbell Blogg            =  -2.28       89  |   -2.69 3248 |   +0.42 1145 |  -24.48 3152 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Brendan Johnson           =  -2.28      343  |   -1.81 3134 |   -0.47 2203 |  -16.57 2921 |  Coppin St.
3012  Camden Thompson           =  -2.29      212  |   -0.73 2453 |   -1.56 3051 |  -22.59 3114 |  Oakland
3013  Ken Walker                =  -2.29      129  |   -0.87 2559 |   -1.42 2984 |  -17.01 2943 |  Saint Peter's
3014  Jaden Smith               =  -2.30      145  |   -1.96 3172 |   -0.34 2055 |  -17.13 2946 |  Ball St.
3015  Ty Francis                =  -2.30      271  |   -2.54 3239 |   +0.24 1358 |  -13.34 2759 |  Le Moyne
3016  Davis Bynum               =  -2.30      149  |   -1.68 3084 |   -0.62 2371 |  -26.29 3182 |  Prairie View
3017  Emmett Marquardt          =  -2.31      260  |   -1.58 3042 |   -0.73 2463 |  -17.25 2955 |  Eastern Wash.
3018  Seth Hubbard              =  -2.32      258  |   -1.00 2677 |   -1.31 2920 |  -17.21 2951 |  Hampton
3019  Christian Jones           =  -2.32      336  |   -0.98 2662 |   -1.33 2932 |   -5.24 2091 |  UMass Lowell
3020  Kelcy Phipps              =  -2.32      238  |   -1.19 2822 |   -1.13 2803 |  -12.16 2681 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Marko Markovic            =  -2.33       95  |   -1.90 3162 |   -0.43 2153 |  -25.64 3170 |  East Texas A&M
3022  Favour Aire               =  -2.34       96  |   -1.75 3109 |   -0.58 2331 |  -29.54 3217 |  Coppin St.
3023  Dante Kearse              =  -2.34      195  |   -0.20 1911 |   -2.14 3209 |  -16.55 2920 |  Queens (NC)
3024  Luke Kearney              =  -2.34      146  |   -0.45 2196 |   -1.89 3165 |  -16.66 2926 |  Portland St.
3025  Jayden Moore              =  -2.34      169  |   -1.79 3127 |   -0.56 2302 |  -11.80 2655 |  North Dakota
3026  Petar Ivancic             =  -2.34      118  |   -1.74 3104 |   -0.60 2358 |  -10.14 2528 |  CSU Bakersfield
3027  Jamias Ferere             =  -2.35      154  |   +0.23 1415 |   -2.58 3251 |  -20.55 3060 |  Gardner-Webb
3028  Titas Sargiunas           =  -2.35      284  |   -1.10 2745 |   -1.26 2892 |  -12.93 2731 |  Lipscomb
3029  Nassim Mashhour           =  -2.36      380  |   -0.13 1808 |   -2.24 3222 |  -20.01 3042 |  Oakland
3030  Xavier Spencer            =  -2.37      232  |   -1.69 3091 |   -0.68 2414 |  -13.27 2754 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Thomas Duchamp            =  -2.37      206  |   -1.73 3100 |   -0.64 2389 |  -16.20 2903 |  East Texas A&M
3032  Terrence Hampton Jr.      =  -2.37      138  |   -1.28 2880 |   -1.09 2769 |  -26.17 3180 |  Alabama St.
3033  Pearse McGuinn            =  -2.38      106  |   -0.12 1806 |   -2.25 3225 |  -25.76 3173 |  Stonehill
3034  Keith McKnight            =  -2.38      293  |   -0.96 2634 |   -1.43 2987 |   -9.85 2505 |  Quinnipiac
3035  DeAndre Craig             =  -2.39      283  |   -0.30 2020 |   -2.09 3199 |   -7.12 2256 |  Purdue Fort Wayne
3036  Arman Madi                =  -2.39      106  |   -1.82 3139 |   -0.57 2318 |  -22.22 3106 |  Sacramento St.
3037  Kendall Blue              =  -2.40      171  |   -0.64 2380 |   -1.76 3129 |   -7.90 2328 |  St. Thomas (MN)
3038  Aaron Davis               =  -2.40      157  |   -2.19 3201 |   -0.21 1909 |  -21.42 3079 |  Hampton
3039  Jalen Calloway            =  -2.40      218  |   -0.25 1963 |   -2.15 3212 |  -23.63 3135 |  Eastern Ill.
3040  Augustine Ekwe            =  -2.40      334  |   -1.64 3067 |   -0.76 2495 |  -13.95 2796 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Ryan Archey               =  -2.40      149  |   -1.32 2905 |   -1.08 2763 |  -19.02 3023 |  N.C. Central
3042  Jess Esso Essis           =  -2.40      213  |   -1.93 3169 |   -0.48 2216 |  -15.97 2888 |  Cal Poly
3043  Saxby Sunderland          =  -2.42      195  |   -1.21 2835 |   -1.21 2859 |  -27.89 3205 |  Alcorn
3044  Sean Van Dorn Jr.         =  -2.42      105  |   -0.24 1953 |   -2.19 3216 |  -35.83 3252 |  Southern U.
3045  John St. Germain III      =  -2.42      131  |   -2.23 3210 |   -0.19 1890 |  -20.55 3059 |  Holy Cross
3046  Aris Rodriguez            =  -2.42      177  |   -1.69 3089 |   -0.74 2472 |  -18.13 2990 |  Utah Tech
3047  Kenneth Chime             =  -2.43      207  |   -0.44 2177 |   -1.99 3188 |  -16.50 2917 |  West Ga.
3048  Kyle Morgan               =  -2.43      191  |   -0.92 2603 |   -1.51 3034 |  -14.83 2839 |  Winthrop
3049  John Roland               =  -2.44      106  |   -0.97 2646 |   -1.46 3009 |  -23.16 3126 |  William & Mary
3050  Kobe Edwards              =  -2.44       93  |   -0.91 2594 |   -1.53 3041 |  -18.50 3007 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Ethan Blackmon            =  -2.45       98  |   -1.65 3070 |   -0.80 2533 |  -18.32 2998 |  Louisiana Tech
3052  B.J. Davis-Ray            =  -2.45      342  |   -1.65 3075 |   -0.80 2529 |   -8.32 2363 |  Northern Ky.
3053  DeAndre Williams          =  -2.45      354  |   -0.84 2538 |   -1.61 3072 |  -10.85 2583 |  Maine
3054  Ayden Carter              =  -2.45      224  |   -0.35 2085 |   -2.10 3201 |  -18.83 3016 |  Detroit Mercy
3055  Tayshaun Wells            =  -2.46      176  |   -1.06 2722 |   -1.40 2976 |  -20.32 3053 |  Gardner-Webb
3056  Daniel Johnson            =  -2.46      230  |   -1.07 2736 |   -1.39 2973 |  -19.89 3037 |  Bethune-Cookman
3057  Jonas Zilinskas           =  -2.47      126  |   -0.74 2461 |   -1.73 3120 |  -14.20 2807 |  California Baptist
3058  Ahmad Torrence            =  -2.48      103  |   -1.92 3168 |   -0.56 2304 |  -26.75 3191 |  Norfolk St.
3059  Sean Griffin              =  -2.49      120  |   -1.75 3107 |   -0.73 2467 |  -21.32 3077 |  Navy
3060  Nate Fouts                =  -2.49      253  |   -1.50 3014 |   -0.98 2687 |  -14.22 2809 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Justyn Fernandez          =  -2.49      210  |   -1.59 3047 |   -0.91 2615 |   -4.02 1983 |  UAB
3062  Jackson Seastrunk         =  -2.49      116  |   -0.72 2450 |   -1.77 3131 |  -18.38 3000 |  Bradley
3063  Royal Blue Smith          =  -2.49      122  |   -0.59 2334 |   -1.90 3168 |  -10.46 2554 |  Arkansas St.
3064  Christian Valarezo        =  -2.50      131  |   -0.47 2209 |   -2.03 3192 |  -19.25 3025 |  West Florida
3065  Jovan Ristic              =  -2.50      249  |   -1.77 3116 |   -0.73 2470 |  -14.45 2822 |  UMBC
3066  Quron Elliott             =  -2.51      249  |   -0.13 1814 |   -2.38 3241 |   -9.90 2512 |  Manhattan
3067  Deven Bates               =  -2.51       93  |   -1.24 2844 |   -1.27 2902 |  -18.94 3022 |  Louisiana Tech
3068  Isaiah Dorceus            =  -2.51      129  |   -1.43 2967 |   -1.08 2762 |  -24.57 3153 |  Milwaukee
3069  Elijah Mitchell           =  -2.52      254  |   -1.54 3027 |   -0.98 2684 |  -23.50 3134 |  Prairie View
3070  Ewan Steele               =  -2.52      121  |   -2.25 3213 |   -0.27 1973 |  -25.62 3169 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Shelton Henton            =  -2.53      171  |   -0.96 2637 |   -1.57 3057 |  -11.47 2628 |  Lafayette
3072  Alphonzo Billups III      =  -2.53      295  |   -0.87 2558 |   -1.66 3095 |   -6.46 2199 |  Longwood
3073  Jordan Pennick            =  -2.54      282  |   -1.35 2931 |   -1.18 2838 |  -10.88 2588 |  Navy
3074  Devon Malcolm             =  -2.54      140  |   -3.16 3262 |   +0.62  923 |  -14.97 2844 |  UC Riverside
3075  Rontavious Blackshear     =  -2.54      109  |   -1.50 3010 |   -1.04 2731 |  -21.62 3090 |  Niagara
3076  Chase Dawson              =  -2.55      282  |   -0.43 2163 |   -2.12 3205 |  -13.21 2749 |  Morehead St.
3077  Joshua DeCady             =  -2.55      260  |   -1.20 2827 |   -1.35 2946 |  -12.46 2703 |  Hofstra
3078  Cam Amboree               =  -2.55      131  |   -0.95 2625 |   -1.60 3068 |  -32.45 3240 |  Southern U.
3079  JJ Kelly                  =  -2.55      272  |   -1.15 2790 |   -1.40 2978 |  -10.82 2578 |  UTSA
3080  Aaron Powell              =  -2.55      198  |   -2.35 3224 |   -0.21 1902 |  -16.57 2922 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Paul McMillan IV          =  -2.55      213  |   -0.95 2623 |   -1.60 3070 |  -22.80 3121 |  Alabama St.
3082  Cortez Graham-Howard      =  -2.55      122  |   -1.18 2811 |   -1.38 2962 |  -26.61 3187 |  North Ala.
3083  Justin Hinds              =  -2.56      144  |   -0.97 2647 |   -1.58 3063 |  -11.60 2638 |  Air Force
3084  Jakai Sanders             =  -2.56      209  |   -1.74 3101 |   -0.83 2554 |  -18.57 3009 |  Monmouth
3085  J.C. Riley Jr.            =  -2.56       79  |   -0.44 2180 |   -2.12 3208 |  -31.75 3234 |  Norfolk St.
3086  Jo Van Buggenhout         =  -2.56       92  |   -1.51 3019 |   -1.05 2737 |  -21.64 3092 |  Sacred Heart
3087  Tyrell Bowles             =  -2.57      238  |   -2.48 3235 |   -0.09 1758 |  -17.12 2945 |  LIU
3088  Jayden Kelsey             =  -2.57      168  |   -1.29 2891 |   -1.27 2901 |  -12.48 2706 |  Binghamton
3089  Michael Collins           =  -2.57      179  |   -0.62 2361 |   -1.96 3181 |   -7.30 2268 |  Lamar University
3090  Roman Miller              =  -2.59       77  |   -0.92 2602 |   -1.66 3093 |  -37.65 3258 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Papa Kounta               =  -2.59       87  |   -1.07 2729 |   -1.52 3038 |  -22.51 3112 |  UAlbany
3092  Jozohn Price              =  -2.59      104  |   -0.76 2479 |   -1.82 3141 |  -27.72 3203 |  N.C. Central
3093  Jacoi Hutchinson          =  -2.59      280  |   -1.41 2959 |   -1.18 2831 |  -11.57 2635 |  Troy
3094  Dom Clay                  =  -2.60      158  |   -2.19 3203 |   -0.41 2132 |  -17.72 2970 |  Lindenwood
3095  Rocco Awad                =  -2.60      212  |   -2.64 3246 |   +0.04 1601 |  -18.83 3014 |  NJIT
3096  Kyle Pock                 =  -2.61       75  |   -1.00 2670 |   -1.61 3075 |  -26.43 3183 |  UNI
3097  Trenton Walters           =  -2.62       94  |   -1.80 3131 |   -0.82 2548 |  -26.80 3192 |  Niagara
3098  Tybo Bailey               =  -2.62      196  |   -1.49 3000 |   -1.13 2800 |  -16.72 2931 |  Southeastern La.
3099  Bahsil Laster             =  -2.62      291  |   -1.50 3012 |   -1.12 2796 |  -18.04 2986 |  Norfolk St.
3100  Jamyron Keller            =  -2.62      170  |   -1.61 3059 |   -1.02 2707 |  -16.49 2916 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Chandler Davis            =  -2.63      149  |   -1.90 3161 |   -0.73 2460 |  -25.69 3172 |  Florida A&M
3102  DJ Davis                  =  -2.63      172  |   -1.13 2780 |   -1.50 3030 |  -27.17 3197 |  Jackson St.
3103  Shaedon Simpson           =  -2.63      104  |   -1.50 3004 |   -1.13 2804 |  -21.92 3098 |  Saint Peter's
3104  Ibrahima Traore           =  -2.64      229  |   -2.28 3215 |   -0.36 2077 |  -12.00 2669 |  Morgan St.
3105  Victor Vanderstraeten     =  -2.65      379  |   -1.26 2862 |   -1.39 2969 |  -14.37 2818 |  NJIT
3106  Chol Machot               =  -2.65      111  |   -1.76 3112 |   -0.89 2606 |   -7.98 2340 |  Georgetown
3107  Devon Arlington           =  -2.66      208  |   -2.12 3194 |   -0.54 2278 |  -16.92 2939 |  Stonehill
3108  Nick Jones                =  -2.67      190  |   -0.92 2598 |   -1.75 3126 |  -18.30 2997 |  LSU New Orleans
3109  Cham Okey                 =  -2.67      213  |   -1.20 2829 |   -1.46 3010 |  -16.61 2924 |  LSU New Orleans
3110  Makoi Mabor Makoi         =  -2.67      224  |   -1.57 3040 |   -1.10 2772 |  -16.24 2904 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Derrian Ford              =  -2.68      263  |   -0.36 2092 |   -2.32 3236 |   -8.96 2426 |  Temple
3112  Josiah Coleman            =  -2.68      274  |   -3.36 3267 |   +0.68  856 |   -9.96 2516 |  New Hampshire
3113  Nigel Thomas              =  -2.70      126  |   -1.46 2988 |   -1.24 2885 |  -35.29 3250 |  Alcorn
3114  Trent Edwards             =  -2.72      284  |   -2.75 3251 |   +0.03 1610 |  -11.90 2661 |  Morgan St.
3115  Victor Ezeh               =  -2.72      228  |   -1.85 3147 |   -0.87 2590 |  -24.06 3143 |  UMES
3116  Daniel Ntambwe            =  -2.73      163  |   -1.34 2918 |   -1.39 2970 |  -25.48 3165 |  Eastern Ill.
3117  Braylon Jackson           =  -2.73       75  |   -1.64 3068 |   -1.09 2768 |  -28.22 3207 |  South Carolina St.
3118  Jhace Johnson             =  -2.74      196  |   -1.67 3080 |   -1.07 2758 |  -14.11 2802 |  Central Conn. St.
3119  Warren Marshall IV        =  -2.75      260  |   -1.06 2719 |   -1.69 3103 |  -21.53 3086 |  Oakland
3120  Aaron Hall                =  -2.75       93  |   -2.09 3185 |   -0.67 2405 |  -37.58 3256 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Antonio Baker Jr.         =  -2.76       96  |   -0.71 2442 |   -2.05 3195 |  -37.49 3255 |  Florida A&M
3122  Isaiah Griffin            =  -2.76      287  |   -1.42 2962 |   -1.34 2937 |  -23.02 3125 |  UMES
3123  Devin Dinkins             =  -2.77      124  |   -1.69 3090 |   -1.08 2764 |  -14.52 2825 |  Delaware
3124  Jude Haigh                =  -2.78      141  |   -1.31 2901 |   -1.47 3011 |  -22.64 3116 |  Holy Cross
3125  Dramane Camara            =  -2.78      194  |   -1.18 2813 |   -1.60 3069 |  -21.50 3084 |  Norfolk St.
3126  Geon Hutchins             =  -2.78      179  |   -1.90 3163 |   -0.88 2594 |  -16.49 2915 |  UNI
3127  Carlos Lopez              =  -2.79       76  |   -0.88 2562 |   -1.91 3170 |  -30.33 3226 |  Hofstra
3128  Anton Safin               =  -2.80       86  |   -1.35 2923 |   -1.45 2993 |  -23.21 3130 |  California Baptist
3129  Langston Reynolds         =  -2.80      254  |   -1.89 3159 |   -0.91 2622 |  -13.64 2780 |  Northern Colo.
3130  Sebastien Emenalo         =  -2.81      156  |   -1.69 3088 |   -1.12 2798 |  -24.15 3146 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  JJ Starling               =  -2.81      222  |   -1.63 3066 |   -1.18 2837 |  -13.86 2787 |  Buffalo
3132  Kedrick Osby              =  -2.81      219  |   -1.76 3111 |   -1.06 2746 |  -17.87 2979 |  LSU New Orleans
3133  Noah Limol                =  -2.82      117  |   -1.99 3176 |   -0.82 2552 |  -20.06 3045 |  Mount St. Mary's
3134  London Maiden             =  -2.82      215  |   -2.22 3207 |   -0.60 2348 |  -20.98 3072 |  Detroit Mercy
3135  Jordan Lowery             =  -2.82      173  |   -1.10 2747 |   -1.72 3116 |  -20.78 3067 |  Cleveland St.
3136  Jermaine Coleman          =  -2.83      109  |   -1.45 2981 |   -1.38 2963 |  -24.14 3145 |  Youngstown St.
3137  Tayvion Tangiora          =  -2.83       96  |   -1.65 3071 |   -1.19 2841 |  -26.54 3185 |  Morehead St.
3138  Keenan Garner             =  -2.84      276  |   -0.18 1882 |   -2.65 3253 |  -12.31 2689 |  Central Mich.
3139  Ta'Zir Smith              =  -2.85      250  |   -2.32 3219 |   -0.53 2274 |  -17.80 2975 |  Robert Morris
3140  Armari Carraway           =  -2.85      108  |   -0.97 2645 |   -1.89 3163 |  -28.11 3206 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Caden Hawkins             =  -2.86       82  |   -1.04 2701 |   -1.82 3142 |  -20.67 3066 |  Southern Ill.
3142  Tanner Cuff               =  -2.87      154  |   -1.35 2930 |   -1.51 3036 |  -10.60 2562 |  Hawaii
3143  Godswill Erheriene        =  -2.88      296  |   -1.00 2669 |   -1.88 3160 |  -18.83 3015 |  UIW
3144  Jayme Mitchell Jr.        =  -2.88      153  |   -2.60 3243 |   -0.28 1984 |  -22.17 3105 |  Hampton
3145  Michael Wilson Jr.        =  -2.89      354  |   -1.70 3096 |   -1.19 2842 |  -13.15 2747 |  Canisius
3146  Denver Anglin             =  -2.90      311  |   -0.70 2430 |   -2.20 3218 |   -8.28 2359 |  Merrimack
3147  Tanner Vogel              =  -2.90      203  |   -0.38 2109 |   -2.52 3246 |  -28.85 3213 |  Eastern Ill.
3148  Khayri Dunn               =  -2.91      193  |   -0.60 2340 |   -2.31 3232 |  -17.15 2949 |  UNC Asheville
3149  Mark Butler               =  -2.91      309  |   -1.24 2845 |   -1.67 3097 |  -20.39 3055 |  Rider
3150  Chris Eagan               =  -2.92       80  |   -1.53 3023 |   -1.39 2971 |  -26.93 3194 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Daveyon Lydner            =  -2.92      116  |   -1.51 3015 |   -1.41 2979 |  -26.62 3188 |  Coppin St.
3152  Tyler Spratt              =  -2.94      258  |   -1.56 3030 |   -1.38 2965 |  -20.56 3061 |  Detroit Mercy
3153  Gideon Ekukwai            =  -2.94      153  |   -1.06 2723 |   -1.88 3161 |  -13.59 2775 |  Delaware St.
3154  JR Bartelus               =  -2.95      168  |   -2.48 3236 |   -0.47 2194 |  -21.43 3080 |  North Florida
3155  Drey Carter               =  -2.97      178  |   -0.19 1891 |   -2.78 3259 |  -22.08 3103 |  North Ala.
3156  Tai Hamilton              =  -2.97      102  |   -1.75 3110 |   -1.22 2867 |  -27.24 3198 |  Winthrop
3157  Jaden Ellis               =  -2.99      132  |   -1.47 2993 |   -1.52 3039 |  -18.70 3013 |  Army West Point
3158  Ace Valentine             =  -2.99      214  |   -1.05 2713 |   -1.94 3178 |  -21.59 3089 |  Robert Morris
3159  Jah-Mel Bruce             =  -3.00      184  |   -1.45 2978 |   -1.56 3050 |  -20.34 3054 |  Nicholls
3160  Xavier Istomin-Monroe     =  -3.01      148  |   -0.99 2665 |   -2.03 3191 |  -28.72 3212 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Steven Huan               =  -3.02       81  |   -2.45 3232 |   -0.57 2316 |  -33.15 3244 |  UMBC
3162  Jordan Skyers             =  -3.02      311  |   -1.44 2971 |   -1.59 3064 |  -18.50 3006 |  Norfolk St.
3163  James Dyson-Merwe         =  -3.03       89  |   -1.46 2990 |   -1.56 3054 |  -24.38 3151 |  Evansville
3164  Kaden Rickard             =  -3.04      141  |   -1.43 2963 |   -1.61 3073 |   -9.87 2506 |  Kennesaw St.
3165  Willie Foster             =  -3.04      223  |   -1.61 3055 |   -1.44 2990 |  -16.11 2897 |  Northern Ky.
3166  Anthony Arrington, Jr.    =  -3.05      263  |   -1.33 2915 |   -1.72 3114 |  -13.11 2745 |  Mount St. Mary's
3167  Christian Richardson      =  -3.06      147  |   -1.24 2848 |   -1.82 3136 |  -38.69 3259 |  Alcorn
3168  Jason Kimbrough Jr.       =  -3.06      267  |   -0.75 2472 |   -2.31 3231 |  -23.20 3129 |  Texas Southern
3169  Kahlil Singleton          =  -3.07      264  |   -1.60 3052 |   -1.47 3013 |  -16.65 2925 |  LSU New Orleans
3170  AJ Dent                   =  -3.07      308  |   -2.67 3247 |   -0.40 2118 |  -14.92 2843 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Cole Farrell              =  -3.07      211  |   -1.96 3171 |   -1.12 2794 |  -16.09 2893 |  Niagara
3172  Tymias Williams           =  -3.07      314  |   -1.66 3079 |   -1.42 2982 |  -26.19 3181 |  Mississippi Val.
3173  Khalil Badru              =  -3.09      203  |   -0.38 2112 |   -2.70 3254 |  -14.39 2820 |  Vermont
3174  Deraje Agbaosi            =  -3.09      269  |   -2.54 3240 |   -0.55 2293 |  -16.82 2933 |  Mercyhurst
3175  Sadiku Ibine Ayo          =  -3.10      164  |   -1.38 2943 |   -1.72 3111 |  -14.90 2841 |  Iona
3176  Matt Anglo                =  -3.11      132  |   -1.02 2685 |   -2.09 3200 |  -34.27 3247 |  Mississippi Val.
3177  Justin Page               =  -3.13      167  |   -0.67 2410 |   -2.46 3244 |  -32.17 3237 |  Southern U.
3178  Teon Tindal               =  -3.13      127  |   -1.13 2777 |   -2.00 3189 |  -20.91 3071 |  South Carolina St.
3179  Rob Diaz III              =  -3.14      293  |   -1.16 2797 |   -1.98 3185 |  -13.33 2757 |  North Dakota St.
3180  Geoff Sprouse             =  -3.16      294  |   -1.89 3160 |   -1.27 2900 |  -15.95 2886 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Khalil Farmer             =  -3.17      330  |   -1.27 2872 |   -1.90 3166 |  -19.97 3041 |  Rider
3182  Kehlin Farooq             =  -3.17      231  |   -0.37 2102 |   -2.80 3263 |  -25.37 3164 |  Texas Southern
3183  Devin Ceaser              =  -3.17      210  |   -2.72 3249 |   -0.45 2180 |  -17.21 2952 |  UMBC
3184  Ben Kalonji               =  -3.17      192  |   -2.38 3227 |   -0.80 2527 |  -21.66 3093 |  Chicago St.
3185  Lance Stone               =  -3.19      222  |   -1.50 3007 |   -1.69 3102 |  -22.27 3108 |  Detroit Mercy
3186  Zach Kraft                =  -3.20      234  |   -0.95 2627 |   -2.25 3223 |  -10.81 2577 |  North Dakota
3187  Gabe Pickens              =  -3.22      107  |   -1.31 2900 |   -1.91 3173 |  -26.15 3178 |  New Mexico St.
3188  Vince Buzelis             =  -3.22      311  |   -1.41 2954 |   -1.82 3138 |   -9.05 2430 |  South Dakota
3189  Caleb Williams            =  -3.23      226  |   -1.08 2741 |   -2.15 3210 |  -20.05 3044 |  Jacksonville
3190  Dorian McMillian          =  -3.24      310  |   -2.94 3258 |   -0.30 2004 |  -24.04 3142 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Luke Mayberry             =  -3.25      138  |   -2.39 3229 |   -0.86 2580 |  -22.92 3123 |  Navy
3192  Nathan Ojukwu             =  -3.26      130  |   -0.92 2600 |   -2.34 3238 |  -26.02 3176 |  Northwestern St.
3193  Jinwoo Kim                =  -3.27      303  |   -1.57 3041 |   -1.70 3104 |  -14.65 2833 |  Navy
3194  Taj Bryant                =  -3.28      200  |   -3.30 3264 |   +0.02 1623 |  -31.25 3229 |  Wagner
3195  Mario Tatum, Jr.          =  -3.29      344  |   -1.44 2976 |   -1.84 3149 |  -15.70 2873 |  NJIT
3196  Mike James                =  -3.29      169  |   -1.43 2965 |   -1.86 3154 |  -29.58 3219 |  Alabama St.
3197  Chas Lewless              =  -3.31      220  |   -1.87 3153 |   -1.44 2991 |  -18.03 2985 |  West Ga.
3198  Cahmai Crosby             =  -3.32      228  |   -2.11 3189 |   -1.21 2856 |  -19.76 3033 |  Omaha
3199  Chris Fields Jr.          =  -3.34      385  |   -0.95 2629 |   -2.39 3242 |  -21.95 3099 |  Oakland
3200  Jackson Skipper           =  -3.35      157  |   -1.39 2948 |   -1.96 3182 |  -24.36 3149 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Braylon Johnson           =  -3.36      174  |   -0.76 2474 |   -2.61 3252 |  -42.98 3266 |  Ark.-Pine Bluff
3202  Kaden Stuckey             =  -3.37      139  |   -1.33 2914 |   -2.04 3194 |  -29.01 3214 |  Le Moyne
3203  Danny Stephens            =  -3.38      226  |   -2.33 3220 |   -1.05 2741 |  -15.90 2883 |  Western Ill.
3204  John Kelly                =  -3.39      234  |   -2.35 3226 |   -1.04 2728 |  -20.65 3065 |  NJIT
3205  Darrion Sutton            =  -3.42      190  |   -1.12 2767 |   -2.30 3229 |  -25.30 3163 |  Southeast Mo. St.
3206  Juaquin Dixon             =  -3.42      150  |   -2.27 3214 |   -1.15 2818 |  -24.04 3141 |  West Ga.
3207  Tristen Wilson            =  -3.42      308  |   -2.61 3244 |   -0.81 2541 |  -15.38 2860 |  Holy Cross
3208  Rex Stirling              =  -3.44      117  |   -1.77 3114 |   -1.67 3098 |  -33.30 3245 |  Jacksonville
3209  Clarence Massamba         =  -3.45      208  |   -1.57 3038 |   -1.88 3162 |  -10.05 2521 |  UC Davis
3210  Nicholas McLean           =  -3.46      177  |   -1.34 2920 |   -2.12 3207 |  -20.25 3052 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Calvin Sirmans            =  -3.48      248  |   -1.25 2852 |   -2.23 3221 |  -32.57 3241 |  Alcorn
3212  Jalen Brown               =  -3.50      187  |   -2.01 3177 |   -1.49 3025 |  -21.83 3096 |  Montana
3213  Jacen Holloway            =  -3.52      332  |   -2.73 3250 |   -0.79 2521 |   -9.78 2495 |  Army West Point
3214  Elijah Elliott            =  -3.53      190  |   -1.63 3064 |   -1.90 3167 |  -20.10 3047 |  North Florida
3215  Davius Loury              =  -3.53      137  |   -2.35 3225 |   -1.18 2836 |  -29.80 3221 |  Chicago St.
3216  Josh Powell               =  -3.53      148  |   -1.79 3129 |   -1.74 3125 |  -36.79 3253 |  Alcorn
3217  Andre Pasha               =  -3.53      298  |   -2.44 3231 |   -1.10 2771 |  -14.78 2836 |  Bryant
3218  Tajae Jones               =  -3.53      148  |   -2.64 3245 |   -0.89 2604 |  -37.16 3254 |  Wagner
3219  Devin Davenport           =  -3.54      119  |   -2.18 3200 |   -1.36 2954 |  -40.55 3261 |  Eastern Ill.
3220  LeBron Thomas             =  -3.56       89  |   -2.03 3180 |   -1.53 3042 |  -31.42 3232 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Deondrea Lindsey          =  -3.59      178  |   -2.54 3238 |   -1.05 2738 |  -18.42 3001 |  Tennessee St.
3222  Eddie Cooke III           =  -3.59      203  |   -3.51 3269 |   -0.08 1753 |  -22.50 3111 |  Robert Morris
3223  Grant Whitaker            =  -3.60      132  |   -1.03 2694 |   -2.57 3250 |  -28.28 3208 |  Bellarmine
3224  Nikk Williams             =  -3.60      175  |   -3.15 3261 |   -0.45 2175 |  -32.15 3236 |  Jackson St.
3225  Juok Riak                 =  -3.63      131  |   -1.32 2903 |   -2.31 3233 |  -29.45 3215 |  Southern Utah
3226  Tory James Jr.            =  -3.67      204  |   -1.80 3132 |   -1.88 3158 |  -31.25 3228 |  Mississippi Val.
3227  Jahmari Hamilton-Brown    =  -3.69      143  |   -1.98 3174 |   -1.71 3110 |  -48.84 3272 |  Ark.-Pine Bluff
3228  James Jones               =  -3.69      194  |   -2.22 3208 |   -1.47 3014 |  -17.78 2973 |  Central Conn. St.
3229  Brandon Weston            =  -3.73      217  |   -1.58 3045 |   -2.15 3211 |  -17.17 2950 |  Southern Miss.
3230  Aidan Richard             =  -3.74      320  |   -3.26 3263 |   -0.49 2228 |  -15.79 2877 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Ries Naugle               =  -3.75      309  |   -2.25 3212 |   -1.50 3031 |  -12.42 2698 |  USC Upstate
3232  Kean Webb                 =  -3.76      160  |   -2.02 3178 |   -1.74 3124 |  -23.71 3138 |  UAlbany
3233  Braylhan Thomas           =  -3.76      177  |   -2.16 3198 |   -1.60 3067 |  -34.55 3248 |  Alcorn
3234  Flash Burton              =  -3.79      276  |   -2.33 3222 |   -1.46 3002 |  -17.69 2968 |  UMBC
3235  Everett Barnes            =  -3.80      144  |   -2.38 3228 |   -1.42 2985 |  -30.03 3222 |  Loyola Maryland
3236  Rayvon Griffith           =  -3.84      194  |   -0.27 1990 |   -3.57 3271 |  -21.58 3088 |  Cleveland St.
3237  Trenton Ruth              =  -3.84      210  |   -2.23 3209 |   -1.61 3077 |  -21.71 3094 |  Stonehill
3238  Alvin Cole                =  -3.90      220  |   -2.97 3259 |   -0.93 2646 |  -29.45 3216 |  UMES
3239  Killian Gribben           =  -3.91      169  |   -2.45 3233 |   -1.46 3004 |  -23.83 3139 |  Maine
3240  Jesse Mcintosh            =  -3.91      163  |   -0.43 2162 |   -3.48 3270 |  -24.38 3150 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Ralph Martino Jr.         =  -3.92      151  |   -2.29 3217 |   -1.63 3085 |  -31.55 3233 |  Florida A&M
3242  Dayjaun Anderson          =  -4.03      369  |   -1.31 2897 |   -2.73 3257 |  -20.42 3056 |  ULM
3243  MACALEAB.RICH             =  -4.06      140  |   -2.33 3221 |   -1.73 3117 |  -46.59 3268 |  Ark.-Pine Bluff
3244  Ben Pearce                =  -4.07      324  |   -2.20 3204 |   -1.88 3159 |  -13.60 2776 |  Manhattan
3245  Jahseem Felton            =  -4.10      136  |   -1.85 3148 |   -2.25 3224 |  -40.97 3264 |  Alcorn
3246  Carter Berg-McLean        =  -4.10      236  |   -2.16 3197 |   -1.94 3176 |  -22.74 3118 |  Loyola Maryland
3247  Daniel Dormu              =  -4.10      190  |   -1.84 3144 |   -2.27 3226 |  -33.48 3246 |  Southern U.
3248  Josh Pratt                =  -4.17      236  |   -2.24 3211 |   -1.93 3175 |   -8.48 2379 |  Columbia
3249  CJ Smith                  =  -4.21      257  |   -1.64 3069 |   -2.56 3248 |  -41.33 3265 |  Ark.-Pine Bluff
3250  Drew McKenna              =  -4.23      215  |   -3.78 3271 |   -0.45 2169 |  -18.51 3008 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Preist Ryan               =  -4.28      330  |   -2.89 3257 |   -1.38 2968 |  -15.91 2884 |  Canisius
3252  Trey Thomas               =  -4.28      254  |   -2.11 3187 |   -2.18 3215 |  -32.33 3238 |  Alcorn
3253  Treven Raymon             =  -4.31      162  |   -2.58 3241 |   -1.73 3119 |  -21.99 3100 |  South Carolina St.
3254  Bryce Baker               =  -4.31      359  |   -1.05 2710 |   -3.26 3268 |  -22.14 3104 |  Rider
3255  Malek Robinson            =  -4.32      281  |   -2.49 3237 |   -1.83 3146 |  -20.86 3069 |  Chicago St.
3256  Pavle Stosic              =  -4.33      140  |   -1.53 3025 |   -2.79 3262 |  -30.37 3227 |  FDU
3257  Karris Bilal              =  -4.40      317  |   -2.78 3253 |   -1.62 3082 |  -24.76 3157 |  Texas Southern
3258  Gabriel Martinez          =  -4.41      264  |   -1.88 3157 |   -2.52 3247 |  -31.30 3230 |  Mississippi Val.
3259  Jai’chaunn Hayes          =  -4.43      288  |   -2.08 3182 |   -2.35 3239 |  -40.81 3262 |  Ark.-Pine Bluff
3260  Jaden Miller              =  -4.45      154  |   -1.21 2833 |   -3.25 3267 |  -40.93 3263 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Micah Bell                =  -4.54      209  |   -2.47 3234 |   -2.07 3197 |  -31.41 3231 |  Prairie View
3262  Patrick O'Brien           =  -4.58      193  |   -3.74 3270 |   -0.84 2565 |  -26.02 3177 |  Bucknell
3263  Marqueas Bell             =  -4.62      217  |   -1.78 3124 |   -2.83 3265 |  -25.88 3175 |  Southeast Mo. St.
3264  Jaden Kempson             =  -4.83      287  |   -3.35 3266 |   -1.48 3018 |  -26.61 3186 |  Florida A&M
3265  Markus Blackwell          =  -4.84      111  |   -3.37 3268 |   -1.47 3016 |  -46.04 3267 |  Eastern Ill.
3266  Saadiq Moore              =  -4.89      215  |   -2.84 3256 |   -2.05 3196 |  -32.79 3243 |  UMES
3267  Jalen Tatum               =  -4.92      370  |   -2.81 3255 |   -2.10 3202 |  -39.58 3260 |  Ark.-Pine Bluff
3268  Clinton Efinda            =  -4.99      335  |   -2.12 3192 |   -2.88 3266 |  -16.97 2940 |  Canisius
3269  Ma'Kye Taylor             =  -5.03      222  |   -3.34 3265 |   -1.70 3105 |  -37.60 3257 |  Alcorn
3270  Daisean Williford         =  -5.08      268  |   -2.34 3223 |   -2.75 3258 |  -27.67 3201 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Kalli Johnson             =  -5.15      212  |   -1.83 3142 |   -3.32 3269 |  -46.79 3269 |  Ark.-Pine Bluff
3272  Creed Williamson          =  -7.58      323  |   -3.85 3272 |   -3.73 3272 |  -48.05 3271 |  Ark.-Pine Bluff
```
