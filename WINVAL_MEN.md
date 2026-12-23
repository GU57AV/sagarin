# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-23. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 23 Wednesday, 2202 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.36      396  |   +4.44    5 |   +2.92   25 |  +24.44   68 |  Arizona
   2  Tyler Tanner              =  +7.26      414  |   +3.24   34 |   +4.02    4 |  +31.85   10 |  Vanderbilt
   3  Pryce Sandfort            =  +6.67      408  |   +5.35    1 |   +1.31  456 |  +26.05   47 |  Nebraska
   4  Quinn Ellis               =  +6.53      448  |   +3.51   20 |   +3.02   22 |  +20.98  155 |  St. John's (NY)
   5  Austin Goosby             =  +6.39      376  |   +2.62  102 |   +3.77    5 |  +30.13   15 |  Texas
   6  Dedan Thomas Jr.          =  +6.23      405  |   +3.32   28 |   +2.91   28 |  +22.91  104 |  Houston
   7  Quentin Coleman           =  +6.13      329  |   +4.90    3 |   +1.23  514 |  +29.04   21 |  Illinois
   8  Andrej Stojakovic         =  +5.95      339  |   +5.25    2 |   +0.70  892 |  +29.04   22 |  Illinois
   9  Mason Falslev             =  +5.87      422  |   +4.28    6 |   +1.58  310 |  +25.63   53 |  Utah St.
  10  Caleb Holt                =  +5.77      406  |   +3.36   27 |   +2.41   68 |  +21.17  145 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Shelton Henderson         =  +5.76      417  |   +1.65  380 |   +4.11    3 |  +26.58   43 |  Miami (FL)
  12  Ben Henshall              =  +5.64      324  |   +2.85   74 |   +2.79   35 |  +26.42   44 |  Ole Miss
  13  Dallin Hall               =  +5.62      435  |   +4.21    7 |   +1.41  403 |  +24.82   63 |  Utah St.
  14  Brady Koehler             =  +5.59      408  |   +4.12    9 |   +1.47  371 |  +18.23  232 |  Notre Dame
  15  Cayden Boozer             =  +5.55      308  |   +2.64   97 |   +2.91   26 |  +22.80  108 |  Duke
  16  Donovan Dent              =  +5.52      458  |   +3.18   38 |   +2.34   80 |  +23.03  101 |  LSU
  17  Brayden Shorter           =  +5.50      309  |   +2.83   77 |   +2.67   46 |  +28.45   27 |  Murray St.
  18  Robert Wright III         =  +5.47      316  |   +3.80   14 |   +1.66  261 |  +24.12   75 |  BYU
  19  Tomislav Ivisic           =  +5.44      289  |   +3.93   11 |   +1.50  354 |  +31.89    9 |  Illinois
  20  Tounde Yessoufou          =  +5.42      350  |   +1.89  295 |   +3.54    7 |  +22.51  114 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jermaine O'Neal Jr.       =  +5.36      186  |   +2.69   93 |   +2.67   47 |  +35.52    2 |  SMU
  22  Johann Grünloh            =  +5.27      388  |   +1.81  320 |   +3.46    8 |  +22.98  102 |  Virginia
  23  Jaylen Petty              =  +5.21      340  |   +2.99   52 |   +2.22  103 |  +25.73   51 |  UCLA
  24  Darren Harris             =  +5.17      392  |   +4.20    8 |   +0.97  687 |  +26.29   46 |  Indiana
  25  Adam Clark                =  +5.17      409  |   +2.78   82 |   +2.39   72 |  +22.77  110 |  Ole Miss
  26  Jaeden Mustaf             =  +5.17      345  |   +2.56  115 |   +2.61   53 |  +27.24   36 |  Indiana
  27  Royce Parham              =  +5.07      361  |   +2.58  108 |   +2.49   58 |  +21.79  131 |  Marquette
  28  Cruz Davis                =  +4.98      398  |   +1.53  446 |   +3.44    9 |  +20.31  173 |  Texas Tech
  29  Brent Bland               =  +4.97      225  |   +3.04   46 |   +1.93  158 |  +33.67    5 |  Miami (FL)
  30  Zavier Zens               =  +4.93      277  |   +3.46   21 |   +1.47  372 |  +29.32   20 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Tre White                 =  +4.91      400  |   +2.65   95 |   +2.26   96 |  +18.76  215 |  Kansas
  32  Ryan Moesch               =  +4.90      389  |   +2.44  143 |   +2.46   62 |  +23.15   96 |  Syracuse
  33  Brandon Williams          =  +4.87      205  |   +2.91   63 |   +1.96  154 |  +35.16    3 |  UCLA
  34  Lincoln Williams          =  +4.86      207  |   +3.82   12 |   +1.04  635 |  +31.72   11 |  Illinois
  35  JJ Andrews                =  +4.84      268  |   +2.16  209 |   +2.68   44 |  +22.64  112 |  Arkansas
  36  Samet Yigitoglu           =  +4.83      279  |   +1.94  272 |   +2.89   30 |  +29.74   17 |  Indiana
  37  Asim Djulovic             =  +4.82      368  |   +3.36   26 |   +1.46  379 |  +16.44  311 |  Butler
  38  Nikola Kusturica          =  +4.81      352  |   +2.43  149 |   +2.39   73 |  +24.18   72 |  UCLA
  39  Urban Klavzar             =  +4.73      301  |   +2.82   78 |   +1.91  165 |  +22.07  121 |  Florida
  40  Michael Ruzic             =  +4.72      302  |   +2.87   69 |   +1.86  186 |  +26.61   42 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jalil Bethea              =  +4.72      305  |   +2.08  228 |   +2.65   50 |  +23.21   94 |  Pittsburgh
  42  Coen Carr                 =  +4.71      284  |   +2.44  144 |   +2.27   93 |  +21.96  124 |  Michigan St.
  43  Thijs De Ridder           =  +4.71      355  |   +2.91   64 |   +1.81  202 |  +23.29   91 |  Virginia
  44  Ethan Brown               =  +4.71      345  |   +2.54  122 |   +2.17  109 |  +27.38   35 |  Illinois
  45  Miles Heide               =  +4.70      244  |   +1.55  433 |   +3.15   16 |  +24.35   69 |  Virginia Tech
  46  Chase Foster              =  +4.69      413  |   +2.95   55 |   +1.74  227 |  +19.84  178 |  Pittsburgh
  47  John Mobley Jr.           =  +4.57      426  |   +3.71   16 |   +0.87  765 |  +10.93  633 |  Ohio St.
  48  Joseph Tugler             =  +4.57      330  |   +2.85   76 |   +1.72  230 |  +21.11  148 |  Houston
  49  Braden Huff               =  +4.56      346  |   +2.46  141 |   +2.10  121 |  +12.43  531 |  Gonzaga
  50  David Punch               =  +4.52      369  |   +3.42   23 |   +1.10  598 |  +25.85   50 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Thomas Haugh              =  +4.50      411  |   +3.82   13 |   +0.69  901 |  +17.03  286 |  Florida
  52  Narcisse Ngoy             =  +4.48      191  |   +1.37  528 |   +3.11   20 |  +27.71   33 |  Auburn
  53  Joe Philon III            =  +4.47      248  |   +2.54  119 |   +1.92  161 |  +29.43   19 |  UCLA
  54  Alijah Arenas             =  +4.46      421  |   +2.24  187 |   +2.22  104 |  +17.82  249 |  Southern California
  55  Josh Clark                =  +4.45      182  |   +3.03   47 |   +1.42  401 |  +29.63   18 |  Marquette
  56  Jake Hall                 =  +4.44      399  |   +2.29  170 |   +2.15  113 |  +12.23  547 |  New Mexico
  57  Caleb Gaskins             =  +4.44      294  |   +1.14  661 |   +3.30   13 |  +31.43   12 |  Miami (FL)
  58  Baba Oladotun             =  +4.41      239  |   +1.51  462 |   +2.91   29 |  +17.59  265 |  Maryland
  59  Tre Singleton             =  +4.41      375  |   +1.29  584 |   +3.12   19 |  +21.22  143 |  Iowa St.
  60  Adonis Ratliff            =  +4.40      271  |   +2.63   98 |   +1.77  213 |  +24.31   70 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Cale Jacobsen             =  +4.40      346  |   +1.09  695 |   +3.31   11 |  +23.05   99 |  Nebraska
  62  Jeremy Dent-Smith         =  +4.39      396  |   +3.58   18 |   +0.82  807 |  +13.23  484 |  Saint Mary's (CA)
  63  Matas Vokietaitis         =  +4.39      350  |   +1.61  406 |   +2.79   36 |  +27.02   38 |  Texas
  64  Jeremy Fears Jr.          =  +4.39      381  |   +2.08  222 |   +2.31   87 |  +18.06  239 |  Michigan St.
  65  Amari Allen               =  +4.38      424  |   +2.88   67 |   +1.50  357 |   +7.37  920 |  Alabama
  66  Gavin Hightower           =  +4.37      255  |   -0.10 1800 |   +4.47    2 |  +17.69  259 |  Providence
  67  Bryce Lindsay             =  +4.35      335  |   +2.85   73 |   +1.50  356 |  +24.12   76 |  Indiana
  68  Robert Fields             =  +4.35      325  |   +2.77   84 |   +1.58  316 |  +23.40   89 |  Texas St.
  69  Jalen Cox                 =  +4.32      198  |   +1.29  585 |   +3.03   21 |  +30.50   14 |  Southern California
  70  Jamichael Stillwell       =  +4.30      256  |   +1.37  535 |   +2.93   24 |  +22.46  116 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Adrien Stevens            =  +4.29      336  |   +2.54  121 |   +1.75  223 |  +20.87  158 |  Marquette
  72  Isaiah Johnson            =  +4.28      386  |   +2.26  181 |   +2.02  140 |  +23.68   86 |  Texas
  73  Ryan Prather Jr.          =  +4.28      380  |   +2.05  236 |   +2.23  101 |  +21.25  142 |  Iowa St.
  74  Isaac Asuma               =  +4.26      382  |   +2.00  255 |   +2.26   97 |  +17.52  267 |  Minnesota
  75  Kashie Natt               =  +4.26      371  |   +3.23   36 |   +1.03  637 |  +18.51  221 |  Oklahoma St.
  76  J.P. Estrella             =  +4.26      337  |   +3.41   24 |   +0.85  775 |  +11.85  574 |  Michigan
  77  Lovro Urbiha              =  +4.24      340  |   +2.34  162 |   +1.91  168 |  +20.31  172 |  George Washington
  78  Dovydas Butka             =  +4.23      394  |   +2.19  202 |   +2.05  131 |  +14.47  416 |  Boise St.
  79  Trevan Leonhardt          =  +4.23      227  |   +2.63   99 |   +1.61  293 |  +31.00   13 |  Nebraska
  80  Tae Simmons               =  +4.21      272  |   +3.11   41 |   +1.11  596 |  +19.69  184 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Kevair Kennedy            =  +4.20      461  |   +3.18   37 |   +1.02  650 |  +16.43  313 |  Wake Forest
  82  Sananda Fru               =  +4.20      301  |   +0.53 1145 |   +3.67    6 |  +22.85  106 |  Marquette
  83  Sebastian Williams-Adams  =  +4.19      312  |   +2.38  155 |   +1.82  197 |  +29.75   16 |  Vanderbilt
  84  Sam Lewis                 =  +4.19      364  |   +1.83  313 |   +2.36   77 |  +21.87  127 |  Virginia
  85  Tyler Tejada              =  +4.18      317  |   +2.23  191 |   +1.95  155 |  +20.46  168 |  Cincinnati
  86  Brandon Benjamin          =  +4.17      283  |   +1.49  470 |   +2.68   45 |  +23.05  100 |  Boston College
  87  Seydou Traore             =  +4.17      280  |   +2.81   79 |   +1.36  427 |  +23.73   84 |  West Virginia
  88  Chandler Bing             =  +4.17      330  |   +2.53  125 |   +1.64  276 |  +28.86   24 |  Vanderbilt
  89  Eric Dailey Jr.           =  +4.16      327  |   +1.87  299 |   +2.29   89 |  +23.85   79 |  UCLA
  90  Braylon Mullins           =  +4.16      334  |   +3.28   32 |   +0.88  754 |  +16.79  297 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Leroy Blyden Jr.          =  +4.15      392  |   +1.36  540 |   +2.79   34 |  +18.09  238 |  Kansas
  92  Zak Smrekar               =  +4.14      416  |   +2.54  120 |   +1.60  297 |  +17.22  273 |  Boston College
  93  Paul Djobet               =  +4.14      397  |   +2.24  188 |   +1.90  170 |  +21.22  144 |  Texas St.
  94  Jordan Scott              =  +4.14      321  |   +1.70  359 |   +2.43   65 |  +17.75  255 |  Michigan St.
  95  Tyran Stokes              =  +4.13      286  |   +1.86  305 |   +2.27   94 |  +18.81  212 |  Kansas
  96  Tamin Lipsey              =  +4.11      389  |   -0.38 2085 |   +4.49    1 |  +21.25  141 |  Iowa St.
  97  Martin Somerville         =  +4.10      299  |   +2.78   83 |   +1.33  446 |  +24.23   71 |  West Virginia
  98  Nojus Indrusaitis         =  +4.07      356  |   +2.79   81 |   +1.28  477 |  +16.19  330 |  California
  99  Mo Dioubate               =  +4.07      322  |   +2.55  118 |   +1.52  346 |  +23.75   82 |  LSU
 100  Elijah Perryman           =  +4.03      213  |   +2.71   89 |   +1.32  454 |  +25.30   57 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Layden Blocker            =  +4.01      357  |   +0.78  931 |   +3.23   14 |  +16.71  302 |  DePaul
 102  Ben Hammond               =  +3.99      381  |   +2.34  160 |   +1.65  271 |  +18.42  227 |  Virginia Tech
 103  Blake Barkley             =  +3.99      283  |   +2.15  212 |   +1.84  190 |  +18.91  206 |  Grand Canyon
 104  Peter Bandelj             =  +3.99      316  |   +1.52  458 |   +2.47   60 |  +15.54  366 |  Nevada
 105  Trevin Jirak              =  +3.98      256  |   +2.86   72 |   +1.13  575 |  +21.64  133 |  Iowa
 106  Jacob Cofie               =  +3.94      309  |   +1.40  515 |   +2.54   54 |  +21.29  139 |  Southern California
 107  Juan Fernández            =  +3.93      339  |   +1.57  423 |   +2.36   78 |  +16.75  299 |  South Carolina
 108  Cooper Koch               =  +3.93      340  |   +2.26  183 |   +1.67  259 |  +17.78  251 |  Iowa
 109  Moustapha Thiam           =  +3.93      230  |   +2.58  109 |   +1.35  433 |  +15.16  380 |  Michigan
 110  JJ Mandaquit              =  +3.93      429  |   +1.59  416 |   +2.34   81 |  +16.87  295 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Kur Teng                  =  +3.92      196  |   +3.02   49 |   +0.90  739 |  +25.56   55 |  Michigan St.
 112  Tyler Betsey              =  +3.91      391  |   +2.47  140 |   +1.44  393 |  +17.99  241 |  BYU
 113  Stefan Vaaks              =  +3.90      312  |   +3.44   22 |   +0.46 1124 |  +26.02   48 |  Illinois
 114  Tyshawn Archie            =  +3.88      191  |   +1.57  425 |   +2.31   86 |  +32.01    8 |  Texas A&M
 115  Damarion Dennis           =  +3.87      248  |   +1.19  639 |   +2.68   43 |  +24.62   66 |  Texas Tech
 116  Mason Williams            =  +3.86      247  |   +2.93   61 |   +0.93  721 |  +18.06  240 |  Kentucky
 117  Santiago Trouet           =  +3.86      254  |   +1.62  398 |   +2.24  100 |  +25.09   60 |  Ole Miss
 118  Flory Bidunga             =  +3.86      375  |   +2.59  106 |   +1.27  484 |  +11.23  608 |  Louisville
 119  Jesse McCulloch           =  +3.85      103  |   +2.14  215 |   +1.71  240 |  +33.98    4 |  Michigan St.
 120  Simon Majok               =  +3.85      213  |   +1.39  520 |   +2.46   63 |  +20.27  174 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Trey Kaufman-Renn         =  +3.83      353  |   +1.43  501 |   +2.41   69 |  +18.32  228 |  Kansas
 122  John Blackwell            =  +3.83      365  |   +2.03  245 |   +1.80  204 |  +17.29  272 |  Duke
 123  Somto Cyril               =  +3.82      288  |   +1.95  268 |   +1.87  179 |  +28.03   31 |  Miami (FL)
 124  Leonardo Marangon         =  +3.80      210  |   +1.94  271 |   +1.86  183 |  +16.42  315 |  Providence
 125  Mark Morano               =  +3.80      287  |   +2.00  254 |   +1.80  203 |  +26.76   40 |  Syracuse
 126  Aiden Sherrell            =  +3.79      375  |   +2.30  169 |   +1.49  361 |  +25.58   54 |  Indiana
 127  Mihailo Petrovic          =  +3.78      222  |   +1.07  709 |   +2.71   42 |  +16.95  291 |  Seton Hall
 128  Tyler Boston              =  +3.78      385  |   +0.44 1231 |   +3.33   10 |  +16.75  298 |  Seattle U
 129  Brenen Lorient            =  +3.77      303  |   +2.52  128 |   +1.25  493 |  +20.87  157 |  West Virginia
 130  Jackson McAndrew          =  +3.76      304  |   +3.29   30 |   +0.47 1110 |  +12.94  504 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Miles Sadler              =  +3.76      388  |   +2.80   80 |   +0.95  704 |  +19.95  177 |  West Virginia
 132  Hampton Sanders           =  +3.75      268  |   +2.95   57 |   +0.80  814 |  +16.29  324 |  Columbia
 133  Kael Combs                =  +3.72      251  |   +2.65   96 |   +1.07  618 |  +19.78  181 |  Iowa
 134  Jackson Shelstad          =  +3.72      428  |   +1.23  619 |   +2.49   57 |  +10.20  689 |  Louisville
 135  Jayden Leverett           =  +3.72      129  |   +2.01  253 |   +1.71  243 |  +38.73    1 |  Vanderbilt
 136  Jayden Ross               =  +3.71      354  |   +1.68  371 |   +2.04  135 |  +16.05  337 |  UConn
 137  Silas Demary Jr.          =  +3.71      374  |   +2.31  165 |   +1.40  409 |  +14.58  409 |  UConn
 138  Jacob Walker              =  +3.71      359  |   +1.99  259 |   +1.71  239 |  +17.70  257 |  Oklahoma St.
 139  Mike McNair, Jr.          =  +3.69      341  |   +2.29  171 |   +1.39  413 |  +11.29  604 |  Maryland
 140  Derek Dixon               =  +3.68      432  |   +1.89  293 |   +1.79  205 |  +16.44  312 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Chance Mallory            =  +3.68      346  |   +3.01   50 |   +0.67  910 |  +20.57  164 |  Virginia
 142  Pavle Nikolic             =  +3.66      190  |   +1.52  457 |   +2.14  114 |  +26.97   39 |  Murray St.
 143  Jalen Shelley             =  +3.66      340  |   +2.56  114 |   +1.09  606 |  +19.57  192 |  Texas A&M
 144  Isaac Garrett             =  +3.65      320  |   +1.94  275 |   +1.72  235 |  +18.52  220 |  High Point
 145  Amadou Seini              =  +3.62      191  |   +1.37  531 |   +2.25   99 |  +27.98   32 |  West Virginia
 146  Vincent Iwuchukwu         =  +3.62      316  |   +3.72   15 |   -0.10 1747 |  +16.67  303 |  Georgetown
 147  Alex Condon               =  +3.62      365  |   +1.91  286 |   +1.71  244 |  +17.01  290 |  Florida
 148  Brayden Fagbemi           =  +3.61      174  |   +1.53  444 |   +2.08  125 |  +19.53  193 |  UC Davis
 149  Ace Glass III             =  +3.61      315  |   +2.03  242 |   +1.57  319 |  +28.44   28 |  Vanderbilt
 150  Keanu Dawes               =  +3.61      285  |   +1.97  263 |   +1.63  279 |  +20.37  170 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Seth Trimble              =  +3.59      246  |   +2.39  153 |   +1.20  531 |  +11.20  611 |  Louisville
 152  Preston Edmead            =  +3.58      423  |   +3.96   10 |   -0.38 2051 |  +16.19  328 |  NC State
 153  Kam Williams              =  +3.58      219  |   +0.82  903 |   +2.77   37 |  +16.61  308 |  Kentucky
 154  Mason Williams            =  +3.58      312  |   +1.86  306 |   +1.72  232 |  +17.68  262 |  Seattle U
 155  Justin Ray                =  +3.58      384  |   +4.45    4 |   -0.87 2532 |  +16.63  307 |  Wake Forest
 156  Christian Bliss           =  +3.58      294  |   +0.84  883 |   +2.74   40 |  +15.67  355 |  Stanford
 157  Ilias Kamardine           =  +3.58      364  |   +1.66  374 |   +1.91  166 |  +21.11  149 |  Ole Miss
 158  Baye Ndongo               =  +3.58      408  |   +2.29  173 |   +1.29  474 |  +17.10  279 |  Pittsburgh
 159  Blake Ellwein             =  +3.57      129  |   +1.76  336 |   +1.81  200 |  +22.89  105 |  South Dakota St.
 160  Daniel Freitag            =  +3.56      383  |   +3.10   42 |   +0.46 1120 |  +18.26  230 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Josh Hubbard              =  +3.56      426  |   +2.08  229 |   +1.48  365 |  +11.38  602 |  Mississippi St.
 162  Leon Bond III             =  +3.55      229  |   +0.43 1244 |   +3.13   18 |  +23.73   85 |  Iowa St.
 163  Davi Remagen              =  +3.55      332  |   +2.27  177 |   +1.28  482 |   +8.04  860 |  UT Martin
 164  Abass Bodija              =  +3.54      282  |   +1.16  647 |   +2.38   74 |  +15.00  388 |  Fordham
 165  Chance Gladden            =  +3.54      329  |   +3.28   33 |   +0.26 1355 |  +15.63  359 |  San Diego St.
 166  Joel Foxwell              =  +3.53      410  |   +1.62  396 |   +1.91  167 |  +14.71  401 |  Arizona St.
 167  Jason Rivera-Torres       =  +3.52      318  |   +1.12  675 |   +2.39   70 |  +16.36  317 |  High Point
 168  Elijah Williams           =  +3.52      221  |   +2.49  134 |   +1.02  647 |  +20.54  165 |  Baylor
 169  Chase McCarty             =  +3.51      232  |   +0.87  856 |   +2.64   51 |  +20.85  159 |  Houston
 170  DeWayne Brown II          =  +3.51      343  |   +1.07  706 |   +2.44   64 |  +13.42  477 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Thomas Dowd               =  +3.51      303  |   +0.29 1389 |   +3.22   15 |  +17.69  258 |  Auburn
 172  Sadiq White Jr.           =  +3.51      285  |   +1.88  296 |   +1.63  283 |  +21.83  129 |  Syracuse
 173  DJ Thomas                 =  +3.50      306  |   +0.54 1131 |   +2.96   23 |  +18.77  214 |  TCU
 174  Dame Sarr                 =  +3.49      340  |   +1.13  673 |   +2.36   76 |  +17.88  247 |  Duke
 175  Rodney Brown Jr.          =  +3.47      263  |   +1.10  686 |   +2.37   75 |  +15.38  373 |  Seton Hall
 176  David Iweze               =  +3.47      117  |   +2.35  159 |   +1.12  584 |  +32.34    7 |  Cincinnati
 177  Abdi Bashir Jr.           =  +3.46      307  |   +2.60  104 |   +0.86  769 |  +23.77   81 |  LSU
 178  Javan Buchanan            =  +3.46      241  |   +1.80  321 |   +1.66  264 |  +22.46  115 |  West Virginia
 179  Benjamin Bill             =  +3.46      303  |   +2.48  138 |   +0.98  683 |  +13.17  486 |  St. Bonaventure
 180  Keyshawn Hall             =  +3.46      415  |   +2.35  157 |   +1.11  594 |  +17.38  271 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  BJ Davis                  =  +3.45      391  |   +0.98  780 |   +2.48   59 |  +10.16  695 |  Creighton
 182  Gavin Walsh               =  +3.43      340  |   +3.24   35 |   +0.20 1430 |  +13.53  465 |  UNCW
 183  Tim Ibukunoluwa           =  +3.43      502  |   +2.01  248 |   +1.42  400 |   +8.25  834 |  Siena
 184  Quentin Jones             =  +3.43      414  |   +2.89   66 |   +0.54 1040 |  +14.72  400 |  Saint Louis
 185  Damarius Owens            =  +3.42      208  |   +1.37  533 |   +2.05  129 |  +24.77   64 |  Marquette
 186  Ivan Kharchenkov          =  +3.42      351  |   +2.45  142 |   +0.97  690 |  +16.19  329 |  Arizona
 187  Delrecco Gillespie        =  +3.40      298  |   +1.26  604 |   +2.14  115 |  +19.13  201 |  Houston
 188  Isaac Williams            =  +3.40      266  |   +1.48  476 |   +1.92  164 |  +18.20  235 |  Baylor
 189  Chauncey Wiggins          =  +3.39      164  |   +2.18  204 |   +1.20  526 |  +15.66  356 |  Gonzaga
 190  DJ Hall                   =  +3.38      387  |   +3.02   48 |   +0.37 1222 |  +19.67  186 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Luka Bogavac              =  +3.38      198  |   +1.34  549 |   +2.04  133 |  +21.85  128 |  Oklahoma St.
 192  Kyler Theophile           =  +3.38      280  |   +2.23  192 |   +1.15  565 |  +11.74  580 |  Kennesaw St.
 193  Trent Pierce              =  +3.35      345  |   +2.38  154 |   +0.97  688 |  +14.24  427 |  Missouri
 194  Patrick Ngongba           =  +3.35      282  |   +0.69  998 |   +2.66   49 |  +17.98  243 |  Duke
 195  Berke Buyuktuncel         =  +3.34      320  |   +2.06  233 |   +1.28  478 |  +26.73   41 |  Vanderbilt
 196  William Berg              =  +3.33      270  |   +1.63  387 |   +1.70  251 |  +14.94  393 |  Wichita St.
 197  Jamichael Davis           =  +3.31      252  |   +2.40  151 |   +0.91  738 |  +17.09  280 |  Rutgers
 198  Latrell Allmond           =  +3.30      205  |   +1.73  346 |   +1.57  317 |  +23.38   90 |  Oklahoma St.
 199  Michael Cooper            =  +3.29      354  |   +2.06  231 |   +1.23  515 |  +13.44  476 |  California
 200  Brandon Lee               =  +3.29      348  |   +2.86   70 |   +0.43 1152 |  +13.05  499 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Blake Harper              =  +3.28      348  |   +2.34  161 |   +0.94  712 |  +12.33  537 |  VCU
 202  Bryson Howard             =  +3.28      132  |   +1.40  511 |   +1.88  177 |  +27.08   37 |  Duke
 203  Dior Johnson              =  +3.26      456  |   +2.51  130 |   +0.75  852 |   +8.05  858 |  UCF
 204  Mercy Miller              =  +3.22      343  |   +2.71   88 |   +0.51 1065 |  +19.46  196 |  Houston
 205  Kellen Pickett            =  +3.22      346  |   +2.36  156 |   +0.86  767 |  +12.68  520 |  Wright St.
 206  Anthony Brown Jr          =  +3.22      223  |   +1.21  630 |   +2.01  142 |  +28.55   26 |  Vanderbilt
 207  MJ Collins                =  +3.22      328  |   +1.65  378 |   +1.56  323 |  +18.42  226 |  Cincinnati
 208  Michael Gray Jr.          =  +3.22      227  |   +0.88  852 |   +2.33   82 |  +15.59  361 |  Wichita St.
 209  Nikos Chitikoudis         =  +3.20      230  |   +1.10  685 |   +2.10  122 |  +16.74  300 |  Xavier
 210  Markus Burton             =  +3.19      361  |   +2.29  172 |   +0.90  743 |  +23.40   88 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Daniel Culberson          =  +3.19      161  |   +0.93  822 |   +2.26   95 |  +15.18  379 |  CSUN
 212  Taylen Kinney             =  +3.19      364  |   +2.27  178 |   +0.92  729 |  +16.66  305 |  Kansas
 213  Layne Taylor              =  +3.18      434  |   +1.52  450 |   +1.66  263 |   +9.91  722 |  Arkansas St.
 214  Toni Bryant               =  +3.18      360  |   +1.07  707 |   +2.11  119 |  +15.82  349 |  Missouri
 215  Billy Richmond III        =  +3.18      405  |   +1.87  301 |   +1.31  459 |  +14.13  435 |  Arkansas
 216  Jaxon Kohler              =  +3.18      330  |   +2.23  189 |   +0.94  711 |  +18.42  225 |  BYU
 217  Elijah Crawford           =  +3.17      397  |   +1.66  376 |   +1.51  350 |   +9.95  717 |  Villanova
 218  Sam Alexis                =  +3.17      235  |   +2.71   90 |   +0.46 1122 |  +23.84   80 |  Indiana
 219  Corey Hadnot II           =  +3.17      240  |   +1.31  576 |   +1.86  185 |  +22.03  123 |  Houston
 220  Taj DeGourville           =  +3.15      230  |   +1.61  403 |   +1.55  333 |  +21.90  126 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Nick Dorn                 =  +3.15      278  |   +1.57  424 |   +1.58  313 |  +24.14   74 |  Miami (FL)
 222  Luke Wilson               =  +3.15      277  |   +1.86  303 |   +1.29  476 |  +21.26  140 |  Syracuse
 223  Skyy Clark                =  +3.15      419  |   +2.56  117 |   +0.59  990 |  +19.79  180 |  LSU
 224  RJ Keene                  =  +3.14      175  |   +1.26  602 |   +1.88  176 |  +20.76  160 |  NC State
 225  Adam Olsen                =  +3.14      280  |   +1.44  493 |   +1.70  249 |  +17.22  274 |  Auburn
 226  Karson Templin            =  +3.13      304  |   +2.63  100 |   +0.50 1078 |  +22.71  111 |  Utah St.
 227  Drew Cooper               =  +3.13      171  |   +1.71  357 |   +1.41  402 |   +5.73 1068 |  Southeast Mo. St.
 228  Damon Wilkinson           =  +3.13      224  |   +1.41  508 |   +1.71  238 |  +22.91  103 |  Nebraska
 229  Isiah Harwell             =  +3.13      314  |   +2.70   92 |   +0.43 1154 |  +10.98  630 |  Gonzaga
 230  Austin Rapp               =  +3.12      259  |   +1.53  448 |   +1.60  302 |  +13.15  488 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Joson Sanon               =  +3.12      307  |   +2.57  113 |   +0.55 1032 |  +21.46  135 |  West Virginia
 232  Isaac Carr                =  +3.10      313  |   +1.59  415 |   +1.52  348 |  +17.07  282 |  Wake Forest
 233  Arafan Diane              =  +3.09      191  |   +1.16  650 |   +1.93  157 |  +24.53   67 |  Houston
 234  Jason Schofield           =  +3.09      235  |   +2.31  166 |   +0.78  826 |  +14.16  432 |  Loyola Chicago
 235  Jonathan Powell           =  +3.09      497  |   +1.04  724 |   +2.05  130 |  +15.36  374 |  Pittsburgh
 236  Rylan Griffen             =  +3.08      329  |   +0.58 1098 |   +2.50   56 |  +16.64  306 |  Texas A&M
 237  Junior County             =  +3.08      196  |   +1.52  452 |   +1.56  328 |  +18.90  207 |  UConn
 238  Chance Westry             =  +3.08      294  |   +1.36  536 |   +1.71  237 |  +14.16  431 |  Xavier
 239  Brandon Bass Jr.          =  +3.07      262  |   +2.57  111 |   +0.50 1077 |  +17.05  283 |  Florida St.
 240  Dante Allen               =  +3.07      396  |   +1.61  402 |   +1.46  375 |  +22.25  120 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sonny Wilson              =  +3.07      515  |   +3.31   29 |   -0.24 1889 |   +8.88  801 |  South Fla.
 242  Armelo Boone              =  +3.06      309  |   +0.87  859 |   +2.19  106 |   +8.03  864 |  Western Ky.
 243  Juke Harris               =  +3.06      309  |   +0.80  917 |   +2.26   98 |  +13.96  442 |  Tennessee
 244  Rodney Rice               =  +3.05      380  |   +1.51  464 |   +1.54  335 |  +15.95  341 |  Southern California
 245  Damari Wheeler-Thomas     =  +3.05      395  |   +2.62  101 |   +0.43 1158 |  +12.27  545 |  Boise St.
 246  Connor May                =  +3.05      162  |   +0.66 1041 |   +2.39   71 |   +9.65  745 |  Yale
 247  Braedan Lue               =  +3.02      189  |   +1.01  754 |   +2.02  141 |  +17.95  244 |  Tennessee
 248  Collin Chandler           =  +3.02      269  |   +3.52   19 |   -0.50 2165 |  +19.31  197 |  BYU
 249  Churchill Abass           =  +3.02      200  |   +2.25  186 |   +0.77  835 |  +13.15  489 |  UCF
 250  Kimani Hamilton           =  +3.01      309  |   +1.36  541 |   +1.66  268 |  +12.74  515 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Riley Allenspach          =  +3.01      161  |   +2.44  146 |   +0.57 1007 |  +24.83   62 |  Cincinnati
 252  Sebastian Wilkins         =  +3.01      215  |   +1.15  657 |   +1.86  184 |  +18.79  213 |  Duke
 253  François Wibaut           =  +3.01      223  |   +1.50  466 |   +1.50  355 |  +13.14  490 |  Penn St.
 254  Tom Koppens               =  +3.00      273  |   +2.18  203 |   +0.82  801 |   +8.51  824 |  CSU Bakersfield
 255  Latrell Davis             =  +3.00      348  |   +2.26  182 |   +0.74  859 |  +13.71  452 |  San Diego St.
 256  Garwey Dual               =  +3.00      209  |   +1.72  354 |   +1.28  479 |  +17.51  268 |  Syracuse
 257  Nasir Meyer               =  +3.00      370  |   +1.43  497 |   +1.57  322 |  +13.71  453 |  Wyoming
 258  Jalen Reece               =  +2.99      166  |   +1.35  545 |   +1.64  272 |  +25.99   49 |  Texas A&M
 259  Anthony Robinson II       =  +2.99      260  |   +1.63  392 |   +1.37  426 |  +16.10  334 |  Florida St.
 260  Jaden Bailes              =  +2.99      264  |   +0.96  792 |   +2.04  136 |  +17.75  254 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Blue Cain                 =  +2.98      394  |   +1.15  653 |   +1.82  195 |  +13.29  481 |  Georgia
 262  Ben Roseborough           =  +2.97      297  |   +2.11  220 |   +0.86  768 |  +10.23  688 |  Towson
 263  Dante Censori-Hercules    =  +2.96      212  |   +1.38  525 |   +1.58  308 |   +6.17 1025 |  Portland
 264  Tomislav Buljan           =  +2.96      285  |   +2.49  136 |   +0.47 1108 |  +11.94  566 |  Maryland
 265  Kahmare Holmes            =  +2.96      220  |   +2.03  246 |   +0.93  725 |  +19.79  179 |  DePaul
 266  Kellen Thames             =  +2.96      305  |   +1.42  503 |   +1.54  339 |  +17.68  261 |  Saint Louis
 267  Efrem Johnson             =  +2.95      211  |   +2.11  218 |   +0.84  786 |  +18.86  210 |  Virginia Tech
 268  Armoni Zeigler            =  +2.95      432  |   +1.52  453 |   +1.43  397 |  +14.84  395 |  Boston College
 269  Aaron McGee               =  +2.95      322  |   +1.47  482 |   +1.48  366 |  +13.71  455 |  Arkansas St.
 270  Ismaila Diagne            =  +2.95      319  |   +0.98  778 |   +1.97  151 |   +6.40 1001 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Oziyah Sellers            =  +2.93      427  |   +0.86  867 |   +2.07  127 |  +13.25  483 |  SMU
 272  Luke Almodovar            =  +2.93      293  |   +2.48  139 |   +0.45 1137 |   +4.62 1173 |  Memphis
 273  Tate Sage                 =  +2.93      273  |   +1.29  587 |   +1.64  274 |  +17.46  270 |  Iowa
 274  Zymicah Wilkins           =  +2.92      207  |   +2.89   65 |   +0.03 1616 |  +20.61  162 |  NC State
 275  Derrion Reid              =  +2.92      350  |   +1.36  537 |   +1.56  326 |  +12.28  543 |  Oklahoma
 276  Ryder Frost               =  +2.92      198  |   +1.32  569 |   +1.60  301 |  +23.25   92 |  George Washington
 277  KJ Lewis                  =  +2.91      366  |   +1.14  659 |   +1.77  212 |  +17.80  250 |  Southern California
 278  Alex Samodurov            =  +2.91      140  |   +1.33  566 |   +1.58  312 |  +19.49  194 |  North Carolina
 279  Brooks Bahr               =  +2.91      195  |   +1.33  560 |   +1.58  314 |  +19.30  198 |  BYU
 280  Semaj Stampley            =  +2.91      270  |   +2.92   62 |   -0.01 1655 |  +11.89  571 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Eemeli Yalaho             =  +2.89      188  |   +2.68   94 |   +0.20 1418 |  +21.13  146 |  NC State
 282  Jarin Stevenson           =  +2.89      357  |   +1.61  400 |   +1.27  485 |   +8.03  861 |  North Carolina
 283  Nolan Adekunle            =  +2.87      296  |   +1.84  311 |   +1.03  638 |  +21.13  147 |  Virginia
 284  Kayden Mingo              =  +2.87      323  |   +1.78  328 |   +1.09  611 |  +13.60  461 |  Baylor
 285  Jayden Reid               =  +2.87      422  |   +1.46  483 |   +1.40  406 |   +4.72 1160 |  Memphis
 286  Mackenzie Mgbako          =  +2.87      363  |   +1.85  307 |   +1.01  656 |  +18.16  237 |  Texas A&M
 287  Nick Janowski             =  +2.86      437  |   +1.39  518 |   +1.47  369 |  +14.82  397 |  Davidson
 288  Na'jai Hines              =  +2.86      275  |   +2.27  180 |   +0.60  981 |  +15.63  360 |  UConn
 289  Jack Stanton              =  +2.86      269  |   +2.17  207 |   +0.70  891 |   +7.38  919 |  Princeton
 290  Tristan Reed              =  +2.86      254  |   +1.60  413 |   +1.27  488 |  +13.13  492 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Dylan Mingo               =  +2.86      263  |   +0.94  807 |   +1.92  163 |  +16.72  301 |  Baylor
 292  Ben Kopetzki              =  +2.86      374  |   +1.03  734 |   +1.83  191 |   +4.99 1133 |  App State
 293  Solomon Callaghan         =  +2.86      367  |   +1.73  343 |   +1.13  577 |  +21.07  152 |  Utah St.
 294  Jalen Stokes              =  +2.86      332  |   +1.63  393 |   +1.23  513 |  +10.77  645 |  UC Davis
 295  Jaylen Crocker-Johnson    =  +2.85      365  |   +2.53  126 |   +0.32 1277 |  +14.49  413 |  Minnesota
 296  Luke Ertel                =  +2.84      239  |   +2.21  196 |   +0.63  951 |  +11.46  599 |  Purdue
 297  Aidan Mahaney             =  +2.83      273  |   +1.65  379 |   +1.18  545 |  +14.98  391 |  UC Santa Barbara
 298  Eduardo Klafke            =  +2.83      401  |   +2.52  129 |   +0.31 1289 |  +12.29  542 |  Butler
 299  Boden Kapke               =  +2.82      260  |   +2.14  214 |   +0.68  907 |  +23.18   95 |  Nebraska
 300  Jasper Johnson            =  +2.82      160  |   +1.01  751 |   +1.81  201 |  +15.70  354 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jeremiah Anderson         =  +2.81      249  |   +1.48  478 |   +1.34  440 |   +5.02 1131 |  Merrimack
 302  Dra Gibbs-Lawhorn         =  +2.81      326  |   +1.15  656 |   +1.66  262 |  +17.03  285 |  Texas Tech
 303  Kyan Evans                =  +2.81      393  |   +1.91  282 |   +0.90  746 |  +13.91  445 |  Minnesota
 304  Elyjah Freeman            =  +2.79      325  |   +1.65  382 |   +1.15  567 |  +24.16   73 |  Texas
 305  Fred Payne                =  +2.79      349  |   +3.00   51 |   -0.21 1862 |   +9.91  720 |  Oregon
 306  Gustav Winther            =  +2.79      238  |   +1.76  335 |   +1.03  642 |   +7.13  941 |  Evansville
 307  Isaiah West               =  +2.78      278  |   +0.04 1645 |   +2.74   38 |   +8.47  826 |  Belmont
 308  Vangelis Zougris          =  +2.78      400  |   +2.95   56 |   -0.17 1814 |  +11.01  625 |  Saint Mary's (CA)
 309  Brian Carter Jr.          =  +2.78      320  |   +1.54  442 |   +1.24  499 |   +5.46 1099 |  William & Mary
 310  Acaden Lewis              =  +2.78      452  |   +1.79  325 |   +0.98  678 |  +22.42  117 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Warren Keel               =  +2.78      314  |   +2.40  152 |   +0.38 1207 |   +0.97 1505 |  Radford
 312  Ian Inman                 =  +2.77      288  |   +2.15  211 |   +0.62  964 |  +12.72  516 |  Colorado
 313  Jordan Butler             =  +2.77      189  |   +1.65  381 |   +1.12  583 |  +15.98  339 |  Furman
 314  Felix Kossaras            =  +2.77      300  |   +1.08  701 |   +1.69  254 |  +19.47  195 |  George Washington
 315  Xaivian Lee               =  +2.77      274  |   -0.06 1766 |   +2.83   32 |  +11.52  595 |  Gonzaga
 316  Denzel Aberdeen           =  +2.76      368  |   +2.60  105 |   +0.16 1465 |  +15.55  365 |  Florida
 317  Marcus Scurry             =  +2.76      252  |   +2.32  164 |   +0.44 1149 |   +9.26  773 |  SFA
 318  Christian Hammond         =  +2.76      320  |   +2.53  127 |   +0.23 1390 |  +16.42  314 |  NC State
 319  Roko Prkačin              =  +2.75      359  |   +2.51  131 |   +0.25 1373 |   +9.01  786 |  Penn St.
 320  Andrija Grbovic           =  +2.75      166  |   +0.99  772 |   +1.76  217 |  +21.42  136 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  ROBBIE.AVILA              =  +2.74      188  |   +1.93  276 |   +0.81  810 |  +17.91  245 |  TCU
 322  Antwone Woolfolk          =  +2.74      252  |   +0.81  908 |   +1.93  159 |  +12.35  536 |  Miami (OH)
 323  Barrington Hargress       =  +2.73      403  |   +1.90  291 |   +0.83  789 |   +9.47  756 |  Colorado
 324  Arminas Vilkas            =  +2.73      275  |   +1.84  312 |   +0.89  749 |   +6.88  954 |  UT Martin
 325  Luigi Suigo               =  +2.72      320  |   +0.66 1040 |   +2.06  128 |   +9.12  783 |  Villanova
 326  Omari Witherspoon         =  +2.72      323  |   +0.26 1425 |   +2.46   61 |  +18.44  223 |  George Washington
 327  London Jemison            =  +2.72      246  |   +3.05   45 |   -0.33 1987 |  +10.99  629 |  Alabama
 328  Elijah Fisher             =  +2.71      329  |   +1.46  485 |   +1.25  496 |  +12.19  551 |  Seton Hall
 329  Kyle Jorgensen            =  +2.71      385  |   +1.56  428 |   +1.15  566 |   +7.24  933 |  Colorado St.
 330  Jordan Ross               =  +2.71      330  |   +1.98  262 |   +0.73  872 |  +13.25  482 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Myles Colvin              =  +2.70      217  |   +1.06  713 |   +1.64  273 |  +19.04  205 |  Cincinnati
 332  Tahj Staveskie            =  +2.69      285  |   +0.66 1037 |   +2.03  137 |  +12.79  514 |  Akron
 333  Legend Smiley             =  +2.69      383  |   +2.94   59 |   -0.25 1902 |  +17.02  287 |  Oregon St.
 334  Ahmad Nowell              =  +2.69      241  |   +1.87  300 |   +0.82  802 |  +15.91  345 |  VCU
 335  Jahda Swann               =  +2.68      116  |   +1.13  670 |   +1.56  330 |  +22.07  122 |  UCF
 336  Jake Ensminger            =  +2.68      385  |   +0.73  979 |   +1.95  156 |   +8.89  799 |  Santa Clara
 337  Petar Majstorovic         =  +2.67      353  |   +1.72  351 |   +0.95  705 |  +10.18  691 |  Pepperdine
 338  Rueben Chinyelu           =  +2.67      318  |   +3.40   25 |   -0.73 2395 |  +16.92  292 |  Florida
 339  Malik Presley             =  +2.67      150  |   +1.18  643 |   +1.49  360 |  +23.22   93 |  George Mason
 340  T.O. Barrett              =  +2.66      179  |   +0.54 1135 |   +2.13  118 |  +28.73   25 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Kaden Gumbs               =  +2.66      245  |   +1.67  372 |   +0.99  676 |  +23.90   78 |  Texas St.
 342  Aaron Bradshaw            =  +2.66      228  |   +1.03  733 |   +1.63  278 |   +8.79  807 |  Tennessee St.
 343  Jordan Pope               =  +2.66      367  |   +2.08  227 |   +0.58 1001 |  +17.05  284 |  Texas A&M
 344  Jack Benter               =  +2.65      317  |   +1.86  304 |   +0.79  816 |  +12.40  532 |  Purdue
 345  Terry Copeland Jr.        =  +2.65      192  |   -0.02 1703 |   +2.67   48 |  +16.22  327 |  Seton Hall
 346  James Scott               =  +2.65      336  |   +1.90  288 |   +0.75  850 |  +13.71  454 |  Georgia
 347  Bangot Dak                =  +2.64      205  |   +1.63  391 |   +1.02  653 |  +28.13   30 |  Vanderbilt
 348  Kingston Tosi             =  +2.64      344  |   +1.53  445 |   +1.11  595 |  +21.10  150 |  Utah St.
 349  Cameron Williams          =  +2.64      137  |   +1.42  505 |   +1.22  520 |  +25.71   52 |  Duke
 350  Jean Aranguren            =  +2.64      331  |   +2.01  251 |   +0.63  955 |  +17.56  266 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Sharron Young             =  +2.63      359  |   +0.84  891 |   +1.79  206 |   +5.84 1059 |  Western Ky.
 352  Azavier Robinson          =  +2.62      216  |   +2.57  112 |   +0.05 1593 |  +25.28   58 |  UCLA
 353  Will Hornseth             =  +2.62      340  |   +2.35  158 |   +0.27 1344 |  +22.52  113 |  Utah St.
 354  Jaden Toombs              =  +2.62      352  |   +2.04  241 |   +0.58  997 |  +14.78  398 |  SMU
 355  Dimp Pernell              =  +2.61      322  |   +0.33 1346 |   +2.29   90 |  +21.34  138 |  Texas St.
 356  Xavion Staton             =  +2.61      332  |   +2.62  103 |   -0.01 1658 |  +18.84  211 |  Oregon St.
 357  Mading Kuany              =  +2.61      129  |   +0.98  779 |   +1.63  282 |  +21.94  125 |  Georgia
 358  Tyler Perkins             =  +2.61      426  |   +0.42 1253 |   +2.19  107 |   +8.07  856 |  Villanova
 359  Brad Longcor III          =  +2.60      340  |   +2.22  193 |   +0.38 1209 |   +9.91  721 |  Santa Clara
 360  Andrija Jelavic           =  +2.60      315  |   +1.60  412 |   +1.00  659 |  +10.06  706 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Keitenn Bristow           =  +2.60      147  |   +1.04  727 |   +1.56  324 |  +16.89  294 |  Alabama
 362  C.J. Cox                  =  +2.60      353  |   +3.06   44 |   -0.47 2134 |  +11.19  614 |  Purdue
 363  Daniel Jacobsen           =  +2.60      365  |   +2.49  137 |   +0.11 1528 |  +10.67  654 |  Purdue
 364  Tre Holloman              =  +2.60      359  |   +1.54  438 |   +1.06  624 |  +11.90  568 |  Grand Canyon
 365  Tariq Francis             =  +2.59      332  |   +1.79  327 |   +0.81  812 |  +13.07  497 |  Rutgers
 366  Christian Collins         =  +2.59      238  |   +1.00  760 |   +1.59  305 |  +18.22  233 |  Southern California
 367  Isaiah Denis              =  +2.59      119  |   +1.14  658 |   +1.44  391 |  +19.63  188 |  North Carolina
 368  Kristian Payne            =  +2.58      129  |   +1.01  748 |   +1.57  321 |  +14.59  408 |  CSU Bakersfield
 369  Derwin Hodge              =  +2.58      215  |   +0.65 1047 |   +1.92  160 |   +2.63 1347 |  South Carolina St.
 370  Logan Carey               =  +2.58      228  |   +1.05  722 |   +1.53  343 |  +15.09  385 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Darin Smith, Jr.          =  +2.57      223  |   +2.43  150 |   +0.15 1479 |  +16.57  309 |  Rutgers
 372  Fredrick King             =  +2.57      152  |   +2.08  226 |   +0.49 1089 |  +13.23  485 |  Creighton
 373  Thierry Darlan            =  +2.57      248  |   +3.17   39 |   -0.60 2277 |  +10.17  693 |  Santa Clara
 374  Josh Pascarelli           =  +2.57      427  |   +0.95  803 |   +1.62  287 |   +5.07 1128 |  Colorado St.
 375  Teagan Moore              =  +2.56      340  |   +1.32  570 |   +1.24  505 |   +6.79  962 |  Western Ky.
 376  Wes Enis                  =  +2.56      462  |   +2.00  256 |   +0.56 1018 |   +7.82  886 |  Creighton
 377  Christian Brown           =  +2.56      100  |   +1.16  648 |   +1.40  412 |  +33.23    6 |  Ole Miss
 378  Malique Ewin              =  +2.56      280  |   +2.23  190 |   +0.33 1274 |  +10.67  656 |  Oregon
 379  Hayden Jones              =  +2.55      197  |   +0.73  975 |   +1.82  194 |  +10.36  680 |  Wisconsin
 380  Matas Deniusas            =  +2.55      290  |   +1.31  579 |   +1.25  498 |  +15.40  372 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Gavin Ward                =  +2.55      298  |   +1.72  352 |   +0.83  791 |   +5.24 1117 |  William & Mary
 382  Rihards Vavers            =  +2.54      353  |   +1.66  375 |   +0.88  755 |   +5.52 1092 |  Memphis
 383  Caden Hinker              =  +2.54      314  |   +2.70   91 |   -0.16 1803 |   +9.39  761 |  Lamar University
 384  Josiah Moseley            =  +2.53      176  |   -0.60 2275 |   +3.14   17 |  +23.74   83 |  Texas Tech
 385  Christian Gurdak          =  +2.52      275  |   +2.16  210 |   +0.36 1228 |  +13.79  450 |  Rutgers
 386  Alex Lloyd                =  +2.52      162  |   +2.49  135 |   +0.03 1623 |  +24.69   65 |  Florida
 387  Mekhi Wallace             =  +2.51      134  |   +1.07  710 |   +1.45  388 |   +6.83  959 |  A&M-Corpus Christi
 388  Tru Washington            =  +2.51      407  |   +0.88  853 |   +1.62  284 |  +10.62  659 |  Xavier
 389  Mantas Juzenas            =  +2.50      492  |   +2.43  148 |   +0.08 1571 |   +9.66  744 |  Saint Mary's (CA)
 390  Dillan Shaw               =  +2.50      413  |   +1.62  397 |   +0.88  756 |  +13.07  495 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Keyshuan Tillery          =  +2.49      387  |   +1.85  309 |   +0.65  932 |   +9.77  733 |  Charlotte
 392  Nikola Dzepina            =  +2.49      356  |   +1.49  473 |   +1.00  663 |   +6.12 1033 |  Washington
 393  Josh Scovens              =  +2.49      455  |   +1.40  514 |   +1.09  607 |  +14.08  437 |  Davidson
 394  Miro Little               =  +2.49      252  |   +0.88  855 |   +1.61  292 |  +15.10  384 |  UC Santa Barbara
 395  Rubén Prey                =  +2.48      356  |   +0.78  932 |   +1.70  247 |  +15.85  348 |  St. John's (NY)
 396  Nolan Minessale           =  +2.48      230  |   +0.38 1295 |   +2.10  120 |  +20.31  171 |  Marquette
 397  Jahari Long               =  +2.48      343  |   +1.42  502 |   +1.05  627 |  +12.60  523 |  Wichita St.
 398  Magoon Gwath              =  +2.47      248  |   +0.62 1067 |   +1.85  189 |  +16.30  322 |  DePaul
 399  Marcus Spears Jr.         =  +2.46      288  |   +0.48 1188 |   +1.99  145 |  +23.13   98 |  Texas
 400  Amarri Monroe             =  +2.46      294  |   +2.08  224 |   +0.38 1212 |  +19.98  176 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Lateef Patrick Jr         =  +2.46      331  |   +3.08   43 |   -0.62 2294 |  +11.90  569 |  Fordham
 402  George Kimble III         =  +2.46      219  |   +1.11  681 |   +1.35  436 |  +16.14  333 |  Auburn
 403  Rowan Brumbaugh           =  +2.46      275  |   +0.82  902 |   +1.64  275 |  +13.46  474 |  SMU
 404  Chris Loofe               =  +2.45      288  |   +0.99  768 |   +1.46  377 |  +14.00  439 |  Tulsa
 405  Colin Porter              =  +2.45      138  |   +1.39  521 |   +1.06  623 |  +21.74  132 |  Marquette
 406  Jackson Fields            =  +2.44      309  |   +1.91  283 |   +0.53 1046 |   +9.94  718 |  Georgia Tech
 407  Alex Steen                =  +2.44      239  |   +2.28  174 |   +0.16 1467 |  +16.66  304 |  Florida St.
 408  Josiah Lake II            =  +2.44      429  |   +2.01  249 |   +0.42 1164 |  +16.15  332 |  Oregon St.
 409  Patton Pinkins            =  +2.43      322  |   +0.66 1045 |   +1.78  209 |  +20.61  163 |  Ole Miss
 410  Jaden Henley              =  +2.43      378  |   +0.40 1280 |   +2.04  134 |  +12.86  511 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Dominick Stewart          =  +2.43      395  |   +1.64  385 |   +0.79  821 |   +8.76  808 |  Richmond
 412  Blake Buchanan            =  +2.43      286  |   -0.41 2118 |   +2.84   31 |  +21.09  151 |  Iowa St.
 413  Brock Harding             =  +2.42      435  |   +2.04  238 |   +0.38 1208 |  +13.94  443 |  TCU
 414  Torey Alston              =  +2.42      281  |   +2.94   58 |   -0.52 2190 |  +13.16  487 |  VCU
 415  Parker Gerrits            =  +2.42      302  |   +0.72  982 |   +1.70  248 |  +14.23  428 |  Wyoming
 416  Divine Ugochukwu          =  +2.41      274  |   +0.81  907 |   +1.60  299 |  +21.47  134 |  LSU
 417  Davion Thompson           =  +2.41      373  |   +1.94  270 |   +0.47 1113 |  +13.81  448 |  Arkansas
 418  Matthew Willenborg        =  +2.41      284  |   +1.58  417 |   +0.83  793 |   +8.33  830 |  Cal St. Fullerton
 419  Kolby King                =  +2.41      225  |   +1.56  429 |   +0.85  780 |  +15.92  344 |  Auburn
 420  Sam Hughes                =  +2.40      351  |   +1.13  674 |   +1.28  480 |   +7.35  921 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Anthony Felesi            =  +2.40      348  |   +0.25 1431 |   +2.15  111 |  +15.94  343 |  Oklahoma St.
 422  Jacob Bannarbie           =  +2.40      284  |   +0.86  869 |   +1.54  337 |   +8.88  800 |  Providence
 423  Elzie Harrington          =  +2.40      350  |   +1.10  688 |   +1.30  468 |  +13.03  501 |  San Diego St.
 424  Paul McNeil, Jr.          =  +2.40      452  |   +1.56  430 |   +0.84  787 |  +13.65  457 |  NC State
 425  Antwane Daniels           =  +2.40      162  |   +0.26 1420 |   +2.14  116 |  +13.03  500 |  Kennesaw St.
 426  Robert Miller III         =  +2.39      198  |   +1.27  599 |   +1.13  579 |  +22.82  107 |  Miami (FL)
 427  Luca Vincini              =  +2.39      151  |   +1.19  637 |   +1.20  532 |  +19.74  182 |  San Diego St.
 428  Evan Ipsaro               =  +2.39      295  |   +1.37  529 |   +1.02  649 |  +10.44  674 |  Miami (OH)
 429  Justin Begg               =  +2.39      293  |   +1.44  496 |   +0.95  706 |   +1.99 1409 |  Sam Houston
 430  Bubz Alvarez              =  +2.38      261  |   +1.61  405 |   +0.78  831 |  +10.90  635 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Donovan Atwell            =  +2.38      267  |   +0.06 1629 |   +2.33   83 |  +14.38  420 |  Texas Tech
 432  Austin Herro              =  +2.38      272  |   +1.97  264 |   +0.40 1182 |   +7.57  905 |  St. Thomas (MN)
 433  Ousmane Ndiaye            =  +2.38      189  |   +2.07  230 |   +0.30 1303 |  +14.27  426 |  Kentucky
 434  Jalen Haynes              =  +2.37      395  |   +1.91  284 |   +0.46 1119 |   +8.13  848 |  Southern Ill.
 435  ZZ Clark                  =  +2.36      253  |   +1.45  491 |   +0.92  731 |   +6.17 1024 |  William & Mary
 436  Caleb Williams            =  +2.36      210  |   +1.80  323 |   +0.57 1010 |  +15.10  383 |  Auburn
 437  Kamrin Oriol              =  +2.36      187  |   +2.27  179 |   +0.09 1557 |  +15.25  377 |  Akron
 438  Kalek House               =  +2.36      243  |   +1.21  625 |   +1.14  570 |  +12.18  553 |  Xavier
 439  Jeremiah Wilkinson        =  +2.35      246  |   +0.59 1090 |   +1.76  218 |  +19.10  204 |  Arkansas
 440  Cord Stansberry           =  +2.35      159  |   +1.75  338 |   +0.60  972 |  +13.10  493 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Promis N'Landu            =  +2.35      239  |   +1.81  317 |   +0.54 1042 |  +19.64  187 |  George Washington
 442  Malachi Moreno            =  +2.34      342  |   +2.76   85 |   -0.42 2092 |  +10.55  668 |  Kentucky
 443  Dylan Grant               =  +2.34      236  |   +0.55 1126 |   +1.79  208 |  +13.80  449 |  Charlotte
 444  Trey Parker               =  +2.34      279  |   +0.31 1357 |   +2.02  138 |  +12.31  541 |  Seton Hall
 445  Tylik Weeks               =  +2.33      376  |   +1.11  679 |   +1.22  518 |   +4.13 1223 |  Memphis
 446  Trey McKenney             =  +2.33      440  |   +2.51  132 |   -0.17 1820 |   +8.59  819 |  Michigan
 447  Chase Thompson            =  +2.33      369  |   -0.09 1795 |   +2.42   67 |   +5.66 1078 |  Clemson
 448  Bobby Durkin              =  +2.33      294  |   +1.70  362 |   +0.63  950 |  +14.64  405 |  Minnesota
 449  Pietro Iannuzzi           =  +2.32      111  |   +0.49 1170 |   +1.82  196 |  +13.63  459 |  CSU Bakersfield
 450  Hudson Greer              =  +2.31      261  |   -0.04 1728 |   +2.35   79 |   +9.81  731 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Kanon Catchings           =  +2.31      363  |   +1.09  694 |   +1.23  517 |  +12.01  561 |  Georgia
 452  Nate Pickens              =  +2.31      223  |   +1.12  677 |   +1.19  537 |  +17.67  263 |  BYU
 453  Isaiah Sy                 =  +2.31      241  |   +0.44 1229 |   +1.87  178 |  +14.83  396 |  San Diego St.
 454  Trent Lincoln             =  +2.31      172  |   +0.71  985 |   +1.60  296 |  +22.33  118 |  TCU
 455  Ofri Naveh                =  +2.31      300  |   +1.52  456 |   +0.79  823 |   +4.23 1210 |  Middle Tenn.
 456  Jonah Butler              =  +2.30      176  |   +1.53  449 |   +0.78  832 |  +14.55  410 |  Stony Brook
 457  Franck Kepnang            =  +2.30      121  |   +0.08 1604 |   +2.22  102 |  +18.90  208 |  Kentucky
 458  Tyler Johnson             =  +2.30      286  |   +0.74  964 |   +1.56  329 |  +14.84  394 |  Virginia Tech
 459  Jan Vide                  =  +2.30      117  |   +0.53 1138 |   +1.77  215 |  +25.19   59 |  Virginia
 460  Bruce Branch III          =  +2.30      401  |   -0.61 2281 |   +2.91   27 |  +15.70  353 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jax Kerr                  =  +2.29      210  |   +2.30  168 |   -0.01 1656 |  +19.61  190 |  Saint Louis
 462  Jaylen Benard             =  +2.29      414  |   +2.16  208 |   +0.13 1502 |   +2.80 1330 |  Longwood
 463  Kevin Patton Jr.          =  +2.29      285  |   +1.87  302 |   +0.43 1160 |   -2.85 1854 |  Bethune-Cookman
 464  Jordan Burks              =  +2.29      268  |   +2.28  176 |   +0.01 1640 |  +15.52  368 |  Oklahoma St.
 465  Jaylen Lawal              =  +2.29      323  |   +0.30 1374 |   +1.98  147 |  +12.00  564 |  Tulsa
 466  Dillon Battie             =  +2.28      317  |   +2.31  167 |   -0.02 1673 |  +11.80  577 |  Wichita St.
 467  Lefteris Liotopoulos      =  +2.28      202  |   +0.91  829 |   +1.37  423 |  +17.99  242 |  St. John's (NY)
 468  Jacobe Coleman            =  +2.27      336  |   +0.42 1257 |   +1.86  187 |   +1.13 1480 |  Sam Houston
 469  John Carter               =  +2.27      263  |   +0.18 1497 |   +2.09  124 |  +15.99  338 |  Davidson
 470  Juslin Bodo Bodo          =  +2.27      165  |   +1.54  440 |   +0.73  868 |  +19.58  191 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Riley Kugel               =  +2.27      352  |   +1.98  261 |   +0.29 1316 |   +8.07  854 |  UCF
 472  Corey Stephenson          =  +2.27      340  |   +0.91  828 |   +1.35  431 |  +19.11  203 |  Ole Miss
 473  Jahari Williamson         =  +2.27      358  |   +0.69 1001 |   +1.57  318 |   +9.01  785 |  Pepperdine
 474  Rakim Chaney              =  +2.26      375  |   +0.66 1043 |   +1.61  294 |   +7.23  935 |  Valparaiso
 475  Luke Moore                =  +2.26      300  |   +1.08  698 |   +1.18  546 |   +0.73 1533 |  Central Ark.
 476  Cavin Holden              =  +2.26      290  |   +2.08  223 |   +0.17 1456 |   +3.67 1258 |  Montana St.
 477  Cooper Campbell           =  +2.25      338  |   +1.89  294 |   +0.37 1221 |  +10.05  707 |  Liberty
 478  Khadim Mboup              =  +2.25      251  |   +0.66 1035 |   +1.59  304 |  +16.35  318 |  BYU
 479  Garrett Sundra            =  +2.25      321  |   +1.20  633 |   +1.06  626 |  +11.14  618 |  James Madison
 480  Gabriel Pozzato           =  +2.25      232  |   +1.06  712 |   +1.19  540 |  +15.59  362 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Alvaro Folgueiras         =  +2.25      333  |   +1.76  334 |   +0.49 1094 |   +9.60  746 |  Louisville
 482  Tahaad Pettiford          =  +2.25      275  |   +2.01  252 |   +0.24 1385 |  +14.38  422 |  Auburn
 483  B.J. Edwards              =  +2.25      361  |   +1.33  558 |   +0.91  732 |   +9.86  725 |  Oklahoma
 484  BJ Plummer                =  +2.23      262  |   +0.31 1364 |   +1.92  162 |   +2.13 1391 |  North Florida
 485  Noah Barnett              =  +2.23      325  |   +2.59  107 |   -0.36 2021 |   +4.03 1234 |  Vermont
 486  Patrick Wessler           =  +2.22      342  |   +1.70  361 |   +0.53 1053 |  +11.10  621 |  UNCW
 487  Jacob Patrick             =  +2.22      104  |   +1.25  607 |   +0.97  692 |  +23.15   97 |  SMU
 488  Shon Abaev                =  +2.22      191  |   +1.06  716 |   +1.16  555 |  +21.82  130 |  Florida St.
 489  Jerrell Colbert           =  +2.22      168  |   +0.71  986 |   +1.51  352 |  +14.67  403 |  McNeese
 490  Ty Owens                  =  +2.22      316  |   +1.47  480 |   +0.75  858 |   +9.69  741 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Cade Phillips             =  +2.22      169  |   +1.01  749 |   +1.20  529 |  +28.94   23 |  Texas A&M
 492  Braden East               =  +2.22      151  |   +0.89  849 |   +1.33  447 |  +22.78  109 |  Houston
 493  Martin Carrere            =  +2.22      119  |   +1.26  601 |   +0.95  707 |  +28.14   29 |  Virginia
 494  Louie Semona              =  +2.21      165  |   +1.46  487 |   +0.75  846 |  +12.18  552 |  Illinois St.
 495  Qayden Samuels            =  +2.21      284  |   +1.99  260 |   +0.22 1401 |   +5.62 1080 |  Alabama
 496  Joe Sterling              =  +2.20      173  |   +1.60  408 |   +0.60  978 |  +26.37   45 |  Texas
 497  Caleb Williams            =  +2.20      268  |   +1.44  492 |   +0.75  847 |  +14.50  412 |  Georgetown
 498  Jared Turner              =  +2.20      317  |   +1.96  267 |   +0.24 1386 |   +7.92  873 |  Old Dominion
 499  Parker Robinson           =  +2.19      157  |   +1.77  331 |   +0.42 1163 |  +22.30  119 |  Oklahoma St.
 500  Cam Hutson                =  +2.18      218  |   +1.47  481 |   +0.72  879 |  +18.59  218 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Amani Hansberry           =  +2.18      360  |   +1.73  345 |   +0.45 1130 |  +14.97  392 |  Virginia Tech
 502  Tanner Toolson            =  +2.18      341  |   +2.44  145 |   -0.26 1909 |  +15.31  375 |  TCU
 503  Kenny Noland              =  +2.17      161  |   +0.41 1267 |   +1.77  216 |  +15.16  381 |  Michigan
 504  Ethan Roberts             =  +2.16      334  |   +0.93  817 |   +1.23  508 |  +14.45  418 |  Notre Dame
 505  Gicarri Harris            =  +2.16      281  |   +2.86   71 |   -0.69 2369 |  +11.22  609 |  Purdue
 506  Braydon Hawthorne         =  +2.16      188  |   +0.99  767 |   +1.17  552 |  +14.72  399 |  Kentucky
 507  Owen Foxwell              =  +2.16      365  |   +0.45 1226 |   +1.71  241 |   +7.56  906 |  Wisconsin
 508  Joshua Dent               =  +2.15      485  |   +2.21  197 |   -0.05 1704 |   +9.18  780 |  Saint Mary's (CA)
 509  Efe Demirel               =  +2.15      317  |   +1.09  696 |   +1.07  621 |  +12.32  540 |  Grand Canyon
 510  RJ Johnson                =  +2.15      327  |   +0.66 1034 |   +1.48  367 |  +10.14  697 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Terrence Hill Jr.         =  +2.14      325  |   -0.13 1844 |   +2.27   92 |  +11.58  592 |  Tennessee
 512  Chris Howell              =  +2.14      236  |   +1.87  298 |   +0.27 1343 |  +11.54  593 |  New Mexico
 513  Chris Tadjo               =  +2.13      233  |   +0.89  844 |   +1.24  507 |  +12.00  563 |  Santa Clara
 514  Filip Petkovski           =  +2.13      314  |   +1.31  572 |   +0.82  808 |   +4.96 1138 |  UT Martin
 515  Mason Klabo               =  +2.12      307  |   +2.71   87 |   -0.59 2262 |   +6.75  964 |  Illinois St.
 516  Braeden Shrewsberry       =  +2.12      401  |   +2.43  147 |   -0.32 1970 |  +11.90  570 |  Notre Dame
 517  Drayton Jones             =  +2.12      315  |   +1.55  434 |   +0.57 1009 |  +12.05  559 |  Butler
 518  Conrad Martinez           =  +2.11      221  |   +0.93  820 |   +1.19  541 |  +16.90  293 |  High Point
 519  Kalu Anya                 =  +2.11      168  |   +0.48 1181 |   +1.63  277 |  +21.01  153 |  Virginia
 520  Jahnathan Lamothe         =  +2.11      262  |   +0.24 1442 |   +1.87  180 |  +10.86  638 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  KJ LaMonte                =  +2.09      331  |   +1.09  692 |   +1.00  661 |   -1.41 1711 |  Mercer
 522  Anthony Ponga             =  +2.09      281  |   +1.58  420 |   +0.51 1066 |   +6.85  958 |  Cal St. Fullerton
 523  Samis Calderon            =  +2.09      298  |   +0.10 1581 |   +1.99  146 |  +11.81  576 |  Butler
 524  Baraka Okojie             =  +2.09      337  |   -0.05 1742 |   +2.13  117 |  +14.38  421 |  George Mason
 525  Sebastian Rancik          =  +2.09      456  |   +2.00  257 |   +0.09 1558 |  +11.60  590 |  Florida St.
 526  Colben Landrew            =  +2.08      358  |   +0.89  845 |   +1.19  539 |  +11.43  600 |  UConn
 527  Gavin Placide             =  +2.08      422  |   +1.11  682 |   +0.97  693 |  +13.90  446 |  Wake Forest
 528  Justin Pippen             =  +2.07      344  |   +2.22  194 |   -0.15 1792 |   +7.03  946 |  Ohio St.
 529  DeMarcus Surratt          =  +2.07      246  |   +1.90  287 |   +0.17 1458 |   +1.22 1471 |  Bellarmine
 530  Trent Perry               =  +2.07      309  |   +0.35 1331 |   +1.72  233 |  +19.62  189 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Goc Malual                =  +2.07      124  |   -1.23 2774 |   +3.30   12 |  +17.75  253 |  Colorado
 532  Karim Rtail               =  +2.07      210  |   +3.16   40 |   -1.09 2703 |   +5.48 1095 |  Campbell
 533  Emmanuel Manyuon          =  +2.07      338  |   -0.21 1931 |   +2.28   91 |   +8.39  829 |  Marshall
 534  Max Vanlaningham          =  +2.06      113  |   +0.45 1224 |   +1.61  290 |   +5.31 1110 |  Long Beach St.
 535  Jordan Watford            =  +2.05      456  |   +2.50  133 |   -0.45 2120 |   +1.02 1497 |  Queens (NC)
 536  Isaia Howard              =  +2.05      307  |   +1.49  475 |   +0.56 1014 |  +13.31  480 |  Iowa
 537  Zoom Diallo               =  +2.05      344  |   +0.78  935 |   +1.27  486 |  +10.56  665 |  Kentucky
 538  Enel St. Bernard          =  +2.04      289  |   +0.99  774 |   +1.05  629 |   +1.46 1455 |  Sam Houston
 539  Jaxon Johnson             =  +2.04      202  |   +0.84  889 |   +1.20  533 |   +9.20  777 |  Utah
 540  Bryson Tiller             =  +2.04      377  |   +1.19  635 |   +0.84  784 |  +11.68  584 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Timothy Bollin            =  +2.03      291  |   +0.26 1416 |   +1.77  211 |   +4.56 1185 |  Brown
 542  Edwin Suarez Jr.          =  +2.03      150  |   +2.06  232 |   -0.03 1681 |   +8.13  849 |  Temple
 543  Naithan George            =  +2.03      458  |   +0.68 1021 |   +1.36  428 |  +14.53  411 |  Pittsburgh
 544  Aden Holloway             =  +2.03      352  |   +1.69  363 |   +0.34 1258 |   +2.85 1324 |  Alabama
 545  Zach Halligan             =  +2.03      193  |   +0.57 1107 |   +1.45  381 |  +13.49  469 |  Akron
 546  Tristan Vukotic           =  +2.02      122  |   +1.68  365 |   +0.34 1261 |  +13.51  467 |  Rice
 547  Jakub Nečas               =  +2.02      304  |   +0.83  895 |   +1.19  535 |  +15.58  363 |  South Carolina
 548  Mason Bendinger           =  +2.01      200  |   +1.63  390 |   +0.38 1205 |   +9.00  787 |  Western Mich.
 549  Tajh Ariza                =  +2.01      211  |   +0.46 1208 |   +1.55  332 |   +9.39  762 |  Oregon
 550  Aleksas Bieliauskas       =  +2.00      306  |   +0.71  989 |   +1.30  469 |  +12.97  503 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Reed Bailey               =  +2.00      148  |   +0.93  823 |   +1.08  617 |  +19.23  199 |  St. John's (NY)
 552  Noah Taitz                =  +2.00      153  |   +0.86  871 |   +1.14  571 |   +3.14 1300 |  Lindenwood
 553  Alex Zakheim              =  +2.00      181  |   +0.91  838 |   +1.09  608 |  +11.70  582 |  Boston U.
 554  Imanuel Zorgvol           =  +1.99      201  |   +0.68 1020 |   +1.32  455 |   +1.43 1458 |  Hofstra
 555  Deron Rippey Jr.          =  +1.99      146  |   +0.26 1419 |   +1.73  228 |  +20.47  167 |  Duke
 556  Carmelo Pacheco           =  +1.99      268  |   +2.85   75 |   -0.86 2527 |   +7.89  879 |  UCF
 557  CJ Worsham                =  +1.99      205  |   +1.44  495 |   +0.55 1027 |   +3.27 1290 |  A&M-Corpus Christi
 558  Gavin Sykes               =  +1.99      298  |   +0.37 1311 |   +1.62  288 |  +13.97  441 |  TCU
 559  JRob Croy                 =  +1.99      225  |   +1.94  274 |   +0.05 1600 |  +17.89  246 |  Arizona St.
 560  Max Weisbrod              =  +1.98      399  |   +3.63   17 |   -1.65 3031 |   +3.57 1262 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Drew Fielder              =  +1.98      289  |   +2.13  216 |   -0.15 1793 |   +5.22 1120 |  Alabama
 562  Jamarion Batemon          =  +1.98      283  |   +1.56  426 |   +0.42 1173 |  +18.52  219 |  Iowa St.
 563  Rob Lee Jr.               =  +1.98      258  |   +1.64  384 |   +0.34 1262 |   +6.03 1041 |  Western Mich.
 564  Pop Isaacs                =  +1.97      354  |   +1.01  759 |   +0.97  694 |  +10.01  709 |  Oklahoma
 565  CJ Shaw                   =  +1.97      278  |   +0.60 1082 |   +1.38  420 |  +13.51  468 |  UC Santa Barbara
 566  Davante Hackett           =  +1.97      223  |   +1.58  421 |   +0.39 1197 |  +10.93  632 |  Tennessee Tech
 567  Kamai Samuels             =  +1.96      287  |   +2.56  116 |   -0.60 2272 |   +9.46  757 |  Tennessee Tech
 568  Elijah Mahi               =  +1.95      309  |   +1.50  468 |   +0.46 1127 |   +8.19  842 |  Santa Clara
 569  Ilija Milijasevic         =  +1.95      313  |   +1.33  565 |   +0.62  960 |  +11.12  620 |  Wright St.
 570  Niccolo Moretti           =  +1.95      292  |   +1.68  366 |   +0.27 1348 |  +10.58  664 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Roor Akhuar               =  +1.95      219  |   +0.76  954 |   +1.19  536 |  +13.38  479 |  Fordham
 572  Kendyl Sanders            =  +1.95      127  |   +1.32  568 |   +0.63  954 |  +18.19  236 |  Mississippi St.
 573  Micah Robinson            =  +1.94      429  |   +2.10  221 |   -0.16 1806 |  +13.07  494 |  TCU
 574  Josiah Sanders            =  +1.94      117  |   +1.31  578 |   +0.63  948 |   +2.75 1336 |  Montana
 575  Roman Domon               =  +1.94      438  |   +1.41  509 |   +0.53 1054 |  +17.68  260 |  Murray St.
 576  Jason Clarke Jr.          =  +1.93      213  |   +0.95  800 |   +0.98  679 |   +5.66 1077 |  IU Indy
 577  Kaspar Sepp               =  +1.93      249  |   +1.07  708 |   +0.86  770 |   +7.34  924 |  Cornell
 578  Josh Gatete               =  +1.93      244  |   +1.46  488 |   +0.47 1109 |   +9.13  782 |  Air Force
 579  Adrian Wooley             =  +1.93      393  |   +1.64  383 |   +0.29 1322 |   +7.79  887 |  Louisville
 580  Bryce Slay                =  +1.93      388  |   +1.27  598 |   +0.66  923 |   +7.51  910 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Paulius Murauskas         =  +1.93      426  |   +1.23  615 |   +0.70  897 |  +12.49  529 |  Arizona St.
 582  Jalen Haralson            =  +1.93      219  |   +1.90  289 |   +0.03 1627 |  +12.21  548 |  Tennessee
 583  Kaiden Bailey             =  +1.92      185  |   +0.77  943 |   +1.15  564 |  +12.38  535 |  Georgia Tech
 584  Alex Dickeson             =  +1.92      362  |   +1.52  455 |   +0.40 1184 |   +9.36  763 |  Colorado
 585  Khaden Bennett            =  +1.92      347  |   +1.66  377 |   +0.26 1356 |  +12.10  557 |  Wyoming
 586  Zvonimir Ivisic           =  +1.92      145  |   +0.43 1241 |   +1.48  368 |  +23.97   77 |  Illinois
 587  Shaun Arnold              =  +1.92      261  |   +0.82  901 |   +1.10  602 |  +10.70  652 |  Tennessee Tech
 588  Kai Shinholster           =  +1.91      194  |   +0.42 1251 |   +1.49  362 |  +13.64  458 |  Minnesota
 589  Bubu Benjamin             =  +1.91      320  |   +0.57 1109 |   +1.33  444 |   +7.24  930 |  Old Dominion
 590  Braden Frager             =  +1.91      382  |   +1.62  395 |   +0.28 1330 |  +18.87  209 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Brogan Madson             =  +1.90      243  |   +1.03  730 |   +0.87  762 |   +7.58  904 |  St. Thomas (MN)
 592  Aginaldo Neto             =  +1.90      407  |   +1.29  588 |   +0.61  967 |   +9.93  719 |  Boise St.
 593  Sekou Konneh              =  +1.90      236  |   +1.92  279 |   -0.02 1672 |  +10.41  677 |  San Diego
 594  Myles Rigsby              =  +1.89      336  |   -0.10 1802 |   +1.99  144 |  +11.42  601 |  Tulsa
 595  Ayden Evans               =  +1.89      265  |   +0.24 1445 |   +1.65  270 |   +0.15 1586 |  Maine
 596  Cole Franklin             =  +1.89      252  |   +0.86  873 |   +1.03  640 |   +6.53  983 |  North Texas
 597  Derin Saran               =  +1.89      413  |   +2.57  110 |   -0.69 2366 |   +7.87  881 |  Richmond
 598  Jacob Lanier              =  +1.88      101  |   +0.99  773 |   +0.89  747 |  +27.42   34 |  Nebraska
 599  Joah Chappelle            =  +1.87      259  |   +0.47 1195 |   +1.40  405 |   +6.20 1022 |  Tulane
 600  Amari Evans               =  +1.87      224  |   +1.80  324 |   +0.08 1566 |  +25.51   56 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Trent Mosquera            =  +1.87      358  |   +1.05  719 |   +0.82  799 |   +8.65  815 |  Tennessee Tech
 602  Malik Reneau              =  +1.87      242  |   +1.38  524 |   +0.49 1091 |  +20.95  156 |  Miami (FL)
 603  Jakai Newton              =  +1.87      364  |   +0.20 1485 |   +1.67  258 |   +2.62 1348 |  UMass Lowell
 604  Tristian Ford             =  +1.87      355  |   +2.98   53 |   -1.11 2713 |   +7.24  931 |  Dayton
 605  Koren Johnson             =  +1.87      189  |   -0.01 1694 |   +1.88  175 |   +6.30 1014 |  Portland St.
 606  Kory Mincy                =  +1.87      369  |   +0.55 1130 |   +1.32  451 |  +12.84  512 |  South Carolina
 607  Evan Chatman              =  +1.86      201  |   -0.44 2139 |   +2.30   88 |  +15.15  382 |  Baylor
 608  Jaden Brown               =  +1.86      135  |   +0.20 1474 |   +1.66  267 |  +12.70  519 |  Fairfield
 609  Amarion Dickerson         =  +1.86      272  |   +1.75  337 |   +0.11 1533 |  +10.84  641 |  Grand Canyon
 610  Martin Kheil              =  +1.85      187  |   +0.13 1556 |   +1.72  234 |   +8.11  851 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Mike Nwoko                =  +1.85      307  |   +0.02 1657 |   +1.83  193 |  +11.60  589 |  Xavier
 612  Tavari Johnson            =  +1.84      370  |   +2.20  199 |   -0.36 2022 |   +4.17 1220 |  Col. of Charleston
 613  Jacolb Fredson-Cole       =  +1.84      403  |   +1.97  265 |   -0.12 1775 |   +3.55 1267 |  Georgia St.
 614  Kash Polk                 =  +1.84      198  |   +1.18  642 |   +0.66  922 |   +4.19 1216 |  Jacksonville St.
 615  Cooper Bowser             =  +1.84      322  |   +0.09 1586 |   +1.75  224 |  +14.44  419 |  Arkansas
 616  Sader Servilus            =  +1.84      176  |   -0.03 1715 |   +1.87  181 |  +11.14  616 |  Valparaiso
 617  Darrion Williams          =  +1.84      275  |   +0.81  910 |   +1.03  644 |  +13.38  478 |  Texas Tech
 618  Fawaz "Tacko" Ifaola      =  +1.84      220  |   +1.83  314 |   +0.00 1646 |   +4.37 1196 |  Fla. Atlantic
 619  Michael Phillips II       =  +1.83      144  |   +0.74  970 |   +1.10  603 |  +23.64   87 |  Marquette
 620  Xabi Lopez                =  +1.83      123  |   +1.63  388 |   +0.20 1422 |   +8.58  821 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Kajus Kublickas           =  +1.83      295  |   +0.57 1111 |   +1.26  492 |   +2.74 1337 |  South Dakota
 622  Justin Kirby              =  +1.83      279  |   +0.59 1092 |   +1.24  501 |   +9.56  750 |  Miami (OH)
 623  Marcus Johnson            =  +1.83      316  |   +1.68  369 |   +0.15 1477 |  +12.01  562 |  South Carolina
 624  Nordin Kapic              =  +1.83      342  |   +1.72  349 |   +0.10 1539 |   +1.19 1474 |  Campbell
 625  Denton Forsythe           =  +1.83      170  |   +0.55 1127 |   +1.28  481 |  +16.28  325 |  Tulsa
 626  Jordan Smith Jr           =  +1.83      340  |   +1.93  277 |   -0.10 1754 |  +10.23  687 |  Arkansas
 627  Courterius Scott          =  +1.82      163  |   -0.90 2531 |   +2.72   41 |   +8.95  792 |  SFA
 628  Efeosa Oliogu-Elabor      =  +1.82      268  |   +0.82  899 |   +0.99  673 |  +15.06  386 |  George Mason
 629  Jake Fiegen               =  +1.81      422  |   -0.00 1684 |   +1.81  199 |   +7.68  898 |  Villanova
 630  Aaron McBride             =  +1.81      303  |   +0.39 1287 |   +1.42  398 |   +5.22 1119 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Matt Able                 =  +1.80      369  |   +2.28  175 |   -0.48 2143 |   +6.11 1035 |  North Carolina
 632  Rikus Schulte             =  +1.80      197  |   +0.61 1076 |   +1.20  534 |  +13.69  456 |  Fordham
 633  Sayerr Senghore           =  +1.80      112  |   +1.27  600 |   +0.53 1045 |   +7.99  867 |  Binghamton
 634  Maper Maker               =  +1.79      117  |   +2.21  198 |   -0.41 2086 |  +20.40  169 |  Arkansas
 635  Trey Pearson              =  +1.79      171  |   +0.58 1096 |   +1.21  525 |  +19.22  200 |  High Point
 636  Aziz Olajuwon             =  +1.79      325  |   +1.40  513 |   +0.39 1192 |  +10.00  710 |  Stanford
 637  Gallagher Placide         =  +1.79      303  |   +0.97  781 |   +0.82  803 |  +15.78  351 |  Wake Forest
 638  Joey Chammaa              =  +1.79      396  |   +1.00  764 |   +0.79  818 |   +6.72  967 |  San Jose St.
 639  Jakub Szumert             =  +1.79      293  |   +0.16 1530 |   +1.63  280 |  +15.30  376 |  SMU
 640  Andrew Meadow             =  +1.79      288  |   +1.90  290 |   -0.11 1765 |   +7.60  902 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  TJ Drain                  =  +1.77      167  |   +1.93  278 |   -0.15 1797 |  +14.11  436 |  Liberty
 642  Zaide Lowery              =  +1.77      248  |   -0.04 1736 |   +1.81  198 |   +7.90  878 |  Dayton
 643  Jonah Hinton              =  +1.77      301  |   +1.58  419 |   +0.19 1440 |  +13.92  444 |  Rhode Island
 644  Justin Román              =  +1.77      227  |   +0.46 1213 |   +1.31  461 |   +7.56  907 |  FIU
 645  Acen Jimenez              =  +1.76      173  |   +1.11  683 |   +0.66  924 |   +8.65  817 |  Dartmouth
 646  Alex Couto                =  +1.76      150  |   +1.35  546 |   +0.41 1178 |   +5.15 1124 |  Oral Roberts
 647  Rashad King               =  +1.76      484  |   +0.95  799 |   +0.81  809 |   -0.75 1659 |  Northeastern
 648  Andrew Phillips           =  +1.76      205  |   +1.73  344 |   +0.03 1625 |  +19.12  202 |  George Washington
 649  Trey Green                =  +1.76      384  |   +2.12  217 |   -0.36 2030 |  +12.16  554 |  Saint Louis
 650  Austin Maurer             =  +1.75      252  |   -0.68 2350 |   +2.43   66 |   +9.18  778 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Braden Pierce             =  +1.75      259  |   +0.45 1222 |   +1.31  465 |   +6.10 1036 |  Col. of Charleston
 652  Spencer Mahoney           =  +1.75      141  |   +0.85  878 |   +0.90  742 |   +3.99 1235 |  Denver
 653  Caleb Sanders             =  +1.75      352  |   +2.87   68 |   -1.12 2729 |   +6.13 1031 |  Tennessee Tech
 654  Austin Parks              =  +1.75      271  |   +0.65 1046 |   +1.09  605 |   +4.60 1175 |  Toledo
 655  Davis Fogle               =  +1.74      371  |   +0.74  962 |   +1.00  664 |   +6.62  973 |  Gonzaga
 656  Owen Freeman              =  +1.74      177  |   +2.15  213 |   -0.41 2078 |  +14.49  414 |  Auburn
 657  Marcus Millender          =  +1.74      364  |   +1.16  649 |   +0.58 1000 |  +12.11  556 |  Georgia
 658  Money Williams            =  +1.74      336  |   +1.14  663 |   +0.60  974 |  +11.88  572 |  Boston College
 659  Keelan Steele             =  +1.74      147  |   +0.95  801 |   +0.79  824 |   +5.54 1090 |  Mercer
 660  Jojo McIver               =  +1.73      304  |   +0.73  974 |   +1.00  662 |   +5.47 1098 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Mark Mitchell             =  +1.73      242  |   +1.56  427 |   +0.17 1459 |  +16.31  321 |  Missouri
 662  Jason Crowe Jr            =  +1.73      432  |   +0.94  808 |   +0.79  822 |  +11.00  627 |  Missouri
 663  Fedor Zugic               =  +1.72      262  |   +0.10 1583 |   +1.62  289 |   +9.45  758 |  Santa Clara
 664  Ben Waller                =  +1.72      189  |   +1.96  266 |   -0.25 1895 |   +4.33 1200 |  UC Riverside
 665  Harry Bates               =  +1.72      235  |   +0.57 1112 |   +1.15  568 |   +1.05 1494 |  Denver
 666  Tyrell Ward               =  +1.72      128  |   +1.28  591 |   +0.44 1143 |  +17.76  252 |  VCU
 667  Izzy Miles                =  +1.71      183  |   +1.13  665 |   +0.58  996 |   +3.61 1261 |  Northwestern St.
 668  Xavier Edmonds            =  +1.71      320  |   +1.36  542 |   +0.35 1243 |  +14.48  415 |  TCU
 669  Jayden Jones              =  +1.71      219  |   -0.39 2095 |   +2.10  123 |   +4.58 1179 |  Tennessee St.
 670  Roddy Gayle Jr.           =  +1.70      316  |   +0.25 1435 |   +1.45  382 |   +7.44  915 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jimmy Oladokun Jr.        =  +1.70      270  |   +0.40 1274 |   +1.30  470 |   +6.56  978 |  Rice
 672  Chris Davis Jr            =  +1.70      457  |   +1.51  463 |   +0.19 1437 |   +7.48  913 |  South Fla.
 673  TJ Nadeau                 =  +1.69      358  |   +1.15  655 |   +0.54 1038 |   +3.97 1237 |  Tulane
 674  Brewer Carruth            =  +1.69      111  |   -0.10 1799 |   +1.79  207 |   +4.33 1199 |  Southern Miss.
 675  Will Garlock              =  +1.69      206  |   +0.24 1438 |   +1.45  385 |   +8.16  845 |  Wisconsin
 676  AJ Levine                 =  +1.69      139  |   +0.15 1537 |   +1.54  340 |   +9.83  729 |  Penn
 677  Andreas Holst             =  +1.69      138  |   +2.04  240 |   -0.35 2005 |   +6.60  977 |  FIU
 678  Vincent Neugebauer        =  +1.69      293  |   +0.23 1456 |   +1.45  383 |   +4.76 1155 |  Belmont
 679  Panagiotis Pagonis        =  +1.68      285  |   +0.75  960 |   +0.93  723 |   +4.66 1166 |  Drexel
 680  Renars Sondors            =  +1.67      197  |   +1.72  353 |   -0.04 1694 |  +12.12  555 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Connor Igoe               =  +1.67      355  |   +0.09 1592 |   +1.58  306 |   +7.91  876 |  Columbia
 682  Jameel Brown              =  +1.66      209  |   +0.17 1516 |   +1.50  358 |   +8.22  838 |  Delaware
 683  Kam Craft                 =  +1.66      392  |   +1.38  527 |   +0.29 1320 |   +8.23  837 |  Georgia Tech
 684  Kevin Overton             =  +1.66      246  |   -0.38 2088 |   +2.04  132 |  +14.45  417 |  Auburn
 685  Jayden Tyler              =  +1.66      160  |   +0.43 1242 |   +1.23  516 |   +0.50 1560 |  Youngstown St.
 686  Oskar Giltay              =  +1.66      179  |   -0.10 1806 |   +1.76  220 |  +15.65  357 |  UConn
 687  Ben Defty                 =  +1.66      216  |   +0.35 1332 |   +1.31  460 |  +16.35  319 |  Arizona St.
 688  Dorian Grosber            =  +1.65      474  |   +1.03  732 |   +0.62  959 |   -0.72 1657 |  Northeastern
 689  Ahmere Carson             =  +1.65      318  |   +1.09  690 |   +0.56 1019 |   +0.47 1564 |  Green Bay
 690  Brant Byers               =  +1.65      305  |   -0.33 2045 |   +1.98  148 |   +8.03  862 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Elijah Moore              =  +1.65      358  |   +1.60  411 |   +0.05 1596 |   +7.26  929 |  McNeese
 692  Justin Nordin             =  +1.65      126  |   +0.21 1468 |   +1.44  394 |   +0.96 1506 |  Navy
 693  Jonas Nichols             =  +1.65      157  |   +1.68  367 |   -0.03 1686 |  +10.34  683 |  Houston Christian
 694  Christian Jones           =  +1.64      255  |   +1.40  512 |   +0.24 1382 |  +17.86  248 |  Murray St.
 695  Riccardo Greppi           =  +1.64      203  |   +0.04 1647 |   +1.60  298 |   +1.76 1433 |  Sam Houston
 696  Dylan Darling             =  +1.64      388  |   -0.05 1753 |   +1.69  255 |  +11.50  596 |  Grand Canyon
 697  Miles Rubin               =  +1.63      273  |   +0.62 1069 |   +1.01  654 |  +11.31  603 |  Tennessee
 698  Jace Whiting              =  +1.63      262  |   +1.55  432 |   +0.08 1563 |   +9.53  753 |  UTEP
 699  Taj Manning               =  +1.63      180  |   +0.29 1395 |   +1.34  441 |  +21.38  137 |  Iowa St.
 700  Michael Zanoni            =  +1.62      406  |   +1.33  557 |   +0.29 1317 |   +4.79 1151 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Avantae Parker            =  +1.62      367  |   +0.80  919 |   +0.82  797 |   +1.01 1498 |  Queens (NC)
 702  Teodor Simic              =  +1.62      196  |   +0.66 1036 |   +0.96  702 |   +2.01 1405 |  UT Arlington
 703  Chaz Watson               =  +1.62      277  |   +1.17  645 |   +0.45 1132 |   +9.28  770 |  Arkansas St.
 704  Eric Michaels             =  +1.62      238  |   +0.40 1277 |   +1.22  521 |   +4.39 1193 |  American
 705  Derrick Green             =  +1.62      225  |   -1.01 2610 |   +2.63   52 |   +2.98 1313 |  Coastal Carolina
 706  Tyler Jackson             =  +1.61      143  |   +0.58 1097 |   +1.03  646 |   +0.84 1517 |  Hampton
 707  Will Heimbrodt            =  +1.61      389  |   +0.10 1584 |   +1.51  351 |  +13.48  470 |  Seattle U
 708  Kenyon Giles              =  +1.60      348  |   +1.79  326 |   -0.19 1837 |  +11.61  588 |  Wichita St.
 709  Bilal Abdur-Rahman        =  +1.60      156  |   +0.18 1501 |   +1.42  399 |   +0.78 1526 |  Alabama A&M
 710  Dez White                 =  +1.60      199  |   +1.02  745 |   +0.58  995 |   +6.05 1039 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Carlos Medlock Jr.        =  +1.59      173  |   +1.43  498 |   +0.16 1462 |  +17.02  289 |  Michigan St.
 712  Andrea Holden             =  +1.59      293  |   +1.19  638 |   +0.40 1185 |  +11.02  624 |  Wright St.
 713  Tanner Davis              =  +1.59      113  |   +1.07  705 |   +0.52 1063 |   +9.30  767 |  Utah Valley
 714  Maxim Logue               =  +1.59      106  |   +0.46 1211 |   +1.13  572 |   +7.05  943 |  Memphis
 715  Arne Osojnik              =  +1.59      130  |   -0.30 2018 |   +1.88  173 |   +5.85 1057 |  Northwestern St.
 716  Yanis Bamba               =  +1.58      169  |   -0.73 2386 |   +2.31   85 |   -0.34 1627 |  Maine
 717  Jaquay Randolph           =  +1.58      321  |   +1.34  552 |   +0.24 1377 |   +0.49 1563 |  Portland St.
 718  Cameron Holmes            =  +1.58      220  |   +1.49  471 |   +0.09 1559 |  +15.55  364 |  Arizona
 719  Cam Scott                 =  +1.58      354  |   +2.54  123 |   -0.96 2602 |   +2.49 1362 |  Temple
 720  Mekhi Mason               =  +1.58      397  |   +0.90  841 |   +0.67  911 |   +6.93  952 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  PJ Haggerty               =  +1.57      323  |   -0.01 1693 |   +1.58  311 |  +10.96  631 |  Texas A&M
 722  Braden Hausen             =  +1.57      375  |   +0.41 1263 |   +1.16  556 |  +11.24  607 |  High Point
 723  Keyon Kensie Jr.          =  +1.57      170  |   +0.91  837 |   +0.66  925 |  +10.45  673 |  Nevada
 724  Darnell Lloyd IV          =  +1.57      183  |   -0.95 2568 |   +2.51   55 |   +9.54  751 |  Boston U.
 725  Halvine Dzellat           =  +1.56      338  |   +0.30 1380 |   +1.26  489 |  +13.48  471 |  Seattle U
 726  Kaleb Banks               =  +1.56      207  |   +0.59 1091 |   +0.97  689 |  +11.85  573 |  Tulsa
 727  Jalin Holland             =  +1.56      304  |   +0.34 1335 |   +1.22  522 |   +8.99  788 |  Colorado
 728  Malachi Richmond          =  +1.56      196  |   +1.05  720 |   +0.51 1069 |   -2.73 1842 |  Eastern Wash.
 729  Walter Campbell           =  +1.56      136  |   +0.32 1354 |   +1.24  502 |   -0.27 1623 |  LSU New Orleans
 730  Jake Wahlin               =  +1.55      307  |   +0.33 1343 |   +1.22  519 |  +14.31  425 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Jovan Milicevic           =  +1.55      338  |   +0.42 1247 |   +1.13  580 |  +10.89  636 |  Xavier
 732  Jaylon Dean-Vines         =  +1.55      247  |   +1.27  596 |   +0.28 1335 |   +8.90  797 |  McNeese
 733  Davion Hannah             =  +1.54      184  |   -0.18 1890 |   +1.72  236 |  +17.21  275 |  South Carolina
 734  Onyx Nnani                =  +1.53      336  |   +0.30 1385 |   +1.24  506 |   -1.89 1763 |  Bryant
 735  Talis Soulhac             =  +1.53      289  |   +0.14 1547 |   +1.39  418 |  +18.73  216 |  Murray St.
 736  Kachi Nzeh                =  +1.53      309  |   +0.22 1460 |   +1.31  464 |   +4.90 1146 |  Delaware
 737  Anthony Pacciarelli       =  +1.53       99  |   +0.47 1192 |   +1.06  625 |   +9.26  774 |  Manhattan
 738  Jalen Jackson             =  +1.53      336  |   +1.16  652 |   +0.37 1218 |  +10.08  703 |  Butler
 739  Grant Randall             =  +1.52      365  |   +1.74  340 |   -0.22 1873 |   +5.95 1046 |  Dayton
 740  Christian Jeffrey         =  +1.52      254  |   -0.55 2232 |   +2.07  126 |   +8.07  857 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Chadlyn Traylor           =  +1.52      276  |   +0.96  785 |   +0.55 1022 |  +11.83  575 |  Wright St.
 742  Justin Neely              =  +1.51      228  |   +2.21  195 |   -0.71 2380 |   +9.84  727 |  Colorado
 743  Braeden Smith             =  +1.51      409  |   +1.89  292 |   -0.38 2057 |  +11.70  583 |  Notre Dame
 744  Elisee Assui              =  +1.51      305  |   +0.91  836 |   +0.60  983 |  +11.53  594 |  Florida St.
 745  Curtis Givens III         =  +1.50      164  |   -0.17 1882 |   +1.67  260 |  +10.12  698 |  Ohio St.
 746  Adrian Myers              =  +1.50      327  |   +0.65 1051 |   +0.85  778 |   +9.53  752 |  James Madison
 747  Todd Brogna               =  +1.49      280  |   -0.03 1726 |   +1.53  344 |   +0.13 1589 |  Merrimack
 748  Martin Kalu               =  +1.49      297  |   +1.54  439 |   -0.05 1696 |   +3.56 1264 |  Col. of Charleston
 749  Maxim Klitschko           =  +1.49      164  |   +0.76  952 |   +0.73  871 |   +5.69 1072 |  East Carolina
 750  Darren Buchanan Jr.       =  +1.49      295  |   +0.31 1359 |   +1.17  550 |  +10.43  675 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Cedric Taylor III         =  +1.49      485  |   -0.51 2189 |   +1.99  143 |   +1.99 1407 |  Howard
 752  Kobi Williams             =  +1.48      284  |   +1.81  318 |   -0.33 1982 |  +11.14  617 |  Tulsa
 753  Shane Kirker              =  +1.48      265  |   +1.70  360 |   -0.22 1868 |   -5.55 2110 |  Mercyhurst
 754  Brayden Gross             =  +1.48      244  |   +1.33  563 |   +0.15 1476 |   +3.38 1282 |  NIU
 755  Jaziah Harper             =  +1.48      231  |   +2.71   86 |   -1.24 2807 |   -0.20 1617 |  North Dakota St.
 756  Xzayvier Brown            =  +1.48      299  |   +0.08 1605 |   +1.40  411 |   +6.40 1000 |  Oklahoma
 757  Christian Reeves          =  +1.47      116  |   +1.23  620 |   +0.25 1369 |  +17.62  264 |  Kansas
 758  Robert Vaihola            =  +1.47      320  |   +0.31 1368 |   +1.17  553 |   +8.28  833 |  San Jose St.
 759  Ladji Coulibaly           =  +1.47      151  |   +0.18 1507 |   +1.30  471 |  +16.40  316 |  Seattle U
 760  Okku Federiko             =  +1.47      308  |   +0.80  913 |   +0.67  916 |   +0.21 1579 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Caleb Embeya              =  +1.47      229  |   +1.29  586 |   +0.18 1448 |   +6.32 1013 |  Towson
 762  Tama Isaac                =  +1.46      304  |   +0.70  994 |   +0.76  841 |   +5.35 1108 |  UC Irvine
 763  Caleb Foster              =  +1.46      260  |   +1.32  571 |   +0.15 1481 |  +12.89  510 |  Duke
 764  Arden Conyers             =  +1.46      198  |   +0.91  832 |   +0.55 1025 |  +12.38  534 |  Charlotte
 765  Macon Emory               =  +1.46      235  |   +0.34 1334 |   +1.12  586 |  +11.73  581 |  Tulsa
 766  Kent Jackson              =  +1.46      419  |   +0.56 1120 |   +0.91  737 |   -2.13 1794 |  North Florida
 767  Keoni Sacco               =  +1.46      122  |   +1.40  510 |   +0.06 1587 |  +17.47  269 |  Saint Joseph's
 768  Griffen Goodbary          =  +1.46      117  |   -0.01 1686 |   +1.47  373 |   +8.91  795 |  Drake
 769  Jermaine Washington       =  +1.46      284  |   +0.41 1271 |   +1.05  628 |   -1.71 1748 |  New Mexico St.
 770  Jeremy Clayville          =  +1.46      143  |   +0.38 1304 |   +1.08  614 |   +0.55 1554 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Isaiah Henry              =  +1.46      386  |   +1.14  662 |   +0.32 1283 |   -1.09 1687 |  Queens (NC)
 772  Finley Bizjack            =  +1.45      250  |   +0.22 1464 |   +1.23  509 |  +15.50  370 |  West Virginia
 773  Dylan Williamson          =  +1.45      359  |   +0.82  904 |   +0.64  939 |  +11.58  591 |  Rhode Island
 774  Emmanuel Kanga            =  +1.45      189  |   +0.22 1465 |   +1.23  510 |  +16.30  323 |  George Mason
 775  Kruz McClure              =  +1.44      274  |   -0.76 2416 |   +2.20  105 |  +14.17  429 |  DePaul
 776  Andrew Alekseyenko        =  +1.44      235  |   +0.39 1282 |   +1.05  632 |   +1.22 1469 |  Colgate
 777  Jadis Jones               =  +1.44      221  |   +0.09 1588 |   +1.35  435 |  +13.62  460 |  Southern California
 778  Styles Phipps             =  +1.44      350  |   +0.80  914 |   +0.63  946 |   +9.58  748 |  Nevada
 779  Bo Ogden                  =  +1.43      148  |   -0.01 1696 |   +1.45  386 |  +24.95   61 |  Texas
 780  Jalen Wilson              =  +1.43      181  |   -0.26 1977 |   +1.69  252 |   -1.72 1750 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Peyton Law                =  +1.43      245  |   +0.25 1432 |   +1.18  544 |   +1.45 1456 |  South Alabama
 782  Sam Brown                 =  +1.43      420  |   +1.08  697 |   +0.35 1252 |  +12.39  533 |  Davidson
 783  Corneilous Williams       =  +1.43      196  |   +2.17  206 |   -0.74 2412 |   +4.13 1224 |  Memphis
 784  Zacch Wiggins             =  +1.42      376  |   +1.14  664 |   +0.29 1315 |   +5.81 1061 |  Old Dominion
 785  Diego Trejo-Delgado       =  +1.42      163  |   +0.99  766 |   +0.43 1155 |   +2.09 1396 |  Idaho
 786  CJ Brown                  =  +1.42      346  |   +1.03  738 |   +0.39 1193 |  +12.27  544 |  High Point
 787  Zach Bleshoy              =  +1.42      305  |   +1.21  626 |   +0.21 1413 |   +5.76 1066 |  Chattanooga
 788  Frankquon Sherman         =  +1.42      255  |   +0.24 1450 |   +1.18  548 |  +12.54  526 |  High Point
 789  Malick Kordel             =  +1.42      193  |   +0.48 1187 |   +0.94  716 |  +16.55  310 |  Minnesota
 790  Trent Egbiremolen         =  +1.42      518  |   +1.50  469 |   -0.08 1733 |   +5.11 1126 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Jordan Frison             =  +1.42      302  |   +1.54  437 |   -0.13 1778 |  +10.46  672 |  Wichita St.
 792  Lino Mark                 =  +1.41      303  |   +1.49  474 |   -0.08 1729 |   +9.96  713 |  Rutgers
 793  Ian Jackson               =  +1.41      346  |   +0.52 1147 |   +0.89  748 |  +14.62  407 |  St. John's (NY)
 794  Tyler Bike                =  +1.41      398  |   +0.07 1611 |   +1.34  442 |   -0.71 1656 |  New Hampshire
 795  Gage Mayfield             =  +1.41      105  |   +0.12 1569 |   +1.29  473 |  +14.15  433 |  Oklahoma
 796  Austin Swartz             =  +1.41      373  |   +0.67 1029 |   +0.74  864 |   +6.95  950 |  Creighton
 797  Elliot Cadeau             =  +1.41      421  |   +0.50 1167 |   +0.91  735 |   +8.07  855 |  Michigan
 798  Dusty Stromer             =  +1.40      412  |   +1.05  718 |   +0.35 1246 |   +5.31 1112 |  San Diego
 799  Jaden Matingou            =  +1.40      245  |   +0.46 1202 |   +0.94  715 |   +8.01  865 |  Hawaii
 800  Trent Perry               =  +1.40      144  |   +2.03  244 |   -0.63 2297 |  +15.65  358 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Kavien Jones              =  +1.40      160  |   +0.24 1440 |   +1.16  557 |   +7.78  888 |  Tennessee St.
 802  Kai Rogers                =  +1.40      237  |   +0.00 1674 |   +1.40  410 |   +7.91  875 |  Oklahoma
 803  Jaland Lowe               =  +1.40      457  |   +1.54  441 |   -0.14 1784 |   +9.74  738 |  Georgetown
 804  Nils Cooper               =  +1.40      298  |   +0.68 1007 |   +0.71  884 |   +5.69 1073 |  UC Irvine
 805  Elmarko Jackson           =  +1.40      423  |   +2.25  185 |   -0.85 2521 |   +9.81  730 |  Georgetown
 806  Guillaume Grotzinger      =  +1.39      326  |   -0.30 2016 |   +1.69  253 |   +6.76  963 |  Loyola Chicago
 807  Jeremiah Jackson          =  +1.39      383  |   +1.74  341 |   -0.35 2003 |   +6.23 1020 |  Southern Ill.
 808  Jimmie Williams           =  +1.39      244  |   +1.27  595 |   +0.12 1510 |   +8.43  828 |  Ohio St.
 809  Abdramane Siby            =  +1.39      191  |   +0.39 1284 |   +1.00  665 |  +19.69  183 |  Syracuse
 810  Isaiah Brown              =  +1.39      169  |   +1.13  669 |   +0.26 1358 |  +15.53  367 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Pharaoh Compton           =  +1.39      148  |   +1.34  554 |   +0.05 1595 |   +7.59  903 |  Oregon
 812  Pearson Carmichael        =  +1.39      267  |   +0.45 1218 |   +0.93  720 |  +10.59  662 |  Boise St.
 813  Shane Cherry              =  +1.39      262  |   +1.08  704 |   +0.31 1293 |   -1.51 1722 |  Mercer
 814  Ryan Beasley              =  +1.39      401  |   +0.93  821 |   +0.46 1126 |   +4.03 1233 |  Washington
 815  Tristan Beckford          =  +1.39      290  |   +1.60  410 |   -0.21 1863 |   +3.49 1271 |  Bowling Green
 816  Chase Walker              =  +1.38      234  |   +2.94   60 |   -1.55 2986 |   +5.90 1053 |  Illinois St.
 817  Nolan Groves              =  +1.38      160  |   -1.43 2895 |   +2.81   33 |  +17.12  277 |  Minnesota
 818  Noah Meeusen              =  +1.38      333  |   +0.94  806 |   +0.44 1147 |  +10.56  667 |  DePaul
 819  DeShawn Harris-Smith      =  +1.38      374  |   +0.41 1259 |   +0.97  697 |   +4.06 1231 |  Delaware
 820  Brock Mendoza             =  +1.38      152  |   +1.30  580 |   +0.07 1575 |   -0.98 1679 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Benjamin Ahmed            =  +1.38      151  |   +0.14 1552 |   +1.24  504 |  +18.24  231 |  Oklahoma St.
 822  Nolan Winter              =  +1.37      328  |   +0.16 1521 |   +1.21  524 |   +6.34 1008 |  Wisconsin
 823  Cade Norris               =  +1.37      353  |   +1.78  330 |   -0.41 2077 |   +0.76 1528 |  Samford
 824  Gabe Oldham               =  +1.37      281  |   +0.25 1433 |   +1.12  585 |   +2.68 1344 |  Drake
 825  Chuck Bailey III          =  +1.37      314  |   +1.33  564 |   +0.04 1607 |   +6.20 1021 |  Delaware
 826  Preston Squire            =  +1.37      272  |   +0.08 1606 |   +1.29  472 |   +4.20 1215 |  Bowling Green
 827  Ari Fulton                =  +1.37      341  |   +0.40 1276 |   +0.97  695 |  +10.54  669 |  St. Bonaventure
 828  Antione West              =  +1.36      343  |   +1.08  702 |   +0.28 1326 |   +8.70  809 |  Purdue
 829  Jahki Gupton              =  +1.36      194  |   +3.29   31 |   -1.93 3121 |   -4.99 2061 |  Norfolk St.
 830  Ian Platteeuw             =  +1.36      349  |   -0.09 1786 |   +1.44  392 |  +12.66  522 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Jonovan Wilkinson         =  +1.36      182  |   +1.06  714 |   +0.30 1305 |   +7.16  938 |  St. Thomas (MN)
 832  Brigham Rogers            =  +1.36      330  |   -0.04 1738 |   +1.40  408 |  +18.27  229 |  Murray St.
 833  Brayden O'Connor          =  +1.36      356  |   -0.20 1925 |   +1.56  327 |  +12.81  513 |  George Mason
 834  Cam Miles                 =  +1.35      344  |   +1.55  431 |   -0.20 1850 |   +1.80 1430 |  UNLV
 835  Garrett Johnson           =  +1.35      354  |   +1.51  461 |   -0.16 1805 |   +7.90  877 |  South Fla.
 836  Ernas Valauskas           =  +1.35      133  |   +0.44 1230 |   +0.91  736 |  +10.56  666 |  Dartmouth
 837  Jevon Hill                =  +1.35      263  |   +1.42  504 |   -0.07 1724 |   +7.44  917 |  San Diego
 838  Logan Imes                =  +1.35      272  |   +0.48 1184 |   +0.87  763 |   +9.84  726 |  Notre Dame
 839  Brian Harris              =  +1.35      117  |   +0.31 1369 |   +1.04  634 |   +4.41 1191 |  South Carolina St.
 840  Thomas Bassong            =  +1.34      266  |   +0.85  874 |   +0.49 1090 |  +10.43  676 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jonas Boulefaa            =  +1.34      176  |   +1.27  594 |   +0.07 1576 |  +18.60  217 |  Murray St.
 842  Kaden Johnson             =  +1.34      218  |   +0.00 1669 |   +1.34  443 |   +4.43 1190 |  Eastern Mich.
 843  Jasen Green               =  +1.34      220  |   +1.21  631 |   +0.13 1497 |   +6.48  993 |  Creighton
 844  Shawn Simmons II          =  +1.34      152  |   +0.74  967 |   +0.60  980 |  +10.59  661 |  Houston Christian
 845  Eli Shetlar               =  +1.34      262  |   +0.39 1290 |   +0.95  709 |   +4.34 1198 |  Drake
 846  Evan Sterck               =  +1.34      233  |   +0.48 1183 |   +0.86  771 |   -8.91 2412 |  Jacksonville
 847  Lachlan Crate             =  +1.34      246  |   +0.11 1577 |   +1.23  512 |  +18.20  234 |  Murray St.
 848  Anton Bonke               =  +1.33      166  |   -0.42 2129 |   +1.76  219 |  +17.13  276 |  Michigan St.
 849  Makaih Williams           =  +1.33      173  |   +0.75  957 |   +0.58  993 |  +15.88  346 |  Grand Canyon
 850  Mekhi Lowery              =  +1.33      338  |   +0.38 1302 |   +0.96  703 |   +8.56  822 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Zach Philipkoski          =  +1.33      378  |   +1.37  534 |   -0.04 1692 |   +9.58  747 |  St. Bonaventure
 852  Julien Gomez              =  +1.33      207  |   +0.46 1210 |   +0.87  759 |   +6.05 1040 |  Western Mich.
 853  Brady Dunlap              =  +1.33      208  |   +0.31 1362 |   +1.02  652 |  +12.72  517 |  Georgia
 854  Kennard Davis Jr.         =  +1.33      357  |   +0.23 1459 |   +1.10  600 |   +9.98  711 |  Missouri
 855  Ryan Mela                 =  +1.32      258  |   -0.14 1857 |   +1.47  374 |   +2.49 1363 |  Providence
 856  Avery Thomas II           =  +1.32      265  |   +0.24 1443 |   +1.08  615 |   +6.66  970 |  Kennesaw St.
 857  Gage Lattimore            =  +1.32      195  |   +0.21 1472 |   +1.12  590 |   +9.49  755 |  James Madison
 858  Kiyan Anthony             =  +1.32      285  |   -0.21 1933 |   +1.53  342 |  +17.11  278 |  Syracuse
 859  Jaden Steppe              =  +1.32      215  |   +1.31  575 |   +0.01 1633 |   +3.53 1268 |  Montana St.
 860  Aiden Argabright          =  +1.32      406  |   +0.94  814 |   +0.38 1203 |   +7.28  927 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Anthony Nimani            =  +1.32      246  |   +0.59 1083 |   +0.72  875 |   +5.58 1083 |  Cornell
 862  DaKari Spear              =  +1.32      163  |   -1.42 2885 |   +2.74   39 |  +20.62  161 |  Texas Tech
 863  Conrad Luczynski          =  +1.31      132  |   +0.95  797 |   +0.35 1240 |   -2.25 1808 |  Central Mich.
 864  Caden Wilkins             =  +1.31      246  |   +1.19  634 |   +0.11 1529 |   +5.36 1106 |  St. Thomas (MN)
 865  Jaion Pitt                =  +1.30      352  |   +0.67 1030 |   +0.64  938 |   +4.96 1141 |  Pacific
 866  Josh Bowman               =  +1.30      147  |   +1.10  689 |   +0.21 1414 |   +8.96  791 |  Chattanooga
 867  Isaiah Elohim             =  +1.30      316  |   +0.65 1052 |   +0.66  926 |  +13.98  440 |  Virginia Tech
 868  Jamie Kaiser, Jr.         =  +1.30      404  |   +1.21  629 |   +0.09 1553 |   +6.53  982 |  Richmond
 869  Braylon Wenger            =  +1.30      360  |   -0.19 1902 |   +1.49  364 |   +4.66 1168 |  Louisiana Tech
 870  Taylor Bol Bowen          =  +1.30      122  |   +0.94  810 |   +0.36 1233 |  +12.54  527 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Nedas Raupelis            =  +1.30      217  |   +1.02  744 |   +0.28 1332 |  +11.14  615 |  Rhode Island
 872  Nigel James Jr.           =  +1.30      331  |   -0.67 2336 |   +1.97  152 |  +16.08  335 |  Marquette
 873  Landen Joseph             =  +1.30      316  |   +0.79  925 |   +0.51 1074 |   +5.57 1084 |  Dayton
 874  Bruno Alocen              =  +1.29      190  |   +0.32 1355 |   +0.98  684 |   +7.47  914 |  Valparaiso
 875  Iyran Francis Jr.         =  +1.29      246  |   +0.60 1078 |   +0.68  902 |   +6.51  987 |  Louisiana Tech
 876  Koree Cotton              =  +1.29      302  |   -0.15 1872 |   +1.44  390 |  +13.52  466 |  DePaul
 877  Marcus Kell               =  +1.29      310  |   +1.34  555 |   -0.05 1698 |   +8.23  836 |  Furman
 878  Reid Cason                =  +1.28      170  |   +0.51 1155 |   +0.77  837 |  +10.12  699 |  UTEP
 879  Cooper Haynes             =  +1.28      125  |   +0.71  984 |   +0.57 1011 |   +8.21  840 |  Belmont
 880  Brice Dessert             =  +1.28      248  |   +0.68 1009 |   +0.59  987 |  +17.02  288 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Damarion Winston          =  +1.28      159  |   -0.69 2357 |   +1.96  153 |   +1.26 1464 |  A&M-Corpus Christi
 882  Ted Neal                  =  +1.28      208  |   +0.29 1387 |   +0.98  681 |   +5.03 1130 |  App State
 883  Khaafiq Myers             =  +1.27      381  |   +0.26 1422 |   +1.02  651 |   +8.94  794 |  Saint Joseph's
 884  Jaxson Thompson           =  +1.27      317  |   +1.60  407 |   -0.33 1983 |   +4.64 1170 |  Rice
 885  Donovan Criss             =  +1.27      173  |   +0.12 1564 |   +1.15  562 |  +12.71  518 |  UTEP
 886  TJ Coulter                =  +1.27      187  |   +0.97  782 |   +0.30 1301 |  +11.19  612 |  Nevada
 887  Gregory Dunson Jr         =  +1.27      177  |   +1.37  530 |   -0.10 1751 |   +5.50 1094 |  Colorado St.
 888  Drew Scharnowski          =  +1.27      100  |   +1.17  646 |   +0.10 1544 |  +17.09  281 |  Duke
 889  CJ O'Hara                 =  +1.27      306  |   +0.86  872 |   +0.41 1179 |   +9.18  779 |  Wright St.
 890  Eric Mahaffey             =  +1.27      179  |   +0.51 1154 |   +0.76  844 |  +13.54  464 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Terrence Brown            =  +1.27      396  |   +0.29 1391 |   +0.97  685 |   +4.72 1159 |  North Carolina
 892  Eli Herbert               =  +1.27      308  |   +1.60  409 |   -0.33 1989 |   +8.08  853 |  Liberty
 893  Eli Sancomb               =  +1.26      345  |   +2.01  250 |   -0.75 2418 |   +7.92  874 |  Liberty
 894  Ace Buckner               =  +1.26      442  |   +1.34  553 |   -0.08 1734 |   +2.30 1382 |  Clemson
 895  Dominic Eason             =  +1.26      285  |   +0.78  929 |   +0.48 1107 |   +5.67 1076 |  Lamar University
 896  David Douglas Jr.         =  +1.26      358  |   +1.29  590 |   -0.03 1680 |   +2.85 1325 |  NIU
 897  LJ Smith                  =  +1.26      210  |   +2.04  239 |   -0.79 2451 |  +10.30  684 |  Ohio St.
 898  Siebe Ledegen             =  +1.25      280  |   +0.99  769 |   +0.26 1352 |   +6.33 1011 |  Ohio
 899  Jayden Harris             =  +1.25      283  |   +0.68 1017 |   +0.57 1006 |   +0.25 1577 |  UMass Lowell
 900  Johan Munch               =  +1.25      213  |   +0.62 1062 |   +0.63  956 |  +11.66  585 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Amare Bynum               =  +1.25      417  |   +1.85  308 |   -0.61 2282 |   +5.90 1054 |  Ohio St.
 902  Tijan Saine Jr.           =  +1.25      370  |   +1.47  479 |   -0.23 1882 |   +3.50 1270 |  FIU
 903  Darius Ratliff            =  +1.24      271  |   -0.06 1767 |   +1.30  466 |  +17.73  256 |  Southern California
 904  Benjamin Schuch           =  +1.24      113  |   +1.26  605 |   -0.02 1676 |  +16.16  331 |  New Mexico
 905  Brayden Boe               =  +1.23      170  |   +0.61 1072 |   +0.62  962 |  +20.50  166 |  Utah St.
 906  Jonathan Sanderson        =  +1.23      204  |   +1.17  644 |   +0.05 1591 |  +10.79  643 |  Notre Dame
 907  Aleksa Milenkovic         =  +1.23      142  |   +0.80  918 |   +0.43 1156 |   -0.28 1624 |  California Baptist
 908  Brandon Jennings          =  +1.23      276  |   +1.52  454 |   -0.29 1943 |   +9.95  714 |  VCU
 909  LA Pratt                  =  +1.22      414  |   +1.01  746 |   +0.21 1411 |   -1.32 1707 |  Northwestern
 910  Jayce Nathaniel           =  +1.22      247  |   +0.58 1105 |   +0.65  931 |   +8.21  841 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Rob Dockery               =  +1.22      262  |   +0.13 1555 |   +1.09  610 |   +1.23 1468 |  La Salle
 912  Cole Cloer                =  +1.22      261  |   +0.58 1100 |   +0.63  944 |   +4.07 1230 |  Alabama
 913  Khalil London             =  +1.21      264  |   +0.70  993 |   +0.51 1072 |  -10.73 2567 |  ULM
 914  Mohammad Habhab           =  +1.21      333  |   +0.06 1628 |   +1.15  561 |   +3.48 1273 |  Eastern Mich.
 915  Garret Dutro              =  +1.21      158  |   +0.68 1018 |   +0.53 1047 |   -0.55 1645 |  Montana
 916  Jake DiMichele            =  +1.21      254  |   +0.87  860 |   +0.34 1265 |  +10.11  700 |  Duquesne
 917  Khoi Thurmon              =  +1.21      185  |   -0.26 1973 |   +1.46  376 |   +7.35  922 |  Old Dominion
 918  Aleks Alston              =  +1.20      223  |   +0.73  976 |   +0.48 1106 |   +3.02 1306 |  UAB
 919  Hudson Mayes              =  +1.20      272  |   +1.33  562 |   -0.13 1779 |   +8.59  820 |  New Mexico
 920  Maki Johnson              =  +1.20      312  |   +2.98   54 |   -1.78 3074 |   +5.93 1048 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Stas Sivka                =  +1.20      216  |   +0.69 1004 |   +0.51 1075 |   +2.69 1341 |  William & Mary
 922  Jonathan Moss             =  +1.19      215  |   -0.37 2082 |   +1.57  320 |   +3.91 1242 |  App State
 923  Brandon Rechsteiner       =  +1.19      427  |   +0.77  941 |   +0.42 1168 |   +1.89 1421 |  Kansas St.
 924  Tylen Riley               =  +1.19      212  |   +0.19 1488 |   +0.99  672 |  +12.25  546 |  Cincinnati
 925  Jemai Lake                =  +1.18      170  |   +0.94  809 |   +0.24 1383 |  +18.45  222 |  Oregon St.
 926  Lee Dort                  =  +1.17      143  |   +0.68 1014 |   +0.50 1083 |  +12.98  502 |  California
 927  Shane Pendergrass         =  +1.17      159  |   +0.56 1118 |   +0.61  966 |  +16.31  320 |  George Mason
 928  Nathan De Sousa           =  +1.17      187  |   +1.69  364 |   -0.52 2189 |   +6.64  972 |  Gonzaga
 929  Kendall Campbell          =  +1.17      228  |   +0.49 1178 |   +0.69  900 |   +6.62  974 |  ETSU
 930  CJ Luster                 =  +1.17      295  |   +2.33  163 |   -1.16 2757 |   +9.28  769 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  LeJuan Watts              =  +1.17      360  |   +1.46  484 |   -0.30 1951 |   +3.35 1285 |  Washington
 932  KJ Younger                =  +1.17      215  |   +0.30 1386 |   +0.87  760 |  +14.36  423 |  Texas St.
 933  Sammy Jackson             =  +1.16      100  |   -0.38 2087 |   +1.54  334 |  +19.67  185 |  VCU
 934  Jake Wilkins              =  +1.16      317  |   +0.42 1255 |   +0.74  862 |  +10.37  679 |  California
 935  Nick Townsend             =  +1.16      444  |   +0.43 1245 |   +0.73  869 |   +8.16  843 |  Stanford
 936  AJ Bates                  =  +1.15      143  |   -0.20 1921 |   +1.36  429 |  +20.15  175 |  Utah St.
 937  Kris Keinys               =  +1.15      175  |   +1.01  750 |   +0.14 1486 |   +7.88  880 |  Houston Christian
 938  Ege Demir                 =  +1.15      226  |   +0.52 1151 |   +0.63  945 |  +10.35  682 |  Duquesne
 939  Emmanuel Okorafor         =  +1.15      113  |   +0.84  885 |   +0.31 1291 |  +10.40  678 |  Wichita St.
 940  Mervedi Miteo             =  +1.14      100  |   +0.82  905 |   +0.33 1271 |  +15.24  378 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Isaiah Chappell           =  +1.14      315  |   +0.71  991 |   +0.44 1145 |   +7.66  899 |  UC Davis
 942  Grayson Grove             =  +1.14      212  |   +1.43  500 |   -0.28 1930 |  +10.84  640 |  Minnesota
 943  Darius Adams              =  +1.14      210  |   -0.19 1903 |   +1.33  448 |  +15.02  387 |  NC State
 944  Preston Fowler            =  +1.14      384  |   +1.78  329 |   -0.65 2320 |   +8.87  802 |  James Madison
 945  Mouhamed Sylla            =  +1.13      258  |   +1.03  731 |   +0.10 1546 |  +15.94  342 |  West Virginia
 946  Augustinas Kiudulas       =  +1.13      246  |   -0.06 1762 |   +1.19  538 |   +5.54 1091 |  Western Mich.
 947  Milan Momcilovic          =  +1.12      430  |   +1.05  721 |   +0.08 1572 |   +7.70  894 |  Kentucky
 948  CHRIS.JONES               =  +1.12      215  |   +0.45 1219 |   +0.67  912 |   +4.57 1183 |  Georgia St.
 949  Dylan Ducommun            =  +1.12      308  |   +0.62 1071 |   +0.51 1073 |   -2.12 1792 |  Buffalo
 950  Cade Bennett              =  +1.12      220  |   +1.27  593 |   -0.15 1796 |   -7.08 2237 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jon Mekonnen              =  +1.12      304  |   +1.34  550 |   -0.22 1871 |   +6.12 1032 |  South Dakota St.
 952  Peyton McCollum           =  +1.12      155  |   +1.77  333 |   -0.65 2321 |  +15.51  369 |  Iowa
 953  Kobi Pearson              =  +1.12      160  |   +0.75  961 |   +0.37 1213 |   +6.35 1007 |  SFA
 954  London Praytor            =  +1.12      134  |   +0.00 1673 |   +1.12  589 |   +3.30 1288 |  Montana St.
 955  BJ Ranson                 =  +1.12      371  |   -0.40 2111 |   +1.52  349 |   +9.31  766 |  Saint Joseph's
 956  Momo Nkugwa               =  +1.12      305  |   +1.24  609 |   -0.13 1776 |   -0.09 1606 |  Vermont
 957  Jordan Clayton            =  +1.12      367  |   +0.68 1016 |   +0.44 1144 |   +2.18 1384 |  Massachusetts
 958  Sean Logan                =  +1.12      352  |   -1.04 2627 |   +2.15  112 |   +9.23  775 |  Saint Joseph's
 959  Darrel Yepdo              =  +1.11      163  |   +0.93  815 |   +0.18 1447 |   +4.10 1227 |  Vermont
 960  Ven-Allen Lubin           =  +1.11      406  |   +0.80  916 |   +0.31 1296 |  +11.77  579 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Ethan Elliott             =  +1.11      221  |   +0.19 1491 |   +0.92  727 |   +3.82 1249 |  Northern Ky.
 962  Denis Badalau             =  +1.11      151  |   -0.29 2007 |   +1.39  415 |   +4.57 1181 |  Towson
 963  Tyler Doyle               =  +1.11      401  |   +1.06  715 |   +0.05 1599 |   -3.89 1955 |  Bellarmine
 964  Ade Popoola               =  +1.11      313  |   +0.42 1246 |   +0.68  905 |   +9.21  776 |  DePaul
 965  Jeremiah Davis            =  +1.10      250  |   +2.25  184 |   -1.15 2749 |   +1.92 1419 |  Montana St.
 966  Kaleb Glenn               =  +1.10      171  |   -0.24 1962 |   +1.34  438 |  +14.99  390 |  Michigan St.
 967  Ndewedo Newbury           =  +1.10      260  |   -0.25 1966 |   +1.34  437 |   +4.30 1203 |  San Francisco
 968  Brooklyn Hicks            =  +1.10      343  |   +0.12 1565 |   +0.97  686 |   +1.98 1411 |  CSUN
 969  Jeremy Foumena            =  +1.09      159  |   +0.74  963 |   +0.35 1248 |   +3.14 1301 |  UNLV
 970  D.J. Wagner               =  +1.09      336  |   +0.98  775 |   +0.11 1525 |   +6.38 1004 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Bol Agu                   =  +1.09      277  |   -0.42 2128 |   +1.52  347 |   -5.49 2103 |  FDU
 972  M.J. Wardlow              =  +1.09      217  |   +1.06  711 |   +0.03 1624 |   +6.13 1030 |  Lamar University
 973  Elijah Jones              =  +1.09      231  |   +0.15 1536 |   +0.94  719 |  +13.86  447 |  George Mason
 974  Caden Symons              =  +1.09      313  |   +1.33  561 |   -0.24 1891 |   +1.85 1426 |  Evansville
 975  DeShawn Gory              =  +1.09      417  |   +0.85  879 |   +0.24 1387 |  +14.64  404 |  Oregon St.
 976  Mekai Johnson             =  +1.08      152  |   -0.37 2074 |   +1.45  384 |  +10.18  692 |  Saint Joseph's
 977  Hunter Harding            =  +1.08      173  |   +0.95  796 |   +0.13 1504 |   -0.93 1671 |  Elon
 978  Parker Jones              =  +1.08      360  |   +1.10  687 |   -0.02 1667 |   -1.48 1719 |  Colgate
 979  Mikey Williams            =  +1.08      175  |   -0.77 2419 |   +1.85  188 |   -1.35 1709 |  Sacramento St.
 980  Cole Certa                =  +1.08      430  |   -0.02 1705 |   +1.10  599 |   +2.10 1395 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Malchiah Marable          =  +1.08      156  |   +0.18 1505 |   +0.90  740 |   +0.05 1592 |  Central Ark.
 982  EJ Horton                 =  +1.08      189  |   -1.24 2776 |   +2.32   84 |   +7.34  926 |  North Texas
 983  Giannos Xanthopoulos      =  +1.08      109  |   -0.70 2363 |   +1.77  210 |   +2.12 1393 |  New Hampshire
 984  Kameron Taylor            =  +1.08      425  |   +1.81  319 |   -0.73 2401 |   +9.90  723 |  Florida St.
 985  Clayton Parker            =  +1.07      335  |   +1.92  280 |   -0.85 2511 |   -2.99 1862 |  Morehead St.
 986  Sean Pouedet              =  +1.07      102  |   +0.06 1621 |   +1.00  660 |   +8.68  812 |  CSU Bakersfield
 987  Malick Diallo             =  +1.06      182  |   -0.37 2077 |   +1.43  395 |   +4.68 1164 |  Loyola Chicago
 988  Jacob Dar                 =  +1.06      288  |   +0.24 1448 |   +0.82  795 |   +3.34 1287 |  Rice
 989  Braeden Carrington        =  +1.06      351  |   +0.17 1509 |   +0.89  751 |   +5.80 1062 |  Wisconsin
 990  Dasonte Bowen             =  +1.06      415  |   +1.08  700 |   -0.02 1669 |   +5.25 1115 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Chaze Harris              =  +1.06      243  |   +1.87  297 |   -0.81 2474 |   +8.22  839 |  Charlotte
 992  Derek Rollins             =  +1.06      159  |   +0.31 1370 |   +0.75  848 |   -2.25 1807 |  Lindenwood
 993  Trevor Mullin             =  +1.06      344  |   +0.84  886 |   +0.22 1405 |   -3.31 1889 |  Yale
 994  Jaydon Young              =  +1.06      226  |   +1.50  467 |   -0.44 2117 |   +6.40  999 |  North Carolina
 995  Jaiden Glover-Toscano     =  +1.05      336  |   +0.31 1360 |   +0.74  861 |  +10.73  647 |  Saint Joseph's
 996  Al Amadou                 =  +1.05      108  |   +1.55  435 |   -0.50 2164 |   -8.30 2352 |  Milwaukee
 997  Riley Jacobs              =  +1.05      330  |   +0.11 1575 |   +0.94  713 |   -5.81 2133 |  UMBC
 998  Aidan Cammann             =  +1.05      208  |   +0.41 1272 |   +0.64  933 |  +10.92  634 |  Stanford
 999  Kyran Tilley              =  +1.04      360  |   -0.59 2260 |   +1.63  281 |   +4.55 1187 |  Louisiana Tech
1000  Brett Freeman             =  +1.04      140  |   -0.48 2173 |   +1.53  345 |   -1.65 1742 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Samson Aletan             =  +1.04      103  |   -0.66 2329 |   +1.71  246 |  +11.49  598 |  Providence
1002  Matas Buteliauskas        =  +1.04      123  |   -0.54 2219 |   +1.58  315 |   +3.01 1308 |  Buffalo
1003  Cameron Lomax             =  +1.04      119  |   +2.05  235 |   -1.01 2651 |  +15.86  347 |  SMU
1004  Kanye Clary               =  +1.04      118  |   +0.33 1347 |   +0.71  885 |  +10.51  670 |  Oklahoma St.
1005  Joaquim Boumtje Boumtje   =  +1.04      281  |   -0.12 1829 |   +1.15  563 |  +12.46  530 |  Duke
1006  Dominik Robinson          =  +1.03      149  |   +0.52 1153 |   +0.52 1061 |   +0.46 1565 |  Washington St.
1007  Boubacar Djigo            =  +1.03      142  |   +0.36 1315 |   +0.67  915 |   +8.68  813 |  Marshall
1008  Martay Barnes             =  +1.03      195  |   -0.02 1700 |   +1.05  631 |  +10.72  649 |  Florida St.
1009  Michael Mora              =  +1.03      234  |   +0.63 1057 |   +0.40 1189 |  +11.19  613 |  Wyoming
1010  Micah Smith               =  +1.03      234  |   +0.20 1477 |   +0.83  794 |   -5.53 2107 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Jack Janicki              =  +1.03      104  |   +0.72  981 |   +0.31 1297 |  +13.45  475 |  Wisconsin
1012  Jahmere Tripp             =  +1.02      271  |   +0.67 1024 |   +0.35 1242 |  +12.08  558 |  Rhode Island
1013  Adriel Nyorha             =  +1.02      395  |   +1.10  684 |   -0.08 1737 |   +4.73 1157 |  Pacific
1014  Larry Johnson             =  +1.02      320  |   +2.03  243 |   -1.01 2648 |   +6.46  994 |  McNeese
1015  Brayden Young             =  +1.02      246  |   -0.74 2402 |   +1.77  214 |   +0.03 1594 |  Northeastern
1016  Javan Simmons             =  +1.02      310  |   +1.11  680 |   -0.09 1740 |   +5.10 1127 |  Ohio
1017  Lance Waddles             =  +1.02      420  |   +1.95  269 |   -0.93 2576 |   -1.07 1685 |  Campbell
1018  Solomon Ominu             =  +1.02      168  |   +0.25 1434 |   +0.77  836 |   -5.72 2128 |  LSU New Orleans
1019  Sasa Ciani                =  +1.01      161  |   -0.01 1695 |   +1.03  643 |   -1.98 1777 |  Sacramento St.
1020  Q.WILLIAMS                =  +1.01      102  |   -0.19 1907 |   +1.20  527 |   +4.70 1161 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Aaron Goldstein           =  +1.01      125  |   +1.30  581 |   -0.29 1940 |   +2.45 1366 |  South Alabama
1022  Cobi Campbell             =  +1.01      154  |   +2.01  247 |   -1.00 2638 |  +12.55  525 |  Liberty
1023  Moussa Konare             =  +1.01      179  |   +0.02 1658 |   +1.00  669 |   +4.26 1206 |  Western Ky.
1024  Triston Wilson            =  +1.01      386  |   +1.26  606 |   -0.25 1901 |   -4.50 2014 |  Presbyterian
1025  Amon Dörries              =  +1.01      334  |   +2.20  200 |   -1.19 2775 |   +6.82  960 |  Richmond
1026  Rolyns Aligbe             =  +1.01      201  |   -0.44 2140 |   +1.45  387 |  +11.96  565 |  Xavier
1027  Jonathan Barton           =  +1.00      228  |   -0.70 2369 |   +1.71  245 |   +3.97 1236 |  Towson
1028  Dontrez Williams          =  +1.00      256  |   +0.48 1180 |   +0.52 1062 |   +1.99 1408 |  UNLV
1029  Chris Johnson             =  +1.00      326  |   +1.54  443 |   -0.54 2212 |  +14.31  424 |  Oregon St.
1030  Matthieu Biembongo        =  +0.99      115  |   -0.90 2537 |   +1.90  172 |   -0.95 1673 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  King Grace                =  +0.99      246  |   +1.74  339 |   -0.75 2421 |   +8.82  806 |  Mississippi St.
1032  Kolton Mitchell           =  +0.99      293  |   +1.36  538 |   -0.37 2037 |   +5.83 1060 |  Ohio
1033  Liutauras Lelevicius      =  +0.99      373  |   +0.66 1044 |   +0.33 1268 |   +3.26 1292 |  Clemson
1034  Decarl Payne              =  +0.99      143  |   +0.24 1441 |   +0.75  857 |   +8.89  798 |  ETSU
1035  JaQualon "JQ" Roberts     =  +0.99      164  |   +0.54 1133 |   +0.45 1134 |  +14.17  430 |  Davidson
1036  Sean Cusano               =  +0.99      167  |   +1.41  506 |   -0.43 2102 |   +6.34 1009 |  Chattanooga
1037  Brock Vice                =  +0.99      313  |   +1.16  651 |   -0.17 1816 |   +1.84 1427 |  Kansas St.
1038  DJ Hudson                 =  +0.99      140  |   +0.85  880 |   +0.14 1488 |  +11.49  597 |  UIC
1039  Sheek Pearson             =  +0.99      133  |   +0.35 1326 |   +0.64  940 |  +15.97  340 |  Saint Louis
1040  Morris Ugusuk             =  +0.98      344  |   +1.53  447 |   -0.55 2223 |   +6.39 1002 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Miles Byrd                =  +0.98      394  |   -0.51 2193 |   +1.49  359 |   +4.97 1135 |  Providence
1042  RaSheed Jones             =  +0.98      203  |   +0.77  946 |   +0.22 1403 |   +9.75  735 |  Rutgers
1043  Ryan Jackson, Jr.         =  +0.98      132  |   +0.64 1055 |   +0.34 1263 |   +9.95  716 |  UTEP
1044  Anthony Thompson          =  +0.98      234  |   +0.49 1173 |   +0.49 1092 |   +9.57  749 |  Ohio St.
1045  Christian King            =  +0.98      218  |   +1.12  678 |   -0.14 1788 |   +2.60 1349 |  Montana St.
1046  Terrance Arceneaux        =  +0.98      173  |   +0.45 1216 |   +0.52 1057 |  +16.85  296 |  George Washington
1047  Ben Bradford              =  +0.97      354  |   +0.07 1609 |   +0.90  741 |   +2.43 1368 |  Col. of Charleston
1048  Hudson Scroggins          =  +0.97      112  |   +0.66 1033 |   +0.31 1295 |   +7.93  872 |  Valparaiso
1049  Erik Makke                =  +0.97      273  |   +1.72  350 |   -0.75 2427 |   +2.48 1364 |  SFA
1050  Jordy Barnes              =  +0.97      310  |   +0.06 1626 |   +0.91  733 |   +1.00 1499 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Peyton Marshall           =  +0.97      136  |   +0.68 1012 |   +0.28 1325 |  +11.77  578 |  Charlotte
1052  Dhani Miller              =  +0.97      315  |   -0.21 1938 |   +1.18  547 |   +3.18 1298 |  Kent St.
1053  Chace Holley              =  +0.96      220  |   -0.29 2004 |   +1.25  495 |   +4.73 1156 |  San Diego
1054  Kaden House               =  +0.96      250  |   +0.74  968 |   +0.22 1397 |   +4.82 1150 |  Maryland
1055  Jamal Sumlin              =  +0.96      302  |   +0.69 1006 |   +0.28 1333 |   +3.00 1310 |  Kent St.
1056  Baron Walker              =  +0.96      128  |   +0.88  851 |   +0.08 1567 |  +10.71  651 |  Butler
1057  Trevon Carter-Givens      =  +0.96      129  |   -0.39 2103 |   +1.35  430 |  +13.07  498 |  Creighton
1058  Tamiel Green              =  +0.96      197  |   -0.02 1702 |   +0.98  682 |   -6.19 2165 |  Northern Ariz.
1059  Damon Howard Jr           =  +0.96      107  |   -0.42 2125 |   +1.38  419 |  +12.21  549 |  Tennessee St.
1060  Jeremiah Jones            =  +0.96      305  |   +0.71  988 |   +0.25 1370 |   +6.61  976 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Felipe Patino             =  +0.95      246  |   -0.35 2064 |   +1.31  462 |   -5.34 2087 |  Stonehill
1062  Chansey Willis Jr.        =  +0.95      347  |   +0.30 1376 |   +0.65  927 |   +2.63 1346 |  Kent St.
1063  Ozgur Cengiz              =  +0.95      229  |   +1.71  355 |   -0.76 2435 |   +5.40 1104 |  Stony Brook
1064  Arrinten Page             =  +0.95      261  |   -0.11 1828 |   +1.07  620 |   +4.15 1221 |  Providence
1065  Logan Duncomb             =  +0.95      335  |   +1.80  322 |   -0.85 2514 |  +12.32  539 |  Notre Dame
1066  Jeremiah Johnson          =  +0.95      204  |   +0.58 1103 |   +0.37 1214 |   +9.74  737 |  Tulsa
1067  RJ Jones                  =  +0.95      170  |   +0.13 1554 |   +0.82  805 |   +1.20 1473 |  Washington St.
1068  Tiefing Diawara           =  +0.95      149  |   +1.94  273 |   -0.99 2627 |   +8.95  793 |  South Fla.
1069  Cheikh Biteye             =  +0.95      113  |   -0.18 1900 |   +1.13  576 |   -3.94 1961 |  Nicholls
1070  Timotej Malovec           =  +0.94      260  |   +1.23  613 |   -0.29 1941 |   +1.78 1431 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Neiko Mundey              =  +0.94      103  |   +0.21 1469 |   +0.73  867 |  +21.00  154 |  Texas A&M
1072  Kristian Gonzalez         =  +0.94      242  |   +0.63 1060 |   +0.31 1286 |   +0.23 1578 |  Idaho
1073  Brett Decker Jr.          =  +0.94      244  |   +0.95  804 |   -0.01 1657 |  +13.54  463 |  Baylor
1074  Alex Wilkins              =  +0.94      306  |   +1.34  556 |   -0.40 2075 |   +7.20  937 |  Kentucky
1075  Zayden High               =  +0.94      379  |   +0.59 1087 |   +0.35 1256 |   +8.12  850 |  South Fla.
1076  Brandon Garrison          =  +0.94      269  |   +2.06  234 |   -1.12 2726 |   +3.83 1247 |  Alabama
1077  Colin White               =  +0.93      136  |   -0.24 1958 |   +1.17  551 |   +9.68  743 |  Akron
1078  Marley Zeller             =  +0.93      142  |   +0.33 1339 |   +0.60  977 |   +4.52 1189 |  Cal St. Fullerton
1079  Marqus Marion             =  +0.93      298  |   +0.52 1152 |   +0.41 1176 |   +2.87 1322 |  ETSU
1080  Tyus Parrish-Tillman      =  +0.93      217  |   -0.19 1904 |   +1.12  588 |   -0.93 1670 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Katrelle Harmon           =  +0.93      305  |   +0.62 1070 |   +0.31 1288 |   +6.38 1003 |  Creighton
1082  John Bol                  =  +0.93      318  |   +0.18 1506 |   +0.75  854 |   +5.55 1088 |  UCF
1083  Jaylen Smith              =  +0.93      421  |   +1.02  743 |   -0.10 1746 |   +3.48 1272 |  Kansas City
1084  Olivier Rioux             =  +0.92      204  |   +0.53 1140 |   +0.39 1199 |   +5.24 1116 |  UC Irvine
1085  Zach Kinziger             =  +0.92      184  |   +0.79  926 |   +0.13 1496 |   +7.61  901 |  Wisconsin
1086  Elias Rapieque            =  +0.92      196  |   -1.25 2781 |   +2.17  110 |   +4.57 1184 |  Loyola Chicago
1087  Damien Mayo Jr.           =  +0.92      356  |   +0.89  848 |   +0.03 1622 |   +6.05 1038 |  Southern Ill.
1088  Adlan Elamin              =  +0.92      146  |   +0.26 1423 |   +0.66  920 |  +13.47  472 |  Cincinnati
1089  Troy Henderson            =  +0.92      138  |   +0.81  911 |   +0.11 1530 |  +12.50  528 |  Tennessee
1090  Roman Siulepa             =  +0.92      169  |   -0.54 2221 |   +1.46  380 |  +18.42  224 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Quel'Ron House            =  +0.91      271  |   +1.19  640 |   -0.28 1922 |  +13.13  491 |  Texas St.
1092  Amadou Doumbia            =  +0.91      248  |   +0.07 1617 |   +0.85  782 |   +7.93  871 |  Arkansas St.
1093  Gabriel Landeira          =  +0.91      159  |   +0.63 1059 |   +0.29 1321 |  +11.62  587 |  Georgetown
1094  Billy White III           =  +0.91      249  |   +2.05  237 |   -1.14 2733 |  +10.36  681 |  SMU
1095  Malik Mack                =  +0.91      438  |   +0.60 1081 |   +0.31 1290 |   +3.64 1260 |  Providence
1096  Kyle Evans                =  +0.91      174  |   -0.10 1798 |   +1.01  658 |  +13.55  462 |  NC State
1097  Alex Mack                 =  +0.91      214  |   -0.09 1785 |   +0.99  674 |  -10.47 2541 |  Canisius
1098  Khaman Maker              =  +0.91      192  |   +0.21 1467 |   +0.69  898 |   +7.94  870 |  Marshall
1099  Jibbe Sicking             =  +0.90      327  |   -1.07 2651 |   +1.97  150 |   +4.65 1169 |  Kansas City
1100  Mike James                =  +0.90      426  |   -0.10 1807 |   +1.00  667 |   +6.88  955 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Yoav Vitlem               =  +0.89      398  |   -1.28 2798 |   +2.18  108 |   +2.59 1352 |  San Francisco
1102  Jeremiah Cherry           =  +0.89      303  |   +0.79  924 |   +0.11 1536 |  +10.18  690 |  San Diego St.
1103  Kerem Konan               =  +0.89      332  |   +0.67 1022 |   +0.22 1402 |   +7.85  882 |  Duquesne
1104  David Tubek               =  +0.89      294  |   +0.93  818 |   -0.04 1691 |   -7.65 2298 |  USC Upstate
1105  Vincent Delano            =  +0.89      230  |   +0.91  831 |   -0.02 1671 |   -6.24 2173 |  Northern Colo.
1106  Roddie Anderson III       =  +0.89      331  |   -0.02 1701 |   +0.91  734 |   +9.43  759 |  Seton Hall
1107  Ruben Dominguez           =  +0.89      257  |   -0.45 2148 |   +1.34  439 |  +11.07  623 |  Xavier
1108  Mookie Cook               =  +0.89      224  |   +0.82  900 |   +0.07 1582 |   +6.01 1044 |  San Jose St.
1109  De'Ante Green             =  +0.89      336  |   +0.85  877 |   +0.03 1613 |   +7.84  884 |  Tennessee Tech
1110  Michael Belle             =  +0.89      213  |   +0.59 1084 |   +0.29 1310 |   +8.05  859 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Cale Barclay              =  +0.89      238  |   +0.41 1270 |   +0.48 1100 |   -7.69 2301 |  Southern Utah
1112  Johnny Kinziger           =  +0.88      420  |   +1.46  489 |   -0.57 2246 |   +2.56 1355 |  Illinois St.
1113  Grant Neal                =  +0.88      180  |   +0.33 1340 |   +0.55 1029 |   -2.99 1864 |  Bellarmine
1114  Uriyah Rojas              =  +0.88      305  |   +1.61  401 |   -0.73 2397 |  +10.06  705 |  Wyoming
1115  Dallis Dillard            =  +0.88      221  |   +0.74  965 |   +0.13 1498 |   +1.86 1424 |  Temple
1116  Precious Idiaru           =  +0.87      274  |   +1.99  258 |   -1.12 2727 |   +1.05 1495 |  IU Indy
1117  EJ Vernon                 =  +0.87      193  |   -0.83 2472 |   +1.70  250 |   +7.27  928 |  Boston U.
1118  Caden Powell              =  +0.87      215  |   +0.33 1345 |   +0.54 1037 |  +10.58  663 |  Baylor
1119  Isaiah Johnson-Arigu      =  +0.87      321  |   +1.71  356 |   -0.85 2510 |   -4.14 1980 |  UNI
1120  Jonathan Griman           =  +0.87      135  |   +0.36 1321 |   +0.51 1071 |   +7.69  895 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Joshua Dalton             =  +0.86      342  |   +0.93  824 |   -0.06 1709 |   -3.01 1866 |  Elon
1122  Armon Almuttar            =  +0.86      116  |   -0.13 1845 |   +1.00  670 |   +1.05 1493 |  Northwestern St.
1123  Julius Thedford           =  +0.86      192  |   +0.73  977 |   +0.14 1494 |   +4.25 1207 |  Memphis
1124  HARRY.BEAUCHAMP           =  +0.86       99  |   -0.08 1780 |   +0.94  718 |   -1.52 1727 |  Central Ark.
1125  Isaac Hawkins             =  +0.86      181  |   +0.96  793 |   -0.10 1744 |   +1.25 1465 |  Utah Valley
1126  Dominick Nelson           =  +0.86      318  |   -0.18 1892 |   +1.04  636 |   +0.49 1562 |  Utah Valley
1127  Ty Pence                  =  +0.86      254  |   +0.37 1306 |   +0.48 1096 |   +8.70  811 |  Akron
1128  Jaylin Stewart            =  +0.86      113  |   +1.36  539 |   -0.51 2180 |   +6.26 1018 |  SMU
1129  Aidan McDowell            =  +0.85      342  |   +0.29 1390 |   +0.56 1016 |   -1.90 1765 |  Sam Houston
1130  Tyran Mason               =  +0.85      391  |   +0.62 1068 |   +0.23 1389 |   +3.74 1255 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Cameron Grant             =  +0.85      336  |   +1.41  507 |   -0.56 2241 |   -5.62 2118 |  UNC Greensboro
1132  Fynn Lastring             =  +0.85      218  |   +0.39 1293 |   +0.46 1117 |   +5.43 1101 |  New Mexico
1133  Kole Williams             =  +0.85      247  |   +0.39 1285 |   +0.46 1128 |   -3.86 1952 |  Le Moyne
1134  Jerrin Samuel             =  +0.84      147  |   +0.11 1570 |   +0.72  876 |  +10.16  696 |  Furman
1135  Devin Williams            =  +0.84      236  |   +0.94  813 |   -0.10 1753 |   +8.85  803 |  Seton Hall
1136  Julius Price              =  +0.84      441  |   +0.47 1198 |   +0.37 1223 |   +7.34  923 |  Stanford
1137  Nick Allen                =  +0.84      131  |   +0.28 1403 |   +0.56 1017 |   +6.98  948 |  Illinois St.
1138  Ishan Sharma              =  +0.83      375  |   +1.27  597 |   -0.43 2111 |  +10.72  650 |  Saint Louis
1139  Devon Pryor               =  +0.83      314  |   -0.03 1708 |   +0.86  774 |   -1.42 1712 |  UTRGV
1140  JT Pettigrew              =  +0.83      313  |   +0.86  865 |   -0.04 1689 |   +5.22 1118 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Madden Collins            =  +0.83      357  |   +1.74  342 |   -0.91 2564 |   +0.30 1574 |  American
1142  Jayden Dawson             =  +0.83      297  |   +0.33 1338 |   +0.49 1085 |   +5.51 1093 |  Loyola Chicago
1143  Mister Dean               =  +0.83      104  |   +0.91  839 |   -0.08 1731 |   +3.79 1252 |  UCF
1144  Benny Gealer              =  +0.83      325  |   +1.22  623 |   -0.39 2066 |   +7.49  911 |  UIC
1145  Will Felton               =  +0.82      246  |   -0.01 1691 |   +0.83  790 |   +2.92 1319 |  N.C. A&T
1146  Dai Dai Ames              =  +0.82      256  |   +0.00 1671 |   +0.82  800 |   +7.96  869 |  Tennessee
1147  Jamari McDowell           =  +0.82      320  |   +1.67  373 |   -0.85 2515 |  +10.64  658 |  Wake Forest
1148  Kaden Magwood             =  +0.82      157  |   +0.49 1176 |   +0.33 1270 |  +12.92  508 |  Murray St.
1149  Kayde Dotson              =  +0.81      149  |   +0.14 1550 |   +0.67  909 |   -1.13 1693 |  UC San Diego
1150  Davion Hill               =  +0.81      288  |   +1.71  358 |   -0.90 2559 |   +5.55 1089 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Chandler Watts            =  +0.81      163  |   +0.55 1129 |   +0.27 1350 |   -3.86 1951 |  Southern Miss.
1152  Sin'Cere Jones            =  +0.81      101  |   -0.07 1770 |   +0.88  758 |  +16.27  326 |  Virginia Tech
1153  Jamier Jones              =  +0.81      293  |   +0.45 1214 |   +0.36 1239 |   +6.15 1028 |  Missouri
1154  Maksim Brnovic            =  +0.81      205  |   +0.99  770 |   -0.18 1830 |  +12.92  509 |  Arizona
1155  Beau Billingsley          =  +0.81      182  |   -0.28 2001 |   +1.09  609 |   +0.44 1566 |  A&M-Corpus Christi
1156  Joe Sayler                =  +0.80      311  |   +1.50  465 |   -0.70 2372 |   +5.21 1121 |  South Dakota St.
1157  Corey Chest               =  +0.80      129  |   +0.86  870 |   -0.06 1705 |   +4.63 1171 |  McNeese
1158  Jalen Pitre               =  +0.80      193  |   +0.38 1299 |   +0.42 1161 |   -1.46 1714 |  Buffalo
1159  Eric Dibami               =  +0.80      201  |   -0.09 1784 |   +0.89  750 |  +10.88  637 |  UC Santa Barbara
1160  David Terrell Jr.         =  +0.80      319  |   +0.59 1094 |   +0.22 1407 |  +10.72  648 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Vaughn Weems              =  +0.80      348  |   +0.81  909 |   -0.01 1662 |   +7.54  908 |  Nevada
1162  Cameron Fens              =  +0.79      134  |   +0.23 1457 |   +0.56 1013 |   +5.92 1050 |  North Carolina
1163  Dragos Lungu              =  +0.79      381  |   +0.53 1144 |   +0.26 1354 |   +1.56 1445 |  Fresno St.
1164  Landon Vanderwarker       =  +0.79      195  |   -0.75 2407 |   +1.54  341 |   +4.55 1186 |  Kent St.
1165  Gerard O'Keefe            =  +0.79      340  |   +0.96  786 |   -0.18 1825 |   +6.28 1016 |  Columbia
1166  Jackson Holt              =  +0.79      240  |   +0.56 1114 |   +0.22 1400 |   -4.10 1973 |  Eastern Ky.
1167  Tristen Guillouette       =  +0.78      139  |   +0.79  920 |   -0.01 1661 |   +7.14  939 |  FGCU
1168  Michael Marcus Jr.        =  +0.78      110  |   +0.93  816 |   -0.15 1800 |  +15.71  352 |  George Mason
1169  Oliver Kanden             =  +0.77      150  |   +1.35  548 |   -0.57 2249 |   +5.76 1065 |  Pepperdine
1170  Isaiah Sutherland         =  +0.77      238  |   +0.41 1260 |   +0.36 1238 |   -0.74 1658 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Christophe Pare           =  +0.77      136  |   -0.79 2446 |   +1.56  325 |   -7.62 2295 |  UIW
1172  Ansar Osman               =  +0.77      102  |   +0.19 1486 |   +0.57 1005 |   -1.83 1759 |  North Ala.
1173  Jayden Riley              =  +0.77      122  |   -0.21 1941 |   +0.98  680 |   +0.99 1501 |  SIUE
1174  Christian Williams        =  +0.77      318  |   +0.68 1019 |   +0.09 1554 |   +3.23 1294 |  Cal St. Fullerton
1175  Jayson Petty              =  +0.76      287  |   -0.43 2130 |   +1.19  542 |   -6.55 2198 |  Central Mich.
1176  Anton Strelnikov          =  +0.76      195  |   +0.30 1379 |   +0.46 1125 |   +4.93 1144 |  Dartmouth
1177  Max Pikaar                =  +0.76      347  |   +1.64  386 |   -0.88 2546 |   +5.40 1103 |  Southern Ill.
1178  Jaquan Womack             =  +0.75      356  |   +0.46 1205 |   +0.29 1309 |   +3.18 1297 |  Towson
1179  Christopher Kirkpatrick   =  +0.75      289  |   +0.94  811 |   -0.19 1836 |   +1.94 1417 |  Princeton
1180  Jaxon Prunty              =  +0.75      185  |   +0.52 1150 |   +0.23 1395 |   -3.03 1868 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Kaia Isaac                =  +0.75      270  |   -1.08 2661 |   +1.83  192 |   -2.80 1847 |  Portland
1182  Evan Boisdur              =  +0.75      291  |   +0.39 1281 |   +0.35 1244 |   -0.52 1643 |  Abilene Christian
1183  Hayden Tibbits            =  +0.74      465  |   +1.49  472 |   -0.75 2414 |   +3.27 1291 |  St. Thomas (MN)
1184  Luke Gray                 =  +0.74      280  |   +0.41 1264 |   +0.33 1267 |   -3.23 1881 |  Oral Roberts
1185  Alier Maluk               =  +0.74      252  |   +1.73  347 |   -0.98 2621 |   +6.62  975 |  McNeese
1186  Tunde Vahlberg Fasasi     =  +0.74      356  |   +0.46 1209 |   +0.28 1327 |   +7.06  942 |  New Mexico
1187  Karl Poom                 =  +0.74      170  |   +0.90  842 |   -0.16 1807 |   -4.03 1965 |  North Dakota St.
1188  Ariik Mawien              =  +0.74      113  |   +0.68 1010 |   +0.05 1590 |   -1.92 1767 |  Northern Colo.
1189  Luka Savanovic            =  +0.74      114  |   +0.68 1011 |   +0.05 1592 |   +1.90 1420 |  Campbell
1190  Elijah Duval              =  +0.73      202  |   +0.91  835 |   -0.18 1829 |   +3.21 1295 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Kayvaun Mulready          =  +0.73      432  |   +1.61  404 |   -0.88 2545 |   +9.27  771 |  Georgetown
1192  Langston Redfield         =  +0.73      161  |   +0.61 1077 |   +0.12 1512 |   +4.97 1136 |  UC Irvine
1193  Elijah Price              =  +0.72      363  |   +1.39  522 |   -0.66 2341 |   +7.68  897 |  Nevada
1194  Gasper Kocevar            =  +0.72      128  |   -0.03 1714 |   +0.75  853 |   +4.96 1140 |  Howard
1195  Salim London              =  +0.72      415  |   +0.65 1048 |   +0.07 1581 |   +0.95 1507 |  UAB
1196  Tom House                 =  +0.72      358  |   +1.72  348 |   -1.01 2643 |   +6.94  951 |  Furman
1197  Andrew Osasuyi            =  +0.72      125  |   +0.08 1601 |   +0.63  941 |  +12.02  560 |  Georgia
1198  Daemar Kelly              =  +0.72      117  |   -0.20 1922 |   +0.92  728 |   -4.06 1969 |  Mercyhurst
1199  TreVaun Clark             =  +0.72      126  |   +0.05 1632 |   +0.67  918 |   +0.00 1600 |  UT Arlington
1200  Mari Jordan               =  +0.71      305  |   -0.38 2089 |   +1.09  604 |   -8.54 2380 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Rene D'Amelio             =  +0.71      193  |   -0.08 1783 |   +0.79  817 |   -2.16 1798 |  California Baptist
1202  Reese Miller              =  +0.71      297  |   -0.37 2081 |   +1.08  616 |   +6.72  966 |  UTEP
1203  Jeremy Elyzee             =  +0.71      358  |   +1.31  577 |   -0.60 2276 |   +1.55 1447 |  UAB
1204  Parker Friedrichsen       =  +0.71      150  |   +0.50 1163 |   +0.20 1420 |   +5.20 1122 |  Washington
1205  Bryson Lucas              =  +0.70      359  |   +2.18  205 |   -1.48 2948 |   +0.49 1561 |  FGCU
1206  KJ Cochran                =  +0.70      115  |   +1.30  582 |   -0.60 2266 |   +4.54 1188 |  Santa Clara
1207  Elijah Gertrude           =  +0.70      232  |   -0.11 1814 |   +0.81  811 |  +14.62  406 |  Virginia
1208  Cam Manyawu               =  +0.70      103  |   -0.39 2092 |   +1.09  612 |  +15.50  371 |  Iowa
1209  Dimitri Clerc             =  +0.70      112  |   -0.00 1680 |   +0.70  893 |   +6.33 1010 |  Massachusetts
1210  Dax Hall                  =  +0.70      232  |   +2.08  225 |   -1.39 2894 |   +8.65  816 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Mason Fuentes             =  +0.70      178  |   -0.06 1758 |   +0.75  851 |   -8.40 2360 |  Stetson
1212  Lathan Sommerville        =  +0.69      215  |   +1.28  592 |   -0.58 2259 |   +2.35 1376 |  Washington
1213  Caden Pierce              =  +0.69      294  |   +0.58 1104 |   +0.11 1522 |   +6.41  997 |  Purdue
1214  Demar Burton              =  +0.69      188  |   +0.33 1344 |   +0.36 1230 |  -10.73 2569 |  Eastern Ill.
1215  Elton James               =  +0.69      169  |   +0.50 1164 |   +0.19 1439 |   -0.51 1642 |  Ga. Southern
1216  Jaxson Ford               =  +0.69      198  |   +0.16 1528 |   +0.53 1049 |   -5.29 2084 |  East Texas A&M
1217  Quan Lax                  =  +0.68      222  |   +0.76  947 |   -0.08 1735 |   -3.71 1942 |  North Ala.
1218  Eoin Dillon               =  +0.68      226  |   -0.56 2236 |   +1.24  500 |   +1.07 1489 |  Belmont
1219  Aidan Hadaway             =  +0.68      162  |   -0.79 2443 |   +1.47  370 |   -1.24 1701 |  Green Bay
1220  Kany Musungay Tchanda     =  +0.68      141  |   +0.96  794 |   -0.28 1924 |   +0.14 1587 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Devin Vanterpool          =  +0.68      173  |   -0.63 2296 |   +1.31  463 |   +2.77 1334 |  Providence
1222  Milhan Charles            =  +0.67      139  |   +0.54 1132 |   +0.13 1499 |   +2.76 1335 |  Fla. Atlantic
1223  Oscar Goodman             =  +0.67      129  |   +0.69 1000 |   -0.02 1675 |  +11.93  567 |  Michigan
1224  Matt Bewley               =  +0.67      124  |   -0.58 2254 |   +1.25  494 |   -7.06 2235 |  LIU
1225  Akbar Waheed III          =  +0.67      109  |   -0.45 2151 |   +1.12  582 |   +9.95  715 |  St. Bonaventure
1226  Tim Franks                =  +0.67      328  |   +0.40 1279 |   +0.27 1345 |   +3.18 1296 |  St. Thomas (MN)
1227  Marin Petkov              =  +0.67      140  |   +0.16 1534 |   +0.51 1064 |   +5.15 1125 |  Ohio
1228  Arness Lawson             =  +0.67      188  |   +0.55 1121 |   +0.11 1521 |   +7.74  890 |  Duquesne
1229  Ronnie Harrison           =  +0.67      291  |   +0.53 1142 |   +0.14 1495 |   -1.99 1780 |  Washington St.
1230  Jamarion Davis-Fleming    =  +0.66      104  |   -0.88 2522 |   +1.54  336 |   +5.76 1067 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Augustus Gerhart          =  +0.66      243  |   +0.49 1177 |   +0.17 1454 |   +4.18 1218 |  Penn
1232  Devin Royal               =  +0.66      406  |   +0.27 1412 |   +0.39 1191 |   +5.91 1052 |  Villanova
1233  Alex Harper               =  +0.66      183  |   +0.89  846 |   -0.23 1886 |   -0.08 1605 |  Charleston So.
1234  Jaheem Webber             =  +0.66      250  |   +0.24 1444 |   +0.42 1172 |   +6.49  990 |  Southern Ill.
1235  Jaylen Thompson           =  +0.66      226  |   -0.67 2345 |   +1.33  445 |   +3.90 1244 |  Pacific
1236  Tyler Harris              =  +0.66      156  |   -0.67 2333 |   +1.32  449 |   +1.54 1448 |  UNLV
1237  Izaiah Day                =  +0.65      165  |   +1.22  621 |   -0.57 2244 |   -3.52 1916 |  Morehead St.
1238  Noah Lewis                =  +0.65      179  |   +0.53 1137 |   +0.12 1514 |   +9.75  736 |  Wright St.
1239  Bol Dengdit               =  +0.65      283  |   +0.15 1538 |   +0.50 1082 |   +5.34 1109 |  Hawaii
1240  Trey Williams Jr          =  +0.65      132  |   +0.36 1318 |   +0.29 1313 |   +0.92 1510 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Chendall Weaver           =  +0.65      209  |   +0.18 1495 |   +0.47 1115 |  +13.07  496 |  Houston
1242  Isaiah Lewis              =  +0.64      163  |   -0.10 1801 |   +0.74  863 |   -0.98 1678 |  A&M-Corpus Christi
1243  Brennan Miller            =  +0.64      257  |   +0.85  876 |   -0.21 1859 |   -2.18 1800 |  SIUE
1244  Jackson Keith             =  +0.64      246  |   +0.11 1576 |   +0.54 1041 |  +11.08  622 |  Davidson
1245  Caleb Hollenbeck          =  +0.64      233  |   +0.96  789 |   -0.32 1973 |   +6.71  968 |  Tennessee Tech
1246  Luke Rasmussen            =  +0.64      267  |   +0.09 1587 |   +0.55 1030 |   +4.22 1211 |  Marshall
1247  Sir Issac Herron          =  +0.64      108  |   +0.12 1562 |   +0.52 1060 |   +2.71 1339 |  Temple
1248  Kareem Stagg              =  +0.64      268  |   +1.92  281 |   -1.28 2835 |   +9.70  740 |  Georgia
1249  Julen Iturbe              =  +0.64      310  |   +0.46 1204 |   +0.18 1452 |   +1.06 1490 |  American
1250  Ben Oosterbaan            =  +0.64      196  |   -0.18 1899 |   +0.82  796 |   +8.16  844 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Mike Broxton jr           =  +0.64      129  |   +1.39  517 |   -0.75 2429 |   -0.91 1668 |  UTSA
1252  Will James, Jr.           =  +0.64      289  |   -0.29 2013 |   +0.93  722 |   +0.27 1576 |  Toledo
1253  Seydina N'Diaye           =  +0.64      226  |   -0.49 2176 |   +1.13  578 |   +3.82 1250 |  FIU
1254  Chidi Chiakwelu           =  +0.64      273  |   +0.35 1324 |   +0.28 1328 |   -3.67 1936 |  Presbyterian
1255  Kris Parker               =  +0.63      181  |   -1.09 2673 |   +1.73  229 |   +7.73  891 |  Kennesaw St.
1256  Owen Bronston, Jr.        =  +0.63      177  |   -0.20 1912 |   +0.83  792 |   -7.72 2309 |  Cleveland St.
1257  Baye Fall                 =  +0.63      166  |   +0.28 1404 |   +0.36 1237 |   +1.97 1414 |  Fresno St.
1258  Del Jones                 =  +0.63      123  |   -0.97 2582 |   +1.60  295 |   +9.74  739 |  Seton Hall
1259  Foday Sheriff             =  +0.63      229  |   +1.35  543 |   -0.72 2390 |   -8.49 2370 |  Chicago St.
1260  Buddy Hammer Jr.          =  +0.63      170  |   -0.05 1744 |   +0.68  908 |   +9.17  781 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Trevon Payton             =  +0.63      316  |   -0.99 2597 |   +1.62  285 |   -2.05 1787 |  Bradley
1262  Ben Shtolzberg            =  +0.63      179  |   +0.84  890 |   -0.21 1857 |  +15.82  350 |  Murray St.
1263  Josiah Cunningham         =  +0.63      246  |   +0.96  787 |   -0.33 1990 |   +7.98  868 |  Columbia
1264  Jayden Thomas             =  +0.63      217  |   -0.30 2024 |   +0.93  724 |   -4.84 2038 |  North Dakota
1265  Sam Orme                  =  +0.63      252  |   +0.13 1560 |   +0.50 1080 |  +14.15  434 |  Nebraska
1266  Scottie Hubbard           =  +0.62      119  |   +0.51 1159 |   +0.11 1523 |   +6.64  971 |  Old Dominion
1267  Nic Codie                 =  +0.62      180  |   -0.79 2436 |   +1.41  404 |   +8.91  796 |  SMU
1268  Dillon Watt               =  +0.62      303  |   +0.58 1102 |   +0.04 1604 |   -2.68 1836 |  Army West Point
1269  Lase Olalere              =  +0.62      261  |   -0.16 1877 |   +0.78  830 |   -0.61 1648 |  Charleston So.
1270  Adante’ Holiman           =  +0.62      295  |   +1.82  316 |   -1.20 2781 |   +5.47 1097 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Dayan Nessah              =  +0.62      280  |   +0.12 1567 |   +0.50 1081 |   +5.95 1047 |  Loyola Chicago
1272  Ali Assran                =  +0.61      152  |   -0.33 2041 |   +0.94  717 |   -4.88 2043 |  Cal Poly
1273  Gus Yalden                =  +0.61      152  |   +0.70  992 |   -0.09 1742 |   +5.29 1114 |  Vermont
1274  Elidjah Savane            =  +0.61      261  |   -0.78 2434 |   +1.39  414 |   -0.75 1660 |  Ga. Southern
1275  Dylan James               =  +0.61      318  |   -1.04 2629 |   +1.65  269 |  +14.99  389 |  George Washington
1276  Korbin Dixon              =  +0.60      117  |   -0.66 2325 |   +1.26  490 |   +0.01 1598 |  Elon
1277  Luke Skaljac              =  +0.60      278  |   +1.13  672 |   -0.52 2195 |   +5.31 1111 |  Miami (OH)
1278  Yoav Berman               =  +0.60      363  |   +0.67 1032 |   -0.06 1713 |   +7.23  934 |  Duquesne
1279  Trevon Lewis              =  +0.60      157  |   +0.00 1676 |   +0.60  979 |  -15.24 2862 |  Texas Southern
1280  Rashaud Marshall          =  +0.60      242  |   -0.39 2101 |   +0.99  677 |   -3.64 1933 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Kameron Foman             =  +0.59      278  |   +0.50 1160 |   +0.09 1555 |   -8.17 2349 |  Chicago St.
1282  Alton Hamilton IV         =  +0.59      302  |   +0.04 1640 |   +0.55 1031 |   -7.21 2254 |  Eastern Wash.
1283  Massamba Diop             =  +0.59      262  |   +1.29  583 |   -0.70 2374 |   +6.55  979 |  Gonzaga
1284  Dallas Washington         =  +0.59      177  |   +0.32 1352 |   +0.27 1346 |   -0.35 1629 |  UC Riverside
1285  Maruan Cicic              =  +0.59      153  |   +0.89  850 |   -0.30 1955 |   -0.63 1650 |  Green Bay
1286  Tianhao (Howie) Wu        =  +0.59      129  |   +0.18 1500 |   +0.40 1183 |  -15.26 2865 |  Mississippi Val.
1287  CADE.TYSON                =  +0.59      144  |   +1.21  624 |   -0.63 2300 |  +10.10  701 |  Minnesota
1288  Jameel Morris             =  +0.58      250  |   -0.11 1824 |   +0.70  896 |   -9.13 2427 |  Bethune-Cookman
1289  Rory Hawke                =  +0.58      108  |   +1.08  699 |   -0.50 2162 |  +11.65  586 |  Saint Mary's (CA)
1290  Mason Ritter              =  +0.58      289  |   +1.03  741 |   -0.44 2116 |   +6.26 1017 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Antoine Lorick III        =  +0.58      303  |   -0.04 1740 |   +0.63  957 |   -2.81 1851 |  Buffalo
1292  Isaiah Brown              =  +0.58      190  |   +0.01 1668 |   +0.58 1004 |   +2.53 1358 |  Howard
1293  Montana Wheeler           =  +0.58      178  |   +0.82  898 |   -0.25 1894 |   +3.42 1279 |  Kansas St.
1294  Eetu Heinonen             =  +0.58      139  |   +0.03 1651 |   +0.55 1034 |  +14.07  438 |  Davidson
1295  Torian Lee                =  +0.58      135  |   +0.16 1531 |   +0.42 1169 |   +4.77 1152 |  UC Irvine
1296  Maximo Adams              =  +0.58      323  |   -1.17 2737 |   +1.75  222 |   +4.59 1176 |  North Carolina
1297  Yonatan Levy              =  +0.57      271  |   +0.22 1463 |   +0.35 1245 |   +3.51 1269 |  Chattanooga
1298  Josh Smith                =  +0.57      250  |   +0.94  805 |   -0.37 2044 |   -4.62 2023 |  Southern Ind.
1299  Donovan Williams Jr.      =  +0.57      138  |   +1.25  608 |   -0.68 2352 |  +14.69  402 |  Georgia
1300  LJ Hackman                =  +0.57      271  |   +1.37  532 |   -0.80 2465 |   +2.45 1367 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Uriah Tenette             =  +0.57      368  |   +0.22 1462 |   +0.35 1253 |   +5.85 1056 |  New Mexico
1302  Gabe Weis                 =  +0.57      150  |   +0.36 1316 |   +0.21 1412 |   +3.00 1309 |  Western Ky.
1303  Caden Bell                =  +0.57      300  |   +1.09  691 |   -0.52 2196 |   -2.22 1804 |  UTRGV
1304  Kai Simpson               =  +0.57      325  |   +0.51 1158 |   +0.06 1589 |   -3.36 1897 |  Northwestern St.
1305  Joshua Obiora             =  +0.56      340  |   +1.09  693 |   -0.53 2197 |   -1.34 1708 |  Delaware St.
1306  Hank Alvey                =  +0.56      290  |   -0.10 1810 |   +0.66  921 |   -0.39 1633 |  Lehigh
1307  Taj Au-Duke               =  +0.56      380  |   -0.16 1878 |   +0.72  878 |   +7.78  889 |  St. Bonaventure
1308  Jalen Vazquez             =  +0.56      254  |   +1.03  735 |   -0.47 2141 |   +0.76 1529 |  Lehigh
1309  Zander Carter             =  +0.56      314  |   +1.04  728 |   -0.48 2146 |   +5.48 1096 |  Liberty
1310  Jasraj Gill               =  +0.56      331  |   +0.53 1146 |   +0.03 1621 |   -3.64 1932 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jamari Phillips           =  +0.55      275  |   -0.21 1932 |   +0.77  838 |   -1.64 1741 |  Washington St.
1312  BJ Ward                   =  +0.55      402  |   +0.35 1329 |   +0.20 1419 |   +2.33 1379 |  ETSU
1313  Evan Stinson              =  +0.55      201  |   -0.82 2463 |   +1.37  424 |   +5.00 1132 |  Stanford
1314  Gavin Gores               =  +0.55      234  |   -0.21 1934 |   +0.76  839 |  +10.02  708 |  Wyoming
1315  Anquan Boldin Jr.         =  +0.55      246  |   +0.55 1123 |   -0.01 1654 |   -7.31 2264 |  Stonehill
1316  Ty-Laur Johnson           =  +0.54      266  |   -0.90 2533 |   +1.44  389 |   +0.59 1551 |  Tennessee St.
1317  Jackson Holcombe          =  +0.54      358  |   -0.21 1937 |   +0.76  843 |   +2.92 1318 |  Utah
1318  Marcus Jackson            =  +0.54      181  |   -0.17 1885 |   +0.71  880 |   -6.39 2185 |  Mercyhurst
1319  Braelon Green             =  +0.54      317  |   -0.85 2492 |   +1.39  416 |   +2.14 1389 |  Eastern Mich.
1320  Christian Martin          =  +0.54      128  |   -0.34 2050 |   +0.88  757 |   +4.12 1225 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Trevian Carson            =  +0.54      131  |   -0.01 1692 |   +0.55 1028 |  +12.92  507 |  Cincinnati
1322  Kam Burton                =  +0.54      281  |   +1.51  460 |   -0.97 2613 |   -2.84 1853 |  La Salle
1323  Nate Malosa               =  +0.54      284  |   -1.21 2765 |   +1.75  221 |  -12.44 2689 |  Milwaukee
1324  Jack Browder              =  +0.54      193  |   +1.01  757 |   -0.47 2133 |   -0.03 1602 |  Campbell
1325  IJ Ezuma                  =  +0.54      104  |   -0.58 2246 |   +1.12  591 |   -6.14 2158 |  Bethune-Cookman
1326  Alliou Fall               =  +0.53      197  |   -0.46 2158 |   +1.00  671 |   +0.81 1523 |  Iona
1327  Tylis Jordan              =  +0.53      422  |   +1.68  368 |   -1.15 2747 |   +5.20 1123 |  Georgia Tech
1328  Bryce Heard               =  +0.53      269  |   -0.10 1811 |   +0.63  942 |   +8.97  789 |  Wichita St.
1329  Justin Houser             =  +0.53      226  |   -0.11 1815 |   +0.63  943 |   +0.60 1549 |  FGCU
1330  Dallas Hobbs              =  +0.53      221  |   +0.20 1482 |   +0.33 1273 |   +1.08 1488 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Isaac Celiscar            =  +0.52      258  |   -0.04 1733 |   +0.57 1012 |   +9.87  724 |  Baylor
1332  Jorke Aav                 =  +0.52      230  |   +0.15 1535 |   +0.37 1220 |   +0.37 1569 |  Longwood
1333  Jed Miller                =  +0.52      246  |   +0.64 1054 |   -0.12 1769 |   +0.90 1513 |  Montana St.
1334  Samson Reilly             =  +0.52      299  |   +2.20  201 |   -1.68 3044 |   -4.06 1970 |  Sacred Heart
1335  Josh Goodwin              =  +0.52      132  |   +0.24 1439 |   +0.28 1336 |   -0.56 1647 |  Northeastern
1336  Kamden McGilveary         =  +0.52      181  |   +0.50 1161 |   +0.02 1632 |   -5.66 2122 |  Ball St.
1337  Jaxson Terry              =  +0.52      140  |   +0.62 1065 |   -0.10 1755 |   +5.72 1069 |  Boston U.
1338  Myles Walker              =  +0.52      131  |   -0.20 1911 |   +0.71  881 |   +6.41  996 |  Nevada
1339  Alonzo Clawson-Smith      =  +0.51      236  |   +0.72  980 |   -0.21 1861 |   -7.34 2268 |  Southeast Mo. St.
1340  Jabez Jenkins             =  +0.51      288  |   -0.79 2441 |   +1.30  467 |   +2.78 1331 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Jordan Marsh              =  +0.51      201  |   +0.41 1261 |   +0.10 1543 |   +2.35 1377 |  Temple
1342  Jaden Alexander           =  +0.51      367  |   +0.71  987 |   -0.20 1842 |   +2.83 1326 |  CSU Bakersfield
1343  Trey Harris III           =  +0.51      185  |   +0.37 1308 |   +0.14 1491 |   -0.88 1665 |  Tarleton St.
1344  Axton Perry               =  +0.51      179  |   +0.69 1003 |   -0.18 1831 |   -4.96 2054 |  Southeast Mo. St.
1345  Makhan Diouf              =  +0.51      161  |   -0.18 1891 |   +0.68  903 |   -2.23 1805 |  Lindenwood
1346  Bradyn Hubbard            =  +0.51      243  |   +1.24  611 |   -0.73 2402 |   -2.69 1837 |  Little Rock
1347  Emmanuel Innocenti        =  +0.50      195  |   +0.49 1174 |   +0.01 1635 |   +7.71  892 |  Arizona St.
1348  Rytis Petraitis           =  +0.49      154  |   -0.10 1803 |   +0.59  989 |   +6.43  995 |  New Mexico
1349  Jacob Bascom              =  +0.49      173  |   -1.00 2600 |   +1.49  363 |   -5.54 2109 |  Central Mich.
1350  Jayden Johnson            =  +0.49      100  |   +1.23  616 |   -0.74 2407 |   +1.68 1438 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Tajuan Simpkins           =  +0.49      262  |   +1.48  477 |   -0.99 2629 |   +7.69  896 |  Mississippi St.
1352  David Torresani           =  +0.49      124  |   -1.14 2708 |   +1.62  286 |  +12.59  524 |  San Diego St.
1353  Saliou Niang              =  +0.48      318  |   +0.81  906 |   -0.34 1996 |  +16.06  336 |  LSU
1354  Will McClendon            =  +0.48      296  |   +1.23  618 |   -0.75 2424 |   +6.55  980 |  Pepperdine
1355  Tre Powell                =  +0.48      166  |   +1.33  567 |   -0.85 2518 |  -12.14 2668 |  Alabama St.
1356  Terrance Ford Jr.         =  +0.48      109  |   -1.11 2687 |   +1.58  307 |   -0.06 1603 |  UNLV
1357  Deywilk Tavarez           =  +0.48      138  |   +1.08  703 |   -0.60 2278 |   -4.34 1999 |  Hofstra
1358  Romari Robinson           =  +0.48      123  |   +0.34 1333 |   +0.13 1501 |   -3.57 1922 |  Sacramento St.
1359  Jayden Williams           =  +0.47      111  |   +0.17 1512 |   +0.30 1300 |  -15.17 2858 |  Jackson St.
1360  Manie Joses               =  +0.47      162  |   -0.85 2493 |   +1.32  452 |   +4.95 1142 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Orlando Lovejoy           =  +0.47      299  |   -0.01 1688 |   +0.48 1103 |   -1.41 1710 |  Green Bay
1362  Amael L'Etang             =  +0.47      310  |   -0.17 1881 |   +0.64  935 |   +4.63 1172 |  Dayton
1363  Luke Isaak                =  +0.47      109  |   -0.04 1737 |   +0.51 1070 |   +6.19 1023 |  UC Irvine
1364  Charles Johnston          =  +0.46      331  |   +1.63  389 |   -1.17 2762 |   +6.06 1037 |  Furman
1365  Izan Almansa              =  +0.46      238  |   -0.80 2452 |   +1.26  491 |   +3.88 1246 |  Gonzaga
1366  Noah Feddersen            =  +0.46      307  |   -0.77 2425 |   +1.23  511 |   +5.36 1107 |  Colorado
1367  Leo Ricketts              =  +0.46      301  |   -0.29 2012 |   +0.75  855 |   -8.50 2372 |  Loyola Maryland
1368  James Brown               =  +0.46      365  |   -0.10 1813 |   +0.56 1015 |   +1.33 1461 |  Howard
1369  Papa Amadou Kante         =  +0.45      211  |   +0.81  912 |   -0.35 2012 |   -2.04 1786 |  Little Rock
1370  Xavier Amos               =  +0.45      159  |   -0.28 1992 |   +0.73  873 |   +6.29 1015 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jaiun Simon               =  +0.45      129  |   -0.20 1914 |   +0.65  928 |   +7.82  885 |  Dayton
1372  Nyk Lewis                 =  +0.45      343  |   +1.12  676 |   -0.67 2347 |   +7.51  909 |  VCU
1373  Josiah Shackelford        =  +0.45      320  |   +1.55  436 |   -1.10 2709 |   +1.48 1452 |  Bowling Green
1374  Jeff Nwankwo              =  +0.45      315  |   -0.25 1969 |   +0.70  890 |   -3.41 1904 |  Youngstown St.
1375  Jabri Fitzpatrick         =  +0.45      282  |   +0.13 1558 |   +0.32 1280 |   +2.12 1392 |  Eastern Mich.
1376  James Morrow              =  +0.45      213  |   -0.00 1678 |   +0.45 1136 |  -11.10 2594 |  Jacksonville
1377  Nino Carter-Smith         =  +0.45      156  |   +0.17 1514 |   +0.28 1337 |   +1.57 1442 |  NIU
1378  Jay Rodgers               =  +0.45      107  |   +0.12 1563 |   +0.32 1278 |   +7.22  936 |  Penn St.
1379  Dontae Russo-Nance        =  +0.45      213  |   -0.66 2326 |   +1.11  593 |   +8.70  810 |  Pepperdine
1380  Danny Carbuccia           =  +0.45      319  |   -1.14 2719 |   +1.59  303 |   +2.70 1340 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Tyler King                =  +0.44      199  |   -1.53 2945 |   +1.97  149 |   +0.63 1542 |  SIUE
1382  Kareem Thomas             =  +0.44      121  |   -1.58 2968 |   +2.02  139 |  +13.47  473 |  Seton Hall
1383  Landon Clark              =  +0.44      274  |   +0.55 1124 |   -0.11 1762 |   +0.67 1538 |  Princeton
1384  Kanaan Carlyle            =  +0.44      405  |   +0.67 1031 |   -0.22 1878 |   -1.55 1730 |  Fla. Atlantic
1385  Quintero Barnett          =  +0.44      342  |   -0.15 1863 |   +0.59  991 |   -1.09 1688 |  Middle Tenn.
1386  Je'Shawn Stevenson        =  +0.44      406  |   +0.48 1179 |   -0.04 1693 |   +1.84 1428 |  North Texas
1387  Will Occomy               =  +0.44       99  |   -1.16 2727 |   +1.60  300 |   -3.43 1906 |  Robert Morris
1388  Xander Pintelon           =  +0.44      206  |   -0.04 1731 |   +0.48 1102 |   +9.75  734 |  Wake Forest
1389  Brandon Fussell           =  +0.43      164  |   +0.16 1527 |   +0.27 1340 |   +0.60 1547 |  Samford
1390  Vice Zanki                =  +0.43      109  |   +0.44 1232 |   -0.01 1660 |   -1.57 1736 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Owen Larson               =  +0.43      413  |   -0.20 1910 |   +0.62  958 |   +1.61 1441 |  Drake
1392  Harrison Beauchamp        =  +0.43      100  |   +0.66 1042 |   -0.23 1885 |   -5.49 2102 |  Central Ark.
1393  Kevon Vanderhorst         =  +0.43      448  |   -0.67 2343 |   +1.10  601 |   -0.63 1651 |  Iona
1394  Ognjen Stankovic          =  +0.43      307  |   +0.06 1619 |   +0.36 1232 |   -2.74 1844 |  Manhattan
1395  Jaylen Fenner             =  +0.42      393  |   -0.65 2321 |   +1.07  619 |   +3.16 1299 |  Louisiana Tech
1396  Dorian Finister           =  +0.42      241  |   -0.58 2249 |   +1.00  668 |   +5.79 1064 |  Charlotte
1397  TJ Power                  =  +0.42      401  |   +0.44 1238 |   -0.02 1668 |   +2.41 1371 |  Penn
1398  Frederik Erichsen         =  +0.41      247  |   -0.51 2190 |   +0.92  726 |   -3.72 1943 |  Radford
1399  Sam Wright                =  +0.41      308  |   +0.70  995 |   -0.29 1939 |   -1.95 1772 |  Colgate
1400  Jaylen Harrell            =  +0.41      338  |   +1.38  523 |   -0.97 2609 |   -3.74 1945 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Nick Petronio             =  +0.41      354  |   +0.78  933 |   -0.37 2034 |   +2.13 1390 |  Delaware
1402  Dominykas Daubaris        =  +0.41      164  |   +1.39  519 |   -0.98 2617 |  +10.59  660 |  California
1403  Dallas Gardner            =  +0.41      460  |   +0.41 1269 |   +0.01 1644 |   -1.96 1775 |  Ga. Southern
1404  Spencer Ahrens            =  +0.41      375  |   +1.44  494 |   -1.03 2660 |   +7.44  916 |  Boise St.
1405  Abdullah Ahmed            =  +0.41      197  |   -1.50 2931 |   +1.91  169 |   +0.98 1502 |  Massachusetts
1406  Uzziah Buntyn             =  +0.41      232  |   +0.28 1400 |   +0.13 1503 |   +2.11 1394 |  NIU
1407  Paulius Narvilas          =  +0.41      275  |   +0.75  958 |   -0.34 2000 |   -0.43 1638 |  VMI
1408  Federico Grani            =  +0.41      125  |   +0.05 1635 |   +0.36 1231 |   +9.29  768 |  New Mexico
1409  Dwayne Aristode           =  +0.41      210  |   +1.15  654 |   -0.75 2415 |   +5.69 1074 |  Oregon
1410  Ashton Reynolds           =  +0.41      193  |   -0.30 2023 |   +0.71  888 |   -7.87 2322 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Ryan Agarwal              =  +0.40      270  |   -0.17 1889 |   +0.57 1008 |   +4.31 1202 |  Loyola Chicago
1412  Kobe McDowell-White       =  +0.39      380  |   +0.94  812 |   -0.54 2220 |   +2.97 1314 |  Chattanooga
1413  Marqui Worthy             =  +0.39      305  |   +1.46  486 |   -1.07 2691 |   +3.93 1239 |  San Diego
1414  Boogie Fland              =  +0.39      122  |   +0.07 1618 |   +0.32 1276 |   +3.90 1243 |  Florida
1415  Martin Giant              =  +0.39      148  |   +0.91  830 |   -0.52 2193 |   -5.05 2064 |  UNC Greensboro
1416  Chad Cook                 =  +0.38      153  |   -1.34 2833 |   +1.72  231 |   +4.18 1217 |  Richmond
1417  Josiah Moore              =  +0.38      338  |   -0.27 1987 |   +0.65  929 |   +2.01 1404 |  Tulane
1418  Jaylen Alexander          =  +0.38      263  |   -1.08 2658 |   +1.46  378 |   +0.56 1553 |  Kansas St.
1419  Jevon Porter              =  +0.37      369  |   +0.77  939 |   -0.40 2070 |   +0.89 1514 |  LMU (CA)
1420  Luke Winkel               =  +0.37      317  |   +0.14 1551 |   +0.24 1388 |   -4.07 1971 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Rahmir Barno              =  +0.37      171  |   +1.24  610 |   -0.87 2539 |   -1.99 1778 |  UC San Diego
1422  Kordrick Turner           =  +0.37      230  |   -0.45 2149 |   +0.82  798 |   -2.57 1830 |  Northwestern St.
1423  Marvin Christie III       =  +0.37      121  |   +0.26 1414 |   +0.11 1531 |   -1.46 1715 |  Jacksonville St.
1424  Youssouf Singare          =  +0.37      219  |   -1.51 2940 |   +1.88  174 |  -14.60 2831 |  Wagner
1425  Angelo Brizzi             =  +0.36      146  |   +0.69 1005 |   -0.33 1981 |   +6.36 1005 |  North Carolina
1426  Jacob Meyer               =  +0.36      465  |   +0.10 1585 |   +0.27 1349 |   +0.99 1500 |  Georgia St.
1427  Max Majerle               =  +0.36      163  |   +1.33  559 |   -0.97 2614 |   -9.88 2499 |  Northern Ariz.
1428  Shane Blakeney            =  +0.36      140  |   +0.20 1478 |   +0.16 1470 |  +10.77  646 |  South Carolina
1429  Tayshawn Comer            =  +0.36      267  |   -0.80 2450 |   +1.16  560 |   +2.59 1354 |  Washington
1430  Cooper Schwieger          =  +0.35      192  |   -0.29 2010 |   +0.64  936 |  +10.86  639 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Novak Manojlovic          =  +0.35      134  |   -0.54 2218 |   +0.88  753 |   -3.58 1923 |  Manhattan
1432  Tahlan Pettway            =  +0.35      368  |   +1.14  660 |   -0.79 2456 |   +7.04  945 |  UNCW
1433  Will Shaver               =  +0.35      265  |   -0.14 1850 |   +0.48 1095 |   -0.92 1669 |  Samford
1434  Ne'quan Brown             =  +0.34      254  |   +1.38  526 |   -1.04 2669 |   -1.02 1681 |  Green Bay
1435  Troy Plumtree             =  +0.34      163  |   +2.11  219 |   -1.77 3070 |   -5.44 2097 |  Cal Poly
1436  Kamari Jones              =  +0.34      144  |   -0.03 1712 |   +0.37 1227 |  -10.06 2511 |  LIU
1437  Damarien Yates            =  +0.34      150  |   -0.68 2353 |   +1.02  648 |   -5.28 2080 |  North Ala.
1438  Jaden Daughtry            =  +0.34      279  |   +0.77  938 |   -0.44 2114 |   +5.30 1113 |  Stony Brook
1439  Jackson Williams          =  +0.33      140  |   -0.09 1792 |   +0.43 1159 |  +10.81  642 |  Duquesne
1440  Matai Baptiste            =  +0.33      206  |   +1.19  636 |   -0.86 2528 |   +4.28 1204 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  DeMarco Johnson           =  +0.33      106  |   +0.14 1549 |   +0.19 1435 |   +5.80 1063 |  Marshall
1442  Keegan Harvey             =  +0.33      336  |   -0.86 2497 |   +1.19  543 |   -4.40 2006 |  Bryant
1443  Mikehi Williams           =  +0.33      208  |   +0.65 1049 |   -0.32 1978 |   +2.42 1369 |  Cornell
1444  Yaroslav Nikonov          =  +0.33      335  |   +0.70  997 |   -0.37 2042 |   -2.33 1814 |  Portland St.
1445  Billy Smith               =  +0.33      307  |   +1.13  667 |   -0.81 2472 |   +0.84 1518 |  IU Indy
1446  Tony Williams             =  +0.33      294  |   +0.17 1513 |   +0.16 1469 |   +2.05 1399 |  Fairfield
1447  Jules Isebaert            =  +0.32      108  |   -0.57 2244 |   +0.90  745 |   -3.70 1939 |  UNI
1448  Chuck Love III            =  +0.32      191  |   +0.04 1641 |   +0.28 1334 |   -5.19 2075 |  Austin Peay
1449  Elhadji Diallo            =  +0.32      156  |   -1.42 2886 |   +1.74  225 |   -0.64 1653 |  UMass Lowell
1450  Josiah Sanders            =  +0.32      351  |   +0.97  783 |   -0.65 2329 |   +6.25 1019 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Isaiah Williams           =  +0.32      156  |   +0.09 1594 |   +0.23 1396 |   +6.52  985 |  Wright St.
1452  Ethan Lin                 =  +0.32      202  |   +1.13  666 |   -0.82 2482 |   +2.77 1333 |  Penn
1453  Eli Wilborn               =  +0.32      194  |   -1.37 2856 |   +1.69  256 |   -1.66 1743 |  Merrimack
1454  Lazar Milosevic           =  +0.31      267  |   +1.85  310 |   -1.53 2975 |   -0.56 1646 |  Longwood
1455  Rashund Washington Jr     =  +0.31      332  |   +0.36 1320 |   -0.05 1695 |   +6.50  988 |  UIC
1456  Adam Harakow              =  +0.31      258  |   -0.16 1873 |   +0.47 1114 |   +3.43 1275 |  Western Mich.
1457  Isaac Davis               =  +0.31      236  |   +0.28 1399 |   +0.03 1626 |   -0.16 1613 |  Utah Valley
1458  Jovan Jester Jr.          =  +0.31      280  |   +0.40 1275 |   -0.09 1743 |   +2.81 1328 |  UC Irvine
1459  Dominykas Pleta           =  +0.31      192  |   -0.29 2005 |   +0.59  985 |  +12.33  538 |  Iowa St.
1460  Christian Doerr           =  +0.30      246  |   -0.57 2243 |   +0.87  764 |   +4.22 1212 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Rickey Ballard            =  +0.30      391  |   +0.29 1393 |   +0.01 1636 |   -2.20 1803 |  Queens (NC)
1462  Jayden Pretty             =  +0.30      111  |   +0.03 1653 |   +0.27 1342 |   +0.76 1527 |  South Carolina St.
1463  Caleb Smith               =  +0.30      131  |   -0.13 1841 |   +0.42 1166 |   +2.46 1365 |  CSUN
1464  Ylan Esso Essis           =  +0.29      293  |   -0.03 1723 |   +0.33 1272 |   +4.37 1195 |  UC Davis
1465  Connor Dubsky             =  +0.29      265  |   +1.43  499 |   -1.14 2737 |   -5.28 2082 |  UNC Asheville
1466  Amir Taylor               =  +0.29      250  |   +0.17 1517 |   +0.12 1513 |   +3.67 1259 |  Kennesaw St.
1467  Kylan Howze               =  +0.29      234  |   -0.20 1920 |   +0.49 1093 |   +5.59 1082 |  Old Dominion
1468  Brendan Coyle             =  +0.28      429  |   +0.23 1454 |   +0.05 1594 |   +3.69 1257 |  Siena
1469  Michael Walz              =  +0.28      232  |   +0.20 1483 |   +0.09 1560 |   +5.62 1079 |  Charlotte
1470  Filip Borovicanin         =  +0.28      387  |   -0.31 2031 |   +0.59  988 |   +6.92  953 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jaen Chatman              =  +0.28       99  |   +0.44 1236 |   -0.16 1804 |  +10.49  671 |  Rhode Island
1472  Camden Heide              =  +0.28      313  |   +1.05  717 |   -0.77 2445 |   +8.82  805 |  South Carolina
1473  Bradley Floyd             =  +0.27      258  |   -0.74 2393 |   +1.01  655 |   -3.25 1883 |  Austin Peay
1474  Aleksa Dimitrijevic       =  +0.27      113  |   +0.17 1519 |   +0.11 1532 |   +8.54  823 |  Tulsa
1475  Terry McMorris            =  +0.26      237  |   -0.68 2352 |   +0.94  714 |   +2.03 1402 |  San Diego
1476  Davian Williams           =  +0.26      226  |   +0.01 1666 |   +0.26 1361 |  -18.08 2992 |  Prairie View
1477  Matt Dann                 =  +0.26      138  |   -0.20 1916 |   +0.46 1123 |   -3.10 1874 |  Sam Houston
1478  Cameron Hiatt             =  +0.26      253  |   +0.76  948 |   -0.50 2176 |   -1.13 1691 |  Dartmouth
1479  Oskar Stumer              =  +0.26      339  |   +0.68 1008 |   -0.43 2101 |   -3.68 1938 |  Denver
1480  Travis Perry              =  +0.26      149  |   +0.37 1307 |   -0.11 1767 |   +7.04  944 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Eternity Eguagie          =  +0.26      242  |   +1.23  617 |   -0.97 2611 |   +3.56 1265 |  Rice
1482  Alexander Leeth           =  +0.26      153  |   -0.27 1983 |   +0.52 1055 |   +1.18 1475 |  Rice
1483  Caleb Steger              =  +0.26      117  |   +0.61 1075 |   -0.35 2007 |  +11.28  606 |  Texas St.
1484  Kaseem Watson             =  +0.26      330  |   +0.04 1642 |   +0.22 1406 |   +0.58 1552 |  East Carolina
1485  Benicio Leons             =  +0.25      235  |   +0.06 1623 |   +0.19 1433 |   -7.15 2246 |  Stonehill
1486  Iliam Fevry               =  +0.25      218  |   +0.93  819 |   -0.68 2351 |   +0.98 1504 |  South Dakota
1487  Preston Turner            =  +0.25      139  |   -1.12 2700 |   +1.38  421 |   -1.49 1721 |  UTSA
1488  Hamad Mousa               =  +0.25      287  |   +0.95  802 |   -0.70 2371 |   -8.01 2335 |  Cal Poly
1489  Dennis Parker, Jr.        =  +0.25      124  |   +0.79  922 |   -0.54 2217 |   +7.85  883 |  Kansas
1490  Tucker Anderson           =  +0.25      195  |   +0.31 1361 |   -0.07 1715 |   -3.25 1882 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Julius Halaifonua         =  +0.24      280  |   +0.68 1015 |   -0.43 2110 |  +11.13  619 |  Oklahoma St.
1492  Lenny Anigbata            =  +0.24      321  |   +0.44 1235 |   -0.20 1841 |   +2.38 1375 |  Chattanooga
1493  Jason Fontenet II         =  +0.24      331  |   +0.23 1452 |   +0.01 1638 |   +9.06  784 |  Rhode Island
1494  BRAXTON.STACKER           =  +0.24      113  |   +0.07 1614 |   +0.17 1460 |   -9.16 2430 |  UNC Greensboro
1495  Eric Parnell              =  +0.23      123  |   +0.69  999 |   -0.46 2126 |   +3.37 1284 |  Georgia St.
1496  Kaden Tate                =  +0.23      173  |   -1.48 2921 |   +1.71  242 |   -6.20 2170 |  North Dakota St.
1497  Kyrone Alexander          =  +0.23      404  |   +0.03 1648 |   +0.20 1425 |   +3.72 1256 |  Boston U.
1498  Erich Harding             =  +0.23      181  |   -1.63 2991 |   +1.86  182 |   +2.69 1342 |  Marshall
1499  Makhi Leach               =  +0.23      332  |   +1.52  451 |   -1.29 2850 |   +1.20 1472 |  Bowling Green
1500  Luca Ace-Nasteski         =  +0.23      159  |   -0.61 2284 |   +0.84  785 |   -7.54 2287 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Aidan Rice                =  +0.22      250  |   +0.45 1215 |   -0.23 1881 |   -1.82 1757 |  UC Riverside
1502  Dylan Bordon              =  +0.22      449  |   -0.77 2428 |   +1.00  666 |   +1.16 1478 |  San Francisco
1503  Jhett Carter              =  +0.22      243  |   +0.74  969 |   -0.51 2186 |   -1.86 1761 |  Wofford
1504  Tiernan Stynes            =  +0.22      277  |   +1.39  516 |   -1.17 2765 |   +2.66 1345 |  Cal St. Fullerton
1505  Josh Ward                 =  +0.22      344  |   +0.58 1106 |   -0.35 2013 |   +1.48 1453 |  Cal St. Fullerton
1506  Christian Alston          =  +0.22      185  |   +1.21  627 |   -0.99 2625 |   +0.75 1531 |  Tennessee St.
1507  Jaeden Roberts            =  +0.22      247  |   +0.42 1249 |   -0.20 1846 |   -6.28 2176 |  Western Caro.
1508  Jelani Hamilton           =  +0.22      298  |   +1.18  641 |   -0.96 2604 |   -2.28 1812 |  Fla. Atlantic
1509  Pace Prosser              =  +0.22      538  |   +1.24  612 |   -1.02 2653 |   +3.47 1274 |  Siena
1510  Bryce Cofield             =  +0.22      315  |   -0.39 2093 |   +0.61  971 |   +2.18 1383 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Julian Greer              =  +0.22      113  |   -0.04 1730 |   +0.26 1364 |  -19.33 3033 |  Southern U.
1512  Isaiah Abraham            =  +0.22      303  |   +0.09 1591 |   +0.13 1508 |   +1.93 1418 |  Kansas St.
1513  Elijah Garner             =  +0.22      201  |   +0.78  936 |   -0.56 2238 |   -9.35 2453 |  Idaho St.
1514  Owen Verna                =  +0.21       99  |   -0.03 1719 |   +0.25 1375 |   +9.68  742 |  Saint Joseph's
1515  Emmanuel Stephen          =  +0.21      118  |   +0.71  983 |   -0.50 2175 |   +1.85 1425 |  CSUN
1516  Zach Clemence             =  +0.21      234  |   +0.07 1615 |   +0.14 1483 |   +9.49  754 |  Texas A&M
1517  Dusan Makitan             =  +0.21      332  |   +1.04  729 |   -0.82 2490 |   +3.95 1238 |  Ohio
1518  Mason Jones               =  +0.21      284  |   -1.53 2946 |   +1.74  226 |   -5.97 2141 |  Ball St.
1519  Timoty van der Knaap      =  +0.21      219  |   -0.92 2550 |   +1.13  574 |   -2.80 1849 |  Bradley
1520  Gavin Ripp                =  +0.21      337  |   +0.07 1616 |   +0.14 1485 |   +3.76 1254 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  K.J. Windham              =  +0.21      292  |   +0.21 1471 |   -0.00 1650 |   +5.99 1045 |  James Madison
1522  Ashley Sims, II           =  +0.21      322  |   -0.44 2141 |   +0.65  930 |   -9.96 2507 |  Southeastern La.
1523  Oliver Junker             =  +0.20      136  |   +0.08 1607 |   +0.13 1507 |   -4.11 1975 |  North Dakota St.
1524  Elias Obenyah             =  +0.20      169  |   -0.40 2113 |   +0.60  975 |   +5.44 1100 |  Stanford
1525  Nathan Kirk               =  +0.20      214  |   +0.65 1050 |   -0.45 2119 |   -0.38 1632 |  Iona
1526  Jayden Ndjigue            =  +0.20      132  |   -0.67 2335 |   +0.87  761 |   -1.25 1702 |  Massachusetts
1527  Jazz Gardner              =  +0.20      152  |   -0.95 2567 |   +1.14  569 |   +6.33 1012 |  Saint Mary's (CA)
1528  Victor Valdes             =  +0.20      332  |   -0.03 1710 |   +0.22 1398 |   +2.00 1406 |  Georgia Tech
1529  Martin Minarovjech        =  +0.19      103  |   -0.20 1923 |   +0.40 1187 |   +2.86 1323 |  Lamar University
1530  Sebastian Mack            =  +0.19      302  |   +0.45 1225 |   -0.25 1904 |   -0.28 1625 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jasai Miles               =  +0.19      377  |   -0.24 1964 |   +0.44 1150 |   +0.52 1559 |  LMU (CA)
1532  Antonio Dorn              =  +0.19      116  |   +0.39 1291 |   -0.20 1843 |   +8.85  804 |  Wake Forest
1533  Isaiah Wilks              =  +0.19      179  |   -0.20 1917 |   +0.39 1202 |   -8.53 2376 |  Louisiana
1534  Brady MacAdams            =  +0.18      108  |   -0.52 2204 |   +0.71  887 |   -1.54 1728 |  Marist
1535  Jackson Hicke             =  +0.18      369  |   -0.14 1849 |   +0.32 1284 |   +0.01 1599 |  Princeton
1536  Cameron Elwer             =  +0.18      290  |   +0.86  866 |   -0.68 2361 |   +6.49  989 |  Furman
1537  Isaiah Mbeng              =  +0.18      228  |   -0.35 2065 |   +0.53 1043 |   -3.25 1884 |  Elon
1538  Taj Glover                =  +0.18      124  |   +0.08 1603 |   +0.10 1549 |   -4.18 1984 |  Sacramento St.
1539  Andrew Hilman             =  +0.18      341  |   +0.02 1655 |   +0.15 1474 |   +0.61 1544 |  San Francisco
1540  Dean Shepherd             =  +0.18      149  |   -0.04 1727 |   +0.21 1409 |   +0.83 1521 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Javon Perry               =  +0.18      120  |   -0.24 1959 |   +0.42 1174 |   +9.35  764 |  Rhode Island
1542  Matt Mayock               =  +0.17      309  |   +0.99  765 |   -0.82 2485 |   -0.14 1609 |  American
1543  Eren Banks                =  +0.17      179  |   +0.37 1305 |   -0.20 1847 |   +0.00 1601 |  App State
1544  Issac Williamson          =  +0.17      204  |   -1.14 2711 |   +1.31  458 |   -1.17 1698 |  UNLV
1545  Frank Oguche              =  +0.17      216  |   +0.57 1108 |   -0.40 2073 |   +4.60 1174 |  Charlotte
1546  Curtis Williams Jr.       =  +0.17      299  |   -0.47 2164 |   +0.64  934 |  +10.17  694 |  High Point
1547  Ponce James               =  +0.17      258  |   -1.38 2865 |   +1.55  331 |   +1.88 1423 |  N.C. A&T
1548  Ricky Liburd              =  +0.17      240  |   +0.30 1377 |   -0.13 1781 |   +5.57 1085 |  Michigan
1549  Reid Ducharme             =  +0.17      397  |   +1.22  622 |   -1.05 2678 |   +3.42 1278 |  Siena
1550  Ethan Taylor              =  +0.17      158  |   +0.83  897 |   -0.66 2336 |  +10.67  655 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Wyatt DeGraaf             =  +0.17      113  |   +0.06 1624 |   +0.11 1527 |   +0.66 1539 |  Brown
1552  Evan Ashe                 =  +0.16      187  |   -0.12 1831 |   +0.28 1331 |   -3.18 1877 |  Binghamton
1553  Lazar Djokovic            =  +0.16      323  |   -0.25 1971 |   +0.41 1177 |   +7.13  940 |  VCU
1554  Daniel Ogunyemi           =  +0.16      268  |   +0.40 1273 |   -0.24 1890 |   -5.15 2071 |  Yale
1555  Ryan Blount               =  +0.16      279  |   -0.06 1765 |   +0.22 1399 |   +0.61 1546 |  Tulane
1556  Cal Liston                =  +0.16      118  |   +0.35 1325 |   -0.19 1840 |   -0.19 1616 |  VMI
1557  Antoine Hurns             =  +0.16      168  |   -0.17 1888 |   +0.33 1269 |   +2.15 1387 |  N.C. A&T
1558  Jason Asemota             =  +0.16      110  |   -0.16 1874 |   +0.31 1287 |   +6.80  961 |  UCF
1559  Josh Reed                 =  +0.15      359  |   +0.04 1646 |   +0.12 1519 |   +4.37 1194 |  Penn St.
1560  Isaiah Watts              =  +0.15      260  |   -0.11 1822 |   +0.26 1353 |   -3.65 1934 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Belal Sohaib              =  +0.15      100  |   -1.06 2644 |   +1.21  523 |   -1.93 1768 |  SIUE
1562  Marvin McGhee IV          =  +0.15      196  |   +0.73  978 |   -0.58 2254 |   +8.09  852 |  UC Santa Barbara
1563  Chandler Jackson          =  +0.15      318  |   +1.00  761 |   -0.86 2523 |  -11.95 2657 |  Milwaukee
1564  Darius Washington III     =  +0.15      322  |   +0.32 1353 |   -0.17 1818 |   -3.31 1891 |  Coastal Carolina
1565  Bryce Quinet              =  +0.15      402  |   +0.64 1053 |   -0.50 2168 |   -0.15 1610 |  Evansville
1566  Heri Bukinga              =  +0.14      126  |   -1.15 2721 |   +1.29  475 |   -7.98 2333 |  Omaha
1567  RJ.YOUNG                  =  +0.14      122  |   -0.67 2344 |   +0.82  806 |   -3.63 1931 |  Central Ark.
1568  Evan Haywood              =  +0.14      365  |   +0.87  858 |   -0.73 2393 |   +4.97 1137 |  Pepperdine
1569  BB.WASHINGTON             =  +0.14      193  |   +0.03 1652 |   +0.12 1518 |   +2.93 1317 |  FGCU
1570  Isaiah Malone             =  +0.14      161  |   +0.63 1058 |   -0.49 2156 |   +3.09 1303 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jasiah Jervis             =  +0.14      314  |   -0.54 2224 |   +0.68  904 |  +11.20  610 |  Michigan St.
1572  Louis OKeefe              =  +0.14      146  |   -0.81 2458 |   +0.95  710 |   +0.80 1525 |  Princeton
1573  Josh Irving               =  +0.14      177  |   -0.72 2377 |   +0.85  777 |  +13.78  451 |  Texas A&M
1574  Tyler Lundblade           =  +0.13      226  |   -0.59 2264 |   +0.73  874 |   +8.14  846 |  Tennessee
1575  Zion Ibekwe               =  +0.13      104  |   +0.51 1156 |   -0.38 2053 |   -2.72 1841 |  Hampton
1576  Douglas Langford          =  +0.13      222  |   +0.18 1499 |   -0.05 1702 |   +5.71 1070 |  Columbia
1577  Bryson Wilson             =  +0.13      133  |   -0.39 2100 |   +0.52 1058 |   -4.81 2034 |  Saint Peter's
1578  Abijah Franklin           =  +0.13      295  |   +0.76  950 |   -0.63 2311 |   +5.92 1049 |  Furman
1579  Jaden Tengan              =  +0.13      334  |   +1.59  414 |   -1.46 2940 |   -6.50 2194 |  Long Beach St.
1580  Drew Fuquay               =  +0.12      193  |   -1.05 2636 |   +1.17  549 |   -3.14 1876 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Elijah Parker             =  +0.12      198  |   +0.09 1593 |   +0.03 1612 |   -5.68 2124 |  Central Conn. St.
1582  Elijah Hulsewe            =  +0.12      111  |   +0.41 1262 |   -0.29 1936 |   +5.92 1051 |  UCF
1583  Obinna Ekezie Jr.         =  +0.12      181  |   -0.17 1883 |   +0.29 1311 |   +4.77 1153 |  Louisville
1584  Carlos Varela             =  +0.12      252  |   -1.28 2800 |   +1.40  407 |   -7.16 2247 |  UMBC
1585  Josh Ahayere              =  +0.12      337  |   +0.39 1286 |   -0.27 1917 |   -3.19 1878 |  Colgate
1586  KC Ugwuakazi              =  +0.12      248  |   -1.08 2663 |   +1.20  528 |   -8.87 2407 |  Robert Morris
1587  Diing Maiwen              =  +0.12      165  |   -0.55 2233 |   +0.67  914 |   -8.37 2359 |  FDU
1588  Tristan Thompson          =  +0.12      347  |   -0.62 2289 |   +0.74  865 |   -3.07 1869 |  Coastal Carolina
1589  Luke Jack                 =  +0.11      164  |   -0.50 2184 |   +0.61  970 |   -6.20 2169 |  Lipscomb
1590  Jarne Elouna Eyenga       =  +0.11      146  |   +1.35  544 |   -1.24 2811 |   -0.31 1626 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Abdou Toure               =  +0.11      169  |   +0.37 1312 |   -0.26 1911 |  +12.68  521 |  Arkansas
1592  Ashton Simmons            =  +0.10      122  |   +0.77  942 |   -0.67 2344 |   +2.93 1316 |  SFA
1593  Drae Vasser               =  +0.10      186  |   +0.46 1206 |   -0.36 2024 |   -2.80 1848 |  Eastern Ky.
1594  Ose Okojie                =  +0.10      179  |   -0.48 2174 |   +0.58  994 |   +1.73 1434 |  Howard
1595  Isaiah Howard             =  +0.10      382  |   -0.01 1687 |   +0.11 1537 |   -4.10 1974 |  Grambling
1596  Cooper Noard              =  +0.10      363  |   +1.03  740 |   -0.93 2577 |   -1.51 1725 |  Samford
1597  Colton Watson             =  +0.09      108  |   -0.53 2212 |   +0.62  961 |   -2.58 1832 |  Lehigh
1598  Chris Mubiru              =  +0.09      320  |   +1.31  573 |   -1.22 2798 |   +3.83 1248 |  Houston Christian
1599  Bradey Henige             =  +0.09      289  |   +0.96  795 |   -0.86 2531 |   +0.06 1591 |  Fresno St.
1600  Justin Moore              =  +0.09      322  |   -0.13 1840 |   +0.22 1404 |   -6.76 2214 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Terron Garrett            =  +0.09      301  |   +0.39 1289 |   -0.30 1952 |   +4.70 1162 |  Valparaiso
1602  Ayden Johnson             =  +0.09      353  |   +0.30 1378 |   -0.21 1860 |   -3.54 1920 |  Merrimack
1603  Tylon Chatman             =  +0.09      242  |   -0.92 2553 |   +1.01  657 |   -5.08 2067 |  UNC Asheville
1604  Sean Jones                =  +0.09      409  |   +0.31 1363 |   -0.22 1877 |   -1.55 1732 |  Toledo
1605  Dillon Tingler            =  +0.08      206  |   -0.69 2359 |   +0.77  833 |   -2.13 1795 |  Drexel
1606  Ruey Ruey                 =  +0.08      301  |   +0.44 1227 |   -0.36 2026 |   -1.94 1770 |  Niagara
1607  Fynn Schott               =  +0.08      158  |   +1.00  763 |   -0.92 2569 |   +0.71 1535 |  Utah
1608  Elijah Saunders           =  +0.08      173  |   +0.77  940 |   -0.69 2368 |   +2.52 1360 |  Providence
1609  Phat Phat Brooks          =  +0.08      345  |   +0.78  928 |   -0.70 2376 |   -8.07 2346 |  Central Mich.
1610  Jacoby Hill               =  +0.08      280  |   -0.43 2132 |   +0.51 1076 |   +4.58 1178 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  William Whorton           =  +0.08      121  |   +0.45 1221 |   -0.37 2043 |   +0.67 1537 |  Memphis
1612  Ramel Bethea              =  +0.08       99  |   -0.61 2279 |   +0.69  899 |   -7.72 2308 |  The Citadel
1613  Aliou Maiga               =  +0.08      122  |   +0.26 1421 |   -0.18 1828 |   +7.48  912 |  Arkansas St.
1614  Sammie Yeanay             =  +0.08      272  |   -0.29 2009 |   +0.36 1229 |   +9.77  732 |  California
1615  Rashawn Tibby             =  +0.07      105  |   -0.05 1750 |   +0.12 1509 |   -4.93 2049 |  Central Conn. St.
1616  Alonzo Dodd               =  +0.07      310  |   +0.87  862 |   -0.80 2458 |   -7.93 2326 |  East Texas A&M
1617  Owen Mackay               =  +0.07      358  |   -0.05 1743 |   +0.12 1516 |   -6.59 2202 |  Utah Tech
1618  Victory Onuetu            =  +0.07      126  |   -1.51 2936 |   +1.58  309 |   +4.90 1147 |  Wisconsin
1619  Darius Bivins             =  +0.07      360  |   +0.41 1266 |   -0.34 1994 |   +5.67 1075 |  Saint Mary's (CA)
1620  Colt Langdon              =  +0.07      149  |   +0.29 1397 |   -0.22 1866 |   +3.24 1293 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Baboucarr Njie            =  +0.06      166  |   +0.09 1598 |   -0.02 1674 |   +1.11 1482 |  Temple
1622  Austin Williford          =  +0.06      263  |   -1.05 2638 |   +1.11  592 |   +8.67  814 |  Saint Joseph's
1623  Grant Best                =  +0.06      385  |   -0.13 1839 |   +0.18 1444 |   +1.98 1413 |  Air Force
1624  Josiah Parker             =  +0.06      260  |   +0.91  833 |   -0.85 2520 |   +6.96  949 |  Georgetown
1625  Ryan Burbach              =  +0.05      169  |   -0.29 2014 |   +0.35 1250 |   +1.56 1446 |  Cornell
1626  Edward Onyia              =  +0.05      191  |   -0.61 2280 |   +0.66  919 |   -4.34 1998 |  Marist
1627  LaDricus Pittman          =  +0.05      338  |   +0.42 1256 |   -0.37 2035 |   -2.36 1816 |  Drexel
1628  Abou Magassa              =  +0.05      168  |   +0.85  881 |   -0.80 2464 |   -6.19 2167 |  UNC Asheville
1629  Adrame Diongue            =  +0.05      143  |   -1.04 2628 |   +1.08  613 |   -5.35 2090 |  New Mexico St.
1630  Jeremy Lorenz             =  +0.05      384  |   +0.58 1095 |   -0.54 2211 |   +2.34 1378 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Taye Moore                =  +0.04      205  |   -0.71 2374 |   +0.75  845 |   -7.61 2294 |  Western Ill.
1632  Bryce Ruglass Dortch      =  +0.04      152  |   -0.15 1864 |   +0.19 1434 |   +8.32  831 |  Notre Dame
1633  Izaiah Pasha              =  +0.04      241  |   -0.15 1871 |   +0.20 1429 |   +6.13 1029 |  Duquesne
1634  Michelangelo Oberti       =  +0.04      286  |   +1.35  547 |   -1.31 2854 |   +2.98 1312 |  Boston U.
1635  Connor Teasley            =  +0.04      108  |   -0.14 1856 |   +0.18 1449 |  -12.51 2691 |  Bethune-Cookman
1636  Jake West                 =  +0.04      372  |   +0.79  923 |   -0.75 2422 |   -3.65 1935 |  Northwestern
1637  Dwayne Pierce             =  +0.03      351  |   +0.47 1200 |   -0.43 2109 |   -5.16 2073 |  Grambling
1638  Michael Madueme           =  +0.03      174  |   -1.47 2918 |   +1.50  353 |   +4.17 1219 |  Columbia
1639  Carter Bjerke             =  +0.03      387  |   +0.34 1336 |   -0.31 1962 |   +2.82 1327 |  St. Thomas (MN)
1640  Nes Emeneke               =  +0.03      173  |   -0.27 1985 |   +0.29 1307 |   +1.98 1412 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Trap Johnson              =  +0.03      293  |   -0.60 2274 |   +0.63  953 |   -1.55 1729 |  VMI
1642  Shaun Wysocki             =  +0.02      422  |   +0.84  887 |   -0.81 2480 |   -4.15 1981 |  Denver
1643  Madison Durr              =  +0.02      314  |   -0.53 2215 |   +0.56 1020 |   -9.81 2494 |  Monmouth
1644  Parker Seithel            =  +0.02      171  |   +0.13 1557 |   -0.11 1761 |   -7.02 2233 |  Lindenwood
1645  Anthony Smith lll         =  +0.02      334  |   +2.54  124 |   -2.52 3212 |   -7.23 2256 |  Winthrop
1646  Tyler Behrend             =  +0.02      195  |   +0.16 1524 |   -0.14 1787 |   +8.50  825 |  Grand Canyon
1647  Blake Nettles             =  +0.02      164  |   +0.08 1599 |   -0.07 1718 |  -14.61 2832 |  Jackson St.
1648  Gasper Skorjanc           =  +0.01      247  |   -1.65 2998 |   +1.66  266 |   -8.87 2409 |  East Texas A&M
1649  Mike Price                =  +0.01      317  |   +0.44 1233 |   -0.43 2108 |  -11.11 2595 |  Chicago St.
1650  Ty'Reek Coleman           =  +0.01      183  |   +0.09 1597 |   -0.08 1732 |  +10.70  653 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Dalton Scantlebury        =  +0.01      146  |   -0.07 1778 |   +0.08 1565 |   +2.17 1385 |  Penn
1652  Tyrin Jones               =  +0.00      357  |   +0.96  788 |   -0.96 2601 |   -1.22 1700 |  UNLV
1653  Ethan Simmon              =  +0.00      229  |   -1.02 2620 |   +1.03  645 |   +4.90 1148 |  Stony Brook
1654  Isaac Dye                 =  +0.00      298  |   +1.23  614 |   -1.23 2806 |   -2.27 1809 |  Abilene Christian
1655  Christian Green           =  -0.00      233  |   -0.55 2227 |   +0.55 1035 |   +0.32 1572 |  SFA
1656  Liam McChesney            =  -0.00      242  |   +0.70  996 |   -0.70 2373 |   -3.46 1911 |  Manhattan
1657  Zsombor Maronka           =  -0.01      119  |   +1.01  755 |   -1.01 2650 |  +11.00  628 |  St. John's (NY)
1658  Evan Mahaffey             =  -0.01      271  |   -0.50 2185 |   +0.49 1087 |   +6.51  986 |  Akron
1659  Julian Bowie              =  -0.01      220  |   +0.84  884 |   -0.85 2513 |   +4.40 1192 |  Boise St.
1660  Alon Michaeli             =  -0.01      146  |   -0.53 2209 |   +0.52 1059 |   +5.70 1071 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Ryan Zan                  =  -0.01      363  |   -0.33 2048 |   +0.32 1279 |   -2.43 1818 |  New Hampshire
1662  Ethan Croley              =  -0.01      292  |   +0.90  840 |   -0.92 2570 |   -3.70 1940 |  Jacksonville St.
1663  Jotham Nweke              =  -0.02      138  |   +0.06 1622 |   -0.08 1727 |   +4.24 1209 |  Old Dominion
1664  Trent Middleton Jr.       =  -0.02      215  |   -0.03 1709 |   +0.01 1642 |   -5.40 2096 |  Louisiana
1665  Tristan Hankins           =  -0.02      365  |   +0.54 1136 |   -0.56 2228 |   -3.87 1954 |  UT Arlington
1666  JoJo Wallace              =  -0.02      219  |   +0.26 1418 |   -0.28 1927 |   -2.66 1835 |  Sacred Heart
1667  Jacob McFarland           =  -0.02      113  |   -0.11 1816 |   +0.09 1561 |   +2.14 1388 |  Pacific
1668  RJ Smith                  =  -0.02      235  |   -1.14 2716 |   +1.12  587 |   +8.03  863 |  UC Santa Barbara
1669  Dayton Forsythe           =  -0.02      165  |   +0.30 1381 |   -0.32 1976 |   +6.54  981 |  Oklahoma
1670  Jean Lafleur              =  -0.02      110  |   -0.40 2109 |   +0.37 1216 |  -17.81 2980 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Zack Davidson             =  -0.02      234  |   -0.01 1699 |   -0.01 1659 |   +4.13 1222 |  Hawaii
1672  Paul Jones III            =  -0.02      272  |   -0.39 2107 |   +0.37 1217 |   +4.93 1145 |  James Madison
1673  RJ Greer                  =  -0.02      153  |   +0.75  955 |   -0.78 2446 |   -3.50 1915 |  UNC Greensboro
1674  Kayden Allen              =  -0.03      167  |   +0.33 1341 |   -0.36 2015 |   +1.57 1443 |  Georgia Tech
1675  Justin Johnson            =  -0.03      293  |   -0.89 2527 |   +0.86  772 |  -10.52 2544 |  LIU
1676  Jaren Curtis              =  -0.03      123  |   +0.55 1128 |   -0.58 2252 |  -13.25 2743 |  Wagner
1677  DJ Sandi                  =  -0.03      134  |   -0.74 2392 |   +0.71  886 |   -1.49 1720 |  American
1678  Brycen Blaine             =  -0.03      390  |   -0.79 2448 |   +0.76  842 |   -0.41 1636 |  East Carolina
1679  McCaden Adams             =  -0.03      353  |   +0.96  791 |   -0.99 2626 |   -5.91 2139 |  Long Beach St.
1680  Justin Bolis              =  -0.03      277  |   +0.17 1520 |   -0.20 1845 |   -8.05 2342 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jefferson McLamb          =  -0.03      236  |   -0.19 1905 |   +0.15 1471 |   -4.42 2009 |  Charleston So.
1682  Aleix Sempere             =  -0.04      244  |   +0.25 1430 |   -0.29 1937 |   -8.87 2408 |  West Ga.
1683  Jason Singleton           =  -0.04      260  |   -0.11 1818 |   +0.07 1579 |   -7.71 2306 |  Harvard
1684  Ryan Hunt                 =  -0.04      137  |   +0.35 1328 |   -0.39 2061 |  +10.25  686 |  TCU
1685  Bryson Cokley             =  -0.04      298  |   +1.00  762 |   -1.04 2672 |   -4.29 1995 |  Elon
1686  Tan Yildizoglu            =  -0.04      303  |   -0.59 2263 |   +0.55 1026 |   +3.30 1289 |  Siena
1687  Krisnan-Cole Ioane        =  -0.04      248  |   -0.60 2267 |   +0.55 1024 |  -11.11 2596 |  UIW
1688  Courtland Muldrew         =  -0.04      114  |   -0.31 2033 |   +0.27 1347 |  +10.09  702 |  Georgia Tech
1689  BJ Omot                   =  -0.04      180  |   -0.33 2046 |   +0.28 1324 |   -3.80 1949 |  CSUN
1690  Frederik Jellum           =  -0.05      104  |   +0.79  921 |   -0.84 2498 |   +4.67 1165 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Ayuba Bryant Jr.          =  -0.05      331  |   -0.66 2327 |   +0.62  965 |   -4.55 2019 |  North Florida
1692  Mason Lee                 =  -0.05      304  |   +0.32 1350 |   -0.37 2039 |   -1.46 1713 |  North Florida
1693  Oliver Kullamäe           =  -0.05      184  |   +0.31 1365 |   -0.36 2019 |   +4.09 1228 |  San Jose St.
1694  Cole Crissman             =  -0.05      105  |   -0.63 2293 |   +0.58  999 |   -3.02 1867 |  Ga. Southern
1695  Fabian Flores             =  -0.05      208  |   -1.04 2632 |   +0.99  675 |   +8.24  835 |  DePaul
1696  Felipe Minzer             =  -0.05      283  |   -1.25 2783 |   +1.20  530 |   -7.22 2255 |  Austin Peay
1697  Malik Ferguson            =  -0.05      221  |   -0.52 2197 |   +0.46 1118 |  -18.13 2994 |  Southern U.
1698  Emondrek Erkins-Ford      =  -0.06      215  |   -0.16 1875 |   +0.10 1540 |   +1.22 1470 |  Western Ky.
1699  Jordan Ellerbee           =  -0.06      225  |   -0.49 2177 |   +0.43 1151 |   +5.56 1086 |  Butler
1700  Kyle Waltz                =  -0.06      207  |   +0.33 1337 |   -0.39 2067 |   +3.39 1281 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Luka Skoric               =  -0.06      171  |   -0.83 2475 |   +0.77  834 |   +7.70  893 |  San Diego St.
1702  Linus Holmstrom           =  -0.06      281  |   +0.09 1596 |   -0.15 1794 |   -4.96 2053 |  Youngstown St.
1703  Alex Atkinson             =  -0.06      165  |   -1.60 2978 |   +1.54  338 |   +2.16 1386 |  Towson
1704  Diego Garavaglia          =  -0.06      108  |   +0.87  863 |   -0.93 2578 |   +9.97  712 |  Rutgers
1705  Beckett Currie            =  -0.06      368  |   +0.35 1323 |   -0.42 2093 |   -4.89 2045 |  Lafayette
1706  Kota Suttle Jr.           =  -0.07      125  |   -0.15 1867 |   +0.08 1562 |   -2.19 1801 |  UNLV
1707  Trevor Polite             =  -0.07      147  |   +1.77  332 |   -1.84 3094 |   -2.20 1802 |  NIU
1708  Landon Williams           =  -0.07      243  |   +0.52 1149 |   -0.59 2261 |   -1.75 1752 |  Dartmouth
1709  Kaleb Popotte             =  -0.07      127  |   -1.18 2738 |   +1.10  597 |  -13.95 2784 |  Chicago St.
1710  Cameron Jackson           =  -0.07      221  |   +0.47 1197 |   -0.54 2215 |   -4.35 2000 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Chris Uwayo Jr            =  -0.07      175  |   -0.81 2461 |   +0.74  860 |   -1.14 1696 |  UTRGV
1712  Marcis Ponder             =  -0.07      277  |   +0.15 1542 |   -0.22 1870 |   +8.00  866 |  Florida St.
1713  Jacob Zhu                 =  -0.07      215  |   +0.49 1172 |   -0.57 2242 |   -6.16 2161 |  Western Caro.
1714  Keshawn Fisher            =  -0.08      389  |   +1.91  285 |   -1.98 3139 |   -8.74 2396 |  Winthrop
1715  Krystian Lewis            =  -0.08      459  |   +0.17 1511 |   -0.25 1898 |   +1.25 1467 |  Tulane
1716  Bryson Bahl               =  -0.08      101  |   -0.09 1793 |   +0.01 1634 |   +0.27 1575 |  Drake
1717  Armandas Bancevicius      =  -0.08      158  |   +0.27 1406 |   -0.35 2011 |   -1.80 1754 |  UT Martin
1718  Wei Lin                   =  -0.08      198  |   -0.27 1986 |   +0.18 1446 |   +5.07 1129 |  Oregon
1719  Peyton White              =  -0.09      247  |   +0.23 1455 |   -0.32 1972 |   +6.48  992 |  Nevada
1720  Eian Elmer                =  -0.09      235  |   -0.30 2025 |   +0.22 1408 |   +4.76 1154 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Caleb McAbee              =  -0.09      115  |   -0.29 2003 |   +0.20 1431 |   -4.92 2046 |  Campbell
1722  Liam Koelsch              =  -0.09      157  |   +0.59 1089 |   -0.68 2355 |   -3.90 1957 |  Northeastern
1723  Victor Yimga Moukouri     =  -0.09      154  |   +0.40 1278 |   -0.49 2157 |   -3.08 1871 |  Abilene Christian
1724  David Thomas              =  -0.09      414  |   +0.76  949 |   -0.86 2522 |   +0.18 1582 |  Georgia St.
1725  Ogbe Uagboe               =  -0.10      192  |   -0.58 2250 |   +0.48 1099 |   -9.52 2470 |  Cleveland St.
1726  Jase Butler               =  -0.10      445  |   +1.58  418 |   -1.68 3046 |   +0.98 1503 |  Colorado St.
1727  Trevor Roe                =  -0.10      409  |   -0.12 1833 |   +0.02 1629 |   -8.61 2386 |  Le Moyne
1728  Sawyer Dotson             =  -0.10      192  |   -0.04 1729 |   -0.07 1716 |   -7.74 2310 |  Lipscomb
1729  A'lahn Sumler             =  -0.10      374  |   +0.29 1396 |   -0.39 2062 |  +10.06  704 |  Pittsburgh
1730  Howie Keene               =  -0.11      214  |   -0.27 1984 |   +0.16 1468 |   -2.08 1789 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jake Holmes               =  -0.11      179  |   +0.56 1116 |   -0.67 2349 |   -6.02 2148 |  UC San Diego
1732  DANIEL.JAMES              =  -0.11      180  |   -0.64 2305 |   +0.53 1052 |   -4.67 2024 |  Central Conn. St.
1733  CJ Geathers               =  -0.11      187  |   +1.82  315 |   -1.93 3126 |   +6.03 1042 |  Arkansas St.
1734  Sayon Keita               =  -0.11      271  |   -0.10 1805 |   -0.01 1664 |   +1.69 1437 |  North Carolina
1735  Jalen Lyn                 =  -0.12      256  |   +1.03  736 |   -1.14 2743 |   -4.30 1996 |  Little Rock
1736  KK Robinson               =  -0.12      132  |   -0.22 1942 |   +0.10 1545 |   -7.28 2262 |  New Mexico St.
1737  Desmond Kent Jr.          =  -0.12      190  |   +0.20 1480 |   -0.32 1971 |   -5.97 2144 |  A&M-Corpus Christi
1738  Ty Robinson               =  -0.12      281  |   +0.49 1171 |   -0.61 2286 |   -4.86 2040 |  Central Ark.
1739  Max Garcia-Plata          =  -0.12      138  |   -0.26 1976 |   +0.14 1490 |  -11.35 2611 |  UIW
1740  Kenyon DeMuynck           =  -0.12      264  |   +0.29 1392 |   -0.41 2084 |  -10.28 2531 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Lucas Toukam              =  -0.12      310  |   +0.26 1426 |   -0.38 2046 |  -10.96 2589 |  Northern Ariz.
1742  Samuel Mbingazo           =  -0.12      132  |   -0.05 1748 |   -0.07 1721 |  -12.76 2709 |  Jacksonville
1743  Amire Robinson            =  -0.12      105  |   -0.07 1776 |   -0.05 1699 |   -7.18 2249 |  Oral Roberts
1744  Sheridan Sharp            =  -0.12      272  |   -0.65 2320 |   +0.53 1050 |  -10.14 2521 |  Nicholls
1745  Jacob Hogarth             =  -0.13      180  |   -0.03 1724 |   -0.09 1741 |   +4.10 1226 |  James Madison
1746  Bowyn Beatty              =  -0.13      135  |   +0.67 1025 |   -0.80 2460 |   -6.68 2207 |  La Salle
1747  Malik Abdullahi           =  -0.13      216  |   -0.37 2078 |   +0.24 1380 |   -0.61 1649 |  Princeton
1748  Declan Wucherpfennig      =  -0.13      288  |   -1.45 2902 |   +1.32  453 |   +3.43 1276 |  Fairfield
1749  Dellquan Warren           =  -0.13      300  |   +0.16 1533 |   -0.28 1932 |   +4.59 1177 |  McNeese
1750  Blake Forrest             =  -0.13      293  |   -0.55 2229 |   +0.42 1170 |   -3.77 1948 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Jackson Cooper            =  -0.13      342  |   +0.16 1522 |   -0.29 1942 |   -6.55 2197 |  Indiana St.
1752  Mitchell Taylor           =  -0.13      254  |   -0.97 2579 |   +0.84  788 |   -6.15 2159 |  South Carolina St.
1753  Melian Martinez           =  -0.13      148  |   -0.53 2214 |   +0.40 1190 |  -11.62 2631 |  Bethune-Cookman
1754  Chad Moodie               =  -0.13      283  |   -0.28 1994 |   +0.14 1484 |   -0.84 1663 |  App State
1755  Ryan Kalambay             =  -0.14      160  |   -1.39 2867 |   +1.25  497 |   +4.98 1134 |  St. Bonaventure
1756  Quentin Duncan            =  -0.14      169  |   -0.49 2180 |   +0.35 1241 |   -8.52 2373 |  NJIT
1757  Takai Simpkins            =  -0.14      383  |   +1.68  370 |   -1.82 3089 |   -7.44 2277 |  Lipscomb
1758  Josh Hayes                =  -0.15      212  |   -1.31 2814 |   +1.16  558 |   -2.85 1856 |  Tarleton St.
1759  Erwann Bussing            =  -0.15      158  |   -0.50 2182 |   +0.35 1249 |   -5.35 2089 |  UAlbany
1760  Andy Sigiscar             =  -0.15      201  |   -0.90 2535 |   +0.75  849 |   -0.20 1619 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Justin McBride            =  -0.15      113  |   +0.38 1297 |   -0.53 2202 |   +5.55 1087 |  Kentucky
1762  Kade Sebastian            =  -0.15      146  |   +0.35 1330 |   -0.50 2172 |   -3.01 1865 |  American
1763  David Gomez               =  -0.15      108  |   +0.18 1502 |   -0.34 1993 |   +6.16 1027 |  Colorado
1764  Caleb Jones               =  -0.15      448  |   +1.62  399 |   -1.77 3071 |   -4.47 2011 |  Queens (NC)
1765  Jovani Ruff               =  -0.15      164  |   -1.52 2941 |   +1.37  425 |   +5.84 1058 |  California
1766  Max Alexander             =  -0.15      337  |   +0.92  826 |   -1.08 2700 |   +2.88 1321 |  Houston Christian
1767  Amari McCottry            =  -0.16      337  |   -0.84 2482 |   +0.68  906 |   +6.87  956 |  Saint Louis
1768  Youssouf Traore           =  -0.16      205  |   +1.03  739 |   -1.19 2770 |   +4.93 1143 |  UTEP
1769  Quinton Perkins II        =  -0.16      394  |   -0.03 1716 |   -0.13 1782 |   -7.92 2325 |  Mercer
1770  Sam Walters               =  -0.16      222  |   +0.47 1199 |   -0.63 2306 |   -4.97 2056 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Nikola Janicic            =  -0.16      197  |   -1.06 2647 |   +0.90  744 |   +0.02 1597 |  UT Martin
1772  Kaden Cooper              =  -0.16      212  |   -0.29 2006 |   +0.12 1511 |   +0.74 1532 |  East Carolina
1773  Lincoln Goodwin           =  -0.17      377  |   +1.63  394 |   -1.80 3078 |   +3.40 1280 |  Kansas City
1774  Sentinel Moore            =  -0.17      234  |   -0.53 2211 |   +0.36 1236 |   -3.76 1946 |  Campbell
1775  Kelvin Amoako             =  -0.17      246  |   -0.13 1838 |   -0.05 1697 |   -5.72 2129 |  Youngstown St.
1776  Bryson Wheatfall          =  -0.18      134  |   -0.73 2388 |   +0.55 1021 |   -5.65 2120 |  A&M-Corpus Christi
1777  Quentin Heady             =  -0.18      132  |   +1.29  589 |   -1.46 2943 |   -9.87 2498 |  Bethune-Cookman
1778  Jordan Stiemke            =  -0.18      379  |   +0.47 1193 |   -0.65 2323 |   -4.11 1976 |  Jacksonville St.
1779  Cade Kelderman            =  -0.18      420  |   +0.45 1217 |   -0.63 2304 |   -1.68 1745 |  South Dakota
1780  Chase Cormier             =  -0.18      251  |   -0.41 2121 |   +0.23 1394 |   -9.11 2425 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Joshua Osayanrhion        =  -0.18      177  |   -0.25 1968 |   +0.07 1584 |   -4.40 2007 |  Queens (NC)
1782  Jack Payne                =  -0.18      345  |   -0.03 1717 |   -0.15 1798 |   -6.17 2163 |  Long Beach St.
1783  Keyshawn Mitchell         =  -0.18      336  |   -0.15 1866 |   -0.03 1687 |   -2.50 1825 |  Iona
1784  Brock McClure             =  -0.18      118  |   +0.50 1165 |   -0.69 2362 |   +2.99 1311 |  Southern Ill.
1785  Bailey Nunn               =  -0.18      238  |   -0.29 2008 |   +0.10 1542 |   +1.25 1466 |  Cal St. Fullerton
1786  Cam Thrower               =  -0.18      180  |   -0.21 1929 |   +0.02 1630 |   -4.97 2057 |  Elon
1787  Colby Duggan              =  -0.18      268  |   -0.71 2372 |   +0.52 1056 |   +8.96  790 |  Boston College
1788  Brandon Ivery             =  -0.19      113  |   -0.67 2332 |   +0.48 1101 |   -1.71 1749 |  N.C. A&T
1789  Lazerek Houston           =  -0.19      360  |   +0.98  776 |   -1.17 2763 |   -4.76 2029 |  Washington St.
1790  Marcus Whitlock           =  -0.19      245  |   +0.74  966 |   -0.93 2580 |   -2.50 1826 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Ethan Potter              =  -0.19      359  |   +0.06 1620 |   -0.26 1908 |   -7.63 2296 |  Utah Tech
1792  Boden Williams            =  -0.20      352  |   +0.48 1182 |   -0.68 2350 |   -5.68 2125 |  Oral Roberts
1793  Noah Cleveland            =  -0.20      244  |   -1.26 2787 |   +1.06  622 |   -0.10 1607 |  Illinois St.
1794  Jay Tyler                 =  -0.20      225  |   -0.06 1768 |   -0.14 1783 |   +0.54 1557 |  Louisiana Tech
1795  Donavin Young             =  -0.20      110  |   -0.18 1898 |   -0.02 1670 |   +3.35 1286 |  Stanford
1796  Jaidyn Coon               =  -0.20      118  |   -0.17 1880 |   -0.04 1688 |  +10.79  644 |  Iowa
1797  Ousmane Ndour             =  -0.20      216  |   -0.35 2063 |   +0.15 1480 |   -0.16 1614 |  North Texas
1798  Trashaun Combs-Pierce     =  -0.21      117  |   -0.80 2451 |   +0.60  982 |   -4.13 1979 |  Louisiana Tech
1799  Jacob Beccles             =  -0.21      239  |   -0.79 2445 |   +0.59  992 |   +2.68 1343 |  Cornell
1800  Rodrigo Farias            =  -0.21      128  |   -0.24 1954 |   +0.03 1619 |   -6.92 2227 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Gus Etchison              =  -0.21      294  |   +0.53 1141 |   -0.74 2404 |   -1.14 1695 |  IU Indy
1802  Markus Maxwell-Grimes     =  -0.21      117  |   +0.43 1243 |   -0.64 2316 |  -10.66 2559 |  Mercyhurst
1803  Quinn Costello            =  -0.21      283  |   +1.01  753 |   -1.22 2800 |   +4.69 1163 |  Michigan
1804  MJ Thomas                 =  -0.21      162  |   +0.17 1515 |   -0.38 2052 |   -2.56 1829 |  UNLV
1805  Amir Lindsey              =  -0.21      314  |   -0.14 1851 |   -0.08 1726 |   +6.11 1034 |  Fordham
1806  Alex Charlotin            =  -0.22      100  |   -0.53 2207 |   +0.31 1292 |   -1.99 1779 |  Marshall
1807  Myles Mayfield            =  -0.22      387  |   -0.24 1956 |   +0.02 1631 |   -7.54 2288 |  UNC Asheville
1808  Pharrel Payne             =  -0.22      356  |   +0.28 1401 |   -0.50 2169 |   +2.78 1332 |  Maryland
1809  Luca Soroa Schaller       =  -0.22      418  |   -0.01 1697 |   -0.21 1855 |   -9.08 2422 |  Bucknell
1810  Mikah Ballew              =  -0.22      301  |   +0.19 1493 |   -0.41 2083 |   -1.56 1733 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Ryan Lafferty             =  -0.22      153  |   -0.47 2163 |   +0.24 1379 |   -3.55 1921 |  Idaho
1812  Marcus McDonald           =  -0.22      188  |   -0.08 1782 |   -0.15 1791 |  -10.67 2560 |  LSU New Orleans
1813  Nehemiah Lawrence         =  -0.22      107  |   -0.85 2494 |   +0.63  952 |  -12.76 2708 |  Hampton
1814  Dezdrick Lindsay          =  -0.23      175  |   +0.64 1056 |   -0.86 2530 |   -2.36 1817 |  Kansas St.
1815  Dace Pleasant             =  -0.23      225  |   -1.55 2956 |   +1.32  450 |   -9.04 2420 |  Omaha
1816  Almar Atlason             =  -0.23      278  |   +0.88  854 |   -1.11 2715 |   +3.81 1251 |  Miami (OH)
1817  Stevie Elam               =  -0.23      269  |   +0.15 1543 |   -0.38 2054 |   +2.91 1320 |  Miami (OH)
1818  Tolu Samuels              =  -0.23      115  |   +0.20 1484 |   -0.43 2107 |   +2.03 1403 |  NIU
1819  Trey Campbell             =  -0.23      444  |   -0.04 1735 |   -0.19 1838 |   +1.51 1450 |  Utah
1820  Edwin Daniel              =  -0.24      119  |   -1.29 2802 |   +1.05  630 |   +1.33 1460 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Chase Martin              =  -0.24      237  |   -0.21 1927 |   -0.03 1682 |   -4.19 1986 |  Oral Roberts
1822  Cam'Ron Fletcher          =  -0.24      272  |   -0.35 2066 |   +0.12 1520 |  +11.00  626 |  High Point
1823  Semetri (TT) Carr         =  -0.24      263  |   +0.28 1398 |   -0.52 2194 |   +7.66  900 |  California
1824  Charlie Dimmock           =  -0.24      114  |   -0.14 1854 |   -0.10 1758 |   -6.96 2230 |  Denver
1825  JaVaughn Hannah           =  -0.25      333  |   +0.67 1023 |   -0.92 2572 |   +3.43 1277 |  San Jose St.
1826  Sami Pissis               =  -0.25      258  |   +0.55 1125 |   -0.80 2462 |   -6.40 2187 |  Alabama A&M
1827  Trevor Manhertz           =  -0.25      162  |   +0.52 1148 |   -0.77 2444 |  +12.94  505 |  Indiana
1828  Manasseh Stackhouse       =  -0.25      247  |   -0.15 1869 |   -0.10 1752 |   +0.31 1573 |  IU Indy
1829  Sasha Savkov              =  -0.25      354  |   -0.36 2070 |   +0.11 1534 |   +0.60 1550 |  UT Martin
1830  Karter Knox               =  -0.25      346  |   -0.18 1895 |   -0.07 1722 |   +1.96 1416 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Mikhail Dulkay            =  -0.25      215  |   -1.41 2881 |   +1.16  559 |   -7.13 2243 |  Louisiana
1832  Junjie Wang               =  -0.26      306  |   -0.99 2593 |   +0.73  866 |   -0.07 1604 |  Massachusetts
1833  RChaun King               =  -0.26      206  |   +0.78  934 |   -1.03 2665 |  -19.58 3040 |  Southern U.
1834  Ahmad Henderson II        =  -0.26      240  |   -1.65 3000 |   +1.39  417 |   +5.36 1105 |  UIC
1835  Spence Wewe               =  -0.26      138  |   -0.11 1823 |   -0.15 1795 |  -10.25 2527 |  Hofstra
1836  Patrick Tivnan Jr.        =  -0.26      170  |   +0.03 1649 |   -0.30 1947 |   +1.97 1415 |  Dartmouth
1837  Kedrick Curtis            =  -0.26      385  |   +1.01  752 |   -1.28 2834 |   -5.84 2135 |  Sacred Heart
1838  Jordan Pyke               =  -0.26      336  |   +0.47 1194 |   -0.73 2403 |   +6.67  969 |  Arkansas St.
1839  Jalen Langsy              =  -0.26      369  |   +0.53 1139 |   -0.80 2461 |   -3.61 1926 |  South Alabama
1840  Samuel Nosakhare          =  -0.27      271  |   +0.07 1610 |   -0.34 1998 |  -12.81 2714 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Trey Beamer               =  -0.27      364  |   -0.27 1988 |   +0.01 1643 |   +0.66 1540 |  FIU
1842  Maf Ndiaye                =  -0.27      101  |   -0.51 2192 |   +0.24 1378 |   -5.99 2146 |  North Ala.
1843  Makuei Riek               =  -0.27      319  |   -1.03 2622 |   +0.76  840 |   +0.03 1596 |  Evansville
1844  Peteris Pinnis            =  -0.27      154  |   +0.47 1191 |   -0.74 2409 |  +10.25  685 |  Oregon St.
1845  Colin Hardrick            =  -0.27      232  |   +0.76  951 |   -1.03 2668 |   -1.03 1684 |  NIU
1846  Mantas Kocanas            =  -0.27      104  |   +0.10 1580 |   -0.38 2047 |   +4.24 1208 |  California
1847  Jayshayne Woodard         =  -0.27      137  |   +0.00 1677 |   -0.27 1920 |   -2.45 1819 |  East Carolina
1848  Mohamed Sankhe            =  -0.27      151  |   -0.64 2306 |   +0.37 1225 |   -5.02 2063 |  Washington St.
1849  Jack Graham               =  -0.28      298  |   -0.74 2395 |   +0.46 1121 |   -4.70 2026 |  Marist
1850  Jake Davis                =  -0.28      154  |   -1.24 2778 |   +0.96  698 |   -8.78 2399 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Cole McCormick            =  -0.28      241  |   +1.04  726 |   -1.32 2862 |   -5.46 2099 |  Central Ark.
1852  Tanner Hayhurst           =  -0.28      285  |   -1.09 2668 |   +0.81  813 |   +0.84 1516 |  Western Mich.
1853  Hassan Washington         =  -0.28      198  |   -0.47 2168 |   +0.19 1438 |   -4.80 2033 |  Grambling
1854  AJ Abrams                 =  -0.29      247  |   -0.62 2288 |   +0.33 1266 |  -21.08 3085 |  Mississippi Val.
1855  Malik Messina-Moore       =  -0.29      332  |   +0.55 1122 |   -0.84 2503 |   +0.43 1567 |  Illinois St.
1856  Jacobe Whitted            =  -0.29      201  |   +0.48 1189 |   -0.76 2439 |   -6.47 2191 |  North Ala.
1857  Fallou Diagne             =  -0.29      119  |   -0.07 1773 |   -0.22 1876 |   -8.31 2354 |  Southern Miss.
1858  Owen Kelly                =  -0.29      344  |   -0.21 1930 |   -0.09 1738 |   -5.49 2104 |  Lafayette
1859  Alessandro Perotti        =  -0.30      208  |   -0.78 2432 |   +0.48 1097 |   -8.68 2393 |  USC Upstate
1860  Gioacchino Panzini        =  -0.30      133  |   -0.67 2346 |   +0.38 1211 |   +0.90 1512 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Mynor Strong              =  -0.30      417  |   -0.33 2042 |   +0.03 1620 |   -1.97 1776 |  Toledo
1862  Peyton Smith              =  -0.30      234  |   -0.55 2230 |   +0.25 1365 |   -0.17 1615 |  Fairfield
1863  Deke Cooper Jr            =  -0.30      184  |   +0.23 1458 |   -0.53 2199 |   -1.94 1771 |  Army West Point
1864  Greg Jones                =  -0.30      240  |   +0.38 1296 |   -0.68 2354 |   -2.74 1843 |  American
1865  Seven Spurlock            =  -0.30      154  |   +0.33 1342 |   -0.63 2303 |   +0.61 1545 |  Oregon
1866  Josiah Johnson            =  -0.30      226  |   -1.08 2655 |   +0.78  829 |   +1.06 1492 |  UC Irvine
1867  MJ Russell                =  -0.30      259  |   +0.12 1568 |   -0.42 2096 |   -0.38 1630 |  SFA
1868  Quinn Gibson              =  -0.30      233  |   +0.89  847 |   -1.19 2774 |   +0.65 1541 |  Cornell
1869  Assane Diop               =  -0.30      387  |   +0.59 1085 |   -0.90 2558 |   +2.41 1372 |  Kansas City
1870  Demetrius Lilley          =  -0.30      311  |   +0.05 1630 |   -0.36 2017 |   -2.80 1850 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Timo George               =  -0.31      276  |   -0.37 2073 |   +0.06 1586 |   -5.68 2123 |  Portland
1872  Josh Lowe                 =  -0.31      266  |   +0.54 1134 |   -0.84 2508 |   -7.35 2269 |  Eastern Ky.
1873  Osiris Grady              =  -0.31      229  |   -0.61 2282 |   +0.31 1294 |   -7.33 2266 |  Sacramento St.
1874  Chace Watley              =  -0.31      386  |   +0.44 1228 |   -0.75 2423 |   -5.86 2137 |  Wofford
1875  Aleksander Pachucki       =  -0.31      432  |   +0.04 1643 |   -0.35 2004 |   -9.43 2462 |  Bucknell
1876  Xavier Booker             =  -0.31      193  |   -0.14 1859 |   -0.16 1811 |   +9.27  772 |  UCLA
1877  Ilia Ermakov              =  -0.31      358  |   +0.27 1413 |   -0.57 2247 |   +6.52  984 |  St. Bonaventure
1878  Khalon Hudson             =  -0.31      152  |   -0.13 1842 |   -0.18 1827 |   -7.71 2307 |  Presbyterian
1879  Tyrone Riley IV           =  -0.31      102  |   +1.13  668 |   -1.44 2926 |  +12.93  506 |  Oregon
1880  Collin O'Connor           =  -0.31      123  |   -0.14 1861 |   -0.17 1813 |   +1.70 1436 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Mert Kocagozoglu          =  -0.31      134  |   +0.80  915 |   -1.12 2721 |   -7.98 2332 |  Bucknell
1882  Benjamin Thornbrue        =  -0.32      236  |   -0.38 2086 |   +0.07 1585 |   -4.75 2027 |  Bradley
1883  B.B. Knight               =  -0.32      115  |   -1.05 2637 |   +0.73  870 |   -3.45 1908 |  UTRGV
1884  Andrej Shoshkikj          =  -0.32      232  |   +0.59 1093 |   -0.91 2565 |   +4.57 1180 |  South Fla.
1885  Caleb Walker              =  -0.32      421  |   +0.60 1079 |   -0.93 2579 |   +1.17 1476 |  Air Force
1886  Elijah Brooks             =  -0.33      224  |   -0.42 2127 |   +0.09 1551 |   -1.89 1764 |  FGCU
1887  Dylan Benner              =  -0.33      192  |   -0.15 1870 |   -0.18 1824 |   -5.49 2101 |  Army West Point
1888  Marshal Destremau         =  -0.33      115  |   -0.67 2341 |   +0.34 1259 |  -11.49 2621 |  West Ga.
1889  Preston Vandermyde        =  -0.33      170  |   +0.39 1288 |   -0.72 2392 |  -10.55 2546 |  Utah Tech
1890  Treyvon Maddox            =  -0.34      150  |   -0.44 2136 |   +0.10 1547 |   +3.88 1245 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jaden Johnson             =  -0.34      279  |   +0.98  777 |   -1.32 2861 |   -4.78 2031 |  La Salle
1892  Lucas Lueth               =  -0.34      329  |   +0.48 1185 |   -0.82 2487 |   +0.55 1555 |  Penn
1893  Eli Greenberg             =  -0.34      246  |   -1.20 2755 |   +0.86  773 |  -10.36 2536 |  Stonehill
1894  Esyah Pippa-White         =  -0.34      101  |   +0.86  868 |   -1.21 2786 |   +3.92 1240 |  Houston Christian
1895  Carter Evanson            =  -0.35      338  |   +0.00 1672 |   -0.35 2006 |   -4.89 2044 |  North Dakota
1896  Amir Danforth             =  -0.35      100  |   +0.92  827 |   -1.27 2825 |   -7.47 2279 |  North Dakota St.
1897  Sash Gavalyugov           =  -0.35      229  |   +0.44 1240 |   -0.78 2450 |   +4.27 1205 |  Santa Clara
1898  Jaylen Washington         =  -0.35      310  |   -0.79 2444 |   +0.44 1142 |   +1.17 1477 |  Western Mich.
1899  CJ Happy                  =  -0.35      122  |   -0.61 2278 |   +0.26 1362 |   -1.70 1746 |  Princeton
1900  Dominic Pangonis          =  -0.35      159  |   +0.36 1317 |   -0.71 2382 |   +6.17 1026 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Marcus Adams Jr.          =  -0.36      153  |   -1.70 3021 |   +1.35  434 |   -0.20 1620 |  Hawaii
1902  Jah Hatchett              =  -0.36      302  |   -0.54 2225 |   +0.18 1443 |   +0.14 1588 |  Fairfield
1903  Jaylen Curry              =  -0.36      300  |   -0.34 2049 |   -0.03 1679 |   +7.34  925 |  Virginia Tech
1904  Hamoudy Mashhour          =  -0.36      183  |   +0.41 1268 |   -0.77 2443 |  -16.75 2941 |  Oakland
1905  Sebastian Akins           =  -0.37      233  |   -0.62 2285 |   +0.25 1367 |   -4.47 2012 |  Washington St.
1906  Aaron Rowe                =  -0.37      108  |   +0.32 1351 |   -0.69 2363 |   +2.60 1350 |  Missouri
1907  Naceiar Kirksey           =  -0.37      103  |   +0.91  834 |   -1.28 2836 |   +0.36 1570 |  CSUN
1908  Gavin Lowe                =  -0.37      360  |   +0.18 1498 |   -0.55 2225 |  -12.39 2678 |  Weber St.
1909  Ben Tweedy                =  -0.37      259  |   -0.05 1754 |   -0.31 1969 |   -4.37 2001 |  Manhattan
1910  Jackson Paveletzke        =  -0.37      340  |   +0.22 1461 |   -0.60 2268 |   +2.73 1338 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Gabe Cupps                =  -0.37      273  |   -0.21 1939 |   -0.16 1808 |   +4.66 1167 |  UIC
1912  Jaden Winston             =  -0.37      201  |   -0.46 2159 |   +0.09 1556 |   +3.55 1266 |  Pacific
1913  Aaron Clark               =  -0.37      315  |   +0.37 1310 |   -0.74 2410 |   -4.77 2030 |  Little Rock
1914  Vernon Collins Jr.        =  -0.37      133  |   -1.51 2935 |   +1.13  573 |   -9.59 2479 |  UNC Greensboro
1915  Treyson Anderson          =  -0.38      215  |   -0.22 1943 |   -0.16 1802 |   +4.21 1213 |  Butler
1916  Yoda Oke                  =  -0.38      277  |   +1.03  737 |   -1.40 2906 |   -5.16 2074 |  Sam Houston
1917  Dennis Johnson III        =  -0.38      305  |   +0.77  945 |   -1.14 2742 |   -4.25 1992 |  Portland St.
1918  Christian Gibson          =  -0.38      351  |   +1.58  422 |   -1.95 3132 |   -7.42 2275 |  Utah Tech
1919  Victor Payne              =  -0.38      207  |   +0.09 1595 |   -0.47 2139 |   -6.83 2219 |  Central Conn. St.
1920  Abdoulaye Fall            =  -0.38      186  |   -1.34 2834 |   +0.96  700 |   -7.28 2261 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Shareef Jackson           =  -0.38      293  |   -0.11 1817 |   -0.28 1921 |   -5.60 2116 |  Lafayette
1922  Zach Howell               =  -0.38      311  |   +0.60 1080 |   -0.99 2624 |   -0.40 1635 |  Bowling Green
1923  Kole Grandison            =  -0.39      100  |   +0.19 1489 |   -0.58 2250 |  +10.67  657 |  Texas St.
1924  Tyler Nelson              =  -0.39      283  |   +1.21  628 |   -1.60 3008 |   +5.60 1081 |  UNCW
1925  Kareem Watson             =  -0.39      232  |   -0.39 2091 |   -0.00 1652 |  -14.88 2842 |  Wagner
1926  Filip Brankovic           =  -0.39      149  |   -0.83 2471 |   +0.44 1146 |   +8.61  818 |  High Point
1927  Eric Chatfield Jr         =  -0.39      190  |   +0.25 1428 |   -0.64 2319 |   -7.74 2311 |  Bryant
1928  Tim Hall Jr.              =  -0.39      114  |   -0.92 2551 |   +0.53 1051 |   -9.41 2459 |  West Florida
1929  Grant Stubblefield        =  -0.40      302  |   -0.74 2397 |   +0.35 1254 |   -8.21 2350 |  Omaha
1930  Zati Loubaki              =  -0.40      139  |   -0.77 2421 |   +0.37 1215 |   +1.44 1457 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Joshua Skinner            =  -0.40      239  |   -2.06 3137 |   +1.66  265 |  -12.77 2711 |  LIU
1932  Mayar Wol                 =  -0.40      126  |   -1.02 2614 |   +0.62  963 |   +5.87 1055 |  Seton Hall
1933  Mason Blazer              =  -0.40      207  |   +0.04 1637 |   -0.44 2118 |   +0.16 1585 |  FIU
1934  Connor Dow                =  -0.40      213  |   +0.42 1250 |   -0.82 2486 |   -5.51 2105 |  Oral Roberts
1935  Brannon Martinsen         =  -0.40      138  |   -1.36 2849 |   +0.96  701 |   +1.11 1483 |  San Diego
1936  Derek Goodman             =  -0.41      366  |   +0.31 1366 |   -0.72 2383 |   -8.88 2410 |  Mercer
1937  MJ Williams               =  -0.41      389  |   +0.87  857 |   -1.28 2841 |   -1.63 1739 |  Longwood
1938  Roberts Blums             =  -0.41      187  |   +0.04 1638 |   -0.45 2124 |   -0.95 1674 |  Penn St.
1939  RJ Nance                  =  -0.41      285  |   -0.85 2496 |   +0.44 1141 |   -4.51 2015 |  Portland
1940  Quincy Wadley             =  -0.41      129  |   +0.96  790 |   -1.37 2883 |   +4.32 1201 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Timeo Pons                =  -0.42      270  |   +0.83  894 |   -1.24 2809 |   -4.04 1966 |  Abilene Christian
1942  Tate McCubbin             =  -0.42      234  |   +1.26  603 |   -1.68 3045 |   -6.08 2150 |  UNI
1943  Brock Felder              =  -0.42      120  |   +1.13  671 |   -1.55 2984 |  -11.57 2628 |  Weber St.
1944  Luka Toews                =  -0.42      206  |   -0.90 2529 |   +0.48 1104 |   +4.21 1214 |  Furman
1945  Dallas Thomas             =  -0.42      255  |   -1.00 2602 |   +0.58 1003 |   -0.27 1622 |  Clemson
1946  Clen David Jacob Moore    =  -0.43      197  |   +0.77  937 |   -1.20 2779 |   -4.98 2059 |  Merrimack
1947  Chiante Tramble           =  -0.43      128  |   +0.73  973 |   -1.16 2755 |   -8.34 2358 |  Northern Colo.
1948  Ras Elijah Godbolt        =  -0.43      184  |   -1.13 2705 |   +0.70  889 |  -12.43 2685 |  FDU
1949  Trey Miller               =  -0.43      261  |   -0.75 2409 |   +0.32 1281 |  -15.53 2878 |  Alabama St.
1950  Jackson Kiss              =  -0.43      187  |   -0.87 2512 |   +0.44 1148 |   -2.32 1813 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Freddie Dilione V         =  -0.43      232  |   -2.04 3131 |   +1.61  291 |   +7.24  932 |  Georgia
1952  Tayeshaun Smith           =  -0.43      181  |   -0.91 2544 |   +0.48 1098 |   -8.34 2357 |  Western Caro.
1953  Kwame Evans Jr.           =  -0.43      275  |   -0.72 2380 |   +0.29 1319 |   +2.04 1401 |  Villanova
1954  Danny Delgardo III        =  -0.43      291  |   -0.51 2196 |   +0.08 1564 |   -1.11 1690 |  N.C. A&T
1955  Latief Lorenzano-White    =  -0.43      361  |   -0.03 1711 |   -0.41 2082 |   -2.08 1788 |  Drexel
1956  Ali Diouf                 =  -0.43      112  |   +0.38 1303 |   -0.81 2475 |  -10.74 2571 |  Quinnipiac
1957  Alex Dupre                =  -0.44      154  |   +0.03 1650 |   -0.47 2135 |   -2.71 1840 |  Utah Tech
1958  Levi Ball                 =  -0.44      209  |   -0.83 2478 |   +0.40 1188 |   +4.04 1232 |  Kennesaw St.
1959  Josh Harris               =  -0.44      344  |   +0.45 1220 |   -0.89 2553 |   -2.83 1852 |  Fla. Atlantic
1960  Rickey Bradley            =  -0.44      310  |   -0.53 2216 |   +0.10 1550 |   -2.87 1857 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Eyal Harel                =  -0.44      104  |   +0.02 1654 |   -0.47 2137 |  -13.18 2740 |  Idaho St.
1962  Bennett Basich            =  -0.45      195  |   -0.63 2300 |   +0.19 1441 |   -1.52 1726 |  NIU
1963  Aiden Derkack             =  -0.45      364  |   -0.59 2259 |   +0.14 1489 |   +2.80 1329 |  Dayton
1964  Josh Townley-Thomas       =  -0.45      206  |   +0.01 1664 |   -0.46 2125 |   -2.58 1831 |  South Dakota
1965  Lucas Hobin               =  -0.45      368  |   +1.01  758 |   -1.45 2936 |   +1.10 1485 |  Air Force
1966  Trey Patterson            =  -0.45      237  |   -0.06 1757 |   -0.39 2068 |   -6.91 2225 |  Saint Peter's
1967  Ilja Kurucs               =  -0.45      122  |   -0.09 1794 |   -0.36 2018 |   -1.61 1738 |  Georgia Tech
1968  Daniel Rouzan             =  -0.45      138  |   +0.67 1027 |   -1.12 2728 |  -14.11 2796 |  Bethune-Cookman
1969  Aaron Ekwere              =  -0.45      363  |   -0.77 2417 |   +0.31 1285 |   -9.77 2491 |  The Citadel
1970  Ethan Kizer               =  -0.46      110  |   -0.09 1791 |   -0.36 2029 |   -1.91 1766 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Jeremiah Jenkins          =  -0.46      379  |   -0.39 2105 |   -0.06 1712 |   -1.73 1751 |  Brown
1972  Carson Johnson            =  -0.46      454  |   +0.02 1656 |   -0.48 2149 |   -4.80 2032 |  Denver
1973  Dylan Godfrey             =  -0.46      295  |   +0.26 1417 |   -0.72 2387 |   -4.27 1994 |  Binghamton
1974  TJ Crumble                =  -0.46      164  |   -1.28 2796 |   +0.82  804 |   +0.81 1524 |  North Texas
1975  Dimitrije Pavlovic        =  -0.46      103  |   -0.47 2162 |   +0.00 1645 |   -7.41 2273 |  Bradley
1976  Jaylin Craine             =  -0.46      127  |   -0.37 2076 |   -0.10 1745 |  -27.22 3185 |  Alcorn
1977  Isaac Taveras             =  -0.47      310  |   -1.71 3025 |   +1.24  503 |   -6.33 2180 |  Southern Miss.
1978  KC Ibekwe                 =  -0.47      207  |   -1.43 2889 |   +0.96  699 |   -4.83 2037 |  Portland St.
1979  Simeon Wilcher            =  -0.47      177  |   -0.39 2099 |   -0.08 1728 |   +6.35 1006 |  Seton Hall
1980  Xavier McKinney           =  -0.47      175  |   +0.90  843 |   -1.36 2876 |  -10.10 2515 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Dylan Sanders             =  -0.47      226  |   -0.18 1896 |   -0.29 1935 |  -12.48 2690 |  Southern Utah
1982  Josh Jones                =  -0.47      251  |   -0.67 2342 |   +0.20 1417 |   -5.20 2076 |  North Dakota
1983  Jayden Harrington         =  -0.47      178  |   -0.75 2404 |   +0.27 1341 |   -4.94 2051 |  Colgate
1984  Myles Blackley            =  -0.47      259  |   -0.58 2251 |   +0.11 1535 |   -4.82 2035 |  New Hampshire
1985  Christian Henry           =  -0.47      261  |   -0.76 2415 |   +0.29 1318 |   -0.47 1640 |  Kent St.
1986  Eric Acker                =  -0.47      405  |   -0.44 2142 |   -0.03 1684 |   -4.94 2050 |  Northern Ky.
1987  Aeneas Alexander          =  -0.47      259  |   -0.71 2375 |   +0.24 1381 |   +1.03 1496 |  North Texas
1988  Akir Souare               =  -0.47      145  |   -0.51 2195 |   +0.04 1608 |   +6.41  998 |  Pittsburgh
1989  Turk Brown                =  -0.47      309  |   +0.79  927 |   -1.26 2821 |   -0.69 1655 |  FGCU
1990  Marcus Overstreet         =  -0.48      109  |   -0.41 2117 |   -0.07 1719 |  -10.62 2555 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jackson Crawford          =  -0.48      343  |   +0.15 1540 |   -0.63 2302 |   -3.59 1925 |  Charleston So.
1992  Cutter Sisk               =  -0.48      158  |   +0.57 1110 |   -1.05 2677 |   -7.57 2291 |  Wofford
1993  Angelo Ciaravino          =  -0.48      361  |   -0.07 1769 |   -0.42 2095 |   -3.10 1872 |  Northwestern
1994  Kenyata Carbon            =  -0.48      189  |   +0.14 1548 |   -0.63 2298 |   -3.50 1914 |  Morehead St.
1995  Cheick Sylla              =  -0.49      108  |   -0.35 2059 |   -0.14 1786 |   -3.34 1895 |  Massachusetts
1996  Andrew Alia               =  -0.49      332  |   +0.26 1415 |   -0.75 2419 |   +0.10 1590 |  Drake
1997  Isak Homelius             =  -0.49      186  |   +0.67 1026 |   -1.16 2760 |  -10.13 2519 |  Eastern Wash.
1998  Will Davies               =  -0.50      419  |   +1.31  574 |   -1.81 3084 |   -1.56 1734 |  Vermont
1999  Mikhail Pocknett          =  -0.50      252  |   +0.16 1525 |   -0.66 2334 |  -14.78 2839 |  Gardner-Webb
2000  Max Iversen               =  -0.50      450  |   +1.20  632 |   -1.70 3051 |   -6.22 2171 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Daemon Ely                =  -0.50      152  |   -0.41 2120 |   -0.09 1739 |   -7.90 2324 |  North Dakota
2002  Osmar Garcia-Araujo       =  -0.50      144  |   -0.26 1975 |   -0.24 1892 |   +0.62 1543 |  Liberty
2003  Arterio Morris            =  -0.50      209  |   -0.58 2247 |   +0.07 1574 |   -0.97 1675 |  Tennessee St.
2004  Deng Garang               =  -0.50      143  |   +0.45 1223 |   -0.95 2597 |   -0.47 1639 |  Illinois St.
2005  Taj Walters               =  -0.50      209  |   +1.04  725 |   -1.54 2980 |   -6.45 2189 |  Little Rock
2006  Peter Kramer              =  -0.50      125  |   +0.05 1634 |   -0.55 2224 |   -3.10 1873 |  Lehigh
2007  Chance Trujillo           =  -0.51      341  |   -1.37 2860 |   +0.87  766 |   +2.59 1353 |  Hawaii
2008  Alessio Calamita          =  -0.51      196  |   -0.11 1821 |   -0.40 2072 |   -8.00 2334 |  Indiana St.
2009  Carmelo Adkins            =  -0.51      327  |   -0.22 1945 |   -0.29 1938 |   +0.73 1534 |  Rice
2010  Shey Eberwein             =  -0.51      194  |   -0.14 1848 |   -0.38 2050 |   -7.50 2282 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Vuk Boskovic              =  -0.51      309  |   -2.20 3165 |   +1.68  257 |  -11.92 2654 |  Bethune-Cookman
2012  Nick Jefferson            =  -0.51      323  |   -0.10 1804 |   -0.42 2088 |   -6.98 2232 |  Hofstra
2013  Josh Omojafo              =  -0.52      300  |   +0.66 1038 |   -1.18 2768 |   +3.92 1241 |  South Fla.
2014  Jarred Hall               =  -0.52      144  |   +0.47 1196 |   -0.99 2623 |   -3.23 1879 |  Middle Tenn.
2015  Tristan Burth             =  -0.52      266  |   -0.96 2575 |   +0.44 1138 |   -9.21 2436 |  New Haven
2016  Jared Taylor              =  -0.52      210  |   -1.95 3103 |   +1.43  396 |   -9.94 2502 |  Nicholls
2017  Emanuel Richards          =  -0.52      266  |   -0.99 2594 |   +0.47 1112 |   -0.16 1612 |  Eastern Mich.
2018  Deion Ware                =  -0.52      177  |   +0.23 1453 |   -0.75 2426 |  -10.43 2539 |  Louisiana
2019  Fredy-Salam Sylla         =  -0.52      210  |   -0.67 2348 |   +0.15 1472 |   -8.33 2356 |  Southern Ind.
2020  Hassan Koureissi          =  -0.52      199  |   -1.55 2954 |   +1.03  641 |   +2.39 1373 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Deng Deng                 =  -0.52      117  |   -0.77 2424 |   +0.25 1368 |   -5.45 2098 |  Utah Valley
2022  Anderson Diaz             =  -0.52      181  |   -0.38 2090 |   -0.14 1785 |   -1.80 1755 |  Alabama
2023  Noah Pagotto              =  -0.52      380  |   -0.58 2253 |   +0.06 1588 |   -4.09 1972 |  Northern Ky.
2024  Jamar Livingston          =  -0.53      125  |   -1.50 2930 |   +0.97  691 |   -7.40 2272 |  Youngstown St.
2025  Delang Muon               =  -0.53      251  |   -0.60 2270 |   +0.07 1583 |   +4.86 1149 |  Arkansas St.
2026  Isaiah Vick               =  -0.53      296  |   -1.14 2718 |   +0.61  968 |   -4.84 2039 |  Northwestern St.
2027  Logan Woods               =  -0.53      418  |   +0.61 1073 |   -1.14 2740 |   -4.19 1985 |  Niagara
2028  Duce Paschal              =  -0.53      224  |   -0.19 1906 |   -0.34 2001 |   -7.87 2321 |  Indiana St.
2029  James O'Donnell           =  -0.53      232  |   -0.73 2389 |   +0.20 1421 |   -4.33 1997 |  Portland
2030  Noah Treadwell            =  -0.53      282  |   -0.86 2499 |   +0.33 1275 |   -7.95 2329 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Cbo Newton                =  -0.53      144  |   -0.28 1996 |   -0.25 1903 |   -2.16 1799 |  Tennessee Tech
2032  Luke Flynn                =  -0.53      191  |   +0.27 1410 |   -0.80 2470 |  -10.66 2558 |  Wofford
2033  Austin Goode              =  -0.53      203  |   -0.51 2191 |   -0.03 1678 |  -10.76 2573 |  Cal Poly
2034  Tai Turnage               =  -0.54      262  |   +0.31 1367 |   -0.84 2507 |   -9.29 2448 |  Quinnipiac
2035  Gavin Doty                =  -0.54      189  |   +0.15 1541 |   -0.69 2364 |  +12.20  550 |  Syracuse
2036  Dan Mukuna                =  -0.54      288  |   -0.29 2011 |   -0.25 1896 |   -5.56 2111 |  A&M-Corpus Christi
2037  Mathieu Grujicic          =  -0.54      338  |   -0.28 1993 |   -0.26 1910 |   -6.19 2168 |  Radford
2038  Will Feagles              =  -0.54      155  |   +0.50 1169 |   -1.03 2667 |   -2.10 1790 |  William & Mary
2039  Seth Joba                 =  -0.54      222  |   +0.83  892 |   -1.37 2882 |   -3.92 1959 |  Idaho
2040  Bobby Crawford Jr         =  -0.54      218  |   +0.11 1572 |   -0.65 2330 |   -4.20 1988 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Rashawn Inglemon          =  -0.54      416  |   +1.02  742 |   -1.56 2993 |   -3.49 1913 |  Campbell
2042  Deshaun Jackson Jr.       =  -0.54      321  |   -0.93 2556 |   +0.39 1200 |   -7.11 2241 |  South Carolina St.
2043  Dayton Williams           =  -0.55      114  |   -0.03 1718 |   -0.52 2192 |   +0.92 1511 |  Loyola Chicago
2044  Erik Taylor               =  -0.55      266  |   -0.19 1908 |   -0.36 2027 |   -6.61 2204 |  Presbyterian
2045  AJ Rodriguez              =  -0.55      167  |   -1.00 2603 |   +0.45 1135 |  -19.39 3034 |  Wagner
2046  Jaylen Jones              =  -0.56      224  |   +0.75  959 |   -1.30 2853 |  -11.65 2634 |  Bethune-Cookman
2047  Roi Behar                 =  -0.56      313  |   -0.48 2172 |   -0.08 1730 |   -6.64 2206 |  Bryant
2048  Sir Mohammed              =  -0.56      119  |   -0.64 2304 |   +0.08 1569 |   -2.70 1839 |  Penn
2049  Isaiah Carroll            =  -0.56      124  |   -1.16 2729 |   +0.60  976 |   -2.28 1811 |  Penn
2050  Trent Sisley              =  -0.56      124  |   +0.20 1479 |   -0.76 2437 |  +11.28  605 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Arturo Dean               =  -0.56      341  |   -0.14 1858 |   -0.42 2098 |   +1.10 1487 |  UCF
2052  Nehemiah Reedus           =  -0.56      107  |   -0.99 2592 |   +0.42 1165 |   -9.70 2484 |  Delaware St.
2053  Amari Jedkins             =  -0.57      120  |   -0.46 2160 |   -0.10 1757 |  -10.42 2538 |  Montana
2054  Tyler Rolison             =  -0.57      420  |   +0.27 1408 |   -0.84 2509 |  -10.57 2551 |  Southeastern La.
2055  Matt Mbole                =  -0.57       99  |   -1.21 2760 |   +0.63  949 |   -2.01 1783 |  UAB
2056  Chase DeGraffenried       =  -0.58      230  |   -0.65 2318 |   +0.08 1570 |  -10.15 2522 |  Southern Utah
2057  Kenneth Francis Jr.       =  -0.58      145  |   +0.58 1101 |   -1.16 2756 |   -2.59 1833 |  Brown
2058  Pape N'Diaye              =  -0.58      127  |   -1.18 2742 |   +0.60  973 |   -5.06 2065 |  Kansas St.
2059  Adrian Shackleton         =  -0.58      207  |   -0.36 2069 |   -0.22 1874 |   -5.57 2113 |  Tarleton St.
2060  Aaron Gutman              =  -0.58      282  |   -0.52 2200 |   -0.06 1714 |   -2.49 1824 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Zack Parks                =  -0.58      302  |   -0.73 2387 |   +0.15 1478 |   -6.01 2147 |  North Dakota
2062  AJ Casey                  =  -0.58      144  |   -0.53 2210 |   -0.06 1706 |   -1.64 1740 |  Evansville
2063  DJ Dudley                 =  -0.58      249  |   -1.38 2862 |   +0.79  819 |   -8.03 2339 |  New Mexico St.
2064  Bryan Ndjonga             =  -0.59      304  |   -1.02 2616 |   +0.43 1153 |   +3.02 1307 |  Stony Brook
2065  Mekhi Connor              =  -0.59      236  |   -1.30 2813 |   +0.71  882 |  -12.35 2675 |  UIW
2066  Ethan Griffin             =  -0.59      112  |   -0.88 2520 |   +0.29 1314 |  -23.96 3142 |  Alcorn
2067  Azmar Abdullah            =  -0.59      332  |   -0.17 1884 |   -0.42 2091 |   +1.36 1459 |  Boston U.
2068  Tyler McKinley            =  -0.59      146  |   -0.47 2165 |   -0.12 1774 |   +2.56 1356 |  Charlotte
2069  Pedro Santos              =  -0.59      262  |   -0.12 1837 |   -0.47 2138 |   -9.35 2454 |  UAlbany
2070  Justus McNair             =  -0.59      233  |   +0.05 1633 |   -0.64 2317 |   +0.04 1593 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Riley Massey              =  -0.60      405  |   +0.58 1099 |   -1.18 2767 |   -6.46 2190 |  North Dakota St.
2072  Andy Stefonowicz          =  -0.60      130  |   +0.16 1523 |   -0.76 2432 |   -9.25 2441 |  North Dakota St.
2073  Donovan Oday              =  -0.60      307  |   +0.85  875 |   -1.45 2935 |   -5.28 2081 |  Troy
2074  Juan Cranford, Jr.        =  -0.60      201  |   +0.44 1239 |   -1.04 2670 |   -3.53 1918 |  Bowling Green
2075  Jyi Dawkins               =  -0.60      150  |   -0.06 1764 |   -0.54 2214 |   -8.01 2336 |  Wofford
2076  Luke Susko                =  -0.60      224  |   -0.99 2595 |   +0.39 1201 |   +2.04 1400 |  Southern Ill.
2077  Connor Sevilla            =  -0.60      268  |   -0.10 1812 |   -0.50 2171 |   +4.08 1229 |  UC Davis
2078  Makhai Valentine          =  -0.60      280  |   -0.64 2302 |   +0.03 1617 |   +8.44  827 |  George Mason
2079  Elijah Perkins            =  -0.60      188  |   -0.74 2396 |   +0.14 1493 |   -6.38 2183 |  Saint Peter's
2080  Amar Amkou                =  -0.61      229  |   -1.40 2873 |   +0.79  820 |   -1.03 1683 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  LoLo Rudolph              =  -0.61      132  |   -0.22 1944 |   -0.39 2058 |  -10.70 2564 |  Montana
2082  Ryan Williams             =  -0.61      134  |   +0.28 1402 |   -0.88 2550 |   -9.44 2465 |  Northeastern
2083  Jaylen Colon              =  -0.61      390  |   -0.45 2145 |   -0.16 1809 |   -1.27 1705 |  App State
2084  JR Jacobs                 =  -0.61      361  |   -0.39 2096 |   -0.22 1867 |  -10.73 2568 |  FDU
2085  Japhet Moupadele          =  -0.61      197  |   -0.75 2410 |   +0.14 1487 |   -7.75 2313 |  Youngstown St.
2086  EESHER.SINGH.SARAI        =  -0.61      175  |   +0.46 1201 |   -1.08 2698 |  -13.53 2754 |  Winthrop
2087  Andrew Ball               =  -0.62      191  |   -0.11 1825 |   -0.50 2177 |   +0.55 1556 |  Richmond
2088  Khani Rooths              =  -0.62      272  |   -1.34 2830 |   +0.72  877 |   +4.72 1158 |  Oklahoma
2089  Rylan Parsley             =  -0.62      130  |   -0.44 2137 |   -0.19 1832 |   -2.75 1845 |  Fresno St.
2090  Dean Hogans               =  -0.62      138  |   -0.31 2029 |   -0.31 1968 |   -3.53 1917 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Carl Daughtery Jr.        =  -0.63      238  |   -0.38 2083 |   -0.25 1897 |   -1.48 1718 |  Kansas City
2092  Christian Jones           =  -0.63      184  |   -1.06 2641 |   +0.43 1157 |   -7.20 2251 |  Long Beach St.
2093  Colin Smith               =  -0.64      201  |   -0.81 2456 |   +0.17 1455 |   -5.97 2142 |  Northwestern
2094  Jeremiah Quigley          =  -0.64      387  |   +0.07 1612 |   -0.71 2381 |   -3.68 1937 |  Binghamton
2095  Jahvin Carter             =  -0.64      344  |   -0.28 2002 |   -0.35 2010 |   -2.96 1861 |  Middle Tenn.
2096  Donovan Rakotonanahary    =  -0.64      223  |   -0.31 2034 |   -0.32 1979 |   -5.79 2132 |  Northern Ky.
2097  Jack Whitbourn            =  -0.64      231  |   +0.32 1356 |   -0.95 2598 |   +3.07 1304 |  Fordham
2098  Jayden Williams           =  -0.64      193  |   -0.52 2202 |   -0.12 1771 |   -5.09 2069 |  Ga. Southern
2099  Darnez Slater             =  -0.64      144  |   -1.22 2766 |   +0.58 1002 |   -6.39 2184 |  Montana St.
2100  Ethan Sage                =  -0.64      224  |   -0.18 1893 |   -0.46 2130 |   -1.10 1689 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Levi Valdo                =  -0.64      177  |   +0.08 1608 |   -0.72 2385 |   -9.35 2452 |  UNI
2102  Sam Donald                =  -0.64      390  |   +0.57 1113 |   -1.21 2792 |   -6.70 2209 |  Bellarmine
2103  TJ Burch                  =  -0.65      269  |   -0.84 2488 |   +0.20 1427 |   -0.38 1631 |  Utah
2104  Felipe Quinones           =  -0.65      385  |   +1.05  723 |   -1.70 3050 |   -3.34 1896 |  Fla. Atlantic
2105  EJ Walker                 =  -0.65      230  |   +0.25 1429 |   -0.90 2562 |   +0.85 1515 |  Western Ky.
2106  Deke Thompson             =  -0.65      335  |   -0.43 2131 |   -0.23 1880 |   -9.56 2474 |  Omaha
2107  JaVar Daniel              =  -0.65      110  |   +0.01 1662 |   -0.66 2340 |   -7.06 2236 |  Tarleton St.
2108  Isaiah Rogers             =  -0.66      160  |   -0.00 1679 |   -0.66 2332 |   +4.96 1139 |  Stanford
2109  Kelvin Odih               =  -0.66      184  |   -0.66 2330 |   +0.01 1639 |   +1.61 1440 |  Fordham
2110  Louis Hutchinson          =  -0.66      203  |   -0.12 1832 |   -0.54 2218 |  -12.55 2695 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Tate Laczkowski           =  -0.66      276  |   -1.01 2607 |   +0.35 1247 |   -6.10 2153 |  Army West Point
2112  Mathis Courbon            =  -0.66      128  |   -0.91 2539 |   +0.25 1374 |   +9.35  765 |  Murray St.
2113  Amaree Abram              =  -0.66      369  |   -1.12 2699 |   +0.46 1116 |   -2.48 1823 |  Drexel
2114  Amani Lyles               =  -0.66      117  |   -1.00 2601 |   +0.34 1264 |   +6.85  957 |  Cincinnati
2115  Dre Kindell               =  -0.66      397  |   +0.50 1166 |   -1.16 2758 |   +0.03 1595 |  Drake
2116  Jaxon Richardson          =  -0.67      162  |   -0.07 1771 |   -0.60 2273 |   -1.81 1756 |  Alabama
2117  Yanis Ndjonga             =  -0.67      321  |   -0.31 2027 |   -0.36 2025 |   -9.58 2476 |  Southeastern La.
2118  KJ Martin Jr.             =  -0.67      235  |   -0.02 1706 |   -0.65 2322 |   +1.71 1435 |  San Jose St.
2119  Mier Panoam               =  -0.67      363  |   +0.69 1002 |   -1.36 2877 |   -5.35 2088 |  UT Arlington
2120  Cauã Pacheco              =  -0.68      283  |   -0.34 2054 |   -0.34 1995 |   -5.16 2072 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Dom Aekins                =  -0.68      330  |   -0.31 2032 |   -0.37 2033 |   -6.89 2222 |  Youngstown St.
2122  Hudson Franz              =  -0.68      367  |   -0.61 2277 |   -0.07 1723 |   -7.19 2250 |  Maine
2123  KJ Torbert                =  -0.68      100  |   +0.86  864 |   -1.55 2982 |   -5.62 2117 |  Bowling Green
2124  Christian Nitu            =  -0.68      199  |   -0.66 2322 |   -0.02 1677 |   +1.78 1432 |  McNeese
2125  Kam Sanders               =  -0.68      416  |   +0.97  784 |   -1.65 3033 |   +0.38 1568 |  Air Force
2126  Kase Wynott               =  -0.68      308  |   +0.11 1571 |   -0.80 2459 |   -4.16 1982 |  Idaho
2127  Alex Egbuonu              =  -0.68      105  |   -0.00 1683 |   -0.68 2359 |   +9.42  760 |  Marquette
2128  Zaxton King               =  -0.69      167  |   -1.54 2950 |   +0.85  776 |   -0.98 1676 |  Illinois St.
2129  Mason Watkins             =  -0.69      327  |   -1.14 2710 |   +0.45 1133 |   -7.11 2242 |  North Florida
2130  Cameron Brown             =  -0.69      139  |   -0.15 1868 |   -0.54 2210 |   -8.46 2366 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Alex Doyle                =  -0.69      236  |   +0.75  956 |   -1.44 2927 |  -13.70 2774 |  Stetson
2132  Aiden Disu                =  -0.69      293  |   -0.87 2516 |   +0.18 1451 |   -0.82 1662 |  Iona
2133  Regimantas Ciunys         =  -0.69      148  |   -1.48 2919 |   +0.78  827 |  -13.10 2736 |  UMBC
2134  Jordan Clark              =  -0.69      275  |   -1.29 2804 |   +0.59  986 |  -10.62 2556 |  Montana
2135  Clayton Jewell            =  -0.70      101  |   -0.60 2266 |   -0.10 1756 |  -12.41 2682 |  Southeast Mo. St.
2136  Viktor Alao               =  -0.70      121  |   -0.20 1913 |   -0.50 2178 |  -16.84 2945 |  N.C. Central
2137  Jaden Jackson             =  -0.70      389  |   +0.39 1283 |   -1.09 2706 |   +1.65 1439 |  Georgia St.
2138  Binael Basil              =  -0.70      174  |   -1.17 2734 |   +0.47 1111 |   -8.06 2344 |  A&M-Corpus Christi
2139  Chase Konieczny           =  -0.70      397  |   +0.95  798 |   -1.66 3038 |   -1.21 1699 |  FGCU
2140  Ashton Walker             =  -0.71      373  |   -1.15 2722 |   +0.44 1140 |   -9.75 2488 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Andrew Nagy               =  -0.71      305  |   +0.66 1039 |   -1.37 2880 |   -7.70 2303 |  North Dakota St.
2142  Elliot Tulip              =  -0.71      128  |   -0.25 1970 |   -0.46 2127 |   -6.95 2228 |  Southern Miss.
2143  Jaiden Martin             =  -0.71      208  |   +0.18 1508 |   -0.89 2551 |   -1.51 1723 |  Eastern Mich.
2144  Etienne Strothers         =  -0.71      285  |   -1.06 2643 |   +0.35 1251 |   -6.59 2201 |  Hampton
2145  Filip Radaković           =  -0.71      142  |   -1.09 2672 |   +0.38 1206 |   -1.95 1774 |  Lamar University
2146  Ivan Juric                =  -0.71      327  |   +0.47 1190 |   -1.19 2772 |   +0.68 1536 |  Penn St.
2147  Zyree Collins             =  -0.72      414  |   -0.97 2584 |   +0.26 1360 |   -5.78 2131 |  Austin Peay
2148  Gediminas Alisas          =  -0.72      237  |   +0.73  971 |   -1.45 2934 |   -1.83 1758 |  SFA
2149  Bryce Ford                =  -0.72      117  |   +0.33 1348 |   -1.04 2674 |   +6.01 1043 |  Arizona St.
2150  Mateen Rafiq              =  -0.72      245  |   -0.06 1759 |   -0.66 2339 |   -0.24 1621 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ben Brown                 =  -0.72      176  |   -1.10 2677 |   +0.38 1210 |   +1.14 1479 |  Dartmouth
2152  Noah Williams             =  -0.72      201  |   -1.57 2963 |   +0.85  781 |   -6.18 2164 |  Bradley
2153  Jeremiah Evans            =  -0.72      128  |   -1.28 2794 |   +0.55 1023 |  -10.85 2583 |  Louisiana
2154  Josiah Dotzler            =  -0.73      312  |   +0.01 1660 |   -0.74 2405 |   -3.54 1919 |  South Dakota
2155  Josiah Lawson             =  -0.73      285  |   -0.53 2208 |   -0.20 1844 |   -0.98 1677 |  Howard
2156  Kaidon Rayfield           =  -0.73      163  |   -1.12 2692 |   +0.39 1195 |  -10.55 2547 |  Northern Colo.
2157  Stefanos Spartalis        =  -0.73      431  |   -1.07 2650 |   +0.34 1257 |   -9.84 2497 |  Monmouth
2158  Gabrielius Jokubauskas    =  -0.73      174  |   +0.42 1248 |   -1.15 2746 |   -7.81 2315 |  Northern Ky.
2159  Todd Jones Jr.            =  -0.73      157  |   +0.12 1566 |   -0.85 2519 |   -9.24 2439 |  Louisiana
2160  Kevin Gad                 =  -0.74      119  |   +0.27 1407 |   -1.01 2644 |   +1.06 1491 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Carey Booth               =  -0.74      408  |   +0.42 1252 |   -1.16 2752 |   +0.60 1548 |  Colorado St.
2162  Noah Otshudi              =  -0.74      403  |   -1.03 2625 |   +0.29 1306 |   +1.99 1410 |  Marshall
2163  Isaiah Kerr               =  -0.74      129  |   +0.41 1258 |   -1.16 2750 |   -1.13 1692 |  Hawaii
2164  Chudi Dioramma            =  -0.75      193  |   -0.36 2068 |   -0.40 2071 |   +0.21 1580 |  CSU Bakersfield
2165  Chike Ndefo               =  -0.75      137  |   -2.65 3214 |   +1.90  171 |   -1.57 1735 |  Towson
2166  Lucas Sekasi              =  -0.75      393  |   -0.58 2256 |   -0.17 1817 |   -9.64 2481 |  Quinnipiac
2167  Lance Carr                =  -0.76      251  |   -1.67 3010 |   +0.92  730 |  -15.25 2863 |  ULM
2168  Jayson Peterson           =  -0.76      202  |   -1.14 2714 |   +0.38 1204 |   -7.13 2244 |  UTSA
2169  Trey Lewis                =  -0.76      305  |   +0.10 1582 |   -0.86 2525 |   -8.76 2398 |  Ball St.
2170  KiJan Robinson            =  -0.76      180  |   -0.76 2414 |   -0.00 1651 |   -5.63 2119 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Vince Dawson III          =  -0.76      310  |   +0.76  953 |   -1.52 2966 |   -6.78 2217 |  Morehead St.
2172  George Natsvlishvili      =  -0.76      222  |   +0.30 1371 |   -1.07 2687 |   -9.50 2468 |  Winthrop
2173  Robert Jennings           =  -0.76      139  |   -0.97 2580 |   +0.21 1410 |   +0.52 1558 |  Maryland
2174  Mike Williams III         =  -0.77      108  |   -1.07 2649 |   +0.30 1302 |   +1.48 1454 |  Tulsa
2175  Noah Mendy                =  -0.77      275  |   -0.59 2262 |   -0.17 1819 |   +0.17 1584 |  FIU
2176  Will Lovings-Watts        =  -0.77      335  |   +0.73  972 |   -1.50 2956 |  -12.39 2679 |  Chicago St.
2177  Kingston McKoy            =  -0.77      316  |   -0.84 2485 |   +0.07 1577 |   -4.95 2052 |  Colgate
2178  Stefan Marjanovic         =  -0.77      131  |   -0.97 2583 |   +0.20 1415 |  -11.92 2655 |  Monmouth
2179  Isaiah Kalala             =  -0.77      126  |   -1.06 2645 |   +0.29 1312 |   -6.32 2179 |  Longwood
2180  Carl Parrish              =  -0.77      400  |   +0.36 1313 |   -1.13 2732 |   -7.64 2297 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Kellen Robinson           =  -0.78      176  |   -0.30 2019 |   -0.48 2152 |   -9.23 2438 |  Lindenwood
2182  O'Marion Harvey           =  -0.78      193  |   -0.13 1843 |   -0.65 2328 |  -10.35 2533 |  Monmouth
2183  Kellen Hampton            =  -0.78      102  |   +0.11 1579 |   -0.89 2554 |   -0.89 1666 |  Hawaii
2184  Samuel Obenjo             =  -0.79      257  |   -0.69 2360 |   -0.10 1749 |  -12.77 2710 |  Robert Morris
2185  TJ Johnson                =  -0.79      324  |   -0.52 2199 |   -0.27 1919 |   -3.46 1910 |  VMI
2186  Ernest Shelton            =  -0.79      279  |   +0.50 1168 |   -1.29 2847 |   +9.83  728 |  Boston College
2187  Jamese Jordan             =  -0.79      165  |   -0.85 2490 |   +0.05 1597 |  -14.06 2793 |  Norfolk St.
2188  Neo Avdalas               =  -0.80      100  |   -0.14 1855 |   -0.66 2333 |   +2.31 1381 |  North Carolina
2189  RJ Taylor                 =  -0.80      282  |   -0.03 1721 |   -0.76 2438 |  -17.31 2958 |  Oakland
2190  Cole Scherer              =  -0.80      243  |   -1.09 2669 |   +0.29 1308 |  -11.69 2639 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  EJ Ryans                  =  -0.80      356  |   +0.42 1254 |   -1.22 2796 |   +2.05 1398 |  South Dakota St.
2192  Josiah LeGree             =  -0.80      160  |   +0.31 1358 |   -1.12 2722 |   -8.48 2368 |  UTSA
2193  Bryce Adams               =  -0.80      114  |   -0.59 2265 |   -0.21 1856 |  -15.12 2856 |  South Carolina St.
2194  Raúl Villar               =  -0.80      299  |   +0.46 1203 |   -1.27 2826 |   -6.63 2205 |  Elon
2195  Tyler Mason               =  -0.80      319  |   -1.06 2642 |   +0.25 1366 |  -16.20 2909 |  N.C. Central
2196  Sherman Weatherspoon IV   =  -0.81      132  |   -1.15 2720 |   +0.34 1260 |   -3.94 1960 |  Utah Valley
2197  Vasileious Pourlidas      =  -0.81      196  |   +0.84  882 |   -1.65 3034 |   -2.94 1860 |  N.C. A&T
2198  Dionjahe Thomas           =  -0.81      153  |   -0.53 2205 |   -0.28 1929 |   -7.52 2284 |  Northwestern St.
2199  Adam Oumiddoch            =  -0.81      121  |   +0.01 1659 |   -0.82 2488 |   +2.38 1374 |  Villanova
2200  Tito Deng                 =  -0.81       99  |   -0.12 1830 |   -0.70 2370 |   -6.54 2196 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Drew Steffe               =  -0.81      371  |   -0.39 2106 |   -0.42 2094 |   -6.30 2178 |  Buffalo
2202  Jordan Pickett            =  -0.82      322  |   -0.95 2566 |   +0.13 1500 |   -6.58 2200 |  SIUE
2203  Josiah Sabino             =  -0.82      401  |   -0.28 1998 |   -0.54 2216 |   -4.39 2005 |  Manhattan
2204  Hayden Johns              =  -0.82      195  |   -0.72 2376 |   -0.11 1760 |   -6.52 2195 |  Vermont
2205  CJ Jones                  =  -0.82      373  |   -1.33 2827 |   +0.51 1068 |   +1.29 1463 |  Pacific
2206  Brandon Stores Jr.        =  -0.82      287  |   -1.35 2844 |   +0.53 1044 |  -11.56 2627 |  NJIT
2207  Vukasin Todorovic         =  -0.82      115  |   -1.08 2660 |   +0.26 1357 |   -6.61 2203 |  Niagara
2208  Belal El Shakery          =  -0.83      139  |   -0.07 1777 |   -0.76 2434 |  -19.66 3042 |  Oakland
2209  Hudson Ward               =  -0.83      236  |   +0.59 1088 |   -1.42 2913 |   -5.30 2086 |  Idaho
2210  Kosy Akametu              =  -0.84      124  |   -0.71 2373 |   -0.13 1780 |   -9.35 2455 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Kheni Briggs              =  -0.84      114  |   -0.33 2047 |   -0.51 2184 |  -12.95 2722 |  New Haven
2212  Jaevian Alston            =  -0.84      132  |   +0.08 1602 |   -0.92 2573 |   -9.04 2419 |  Coastal Carolina
2213  Gabriel Ferreira          =  -0.84      179  |   -0.88 2521 |   +0.03 1611 |  -10.51 2543 |  Radford
2214  Alex Godley               =  -0.84      280  |   +0.27 1411 |   -1.11 2714 |   -7.25 2260 |  West Florida
2215  Isaiah Sullivan           =  -0.84      284  |   +0.13 1559 |   -0.97 2610 |   -3.91 1958 |  Delaware St.
2216  Victor Okojie             =  -0.85      411  |   -0.36 2067 |   -0.49 2155 |   -3.42 1905 |  UMass Lowell
2217  Alexander Daushvili       =  -0.85      241  |   -1.24 2775 |   +0.39 1198 |   -4.69 2025 |  VMI
2218  Ryder Bradley             =  -0.85      355  |   +0.51 1157 |   -1.36 2873 |  -17.34 2959 |  Oakland
2219  David Bolden              =  -0.85      454  |   -1.35 2835 |   +0.49 1086 |  -10.83 2580 |  NJIT
2220  Chancellor Perkins        =  -0.85      107  |   -0.48 2169 |   -0.37 2045 |  -11.19 2603 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Afan Trnka                =  -0.85      230  |   -1.26 2786 |   +0.41 1180 |   -9.04 2418 |  Southern Ind.
2222  Maleek Arington           =  -0.85      223  |   -0.11 1827 |   -0.74 2406 |   +7.41  918 |  Seattle U
2223  DJ Hubbard                =  -0.86      350  |   -1.16 2723 |   +0.30 1304 |   -4.01 1963 |  Charleston So.
2224  Kole Hanson               =  -0.86      254  |   -1.12 2696 |   +0.27 1351 |  -11.81 2646 |  Holy Cross
2225  EJ Mosley                 =  -0.86      297  |   -0.26 1980 |   -0.59 2264 |   -7.57 2290 |  Purdue Fort Wayne
2226  Jerry Guerrero            =  -0.86      153  |   +0.35 1327 |   -1.21 2791 |  -16.25 2911 |  Canisius
2227  Malek Gomma               =  -0.86      144  |   -0.56 2239 |   -0.30 1946 |   -2.24 1806 |  Utah
2228  Thomas Batties II         =  -0.86      330  |   -1.09 2671 |   +0.23 1392 |  -10.20 2525 |  Harvard
2229  Julius Clark              =  -0.86      148  |   -1.17 2730 |   +0.30 1298 |   -9.93 2501 |  North Ala.
2230  Dalen Davis               =  -0.87      152  |   -1.50 2933 |   +0.63  947 |   -5.54 2108 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Terry Coner Jr.           =  -0.87      371  |   +0.20 1481 |   -1.07 2689 |   -6.90 2224 |  California Baptist
2232  ND Okafor                 =  -0.87      156  |   -1.23 2773 |   +0.36 1235 |   +3.57 1263 |  Mississippi St.
2233  Lionel Larvadain          =  -0.87      157  |   -1.65 3001 |   +0.78  828 |  -21.14 3087 |  Southern U.
2234  Markus Pastorcic-Straun   =  -0.87      184  |   +0.24 1446 |   -1.11 2718 |   -2.85 1855 |  IU Indy
2235  Carl Thompson III         =  -0.87      185  |   -0.40 2116 |   -0.47 2140 |   -8.73 2395 |  Purdue Fort Wayne
2236  Da'Mori Lytch             =  -0.88      202  |   -0.22 1947 |   -0.65 2327 |   -3.45 1907 |  App State
2237  Terrell Wright            =  -0.88      201  |   -1.07 2648 |   +0.19 1436 |   -6.78 2216 |  UTRGV
2238  Jacob Furphy              =  -0.88      138  |   -0.37 2079 |   -0.50 2179 |   +3.37 1283 |  Boston College
2239  Ian Imegwu                =  -0.88      115  |   -0.34 2056 |   -0.54 2207 |   -4.16 1983 |  Cornell
2240  Xavier Thomas             =  -0.88      300  |   -1.92 3093 |   +1.04  633 |   -8.66 2390 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Isaiah Langham            =  -0.88      209  |   -0.14 1847 |   -0.75 2416 |   -4.57 2020 |  Brown
2242  Sebastian Hartmann        =  -0.88      306  |   -0.76 2413 |   -0.13 1777 |   -0.13 1608 |  Kansas City
2243  EJ Smith                  =  -0.89      169  |   +0.56 1115 |   -1.45 2932 |  -10.26 2528 |  Presbyterian
2244  Alec Squires              =  -0.89      171  |   -0.20 1924 |   -0.68 2360 |   +1.12 1481 |  South Dakota St.
2245  Nikas Stuknys             =  -0.89      210  |   +0.71  990 |   -1.59 3004 |   -4.87 2041 |  UT Martin
2246  Kendrick De Luna          =  -0.89      186  |   -1.05 2639 |   +0.16 1466 |   -1.70 1747 |  Cal St. Fullerton
2247  Ty Davis                  =  -0.89      299  |   +0.78  930 |   -1.67 3043 |   -3.63 1929 |  Samford
2248  Karon Boyd                =  -0.89      412  |   -0.40 2110 |   -0.50 2163 |   -7.59 2293 |  Mercer
2249  Jermaurhiyun Anderson     =  -0.89      127  |   -1.21 2763 |   +0.32 1282 |  -10.12 2518 |  UNC Asheville
2250  Mikkel Tyne               =  -0.89      274  |   +0.56 1119 |   -1.45 2933 |   -6.09 2151 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Isaiah Buckley            =  -0.89      145  |   -0.82 2467 |   -0.07 1725 |  -17.09 2952 |  N.C. Central
2252  Javion Guy-King           =  -0.90      195  |   -1.02 2619 |   +0.13 1506 |   -6.37 2182 |  Ball St.
2253  Thomas Allard             =  -0.90      365  |   -0.07 1779 |   -0.82 2489 |   +2.51 1361 |  Penn St.
2254  Bastien Rieber            =  -0.90      376  |   +0.05 1636 |   -0.94 2593 |   -5.52 2106 |  Niagara
2255  John Squire               =  -0.90      313  |   -0.67 2337 |   -0.23 1883 |   -4.88 2042 |  New Hampshire
2256  Josh Ojianwuna            =  -0.90      116  |   -0.12 1836 |   -0.78 2447 |   +1.49 1451 |  Ohio St.
2257  Kilian Brockhoff          =  -0.90      136  |   -1.01 2605 |   +0.10 1538 |   -4.40 2008 |  Eastern Mich.
2258  Shamiere Green            =  -0.90      317  |   -1.65 2999 |   +0.75  856 |   -7.70 2305 |  Lindenwood
2259  Matthew Zobrist           =  -0.90      183  |   +0.13 1553 |   -1.04 2671 |   -3.40 1900 |  Belmont
2260  John Broom                =  -0.91      349  |   +1.51  459 |   -2.42 3201 |   -0.99 1680 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  AT Manyuon                =  -0.91      216  |   -0.91 2540 |   -0.00 1649 |  -21.11 3086 |  Jackson St.
2262  Braden Housley            =  -0.91      242  |   -0.21 1928 |   -0.71 2379 |   -3.62 1927 |  Utah Valley
2263  Lureon Walker             =  -0.91      115  |   -1.16 2726 |   +0.25 1376 |  -13.64 2768 |  Monmouth
2264  Kyler D'Augustino         =  -0.91      141  |   -1.12 2694 |   +0.20 1416 |   -2.14 1796 |  Ohio
2265  Carson Vis                =  -0.91      371  |   -0.12 1834 |   -0.79 2457 |   -7.81 2316 |  UNI
2266  Augusto Cassia            =  -0.92      236  |   -2.04 3127 |   +1.12  581 |   +2.52 1359 |  UTEP
2267  Brian Amuneke             =  -0.92      383  |   +1.01  747 |   -1.93 3125 |   -1.55 1731 |  Fresno St.
2268  Demari Williams           =  -0.92      107  |   +0.11 1578 |   -1.03 2656 |   -8.48 2367 |  UTSA
2269  JJ Chaikovsky             =  -0.92      139  |   +0.06 1625 |   -0.98 2616 |   -9.04 2416 |  Long Beach St.
2270  Clem Edomwonyin           =  -0.92      246  |   -0.87 2513 |   -0.05 1701 |   -3.90 1956 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Brandon Hall              =  -0.92      107  |   +0.01 1665 |   -0.93 2581 |   -0.63 1652 |  Duquesne
2272  Alexander Lesburt Jr.     =  -0.92      388  |   -0.46 2154 |   -0.47 2136 |   -4.05 1967 |  Merrimack
2273  De'Vion Lavergne          =  -0.92      289  |   -1.21 2758 |   +0.28 1329 |   -8.59 2383 |  Louisiana
2274  Josh Akpovwa              =  -0.93      136  |   -1.38 2864 |   +0.45 1129 |  -23.52 3132 |  Texas Southern
2275  Eli DeLaurier             =  -0.93      168  |   -0.09 1787 |   -0.84 2502 |   -4.83 2036 |  East Carolina
2276  Amare Hereford            =  -0.93      400  |   +0.14 1546 |   -1.07 2690 |  -14.77 2837 |  Milwaukee
2277  Isaiah Walter             =  -0.93      350  |   -0.06 1760 |   -0.87 2538 |   -4.06 1968 |  UMass Lowell
2278  Anthony Ruffolo           =  -0.93      420  |   -0.24 1957 |   -0.69 2367 |   -3.41 1903 |  Charleston So.
2279  Joseph Hunter             =  -0.93      142  |   +0.19 1492 |   -1.12 2725 |  -21.39 3093 |  Southern U.
2280  Jerimiyah Smith           =  -0.93      139  |   -0.34 2052 |   -0.60 2265 |   -7.47 2278 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kevin de Kovachich        =  -0.93      117  |   -0.72 2382 |   -0.21 1858 |   -6.47 2193 |  Middle Tenn.
2282  Rickey Paulding III       =  -0.94      130  |   -1.01 2612 |   +0.08 1568 |   -7.40 2271 |  Drexel
2283  TJ Robinson               =  -0.94      280  |   -0.03 1720 |   -0.91 2563 |   -3.30 1888 |  Longwood
2284  Tony Duckett              =  -0.94      274  |   -0.11 1820 |   -0.83 2494 |   -4.24 1991 |  UC Riverside
2285  Taison Chatman            =  -0.94      317  |   -0.19 1901 |   -0.76 2431 |   -0.20 1618 |  Utah
2286  Dalman Alexander          =  -0.94      229  |   -1.37 2854 |   +0.42 1167 |   -8.52 2375 |  Morehead St.
2287  Dennis Evans              =  -0.95      181  |   -1.36 2852 |   +0.42 1171 |   +8.14  847 |  Oregon St.
2288  Connor Lyons              =  -0.95      100  |   -1.49 2928 |   +0.55 1036 |  -13.58 2762 |  Bryant
2289  Caden Diggs               =  -0.95      120  |   +0.26 1424 |   -1.20 2783 |  -10.04 2510 |  Troy
2290  Alex Bruskotter           =  -0.95      162  |   -1.00 2599 |   +0.05 1601 |  -14.14 2800 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Jaylen Hunter-Coleman     =  -0.95      142  |   -0.37 2075 |   -0.58 2256 |   -5.37 2091 |  San Francisco
2292  Jaiden Haynes             =  -0.95      356  |   -0.54 2217 |   -0.42 2089 |   -6.68 2208 |  Youngstown St.
2293  Mathok Majok              =  -0.95      128  |   -0.46 2153 |   -0.49 2159 |   -9.21 2437 |  Charleston So.
2294  Dwayne Wimbley, Jr.       =  -0.95      360  |   -1.48 2923 |   +0.53 1048 |   -0.84 1664 |  Massachusetts
2295  David Fuchs               =  -0.95      228  |   -0.98 2589 |   +0.03 1618 |   -2.48 1821 |  Clemson
2296  Tey Barbour               =  -0.95      320  |   -0.11 1826 |   -0.84 2505 |   -9.95 2505 |  Harvard
2297  Ronald Jessamy            =  -0.96      164  |   -0.59 2258 |   -0.37 2040 |   +8.30  832 |  Texas St.
2298  Jordyn Kee                =  -0.96      151  |   -1.20 2757 |   +0.25 1371 |   -9.82 2496 |  Radford
2299  Jack Collins              =  -0.96      424  |   -1.46 2906 |   +0.50 1079 |  -10.00 2509 |  Monmouth
2300  Nick Coval                =  -0.96      111  |   -1.63 2990 |   +0.67  913 |   +2.54 1357 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  DJ Shine                  =  -0.96      334  |   -0.64 2308 |   -0.32 1974 |   -6.84 2220 |  West Florida
2302  Deuce Drake               =  -0.96      123  |   +0.36 1314 |   -1.33 2863 |   -5.65 2121 |  Temple
2303  Niko Abusara              =  -0.96      197  |   +0.08 1600 |   -1.05 2676 |   -4.93 2048 |  Dartmouth
2304  Peyton Heiss              =  -0.97      238  |   -0.84 2487 |   -0.12 1773 |   -2.87 1858 |  IU Indy
2305  Kevin Paul Jr.            =  -0.97      203  |   +0.16 1526 |   -1.13 2731 |  -11.55 2626 |  Alabama A&M
2306  Donovan Hunter            =  -0.97      193  |   +0.14 1545 |   -1.11 2719 |  -12.90 2718 |  Southern Ind.
2307  Yuto Yamanouchi-Williams  =  -0.97      166  |   -1.37 2855 |   +0.40 1186 |  -11.84 2651 |  Southern Ind.
2308  Anthony Robinson          =  -0.97      286  |   +0.77  944 |   -1.74 3060 |   +3.03 1305 |  Pepperdine
2309  Willan Marie-Anais        =  -0.97      230  |   -0.48 2170 |   -0.49 2161 |   -4.96 2055 |  Abilene Christian
2310  Jordan Briggs             =  -0.97      214  |   -0.67 2340 |   -0.30 1956 |  -15.71 2889 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Lenni Kunzewitsch         =  -0.98      214  |   +0.92  825 |   -1.90 3111 |   -5.08 2068 |  South Alabama
2312  Jack Riley                =  -0.98      312  |   -0.75 2406 |   -0.23 1884 |  -10.56 2549 |  Western Ill.
2313  Eli Pippins               =  -0.98      297  |   -0.80 2449 |   -0.18 1826 |  -22.39 3111 |  Mississippi Val.
2314  Mason Nicholson           =  -0.98      154  |   -0.27 1981 |   -0.72 2384 |   -6.15 2160 |  Georgia St.
2315  Randall Pettus II         =  -0.98      342  |   -0.35 2061 |   -0.63 2307 |   -6.75 2212 |  Elon
2316  Matija Samar              =  -0.99      222  |   +0.18 1504 |   -1.17 2761 |   -0.42 1637 |  Kansas City
2317  ArDarius Grayson          =  -0.99      294  |   +0.61 1074 |   -1.59 3006 |  -14.01 2788 |  Weber St.
2318  Julian Adigun             =  -0.99      108  |   -0.87 2508 |   -0.12 1770 |  -14.49 2822 |  Harvard
2319  Eric Mejia                =  -0.99      126  |   -0.77 2427 |   -0.21 1865 |   -6.96 2231 |  Fairfield
2320  Kenyon Goodin             =  -0.99      363  |   -0.77 2420 |   -0.22 1872 |   -7.30 2263 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Easton Reagan             =  -0.99      222  |   -1.70 3019 |   +0.71  883 |   -5.22 2077 |  UC Riverside
2322  Leon Horner               =  -0.99      314  |   +1.34  551 |   -2.33 3193 |   -5.02 2062 |  Jacksonville St.
2323  Leif Moeller              =  -0.99      286  |   -0.77 2422 |   -0.22 1875 |   +1.82 1429 |  UTEP
2324  Chris Komin               =  -0.99      350  |   +0.63 1061 |   -1.62 3021 |  -12.31 2672 |  Northern Ariz.
2325  Ethan Connery             =  -1.00      261  |   +0.44 1234 |   -1.44 2923 |   -7.82 2317 |  William & Mary
2326  Jose Roberto Tanchyn      =  -1.00      252  |   -1.80 3045 |   +0.80  815 |   -1.26 1704 |  San Diego
2327  Max Langenfeld            =  -1.00      299  |   -0.09 1790 |   -0.91 2568 |   -3.08 1870 |  Evansville
2328  Carter Hopoi              =  -1.00      307  |   -1.29 2807 |   +0.29 1323 |   +2.07 1397 |  Valparaiso
2329  Tyler Kropp               =  -1.01      225  |   -1.96 3107 |   +0.95  708 |   -7.66 2300 |  Washington St.
2330  Rashaan Mbemba            =  -1.01      217  |   -0.24 1955 |   -0.77 2442 |   -3.33 1894 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Jayden Teat               =  -1.01      265  |   -0.45 2152 |   -0.55 2227 |  -10.68 2563 |  Le Moyne
2332  Carson Schwieger          =  -1.01      177  |   -0.53 2213 |   -0.48 2147 |   -0.93 1672 |  Tulane
2333  AJ Patterson              =  -1.01      179  |   -0.74 2398 |   -0.27 1914 |   -2.65 1834 |  Air Force
2334  Aaron Womack III          =  -1.01      285  |   -0.66 2324 |   -0.35 2009 |  -15.64 2884 |  Milwaukee
2335  Sean Stewart              =  -1.01      125  |   -0.50 2187 |   -0.51 2183 |   +1.89 1422 |  Oregon
2336  Gerlouis Tokody           =  -1.01      119  |   -1.80 3049 |   +0.79  825 |  -24.92 3151 |  UMES
2337  Oswin Erhunmwunse         =  -1.02      192  |   -0.70 2367 |   -0.32 1975 |   +1.54 1449 |  Creighton
2338  Alex Kazanecki            =  -1.02      122  |   -0.68 2355 |   -0.34 1999 |   -6.23 2172 |  Delaware
2339  Aidan Able                =  -1.02      368  |   -1.39 2871 |   +0.37 1219 |  -11.44 2618 |  UMBC
2340  Caleb Zhu                 =  -1.03      136  |   -1.12 2697 |   +0.09 1552 |   -9.27 2446 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Hunter Carter             =  -1.03      187  |   -1.08 2653 |   +0.05 1602 |  -11.31 2610 |  Nicholls
2342  Evan Ramsey               =  -1.03      216  |   -0.35 2060 |   -0.68 2356 |   -7.95 2330 |  Wofford
2343  Edouard Benoit            =  -1.03      246  |   +0.16 1532 |   -1.19 2771 |   -4.12 1977 |  Lehigh
2344  Zion Sensley              =  -1.03      407  |   -0.43 2133 |   -0.60 2279 |   -1.67 1744 |  LMU (CA)
2345  Matheo Coffi              =  -1.03      340  |   -0.86 2504 |   -0.17 1815 |  -10.84 2581 |  NJIT
2346  Jaylan Ouwinga            =  -1.04      377  |   -0.54 2226 |   -0.49 2158 |   -3.59 1924 |  Toledo
2347  KaiMani Murdock           =  -1.04      173  |   -2.20 3166 |   +1.16  554 |  -11.47 2620 |  Lafayette
2348  Anthony Isaac Jr.         =  -1.04      260  |   -0.87 2517 |   -0.16 1810 |   -9.41 2460 |  Purdue Fort Wayne
2349  JJ Gray                   =  -1.04      189  |   +0.30 1382 |   -1.34 2864 |  -11.35 2613 |  Long Beach St.
2350  Tarris Bouie              =  -1.04      101  |   -0.85 2495 |   -0.19 1834 |   -2.01 1782 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Chance Puryear            =  -1.04      289  |   +0.18 1496 |   -1.23 2804 |   -9.26 2444 |  Indiana St.
2352  Ryan Curry                =  -1.05      387  |   -0.07 1774 |   -0.98 2618 |   -6.17 2162 |  Army West Point
2353  Max Frazier               =  -1.05      321  |   -1.41 2879 |   +0.36 1234 |   -9.48 2467 |  Hampton
2354  Eltramon Smith            =  -1.05      385  |   -0.16 1876 |   -0.89 2557 |   -4.48 2013 |  Ga. Southern
2355  DeVontes Cobbs            =  -1.05      138  |   -0.39 2102 |   -0.66 2338 |  -14.21 2806 |  Alabama A&M
2356  Chuck Hare                =  -1.05      188  |   -0.46 2155 |   -0.60 2270 |  -14.04 2792 |  Holy Cross
2357  Thiago Sucatzky           =  -1.06      324  |   +0.53 1143 |   -1.58 3001 |  -16.73 2937 |  Stetson
2358  Ante Beljan               =  -1.06      150  |   +0.38 1294 |   -1.44 2930 |   -8.44 2364 |  UNC Greensboro
2359  Zavier Fitch              =  -1.06      225  |   -0.48 2171 |   -0.58 2260 |  -11.42 2616 |  UNC Greensboro
2360  Veniamin Abosi            =  -1.06      197  |   -2.03 3123 |   +0.97  696 |   +0.19 1581 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Jaden Schutt              =  -1.07      416  |   -0.95 2570 |   -0.11 1768 |   -1.47 1716 |  Kansas St.
2362  Thomas Zorbas             =  -1.07      134  |   -0.65 2315 |   -0.42 2090 |  -11.82 2648 |  Oral Roberts
2363  Rich Barron               =  -1.07      151  |   -0.84 2480 |   -0.23 1887 |   -9.36 2456 |  Toledo
2364  Ore Odutayo               =  -1.07      287  |   -1.31 2818 |   +0.24 1384 |   -1.95 1773 |  Iona
2365  Musa Sagnia               =  -1.07      133  |   -0.87 2510 |   -0.20 1852 |   +2.41 1370 |  Virginia Tech
2366  Cameron Ward              =  -1.07      233  |   -0.04 1734 |   -1.03 2666 |   +7.00  947 |  Michigan St.
2367  Isaiah Manning            =  -1.08      222  |   -1.09 2665 |   +0.01 1637 |   -9.56 2473 |  Western Caro.
2368  Michael Eley              =  -1.08      254  |   -0.88 2518 |   -0.20 1849 |  -23.37 3128 |  Prairie View
2369  Jalyke Gaines-Wyatt       =  -1.08      441  |   -0.27 1991 |   -0.80 2468 |   -8.60 2384 |  Southern Miss.
2370  Thomas Ndong              =  -1.08      120  |   -0.05 1752 |   -1.03 2657 |   -0.40 1634 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Ethan Greenberg           =  -1.08      216  |   +1.01  756 |   -2.09 3155 |   -2.03 1784 |  Air Force
2372  Colby Garland             =  -1.08      308  |   -0.60 2273 |   -0.48 2154 |   -1.94 1769 |  Georgia Tech
2373  Anthony Parker            =  -1.09      335  |   -1.25 2782 |   +0.16 1464 |   -5.70 2127 |  Delaware St.
2374  Jake Blackburn            =  -1.09      149  |   -0.46 2157 |   -0.63 2308 |   -7.34 2267 |  Binghamton
2375  Jae'Coby Osborne          =  -1.09      299  |   -0.87 2511 |   -0.22 1879 |   -7.88 2323 |  New Mexico St.
2376  Robert Davis Jr.          =  -1.09      293  |   +0.50 1162 |   -1.60 3007 |   -8.03 2338 |  Troy
2377  Teshaun Steele            =  -1.10      371  |   -1.29 2809 |   +0.20 1428 |  -10.36 2535 |  New Haven
2378  Dylan Faulkner            =  -1.10      353  |   +0.19 1494 |   -1.28 2844 |   -0.34 1628 |  Clemson
2379  Truman Claytor IV         =  -1.10      477  |   -1.40 2877 |   +0.30 1299 |   -4.38 2003 |  Ga. Southern
2380  Jalen Harper              =  -1.10      155  |   -0.09 1789 |   -1.01 2647 |   +2.60 1351 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Hugo Tidare               =  -1.10      304  |   +0.41 1265 |   -1.51 2962 |   -9.24 2440 |  Lipscomb
2382  Jadin Collins-Roberts     =  -1.10      301  |   -1.80 3048 |   +0.70  894 |   -5.81 2134 |  Marist
2383  Cameron Williams          =  -1.11      172  |   -0.24 1952 |   -0.87 2536 |   -3.76 1947 |  Kent St.
2384  Nehemiah Turner           =  -1.11      154  |   -0.73 2385 |   -0.38 2048 |  -16.09 2906 |  Jacksonville
2385  Sidi Gueye                =  -1.11      171  |   +0.37 1309 |   -1.48 2950 |   -1.13 1694 |  Santa Clara
2386  Karmani Gregory           =  -1.11      305  |   -1.56 2958 |   +0.45 1131 |   -5.26 2079 |  Indiana St.
2387  Will Shortt               =  -1.11      181  |   -0.63 2292 |   -0.48 2145 |   -9.94 2503 |  Northern Ky.
2388  Josh Holloway             =  -1.11      146  |   -0.65 2310 |   -0.46 2131 |   -7.75 2312 |  Memphis
2389  Brenden Moss              =  -1.11      145  |   -0.99 2591 |   -0.12 1772 |   -4.43 2010 |  Kent St.
2390  Tyler Thompson            =  -1.11      265  |   -0.85 2491 |   -0.26 1912 |  -11.68 2638 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Brady Shoulders           =  -1.12      410  |   -0.39 2108 |   -0.72 2389 |   -9.58 2478 |  Mercer
2392  Steele Venters            =  -1.12      278  |   +0.62 1063 |   -1.74 3061 |   -0.67 1654 |  Washington
2393  Christopher Parker        =  -1.12      187  |   -2.43 3196 |   +1.31  457 |   -8.93 2413 |  South Carolina St.
2394  Bishop Boswell            =  -1.12      236  |   -0.69 2362 |   -0.42 2100 |   -2.53 1828 |  Maryland
2395  Jordan Brathwaite         =  -1.12      297  |   -0.92 2552 |   -0.19 1839 |   -8.62 2388 |  Yale
2396  Davion Cunningham         =  -1.12      119  |   -0.10 1808 |   -1.02 2652 |  -10.62 2557 |  Morehead St.
2397  Seifeldin Hendawy         =  -1.12      336  |   -0.09 1796 |   -1.03 2659 |  -10.59 2554 |  Winthrop
2398  Ayomi Odetoyinbo          =  -1.12      112  |   -1.40 2874 |   +0.28 1338 |  -11.82 2649 |  Colgate
2399  Louis Bond                =  -1.13      463  |   +0.83  896 |   -1.95 3130 |   -4.76 2028 |  Northeastern
2400  Casmir Chavis             =  -1.13      354  |   -1.82 3062 |   +0.70  895 |   -1.02 1682 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Dani Pounds               =  -1.13      199  |   -1.98 3111 |   +0.85  779 |  -10.99 2592 |  Louisiana
2402  Justin Burns              =  -1.13      160  |   -0.77 2426 |   -0.35 2014 |   -0.81 1661 |  Drake
2403  Brandin Cummings          =  -1.13      142  |   +0.30 1372 |   -1.43 2920 |   -7.24 2259 |  Memphis
2404  Malachi Johnson           =  -1.13      305  |   -0.93 2555 |   -0.20 1851 |  -12.44 2688 |  Idaho St.
2405  Josh Baldwin              =  -1.13      277  |   -0.10 1809 |   -1.03 2662 |   -7.53 2285 |  William & Mary
2406  Travis Torain             =  -1.13      372  |   +0.44 1237 |   -1.57 2995 |  -11.51 2622 |  FDU
2407  David Wilson              =  -1.13      209  |   -1.33 2823 |   +0.19 1432 |   -9.41 2458 |  SIUE
2408  Daquan Davis              =  -1.14      395  |   -0.86 2505 |   -0.27 1916 |  -12.69 2705 |  LIU
2409  Magnus Entenmann          =  -1.14      332  |   +0.36 1319 |   -1.50 2954 |  -17.34 2960 |  Stetson
2410  Ross Candelino            =  -1.14      439  |   -0.05 1745 |   -1.09 2704 |   -1.85 1760 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Stephen Osei              =  -1.14      125  |   -1.07 2652 |   -0.07 1717 |  -16.65 2931 |  Monmouth
2412  Harrison Pickett          =  -1.14      122  |   -1.56 2957 |   +0.42 1175 |  -34.89 3231 |  Ark.-Pine Bluff
2413  Mike White                =  -1.14      198  |   +0.24 1451 |   -1.38 2885 |  -17.80 2979 |  ULM
2414  Samuel Hincapie           =  -1.14      352  |   -0.05 1746 |   -1.09 2705 |   -7.09 2239 |  North Dakota
2415  Holden Pierre-Louis       =  -1.14      132  |   -1.11 2686 |   -0.04 1690 |  -17.86 2981 |  Quinnipiac
2416  Noah Amenhauser           =  -1.14      231  |   +0.38 1300 |   -1.52 2967 |   -9.44 2463 |  Long Beach St.
2417  Adrian Petkovic           =  -1.15      155  |   -0.78 2435 |   -0.36 2028 |   -3.86 1953 |  Drexel
2418  Miles Goodman             =  -1.15      124  |   -0.21 1935 |   -0.94 2586 |   -9.21 2435 |  UT Arlington
2419  Cameron Love              =  -1.15      142  |   +0.25 1436 |   -1.40 2901 |   -2.76 1846 |  Kansas City
2420  Saxton Simley             =  -1.16      162  |   -0.82 2466 |   -0.34 1991 |   -4.92 2047 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Kaiden Myers              =  -1.16      105  |   +0.01 1663 |   -1.16 2759 |   -5.94 2140 |  Rice
2422  Melakih Cunningham        =  -1.16      252  |   -0.21 1940 |   -0.94 2592 |  -10.93 2586 |  Missouri St.
2423  Sebastian Robinson        =  -1.16      215  |   +0.49 1175 |   -1.65 3032 |   -8.67 2392 |  A&M-Corpus Christi
2424  Jalen Haynes              =  -1.16      162  |   -0.09 1788 |   -1.07 2694 |   -1.47 1717 |  Dayton
2425  Tomas Valentiny           =  -1.16      153  |   -1.70 3022 |   +0.54 1039 |   +1.29 1462 |  Stony Brook
2426  Ray Adams                 =  -1.17      125  |   -0.24 1963 |   -0.93 2582 |   +2.95 1315 |  Seattle U
2427  JT Rock                   =  -1.18      105  |   -0.31 2030 |   -0.87 2535 |   -7.83 2319 |  Kansas St.
2428  Ian Smikle                =  -1.18      167  |   +0.04 1644 |   -1.22 2795 |  -10.97 2591 |  UNI
2429  Alex Constanza            =  -1.18      189  |   +0.30 1373 |   -1.48 2951 |   +0.83 1522 |  Pepperdine
2430  Brandon Hardy             =  -1.18      342  |   -0.24 1961 |   -0.94 2588 |   -6.76 2213 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Martins Kilups            =  -1.19      143  |   +0.25 1427 |   -1.44 2925 |  -12.36 2676 |  Oral Roberts
2432  Gage Howard               =  -1.19      144  |   -0.86 2498 |   -0.33 1984 |  -13.94 2783 |  Loyola Maryland
2433  Ousseynou Sambe           =  -1.19      158  |   -0.80 2453 |   -0.38 2056 |   -7.10 2240 |  UT Martin
2434  Jaelon Germany            =  -1.19      337  |   -0.89 2528 |   -0.30 1949 |  -11.64 2633 |  Holy Cross
2435  Phillip Tillman           =  -1.19      368  |   -1.19 2746 |   +0.00 1647 |  -16.61 2925 |  ULM
2436  Yohandry Ortiz            =  -1.19      150  |   -0.23 1950 |   -0.96 2603 |  -16.73 2938 |  LSU New Orleans
2437  Jace Posey                =  -1.19      330  |   +0.16 1529 |   -1.35 2870 |   -5.39 2095 |  UTRGV
2438  Kerrington Kiel           =  -1.20      327  |   -0.05 1749 |   -1.15 2744 |   -6.95 2229 |  Troy
2439  Antoine Almuttar          =  -1.20      286  |   -0.56 2237 |   -0.63 2310 |   -7.52 2283 |  Northwestern St.
2440  Jaylen Peterson           =  -1.20      373  |   -0.63 2294 |   -0.57 2243 |   -9.39 2457 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Peter Da Cruz             =  -1.20      180  |   -1.84 3065 |   +0.64  937 |  -10.89 2585 |  Hampton
2442  Kenyon Aguino             =  -1.20      130  |   -1.20 2754 |   -0.00 1653 |  -14.12 2798 |  Montana
2443  Landyn Colyer             =  -1.20      218  |   -1.46 2911 |   +0.26 1359 |   -6.39 2186 |  Middle Tenn.
2444  Ben Ndour                 =  -1.21      248  |   -2.47 3200 |   +1.27  487 |  -20.55 3069 |  Florida A&M
2445  Isaiah Brown              =  -1.21      121  |   +0.20 1476 |   -1.41 2909 |  -14.63 2833 |  North Florida
2446  Jaylon Johnson            =  -1.21      150  |   -1.35 2840 |   +0.14 1482 |  -12.30 2671 |  UNC Asheville
2447  Mateo Esmeraldo           =  -1.21      491  |   +0.21 1466 |   -1.43 2916 |   -8.81 2401 |  Lipscomb
2448  Hunter Te Ratana          =  -1.21      192  |   -1.10 2674 |   -0.11 1766 |  -18.15 2996 |  Mercyhurst
2449  Lucas Scroggins           =  -1.21      181  |   -0.91 2545 |   -0.30 1948 |   +0.84 1520 |  UIC
2450  SIMMMARTEN.SAADI          =  -1.21      150  |   +0.21 1473 |   -1.42 2911 |  -11.27 2609 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Hunter Vaughn             =  -1.21      175  |   -1.19 2748 |   -0.02 1666 |   -9.14 2428 |  Western Ill.
2452  Amar Hot                  =  -1.21      149  |   +0.39 1292 |   -1.60 3010 |  -12.62 2702 |  East Texas A&M
2453  Lewis Walker              =  -1.21      171  |   +0.62 1064 |   -1.84 3095 |   +0.94 1508 |  UCF
2454  Ja'Corey Lipkins          =  -1.21      293  |   -1.12 2691 |   -0.10 1750 |   -9.63 2480 |  UNC Asheville
2455  DeAndre Lewis             =  -1.22      171  |   -0.70 2368 |   -0.51 2185 |   -9.57 2475 |  Purdue Fort Wayne
2456  Jaden Newell              =  -1.22      138  |   +0.12 1561 |   -1.34 2866 |  -22.39 3110 |  Jacksonville
2457  Shadrak Lasu              =  -1.22      196  |   -1.37 2857 |   +0.15 1475 |  -11.22 2605 |  Eastern Ky.
2458  Jayden Cooper             =  -1.22      242  |   -1.36 2848 |   +0.14 1492 |   -3.28 1886 |  ETSU
2459  Andre Mills               =  -1.22      252  |   -0.35 2062 |   -0.87 2537 |   +1.10 1486 |  Maryland
2460  Kaleb Siler               =  -1.22      206  |   -1.14 2717 |   -0.08 1736 |   -6.03 2149 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Jack Medalie              =  -1.23      150  |   -1.08 2657 |   -0.14 1790 |  -13.54 2756 |  Stonehill
2462  Tristan Gross             =  -1.23      320  |   -1.67 3007 |   +0.44 1139 |   -8.86 2405 |  Radford
2463  Larry Hughes II           =  -1.23      249  |   -1.27 2790 |   +0.04 1605 |   -9.78 2492 |  Sacramento St.
2464  Carson Smith              =  -1.23      115  |   +0.30 1384 |   -1.53 2972 |  -14.58 2829 |  North Dakota St.
2465  Aidan Braccia             =  -1.23      124  |   -0.82 2470 |   -0.41 2085 |   -5.25 2078 |  San Francisco
2466  Jaylen Cross              =  -1.24      369  |   -0.18 1897 |   -1.05 2680 |   -5.06 2066 |  Coastal Carolina
2467  Anthony Finkley           =  -1.24      291  |   -1.03 2621 |   -0.21 1853 |   -7.04 2234 |  La Salle
2468  Omer Mayer                =  -1.24      173  |   -2.08 3140 |   +0.84  783 |   -0.89 1667 |  Purdue
2469  Maurice Vassel            =  -1.24      148  |   -1.39 2870 |   +0.15 1473 |  -19.57 3039 |  N.C. Central
2470  Johann Pautsch            =  -1.24      174  |   -0.17 1887 |   -1.07 2688 |  -13.56 2758 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Bukky Oboye               =  -1.24      207  |   +0.27 1405 |   -1.51 2964 |   +4.35 1197 |  Auburn
2472  Hayden Wood               =  -1.24      266  |   +0.15 1544 |   -1.39 2896 |  -14.51 2823 |  Jacksonville
2473  Jonny Jordan Jr.          =  -1.24      354  |   -0.93 2558 |   -0.31 1966 |  -10.17 2524 |  Omaha
2474  Kevin Kearney             =  -1.25      133  |   -0.44 2143 |   -0.81 2473 |  -12.86 2715 |  Manhattan
2475  Samuel Dada               =  -1.25      201  |   +0.20 1475 |   -1.46 2937 |  -10.33 2532 |  Western Caro.
2476  Stef van Bussel           =  -1.25      226  |   -0.89 2525 |   -0.37 2036 |   -5.38 2094 |  South Dakota
2477  Sean Blake                =  -1.26      307  |   -1.35 2843 |   +0.10 1548 |   -9.26 2445 |  Ball St.
2478  Torrey Brooks Jr          =  -1.26      297  |   -0.65 2312 |   -0.61 2285 |   -9.44 2464 |  Monmouth
2479  T.J. Caldwell             =  -1.26      257  |   -0.06 1761 |   -1.20 2777 |   -3.12 1875 |  UAB
2480  D'Aundre Samuels          =  -1.26      258  |   -0.05 1755 |   -1.21 2788 |   -0.15 1611 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Franck Emmou              =  -1.26      311  |   -0.34 2055 |   -0.92 2571 |   -3.39 1899 |  Tarleton St.
2482  Jalik Dunkley             =  -1.27      282  |   -1.16 2724 |   -0.11 1764 |  -11.93 2656 |  Robert Morris
2483  Jordan Gabriel            =  -1.27      225  |   -0.98 2586 |   -0.28 1934 |   -6.56 2199 |  Marist
2484  Mambourou Mara            =  -1.27      226  |   +0.01 1661 |   -1.28 2837 |   +0.76 1530 |  Houston Christian
2485  Mark Brown                =  -1.27      320  |   -0.01 1698 |   -1.26 2819 |  -10.09 2513 |  Utah Tech
2486  Drew Haffner              =  -1.27      163  |   -0.12 1835 |   -1.15 2748 |   -7.20 2252 |  Abilene Christian
2487  Jahni Summers             =  -1.27      337  |   -0.67 2334 |   -0.60 2281 |   -3.29 1887 |  South Dakota
2488  Cam Cole                  =  -1.27      306  |   -1.79 3042 |   +0.51 1067 |   -9.92 2500 |  Navy
2489  Chris Morgan              =  -1.28      190  |   -0.78 2431 |   -0.50 2167 |  -10.35 2534 |  Purdue Fort Wayne
2490  Jacob Taylor              =  -1.28      363  |   -1.48 2920 |   +0.20 1424 |   -4.51 2016 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Cooper Kesler             =  -1.28      387  |   -0.28 1997 |   -1.00 2635 |   -8.04 2340 |  Lafayette
2492  Ray Cuevas                =  -1.28      219  |   -2.63 3210 |   +1.35  432 |   -6.10 2152 |  Brown
2493  Jalen Kampen              =  -1.28      214  |   -0.39 2097 |   -0.89 2552 |  -11.35 2612 |  Central Mich.
2494  Richie Rosa               =  -1.28      150  |   -1.32 2821 |   +0.05 1603 |  -18.43 3006 |  Rider
2495  Garrett Shoemaker         =  -1.28      310  |   +0.87  861 |   -2.15 3168 |  -12.02 2663 |  Southeastern La.
2496  Maxime Carrio             =  -1.28      133  |   -0.54 2222 |   -0.74 2408 |  -13.07 2734 |  East Texas A&M
2497  Robert Cowherd            =  -1.29      229  |   -0.42 2126 |   -0.87 2534 |  -17.45 2964 |  ULM
2498  Kyle Marshall             =  -1.29      119  |   -0.82 2462 |   -0.47 2142 |  -17.35 2961 |  Bucknell
2499  Talon Todd                =  -1.29      117  |   +0.29 1388 |   -1.59 3002 |   -9.15 2429 |  Austin Peay
2500  Mekhi Fitts               =  -1.29      286  |   -1.28 2795 |   -0.02 1665 |   -9.80 2493 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Babacar Sane              =  -1.30      140  |   -0.24 1953 |   -1.06 2685 |   +3.76 1253 |  St. John's (NY)
2502  N'famara Dabo             =  -1.30      338  |   -0.89 2523 |   -0.41 2087 |   -3.32 1892 |  Brown
2503  Always Wright             =  -1.30      147  |   -0.02 1707 |   -1.28 2839 |  -10.10 2516 |  UTRGV
2504  Michael Collins           =  -1.31      214  |   -0.23 1949 |   -1.08 2699 |   -2.35 1815 |  Lamar University
2505  Dawson Baker              =  -1.31      110  |   -1.13 2706 |   -0.17 1821 |   +5.41 1102 |  BYU
2506  Jack Karasinski           =  -1.31      295  |   -0.28 1999 |   -1.03 2661 |   -6.25 2174 |  Northwestern
2507  Jinup Dobuol              =  -1.31      144  |   -1.70 3020 |   +0.39 1196 |  -14.40 2817 |  Monmouth
2508  Daivion Traylor           =  -1.31      238  |   -0.31 2035 |   -1.00 2634 |  -13.09 2735 |  Western Ill.
2509  Jack Smiley               =  -1.31      328  |   -0.20 1918 |   -1.11 2716 |   -3.23 1880 |  Belmont
2510  Omer Suljanovic           =  -1.31      143  |   +0.11 1574 |   -1.42 2912 |   -2.01 1781 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Courtney Wallace          =  -1.31      263  |   -1.42 2884 |   +0.10 1541 |   -7.93 2327 |  Yale
2512  Arius Alijosius           =  -1.32      295  |   -1.68 3013 |   +0.37 1224 |  -11.65 2635 |  Holy Cross
2513  Jael Martin               =  -1.32      242  |   -1.01 2609 |   -0.31 1961 |   -5.38 2092 |  CSUN
2514  Christian Barnes          =  -1.32      126  |   -0.72 2378 |   -0.60 2275 |  -15.62 2883 |  South Carolina St.
2515  Jon Carroll               =  -1.32      349  |   -0.60 2271 |   -0.72 2386 |   -1.88 1762 |  Drake
2516  Najimi George             =  -1.32      125  |   -0.66 2323 |   -0.67 2345 |   -8.52 2374 |  Samford
2517  KJ Garris Jr              =  -1.33      250  |   -0.26 1974 |   -1.07 2693 |  -14.83 2840 |  Robert Morris
2518  Thomas Duchamp            =  -1.33      245  |   -1.44 2898 |   +0.11 1524 |  -12.94 2721 |  East Texas A&M
2519  Treysen Eaglestaff        =  -1.33      201  |   -0.10 1797 |   -1.24 2808 |   -9.43 2461 |  UC San Diego
2520  Edir Ortiz                =  -1.34      229  |   -0.33 2044 |   -1.01 2646 |  -11.17 2600 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Cam McDaniels             =  -1.34      241  |   -0.34 2051 |   -1.00 2641 |   +2.31 1380 |  UTEP
2522  RJ Smith                  =  -1.34      180  |   -1.46 2910 |   +0.12 1515 |   -9.65 2483 |  La Salle
2523  Tanner Cuff               =  -1.35      228  |   -0.74 2391 |   -0.61 2288 |   +0.35 1571 |  Hawaii
2524  Alec Anigbata             =  -1.35      341  |   -1.47 2912 |   +0.12 1517 |   -1.25 1703 |  Utah
2525  Ebenezer Ogoh             =  -1.35      118  |   -1.02 2615 |   -0.33 1988 |  -24.46 3146 |  UMES
2526  SAM.SIMMONS               =  -1.36      134  |   -0.41 2119 |   -0.95 2594 |   -5.60 2115 |  Richmond
2527  Leo Beath                 =  -1.36      259  |   -0.01 1685 |   -1.35 2869 |   -8.05 2343 |  UC San Diego
2528  Brock Scholl              =  -1.36      145  |   -0.97 2578 |   -0.39 2060 |  -15.20 2859 |  Omaha
2529  Makai Kvamme              =  -1.36      356  |   -0.40 2115 |   -0.96 2599 |  -10.77 2574 |  Western Ill.
2530  Steven Reynolds III       =  -1.36      222  |   -1.12 2695 |   -0.25 1893 |  -10.28 2530 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Cameron McNamee           =  -1.37      256  |   +0.62 1066 |   -1.99 3141 |   -3.97 1962 |  Dartmouth
2532  TRE.BLASSINGAME           =  -1.37      239  |   -1.19 2745 |   -0.18 1823 |   -8.02 2337 |  William & Mary
2533  Villiam Garcia Adsten     =  -1.37      153  |   -1.96 3110 |   +0.60  984 |  -13.34 2748 |  Maine
2534  Alex Cotton               =  -1.37      262  |   -1.57 2964 |   +0.20 1426 |   -4.52 2017 |  Howard
2535  Deuce Jones               =  -1.37      351  |   -0.46 2156 |   -0.91 2566 |   -2.48 1822 |  UAB
2536  Chamberlain Burgess       =  -1.38      244  |   -0.80 2454 |   -0.58 2251 |  -14.59 2830 |  Weber St.
2537  Rich Brisco               =  -1.38      291  |   -1.10 2684 |   -0.28 1925 |  -16.07 2904 |  Rider
2538  Jamil Miller              =  -1.39      313  |   -0.90 2538 |   -0.48 2150 |  -11.97 2659 |  Eastern Wash.
2539  Junior Sileu              =  -1.39      106  |   -0.83 2476 |   -0.56 2232 |  -19.67 3043 |  Nicholls
2540  Leroy Kelly IV            =  -1.39      335  |   -1.13 2707 |   -0.26 1906 |   -6.19 2166 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Nasir Muhammad            =  -1.39      301  |   -1.33 2826 |   -0.06 1708 |   -4.37 2002 |  Delaware St.
2542  Chris Walker              =  -1.39      329  |   -1.01 2613 |   -0.38 2049 |  -15.06 2851 |  Norfolk St.
2543  Jahki Howard              =  -1.39      311  |   +0.67 1028 |   -2.06 3152 |  -13.62 2767 |  LIU
2544  Clayton Everett, Jr       =  -1.40      153  |   -1.87 3077 |   +0.48 1105 |  -13.59 2764 |  South Carolina St.
2545  Ollie Engen               =  -1.40      511  |   -1.20 2751 |   -0.20 1848 |   -8.07 2345 |  UAlbany
2546  Cam Gillus                =  -1.40      460  |   -1.98 3112 |   +0.58  998 |   -2.16 1797 |  Howard
2547  Brandon Arnold            =  -1.40      132  |   -1.57 2966 |   +0.18 1453 |  -11.18 2601 |  Marist
2548  Delyle Williams           =  -1.40      207  |   -0.64 2309 |   -0.76 2433 |  -19.92 3052 |  Jackson St.
2549  Yaniel Rivera             =  -1.40      292  |   -1.43 2890 |   +0.03 1628 |   -6.12 2154 |  Abilene Christian
2550  Luke Soden                =  -1.40      304  |   +0.27 1409 |   -1.67 3042 |  -10.93 2587 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  PJ Farmer                 =  -1.40      214  |   -0.03 1722 |   -1.37 2879 |  -11.43 2617 |  Southeast Mo. St.
2552  Dante Kearse              =  -1.41      266  |   -0.01 1689 |   -1.40 2904 |   -8.42 2362 |  Queens (NC)
2553  Symon Ghai                =  -1.41      102  |   -0.74 2400 |   -0.67 2346 |  -15.87 2894 |  Northwestern
2554  Misha Bednostin           =  -1.41      143  |   -1.61 2985 |   +0.20 1423 |  -14.30 2811 |  Lafayette
2555  Jordan Cain               =  -1.41      111  |   -1.91 3088 |   +0.49 1084 |  -13.82 2777 |  Western Ill.
2556  Gabrielius Bubnys         =  -1.41      154  |   -0.04 1739 |   -1.37 2881 |   -8.53 2377 |  UT Martin
2557  Miles Klapper             =  -1.41      300  |   +0.09 1590 |   -1.50 2958 |   -5.97 2143 |  Idaho
2558  Christian Jones           =  -1.42      371  |   -0.45 2146 |   -0.97 2612 |   -4.53 2018 |  UMass Lowell
2559  Casey Jones               =  -1.43      138  |   -1.21 2762 |   -0.21 1864 |  -10.37 2537 |  Washington St.
2560  Quante Berry              =  -1.43      344  |   -0.15 1862 |   -1.28 2843 |   +1.10 1484 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Justin McCarter           =  -1.43      221  |   -0.52 2198 |   -0.91 2567 |  -10.58 2552 |  Eastern Ky.
2562  Ralfs Rudusans            =  -1.43      114  |   -1.10 2685 |   -0.33 1985 |  -10.49 2542 |  Lehigh
2563  Ashton Williamson         =  -1.43      161  |   -1.17 2731 |   -0.26 1913 |  -14.06 2794 |  Purdue Fort Wayne
2564  Cian Medley               =  -1.43      405  |   -1.13 2703 |   -0.31 1960 |   -2.69 1838 |  East Carolina
2565  Jaquan Johnson            =  -1.44      216  |   -0.90 2530 |   -0.54 2208 |   +6.48  991 |  Iowa St.
2566  Travelle Bryson           =  -1.44      162  |   -0.41 2122 |   -1.03 2663 |  -13.12 2737 |  Western Caro.
2567  Junseok Yeo               =  -1.45      226  |   -2.05 3135 |   +0.61  969 |   +6.74  965 |  Seattle U
2568  Abdullah Amzil            =  -1.45      199  |   -1.09 2667 |   -0.36 2023 |  -14.46 2820 |  Loyola Maryland
2569  Davee Flowers             =  -1.45      166  |   -0.19 1909 |   -1.25 2816 |  -15.62 2882 |  Western Ill.
2570  Ace Talbert               =  -1.45      233  |   -1.01 2611 |   -0.44 2115 |  -16.00 2899 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Elton Smith               =  -1.46      128  |   -0.81 2459 |   -0.65 2324 |   -8.45 2365 |  ETSU
2572  All Wright                =  -1.46      339  |   -0.51 2194 |   -0.95 2596 |   -2.51 1827 |  LMU (CA)
2573  Kam Martin                =  -1.46      359  |   -0.30 2026 |   -1.16 2754 |   -6.89 2223 |  Denver
2574  Fontaine Williams, Jr.    =  -1.47      332  |   -1.04 2634 |   -0.42 2097 |  -12.58 2699 |  Southeast Mo. St.
2575  Antonio Shannon           =  -1.47      220  |   -0.26 1978 |   -1.21 2789 |   -8.61 2385 |  Grambling
2576  Langston Hackworth        =  -1.47      113  |   -0.63 2295 |   -0.84 2499 |  -15.51 2877 |  Presbyterian
2577  Hermann Koffi             =  -1.47      119  |   -0.65 2319 |   -0.81 2479 |   -8.68 2394 |  App State
2578  Gianni Cobb               =  -1.47      315  |   -1.89 3085 |   +0.42 1162 |   -8.13 2347 |  SIUE
2579  Ethan Duncan              =  -1.47      241  |   -0.63 2299 |   -0.84 2504 |   -8.81 2402 |  California Baptist
2580  Trey Perry                =  -1.48      385  |   -0.92 2549 |   -0.56 2230 |   -6.40 2188 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Roger Fabrega Urpina      =  -1.48      392  |   -0.05 1747 |   -1.43 2918 |   -1.51 1724 |  Fresno St.
2582  Mykolaus Ivanauskas       =  -1.48      150  |   -1.18 2739 |   -0.30 1945 |   -5.48 2100 |  NIU
2583  Jayden Wright             =  -1.48      255  |   -0.75 2403 |   -0.73 2399 |  -16.63 2927 |  Eastern Ill.
2584  Xavier Abreu              =  -1.48      275  |   -0.28 1995 |   -1.21 2787 |   -3.41 1902 |  Col. of Charleston
2585  Bencao Vungo              =  -1.48      347  |   -1.03 2624 |   -0.45 2123 |  -20.29 3060 |  Texas Southern
2586  Dehrio McCaskill          =  -1.49      241  |   -0.96 2574 |   -0.53 2203 |   -8.49 2371 |  SIUE
2587  Chip Brunt                =  -1.49      108  |   -1.43 2893 |   -0.06 1710 |  -23.39 3129 |  Jackson St.
2588  Iverson King              =  -1.49      179  |   -0.43 2134 |   -1.06 2686 |  -10.72 2566 |  Presbyterian
2589  Malik Johnson             =  -1.49      114  |   -0.47 2166 |   -1.02 2655 |  -17.73 2976 |  Idaho St.
2590  Justin Menard             =  -1.50      248  |   -0.67 2339 |   -0.83 2492 |   -2.28 1810 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Abdou Khadre Kébé         =  -1.50      392  |   -1.20 2752 |   -0.30 1958 |  -12.56 2696 |  Mount St. Mary's
2592  Leandro Gysel             =  -1.50      308  |   -1.35 2839 |   -0.15 1799 |  -11.81 2647 |  Le Moyne
2593  Chris Lockett Jr.         =  -1.51      383  |   -0.28 2000 |   -1.23 2803 |   -5.86 2138 |  Jacksonville St.
2594  Bobby Cannon              =  -1.51      214  |   -0.74 2394 |   -0.77 2440 |  -27.97 3190 |  Alcorn
2595  Rashaad Williams          =  -1.51      275  |   -1.10 2680 |   -0.41 2081 |   -5.38 2093 |  Ga. Southern
2596  Ahmed Nedal Abdelrahman   =  -1.51      194  |   -0.00 1682 |   -1.51 2963 |  -21.89 3104 |  Texas Southern
2597  Isaiah Campbell-Finch     =  -1.51      180  |   -0.62 2290 |   -0.89 2555 |   -6.78 2218 |  Samford
2598  Ryan Abelman              =  -1.51      331  |   +0.68 1013 |   -2.20 3176 |  -13.56 2759 |  Northern Ariz.
2599  Erik Oliver-Bush          =  -1.52      287  |   -2.89 3226 |   +1.38  422 |   -7.13 2245 |  New Hampshire
2600  Justin Payne              =  -1.52      109  |   -1.38 2861 |   -0.14 1789 |  -17.96 2986 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Lyndell Buckingham Jr.    =  -1.53      183  |   -0.31 2028 |   -1.22 2797 |  -20.63 3070 |  Jacksonville
2602  Miles Mitchell            =  -1.53      117  |   -1.69 3015 |   +0.16 1463 |  -18.10 2993 |  Norfolk St.
2603  Duane Thompson            =  -1.54      275  |   -0.79 2438 |   -0.75 2417 |   -8.89 2411 |  Bryant
2604  Michael Montano           =  -1.54      148  |   -0.44 2135 |   -1.10 2710 |  -18.28 2999 |  Southern Miss.
2605  De'Undrae Perteete        =  -1.54      189  |   -0.89 2524 |   -0.66 2335 |   -8.99 2415 |  UC Riverside
2606  Jerry Ashley Jr.          =  -1.54      281  |   -1.21 2761 |   -0.34 1992 |   -9.52 2469 |  Navy
2607  Dylan Anderson            =  -1.55      127  |   -0.79 2447 |   -0.75 2430 |  -21.69 3099 |  Northern Ariz.
2608  Marcus Banks              =  -1.55      312  |   -1.16 2725 |   -0.39 2065 |  -12.02 2662 |  The Citadel
2609  Camarion Bead             =  -1.55      111  |   -1.01 2606 |   -0.54 2219 |  -15.87 2895 |  Central Ark.
2610  Doyel Cockrill III        =  -1.56      349  |   -0.99 2598 |   -0.56 2239 |  -11.79 2645 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Miikka Muurinen           =  -1.56      229  |   -0.14 1853 |   -1.42 2910 |   +4.57 1182 |  Arkansas
2612  Naas Cunningham           =  -1.56      254  |   -0.61 2283 |   -0.94 2591 |   -7.70 2302 |  Jacksonville St.
2613  Quincy Allen              =  -1.56      309  |   -0.27 1989 |   -1.29 2848 |  -12.87 2716 |  Southeastern La.
2614  Reece Robinson            =  -1.56      181  |   -0.03 1725 |   -1.53 2973 |   -5.56 2112 |  North Texas
2615  Parrish Edmond, Jr.       =  -1.57      210  |   +0.25 1437 |   -1.81 3086 |   -3.63 1928 |  Siena
2616  Mobi Ikegwuruka           =  -1.57      164  |   -0.40 2112 |   -1.17 2764 |  -10.78 2577 |  Troy
2617  Gavin Griffiths           =  -1.57      346  |   -0.30 2020 |   -1.27 2832 |   -3.48 1912 |  Temple
2618  John Awoke                =  -1.57      156  |   -0.00 1681 |   -1.57 2996 |  -11.25 2607 |  Morgan St.
2619  Noah Collier              =  -1.58      287  |   -0.64 2307 |   -0.93 2585 |   -7.17 2248 |  La Salle
2620  Joe Hurlburt              =  -1.58      318  |   -0.01 1690 |   -1.57 2997 |  -12.89 2717 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Eddie Placer              =  -1.58      306  |   -0.02 1704 |   -1.56 2989 |   -7.59 2292 |  North Florida
2622  Antoine Shannon           =  -1.60      152  |   -0.95 2571 |   -0.64 2318 |  -14.45 2819 |  Grambling
2623  Nate Guerengomba          =  -1.60      206  |   -0.05 1751 |   -1.55 2983 |  -17.65 2971 |  Quinnipiac
2624  Yesan Warren              =  -1.60      157  |   -1.17 2735 |   -0.43 2104 |  -14.75 2836 |  Southern Ind.
2625  Trevor Best               =  -1.60      343  |   -1.04 2631 |   -0.56 2240 |   -3.38 1898 |  East Carolina
2626  Vinny Sigona              =  -1.60      261  |   -0.71 2371 |   -0.90 2561 |  -18.84 3020 |  Canisius
2627  Parby Kabamba             =  -1.60      133  |   -0.46 2161 |   -1.14 2739 |  -13.02 2730 |  Radford
2628  Armonii Benjamin          =  -1.61      105  |   -0.77 2429 |   -0.83 2496 |  -29.86 3208 |  Southern U.
2629  Tom Beattie               =  -1.61      184  |   -0.07 1775 |   -1.54 2978 |   -9.77 2490 |  UC San Diego
2630  Collin Kuhl               =  -1.61      220  |   +0.59 1086 |   -2.20 3177 |  -20.47 3066 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Tycen McDaniels           =  -1.61      228  |   -0.81 2455 |   -0.80 2467 |   -9.04 2417 |  UT Arlington
2632  Declan Ryan               =  -1.61      151  |   -0.47 2167 |   -1.14 2736 |  -18.56 3011 |  Holy Cross
2633  Jordan Mathews            =  -1.61      181  |   -1.28 2799 |   -0.33 1986 |  -13.49 2752 |  Saint Peter's
2634  Jah'Likai King            =  -1.62      351  |   +0.48 1186 |   -2.09 3157 |   -7.48 2280 |  Little Rock
2635  Latif Diouf               =  -1.62      254  |   -0.56 2238 |   -1.06 2684 |   -3.63 1930 |  Kent St.
2636  Ryan Tolliver             =  -1.62      205  |   -0.83 2477 |   -0.79 2452 |  -10.70 2565 |  Northern Ky.
2637  Adam Boyd                 =  -1.62      283  |   -1.60 2981 |   -0.01 1663 |   -3.25 1885 |  Louisiana Tech
2638  Will Mortimore            =  -1.62      152  |   +0.21 1470 |   -1.83 3091 |   -8.48 2369 |  Col. of Charleston
2639  Dan Civello               =  -1.62      158  |   +0.00 1670 |   -1.63 3022 |   -7.84 2320 |  Dartmouth
2640  Robbie Long III           =  -1.62      218  |   -1.34 2831 |   -0.28 1928 |  -12.32 2673 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Amont'e Allen-Johnson     =  -1.63      346  |   -0.23 1951 |   -1.39 2900 |  -10.76 2572 |  USC Upstate
2642  Darryl Simmons II         =  -1.63      111  |   -0.71 2370 |   -0.92 2574 |   -4.98 2058 |  Villanova
2643  Daniil Glazkov            =  -1.63      113  |   -1.52 2943 |   -0.11 1763 |  -13.91 2781 |  Vermont
2644  Zion Stanford             =  -1.63      348  |   -1.13 2702 |   -0.51 2182 |   -1.15 1697 |  Towson
2645  Joshua Ingram             =  -1.64      275  |   -0.25 1967 |   -1.39 2898 |   -5.99 2145 |  Lehigh
2646  Gavin Welch               =  -1.64      318  |   -0.56 2241 |   -1.07 2697 |  -17.63 2970 |  Eastern Ill.
2647  Jacob Huggins             =  -1.64      186  |   -0.65 2311 |   -0.99 2632 |   -6.29 2177 |  Princeton
2648  Clayton Mpiana            =  -1.64      177  |   -0.52 2203 |   -1.12 2724 |  -16.67 2932 |  Montana
2649  Greyson Uelmen            =  -1.64      359  |   -0.20 1915 |   -1.44 2928 |   -8.83 2403 |  UNI
2650  Halon Rawlins             =  -1.64      241  |   -1.21 2759 |   -0.44 2113 |   -2.99 1863 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  D'Andre Harrison          =  -1.64      207  |   -0.96 2572 |   -0.69 2365 |  -15.07 2852 |  Loyola Maryland
2652  EJ King                   =  -1.64       99  |   -0.33 2043 |   -1.32 2859 |  -18.35 3003 |  North Ala.
2653  Daniel Johnson            =  -1.64      310  |   -0.37 2080 |   -1.27 2831 |  -15.23 2860 |  Bethune-Cookman
2654  Stephen Williams          =  -1.64      302  |   +0.19 1490 |   -1.84 3093 |   -6.14 2157 |  South Alabama
2655  Wyatt Triestman           =  -1.65      150  |   -1.72 3028 |   +0.08 1573 |  -13.34 2747 |  Maine
2656  TJ.COPE                   =  -1.65      272  |   -1.41 2880 |   -0.24 1888 |   -8.79 2400 |  Tarleton St.
2657  Daye Kaba                 =  -1.65      104  |   -0.14 1860 |   -1.51 2960 |  -19.59 3041 |  Wagner
2658  Kyle Grill                =  -1.65      155  |   -1.91 3087 |   +0.26 1363 |   -8.53 2378 |  Bradley
2659  Marquintez Dixon          =  -1.66      159  |   -0.90 2536 |   -0.75 2428 |  -21.79 3101 |  Alabama St.
2660  Omer Hamama               =  -1.66      162  |   -0.39 2098 |   -1.27 2828 |  -14.30 2812 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Eze Wali                  =  -1.66      266  |   -0.11 1819 |   -1.55 2985 |   -8.59 2382 |  West Florida
2662  Jeremiah Hammond          =  -1.66      211  |   +0.15 1539 |   -1.81 3085 |  -13.52 2753 |  Northern Colo.
2663  Malek Archie              =  -1.66      133  |   -0.98 2587 |   -0.68 2353 |  -20.47 3067 |  Lindenwood
2664  Charles Barnes            =  -1.66      216  |   -0.70 2365 |   -0.96 2606 |  -11.91 2653 |  UNC Greensboro
2665  Marcus Eaves              =  -1.66      204  |   +0.56 1117 |   -2.22 3183 |  -13.86 2779 |  Southeast Mo. St.
2666  Griffin Barrouk           =  -1.67      409  |   +0.99  771 |   -2.66 3224 |   -8.64 2389 |  Sacred Heart
2667  Camaren Sparrow           =  -1.67      379  |   -1.48 2924 |   -0.19 1833 |  -16.80 2944 |  Coppin St.
2668  Logan Threatt             =  -1.67      151  |   -0.58 2257 |   -1.09 2701 |  -11.99 2660 |  Denver
2669  Kaan Onat                 =  -1.67      179  |   -1.24 2777 |   -0.43 2106 |   -7.08 2238 |  UT Martin
2670  Zach Matulu               =  -1.67      334  |   -0.62 2286 |   -1.05 2681 |  -10.43 2540 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Mike Evbagharu            =  -1.68      275  |   -0.25 1965 |   -1.43 2921 |  -13.12 2738 |  North Ala.
2672  Matar Diop                =  -1.68      121  |   -1.03 2623 |   -0.65 2326 |  -20.43 3065 |  Lindenwood
2673  Kade Speckman             =  -1.68      127  |   -1.32 2819 |   -0.36 2031 |  -17.91 2982 |  Indiana St.
2674  Spencer Elliott           =  -1.68      149  |   -1.12 2698 |   -0.56 2235 |   -2.04 1785 |  UNCW
2675  Rashaad Davis             =  -1.68      295  |   +0.01 1667 |   -1.69 3048 |  -15.10 2853 |  Southern Utah
2676  Hunter Caldwell           =  -1.69      230  |   -0.50 2183 |   -1.19 2773 |  -12.71 2707 |  Northern Colo.
2677  Clarence Payia            =  -1.69      115  |   -0.84 2484 |   -0.85 2516 |  -14.24 2807 |  Green Bay
2678  Nelson Lamizana           =  -1.69      101  |   -1.06 2646 |   -0.63 2301 |  -28.71 3195 |  Coppin St.
2679  Cam Estevez               =  -1.69      253  |   -1.73 3032 |   +0.04 1609 |  -21.43 3094 |  Wagner
2680  Curtis Stinson Jr.        =  -1.70      282  |   -1.34 2829 |   -0.36 2020 |  -14.52 2825 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Samu Adler                =  -1.70      257  |   -1.67 3005 |   -0.03 1683 |   +1.57 1444 |  Butler
2682  Caden Harris              =  -1.70      241  |   -0.82 2464 |   -0.88 2547 |  -13.67 2771 |  North Ala.
2683  Damarion Bonds            =  -1.71      215  |   -0.94 2561 |   -0.77 2441 |  -21.01 3081 |  Alabama St.
2684  Yvens Paul                =  -1.71      188  |   -0.69 2358 |   -1.02 2654 |  -15.00 2847 |  Eastern Ky.
2685  Sublime Gbiegba           =  -1.71      201  |   -0.24 1960 |   -1.47 2947 |   -9.20 2432 |  Vermont
2686  Ryan Bewley               =  -1.71      223  |   -1.18 2740 |   -0.53 2200 |  -17.57 2969 |  LIU
2687  Isaiah Alexander          =  -1.71      332  |   -0.54 2220 |   -1.18 2766 |   -6.92 2226 |  West Florida
2688  Arman Madi                =  -1.72      146  |   -1.35 2836 |   -0.37 2041 |  -13.69 2773 |  Sacramento St.
2689  Justin Redmond            =  -1.72      344  |   -0.52 2201 |   -1.20 2778 |  -12.55 2694 |  West Ga.
2690  Kjay Bradley              =  -1.72      316  |   -1.19 2744 |   -0.53 2198 |   -1.28 1706 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Michael Parrotta          =  -1.72      166  |   -1.31 2817 |   -0.41 2080 |  -15.79 2892 |  Quinnipiac
2692  Rokas Zilys               =  -1.72      204  |   -0.30 2017 |   -1.42 2914 |   -7.94 2328 |  VMI
2693  Tyrese Lacey              =  -1.72      222  |   -0.50 2186 |   -1.22 2799 |   -9.10 2423 |  Little Rock
2694  Bo Aldridge               =  -1.72      329  |   +0.36 1322 |   -2.08 3154 |  -11.52 2624 |  East Texas A&M
2695  Semaj Carter              =  -1.72      118  |   -1.13 2704 |   -0.60 2267 |  -19.70 3045 |  Montana
2696  Fazl Oshodi               =  -1.72      179  |   -0.67 2338 |   -1.05 2682 |   -4.23 1990 |  Marshall
2697  Ismail Habib              =  -1.72      398  |   -1.22 2768 |   -0.50 2174 |  -14.49 2821 |  UIW
2698  Joven Dulay               =  -1.73      147  |   -0.44 2138 |   -1.29 2846 |  -15.71 2887 |  Idaho St.
2699  Derek Edmond              =  -1.73      366  |   -1.77 3037 |   +0.03 1614 |  -10.83 2579 |  USC Upstate
2700  Bryce Eaton               =  -1.73      313  |   -1.92 3090 |   +0.18 1445 |   -9.32 2450 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Robert Hinton             =  -1.74      344  |   -0.69 2361 |   -1.04 2675 |  -11.52 2623 |  Harvard
2702  Trey Simpson              =  -1.74      150  |   -1.58 2969 |   -0.15 1801 |   -7.97 2331 |  Kennesaw St.
2703  Tyler Wagner              =  -1.74      233  |   -0.63 2298 |   -1.10 2712 |  -11.84 2650 |  North Dakota
2704  Jaylen Wharton            =  -1.74      127  |   -0.91 2543 |   -0.83 2495 |  -30.03 3210 |  Prairie View
2705  Matthew Hampton           =  -1.74      342  |   -0.96 2573 |   -0.79 2454 |   -0.49 1641 |  Chattanooga
2706  Darius Carr               =  -1.75      143  |   -1.44 2901 |   -0.30 1957 |  -12.56 2697 |  UTRGV
2707  Andre Ngomabie            =  -1.75      162  |   -1.14 2709 |   -0.61 2289 |  -11.91 2652 |  South Carolina St.
2708  Kyrell Shaw               =  -1.76      161  |   -0.25 1972 |   -1.51 2961 |  -14.15 2801 |  Morehead St.
2709  Trey Pettigrew            =  -1.76      138  |   -1.73 3029 |   -0.03 1685 |  -18.56 3010 |  Morgan St.
2710  Jayden Thomas             =  -1.76      195  |   -0.62 2287 |   -1.15 2745 |  -17.94 2985 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Gio Sanford               =  -1.77      241  |   -1.51 2938 |   -0.25 1905 |  -13.97 2787 |  Southeastern La.
2712  Duor Duor                 =  -1.77      236  |   -1.17 2733 |   -0.60 2271 |  -18.66 3014 |  N.C. Central
2713  Jalen Calloway            =  -1.77      281  |   -0.45 2150 |   -1.32 2860 |  -16.27 2913 |  Eastern Ill.
2714  Kayden Fish               =  -1.77      144  |   -0.32 2040 |   -1.45 2931 |   -8.94 2414 |  Belmont
2715  Jaden Slaughter           =  -1.77      326  |   -0.54 2223 |   -1.22 2802 |  -10.10 2514 |  Sacred Heart
2716  Ziyade Ndancky            =  -1.77      220  |   -0.56 2234 |   -1.21 2793 |  -18.03 2990 |  ULM
2717  Mohamed Diakite           =  -1.77      389  |   +0.18 1503 |   -1.95 3131 |  -10.97 2590 |  East Texas A&M
2718  T'Johnn Brown             =  -1.77      136  |   -0.90 2534 |   -0.87 2540 |  -12.10 2667 |  UTRGV
2719  Kenneth Chime             =  -1.77      344  |   -0.32 2036 |   -1.46 2938 |  -13.59 2763 |  West Ga.
2720  Hussain Williams          =  -1.77      278  |   -1.48 2922 |   -0.29 1944 |  -18.01 2988 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Drew Harris               =  -1.78      319  |   -1.38 2866 |   -0.39 2063 |   -4.27 1993 |  Howard
2722  Melvin Bell Jr.           =  -1.78      415  |   +0.38 1298 |   -2.16 3169 |   -8.29 2351 |  North Dakota St.
2723  David Burnett             =  -1.78      320  |   -1.10 2675 |   -0.68 2357 |  -10.84 2582 |  Navy
2724  Nassim Mashhour           =  -1.78      440  |   +0.30 1383 |   -2.08 3153 |  -19.50 3038 |  Oakland
2725  Evan Morton               =  -1.78      251  |   -0.93 2557 |   -0.85 2512 |  -14.34 2814 |  UMBC
2726  Jordan Blair              =  -1.78      139  |   -2.15 3157 |   +0.37 1226 |  -16.19 2908 |  Missouri St.
2727  Sean Griffin              =  -1.79      149  |   -0.74 2401 |   -1.04 2673 |  -14.31 2813 |  Navy
2728  Trey Moss                 =  -1.79      217  |   +0.24 1447 |   -2.03 3143 |   -9.94 2504 |  La Salle
2729  Makhi Myles               =  -1.79      188  |   +0.24 1449 |   -2.03 3145 |  -21.55 3097 |  Stetson
2730  Cole Edelen               =  -1.80      140  |   -1.80 3050 |   +0.01 1641 |   -4.58 2021 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Fidel Rotta               =  -1.80      260  |   -0.16 1879 |   -1.64 3028 |   -9.25 2443 |  Niagara
2732  Christian Winborne        =  -1.80      199  |   -0.38 2084 |   -1.43 2917 |  -12.40 2681 |  Nicholls
2733  Max Green                 =  -1.81      296  |   -0.95 2565 |   -0.87 2533 |   -3.73 1944 |  Col. of Charleston
2734  Malik Olafioye            =  -1.82      162  |   -1.18 2741 |   -0.63 2309 |  -16.58 2924 |  Chicago St.
2735  Brady Loughlin            =  -1.82      321  |   -1.46 2909 |   -0.36 2016 |   -4.61 2022 |  Brown
2736  Gustav Knudsen            =  -1.82      307  |   -1.53 2948 |   -0.28 1931 |   -0.52 1644 |  San Francisco
2737  Alex Chaikin              =  -1.82      174  |   +0.84  888 |   -2.66 3225 |  -12.62 2703 |  UC San Diego
2738  Anastasios Rozakeas       =  -1.82      161  |   -2.00 3120 |   +0.18 1450 |  -16.95 2946 |  Mount St. Mary's
2739  Aidan Losiewicz           =  -1.82      165  |   -0.22 1946 |   -1.60 3011 |  -15.01 2849 |  New Haven
2740  K'Jei Parker              =  -1.82      180  |   -1.51 2939 |   -0.31 1964 |   -9.74 2487 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Darius Kane               =  -1.82      261  |   -1.26 2788 |   -0.56 2236 |  -19.01 3027 |  N.C. Central
2742  Sadiku Ibine Ayo          =  -1.83      216  |   -0.73 2384 |   -1.10 2711 |   -8.53 2379 |  Iona
2743  Andrew Crawford           =  -1.83      275  |   -0.98 2588 |   -0.85 2517 |  -13.43 2751 |  Northern Colo.
2744  Andrej Acimovic           =  -1.84      219  |   -0.58 2248 |   -1.26 2822 |  -13.69 2772 |  Missouri St.
2745  Uchenna Amene             =  -1.84      104  |   -1.30 2811 |   -0.54 2221 |  -18.91 3025 |  Central Mich.
2746  Isaiah Dorceus            =  -1.84      180  |   -1.08 2656 |   -0.76 2436 |  -20.03 3055 |  Milwaukee
2747  David Simonovic           =  -1.84      226  |   -0.18 1894 |   -1.66 3040 |   -7.53 2286 |  Drexel
2748  Noah Shelby               =  -1.86      313  |   +0.07 1613 |   -1.93 3123 |   -7.35 2270 |  UT Arlington
2749  Cameron Simpson           =  -1.86      165  |   -1.31 2816 |   -0.55 2226 |  -17.42 2963 |  Nicholls
2750  Jasteven Walker           =  -1.86      147  |   -2.03 3125 |   +0.17 1457 |  -23.60 3133 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Dylan Warlick             =  -1.87      387  |   -0.34 2053 |   -1.53 2976 |  -15.76 2890 |  Weber St.
2752  Jayden Williams           =  -1.87      349  |   -1.58 2967 |   -0.30 1954 |  -12.59 2700 |  Bucknell
2753  Reece Hagy                =  -1.88      105  |   -1.26 2789 |   -0.61 2287 |  -13.04 2731 |  IU Indy
2754  Jeremy Nyakundi           =  -1.88      104  |   -1.47 2916 |   -0.41 2079 |  -35.04 3232 |  Ark.-Pine Bluff
2755  Zion Wilburn              =  -1.88      153  |   -0.94 2563 |   -0.94 2587 |   -6.87 2221 |  Georgia St.
2756  Cam Ryans                 =  -1.88      334  |   -1.22 2767 |   -0.66 2343 |   -7.55 2289 |  Austin Peay
2757  Ahmad Torrence            =  -1.89      130  |   -1.61 2984 |   -0.28 1926 |  -20.64 3071 |  Norfolk St.
2758  Jordyn Buchanan           =  -1.89      199  |   -1.67 3006 |   -0.22 1869 |   -7.42 2274 |  East Carolina
2759  Jacob Wassler             =  -1.89      305  |   -0.07 1772 |   -1.82 3090 |   -9.76 2489 |  Bellarmine
2760  Wilguens Junior Exacte    =  -1.89      355  |   -0.96 2576 |   -0.93 2583 |  -14.20 2805 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Rayzhon Bergersen         =  -1.89      160  |   -1.43 2894 |   -0.46 2128 |   +0.17 1583 |  Boise St.
2762  Jackson Furman            =  -1.89      330  |   -0.63 2291 |   -1.26 2824 |  -12.99 2728 |  Southeastern La.
2763  Phoenix Gill              =  -1.90      253  |   -1.44 2899 |   -0.45 2122 |   -9.16 2431 |  Northwestern
2764  Gavin Headings            =  -1.90      144  |   -0.36 2071 |   -1.54 2977 |  -18.35 3002 |  Cleveland St.
2765  Ben Eisendrath            =  -1.90      307  |   -0.94 2559 |   -0.96 2607 |  -11.70 2640 |  Harvard
2766  Mason Porter-Brown        =  -1.90      199  |   -1.10 2679 |   -0.80 2466 |   -9.25 2442 |  Fla. Atlantic
2767  Jake Lemelman             =  -1.90      442  |   -0.53 2206 |   -1.38 2888 |  -13.04 2732 |  Mercyhurst
2768  Josiah Davis              =  -1.91      325  |   -1.56 2961 |   -0.34 2002 |   -5.77 2130 |  CSUN
2769  Lucius Gibson-Savadel     =  -1.92      323  |   -2.10 3146 |   +0.19 1442 |  -25.28 3160 |  UMES
2770  Brendan Johnson           =  -1.92      470  |   -1.10 2676 |   -0.82 2484 |  -17.71 2974 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  DJ Daniel                 =  -1.92      175  |   -1.09 2666 |   -0.83 2497 |  -16.62 2926 |  Gardner-Webb
2772  Cam Lowe                  =  -1.93      334  |   +1.45  490 |   -3.38 3248 |   -9.44 2466 |  Wofford
2773  DaJohn Craig              =  -1.93      150  |   -1.20 2749 |   -0.73 2400 |  -12.97 2723 |  Coastal Carolina
2774  Wyatt Nausadis            =  -1.93      236  |   -1.29 2805 |   -0.64 2314 |   -7.66 2299 |  American
2775  Vasean Allette            =  -1.93      247  |   -1.04 2630 |   -0.89 2556 |  -16.06 2902 |  LIU
2776  Baasil Saunders           =  -1.93      289  |   -2.33 3185 |   +0.39 1194 |  -18.52 3009 |  Coppin St.
2777  Emil Skytta               =  -1.93      155  |   -1.63 2992 |   -0.30 1953 |  -12.10 2666 |  Portland St.
2778  Ezenwa Nwakamma           =  -1.93      197  |   -0.57 2245 |   -1.36 2875 |  -15.58 2880 |  LSU New Orleans
2779  JaJuan Nicholls           =  -1.94      219  |   -1.36 2851 |   -0.57 2248 |  -15.34 2867 |  Southern Utah
2780  Nedas Cholevinskas        =  -1.94      106  |   -1.11 2690 |   -0.83 2493 |  -18.97 3026 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Cameron Wallace           =  -1.94      298  |   -0.21 1936 |   -1.73 3058 |  -11.75 2643 |  Southern Miss.
2782  Max Gaspa                 =  -1.94      245  |   -1.12 2693 |   -0.82 2491 |   -8.32 2355 |  Bradley
2783  Marcus Hall               =  -1.94      420  |   +0.32 1349 |   -2.27 3188 |   -6.12 2155 |  Green Bay
2784  Kevin McCarthy            =  -1.94      204  |   -0.06 1756 |   -1.89 3108 |  -15.25 2864 |  Army West Point
2785  Raysean Johnson           =  -1.95      143  |   -1.34 2832 |   -0.61 2284 |  -18.61 3012 |  FDU
2786  Brandon McCreesh          =  -1.95      382  |   -1.64 2993 |   -0.31 1967 |  -16.65 2930 |  UIW
2787  Jalyn Patterson           =  -1.95      352  |   -2.18 3164 |   +0.23 1391 |  -12.17 2670 |  USC Upstate
2788  Hunter Adam               =  -1.95      445  |   -0.34 2058 |   -1.61 3015 |   -7.21 2253 |  Portland
2789  Devin Brown               =  -1.95      176  |   -2.20 3167 |   +0.25 1372 |  -17.93 2984 |  Alabama A&M
2790  Xander Wedlow             =  -1.96      157  |   -1.59 2972 |   -0.37 2032 |  -23.96 3141 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Caleb Crawford            =  -1.96      206  |   -0.49 2179 |   -1.46 2942 |  -11.66 2637 |  Maine
2792  Malachi Brown             =  -1.96      268  |   -1.40 2875 |   -0.56 2229 |  -11.96 2658 |  Western Caro.
2793  Ty Tabales                =  -1.96      242  |   -0.61 2276 |   -1.35 2872 |  -10.78 2576 |  Bryant
2794  Micah Davis               =  -1.96       99  |   -0.95 2569 |   -1.01 2645 |  -28.28 3192 |  Winthrop
2795  Aaron Bliss               =  -1.96      124  |   -0.68 2354 |   -1.28 2840 |  -19.71 3047 |  Utah Tech
2796  Darrion Baker             =  -1.97      219  |   -1.56 2960 |   -0.40 2076 |  -10.78 2575 |  SIUE
2797  Cam Amboree               =  -1.97      219  |   +0.19 1487 |   -2.16 3170 |  -24.97 3153 |  Southern U.
2798  Kevin Stubblefield Jr     =  -1.97      251  |   -2.24 3173 |   +0.28 1339 |  -12.93 2720 |  Missouri St.
2799  Nathan Amoran             =  -1.97      270  |   -1.57 2965 |   -0.40 2069 |  -15.02 2850 |  Idaho St.
2800  David Jevtic              =  -1.97      338  |   -0.20 1919 |   -1.77 3073 |  -13.30 2746 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Kameron Tinsley           =  -1.97      323  |   -0.58 2255 |   -1.39 2897 |   -3.31 1890 |  IU Indy
2802  Ky Pernell                =  -1.98      124  |   -0.42 2124 |   -1.56 2991 |   +0.93 1509 |  Texas St.
2803  Ace Flagg                 =  -1.98      367  |   -1.60 2976 |   -0.39 2059 |  -10.59 2553 |  Maine
2804  Jaylen Robinson           =  -1.98      334  |   -0.79 2440 |   -1.20 2776 |   -9.20 2433 |  Sacred Heart
2805  Caleb Cameron             =  -1.99      348  |   -0.98 2590 |   -1.00 2639 |  -24.36 3145 |  Mississippi Val.
2806  Daylon Dickerson          =  -1.99      255  |   -0.99 2596 |   -1.00 2633 |   -9.65 2482 |  West Florida
2807  Mazi Mosley               =  -1.99      352  |   -1.41 2878 |   -0.58 2257 |   -3.46 1909 |  LMU (CA)
2808  Finley Sheridan           =  -1.99      106  |   -1.43 2896 |   -0.56 2231 |  -26.28 3171 |  Stetson
2809  Dionte Neal               =  -1.99      328  |   -0.36 2072 |   -1.63 3023 |  -11.24 2606 |  UNC Greensboro
2810  Riley Fox                 =  -1.99      326  |   -1.46 2908 |   -0.53 2201 |   -9.20 2434 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Kaden Brown               =  -2.00      300  |   -1.94 3095 |   -0.06 1707 |  -12.78 2712 |  Southern Ind.
2812  Maguire Mitchell          =  -2.00      356  |   -1.89 3084 |   -0.11 1759 |  -10.10 2517 |  Indiana St.
2813  Isaac Johnson             =  -2.00      163  |   -1.37 2859 |   -0.62 2296 |   -9.55 2472 |  Manhattan
2814  Qadir Martin              =  -2.01      168  |   -0.63 2297 |   -1.37 2884 |   -8.30 2353 |  Fairfield
2815  Seth Brown                =  -2.01      286  |   -1.49 2927 |   -0.51 2187 |  -17.78 2978 |  Gardner-Webb
2816  Ladji Dembele             =  -2.01      196  |   -0.26 1979 |   -1.75 3065 |  -12.53 2693 |  Washington St.
2817  Daeshun Ruffin            =  -2.01      244  |   -1.84 3066 |   -0.17 1812 |  -26.77 3181 |  Jackson St.
2818  Jaden Vance               =  -2.01      135  |   -0.39 2104 |   -1.62 3018 |  -15.71 2888 |  UC San Diego
2819  Keith Richard             =  -2.01      334  |   -1.71 3027 |   -0.30 1950 |  -12.80 2713 |  Morgan St.
2820  Petar Ivancic             =  -2.01      143  |   -1.51 2937 |   -0.50 2173 |   -6.47 2192 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Jaxon Olvera              =  -2.01      414  |   -1.37 2853 |   -0.65 2325 |   -7.43 2276 |  Portland
2822  Tsvet Sotirov             =  -2.01      117  |   -0.90 2532 |   -1.11 2720 |  -14.03 2790 |  Ga. Southern
2823  Andre Wright Jr.          =  -2.02      399  |   -0.63 2301 |   -1.38 2892 |   -6.73 2210 |  Campbell
2824  Kedrick Osby              =  -2.02      309  |   -0.86 2506 |   -1.16 2751 |  -13.77 2776 |  LSU New Orleans
2825  Terrence Hampton Jr.      =  -2.03      201  |   -1.09 2664 |   -0.94 2589 |  -22.93 3123 |  Alabama St.
2826  Tanner Thomas             =  -2.03      307  |   -1.43 2887 |   -0.60 2280 |  -10.54 2545 |  Hofstra
2827  Macarhy Morris            =  -2.03      366  |   -0.81 2457 |   -1.22 2801 |  -14.55 2827 |  Idaho St.
2828  Sayed Sayed               =  -2.03      142  |   -2.52 3204 |   +0.49 1088 |  -24.52 3148 |  Texas Southern
2829  Luke Hunger               =  -2.03      220  |   +0.06 1627 |   -2.09 3156 |   +0.84 1519 |  Boston College
2830  Trevion LaBeaux           =  -2.04      199  |   +0.17 1518 |   -2.20 3180 |   -5.69 2126 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Andrija Radojevic         =  -2.04      137  |   -0.50 2181 |   -1.54 2981 |  -17.23 2957 |  North Dakota
2832  Abdou Yadd                =  -2.05      267  |   -0.65 2314 |   -1.40 2903 |  -13.06 2733 |  Sacred Heart
2833  Greg Grays Jr.            =  -2.05      133  |   -0.98 2585 |   -1.07 2696 |  -21.76 3100 |  Detroit Mercy
2834  Jalen StClair             =  -2.06      146  |   -1.62 2989 |   -0.44 2112 |  -11.21 2604 |  Delaware St.
2835  Mike Loughnane            =  -2.06      419  |   -0.59 2261 |   -1.47 2945 |   -6.37 2181 |  Northeastern
2836  Tim Walker                =  -2.07      251  |   -1.89 3082 |   -0.19 1835 |  -13.85 2778 |  New Haven
2837  Cayden Ward               =  -2.07      180  |   -0.30 2015 |   -1.78 3075 |  -18.73 3016 |  Cal Poly
2838  Desmond Williams          =  -2.07      114  |   -1.37 2858 |   -0.70 2375 |  -13.57 2761 |  South Alabama
2839  Deshawn Jean-Charles      =  -2.07      232  |   -0.87 2515 |   -1.20 2784 |  -17.99 2987 |  LIU
2840  Emmett Marquardt          =  -2.08      283  |   -1.46 2907 |   -0.62 2291 |  -14.03 2791 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Kyle Morgan               =  -2.08      250  |   -0.86 2502 |   -1.21 2794 |  -13.93 2782 |  Winthrop
2842  Jess Esso Essis           =  -2.08      275  |   -1.54 2952 |   -0.53 2205 |  -13.36 2750 |  Cal Poly
2843  David Simon               =  -2.08      157  |   -1.14 2712 |   -0.94 2590 |  -19.48 3037 |  West Ga.
2844  Redd Thompson Jr.         =  -2.08      403  |   -1.10 2678 |   -0.98 2620 |  -13.61 2766 |  Mount St. Mary's
2845  Kaleb Myers               =  -2.08       99  |   -1.60 2980 |   -0.48 2148 |  -21.34 3091 |  New Hampshire
2846  Jon Mani                  =  -2.09      285  |   -1.99 3116 |   -0.10 1748 |  -12.44 2686 |  UNC Greensboro
2847  Austin Ball               =  -2.09      231  |   -1.71 3026 |   -0.38 2055 |  -12.99 2729 |  Eastern Ky.
2848  Dylan Veillette           =  -2.09      116  |   -0.84 2481 |   -1.26 2818 |  -17.50 2966 |  Merrimack
2849  Tamaje Izuagbe            =  -2.09      164  |   -0.21 1926 |   -1.89 3107 |  -12.41 2683 |  Purdue Fort Wayne
2850  Christian Thompson        =  -2.10      160  |   -1.82 3061 |   -0.27 1915 |  -17.20 2955 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Quaran McPherson          =  -2.10      183  |   -1.17 2736 |   -0.93 2575 |  -18.84 3021 |  ULM
2852  Isaac Ondekane            =  -2.10      245  |   -0.72 2381 |   -1.38 2890 |  -14.84 2841 |  Omaha
2853  Elijah Crispin            =  -2.10      125  |   -2.27 3178 |   +0.16 1461 |  -20.70 3075 |  Bryant
2854  Landren Blocker           =  -2.11      165  |   -1.47 2914 |   -0.64 2312 |  -19.70 3046 |  Southeast Mo. St.
2855  Jean Paul Ndong           =  -2.11      132  |   -1.02 2617 |   -1.09 2707 |  -20.90 3080 |  UMBC
2856  Daniel Michelini-Jackson  =  -2.12      317  |   -1.08 2662 |   -1.03 2664 |   -8.43 2363 |  A&M-Corpus Christi
2857  Keon Mitchell             =  -2.12      156  |   -1.59 2971 |   -0.54 2206 |  -22.60 3116 |  Norfolk St.
2858  Chol Machot               =  -2.12      151  |   -1.80 3046 |   -0.32 1980 |   -2.94 1859 |  Georgetown
2859  Rajan Roberts             =  -2.13      170  |   -0.82 2465 |   -1.31 2856 |   -3.40 1901 |  Valparaiso
2860  Jasiah Cannady            =  -2.13      326  |   -1.70 3018 |   -0.43 2105 |   -6.75 2211 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Truman Byrne              =  -2.13      300  |   -0.75 2411 |   -1.38 2886 |  -14.66 2834 |  Lipscomb
2862  Chris Tshibola            =  -2.13      252  |   -1.64 2996 |   -0.49 2160 |   -7.49 2281 |  Lehigh
2863  Connor Dick               =  -2.14      104  |   -1.62 2988 |   -0.52 2191 |  -24.22 3144 |  Montana
2864  Diego Roman               =  -2.14      237  |   -1.60 2977 |   -0.54 2213 |   -8.83 2404 |  South Alabama
2865  Je'kel Cotton             =  -2.14      126  |   +0.04 1639 |   -2.18 3173 |  -22.75 3118 |  Detroit Mercy
2866  Niko Bundalo              =  -2.14      195  |   -0.89 2526 |   -1.25 2815 |  -12.97 2724 |  UT Arlington
2867  Miles Rose                =  -2.15      217  |   +0.83  893 |   -2.97 3239 |  -11.17 2599 |  UAlbany
2868  KJ Tenner                 =  -2.15      345  |   -0.60 2269 |   -1.55 2987 |   -7.32 2265 |  UTSA
2869  Rontavious Blackshear     =  -2.15      151  |   -1.27 2791 |   -0.88 2544 |  -15.11 2855 |  Niagara
2870  Jayden Joseph             =  -2.15      174  |   -1.76 3035 |   -0.39 2064 |  -25.06 3156 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Marcus Wilson             =  -2.16      242  |   -1.30 2812 |   -0.86 2526 |  -12.41 2684 |  Sacramento St.
2872  Josh Dixon                =  -2.16      230  |   +0.38 1301 |   -2.54 3215 |   -8.41 2361 |  Ga. Southern
2873  Kaden Rickard             =  -2.16      157  |   -1.11 2688 |   -1.05 2679 |   -5.29 2083 |  Kennesaw St.
2874  Ace Meeks                 =  -2.16      191  |   -1.85 3070 |   -0.31 1963 |   -2.11 1791 |  James Madison
2875  Jacob Daniels             =  -2.16      340  |   -0.70 2364 |   -1.47 2944 |   -8.14 2348 |  Wofford
2876  Darren Williams           =  -2.16      286  |   -1.69 3014 |   -0.48 2144 |   -6.77 2215 |  FGCU
2877  Isaiah Coleman            =  -2.17      190  |   +0.05 1631 |   -2.22 3181 |  -10.55 2548 |  UTSA
2878  Aleksa Ristic             =  -2.17      187  |   -0.77 2423 |   -1.40 2907 |   -9.95 2506 |  Belmont
2879  Isaiah Griffin            =  -2.18      350  |   -1.10 2683 |   -1.07 2695 |  -23.32 3126 |  UMES
2880  Dom Clay                  =  -2.18      221  |   -2.01 3121 |   -0.17 1822 |  -13.95 2785 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Cal Furnish               =  -2.18      289  |   -0.84 2479 |   -1.35 2868 |  -10.73 2570 |  Oral Roberts
2882  Jamias Ferere             =  -2.19      201  |   +0.46 1207 |   -2.65 3222 |  -19.41 3035 |  Gardner-Webb
2883  Jordan Wright             =  -2.19      101  |   -1.88 3081 |   -0.30 1959 |  -12.60 2701 |  Eastern Mich.
2884  Collin Tanner             =  -2.19      134  |   -1.20 2750 |   -0.99 2628 |   -7.70 2304 |  Richmond
2885  Oliver Spence             =  -2.19      137  |   -0.88 2519 |   -1.31 2857 |  -20.33 3061 |  Morgan St.
2886  Ja'Corey Robinson         =  -2.19      275  |   -2.12 3150 |   -0.07 1720 |  -12.08 2664 |  Radford
2887  Mark Lavrenov             =  -2.20      241  |   -1.95 3101 |   -0.25 1899 |  -12.10 2665 |  New Mexico St.
2888  Elijah Kelly              =  -2.20      205  |   -2.15 3158 |   -0.05 1700 |   -8.87 2406 |  Longwood
2889  Keith McKnight            =  -2.20      374  |   -0.60 2268 |   -1.60 3013 |  -12.57 2698 |  Quinnipiac
2890  William Kassi             =  -2.20      176  |   -0.40 2114 |   -1.80 3082 |  -25.75 3168 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Sean Morgan               =  -2.21      217  |   -0.17 1886 |   -2.03 3147 |  -20.69 3073 |  Stetson
2892  Danilo Jovanovich         =  -2.21      371  |   +0.29 1394 |   -2.50 3211 |  -16.00 2898 |  Milwaukee
2893  Tyler Mrus                =  -2.21      321  |   -0.69 2356 |   -1.53 2971 |  -13.30 2745 |  The Citadel
2894  Corey Caulker             =  -2.22      292  |   -0.41 2123 |   -1.80 3081 |   -4.21 1989 |  FIU
2895  Mason Blackwood           =  -2.22      186  |   -0.91 2542 |   -1.31 2855 |   -4.03 1964 |  St. Bonaventure
2896  Zoumana Traore            =  -2.22      303  |   -3.25 3239 |   +1.03  639 |  -13.53 2755 |  New Haven
2897  Lohan Stephane Djiya      =  -2.22      189  |   -2.27 3179 |   +0.05 1598 |  -20.78 3078 |  Chicago St.
2898  Akira Jacobs              =  -2.22      234  |   -0.70 2366 |   -1.52 2968 |   -1.79 1753 |  Fordham
2899  KJ Greene                 =  -2.22      432  |   -0.82 2468 |   -1.40 2902 |   -2.46 1820 |  Tulane
2900  Justas Stonkus            =  -2.22      297  |   -0.32 2037 |   -1.91 3115 |   -9.71 2485 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Josh Pickett              =  -2.23      267  |   -2.36 3193 |   +0.13 1505 |  -16.01 2900 |  LIU
2902  Chandler Thomas           =  -2.24      118  |   -0.64 2303 |   -1.60 3012 |  -26.72 3180 |  N.C. Central
2903  Tre Norman                =  -2.24      356  |   -0.97 2577 |   -1.27 2829 |  -17.57 2968 |  Milwaukee
2904  Kam Wylie                 =  -2.24      144  |   -1.28 2801 |   -0.96 2600 |  -23.18 3124 |  Rider
2905  Justyn Fernandez          =  -2.24      243  |   -1.43 2892 |   -0.81 2481 |   -5.58 2114 |  UAB
2906  Ty Bevins                 =  -2.24      304  |   -0.30 2021 |   -1.95 3128 |  -17.67 2972 |  Rider
2907  Davis Bynum               =  -2.24      169  |   -1.52 2942 |   -0.72 2388 |  -28.50 3193 |  Prairie View
2908  Tameron Ferguson          =  -2.24      391  |   -0.05 1741 |   -2.20 3178 |   +3.12 1302 |  Arkansas St.
2909  Yakhya Diop               =  -2.25      266  |   -1.60 2982 |   -0.64 2315 |  -14.29 2810 |  Mount St. Mary's
2910  Atuka Bakhtadze           =  -2.25      206  |   -0.84 2489 |   -1.40 2905 |   -7.23 2258 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Mason Abittan             =  -2.25      295  |   -0.56 2240 |   -1.68 3047 |  -15.51 2876 |  Weber St.
2912  Nasir Mann                =  -2.26      549  |   +0.46 1212 |   -2.71 3229 |   -5.85 2136 |  Queens (NC)
2913  Bradley Ballinger         =  -2.26      103  |   -0.32 2039 |   -1.94 3127 |  -21.81 3102 |  New Haven
2914  Iker Garmendia            =  -2.26      176  |   -1.53 2944 |   -0.73 2394 |  -13.12 2739 |  Elon
2915  Dylan Rowe                =  -2.26      194  |   -0.82 2469 |   -1.43 2922 |  -15.00 2848 |  Missouri St.
2916  Dywane Chess              =  -2.26      290  |   -1.44 2900 |   -0.81 2477 |   -9.35 2451 |  Marist
2917  Anthony Breland           =  -2.26      212  |   -1.08 2654 |   -1.18 2769 |  -16.99 2948 |  Southern Utah
2918  Jack Sullivan             =  -2.26      260  |   -1.01 2608 |   -1.25 2813 |  -11.66 2636 |  Yale
2919  Jalen Griffith            =  -2.27      161  |   -1.46 2905 |   -0.81 2476 |  -19.68 3044 |  Eastern Wash.
2920  Josh Smith                =  -2.27      164  |   -0.67 2347 |   -1.60 3009 |   -3.82 1950 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Coen Collier              =  -2.27      187  |   -2.50 3202 |   +0.23 1393 |  -15.66 2885 |  USC Upstate
2922  Rocco Awad                =  -2.27      230  |   -2.68 3215 |   +0.41 1181 |  -16.98 2947 |  NJIT
2923  Will Fowler               =  -2.28      185  |   -1.94 3097 |   -0.34 1997 |  -20.73 3076 |  Canisius
2924  Jamari Piercy             =  -2.28      264  |   -1.82 3055 |   -0.46 2129 |  -19.72 3048 |  Coppin St.
2925  Haki Muhammad II          =  -2.28      109  |   -0.78 2430 |   -1.50 2957 |  -26.43 3175 |  Southeastern La.
2926  JJ Starling               =  -2.28      352  |   -1.82 3058 |   -0.46 2132 |   -8.62 2387 |  Buffalo
2927  Damone King               =  -2.28      271  |   -0.92 2547 |   -1.37 2878 |  -12.39 2680 |  Eastern Ky.
2928  Samuele Miccoli           =  -2.29      381  |   -1.28 2797 |   -1.00 2642 |   -7.23 2257 |  Niagara
2929  Zion Pipkin               =  -2.29      250  |   -1.58 2970 |   -0.70 2378 |  -10.87 2584 |  Sam Houston
2930  Shay Stephens             =  -2.29      255  |   -0.92 2546 |   -1.38 2889 |  -15.35 2868 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  U-Mier Graham             =  -2.30      377  |   -1.79 3044 |   -0.51 2181 |  -11.58 2629 |  UAlbany
2932  Taj Bryant                =  -2.30      259  |   -2.85 3224 |   +0.55 1033 |  -21.07 3083 |  Wagner
2933  Raphel Laurent            =  -2.30      305  |   -1.16 2728 |   -1.14 2734 |  -12.16 2669 |  Central Conn. St.
2934  Damien King               =  -2.30      219  |   -2.05 3133 |   -0.25 1900 |  -17.16 2954 |  Le Moyne
2935  Sano Rutatika             =  -2.30      246  |   -0.50 2188 |   -1.80 3079 |  -10.96 2588 |  West Florida
2936  Tyler Ringgold            =  -2.30      312  |   +0.11 1573 |   -2.41 3199 |   -4.39 2004 |  Tulane
2937  Stephaun Walker           =  -2.30      287  |   -1.36 2845 |   -0.95 2595 |  -13.29 2744 |  Alabama A&M
2938  Cham Okey                 =  -2.31      291  |   -0.67 2331 |   -1.64 3030 |  -14.42 2818 |  LSU New Orleans
2939  Eddrin Bronson            =  -2.31      266  |   -1.43 2891 |   -0.88 2548 |  -13.36 2749 |  The Citadel
2940  Vophcy Prophete           =  -2.31      233  |   -0.65 2316 |   -1.66 3039 |  -18.01 2989 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Cameron Johnson           =  -2.31      281  |   -2.35 3188 |   +0.03 1615 |  -16.07 2903 |  Mercyhurst
2942  Cristian Sanon            =  -2.32      359  |   -0.84 2483 |   -1.48 2952 |  -18.41 3005 |  N.C. Central
2943  Nick Richart              =  -2.32      146  |   -0.72 2379 |   -1.60 3014 |  -14.51 2824 |  California Baptist
2944  Favour Aire               =  -2.32      112  |   -1.79 3043 |   -0.54 2209 |  -29.61 3204 |  Coppin St.
2945  Xander Alarie             =  -2.33      199  |   -1.33 2824 |   -1.00 2636 |  -10.67 2561 |  Bradley
2946  Mike Williams             =  -2.33      326  |   -2.06 3136 |   -0.27 1918 |  -24.70 3150 |  Jackson St.
2947  Riley Parker              =  -2.33      392  |   -1.67 3009 |   -0.66 2337 |   -8.67 2391 |  Portland
2948  Marsai Mason              =  -2.33      259  |   -2.33 3186 |   +0.00 1648 |  -13.61 2765 |  Lindenwood
2949  Trey Brown                =  -2.34      292  |   -2.41 3195 |   +0.07 1578 |  -20.27 3058 |  N.C. Central
2950  Narit Chotikavanic        =  -2.34      313  |   -0.86 2503 |   -1.48 2949 |   -3.71 1941 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Rocco Lamuno              =  -2.34      352  |   -1.59 2973 |   -0.75 2420 |  -12.98 2727 |  Bucknell
2952  DJ Davis                  =  -2.34      173  |   -1.14 2713 |   -1.20 2782 |  -27.10 3183 |  Jackson St.
2953  Meechie White             =  -2.35      243  |   -0.49 2175 |   -1.86 3102 |  -14.26 2808 |  Indiana St.
2954  Armani Mighty             =  -2.35      109  |   -2.04 3129 |   -0.31 1965 |   -1.08 1686 |  Pittsburgh
2955  Jonas Zilinskas           =  -2.35      155  |   -0.49 2178 |   -1.86 3104 |  -16.47 2921 |  California Baptist
2956  Ethan Blackmon            =  -2.36      150  |   -2.04 3126 |   -0.32 1977 |  -11.37 2614 |  Louisiana Tech
2957  Sean Van Dorn Jr.         =  -2.36      171  |   +0.09 1589 |   -2.45 3204 |  -28.71 3196 |  Southern U.
2958  Ty Francis                =  -2.36      343  |   -2.47 3201 |   +0.11 1526 |  -12.37 2677 |  Le Moyne
2959  AJ Dixon                  =  -2.36      113  |   -1.05 2635 |   -1.31 2858 |  -16.63 2928 |  Utah Valley
2960  Ta'Zir Smith              =  -2.37      300  |   -2.12 3149 |   -0.26 1907 |  -14.52 2826 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Danny Young               =  -2.37      232  |   -1.92 3092 |   -0.45 2121 |  -14.99 2846 |  New Haven
2962  Bobby Montgomery Jr.      =  -2.38      254  |   -2.73 3219 |   +0.35 1255 |  -10.23 2526 |  Binghamton
2963  Drey Carter               =  -2.38      265  |   -0.03 1713 |   -2.35 3195 |  -14.78 2838 |  North Ala.
2964  Spence Sims               =  -2.39      387  |   -0.15 1865 |   -2.24 3185 |  -11.37 2615 |  Winthrop
2965  Andrew Austin             =  -2.39      113  |   -1.80 3047 |   -0.60 2269 |  -26.44 3176 |  Eastern Ill.
2966  Derrian Ford              =  -2.40      361  |   -0.14 1852 |   -2.26 3187 |   -4.99 2060 |  Temple
2967  Chase Dawson              =  -2.40      371  |   -0.30 2022 |   -2.10 3160 |   -9.53 2471 |  Morehead St.
2968  Ja'Caiden Cone            =  -2.40      126  |   -0.86 2500 |   -1.54 2979 |  -17.22 2956 |  South Carolina St.
2969  Xinyi Li                  =  -2.41      134  |   -1.35 2842 |   -1.06 2683 |  -25.59 3164 |  LIU
2970  Khayri Dunn               =  -2.41      229  |   -0.04 1732 |   -2.37 3197 |  -16.07 2905 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Josh Ibukunoluwa          =  -2.41      141  |   -2.13 3152 |   -0.28 1933 |  -15.68 2886 |  Bradley
2972  Jaxson Whitaker           =  -2.42      318  |   +0.17 1510 |   -2.59 3220 |  -13.67 2770 |  Central Mich.
2973  Tybo Bailey               =  -2.42      197  |   -1.43 2888 |   -0.99 2631 |  -16.67 2933 |  Southeastern La.
2974  Olavi Suutela             =  -2.42      136  |   -0.67 2349 |   -1.75 3064 |  -15.98 2897 |  UC San Diego
2975  Myles Parker              =  -2.42      160  |   -2.07 3139 |   -0.35 2008 |  -12.70 2706 |  Marist
2976  Nasir Whitlock            =  -2.43      287  |   -0.86 2501 |   -1.57 2994 |   -3.33 1893 |  Georgia Tech
2977  Jayden Moore              =  -2.43      260  |   -1.27 2792 |   -1.16 2753 |  -12.44 2687 |  North Dakota
2978  Manning Shareef           =  -2.43      179  |   -1.14 2715 |   -1.29 2849 |  -17.36 2962 |  Northern Colo.
2979  Jeromy Davis              =  -2.44      288  |   -0.68 2351 |   -1.76 3068 |   -9.10 2424 |  Ga. Southern
2980  Christian Matos           =  -2.45      149  |   -0.92 2548 |   -1.53 2974 |   -9.72 2486 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Ryan Pettis               =  -2.46      164  |   -2.03 3122 |   -0.43 2103 |  -25.04 3155 |  Wagner
2982  Luke Kearney              =  -2.46      184  |   -0.55 2228 |   -1.91 3116 |  -15.50 2875 |  Portland St.
2983  Geon Hutchins             =  -2.46      198  |   -1.96 3109 |   -0.50 2170 |  -14.55 2828 |  UNI
2984  David Castillo            =  -2.46      281  |   -0.87 2514 |   -1.59 3003 |   -2.12 1793 |  Santa Clara
2985  Warren Marshall IV        =  -2.47      324  |   -0.74 2399 |   -1.72 3057 |  -20.76 3077 |  Oakland
2986  Jhace Johnson             =  -2.47      245  |   -1.89 3083 |   -0.58 2255 |  -14.68 2835 |  Central Conn. St.
2987  JR Bartelus               =  -2.47      226  |   -2.10 3148 |   -0.37 2038 |  -15.24 2861 |  North Florida
2988  Tuscan Onuoha             =  -2.47      113  |   -1.85 3071 |   -0.62 2293 |  -32.59 3219 |  Florida A&M
2989  Julius Gizzi              =  -2.47      183  |   -1.19 2747 |   -1.28 2842 |  -16.40 2918 |  Bellarmine
2990  Guzman Vasilic            =  -2.48      218  |   -0.83 2473 |   -1.65 3035 |  -16.38 2916 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Brett Wright              =  -2.48      210  |   -0.55 2231 |   -1.93 3122 |  -12.98 2726 |  Long Beach St.
2992  Josh Scott                =  -2.48      289  |   -1.60 2979 |   -0.87 2541 |  -12.92 2719 |  Lipscomb
2993  Jaiden Feroah             =  -2.48      359  |   -1.84 3067 |   -0.64 2313 |  -15.57 2879 |  Southern Utah
2994  Davis Kern                =  -2.49      317  |   -0.45 2147 |   -2.04 3149 |   -1.60 1737 |  South Dakota St.
2995  Jinwoo Kim                =  -2.49      372  |   -1.02 2618 |   -1.47 2946 |  -11.26 2608 |  Navy
2996  Jamai Felt                =  -2.49      153  |   -1.61 2986 |   -0.88 2543 |  -15.11 2854 |  Little Rock
2997  Daniel Ntambwe            =  -2.49      201  |   -1.49 2926 |   -1.00 2640 |  -19.02 3028 |  Eastern Ill.
2998  DeAndre Williams          =  -2.51      406  |   -0.79 2439 |   -1.72 3056 |  -11.52 2625 |  Maine
2999  Caleb Middleton           =  -2.51      190  |   +0.30 1375 |   -2.82 3234 |  -14.02 2789 |  Coastal Carolina
3000  Jordan Skyers             =  -2.51      413  |   -0.94 2560 |   -1.57 3000 |  -15.96 2896 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Jordan Muller             =  -2.51      332  |   -0.60 2272 |   -1.92 3118 |   -9.58 2477 |  California Baptist
3002  Saxby Sunderland          =  -2.52      267  |   -0.94 2564 |   -1.57 2999 |  -29.12 3201 |  Alcorn
3003  Devon Malcolm             =  -2.52      140  |   -3.40 3245 |   +0.88  752 |  -14.93 2845 |  UC Riverside
3004  Devin Dinkins             =  -2.52      180  |   -1.64 2995 |   -0.88 2549 |   -9.99 2508 |  Delaware
3005  Levi Beckwith             =  -2.52      267  |   -1.53 2947 |   -0.99 2630 |  -26.35 3173 |  UMES
3006  Elijah Hernandez          =  -2.53      125  |   -1.91 3089 |   -0.62 2292 |  -41.20 3243 |  Ark.-Pine Bluff
3007  Justin Hinds              =  -2.54      162  |   -0.79 2442 |   -1.74 3063 |   -7.83 2318 |  Air Force
3008  Nas Hart                  =  -2.54      262  |   -1.94 3099 |   -0.59 2263 |  -13.74 2775 |  Quinnipiac
3009  Nigel Thomas              =  -2.54      130  |   -1.71 3023 |   -0.84 2500 |  -36.40 3234 |  Alcorn
3010  Quron Elliott             =  -2.55      317  |   -0.13 1846 |   -2.41 3200 |   -7.79 2314 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jackson Seastrunk         =  -2.55      116  |   -0.84 2486 |   -1.71 3054 |  -18.33 3001 |  Bradley
3012  Aaron Powell              =  -2.55      226  |   -1.82 3059 |   -0.73 2396 |  -18.13 2995 |  Weber St.
3013  Luke Jungers              =  -2.55      275  |   -1.66 3002 |   -0.90 2560 |   -8.58 2381 |  Iona
3014  Jamyron Keller            =  -2.56      290  |   -1.98 3113 |   -0.58 2253 |  -11.74 2642 |  Louisiana
3015  Pearse McGuinn            =  -2.56      106  |   -0.23 1948 |   -2.33 3194 |  -25.69 3166 |  Stonehill
3016  Seth Hubbard              =  -2.56      328  |   -1.45 2904 |   -1.11 2717 |  -11.46 2619 |  Hampton
3017  Cade Orness               =  -2.56      167  |   -2.16 3161 |   -0.40 2074 |  -20.34 3063 |  Mount St. Mary's
3018  B.J. Davis-Ray            =  -2.56      388  |   -1.82 3056 |   -0.75 2413 |   -8.05 2341 |  Northern Ky.
3019  Eddie Cooke III           =  -2.58      239  |   -3.24 3238 |   +0.67  917 |  -17.46 2965 |  Robert Morris
3020  Trevor Hennig             =  -2.58      244  |   -1.44 2897 |   -1.14 2738 |   -6.13 2156 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Assane Mbaye              =  -2.58      179  |   -2.00 3119 |   -0.58 2258 |  -30.15 3212 |  Florida A&M
3022  John Roland               =  -2.58      110  |   -1.23 2771 |   -1.35 2871 |  -23.24 3125 |  William & Mary
3023  Justin Jones              =  -2.58      272  |   -2.04 3128 |   -0.54 2222 |  -19.24 3032 |  Norfolk St.
3024  Cornelius Robinson Jr.    =  -2.59      201  |   -1.33 2822 |   -1.26 2823 |  -16.51 2922 |  Hampton
3025  Matt Anglo                =  -2.59      172  |   -0.83 2474 |   -1.76 3067 |  -28.99 3200 |  Mississippi Val.
3026  Jakai Sanders             =  -2.60      237  |   -1.98 3114 |   -0.62 2295 |  -18.08 2991 |  Monmouth
3027  Clarence Massamba         =  -2.61      272  |   -1.68 3011 |   -0.93 2584 |   -4.12 1978 |  UC Davis
3028  Joel Mokweza              =  -2.61      103  |   -0.75 2412 |   -1.86 3100 |  -39.54 3239 |  Florida A&M
3029  Dyllan Thompson           =  -2.61      171  |   -0.06 1763 |   -2.55 3217 |  -21.65 3098 |  Weber St.
3030  Miles Webb                =  -2.61      304  |   -0.66 2328 |   -1.95 3129 |  -14.89 2844 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Tai Hamilton              =  -2.61      109  |   -1.96 3108 |   -0.65 2331 |  -23.95 3140 |  Winthrop
3032  Mooda Gittens             =  -2.62      177  |   -1.27 2793 |   -1.34 2867 |  -16.31 2914 |  Sacred Heart
3033  Samuel Shoptaw            =  -2.62      207  |   -1.49 2929 |   -1.12 2730 |  -11.19 2602 |  South Alabama
3034  Caleb Williams            =  -2.62      272  |   -0.75 2405 |   -1.87 3106 |  -20.05 3056 |  Jacksonville
3035  Xavier Spencer            =  -2.62      330  |   -2.14 3154 |   -0.48 2153 |  -12.52 2692 |  Lindenwood
3036  Ibrahima Traore           =  -2.62      269  |   -2.09 3143 |   -0.53 2204 |  -14.38 2816 |  Morgan St.
3037  Jaden Smith               =  -2.63      188  |   -1.81 3053 |   -0.82 2483 |  -17.00 2949 |  Ball St.
3038  Jaden Zimmerman           =  -2.63      162  |   -0.91 2541 |   -1.72 3055 |   -4.19 1987 |  Grand Canyon
3039  Jason Kimbrough Jr.       =  -2.64      325  |   -0.65 2313 |   -1.99 3142 |  -22.50 3114 |  Texas Southern
3040  Angel Montas Jr.          =  -2.64      295  |   -0.79 2437 |   -1.85 3099 |   -9.81 2495 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Tafara Gapare             =  -2.65      369  |   -2.23 3169 |   -0.42 2099 |  -18.87 3022 |  Coppin St.
3042  John St. Germain III      =  -2.66      150  |   -1.86 3072 |   -0.80 2463 |  -21.16 3088 |  Holy Cross
3043  JJ Kelly                  =  -2.66      273  |   -1.23 2770 |   -1.43 2919 |  -10.79 2578 |  UTSA
3044  Carlos Lopez              =  -2.66      124  |   -0.77 2418 |   -1.89 3109 |  -17.68 2973 |  Hofstra
3045  Cole Farrell              =  -2.67      231  |   -1.83 3063 |   -0.84 2501 |  -13.65 2769 |  Niagara
3046  Chris Arias               =  -2.68      304  |   -0.39 2094 |   -2.29 3191 |  -10.26 2529 |  Wofford
3047  Kieran Mullen             =  -2.68      173  |   -1.95 3104 |   -0.73 2398 |  -12.97 2725 |  Fla. Atlantic
3048  Isaiah Barganier          =  -2.69      155  |   -2.06 3138 |   -0.63 2299 |  -27.88 3189 |  Alabama St.
3049  Will Gerdes               =  -2.69      130  |   -1.24 2780 |   -1.44 2929 |  -20.87 3079 |  UNI
3050  Paul McMillan IV          =  -2.69      271  |   -1.42 2883 |   -1.28 2838 |  -23.35 3127 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Titas Sargiunas           =  -2.70      426  |   -1.00 2604 |   -1.70 3052 |  -11.03 2593 |  Lipscomb
3052  Sebastien Emenalo         =  -2.71      251  |   -1.71 3024 |   -1.00 2637 |  -17.73 2975 |  Loyola Maryland
3053  Tanner Vogel              =  -2.73      233  |   -0.27 1990 |   -2.46 3206 |  -24.47 3147 |  Eastern Ill.
3054  Aris Rodriguez            =  -2.74      236  |   -1.22 2769 |   -1.52 2965 |  -15.77 2891 |  Utah Tech
3055  Victor Vanderstraeten     =  -2.75      412  |   -1.50 2932 |   -1.25 2812 |  -14.28 2809 |  NJIT
3056  Tyler Jones               =  -2.75      438  |   -2.79 3222 |   +0.04 1606 |  -10.68 2562 |  UAlbany
3057  London Maiden             =  -2.75      234  |   -2.15 3156 |   -0.61 2283 |  -21.19 3090 |  Detroit Mercy
3058  Daniel Thomas             =  -2.76      374  |   -1.35 2838 |   -1.41 2908 |  -12.65 2704 |  UNC Asheville
3059  Jaelyn Lee                =  -2.76      193  |   -0.56 2235 |   -2.20 3179 |  -30.36 3213 |  Prairie View
3060  Darrae Goodwin            =  -2.76      370  |   -1.50 2934 |   -1.26 2820 |  -19.15 3030 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Tayvion Tangiora          =  -2.76      163  |   -1.78 3040 |   -0.98 2622 |  -16.64 2929 |  Morehead St.
3062  Josiah Coleman            =  -2.77      313  |   -4.05 3250 |   +1.27  483 |  -10.07 2512 |  New Hampshire
3063  Jamie Phillips Jr.        =  -2.77      348  |   +0.00 1675 |   -2.77 3232 |  -18.36 3004 |  Jacksonville
3064  Augustine Ekwe            =  -2.78      377  |   -2.03 3124 |   -0.74 2411 |  -16.68 2934 |  Weber St.
3065  Ewan Steele               =  -2.78      129  |   -2.10 3147 |   -0.68 2358 |  -25.31 3161 |  Stonehill
3066  Langston Reynolds         =  -2.79      328  |   -1.08 2659 |   -1.70 3053 |  -13.56 2757 |  Northern Colo.
3067  Tyler Weaver              =  -2.79      133  |   -1.70 3017 |   -1.09 2708 |  -16.53 2923 |  Utah Valley
3068  Jalen Carruth             =  -2.79      135  |   -0.65 2317 |   -2.14 3167 |  -22.84 3119 |  Alabama A&M
3069  KyeRon Lindsay-Martin     =  -2.79      180  |   -0.32 2038 |   -2.47 3208 |  -11.13 2597 |  UAB
3070  Jaylin Payne              =  -2.80      110  |   -1.94 3096 |   -0.86 2524 |  -14.15 2802 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Cole Kirouac              =  -2.80      146  |   -2.13 3153 |   -0.67 2348 |   -9.30 2449 |  Georgia Tech
3072  Cahmai Crosby             =  -2.80      318  |   -1.82 3060 |   -0.98 2615 |  -15.35 2869 |  Omaha
3073  Anthony Igiede            =  -2.80      405  |   -0.34 2057 |   -2.46 3205 |  -11.73 2641 |  Southern Miss.
3074  Justin Page               =  -2.81      239  |   -0.27 1982 |   -2.55 3216 |  -27.41 3186 |  Southern U.
3075  Darius Lopes              =  -2.83      337  |   -2.04 3130 |   -0.79 2455 |  -12.34 2674 |  Maine
3076  Jayme Mitchell Jr.        =  -2.83      167  |   -2.56 3206 |   -0.28 1923 |  -18.64 3013 |  Hampton
3077  Willie Foster             =  -2.84      242  |   -1.54 2951 |   -1.30 2852 |  -14.37 2815 |  Northern Ky.
3078  Keziah Ekissi             =  -2.84      243  |   -1.19 2743 |   -1.65 3036 |   -9.13 2426 |  CSUN
3079  Alphonzo Billups III      =  -2.86      412  |   -1.20 2756 |   -1.65 3037 |   -5.30 2085 |  Longwood
3080  Dramane Camara            =  -2.86      265  |   -1.04 2633 |   -1.82 3088 |  -19.23 3031 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Bahsil Laster             =  -2.86      396  |   -1.25 2784 |   -1.61 3016 |  -16.75 2940 |  Norfolk St.
3082  Christian Valarezo        =  -2.87      207  |   -0.94 2562 |   -1.92 3120 |  -13.97 2786 |  West Florida
3083  Jayden Mott               =  -2.87      174  |   -2.24 3172 |   -0.63 2305 |  -19.97 3053 |  Central Conn. St.
3084  Jordan Pennick            =  -2.87      345  |   -1.35 2837 |   -1.53 2970 |  -10.17 2523 |  Navy
3085  Chase Rawlins             =  -2.88      251  |   -2.32 3183 |   -0.56 2233 |   -5.10 2070 |  UC Davis
3086  Jovan Ristic              =  -2.88      292  |   -2.36 3194 |   -0.52 2188 |  -16.42 2920 |  UMBC
3087  Josiah Dunham             =  -2.89      200  |   -1.60 2975 |   -1.30 2851 |  -18.82 3019 |  Southern Ind.
3088  Roman Miller              =  -2.90      141  |   -1.17 2732 |   -1.73 3059 |  -29.33 3203 |  Stetson
3089  Aaron Davis               =  -2.91      200  |   -2.35 3190 |   -0.56 2237 |  -16.68 2935 |  Hampton
3090  Khalil Williams           =  -2.91      326  |   -1.95 3102 |   -0.96 2605 |  -13.87 2780 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Tristen Wilson            =  -2.92      371  |   -2.26 3176 |   -0.66 2342 |  -15.42 2871 |  Holy Cross
3092  Jah-Mel Bruce             =  -2.92      185  |   -1.31 2815 |   -1.62 3019 |  -20.29 3059 |  Nicholls
3093  Mark Butler               =  -2.93      310  |   -1.26 2785 |   -1.67 3041 |  -20.34 3062 |  Rider
3094  Adam Tokpah               =  -2.93      201  |   -2.88 3225 |   -0.05 1703 |  -33.32 3225 |  Alcorn
3095  Ryan Archey               =  -2.93      192  |   -1.55 2953 |   -1.39 2895 |  -23.81 3136 |  N.C. Central
3096  Jude Haigh                =  -2.94      149  |   -1.73 3030 |   -1.21 2790 |  -22.56 3115 |  Holy Cross
3097  Jalen Reed                =  -2.94      101  |   -2.16 3160 |   -0.78 2448 |  -11.15 2598 |  Michigan
3098  Anton Safin               =  -2.94      112  |   -1.67 3004 |   -1.27 2833 |  -23.46 3131 |  California Baptist
3099  James Graham              =  -2.95      338  |   -1.92 3091 |   -1.03 2658 |  -14.11 2797 |  Alabama A&M
3100  Joshua DeCady             =  -2.95      323  |   -1.39 2868 |   -1.56 2990 |  -11.63 2632 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ayden Carter              =  -2.95      243  |   -0.97 2581 |   -1.98 3137 |  -20.68 3072 |  Detroit Mercy
3102  Aaron Hall                =  -2.96      121  |   -2.35 3189 |   -0.61 2290 |  -34.39 3229 |  Southern U.
3103  Zine Eddine Bedri         =  -2.96      156  |   -0.92 2554 |   -2.04 3150 |   -9.28 2447 |  San Jose St.
3104  Deandre Jones             =  -2.98      198  |   -2.17 3163 |   -0.80 2471 |  -22.92 3122 |  Cleveland St.
3105  Jeremiah Kwarteng         =  -2.98      278  |   -1.85 3069 |   -1.14 2735 |  -17.14 2953 |  Morgan St.
3106  James Dyson-Merwe         =  -2.99      104  |   -1.24 2779 |   -1.74 3062 |  -21.43 3095 |  Evansville
3107  Tory James Jr.            =  -3.00      221  |   -1.57 2962 |   -1.44 2924 |  -28.89 3198 |  Mississippi Val.
3108  Kehlin Farooq             =  -3.01      259  |   -0.73 2383 |   -2.28 3189 |  -25.18 3159 |  Texas Southern
3109  Joel Cwik                 =  -3.01      199  |   -2.05 3132 |   -0.97 2608 |  -22.67 3117 |  Winthrop
3110  Darius Livingston         =  -3.02      340  |   -2.23 3171 |   -0.79 2453 |  -16.73 2936 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Cortez Graham-Howard      =  -3.02      136  |   -1.56 2959 |   -1.46 2939 |  -28.82 3197 |  North Ala.
3112  Devon Arlington           =  -3.03      291  |   -2.97 3229 |   -0.06 1711 |  -15.83 2893 |  Stonehill
3113  Christian Richardson      =  -3.03      206  |   -0.75 2408 |   -2.29 3190 |  -38.00 3237 |  Alcorn
3114  Noah Limol                =  -3.04      143  |   -1.84 3064 |   -1.20 2785 |  -24.05 3143 |  Mount St. Mary's
3115  Ken Walker                =  -3.04      173  |   -1.09 2670 |   -1.95 3133 |  -18.16 2997 |  Saint Peter's
3116  Teon Tindal               =  -3.06      183  |   -1.29 2806 |   -1.77 3069 |  -20.55 3068 |  South Carolina St.
3117  Camden Thompson           =  -3.06      228  |   -1.10 2681 |   -1.96 3134 |  -25.46 3162 |  Oakland
3118  Jaden Ellis               =  -3.07      143  |   -1.68 3012 |   -1.38 2891 |  -19.48 3036 |  Army West Point
3119  Julien Smith              =  -3.07      121  |   -3.14 3236 |   +0.07 1580 |  -25.55 3163 |  Mount St. Mary's
3120  Tymias Williams           =  -3.07      370  |   -1.95 3105 |   -1.12 2723 |  -25.65 3165 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Chris Fields Jr.          =  -3.07      458  |   -0.58 2252 |   -2.50 3210 |  -21.47 3096 |  Oakland
3122  Bobby Gardner             =  -3.09      375  |   -1.95 3100 |   -1.14 2741 |  -25.95 3170 |  UMES
3123  Elijah Mitchell           =  -3.09      289  |   -1.86 3075 |   -1.23 2805 |  -27.56 3187 |  Prairie View
3124  Nick Jones                =  -3.11      266  |   -1.13 2701 |   -1.98 3140 |  -17.07 2951 |  LSU New Orleans
3125  Gabe Pickens              =  -3.12      121  |   -1.48 2925 |   -1.63 3027 |  -22.46 3112 |  New Mexico St.
3126  Andre Pasha               =  -3.12      339  |   -1.87 3078 |   -1.25 2814 |  -12.02 2661 |  Bryant
3127  Trent Edwards             =  -3.17      357  |   -2.96 3228 |   -0.21 1854 |  -15.42 2872 |  Morgan St.
3128  Tyrell Bowles             =  -3.20      283  |   -2.64 3213 |   -0.56 2234 |  -18.20 2998 |  LIU
3129  John Kelly                =  -3.20      260  |   -2.63 3211 |   -0.57 2245 |  -18.90 3024 |  NJIT
3130  Kendall Blue              =  -3.22      204  |   -0.57 2242 |   -2.65 3223 |   -8.75 2397 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Roderick Williams Jr      =  -3.22      164  |   -1.41 2882 |   -1.80 3083 |  -17.52 2967 |  South Alabama
3132  Nathan Ojukwu             =  -3.23      151  |   -1.04 2626 |   -2.20 3174 |  -21.03 3082 |  Northwestern St.
3133  Davius Loury              =  -3.23      170  |   -2.36 3192 |   -0.88 2542 |  -27.78 3188 |  Chicago St.
3134  Kahlil Singleton          =  -3.24      355  |   -1.55 2955 |   -1.69 3049 |  -15.29 2866 |  LSU New Orleans
3135  Aidan Richard             =  -3.24      374  |   -2.26 3177 |   -0.98 2619 |  -15.62 2881 |  Holy Cross
3136  Alfred Worrell Jr.        =  -3.24      348  |   -1.67 3008 |   -1.57 2998 |  -15.44 2873 |  Morgan St.
3137  Khalil Farmer             =  -3.25      331  |   -1.36 2847 |   -1.90 3110 |  -19.91 3051 |  Rider
3138  Tayshaun Wells            =  -3.26      226  |   -1.75 3034 |   -1.51 2959 |  -22.86 3120 |  Gardner-Webb
3139  Ace Valentine             =  -3.27      272  |   -1.47 2917 |   -1.79 3077 |  -18.68 3015 |  Robert Morris
3140  Michael Wilson Jr.        =  -3.29      438  |   -1.96 3106 |   -1.34 2865 |  -17.75 2977 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Max Ortega                =  -3.32      119  |   -1.90 3086 |   -1.43 2915 |  -27.99 3191 |  Loyola Maryland
3142  Devin Booker              =  -3.32      259  |   -1.40 2872 |   -1.93 3124 |  -14.88 2843 |  La Salle
3143  Shaedon Simpson           =  -3.33      129  |   -2.09 3141 |   -1.24 2810 |  -23.89 3139 |  Saint Peter's
3144  Tajae Jones               =  -3.34      176  |   -2.64 3212 |   -0.70 2377 |  -30.08 3211 |  Wagner
3145  Jacen Holloway            =  -3.34      356  |   -2.75 3221 |   -0.60 2274 |  -10.57 2550 |  Army West Point
3146  Alex Montes               =  -3.35      174  |   -1.21 2764 |   -2.14 3166 |  -32.71 3221 |  Florida A&M
3147  Braylhan Thomas           =  -3.35      185  |   -1.99 3117 |   -1.36 2874 |  -35.35 3233 |  Alcorn
3148  Jacoi Hutchinson          =  -3.36      353  |   -1.59 2974 |   -1.77 3072 |  -11.60 2630 |  Troy
3149  Jermaine Coleman          =  -3.37      132  |   -1.80 3051 |   -1.56 2992 |  -26.53 3179 |  Youngstown St.
3150  Lance Stone               =  -3.37      259  |   -1.54 2949 |   -1.83 3092 |  -22.91 3121 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  AJ Dent                   =  -3.37      386  |   -3.41 3246 |   +0.04 1610 |  -14.09 2795 |  Nicholls
3152  Makoi Mabor Makoi         =  -3.38      279  |   -2.12 3151 |   -1.26 2817 |  -16.79 2943 |  Mercer
3153  Royal Blue Smith          =  -3.39      139  |   -1.30 2810 |   -2.10 3158 |  -11.77 2644 |  Arkansas St.
3154  Danny Stephens            =  -3.40      239  |   -2.56 3207 |   -0.84 2506 |  -16.40 2917 |  Western Ill.
3155  Kobe Edwards              =  -3.42      128  |   -1.62 2987 |   -1.80 3080 |  -18.76 3017 |  Col. of Charleston
3156  Devin Davenport           =  -3.42      144  |   -1.78 3041 |   -1.64 3029 |  -33.60 3226 |  Eastern Ill.
3157  Daveyon Lydner            =  -3.43      167  |   -1.93 3094 |   -1.49 2953 |  -26.39 3174 |  Coppin St.
3158  Anthony Arrington, Jr.    =  -3.43      316  |   -1.33 2825 |   -2.10 3159 |  -18.32 3000 |  Mount St. Mary's
3159  Xavier Istomin-Monroe     =  -3.44      161  |   -1.20 2753 |   -2.25 3186 |  -30.47 3214 |  Detroit Mercy
3160  Chas Lewless              =  -3.45      364  |   -1.39 2869 |   -2.06 3151 |  -16.14 2907 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jackson Skipper           =  -3.45      202  |   -1.86 3074 |   -1.59 3005 |  -23.77 3135 |  Gardner-Webb
3162  Kaden Stuckey             =  -3.47      162  |   -1.34 2828 |   -2.13 3163 |  -27.20 3184 |  Le Moyne
3163  Godswill Erheriene        =  -3.47      379  |   -1.66 3003 |   -1.82 3087 |  -18.46 3008 |  UIW
3164  Grant Whitaker            =  -3.49      151  |   -1.05 2640 |   -2.43 3203 |  -24.99 3154 |  Bellarmine
3165  Jalen Brown               =  -3.50      200  |   -2.23 3170 |   -1.27 2827 |  -21.83 3103 |  Montana
3166  Ries Naugle               =  -3.52      382  |   -2.14 3155 |   -1.38 2887 |  -14.14 2799 |  USC Upstate
3167  Ben Kalonji               =  -3.53      237  |   -2.72 3218 |   -0.81 2478 |  -22.27 3108 |  Chicago St.
3168  Marko Markovic            =  -3.55      117  |   -2.26 3175 |   -1.29 2845 |  -29.25 3202 |  East Texas A&M
3169  Kelcy Phipps              =  -3.55      287  |   -1.69 3016 |   -1.86 3103 |  -16.20 2910 |  UNC Asheville
3170  Marcos Gonzales           =  -3.56      125  |   -0.87 2509 |   -2.69 3227 |  -28.90 3199 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Rob Diaz III              =  -3.56      354  |   -1.77 3039 |   -1.78 3076 |  -13.19 2741 |  North Dakota St.
3172  James Jones               =  -3.57      236  |   -3.08 3233 |   -0.48 2151 |  -18.79 3018 |  Central Conn. St.
3173  Elijah Elliott            =  -3.57      301  |   -1.73 3031 |   -1.84 3096 |  -14.16 2803 |  North Florida
3174  Gideon Ekukwai            =  -3.57      190  |   -1.38 2863 |   -2.20 3175 |  -15.14 2857 |  Delaware St.
3175  Ralph Martino Jr.         =  -3.58      239  |   -1.45 2903 |   -2.13 3165 |  -31.66 3217 |  Florida A&M
3176  Shelton Henton            =  -3.58      198  |   -1.36 2846 |   -2.23 3184 |  -16.41 2919 |  Lafayette
3177  Tayeshawn Cunningham-Pemb =  -3.59      305  |   -1.73 3033 |   -1.86 3101 |  -16.75 2939 |  Quinnipiac
3178  Keenan Garner             =  -3.60      339  |   -0.87 2507 |   -2.73 3230 |  -15.44 2874 |  Central Mich.
3179  Deraje Agbaosi            =  -3.60      357  |   -2.52 3203 |   -1.09 2702 |  -17.92 2983 |  Mercyhurst
3180  Jahmari Hamilton-Brown    =  -3.62      158  |   -2.10 3145 |   -1.52 2969 |  -45.90 3248 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Jozohn Price              =  -3.63      143  |   -1.10 2682 |   -2.53 3213 |  -33.02 3222 |  N.C. Central
3182  Braylon Johnson           =  -3.65      195  |   -1.29 2808 |   -2.36 3196 |  -41.39 3244 |  Ark.-Pine Bluff
3183  Luke Mayberry             =  -3.66      145  |   -2.80 3223 |   -0.86 2529 |  -23.83 3137 |  Navy
3184  Devin Ceaser              =  -3.66      250  |   -3.17 3237 |   -0.50 2166 |  -19.07 3029 |  UMBC
3185  Khalil Badru              =  -3.66      232  |   -0.44 2144 |   -3.22 3245 |  -13.21 2742 |  Vermont
3186  Tyler Spratt              =  -3.67      295  |   -1.76 3036 |   -1.91 3117 |  -22.48 3113 |  Detroit Mercy
3187  Carter Berg-McLean        =  -3.68      343  |   -2.05 3134 |   -1.63 3025 |  -16.79 2942 |  Loyola Maryland
3188  Denver Anglin             =  -3.69      365  |   -1.32 2820 |   -2.38 3198 |  -10.13 2520 |  Merrimack
3189  Daniel Dormu              =  -3.69      259  |   -1.47 2915 |   -2.22 3182 |  -28.51 3194 |  Southern U.
3190  Jayden Kelsey             =  -3.70      182  |   -1.85 3068 |   -1.85 3098 |  -17.05 2950 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Nate Fouts                =  -3.72      342  |   -2.25 3174 |   -1.46 2941 |  -21.18 3089 |  Canisius
3192  Malek Robinson            =  -3.77      331  |   -2.15 3159 |   -1.62 3020 |  -19.85 3050 |  Chicago St.
3193  Jahseem Felton            =  -3.78      136  |   -1.86 3073 |   -1.92 3119 |  -40.86 3242 |  Alcorn
3194  Mario Tatum, Jr.          =  -3.78      369  |   -1.87 3076 |   -1.91 3113 |  -16.34 2915 |  NJIT
3195  Jordan Lowery             =  -3.79      192  |   -1.81 3054 |   -1.98 3138 |  -24.92 3152 |  Cleveland St.
3196  Kean Webb                 =  -3.81      224  |   -2.31 3182 |   -1.50 2955 |  -21.99 3105 |  UAlbany
3197  Deondrea Lindsey          =  -3.81      203  |   -2.74 3220 |   -1.07 2692 |  -15.40 2870 |  Tennessee St.
3198  Rayvon Griffith           =  -3.83      251  |   -0.08 1781 |   -3.75 3251 |  -23.39 3130 |  Cleveland St.
3199  Rex Stirling              =  -3.84      128  |   -1.88 3080 |   -1.96 3135 |  -36.64 3235 |  Jacksonville
3200  Vince Buzelis             =  -3.85      358  |   -1.94 3098 |   -1.90 3112 |   -9.08 2421 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Darrion Sutton            =  -3.86      236  |   -1.29 2803 |   -2.58 3219 |  -22.32 3109 |  Southeast Mo. St.
3202  Dorian McMillian          =  -3.87      405  |   -3.12 3235 |   -0.75 2425 |  -25.11 3157 |  Jackson St.
3203  Nicholas McLean           =  -3.89      181  |   -1.47 2913 |   -2.43 3202 |  -21.35 3092 |  Queens (NC)
3204  Pavle Stosic              =  -3.91      192  |   -0.73 2390 |   -3.17 3244 |  -26.30 3172 |  FDU
3205  Juok Riak                 =  -3.93      148  |   -1.23 2772 |   -2.70 3228 |  -29.63 3206 |  Southern Utah
3206  Mike James                =  -3.93      291  |   -1.82 3057 |   -2.11 3161 |  -25.69 3167 |  Alabama St.
3207  Chandler Davis            =  -3.93      223  |   -2.54 3205 |   -1.39 2893 |  -31.73 3218 |  Florida A&M
3208  Juaquin Dixon             =  -3.97      187  |   -2.70 3217 |   -1.27 2830 |  -24.66 3149 |  West Ga.
3209  Trenton Ruth              =  -3.98      284  |   -2.35 3191 |   -1.63 3024 |  -18.87 3023 |  Stonehill
3210  Calvin Sirmans            =  -4.01      331  |   -1.40 2876 |   -2.61 3221 |  -34.27 3228 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Josh Pratt                =  -4.03      261  |   -2.00 3118 |   -2.03 3144 |   -6.27 2175 |  Columbia
3212  Drew McKenna              =  -4.04      254  |   -3.26 3240 |   -0.78 2449 |  -16.25 2912 |  New Hampshire
3213  MACALEAB.RICH             =  -4.05      140  |   -2.29 3180 |   -1.76 3066 |  -46.47 3250 |  Ark.-Pine Bluff
3214  Jai’chaunn Hayes          =  -4.10      297  |   -1.99 3115 |   -2.11 3162 |  -39.89 3241 |  Ark.-Pine Bluff
3215  Victor Ezeh               =  -4.14      322  |   -3.33 3244 |   -0.80 2469 |  -26.94 3182 |  UMES
3216  Jesse Mcintosh            =  -4.15      189  |   -0.78 2433 |   -3.37 3247 |  -22.22 3107 |  William & Mary
3217  Bryan Akanmu              =  -4.19      100  |   -1.36 2850 |   -2.83 3235 |  -44.23 3247 |  Chicago St.
3218  Alvin Cole                =  -4.20      297  |   -2.59 3209 |   -1.61 3017 |  -29.61 3205 |  UMES
3219  Geoff Sprouse             =  -4.21      365  |   -3.01 3231 |   -1.20 2780 |  -18.44 3007 |  Mercyhurst
3220  LeBron Thomas             =  -4.22      121  |   -2.09 3142 |   -2.13 3164 |  -26.46 3178 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Patrick O'Brien           =  -4.24      203  |   -3.52 3247 |   -0.72 2391 |  -23.84 3138 |  Bucknell
3222  Flash Burton              =  -4.24      328  |   -2.21 3168 |   -2.03 3146 |  -19.99 3054 |  UMBC
3223  Zach Kraft                =  -4.27      291  |   -1.61 2983 |   -2.66 3226 |  -16.03 2901 |  North Dakota
3224  Gabriel Martinez          =  -4.29      301  |   -1.81 3052 |   -2.48 3209 |  -30.71 3215 |  Mississippi Val.
3225  Micah Bell                =  -4.30      222  |   -2.43 3197 |   -1.87 3105 |  -32.69 3220 |  Prairie View
3226  Nikk Williams             =  -4.31      227  |   -3.30 3242 |   -1.01 2649 |  -33.05 3223 |  Jackson St.
3227  CJ Smith                  =  -4.32      283  |   -1.77 3038 |   -2.56 3218 |  -39.63 3240 |  Ark.-Pine Bluff
3228  Armari Carraway           =  -4.34      181  |   -2.17 3162 |   -2.17 3172 |  -29.66 3207 |  Chicago St.
3229  Bryce Baker               =  -4.35      360  |   -1.11 2689 |   -3.24 3246 |  -22.08 3106 |  Rider
3230  Ben Pearce                =  -4.38      325  |   -2.47 3199 |   -1.91 3114 |  -13.56 2760 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Jaden Miller              =  -4.38      183  |   -0.81 2460 |   -3.57 3249 |  -33.69 3227 |  Eastern Ill.
3232  Karris Bilal              =  -4.41      434  |   -3.01 3232 |   -1.39 2899 |  -23.68 3134 |  Texas Southern
3233  Brandon Weston            =  -4.41      257  |   -1.88 3079 |   -2.53 3214 |  -19.74 3049 |  Southern Miss.
3234  DeAndre Craig             =  -4.41      334  |   -1.35 2841 |   -3.06 3243 |  -14.18 2804 |  Purdue Fort Wayne
3235  Dayjaun Anderson          =  -4.44      432  |   -1.64 2997 |   -2.80 3233 |  -20.39 3064 |  ULM
3236  Marqueas Bell             =  -4.53      274  |   -1.64 2994 |   -2.89 3237 |  -20.70 3074 |  Southeast Mo. St.
3237  Trey Thomas               =  -4.61      354  |   -2.30 3181 |   -2.31 3192 |  -33.08 3224 |  Alcorn
3238  Everett Barnes            =  -4.62      204  |   -2.99 3230 |   -1.63 3026 |  -26.46 3177 |  Loyola Maryland
3239  Markus Blackwell          =  -4.84      111  |   -3.29 3241 |   -1.55 2988 |  -45.92 3249 |  Eastern Ill.
3240  Preist Ryan               =  -4.86      388  |   -2.69 3216 |   -2.16 3171 |  -20.11 3057 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Killian Gribben           =  -4.87      207  |   -2.90 3227 |   -1.97 3136 |  -25.14 3158 |  Maine
3242  Daisean Williford         =  -5.08      369  |   -2.10 3144 |   -2.98 3240 |  -29.96 3209 |  Florida A&M
3243  Josh Powell               =  -5.08      217  |   -2.34 3187 |   -2.74 3231 |  -41.58 3245 |  Alcorn
3244  Jalen Tatum               =  -5.16      406  |   -3.31 3243 |   -1.84 3097 |  -37.96 3236 |  Ark.-Pine Bluff
3245  Kalli Johnson             =  -5.31      243  |   -2.32 3184 |   -2.99 3241 |  -43.84 3246 |  Ark.-Pine Bluff
3246  Clinton Efinda            =  -5.34      431  |   -2.44 3198 |   -2.90 3238 |  -21.08 3084 |  Canisius
3247  Treven Raymon             =  -5.57      218  |   -2.57 3208 |   -3.00 3242 |  -25.79 3169 |  South Carolina St.
3248  Jaden Kempson             =  -5.93      375  |   -3.90 3249 |   -2.04 3148 |  -31.06 3216 |  Florida A&M
3249  Ma'Kye Taylor             =  -5.96      308  |   -3.12 3234 |   -2.84 3236 |  -38.87 3238 |  Alcorn
3250  Saadiq Moore              =  -6.79      323  |   -4.32 3251 |   -2.46 3207 |  -34.54 3230 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Creed Williamson          =  -7.31      324  |   -3.58 3248 |   -3.73 3250 |  -47.92 3251 |  Ark.-Pine Bluff
```
