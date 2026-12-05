# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-04. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 04 Friday, 1478 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 76+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.2 points
per 40 minutes; pace = 71.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.34      351  |   +5.43    2 |   +3.91    4 |  +51.23    4 |  LSU
   2  Ajsa Sivka                =  +8.45      228  |   +4.39   15 |   +4.07    2 |  +50.09    6 |  Kentucky
   3  JuJu Watkins              =  +8.04      250  |   +4.31   17 |   +3.72    5 |  +36.98   66 |  Southern California
   4  Dallas Loughridge         =  +7.97      246  |   +5.38    3 |   +2.58   51 |  +45.13   17 |  Michigan
   5  Breya Cunningham          =  +7.84      223  |   +5.51    1 |   +2.33   78 |  +45.28   15 |  Texas
   6  Jada Williams             =  +7.67      347  |   +4.22   21 |   +3.45    8 |  +48.34   10 |  LSU
   7  Zamareya Jones            =  +7.57      297  |   +4.58   10 |   +2.99   23 |  +38.56   51 |  Louisville
   8  Tessa Johnson             =  +7.54      304  |   +4.41   14 |   +3.13   15 |  +30.08  126 |  South Carolina
   9  Aubrey Galvan             =  +7.35      318  |   +4.94    4 |   +2.41   70 |  +34.70   81 |  Vanderbilt
  10  Grace Knox                =  +7.21      263  |   +3.78   36 |   +3.43    9 |  +53.89    2 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Bryanna Preston           =  +7.05      234  |   +4.93    5 |   +2.12  115 |  +41.51   34 |  Texas
  12  Jadyn Wooten              =  +6.74      318  |   +4.25   20 |   +2.49   58 |  +39.43   41 |  TCU
  13  ZaKiyah Johnson           =  +6.73      276  |   +3.65   45 |   +3.08   18 |  +52.13    3 |  LSU
  14  Clara Strack              =  +6.69      200  |   +3.61   46 |   +3.08   17 |  +48.85    8 |  Kentucky
  15  Olivia Olson              =  +6.64      242  |   +4.12   22 |   +2.52   55 |  +42.24   32 |  Michigan
  16  KK Arnold                 =  +6.61      233  |   +3.70   41 |   +2.91   26 |  +24.50  258 |  UConn
  17  Amiah Hargrove            =  +6.61      176  |   +3.10   83 |   +3.50    7 |  +49.39    7 |  Nebraska
  18  Tianna Thompson           =  +6.60      263  |   +3.96   31 |   +2.65   41 |  +38.95   47 |  Baylor
  19  Avery Howell              =  +6.54      231  |   +4.68    8 |   +1.86  179 |  +38.42   54 |  Washington
  20  Jaloni Cambridge          =  +6.53      289  |   +4.48   11 |   +2.05  131 |  +29.18  142 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Joyce Edwards             =  +6.48      252  |   +3.48   51 |   +3.00   22 |  +31.15  113 |  South Carolina
  22  Tajianna Roberts          =  +6.45      300  |   +4.46   12 |   +2.00  146 |  +33.92   89 |  Louisville
  23  Sienna Betts              =  +6.43      213  |   +2.29  198 |   +4.15    1 |  +34.29   85 |  UCLA
  24  Kennedy Smith             =  +6.37      240  |   +4.07   25 |   +2.31   79 |  +33.37   96 |  Southern California
  25  Sarah Strong              =  +6.31      275  |   +3.14   82 |   +3.17   14 |  +19.64  379 |  UConn
  26  Yuting Deng               =  +6.30      256  |   +4.93    6 |   +1.38  374 |  +35.88   75 |  Oklahoma St.
  27  Berry Wallace             =  +6.24      180  |   +4.62    9 |   +1.63  277 |  +44.39   18 |  Illinois
  28  Jenica Lewis              =  +6.23      244  |   +4.90    7 |   +1.33  410 |  +33.45   95 |  Notre Dame
  29  Tara Daye                 =  +6.15      327  |   +4.08   24 |   +2.07  128 |  +29.04  144 |  Rutgers
  30  Hannah Hidalgo            =  +6.13      305  |   +4.01   28 |   +2.12  114 |  +31.11  114 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Saniyah Hall              =  +6.12      222  |   +3.33   68 |   +2.79   32 |  +35.34   78 |  Southern California
  32  Sahara Williams           =  +6.07      287  |   +3.43   59 |   +2.64   42 |  +33.46   94 |  Oklahoma
  33  Jayda Clark               =  +6.03      249  |   +3.77   38 |   +2.27   88 |  +37.40   59 |  Texas
  34  Monique Bobongie          =  +6.00      232  |   +3.15   81 |   +2.85   29 |  +34.46   83 |  Michigan St.
  35  Laila Reynolds            =  +5.99      236  |   +2.68  131 |   +3.31   11 |  +48.46    9 |  LSU
  36  Addi Mack                 =  +5.94      238  |   +3.20   77 |   +2.74   35 |  +30.91  116 |  Maryland
  37  Gal Raviv                 =  +5.94      325  |   +3.49   50 |   +2.45   64 |  +29.68  132 |  Miami (FL)
  38  Te'Yala Delfosse          =  +5.91      234  |   +4.09   23 |   +1.82  196 |  +41.02   37 |  Michigan
  39  Syla Swords               =  +5.90      246  |   +3.33   67 |   +2.57   52 |  +40.14   39 |  Michigan
  40  Donovyn Hunter            =  +5.88      248  |   +3.15   80 |   +2.73   36 |  +29.75  130 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Emely Rodriguez           =  +5.87      256  |   +1.95  285 |   +3.92    3 |  +22.18  306 |  Syracuse
  42  Kate Koval                =  +5.85      257  |   +3.68   42 |   +2.17  105 |  +35.93   73 |  Baylor
  43  Agot Makeer               =  +5.81      245  |   +3.91   33 |   +1.90  170 |  +26.25  218 |  South Carolina
  44  Addy Nyemchek             =  +5.77      268  |   +4.02   27 |   +1.74  229 |  +29.30  140 |  Indiana
  45  Jovana Popovic            =  +5.76      277  |   +2.80  112 |   +2.97   25 |  +17.79  431 |  UConn
  46  Jerzy Robinson            =  +5.76      212  |   +3.67   44 |   +2.09  119 |  +31.97  107 |  South Carolina
  47  Madison Booker            =  +5.73      256  |   +3.47   55 |   +2.26   92 |  +35.92   74 |  Texas
  48  Trinity Turner            =  +5.71      302  |   +4.05   26 |   +1.66  264 |  +33.25   98 |  Baylor
  49  Sayvia Sellers            =  +5.70      217  |   +4.46   13 |   +1.25  449 |  +37.52   57 |  Washington
  50  Britt Prince              =  +5.68      223  |   +3.67   43 |   +2.01  141 |  +41.11   36 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Brooklyn Stewart          =  +5.68      191  |   +3.22   76 |   +2.45   63 |  +41.35   35 |  Oklahoma
  52  Chloe Kitts               =  +5.62      212  |   +3.00   91 |   +2.62   46 |  +28.84  148 |  South Carolina
  53  Liv McGill                =  +5.55      234  |   +3.34   66 |   +2.21   98 |  +37.29   62 |  Oklahoma St.
  54  Jazzy Davidson            =  +5.54      242  |   +4.31   18 |   +1.23  454 |  +33.03   99 |  Southern California
  55  Riley Nelson              =  +5.45      197  |   +1.88  306 |   +3.57    6 |  +27.53  173 |  Duke
  56  Jessie-May Hall           =  +5.44      247  |   +4.30   19 |   +1.14  512 |  +38.24   55 |  TCU
  57  Lanie Grant               =  +5.40      259  |   +4.36   16 |   +1.03  578 |  +38.03   56 |  TCU
  58  Mikayla Blakes            =  +5.39      333  |   +2.97   95 |   +2.42   68 |  +29.86  129 |  Vanderbilt
  59  Milou van Vliet           =  +5.39      132  |   +3.26   72 |   +2.13  113 |  +30.07  127 |  Fairfield
  60  Theryn Hallock            =  +5.38      254  |   +2.73  122 |   +2.65   40 |  +31.32  111 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Kendall Dudley            =  +5.34      200  |   +3.31   70 |   +2.03  135 |  +42.41   30 |  Michigan
  62  MiLaysia Fulwiley         =  +5.32      228  |   +2.20  214 |   +3.11   16 |  +47.34   11 |  LSU
  63  Jada Eads                 =  +5.32      249  |   +2.60  142 |   +2.72   37 |  +27.62  172 |  Tennessee
  64  Imari Berry               =  +5.28      260  |   +3.98   30 |   +1.31  425 |  +35.42   77 |  Louisville
  65  Clara Bielefeld           =  +5.28      203  |   +2.49  156 |   +2.78   33 |  +42.70   29 |  TCU
  66  Tilda Trygger             =  +5.27      179  |   +3.70   40 |   +1.57  297 |  +39.79   40 |  Washington
  67  Kaylene Smikle            =  +5.23      256  |   +2.94   97 |   +2.28   85 |  +27.29  178 |  Tennessee
  68  Ashlynn Shade             =  +5.20      254  |   +3.48   53 |   +1.72  235 |  +18.51  407 |  UConn
  69  Clara Silva               =  +5.17      256  |   +3.06   86 |   +2.11  118 |  +38.57   50 |  TCU
  70  Aaliyah Crump             =  +5.17      200  |   +2.49  158 |   +2.68   39 |  +27.15  180 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  LeeLee Bell               =  +5.14      244  |   +2.06  249 |   +3.08   19 |  +33.60   91 |  Oklahoma
  72  Alayna West               =  +5.13      276  |   +3.34   65 |   +1.79  211 |  +31.61  108 |  Alabama
  73  Asia Boone                =  +5.12      216  |   +3.01   90 |   +2.11  117 |  +41.88   33 |  Kentucky
  74  Madison St. Rose          =  +5.06      279  |   +3.72   39 |   +1.34  403 |  +29.95  128 |  Notre Dame
  75  Kylee Kitts               =  +5.04      242  |   +2.52  153 |   +2.52   53 |  +28.70  150 |  Ohio St.
  76  Daniela Abies             =  +5.02      234  |   +2.87  100 |   +2.15  111 |  +23.44  275 |  St. John's (NY)
  77  Toby Fournier             =  +5.00      173  |   +2.57  145 |   +2.43   65 |  +28.33  160 |  Duke
  78  Amarachi Kimpson          =  +4.98      302  |   +2.67  132 |   +2.31   80 |  +29.05  143 |  Miami (FL)
  79  Diana Collins             =  +4.93      201  |   +2.14  230 |   +2.79   31 |  +42.75   28 |  Kentucky
  80  Kate Harpring             =  +4.89      320  |   +2.71  127 |   +2.18  103 |  +14.39  539 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Chazadi Wright            =  +4.89      297  |   +3.39   61 |   +1.50  316 |  +22.93  288 |  Iowa
  82  McKenna Woliczko          =  +4.89      236  |   +3.92   32 |   +0.97  622 |  +26.47  212 |  Iowa
  83  Gabby Minus               =  +4.89      199  |   +2.30  196 |   +2.59   49 |  +32.12  105 |  Tennessee
  84  Aaliyah Chavez            =  +4.86      205  |   +2.35  184 |   +2.51   56 |  +30.40  121 |  Oklahoma
  85  Gretchen Dolan            =  +4.84      144  |   +3.36   63 |   +1.49  325 |  +44.14   21 |  Illinois
  86  Kennedy Blair             =  +4.83      257  |   +3.09   84 |   +1.75  226 |  +29.70  131 |  Michigan St.
  87  Devin Coppinger           =  +4.82      217  |   +4.00   29 |   +0.82  727 |  +34.43   84 |  Washington
  88  Libby Fandel              =  +4.76      297  |   +2.94   98 |   +1.82  195 |  +13.19  580 |  Kansas
  89  Mykelle Richards          =  +4.76      182  |   +1.57  415 |   +3.19   13 |  +37.10   64 |  Alabama
  90  Courtney Ogden            =  +4.74      153  |   +2.50  155 |   +2.24   94 |  +44.21   20 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Allison Weidner           =  +4.72      152  |   +2.88   99 |   +1.84  190 |  +45.13   16 |  Nebraska
  92  Uche Izoje                =  +4.71      284  |   +2.45  166 |   +2.26   89 |  +19.68  375 |  Syracuse
  93  Solè Williams             =  +4.70      269  |   +3.50   49 |   +1.20  473 |  +25.28  242 |  Florida St.
  94  Naomi White               =  +4.69      227  |   +3.48   52 |   +1.21  466 |  +24.51  257 |  Tennessee
  95  Favour Nwaedozi           =  +4.68      240  |   +2.86  102 |   +1.82  199 |  +25.40  240 |  Mississippi St.
  96  Ahnay Adams               =  +4.67      288  |   +2.62  140 |   +2.05  132 |  +28.42  158 |  Miami (FL)
  97  Grace Grocholski          =  +4.67      276  |   +2.48  162 |   +2.19   99 |  +23.45  274 |  Minnesota
  98  Jacy Abii                 =  +4.61      246  |   +2.83  106 |   +1.78  214 |  +30.60  120 |  Notre Dame
  99  Ava Heiden                =  +4.57      232  |   +1.95  284 |   +2.62   45 |  +25.24  244 |  Iowa
 100  Savannah Swords           =  +4.56      206  |   +2.70  128 |   +1.87  178 |  +38.70   48 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Shawnee Nordstrom         =  +4.56      231  |   +2.62  139 |   +1.94  161 |  +22.01  314 |  LMU (CA)
 102  Zahirah Walton            =  +4.53      282  |   +2.27  201 |   +2.27   87 |  +19.50  383 |  West Virginia
 103  Oluchi Okananwa           =  +4.53      198  |   +3.52   48 |   +1.01  593 |  +29.57  135 |  Maryland
 104  Achol Akot                =  +4.52      232  |   +2.80  110 |   +1.72  236 |  +17.57  437 |  North Carolina
 105  Samyha Suffren            =  +4.44      228  |   +2.87  101 |   +1.57  294 |  +27.43  176 |  Virginia Tech
 106  KK Bransford              =  +4.43      216  |   +2.28  200 |   +2.15  109 |  +26.99  187 |  UCLA
 107  Jordyn Jackson            =  +4.43      151  |   +2.75  116 |   +1.68  256 |  +32.58  100 |  Maryland
 108  Zya Vann                  =  +4.43      182  |   +2.75  118 |   +1.68  254 |  +36.94   67 |  Texas
 109  Gisella Maul              =  +4.42      263  |   +2.54  151 |   +1.88  175 |  +24.63  250 |  California
 110  Mackenly Randolph         =  +4.39      184  |   +3.77   37 |   +0.62  898 |  +33.50   93 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jess-Mine Zodia           =  +4.39      170  |   +2.48  160 |   +1.91  165 |  +34.65   82 |  Miami (FL)
 112  Jada Richard              =  +4.38      256  |   +2.01  262 |   +2.37   74 |  +22.02  313 |  Ole Miss
 113  Cearah Parchment          =  +4.37      142  |   +2.73  123 |   +1.65  271 |  +43.29   22 |  Illinois
 114  Giselle Janowski          =  +4.37      168  |   +1.95  283 |   +2.42   69 |  +28.12  166 |  Wisconsin
 115  Malia Samuels             =  +4.37      276  |   +2.12  233 |   +2.24   93 |  +26.43  214 |  Indiana
 116  Ashlyn Watkins            =  +4.33      192  |   +2.46  165 |   +1.87  177 |  +28.99  146 |  South Carolina
 117  Vernell Atamah            =  +4.32      183  |   +2.38  177 |   +1.95  157 |  +38.99   46 |  Vanderbilt
 118  Gia Cooke                 =  +4.31      318  |   +3.04   88 |   +1.27  435 |  +18.49  408 |  West Virginia
 119  Jessica Dimaro            =  +4.29      208  |   +1.86  312 |   +2.43   67 |  +28.75  149 |  Virginia Tech
 120  Nene Ndiaye               =  +4.29      294  |   +2.81  108 |   +1.48  331 |  +29.48  138 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Amari Whiting             =  +4.29      223  |   +1.83  330 |   +2.46   62 |  +25.42  239 |  Iowa
 122  Taylor Feldman            =  +4.28      157  |   +2.19  215 |   +2.09  123 |  +25.61  234 |  High Point
 123  Lara Somfai               =  +4.28      251  |   +2.60  143 |   +1.68  255 |  +36.53   69 |  TCU
 124  Me'Arah O'Neal            =  +4.27      199  |   +1.68  379 |   +2.59   50 |  +40.74   38 |  Kentucky
 125  Camille Williams          =  +4.26      107  |   +3.17   78 |   +1.09  546 |  +50.93    5 |  TCU
 126  Ashlyn Koupal             =  +4.26      168  |   +2.99   93 |   +1.27  436 |  +39.41   42 |  Nebraska
 127  Brihanna Crittendon       =  +4.26      149  |   +1.21  587 |   +3.05   21 |  +37.37   61 |  Texas
 128  Marta Llompart            =  +4.22      317  |   +2.97   96 |   +1.25  446 |  +24.38  260 |  Houston
 129  Sofia Ceppellotti         =  +4.17      283  |   +2.33  188 |   +1.84  191 |  +26.54  211 |  Texas St.
 130  Carys Baker               =  +4.15      234  |   +2.36  181 |   +1.80  203 |  +34.02   88 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Maddie Webber             =  +4.14      119  |   +2.40  174 |   +1.75  228 |  +43.10   24 |  Illinois
 132  Tamar Singer              =  +4.14      322  |   +0.75  862 |   +3.39   10 |  +28.49  155 |  Butler
 133  Laci Steele               =  +4.13      205  |   +1.06  664 |   +3.08   20 |  +26.09  221 |  Wisconsin
 134  Desiree Wooten            =  +4.12      332  |   +2.75  117 |   +1.37  377 |  +13.76  556 |  NC State
 135  Taliyah Henderson         =  +4.11      241  |   +1.96  280 |   +2.15  112 |  +22.49  299 |  Clemson
 136  Rashunda Jones            =  +4.10      248  |   +2.14  229 |   +1.96  154 |  +26.90  193 |  Arizona St.
 137  Karlee White              =  +4.09      354  |   +3.35   64 |   +0.74  792 |   +8.03  834 |  Harvard
 138  Elif Istanbulluoglu       =  +4.09      186  |   +1.80  340 |   +2.29   83 |  +34.85   80 |  Louisville
 139  Tianna Chambers           =  +4.09      267  |   +2.21  212 |   +1.88  173 |  +28.64  151 |  Alabama
 140  Destiny Jackson           =  +4.08       80  |   +2.35  183 |   +1.73  232 |  +58.99    1 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taylor Stremlow           =  +4.08      184  |   +2.84  105 |   +1.24  452 |  +26.88  194 |  Iowa
 142  Khamil Pierre             =  +4.07      307  |   +2.85  104 |   +1.22  459 |  +14.08  551 |  NC State
 143  Bella Hines               =  +4.07      200  |   +2.16  225 |   +1.91  166 |  +38.53   52 |  TCU
 144  Zakiya Stephenson         =  +4.05      263  |   +1.53  431 |   +2.52   54 |  +14.53  532 |  James Madison
 145  Kiyomi McMiller           =  +4.04      282  |   +2.52  152 |   +1.52  312 |  +12.66  608 |  Florida
 146  Meredith Mayes            =  +4.03      153  |   +2.44  167 |   +1.58  290 |  +24.76  248 |  Abilene Christian
 147  Sara Okeke                =  +4.01      176  |   +3.42   60 |   +0.59  926 |  +33.80   90 |  Southern California
 148  Chyra Evans               =  +4.00      234  |   +2.35  182 |   +1.65  270 |  +20.91  336 |  Utah
 149  Alex-Anne Bessette        =  +4.00      179  |   +3.45   57 |   +0.55  976 |  +27.78  168 |  Iowa St.
 150  Blanca Quinonez           =  +3.99      217  |   +1.11  644 |   +2.88   28 |  +15.57  503 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Delaney Thomas            =  +3.99      173  |   +1.90  296 |   +2.09  124 |  +25.60  236 |  Duke
 152  Shaila Nde                =  +3.97      335  |   +2.40  172 |   +1.58  291 |  +14.48  534 |  Kansas St.
 153  Nevaeh Jackson            =  +3.97      312  |   +1.50  438 |   +2.47   60 |  +28.55  153 |  Butler
 154  Adriana Díaz              =  +3.97      170  |   +3.79   35 |   +0.17 1357 |  +29.66  134 |  Ohio St.
 155  Timea Gardiner            =  +3.96      195  |   +2.17  220 |   +1.79  210 |  +28.21  164 |  UCLA
 156  Lucia Yenes               =  +3.96      185  |   +2.74  119 |   +1.22  461 |  +20.36  350 |  San Francisco
 157  Leah Macy                 =  +3.95      279  |   +2.17  221 |   +1.78  213 |  +26.97  190 |  Notre Dame
 158  Leila Wells               =  +3.95      261  |   +1.69  377 |   +2.26   90 |  +24.28  263 |  Virginia Tech
 159  Reese Beaty               =  +3.93      284  |   +2.22  210 |   +1.71  241 |  +21.04  335 |  Mississippi St.
 160  Jade Tillman              =  +3.93      168  |   +2.47  163 |   +1.46  337 |  +26.98  188 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Talaysia Cooper           =  +3.92      213  |   +1.11  646 |   +2.81   30 |  +21.91  318 |  Ole Miss
 162  Fadima Tall               =  +3.92      290  |   +2.81  109 |   +1.11  533 |   +9.62  743 |  Princeton
 163  Jordan Lee                =  +3.91      278  |   +2.03  258 |   +1.88  174 |  +23.35  277 |  South Carolina
 164  Bri McDaniel              =  +3.90      172  |   +1.88  303 |   +2.02  140 |  +24.77  247 |  Maryland
 165  Chloe Briggs              =  +3.90      246  |   +1.99  268 |   +1.91  167 |  +15.00  518 |  California Baptist
 166  Audi Crooks               =  +3.89      262  |   +2.62  141 |   +1.27  438 |  +30.08  125 |  Oklahoma St.
 167  Kate Sears                =  +3.88      212  |   +2.23  207 |   +1.65  269 |  +26.83  198 |  Virginia Tech
 168  Taliah Scott              =  +3.88      306  |   +3.24   74 |   +0.65  871 |  +29.04  145 |  Baylor
 169  Sienna Harvey             =  +3.88      285  |   +2.02  259 |   +1.86  185 |  +21.50  327 |  Iowa St.
 170  Laila Hull                =  +3.88      175  |   +1.38  498 |   +2.50   57 |  +20.29  351 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jana Sallman              =  +3.87      176  |   +1.54  427 |   +2.34   77 |  +16.43  474 |  Grand Canyon
 172  McKinna Brackens          =  +3.87      242  |   +2.66  135 |   +1.21  470 |  +26.77  201 |  Arizona St.
 173  Diawna Carter-Hartley     =  +3.85      202  |   +2.76  115 |   +1.08  551 |  +17.82  428 |  Xavier
 174  Ashley Sofilkanich        =  +3.85      128  |   +1.95  287 |   +1.90  169 |  +45.50   14 |  Michigan
 175  Janeya Grant              =  +3.81      231  |   +1.53  430 |   +2.28   86 |  +20.91  337 |  St. John's (NY)
 176  Brooklyn Meyer            =  +3.81      215  |   +3.60   47 |   +0.21 1330 |   +8.52  798 |  South Dakota St.
 177  Kathy-Emma Otto           =  +3.80      160  |   +1.46  452 |   +2.34   76 |  +31.22  112 |  Michigan St.
 178  Tatum Greene              =  +3.80      230  |   +1.87  310 |   +1.93  162 |  +26.55  210 |  Florida St.
 179  Alana Obianozie           =  +3.80      195  |   +1.82  337 |   +1.98  150 |  +21.38  330 |  Louisiana Tech
 180  Logan Nissley             =  +3.79      106  |   +1.96  279 |   +1.83  194 |  +43.25   23 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Anovia Sheals             =  +3.79      347  |   +2.67  133 |   +1.12  524 |   +9.87  724 |  George Mason
 182  Kenzie Hare               =  +3.78      301  |   +2.11  236 |   +1.67  261 |  +24.59  253 |  Indiana
 183  Ryann Bennett             =  +3.78      158  |   +3.38   62 |   +0.40 1124 |  +32.05  106 |  Southern California
 184  Elodie Lutbert            =  +3.78      249  |   +2.72  126 |   +1.06  562 |  +26.98  189 |  Houston
 185  Mia Woolfolk              =  +3.77      264  |   +2.15  227 |   +1.62  283 |  +28.85  147 |  Vanderbilt
 186  Stailee Heard             =  +3.76      311  |   +2.83  107 |   +0.94  642 |  +26.78  200 |  Oklahoma St.
 187  Aaliyah Moore             =  +3.75      186  |   +2.02  261 |   +1.73  233 |  +24.31  262 |  Tennessee
 188  Avary Cain                =  +3.74      273  |   +3.08   85 |   +0.66  856 |  +21.51  326 |  Oregon
 189  Aaliyah Guyton            =  +3.72      147  |   +3.06   87 |   +0.66  855 |  +37.06   65 |  Illinois
 190  Filipa Barros             =  +3.71      279  |   +2.39  175 |   +1.32  416 |  +17.54  439 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Rusne Augustinaite        =  +3.70      223  |   +1.54  426 |   +2.16  108 |  +23.40  276 |  Clemson
 192  Brynn McGaughy            =  +3.69      191  |   +2.46  164 |   +1.23  456 |  +34.06   87 |  Washington
 193  Kambree Taylor            =  +3.68      182  |   +2.18  218 |   +1.51  315 |  +26.08  222 |  BYU
 194  Tjasa Turnsek             =  +3.68      251  |   +1.95  282 |   +1.73  234 |  +22.64  296 |  Iowa St.
 195  Meredith Venner           =  +3.68      157  |   +2.54  150 |   +1.14  514 |  +36.85   68 |  Pittsburgh
 196  Mia Pauldo                =  +3.68      375  |   +3.00   92 |   +0.68  841 |  +22.20  304 |  Rutgers
 197  Taryn Barbot              =  +3.67      306  |   +2.42  171 |   +1.25  448 |  +27.12  182 |  Pittsburgh
 198  Trista Fayta              =  +3.66      289  |   +2.51  154 |   +1.15  507 |  +20.07  362 |  Illinois St.
 199  Mecailin Marshall         =  +3.66      205  |   +1.55  421 |   +2.11  116 |  +19.27  386 |  Colorado
 200  Naomi Jones               =  +3.65      227  |   +2.49  157 |   +1.16  505 |  +26.83  197 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Sophia Vital              =  +3.63      270  |   +2.10  239 |   +1.53  311 |  +13.28  574 |  Rhode Island
 202  Tori Oehrlein             =  +3.63      165  |   +3.16   79 |   +0.47 1057 |  +27.16  179 |  Minnesota
 203  Maya Makalusky            =  +3.63      210  |   +2.36  179 |   +1.27  439 |  +28.48  157 |  Indiana
 204  Saniya Jackson            =  +3.63      258  |   +1.37  501 |   +2.26   91 |  +29.41  139 |  Butler
 205  Hannah Chicken            =  +3.62      239  |   +1.62  402 |   +2.00  145 |  +21.94  316 |  Illinois St.
 206  Reese Ross                =  +3.60      263  |   +1.90  295 |   +1.70  246 |  +31.46  110 |  Baylor
 207  Macie Arzner              =  +3.60      159  |   +1.89  299 |   +1.70  242 |  +33.58   92 |  Pittsburgh
 208  Jade Weathersby           =  +3.58      204  |   +2.18  217 |   +1.40  364 |  +13.36  569 |  Florida
 209  Natalie Potts             =  +3.57      161  |   +1.95  286 |   +1.63  278 |  +39.36   43 |  Nebraska
 210  Justine Loubens           =  +3.57       76  |   +1.90  298 |   +1.67  259 |  +47.01   12 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Maddi Stewart             =  +3.57      127  |   +0.95  723 |   +2.62   44 |  +42.77   27 |  Nebraska
 212  Ace Austin                =  +3.55      364  |   +2.22  209 |   +1.33  407 |  +23.22  281 |  Alabama
 213  Kailey Woolston           =  +3.55      265  |   +1.93  292 |   +1.63  280 |  +21.04  334 |  BYU
 214  Nunu Agara                =  +3.55      203  |   +1.47  449 |   +2.08  125 |  +26.96  191 |  Maryland
 215  Kymora Johnson            =  +3.54      322  |   +3.26   73 |   +0.28 1248 |  +11.47  654 |  Virginia
 216  Alexia Weaver             =  +3.54      251  |   +1.84  319 |   +1.69  252 |  +16.32  476 |  Louisiana Tech
 217  Danyella Mporokoso        =  +3.53      242  |   +3.28   71 |   +0.26 1275 |  +21.97  315 |  Illinois St.
 218  Brinley Cannon            =  +3.52      251  |   +1.83  326 |   +1.69  253 |  +21.23  331 |  BYU
 219  Brooke Quarles-Daniels    =  +3.51       83  |   +1.48  445 |   +2.03  136 |  +43.08   25 |  South Carolina
 220  Sara Sambolic             =  +3.50       98  |   +2.10  242 |   +1.40  363 |  +39.15   45 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Erin Woodson              =  +3.49      214  |   +2.67  134 |   +0.83  722 |  +17.57  438 |  Abilene Christian
 222  Autumn Fleary             =  +3.49      182  |   +1.85  314 |   +1.64  272 |  +22.58  298 |  Duke
 223  Kennadi Williams          =  +3.48      160  |   +1.62  401 |   +1.86  182 |  +38.58   49 |  Nebraska
 224  Alicia Tournebize         =  +3.46       94  |   +1.17  599 |   +2.29   84 |  +42.35   31 |  South Carolina
 225  Edina Strausz             =  +3.45      227  |   +1.75  348 |   +1.70  245 |  +23.21  283 |  Tulane
 226  Cassie Gallagher          =  +3.44      254  |   +2.36  180 |   +1.08  549 |   +8.07  830 |  Marshall
 227  Lourdes Da Silva Costa    =  +3.43      280  |   +1.26  555 |   +2.17  104 |  +11.31  661 |  George Mason
 228  Lola Lampley              =  +3.43      159  |   +1.83  325 |   +1.60  288 |  +44.25   19 |  LSU
 229  Lena Girardi              =  +3.42      262  |   +2.38  176 |   +1.04  572 |  +18.34  410 |  Utah
 230  Ari Long                  =  +3.42      333  |   +2.37  178 |   +1.05  567 |  +17.89  422 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Divine Tumba              =  +3.42      174  |   +1.97  273 |   +1.45  344 |  +23.18  284 |  West Virginia
 232  Laia Conesa               =  +3.41      237  |   +2.72  125 |   +0.69  838 |  +18.71  403 |  Utah
 233  Meeyah Green              =  +3.39      136  |   +1.92  293 |   +1.48  332 |  +29.51  137 |  Clemson
 234  Amori Jarrett             =  +3.37      168  |   +1.59  405 |   +1.77  219 |  +17.66  435 |  Rhode Island
 235  Anna Minaeva              =  +3.36      174  |   +2.22  208 |   +1.13  518 |  +42.96   26 |  LSU
 236  Natalie Kussow            =  +3.35      260  |   +2.34  187 |   +1.01  597 |  +21.59  324 |  Minnesota
 237  Meghan Andersen           =  +3.35      273  |   +1.73  361 |   +1.62  282 |   +9.67  741 |  Fairfield
 238  Keanna Salave'a           =  +3.34      166  |   +1.12  634 |   +2.22   96 |  +18.77  400 |  Idaho
 239  Ava Watson                =  +3.33      253  |   +1.57  413 |   +1.76  222 |  +21.82  321 |  Ohio St.
 240  Melissa Guillet           =  +3.33      207  |   +2.48  159 |   +0.84  705 |  +21.46  328 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ehis Etute                =  +3.32      312  |   +3.46   56 |   -0.13 1695 |  +18.80  397 |  Oregon
 242  Madison Francis           =  +3.32      263  |   +2.77  113 |   +0.55  974 |  +20.23  352 |  Mississippi St.
 243  Shannon Dowell            =  +3.32      253  |   +1.96  281 |   +1.36  384 |  +21.69  322 |  California
 244  Taissa Queiroz            =  +3.32      175  |   +1.55  423 |   +1.77  218 |  +18.09  417 |  North Carolina
 245  Ruby Whitehorn            =  +3.31      220  |   +1.96  276 |   +1.34  401 |  +26.37  215 |  Arizona St.
 246  Macie Phifer              =  +3.31      206  |   +1.15  612 |   +2.15  110 |  +20.13  357 |  Mississippi St.
 247  Mailien Rolf              =  +3.28      252  |   +1.72  365 |   +1.57  295 |  +16.30  477 |  SMU
 248  Jessica Peterson          =  +3.28      255  |   +1.30  537 |   +1.97  152 |  +14.53  531 |  Auburn
 249  Claire O'Connor           =  +3.27      156  |   +1.89  302 |   +1.39  369 |  +22.03  311 |  Colorado
 250  Keziah Lofton             =  +3.27       99  |   +1.09  652 |   +2.18  102 |  +46.61   13 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Fliss Henderson           =  +3.26      273  |   +1.83  329 |   +1.44  350 |   +7.94  837 |  Columbia
 252  Saniya Burks              =  +3.26      279  |   +1.82  336 |   +1.44  348 |  +24.62  252 |  Texas St.
 253  Sydney Benally            =  +3.25      251  |   +1.69  374 |   +1.56  304 |  +22.06  310 |  BYU
 254  Grace Ezebilo             =  +3.24      304  |   +1.36  508 |   +1.89  172 |  +13.75  557 |  SMU
 255  Olivia Vukosa             =  +3.23      155  |   +0.54 1015 |   +2.69   38 |  +18.05  418 |  UConn
 256  Ky'She Lunan              =  +3.23      263  |   +1.37  500 |   +1.86  186 |  +16.13  483 |  NC State
 257  Fatou Diakite             =  +3.22      273  |   +2.65  136 |   +0.57  952 |  +15.03  517 |  South Fla.
 258  Kennedy Sanders           =  +3.21      219  |   +1.41  474 |   +1.80  202 |  +17.29  446 |  Colorado
 259  Mary Moses Amaniyo        =  +3.21      202  |   +1.22  577 |   +1.99  147 |  +16.11  485 |  UTEP
 260  Anaya Hardy               =  +3.21      230  |   +1.30  534 |   +1.91  168 |  +27.02  185 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Hope Hassmann             =  +3.21      203  |   +2.44  168 |   +0.77  758 |  +15.31  510 |  Idaho
 262  Ambrosia Cole             =  +3.20      328  |   +0.90  752 |   +2.30   82 |  +16.00  489 |  Texas Tech
 263  Nya Smith                 =  +3.20      335  |   +1.75  351 |   +1.45  340 |  +16.18  480 |  Georgia
 264  Nevaeh Thomas             =  +3.19      279  |   +2.04  253 |   +1.14  511 |  +19.06  391 |  Illinois St.
 265  Ayanna-Sarai Darrington   =  +3.18      135  |   +2.09  243 |   +1.09  545 |  +32.21  103 |  Arizona St.
 266  Kennedy Cambridge         =  +3.18      277  |   +0.55 1012 |   +2.63   43 |  +21.17  332 |  Ohio St.
 267  Taylor Barbot             =  +3.17      265  |   +2.35  185 |   +0.83  725 |  +27.45  175 |  Pittsburgh
 268  Julia Scott               =  +3.17      130  |   +2.03  255 |   +1.14  515 |  +28.39  159 |  Clemson
 269  Trinity Jones             =  +3.16      174  |   +1.84  320 |   +1.32  417 |  +25.88  224 |  Maryland
 270  Shania James              =  +3.16      279  |   +1.31  529 |   +1.85  188 |  +14.77  526 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Shay Bollin               =  +3.12      170  |   +2.03  257 |   +1.10  542 |  +23.97  268 |  Wisconsin
 272  Rhyan Mogel               =  +3.12      181  |   +1.25  558 |   +1.86  181 |  +20.22  353 |  Portland
 273  Aniya Trent               =  +3.11      223  |   +1.41  475 |   +1.70  250 |  +23.29  279 |  Virginia Tech
 274  Lola Donez                =  +3.10      196  |   +1.36  504 |   +1.74  230 |  +14.59  529 |  Fresno St.
 275  Katie Fiso                =  +3.09      367  |   +3.82   34 |   -0.73 2283 |  +16.43  473 |  Oregon
 276  Claire Johnson            =  +3.07      236  |   +1.97  275 |   +1.10  539 |  +12.53  612 |  Murray St.
 277  Mara Braun                =  +3.06      270  |   +2.07  247 |   +0.99  606 |  +20.15  356 |  Minnesota
 278  Madison Greene            =  +3.06      201  |   +1.07  658 |   +1.98  149 |  +29.68  133 |  Vanderbilt
 279  Gianna Corbitt            =  +3.04      212  |   +1.41  476 |   +1.63  276 |  +27.07  184 |  Miami (FL)
 280  Aiyana Mitchell           =  +3.02      182  |   +1.64  394 |   +1.38  370 |  +28.64  152 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Olivia Hutcherson         =  +3.01      258  |   +1.32  526 |   +1.70  251 |   +7.33  877 |  Princeton
 282  Emilee Fox                =  +3.00      212  |   +3.32   69 |   -0.32 1910 |   +7.19  892 |  South Dakota St.
 283  Gina Garcia               =  +3.00      331  |   +2.24  203 |   +0.76  765 |  +12.78  601 |  Kansas St.
 284  Anete Adler               =  +3.00      106  |   +1.97  272 |   +1.02  583 |  +27.12  183 |  Colorado
 285  Milan Brown               =  +2.99      319  |   +0.10 1402 |   +2.90   27 |  +15.13  514 |  Georgia
 286  Mackenzie Nelson          =  +2.98      306  |   +0.00 1494 |   +2.98   24 |  +17.13  452 |  Clemson
 287  Olivia Jones              =  +2.98      351  |   +2.11  238 |   +0.88  681 |   +6.62  931 |  Harvard
 288  Addison Bjorn             =  +2.98      128  |   +2.58  144 |   +0.40 1128 |  +36.41   71 |  Texas
 289  Kennedie Shuler           =  +2.98      265  |   +2.06  248 |   +0.91  650 |   +8.64  789 |  Oregon St.
 290  Judit Valero              =  +2.97      273  |   +0.88  771 |   +2.09  122 |  +27.71  169 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Kennedy Fauntleroy        =  +2.97      234  |   +2.56  146 |   +0.41 1118 |  +18.78  398 |  Tennessee
 292  Jayda Brown               =  +2.96      187  |   +0.21 1277 |   +2.75   34 |  +26.24  219 |  Tulane
 293  Maddyn Greenway           =  +2.95      150  |   +1.71  367 |   +1.25  450 |  +38.46   53 |  Kentucky
 294  Arisa Ihara               =  +2.95      276  |   +2.18  216 |   +0.76  763 |  +15.66  498 |  Richmond
 295  Qadence Samuels           =  +2.95      304  |   +2.30  195 |   +0.64  874 |  +11.21  664 |  NC State
 296  Grace McCallop            =  +2.94      198  |   +1.11  642 |   +1.83  193 |  +21.67  323 |  Arkansas
 297  Lay Fantroy               =  +2.94      249  |   +1.13  627 |   +1.80  200 |  +24.55  254 |  Texas St.
 298  Emily McDonald            =  +2.94      155  |   +2.16  224 |   +0.78  750 |  +35.15   79 |  Kentucky
 299  Aneisha Scott             =  +2.93      321  |   +2.30  197 |   +0.64  883 |  +14.09  550 |  Richmond
 300  Mya Babbitt               =  +2.93      212  |   +2.10  241 |   +0.83  716 |  +23.22  282 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jacey Boesel              =  +2.91      145  |   +1.58  412 |   +1.33  408 |  +17.79  430 |  Idaho
 302  Kassie Ingram             =  +2.90      215  |   +1.25  560 |   +1.65  267 |   +9.71  737 |  Marshall
 303  Ny'Ceara Pryor            =  +2.90      271  |   +1.62  398 |   +1.28  432 |  +16.76  461 |  St. John's (NY)
 304  Nikki Kerstein            =  +2.90      156  |   +1.22  578 |   +1.67  258 |  +25.62  233 |  Wisconsin
 305  Tabitha Betson            =  +2.90      169  |   +1.82  331 |   +1.07  558 |  +30.35  123 |  Michigan St.
 306  Katie Collins             =  +2.89      279  |   +2.65  137 |   +0.24 1294 |  +11.17  666 |  Penn
 307  Zennia Thomas             =  +2.89      219  |   +2.33  189 |   +0.56  962 |  +25.63  232 |  Rutgers
 308  Lainie Douglas            =  +2.87      217  |   +1.50  442 |   +1.37  381 |  +11.61  650 |  Missouri St.
 309  Skye Belker               =  +2.86      290  |   +1.31  532 |   +1.55  305 |   +7.79  842 |  Princeton
 310  Lulu Twidale              =  +2.85      292  |   +1.73  355 |   +1.12  528 |  +20.05  364 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Rachel Thatcher           =  +2.84      296  |   +2.33  191 |   +0.52 1016 |  +10.94  671 |  Penn
 312  Ruby Perkins              =  +2.84      287  |   +1.02  679 |   +1.82  197 |  +20.06  363 |  California
 313  Alancia Ramsey            =  +2.84      229  |   +1.66  385 |   +1.17  491 |  +26.56  208 |  Pittsburgh
 314  Bree Robinson             =  +2.83      301  |   +0.87  780 |   +1.97  153 |  +10.25  707 |  James Madison
 315  Sa'Myah Smith             =  +2.83      220  |   +1.94  290 |   +0.89  667 |  +26.81  199 |  Oklahoma
 316  Kaniya Boyd               =  +2.83      254  |   +1.04  670 |   +1.78  212 |  +15.64  500 |  Texas A&M
 317  Hilke Feldrappe           =  +2.83      274  |   +0.42 1112 |   +2.41   71 |   +6.56  933 |  Columbia
 318  Savannah Henderson        =  +2.83      228  |   +2.64  138 |   +0.19 1342 |  +23.48  272 |  Florida St.
 319  Zoey Ward                 =  +2.82      343  |   +2.77  114 |   +0.05 1506 |  +13.19  581 |  DePaul
 320  Esmeralda Enriquez        =  +2.82      283  |   +2.08  246 |   +0.74  796 |  +23.23  280 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Elsa Lemmilä              =  +2.80      217  |   +0.42 1116 |   +2.38   72 |  +22.25  303 |  Ohio St.
 322  Tori Schlagel             =  +2.79      230  |   +1.23  571 |   +1.56  302 |  +11.81  645 |  South Dakota
 323  Jocelyn Faison            =  +2.79      147  |   +1.15  613 |   +1.63  275 |  +23.94  269 |  Iowa
 324  Cali Smallwood            =  +2.78      136  |   +2.03  256 |   +0.75  785 |  +25.58  237 |  Mississippi St.
 325  Bella Flemings            =  +2.78      166  |   +1.80  341 |   +0.97  619 |  +20.48  345 |  Duke
 326  Samantha Voll             =  +2.77      157  |   +1.42  472 |   +1.35  390 |  +12.56  611 |  St. Thomas (MN)
 327  Isimenme Ozzy-Momodu      =  +2.76      153  |   +2.00  265 |   +0.76  770 |  +30.89  117 |  Oklahoma
 328  Emily McElmurry           =  +2.75      171  |   +1.78  345 |   +0.98  616 |  +10.30  706 |  Eastern Wash.
 329  Addison Baxter            =  +2.74      221  |   +0.94  725 |   +1.80  204 |  +16.92  458 |  Miami (OH)
 330  Gracie Merkle             =  +2.73      160  |   +1.38  492 |   +1.35  391 |  +24.54  256 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Madalena Amaro            =  +2.73      263  |   +0.78  840 |   +1.95  155 |  +14.00  553 |  Monmouth
 332  Nevaeh Foster             =  +2.73      248  |   +1.83  328 |   +0.90  661 |  +12.21  624 |  UIC
 333  Saniyah Craig             =  +2.72      230  |   +1.85  318 |   +0.88  680 |  +12.01  637 |  Temple
 334  Taylor Barnes             =  +2.72      289  |   +1.43  464 |   +1.29  427 |  +20.36  349 |  California
 335  Rainey Welson             =  +2.72      155  |   +0.93  734 |   +1.79  208 |  +28.28  162 |  Maryland
 336  Khady Leye                =  +2.72      249  |   +3.47   54 |   -0.76 2310 |  +12.20  625 |  NC State
 337  Kennedy Klick             =  +2.71      121  |   +1.62  400 |   +1.09  544 |  +26.91  192 |  Minnesota
 338  Mafalda Monteiro          =  +2.70      174  |   +0.76  856 |   +1.95  156 |  +13.03  589 |  Bowling Green
 339  Phoenix Stotijn           =  +2.70      236  |   +1.37  502 |   +1.33  411 |  +14.91  520 |  Auburn
 340  Crystal Henderson         =  +2.70      292  |   +1.66  386 |   +1.03  575 |  +22.87  289 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Rylie Theuerkauf          =  +2.70      219  |   +1.36  503 |   +1.33  409 |  +21.53  325 |  Tennessee
 342  Jhai Johnson              =  +2.69      164  |   +1.13  632 |   +1.57  298 |  +30.09  124 |  Vanderbilt
 343  Halle Vice                =  +2.68       97  |   +1.35  513 |   +1.33  414 |  +25.95  223 |  Marquette
 344  Jill Jekot                =  +2.67      200  |   +1.66  384 |   +1.01  596 |   +3.79 1127 |  Saint Joseph's
 345  Fatmata Janneh            =  +2.67      196  |   +2.17  222 |   +0.50 1029 |  +20.20  355 |  Tennessee
 346  Adaline Sheplee           =  +2.67      235  |   +2.04  254 |   +0.63  887 |  +17.93  421 |  Wisconsin
 347  Zania Socka-Nguemen       =  +2.67      216  |   +1.46  455 |   +1.21  467 |  +24.26  264 |  Indiana
 348  Amiya Joyner              =  +2.66      179  |   +2.10  240 |   +0.57  955 |  +30.88  118 |  Louisville
 349  Mia Moore                 =  +2.66      290  |   +1.14  623 |   +1.52  313 |  +15.34  509 |  Clemson
 350  Pania Davis               =  +2.66      100  |   +1.81  339 |   +0.84  703 |  +34.13   86 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Kennedy Simpson           =  +2.66      145  |   +1.54  424 |   +1.12  529 |  +29.57  136 |  Tulane
 352  Mary-Anna Asare           =  +2.64      323  |   +2.13  232 |   +0.52 1014 |   +9.68  739 |  Virginia
 353  Jordan Speiser            =  +2.64      254  |   +1.63  397 |   +1.01  592 |  +25.28  241 |  Oklahoma
 354  Ines Goryanova            =  +2.63      143  |   +1.69  376 |   +0.94  637 |  +35.74   76 |  Baylor
 355  Kylie Torrence            =  +2.63      215  |   +0.68  909 |   +1.95  158 |  +26.32  216 |  Alabama
 356  Aaliyah Roberson          =  +2.62      250  |   +2.55  148 |   +0.07 1475 |  +24.70  249 |  Alabama
 357  Kalysta Martin            =  +2.62      139  |   +1.57  414 |   +1.04  568 |  +13.29  573 |  North Texas
 358  Ja'Mia Harris             =  +2.61      247  |   +0.53 1023 |   +2.08  127 |  +13.08  584 |  Auburn
 359  Mataya Gayle              =  +2.61      272  |   +2.54  149 |   +0.06 1483 |  +10.48  692 |  Penn
 360  Evelina Otto              =  +2.60      146  |   +1.88  305 |   +0.72  806 |  +20.58  342 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Hailey Adams              =  +2.60      294  |   +0.14 1339 |   +2.46   61 |  +17.86  425 |  Rice
 362  Alisa Williams            =  +2.60      154  |   +1.23  572 |   +1.37  382 |  +26.56  209 |  Indiana
 363  Callin Hake               =  +2.60      242  |   +0.66  928 |   +1.94  160 |  +24.62  251 |  Oklahoma St.
 364  Aurora Sørbye             =  +2.60      273  |   +2.23  206 |   +0.36 1163 |  +14.72  528 |  Wake Forest
 365  Jordin Blackmon           =  +2.59      200  |   +1.10  650 |   +1.49  319 |  +22.84  290 |  Rice
 366  Emily Fisher              =  +2.59      123  |   +0.84  796 |   +1.75  227 |  +36.44   70 |  Nebraska
 367  Blessing Adebanjo         =  +2.58      173  |   +0.15 1327 |   +2.43   66 |  +19.87  369 |  Georgia
 368  Dakota Howard             =  +2.58      220  |   +0.42 1115 |   +2.16  106 |  +17.71  433 |  Georgia
 369  Zoe Borter                =  +2.57      213  |   +0.78  832 |   +1.79  205 |  +12.81  597 |  UC Santa Barbara
 370  Johnea Donahue            =  +2.57      275  |   +2.56  147 |   +0.02 1529 |  +10.03  716 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Kyndal Walker             =  +2.57      117  |   +0.87  779 |   +1.70  243 |   +1.73 1280 |  Georgia Tech
 372  Madison Morson            =  +2.57      155  |   +1.14  619 |   +1.43  355 |  +24.88  245 |  Arizona St.
 373  Lauren Olsen              =  +2.56      259  |   +2.15  226 |   +0.41 1113 |  +11.06  670 |  California Baptist
 374  Lili Krasovec             =  +2.56      229  |   +0.64  944 |   +1.92  164 |  +27.49  174 |  Butler
 375  LA Sneed                  =  +2.56      206  |   +2.80  111 |   -0.24 1808 |  +26.99  186 |  Oklahoma St.
 376  Reniya Kelly              =  +2.56      239  |   +1.99  266 |   +0.57  957 |   +9.70  738 |  North Carolina
 377  Jana El Alfy              =  +2.56      106  |   +0.90  754 |   +1.65  268 |  +22.80  291 |  UConn
 378  Jacy Weisbrod             =  +2.55       92  |   +0.78  835 |   +1.77  217 |  +36.06   72 |  Butler
 379  Talexa Weeter             =  +2.54      151  |   +0.49 1059 |   +2.05  133 |  +28.21  163 |  Oklahoma St.
 380  Candy Edokpaigbe          =  +2.54      277  |   +1.18  592 |   +1.36  387 |  +12.32  621 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Ella Uriarte              =  +2.54      198  |   +1.84  321 |   +0.70  829 |  +13.50  564 |  Idaho
 382  Laniah Wills              =  +2.54      154  |   +2.43  169 |   +0.11 1423 |  +28.31  161 |  Butler
 383  Nuria Jurjo               =  +2.54      181  |   +1.18  594 |   +1.36  385 |  +19.68  376 |  Miami (OH)
 384  Delaney Gibb              =  +2.54      268  |   +1.91  294 |   +0.63  889 |  +19.58  381 |  BYU
 385  Alisha Peavy              =  +2.54      200  |   +1.21  584 |   +1.32  415 |  +18.67  405 |  Tulsa
 386  Aga Makurat               =  +2.54      285  |   +1.51  436 |   +1.03  582 |  +19.92  367 |  Florida St.
 387  Shailyn Pinkney           =  +2.53       93  |   +0.83  806 |   +1.70  247 |  +17.89  423 |  Seton Hall
 388  Josephine Fontana         =  +2.53      239  |   +1.73  360 |   +0.80  734 |  +16.32  475 |  Richmond
 389  Sophie Glancey            =  +2.52      276  |   +2.73  121 |   -0.21 1773 |   +9.85  725 |  Santa Clara
 390  Maysen Hill               =  +2.52      215  |   +1.82  335 |   +0.70  834 |  +28.49  156 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Leah Harmon               =  +2.52      187  |   +1.99  269 |   +0.53  991 |  +22.29  301 |  Minnesota
 392  Maya Hernandez            =  +2.52      210  |   +1.45  459 |   +1.07  560 |  +17.38  442 |  LMU (CA)
 393  Zoe Best                  =  +2.51      237  |   +0.94  730 |   +1.57  293 |   +4.92 1035 |  Charlotte
 394  Rhema Collins             =  +2.49      193  |   +1.74  354 |   +0.76  772 |  +16.08  486 |  Texas Tech
 395  Leah Philpotts            =  +2.48      134  |   +0.11 1384 |   +2.38   73 |  +20.00  366 |  Stony Brook
 396  Taya Ellis                =  +2.48      186  |   +0.62  963 |   +1.86  184 |  +26.68  204 |  Butler
 397  Ellie Muller              =  +2.48      164  |   +2.31  193 |   +0.16 1373 |  +18.76  401 |  Missouri
 398  Savannah Catalon          =  +2.47      349  |   +0.43 1107 |   +2.04  134 |   +2.49 1219 |  Seton Hall
 399  Johanna Potter            =  +2.47      142  |   +0.31 1184 |   +2.16  107 |  +17.59  436 |  Stony Brook
 400  Morgan Stewart            =  +2.47      263  |   +2.40  173 |   +0.07 1476 |  +19.76  371 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Mary Carter               =  +2.47      295  |   +1.64  395 |   +0.83  724 |  +12.62  610 |  Wake Forest
 402  Jaylah Lampley            =  +2.46      300  |   +1.49  444 |   +0.97  620 |  +22.10  308 |  Rutgers
 403  Ahrray Young              =  +2.44      166  |   +0.90  757 |   +1.55  307 |  +11.89  644 |  UC Irvine
 404  Taryn Sides               =  +2.43      369  |   +0.35 1162 |   +2.08  126 |  +11.10  668 |  Kansas St.
 405  Natasa Tausova            =  +2.42      148  |   +2.01  263 |   +0.41 1108 |  +18.11  414 |  San Francisco
 406  Stefanie Ingram           =  +2.41      337  |   +1.86  313 |   +0.56  969 |  +12.02  635 |  South Fla.
 407  Breona Hurd               =  +2.41      256  |   +1.82  333 |   +0.59  935 |  +10.21  709 |  Virginia
 408  Aniah Alexis              =  +2.40      279  |   +0.68  910 |   +1.72  237 |  +18.21  412 |  Rice
 409  Bralyah Miller            =  +2.40       86  |   +1.73  362 |   +0.68  842 |  +20.43  346 |  North Texas
 410  Carleigh Wenzel           =  +2.40      196  |   +1.03  675 |   +1.36  383 |  +23.62  271 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Martina Anyango           =  +2.39      194  |   +1.69  372 |   +0.70  830 |  +17.10  454 |  Texas Tech
 412  Leia Edwards              =  +2.38      180  |   +1.85  315 |   +0.53  999 |   +6.35  944 |  Lehigh
 413  Brooke Moore              =  +2.38      134  |   +0.95  719 |   +1.42  356 |  +22.75  293 |  St. John's (NY)
 414  Gigi Bower                =  +2.38      101  |   +1.39  489 |   +0.98  612 |  +13.59  562 |  Ohio
 415  Evalyse Cole              =  +2.38      227  |   +0.61  975 |   +1.77  221 |   +5.70  986 |  Toledo
 416  Lainey Spear              =  +2.38      159  |   +1.47  451 |   +0.91  652 |  +18.97  393 |  Portland
 417  Ja'Quoia Jones-Brown      =  +2.36      156  |   +1.36  507 |   +1.00  602 |  +15.73  493 |  James Madison
 418  Adeang Ring               =  +2.36      158  |   +1.24  568 |   +1.12  522 |  +14.38  540 |  Virginia
 419  Aryss Macktoon            =  +2.35      145  |   +1.00  685 |   +1.35  389 |  +22.19  305 |  Mississippi St.
 420  Olivia Tucker             =  +2.35       93  |   +1.42  471 |   +0.94  644 |  +27.69  171 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Mary Ashley Stevenson     =  +2.35      248  |   +0.63  950 |   +1.72  238 |   +6.12  959 |  Columbia
 422  Kylee Fox                 =  +2.35      249  |   +2.85  103 |   -0.50 2072 |  +10.62  686 |  Santa Clara
 423  Martina Borrellas         =  +2.35      200  |   +1.80  342 |   +0.56  972 |  +11.97  641 |  Rhode Island
 424  Hila Karsh                =  +2.35      141  |   +2.13  231 |   +0.22 1317 |  +15.31  511 |  Xavier
 425  Tiffany Barbosa           =  +2.35       94  |   +1.96  277 |   +0.39 1142 |  +26.45  213 |  Portland
 426  Asha Sra                  =  +2.34      145  |   -0.01 1508 |   +2.35   75 |  +24.82  246 |  Tulane
 427  Julianna LaMendola        =  +2.34      212  |   +1.40  486 |   +0.94  643 |  +16.58  467 |  Miami (OH)
 428  Journey Houston           =  +2.34      177  |   +1.57  416 |   +0.77  757 |  +20.38  348 |  Iowa
 429  Jordan Hunter             =  +2.33      239  |   +1.26  556 |   +1.08  553 |   +7.31  879 |  Memphis
 430  Jamisyn Stinson           =  +2.33      191  |   +1.70  368 |   +0.63  894 |   +7.18  893 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Maia Jones                =  +2.33      249  |   +3.23   75 |   -0.90 2423 |  +10.22  708 |  Santa Clara
 432  Kathy Kersaint            =  +2.32      236  |   +0.82  814 |   +1.50  317 |  +12.27  623 |  Monmouth
 433  Amber Tretter             =  +2.32      172  |   +0.62  966 |   +1.70  249 |  +20.08  359 |  Miami (OH)
 434  Payton Hull               =  +2.31      210  |   +1.32  521 |   +0.99  607 |  +14.86  521 |  Abilene Christian
 435  Kristina Ouimette         =  +2.31      193  |   +1.73  358 |   +0.58  939 |   +6.79  923 |  Green Bay
 436  Alyssa Sand               =  +2.31      183  |   +0.98  696 |   +1.33  413 |   +9.26  757 |  St. Thomas (MN)
 437  Clarence Djuela           =  +2.30       79  |   +0.65  941 |   +1.66  265 |  +28.17  165 |  Georgetown
 438  Mikaia Litza              =  +2.30      359  |   +2.33  190 |   -0.03 1575 |  +12.35  619 |  DePaul
 439  Kamora Pruitt             =  +2.29      177  |   +0.85  791 |   +1.45  345 |  +12.69  607 |  NC State
 440  Albina Syla               =  +2.29      191  |   +1.42  466 |   +0.87  690 |  +23.08  285 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Ariyana Cradle            =  +2.29      179  |   +0.89  758 |   +1.40  365 |  +26.88  195 |  Louisville
 442  Gracie Grzesk             =  +2.29      155  |   +2.72  124 |   -0.44 2014 |  +10.01  717 |  Green Bay
 443  Natassja Kolff            =  +2.28       78  |   +0.72  884 |   +1.56  301 |  +37.44   58 |  Rutgers
 444  Alana Reddy               =  +2.28      179  |   +0.62  968 |   +1.67  263 |   +7.38  874 |  Lehigh
 445  Julia Dalan               =  +2.28      153  |   +0.96  711 |   +1.31  420 |  +19.66  378 |  Portland
 446  GiGi Gamble               =  +2.28      282  |   +1.15  615 |   +1.13  520 |  +11.47  655 |  Monmouth
 447  Tanja Valancic            =  +2.27      208  |   +1.12  637 |   +1.16  502 |   +0.77 1354 |  Washington St.
 448  Kendall Bennett           =  +2.27      330  |   +1.32  525 |   +0.96  629 |   +2.61 1209 |  Binghamton
 449  Divine Dibula             =  +2.27      225  |   +1.87  309 |   +0.40 1120 |  +12.80  599 |  Monmouth
 450  Tateyoina Harris          =  +2.27      172  |   +1.39  490 |   +0.88  676 |   +6.92  911 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Delanie Hill              =  +2.27      246  |   +2.08  245 |   +0.18 1345 |  +10.86  673 |  Rhode Island
 452  Daniela López             =  +2.27      228  |   +0.53 1022 |   +1.74  231 |   +7.15  896 |  ETSU
 453  Brilee Price              =  +2.27      103  |   +0.78  839 |   +1.49  324 |  +21.93  317 |  Austin Peay
 454  Aliyahna Morris           =  +2.26      227  |   +1.59  410 |   +0.68  843 |   +3.67 1142 |  Arizona
 455  Libby Hutton              =  +2.26      207  |   +2.32  192 |   -0.06 1598 |   +9.26  756 |  Boise St.
 456  Jailyn Banks              =  +2.26      231  |   +0.23 1256 |   +2.02  138 |  +14.43  537 |  Georgia
 457  Kaelyn Hamilton           =  +2.25      220  |   +1.93  291 |   +0.32 1204 |  +22.25  302 |  Houston
 458  Olivia Anderson           =  +2.25      116  |   +0.64  949 |   +1.62  284 |  +17.79  429 |  UC Santa Barbara
 459  Jillian Huerter           =  +2.25      217  |   +1.84  323 |   +0.41 1115 |   +7.74  850 |  Fairfield
 460  Alyssa Latham             =  +2.25      177  |   +1.60  404 |   +0.64  876 |  +20.38  347 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Nyla Brooks               =  +2.24      299  |   +2.31  194 |   -0.06 1611 |   +8.97  771 |  North Carolina
 462  Kayla Nelms               =  +2.23      144  |   +2.69  129 |   -0.46 2039 |  +31.11  115 |  Baylor
 463  Milena Lund               =  +2.23      102  |   +1.35  515 |   +0.88  677 |  +19.17  388 |  UMass Lowell
 464  Jadyn Donovan             =  +2.21       91  |   +0.59  983 |   +1.62  281 |  +25.61  235 |  Duke
 465  Kaleo Anderson            =  +2.21      158  |   +0.44 1095 |   +1.77  220 |  +22.46  300 |  Virginia Tech
 466  Laura Vilcinskas          =  +2.21      117  |   +1.68  380 |   +0.53 1002 |  +37.19   63 |  TCU
 467  Brooke Coffey             =  +2.21       92  |   +0.33 1176 |   +1.88  176 |  +39.22   44 |  Alabama
 468  Allie Turner              =  +2.20      325  |   +0.77  845 |   +1.43  351 |   +7.61  856 |  Gonzaga
 469  Tootie Lockett            =  +2.20      204  |   +1.29  545 |   +0.90  656 |  +17.86  424 |  Mississippi St.
 470  Natalia Chavez            =  +2.19      117  |   +1.62  399 |   +0.57  951 |  +18.17  413 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Reychel Douglas           =  +2.19      136  |   +0.70  901 |   +1.49  320 |  +22.60  297 |  Rice
 472  Maggie Mendelson          =  +2.19      183  |   -0.41 1874 |   +2.60   47 |   +8.90  774 |  Pepperdine
 473  Aubrey Beckham            =  +2.19      243  |   +0.09 1409 |   +2.09  121 |  +17.26  448 |  Georgia
 474  Clare Coyle               =  +2.18      246  |   +0.87  775 |   +1.31  421 |   +9.56  746 |  Furman
 475  Addison Deal              =  +2.18      255  |   +2.98   94 |   -0.80 2340 |  +16.61  466 |  Wisconsin
 476  Emilee Skinner            =  +2.18      163  |   +1.04  669 |   +1.13  519 |  +17.28  447 |  Duke
 477  Anya McKenzie             =  +2.17      115  |   +1.42  469 |   +0.75  778 |  +19.19  387 |  New Hampshire
 478  Jasmine Brown-Hagger      =  +2.17      134  |   +2.48  161 |   -0.31 1903 |  +32.50  102 |  Illinois
 479  Raegan McCowan            =  +2.17      316  |   +2.22  211 |   -0.05 1592 |  +19.33  385 |  Houston
 480  Skylar Forbes             =  +2.16      285  |   +1.65  388 |   +0.51 1020 |  +15.04  516 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Averie Lower              =  +2.15      152  |   +1.30  540 |   +0.85  699 |  +25.70  229 |  Arizona St.
 482  Louann Battiston          =  +2.15      302  |   +0.15 1329 |   +2.00  144 |  +16.82  460 |  Rice
 483  Brooklynn Haywood         =  +2.14      241  |   +1.73  357 |   +0.41 1109 |  +15.79  491 |  Oregon
 484  Charnelle Hoof            =  +2.14      206  |   +0.51 1046 |   +1.64  274 |   +2.53 1216 |  Nicholls
 485  Thalia Shepard            =  +2.14      229  |   -0.04 1538 |   +2.18  100 |   +1.96 1260 |  Towson
 486  Sophie Swanson            =  +2.14      266  |   +2.23  205 |   -0.09 1646 |   +2.38 1225 |  Dayton
 487  Riley Weiss               =  +2.14      313  |   +2.09  244 |   +0.05 1503 |   +4.14 1097 |  Columbia
 488  Camdyn Nelson             =  +2.13      304  |   +1.94  289 |   +0.19 1339 |   +5.40 1003 |  Northwestern
 489  Kelsey Joens              =  +2.13      244  |   +0.78  838 |   +1.35  393 |   +2.17 1242 |  Villanova
 490  Emma Troxell              =  +2.13      140  |   +1.22  580 |   +0.91  651 |  +17.11  453 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Taylor Wilson             =  +2.13      237  |   +0.56 1001 |   +1.57  296 |   +7.53  863 |  Army West Point
 492  Kate Clarke               =  +2.12      343  |   +1.41  477 |   +0.71  814 |  +12.81  596 |  DePaul
 493  Saniyah King              =  +2.12      231  |   -0.48 1946 |   +2.60   48 |   +4.71 1050 |  Seton Hall
 494  Latazia Williamson        =  +2.12      205  |   +1.11  639 |   +1.01  598 |  +11.32  660 |  South Dakota
 495  Marya Boiko               =  +2.11       90  |   +0.75  860 |   +1.36  386 |  +31.61  109 |  Maryland
 496  Zawadi Ogot               =  +2.10      155  |   +0.50 1049 |   +1.60  286 |  +12.77  602 |  Fresno St.
 497  Doneelah Washington       =  +2.10      190  |   +1.15  616 |   +0.95  633 |  +19.70  374 |  Ole Miss
 498  Ellie Brueggemann         =  +2.10      153  |   +2.28  199 |   -0.18 1744 |  +26.68  203 |  Oklahoma St.
 499  Adora Nwude               =  +2.10      152  |   +0.53 1026 |   +1.57  292 |  +17.17  450 |  Wake Forest
 500  Olivia Hamlin             =  +2.09      269  |   +1.99  267 |   +0.10 1439 |  +18.43  409 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Safi Kolliegbo            =  +2.09      253  |   +1.33  519 |   +0.76  775 |   +3.62 1146 |  Delaware
 502  Camryn Tade               =  +2.09      271  |   +1.41  481 |   +0.68  839 |   +7.03  907 |  Army West Point
 503  Vittoria Blasigh          =  +2.09      423  |   +1.89  301 |   +0.20 1335 |   +9.06  764 |  UCF
 504  Jaeden Pratt              =  +2.08      198  |   +1.31  528 |   +0.77  754 |  +19.51  382 |  Illinois St.
 505  Amayah Garcia             =  +2.08      164  |   +1.95  288 |   +0.14 1398 |  +25.53  238 |  Washington
 506  Michaela Fairwell         =  +2.08      104  |   +2.11  237 |   -0.03 1572 |  +18.10  416 |  UC San Diego
 507  EJ Bender                 =  +2.07      137  |   +2.02  260 |   +0.05 1504 |   +6.19  956 |  Villanova
 508  Jordan Marshall           =  +2.07      226  |   +0.37 1145 |   +1.70  248 |  +14.20  546 |  Louisiana Tech
 509  Fiona Hastick             =  +2.07      243  |   +1.03  678 |   +1.04  573 |   +7.23  885 |  Army West Point
 510  Khyala Ngodu              =  +2.06      237  |   +0.52 1030 |   +1.54  308 |  +15.69  496 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Niamya Holloway           =  +2.06      178  |   +0.20 1284 |   +1.86  183 |   +5.45  999 |  Creighton
 512  Bri Robinson              =  +2.06      166  |   +1.29  543 |   +0.77  760 |  +15.15  512 |  South Dakota
 513  Sharni Reisinger          =  +2.05      160  |   +0.12 1368 |   +1.93  163 |  +16.62  465 |  Davidson
 514  Lilly Williams            =  +2.05      100  |   +1.41  480 |   +0.64  873 |  +30.60  119 |  Michigan St.
 515  Shayla Smith              =  +2.05      242  |   +0.92  745 |   +1.14  516 |  +10.06  715 |  Temple
 516  Nylah Wilson              =  +2.05      151  |   +0.88  768 |   +1.17  492 |  +19.00  392 |  West Virginia
 517  Abbey Schreacke           =  +2.05      146  |   +1.61  403 |   +0.44 1085 |  +15.65  499 |  Missouri
 518  LaNae' Corbett            =  +2.04      169  |   +0.06 1438 |   +1.99  148 |  +10.12  712 |  Elon
 519  Tiara Thompson            =  +2.04      121  |   -0.19 1671 |   +2.24   95 |  +20.20  354 |  UNCW
 520  Journee Hampton           =  +2.04      211  |   +1.14  625 |   +0.91  655 |   +6.33  946 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Lani Smallwood            =  +2.04       96  |   +0.81  815 |   +1.23  457 |  +27.31  177 |  Mississippi St.
 522  Taliyah Logwood           =  +2.04      151  |   +1.83  327 |   +0.21 1325 |  +13.77  555 |  Temple
 523  Destiny Agubata           =  +2.03      275  |   +2.26  202 |   -0.23 1799 |   +8.13  824 |  Georgetown
 524  Mariam Traore             =  +2.03       98  |   +1.73  359 |   +0.30 1218 |  +26.64  205 |  BYU
 525  Sydney Bass               =  +2.02      175  |   +0.65  931 |   +1.37  378 |   +9.99  718 |  Loyola Maryland
 526  Heidi Williams            =  +2.02      260  |   +1.16  606 |   +0.86  693 |   +8.92  773 |  UMBC
 527  Sitaya Fagan              =  +2.02      120  |   +1.71  366 |   +0.31 1213 |  +30.37  122 |  Southern California
 528  Ally Sweeney              =  +2.01      346  |   +2.21  213 |   -0.19 1751 |  +11.78  648 |  Richmond
 529  Clare Valentine           =  +2.01      221  |   +0.42 1114 |   +1.59  289 |   +6.45  938 |  Idaho St.
 530  Kyiah Prestridge          =  +2.01      214  |   +1.65  390 |   +0.36 1166 |  +16.15  482 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jalynn Bristow            =  +2.00      310  |   +0.11 1379 |   +1.89  171 |  +12.90  593 |  Texas Tech
 532  Tutu Clayton              =  +2.00      264  |   +1.00  684 |   +1.00  603 |  +10.41  696 |  UIC
 533  Paloma Garcia Rosado      =  +2.00      174  |   +0.24 1248 |   +1.75  225 |   +5.92  969 |  Hofstra
 534  Elisabeth Aegisdottir     =  +1.99      140  |   +0.65  932 |   +1.34  404 |   +4.90 1037 |  Liberty
 535  Ann Zachariah             =  +1.99      226  |   +1.42  473 |   +0.57  950 |  +13.07  586 |  VCU
 536  Kyra Anderson             =  +1.99      163  |   +1.20  588 |   +0.78  743 |  +25.26  243 |  Texas St.
 537  GiGi Battle               =  +1.99      120  |   +1.56  418 |   +0.42 1099 |  +26.58  207 |  Indiana
 538  Marley Bell               =  +1.99      129  |   +1.82  334 |   +0.16 1367 |   +9.43  750 |  Bethune-Cookman
 539  Danielle Osho             =  +1.98      233  |   +0.75  866 |   +1.24  451 |  +12.00  639 |  Auburn
 540  Ashley Knox               =  +1.98       88  |   +1.64  393 |   +0.34 1186 |  +21.91  319 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Maya Foz                  =  +1.97      208  |   +0.99  691 |   +0.98  613 |   +7.58  859 |  Grand Canyon
 542  Natalie Wetzel            =  +1.97      156  |   +1.59  406 |   +0.38 1154 |  +26.76  202 |  Miami (FL)
 543  Dasha Biriuk              =  +1.97       79  |   +1.01  682 |   +0.96  631 |  +18.72  402 |  Grand Canyon
 544  Carmen Richardson         =  +1.96      176  |   -1.23 2572 |   +3.20   12 |   +6.69  928 |  ETSU
 545  Edessa Noyan              =  +1.96       93  |   +1.68  381 |   +0.29 1243 |  +37.37   60 |  Nebraska
 546  Jianna Morris             =  +1.96      305  |   +1.89  300 |   +0.07 1472 |  +12.71  606 |  Arkansas
 547  Jami Hill                 =  +1.95      145  |   +1.70  370 |   +0.26 1272 |  +28.50  154 |  Pittsburgh
 548  Mallory Heyer             =  +1.95      289  |   +2.04  252 |   -0.09 1642 |  +16.91  459 |  Oregon
 549  Ashanti Fox               =  +1.95      256  |   +1.39  491 |   +0.56  958 |   +5.07 1024 |  Elon
 550  Landon Forbes             =  +1.95      157  |   +1.46  456 |   +0.50 1036 |  +12.64  609 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Kristen McMillan          =  +1.95      190  |   +0.59  980 |   +1.35  395 |  +13.24  575 |  Indiana St.
 552  Yasmeen Schmidt           =  +1.94      134  |   +1.34  517 |   +0.60  921 |  +12.14  627 |  Grand Canyon
 553  Emilie Bessell            =  +1.94      196  |   +1.15  614 |   +0.79  738 |  +11.55  651 |  Davidson
 554  Ella Weaver               =  +1.93      248  |   +0.67  917 |   +1.26  443 |   +4.55 1064 |  Toledo
 555  Nyadieng Yiech            =  +1.93      273  |   +1.18  598 |   +0.75  780 |   +6.13  958 |  Grand Canyon
 556  Victoria Flores           =  +1.93       77  |   +0.45 1090 |   +1.48  329 |  +22.03  312 |  Rice
 557  Aubrey Shaw               =  +1.93      170  |   +0.15 1331 |   +1.78  215 |   +8.51  799 |  Harvard
 558  Grace Kingery             =  +1.92      328  |   +0.89  760 |   +1.03  576 |   -4.71 1812 |  Ball St.
 559  Olivia Klanac             =  +1.92      210  |   +3.03   89 |   -1.11 2572 |   +4.36 1079 |  Coastal Carolina
 560  Aina Cargol               =  +1.92      288  |   +0.53 1021 |   +1.39  368 |  +11.33  659 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Savi Mi                   =  +1.92      157  |   +1.35  510 |   +0.57  956 |  +14.20  547 |  San Francisco
 562  Rachel Wirts              =  +1.92       81  |   +0.44 1092 |   +1.48  333 |  +13.07  585 |  Villanova
 563  Brianna McDermott         =  +1.92      173  |   +1.40  488 |   +0.52 1011 |   +3.60 1148 |  Holy Cross
 564  Camryn Runner             =  +1.92      239  |   +1.24  564 |   +0.67  850 |  +14.32  542 |  Colorado St.
 565  Riley Makalusky           =  +1.91      135  |   +1.73  356 |   +0.18 1347 |  +18.70  404 |  Tennessee
 566  Grace Mbugua              =  +1.91      109  |   +0.65  935 |   +1.26  442 |  +33.30   97 |  Louisville
 567  Cristina Parrella         =  +1.91      116  |   +0.12 1363 |   +1.79  207 |  +11.49  653 |  Princeton
 568  Kaylah Turner             =  +1.91      236  |   +2.42  170 |   -0.51 2088 |   +9.17  759 |  Temple
 569  Dyani Ananiev             =  +1.90      160  |   +1.14  621 |   +0.76  773 |  +15.12  515 |  Portland
 570  Jaida Civil               =  +1.90      219  |   +0.74  870 |   +1.16  504 |  +17.15  451 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Addy Brown                =  +1.90      180  |   +0.97  709 |   +0.93  645 |  +19.68  377 |  UCLA
 572  Cyanne Coe                =  +1.90      205  |   +0.57  998 |   +1.33  412 |   +8.47  802 |  Fairfield
 573  Karina Bystry             =  +1.90      187  |   +0.78  834 |   +1.11  531 |  +24.11  266 |  Butler
 574  Kendall Puryear           =  +1.88      276  |   +0.74  869 |   +1.14  513 |  +10.14  711 |  South Fla.
 575  Myanna Hatchette          =  +1.87      275  |   +0.69  904 |   +1.18  483 |   +5.48  998 |  Siena
 576  Meadow Roland             =  +1.87      227  |   +1.20  589 |   +0.67  845 |   -0.92 1503 |  UNLV
 577  Jaliya Davis              =  +1.87      266  |   +1.38  493 |   +0.49 1038 |   +8.97  772 |  Kansas
 578  Kinley Asp                =  +1.87      273  |   +1.35  511 |   +0.52 1009 |   +4.13 1098 |  Marquette
 579  Caitlin Kramer            =  +1.87      232  |   +0.92  742 |   +0.95  634 |  +14.84  522 |  Colorado St.
 580  Sophie Burrows            =  +1.87      160  |   +1.99  270 |   -0.11 1670 |  +13.20  579 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jasmine Bascoe            =  +1.87      370  |   +2.14  228 |   -0.27 1850 |   +0.87 1350 |  Villanova
 582  Prasayus Notoa            =  +1.87      204  |   +1.56  420 |   +0.31 1211 |  +19.75  372 |  BYU
 583  Mariah Clayton            =  +1.86      212  |   +1.42  468 |   +0.44 1084 |  +13.36  570 |  Southern Miss.
 584  Madison Naro              =  +1.86      203  |   +0.76  854 |   +1.10  540 |  +10.63  685 |  UC Santa Barbara
 585  Kinley Lewis              =  +1.86      130  |   +0.19 1298 |   +1.67  260 |  +13.14  582 |  James Madison
 586  Lizzy Spaight             =  +1.85       98  |   +0.64  945 |   +1.21  464 |  +29.30  141 |  Texas
 587  Tyreona Sibley            =  +1.85      187  |   +1.25  559 |   +0.60  922 |  +17.05  457 |  Georgia
 588  Alexa Kinas               =  +1.85      247  |   +0.38 1143 |   +1.47  335 |  +16.20  479 |  Tulsa
 589  Natalya Hodge             =  +1.85      204  |   +0.44 1099 |   +1.41  360 |  +13.65  558 |  Missouri
 590  Amaya Stewart             =  +1.84      196  |   +1.70  371 |   +0.15 1387 |  +10.56  688 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Sarah Rambus              =  +1.84      244  |   +1.13  630 |   +0.71  818 |  +14.30  543 |  Syracuse
 592  Queen Ikhiuwu             =  +1.83      140  |   +0.12 1372 |   +1.71  240 |  +14.44  536 |  Rhode Island
 593  Gabby Grantham-Medley     =  +1.82      210  |   +2.05  250 |   -0.23 1797 |   +7.99  836 |  Duquesne
 594  Lily Zeinstra             =  +1.82      280  |   +1.45  457 |   +0.37 1158 |   -0.39 1460 |  FGCU
 595  Leyre Urdiain             =  +1.82       87  |   +0.88  770 |   +0.94  640 |  +25.78  228 |  Georgia Tech
 596  Macie Mays                =  +1.81      226  |   +0.98  702 |   +0.84  708 |   +8.56  795 |  Missouri St.
 597  Riley Grohman             =  +1.81      156  |   +1.15  611 |   +0.66  860 |  +13.10  583 |  Abilene Christian
 598  Rebecca Donnelly          =  +1.81      249  |   +1.99  271 |   -0.18 1740 |   +4.67 1055 |  UC Davis
 599  Ja'naya Meyers            =  +1.80      147  |   +1.40  482 |   +0.40 1126 |  -11.69 2266 |  Morgan St.
 600  Logyn Greer               =  +1.80      209  |   +0.63  954 |   +1.17  490 |  +13.60  561 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Tayla Thomas              =  +1.80      152  |   +1.75  352 |   +0.05 1501 |  +20.57  343 |  Minnesota
 602  Lauren Johnson            =  +1.79      169  |   -0.23 1695 |   +2.02  139 |   +6.10  960 |  Utah Valley
 603  Brooke Zartman            =  +1.79      120  |   -0.39 1851 |   +2.18  101 |  +22.72  294 |  Miami (OH)
 604  Lauryn Swann              =  +1.78      143  |   +0.23 1261 |   +1.56  303 |  +26.86  196 |  Rutgers
 605  Mekhia Chase              =  +1.77      207  |   +1.44  461 |   +0.33 1198 |   +9.85  726 |  Fresno St.
 606  MacKenzie Givens          =  +1.77      202  |   +1.40  483 |   +0.36 1168 |   +6.32  947 |  Marquette
 607  Abigail Wright            =  +1.77      319  |   +1.24  563 |   +0.52 1008 |   +4.68 1054 |  Harvard
 608  Juliann Woodard           =  +1.76      337  |   +0.38 1140 |   +1.37  375 |   +6.90  914 |  High Point
 609  Ja'Kyah Smith             =  +1.75      224  |   +0.68  915 |   +1.08  554 |  +20.56  344 |  Tulane
 610  Lauryn Madsen             =  +1.75      176  |   +0.59  982 |   +1.15  506 |   +7.66  854 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Molly Lavin               =  +1.74      197  |   +0.99  690 |   +0.75  776 |   +5.88  975 |  Drexel
 612  Zachara Perkins           =  +1.74      314  |   +1.65  387 |   +0.09 1456 |  +18.96  394 |  Rutgers
 613  Channah Gannon            =  +1.74      148  |   +0.14 1338 |   +1.60  287 |   -3.29 1687 |  Southern Ind.
 614  Kennedy Austin            =  +1.73      236  |   +1.17  600 |   +0.56  964 |   +9.03  769 |  UMBC
 615  Kendall Hendrix           =  +1.73      185  |   +0.30 1189 |   +1.43  353 |   +2.95 1181 |  Loyola Chicago
 616  Dymonique Maxie           =  +1.73      140  |   +0.77  850 |   +0.96  627 |   +8.08  828 |  UC San Diego
 617  Ksenija Scepanovic        =  +1.73      270  |   +0.55 1010 |   +1.18  489 |   +3.95 1115 |  Seton Hall
 618  Emma Broliron             =  +1.72      121  |   +0.28 1205 |   +1.44  347 |  +23.47  273 |  Michigan St.
 619  Alexis Bordas             =  +1.72      103  |   +0.34 1171 |   +1.38  371 |  +27.13  181 |  West Virginia
 620  Halli Poock               =  +1.72      307  |   +2.68  130 |   -0.96 2456 |   +7.38  875 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Alonya Waldon             =  +1.72      125  |   +2.18  219 |   -0.46 2037 |   +8.33  810 |  North Florida
 622  Raina Tomasicka           =  +1.71      207  |   +0.15 1325 |   +1.56  300 |   +9.75  733 |  New Mexico St.
 623  Addison Harris            =  +1.71      113  |   -0.35 1811 |   +2.06  130 |   -0.74 1488 |  Montana St.
 624  Florence Dallow           =  +1.71      143  |   +0.39 1134 |   +1.32  418 |  +17.85  426 |  Portland
 625  Daejah Richmond           =  +1.70      229  |   +0.51 1041 |   +1.19  478 |   +7.76  847 |  Memphis
 626  Lilly Taulelei            =  +1.70      144  |   +1.06  666 |   +0.64  880 |  +19.70  373 |  Rice
 627  Ashley Singhateh          =  +1.70      271  |   +1.87  308 |   -0.18 1734 |   +7.40  873 |  Indiana St.
 628  Emma Schoen               =  +1.70      126  |   +1.75  346 |   -0.06 1599 |  +17.43  441 |  Richmond
 629  Deborah Davenport         =  +1.70      104  |   +0.03 1465 |   +1.67  262 |  +25.82  227 |  Arizona St.
 630  Olivia Jones              =  +1.69      267  |   +1.21  586 |   +0.48 1047 |  +22.06  309 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Syvannah Dawson           =  +1.69      148  |   +0.76  859 |   +0.93  647 |  +17.69  434 |  St. John's (NY)
 632  Torin Rogers              =  +1.68      186  |   +0.04 1456 |   +1.64  273 |   +7.05  905 |  App State
 633  Inia Jones                =  +1.68      234  |   +1.79  344 |   -0.11 1665 |   +3.07 1166 |  Bradley
 634  Lyriq Mastin              =  +1.67      158  |   +0.19 1300 |   +1.49  326 |   +3.27 1158 |  Tennessee Tech
 635  Zyanna Walker             =  +1.67      233  |   +0.55 1014 |   +1.12  523 |  +13.44  565 |  Colorado
 636  Lala Woods                =  +1.66      171  |   +1.13  631 |   +0.54  986 |   +7.00  908 |  Maine
 637  Maddy Skorupski           =  +1.66      280  |   +1.84  322 |   -0.18 1736 |   +3.69 1140 |  Green Bay
 638  Alicia Newell             =  +1.66      254  |   +1.06  662 |   +0.60  923 |   +3.77 1131 |  George Washington
 639  Caya Smith                =  +1.66      214  |   +1.32  524 |   +0.34 1184 |  +26.11  220 |  Oklahoma
 640  Aniya Hooker              =  +1.66      260  |   +2.12  234 |   -0.46 2040 |   +8.62  791 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Amy Terrian               =  +1.66      193  |   +0.22 1270 |   +1.44  349 |  +20.72  338 |  Michigan St.
 642  Arianna Roberson          =  +1.65      141  |   +0.99  693 |   +0.66  854 |  +16.54  470 |  Duke
 643  Taylor Young              =  +1.65      255  |   +1.69  378 |   -0.04 1581 |   +5.53  997 |  Oregon St.
 644  Peyton Gerdes             =  +1.65      277  |   +0.57  995 |   +1.08  555 |   +7.78  845 |  High Point
 645  Jadyn Atchison            =  +1.64      167  |   +1.50  439 |   +0.15 1388 |   +7.12  899 |  App State
 646  Sylvie Jackson            =  +1.64       78  |   +0.37 1149 |   +1.28  434 |  +19.81  370 |  Davidson
 647  Aleah Snead               =  +1.64      184  |   +1.12  633 |   +0.52 1013 |   +1.01 1339 |  Saint Joseph's
 648  Eve Alexander             =  +1.64      134  |   +0.79  830 |   +0.85  697 |   +5.65  989 |  FGCU
 649  Desrae Kyles              =  +1.64      124  |   +0.67  920 |   +0.97  623 |  +16.44  472 |  Ole Miss
 650  Sa'Mya Wyatt              =  +1.64      210  |   +1.09  651 |   +0.54  982 |  +16.17  481 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Dani Ceseretti            =  +1.64      275  |   +1.88  304 |   -0.24 1813 |   +1.75 1278 |  Villanova
 652  Kaety L'Amoreaux          =  +1.63      305  |   +1.74  353 |   -0.10 1661 |   +5.15 1019 |  Fairfield
 653  Sara Mangan               =  +1.63      185  |   +1.87  307 |   -0.24 1810 |  +12.77  603 |  Portland
 654  Allison Kaminski          =  +1.63       83  |   +1.26  554 |   +0.36 1162 |   -4.70 1809 |  FDU
 655  Dora Toman                =  +1.62      188  |   +0.75  864 |   +0.87  687 |  +15.68  497 |  Tulsa
 656  Ines Noguero              =  +1.62      219  |   +0.98  701 |   +0.65  869 |   +3.05 1168 |  Georgia Tech
 657  Madison O'Connor          =  +1.62       79  |   +0.41 1122 |   +1.21  465 |   +1.10 1332 |  Montana St.
 658  Tyi Skinner               =  +1.62      221  |   +1.12  636 |   +0.50 1033 |  +13.36  571 |  Syracuse
 659  Paris Gilmore             =  +1.62       85  |   +0.90  753 |   +0.71  812 |  +12.74  605 |  Marshall
 660  Olivia Downs              =  +1.61      213  |   +0.55 1008 |   +1.06  561 |   +9.33  753 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Carmen Morales Romero     =  +1.61      144  |   +1.45  460 |   +0.16 1375 |  +14.75  527 |  Southern Ill.
 662  Kimora Fields             =  +1.61      143  |   +1.25  562 |   +0.36 1173 |  +18.21  411 |  Clemson
 663  Marissa Gingrich          =  +1.61      114  |   +0.12 1370 |   +1.49  323 |  +15.55  505 |  NJIT
 664  Saroiya Ajomale           =  +1.60      246  |   +1.23  574 |   +0.37 1156 |   +9.57  745 |  Indiana St.
 665  Emma Risch                =  +1.60      201  |   +1.14  626 |   +0.46 1072 |  +17.97  420 |  Florida St.
 666  Darrionna Howard          =  +1.59      159  |   +1.10  647 |   +0.49 1045 |   -4.66 1806 |  N.C. A&T
 667  Ella Bobe                 =  +1.58      144  |   +1.05  667 |   +0.53  992 |   -3.89 1750 |  Southern Ind.
 668  Dionna Gray               =  +1.58      128  |   -0.64 2100 |   +2.21   97 |   +7.74  849 |  Arizona
 669  La'Nya Foster             =  +1.57      236  |   +2.74  120 |   -1.17 2611 |   +8.49  801 |  Georgia Tech
 670  Ariel Little              =  +1.57      173  |   -0.19 1666 |   +1.76  224 |  +12.10  630 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Bonnie Deas               =  +1.57      162  |   -0.14 1617 |   +1.70  244 |  +20.04  365 |  UCLA
 672  Chloe Spreen              =  +1.57      121  |   +0.62  959 |   +0.94  636 |  +17.07  456 |  Illinois St.
 673  Caliyah DeVillasee        =  +1.57      288  |   +1.27  551 |   +0.29 1233 |   +5.95  967 |  Cincinnati
 674  Alicia Courthiau          =  +1.56      236  |   +1.55  422 |   +0.02 1532 |  +14.83  523 |  Wisconsin
 675  Lucile Jerome             =  +1.56      298  |   +2.12  235 |   -0.56 2125 |   +7.25  883 |  Xavier
 676  Orlagh Gormley            =  +1.55      299  |   +1.52  434 |   +0.04 1515 |   -0.54 1471 |  Providence
 677  Jocelyn Land              =  +1.55      150  |   +1.38  495 |   +0.17 1360 |   +2.16 1245 |  Montana
 678  Kayla King                =  +1.55      172  |   +0.43 1109 |   +1.12  525 |  +17.37  443 |  Houston
 679  Chelby Jordan             =  +1.55      299  |   +1.75  350 |   -0.20 1756 |   -5.22 1853 |  Belmont
 680  Louis Volker              =  +1.55      305  |   +1.86  311 |   -0.32 1909 |  +12.45  615 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Anna Shreeve              =  +1.55      141  |   -0.52 1981 |   +2.07  129 |   +8.46  803 |  Utah Valley
 682  Grace Oliver              =  +1.54      219  |   +1.28  548 |   +0.26 1267 |   +4.80 1046 |  Boston College
 683  Ella Riggs                =  +1.54      122  |   +0.93  736 |   +0.60  918 |   -2.91 1657 |  Oakland
 684  Allison Heathcock         =  +1.53      227  |   +0.31 1183 |   +1.22  458 |   +2.56 1214 |  Creighton
 685  Mya Moore                 =  +1.53      231  |   +1.14  622 |   +0.39 1139 |   +3.02 1172 |  Creighton
 686  Emilija Dakic             =  +1.53      104  |   +0.72  886 |   +0.81  728 |  +20.63  341 |  Iowa St.
 687  Kyla Bryant               =  +1.53      186  |   +0.76  852 |   +0.77  753 |   +3.61 1147 |  Ga. Southern
 688  Erica Gribble             =  +1.53       77  |   +1.48  447 |   +0.05 1497 |  +24.39  259 |  Virginia
 689  Cassidy Geddes            =  +1.53      225  |   -0.45 1909 |   +1.97  151 |   +6.47  937 |  William & Mary
 690  Emmie Streams-Stevens     =  +1.53      155  |   +1.49  443 |   +0.03 1518 |   -1.31 1529 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Whitley Rogers            =  +1.53      193  |   +1.40  485 |   +0.12 1413 |  +13.39  568 |  Arkansas
 692  Samirah Mamoudou          =  +1.52      140  |   +1.69  373 |   -0.17 1730 |   +0.28 1399 |  Jacksonville
 693  Maya Braxton-Young        =  +1.52      206  |   +0.93  737 |   +0.59  929 |   +9.90  722 |  New Hampshire
 694  Dominique Nesland         =  +1.52      176  |   +1.59  408 |   -0.07 1616 |   +0.45 1379 |  Montana
 695  Teigh Yeast               =  +1.52      292  |   +0.07 1425 |   +1.45  343 |   +4.35 1080 |  Robert Morris
 696  Kamie Ellis               =  +1.52      112  |   +1.50  441 |   +0.02 1528 |   +7.42  871 |  Ohio
 697  Hannah Wickstrom          =  +1.52      289  |   +1.70  369 |   -0.18 1742 |   +9.14  760 |  Purdue
 698  Lydia Chatira             =  +1.51      351  |   +1.41  479 |   +0.10 1432 |   +4.32 1082 |  Harvard
 699  Lily Carmody              =  +1.51      289  |   +0.95  717 |   +0.56  968 |   +4.97 1032 |  Northwestern
 700  Rhian Stokes              =  +1.51      118  |   -0.21 1683 |   +1.72  239 |   +3.79 1126 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Brooke Bender             =  +1.51       97  |   +0.63  957 |   +0.88  675 |  +10.82  677 |  Villanova
 702  Brooke Wilson             =  +1.50      211  |   -0.04 1534 |   +1.54  309 |   +6.91  913 |  Army West Point
 703  Tzoana Tampakou           =  +1.50      189  |   +0.23 1258 |   +1.27  437 |  +11.99  640 |  Kansas St.
 704  Anisa Akinola             =  +1.50      157  |   -0.80 2251 |   +2.30   81 |   +2.49 1220 |  Queens (NC)
 705  Heidur Karlsdottir        =  +1.50      131  |   +1.15  610 |   +0.35 1179 |  +17.08  455 |  Colorado St.
 706  Tristen Taylor            =  +1.50      210  |   +0.76  857 |   +0.74  791 |   +9.76  732 |  Temple
 707  Erin Condron              =  +1.50      177  |   +0.12 1359 |   +1.37  376 |   +3.45 1152 |  UC San Diego
 708  Sammie Wagner             =  +1.49      246  |   +1.85  317 |   -0.36 1945 |   +4.89 1038 |  San Diego
 709  Ivana Krajina             =  +1.49      105  |   +0.18 1309 |   +1.32  419 |  +21.11  333 |  LMU (CA)
 710  Gina Davorija             =  +1.49      262  |   +3.43   58 |   -1.94 2904 |  +12.38  617 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Elena Alvarez Castellanos =  +1.48      190  |   +0.27 1223 |   +1.21  463 |   +8.82  778 |  Davidson
 712  Martina Boba              =  +1.48      170  |   +0.37 1144 |   +1.11  537 |  +10.85  675 |  Bryant
 713  Júlia Garcia Roig         =  +1.48      249  |   +0.24 1246 |   +1.24  453 |   +3.68 1141 |  Drexel
 714  Ava Miles                 =  +1.47      105  |   +1.23  575 |   +0.25 1285 |  +32.51  101 |  Nebraska
 715  Jaecy Eggers              =  +1.47      201  |   +1.58  411 |   -0.11 1668 |   +4.38 1078 |  Eastern Wash.
 716  Mary Hollensteiner        =  +1.47      165  |   +0.46 1081 |   +1.01  591 |   +8.68  788 |  Harvard
 717  McKenna Murphy            =  +1.46      231  |   +1.56  419 |   -0.10 1650 |  +12.85  595 |  Colorado St.
 718  Jenessa Cotton            =  +1.46      106  |   +0.20 1292 |   +1.27  440 |  +13.23  577 |  Sacramento St.
 719  Sophia Gregory            =  +1.46      150  |   -0.33 1785 |   +1.79  206 |   +2.26 1235 |  Liberty
 720  Kate Hollifield           =  +1.46      200  |   +0.88  769 |   +0.58  949 |  +10.54  689 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Yu Han Lin                =  +1.46      242  |   +1.03  676 |   +0.43 1094 |   +2.50 1218 |  Marquette
 722  Aniss Tagayi              =  +1.45      230  |   +1.30  542 |   +0.16 1376 |   -3.43 1702 |  Ball St.
 723  Alyssa Jackson            =  +1.45      162  |   +1.04  672 |   +0.41 1114 |   +6.65  929 |  San Diego St.
 724  Ashna Tambe               =  +1.45       77  |   +0.79  824 |   +0.66  857 |  +14.92  519 |  Penn
 725  Rayna Williams            =  +1.45      129  |   -0.55 2010 |   +2.00  143 |   -2.29 1604 |  A&M-Corpus Christi
 726  Harmonie Ware             =  +1.45      140  |   +0.43 1105 |   +1.02  589 |  +16.22  478 |  Georgia
 727  Aniah Smith               =  +1.45      121  |   +1.90  297 |   -0.45 2027 |   +0.95 1344 |  Jacksonville
 728  Brittany Harshaw          =  +1.44      247  |   +0.66  927 |   +0.78  748 |   +9.94  719 |  Kansas
 729  Olivia Johnston           =  +1.44      188  |   +0.39 1132 |   +1.05  565 |   +4.86 1042 |  Lehigh
 730  Erica Finney              =  +1.43      144  |   +1.64  392 |   -0.21 1771 |  +13.40  566 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Jamison Philip            =  +1.43       95  |   +0.15 1323 |   +1.28  430 |   +0.34 1394 |  Montana St.
 732  Lauren Whittaker          =  +1.43      265  |   +0.80  821 |   +0.63  888 |   +6.74  925 |  Gonzaga
 733  Elina Aarnisalo           =  +1.43      151  |   +1.45  458 |   -0.02 1561 |  +15.50  506 |  UCLA
 734  Kailyn Fields             =  +1.42      198  |   +0.92  743 |   +0.51 1025 |   +1.94 1262 |  Radford
 735  Awa Fane                  =  +1.42       94  |   +0.84  795 |   +0.58  941 |  +16.72  463 |  Stony Brook
 736  Joy Egbuna                =  +1.42       91  |   +0.86  782 |   +0.56  967 |  +24.54  255 |  Florida St.
 737  Jailynn Brill             =  +1.42      207  |   +0.46 1083 |   +0.96  625 |   +0.69 1363 |  East Texas A&M
 738  Kate Amelotte             =  +1.42      121  |   -0.26 1716 |   +1.68  257 |   +5.75  983 |  Creighton
 739  Breanna Williams          =  +1.42      131  |   +1.63  396 |   -0.22 1785 |   +7.55  860 |  Arizona
 740  Kayla Cooper              =  +1.42      291  |   +0.94  726 |   +0.48 1055 |   +8.43  805 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Blair Baugus              =  +1.41      312  |   -0.06 1559 |   +1.47  334 |   +3.74 1133 |  Middle Tenn.
 742  Maren Westin              =  +1.41      123  |   +0.84  800 |   +0.58  947 |   +9.29  755 |  Green Bay
 743  Grace Ndubueze            =  +1.41       81  |   -0.14 1621 |   +1.55  306 |  +23.87  270 |  Mississippi St.
 744  Brittani Wells            =  +1.41      254  |   +1.28  549 |   +0.14 1399 |  +12.10  629 |  Louisiana Tech
 745  Ines Garcia Monje         =  +1.41      131  |   +0.47 1074 |   +0.94  638 |   +9.73  735 |  Davidson
 746  Hayleigh Breland          =  +1.41      257  |   +1.36  506 |   +0.05 1500 |  +10.64  684 |  Southern Miss.
 747  Baylee Lowder             =  +1.41      170  |   +0.79  826 |   +0.62  903 |   +3.71 1136 |  Coastal Carolina
 748  Taija Sta. Maria          =  +1.41      209  |   +0.03 1466 |   +1.38  373 |   +4.30 1084 |  Pepperdine
 749  Jasmyn Cooper-Derba       =  +1.41      301  |   +1.75  347 |   -0.34 1934 |   +4.12 1099 |  Northwestern
 750  Shorna Preston            =  +1.40      106  |   -0.63 2089 |   +2.03  137 |  +10.35  701 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Shelby Bowman             =  +1.40      137  |   +1.32  522 |   +0.08 1459 |   +5.88  974 |  Western Ill.
 752  Emmy Stout                =  +1.40      142  |   +0.00 1493 |   +1.40  366 |   +2.12 1248 |  Liberty
 753  Emma Leon                 =  +1.39       79  |   +1.31  533 |   +0.09 1455 |   +8.16  821 |  Liberty
 754  Chrysta Narcisse          =  +1.39      221  |   +0.04 1454 |   +1.35  394 |  +11.12  667 |  Southern Miss.
 755  Eva Ruse                  =  +1.39      259  |   +1.85  316 |   -0.46 2042 |   +4.32 1083 |  San Diego
 756  Ainaya Williams           =  +1.39      174  |   +0.35 1163 |   +1.04  571 |   +7.09  902 |  Memphis
 757  Tierney Madigan           =  +1.39      248  |   +1.96  278 |   -0.58 2140 |   +0.46 1377 |  Milwaukee
 758  Vivien Nejašmić           =  +1.38      181  |   -0.47 1931 |   +1.85  187 |   +1.23 1313 |  La Salle
 759  Kortney Doman             =  +1.38      228  |   +0.53 1020 |   +0.85  701 |   +2.75 1196 |  Southern Utah
 760  Dani Carnegie             =  +1.38      236  |   +1.24  567 |   +0.14 1395 |  +17.36  444 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Nohealani Stores          =  +1.38       80  |   +0.03 1467 |   +1.35  398 |  +16.00  488 |  UC Irvine
 762  Edie Clarke               =  +1.37      213  |   -0.47 1937 |   +1.84  189 |  +13.24  576 |  Clemson
 763  Koko Akridge              =  +1.37      245  |   -0.11 1597 |   +1.48  327 |   +8.57  794 |  Sacramento St.
 764  London Weaver             =  +1.37      134  |   -0.08 1575 |   +1.45  346 |  +10.71  681 |  Chattanooga
 765  Raevin Washington         =  +1.36      215  |   +1.14  620 |   +0.22 1319 |   +8.54  796 |  Duquesne
 766  Lilah Moore               =  +1.35       98  |   +0.59  984 |   +0.76  761 |   +1.22 1315 |  Northern Colo.
 767  Addison Carr              =  +1.35      114  |   +0.70  896 |   +0.65  870 |  +24.22  265 |  Texas St.
 768  Ayanna Franks             =  +1.35      223  |   +0.95  721 |   +0.39 1133 |   -0.54 1470 |  Massachusetts
 769  Molly Rullo               =  +1.34      256  |   +0.73  876 |   +0.61  916 |   +2.65 1202 |  Drexel
 770  Bryn Martin               =  +1.34      131  |   +0.89  759 |   +0.45 1080 |  +22.76  292 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jada Kendrick             =  +1.34      179  |   -0.50 1963 |   +1.84  192 |   +4.64 1060 |  Howard
 772  Caterina Piatti           =  +1.34      253  |   +1.51  437 |   -0.17 1726 |   +9.08  762 |  Virginia
 773  Nasi Simmons              =  +1.34      134  |   +0.22 1264 |   +1.11  530 |   +6.44  939 |  Columbia
 774  Meri Kanerva              =  +1.33      319  |   +0.41 1126 |   +0.93  648 |   +6.89  916 |  Xavier
 775  Krista Lukasevica         =  +1.33      133  |   +0.77  849 |   +0.57  954 |  +11.43  657 |  UTEP
 776  Ana Pinheiro              =  +1.33      165  |   +0.96  715 |   +0.37 1157 |  +11.80  646 |  Idaho
 777  Anna Foley                =  +1.33      152  |   +0.80  819 |   +0.52 1006 |   +3.74 1134 |  Villanova
 778  TaTianna Stovall          =  +1.32      161  |   +1.08  655 |   +0.24 1289 |   +7.94  838 |  Chattanooga
 779  Avery Wagner              =  +1.32      222  |   +0.68  914 |   +0.64  879 |   +2.25 1236 |  Purdue Fort Wayne
 780  Asani Ceaser              =  +1.32      170  |   +1.25  557 |   +0.07 1479 |   +4.48 1069 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Malia Ruud                =  +1.32      151  |   -0.03 1528 |   +1.35  399 |   -0.99 1506 |  Washington St.
 782  Trystan James             =  +1.32      198  |   +1.41  478 |   -0.09 1644 |   -2.53 1629 |  UNLV
 783  Maggie Hutka              =  +1.31      181  |   +0.66  929 |   +0.66  859 |   +3.99 1109 |  Idaho St.
 784  Ava Uhrich                =  +1.31      214  |   +1.30  541 |   +0.01 1535 |   +2.61 1208 |  Southern Utah
 785  Alexia Bujold             =  +1.31      240  |   +0.11 1385 |   +1.20  472 |   +5.55  995 |  UAlbany
 786  Alice Veilleux            =  +1.31      255  |   +1.10  649 |   +0.21 1324 |   -0.61 1477 |  Bradley
 787  Destiny Thomas            =  +1.31      112  |   +2.05  251 |   -0.74 2297 |  +12.90  592 |  Murray St.
 788  Ja'Kahla Craft            =  +1.31      283  |   +0.12 1362 |   +1.19  479 |   +1.92 1263 |  Seton Hall
 789  Amelia Pfeiffer           =  +1.31      116  |   +0.48 1073 |   +0.83  719 |   +7.13  898 |  Tennessee Tech
 790  Destiny Thomas            =  +1.31      199  |   +1.03  674 |   +0.27 1257 |   +5.62  991 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Paulina Hernandez         =  +1.31      162  |   +0.82  809 |   +0.48 1052 |   +5.67  988 |  Youngstown St.
 792  Kayla Jones               =  +1.31      212  |   +0.22 1268 |   +1.09  547 |  +12.97  591 |  LMU (CA)
 793  Kameryn Dorsey            =  +1.30      208  |   +0.17 1311 |   +1.13  521 |   +3.43 1153 |  Binghamton
 794  Gabriella Kelley          =  +1.29      108  |   +0.57  996 |   +0.72  807 |  +12.37  618 |  Penn
 795  Daniah Trammell           =  +1.29      179  |   +0.07 1428 |   +1.22  460 |  +13.89  554 |  Arkansas
 796  Kylie Buckley             =  +1.29      135  |   +0.90  756 |   +0.39 1143 |   +8.19  819 |  St. Bonaventure
 797  Anne Bair                 =  +1.29      205  |   +1.83  324 |   -0.55 2119 |   +3.72 1135 |  George Washington
 798  Kierra Morrow             =  +1.28      175  |   -0.02 1518 |   +1.30  426 |   +4.25 1088 |  Elon
 799  Kennedy Umeh              =  +1.28       94  |   +0.10 1403 |   +1.18  485 |   +3.48 1150 |  Stanford
 800  Emily Robinson            =  +1.28      343  |   +1.00  683 |   +0.27 1255 |  +11.23  663 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Alyssa Koerkenmeier       =  +1.28      251  |   +0.20 1282 |   +1.07  559 |   +6.54  935 |  Saint Louis
 802  Lana McCarthy             =  +1.27      130  |   +0.51 1047 |   +0.77  756 |   +7.78  844 |  Fairfield
 803  Spela Brecelj             =  +1.27      205  |   +1.01  681 |   +0.26 1271 |   +9.81  731 |  California Baptist
 804  Ande'a Cherisier          =  +1.27       83  |   +0.66  925 |   +0.61  914 |  +27.71  170 |  Pittsburgh
 805  Blanca Thomas             =  +1.27      134  |   +0.74  872 |   +0.53  997 |  +11.54  652 |  North Carolina
 806  Kynnedi Davis             =  +1.27      212  |   +0.70  900 |   +0.57  953 |   +8.23  816 |  Southern Ill.
 807  Sienna Wolfe              =  +1.26      126  |   +2.00  264 |   -0.74 2298 |   +1.59 1291 |  Wofford
 808  Eva Hamlil                =  +1.26      161  |   +0.72  889 |   +0.55  979 |   +8.72  785 |  New Mexico St.
 809  Mady Cartwright           =  +1.26      199  |   +0.51 1035 |   +0.75  789 |  +15.56  504 |  Tulsa
 810  Reyleigh Hess             =  +1.26      169  |   +1.10  648 |   +0.16 1377 |  +10.35  702 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Ava Schmidt               =  +1.25      109  |   +0.63  952 |   +0.62  897 |  +16.45  471 |  Santa Clara
 812  Jocelyn Schiller          =  +1.25      206  |   +0.69  907 |   +0.56  966 |   +1.47 1298 |  North Dakota St.
 813  Viki Matulevicius         =  +1.25      133  |   +0.62  962 |   +0.62  895 |   +3.01 1174 |  Towson
 814  Grace McDonough           =  +1.23      207  |   +0.89  762 |   +0.34 1181 |   +8.74  784 |  James Madison
 815  Kobe Johnson              =  +1.23       89  |   +1.11  640 |   +0.12 1419 |  +11.26  662 |  UTEP
 816  Ellie McDermid            =  +1.23      291  |   -0.12 1605 |   +1.35  392 |   -0.15 1440 |  Bradley
 817  Layla Davis               =  +1.22       91  |   +0.91  747 |   +0.31 1208 |   -5.41 1865 |  Northern Ariz.
 818  Katie Vasecka             =  +1.22      219  |   +1.82  332 |   -0.60 2159 |   +0.95 1342 |  South Dakota St.
 819  London Caldwell           =  +1.22      142  |   +1.06  665 |   +0.16 1369 |   +4.33 1081 |  Delaware
 820  Sinai Douglas             =  +1.22      229  |   +1.42  470 |   -0.20 1758 |   -1.63 1552 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Jessica Petrie            =  +1.22      167  |   +0.52 1032 |   +0.70  831 |  +18.00  419 |  Indiana
 822  Elisa Mevius              =  +1.21      266  |   +0.87  781 |   +0.35 1177 |   +2.82 1191 |  Green Bay
 823  McKenzie Mathurin         =  +1.21      299  |   +2.34  186 |   -1.13 2583 |   +8.68  787 |  Missouri
 824  Katie Reed                =  +1.21      137  |   +0.72  881 |   +0.49 1041 |  +13.20  578 |  Murray St.
 825  Rylee Little              =  +1.21      165  |   +0.87  776 |   +0.34 1188 |  +15.93  490 |  Utah
 826  Zoe Brooks                =  +1.21      154  |   +1.07  657 |   +0.13 1401 |   +8.07  831 |  NC State
 827  Diann Jackson             =  +1.20      144  |   +0.83  802 |   +0.37 1160 |   +0.17 1408 |  Buffalo
 828  McKenna Johnson           =  +1.20      187  |   +1.37  499 |   -0.18 1735 |   +3.84 1124 |  Green Bay
 829  Lilli Onnela              =  +1.20      170  |   +0.01 1484 |   +1.19  480 |   +4.42 1073 |  Davidson
 830  Loghan Johnson            =  +1.20      143  |   +0.57  994 |   +0.62  902 |  +14.34  541 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Jordan Ode                =  +1.19      284  |   +1.38  494 |   -0.19 1749 |   +2.38 1226 |  Georgia Tech
 832  Mia Kalich                =  +1.18      186  |   +0.54 1017 |   +0.64  877 |   +5.92  970 |  Youngstown St.
 833  Miyah Verse               =  +1.18      234  |   +0.35 1158 |   +0.84  714 |  +12.05  633 |  Texas A&M
 834  Kimmie Hicks              =  +1.18      114  |   +0.74  875 |   +0.45 1081 |  +15.46  507 |  UNCW
 835  Shelley Duchemin          =  +1.18      167  |   -0.27 1730 |   +1.45  339 |   +2.16 1244 |  Seattle U
 836  Ivona Djikanovic          =  +1.18      204  |   +1.33  520 |   -0.15 1719 |   +5.11 1023 |  St. Bonaventure
 837  Nataliyah Gray            =  +1.18      150  |   +0.21 1275 |   +0.96  624 |  +17.74  432 |  Tulane
 838  Amber Bullard             =  +1.18      192  |   +0.48 1072 |   +0.70  832 |   +6.37  942 |  Cincinnati
 839  Praise Egharevba          =  +1.17      107  |   +0.63  956 |   +0.55  977 |   +8.53  797 |  UTSA
 840  Maggie Warpus             =  +1.17      142  |   -0.00 1501 |   +1.18  488 |   +7.90  839 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Kanija Daniel             =  +1.17      205  |   +0.51 1034 |   +0.66  858 |  +18.77  399 |  Tulane
 842  Vanessa McManus           =  +1.17      189  |   +1.05  668 |   +0.12 1411 |  +10.70  682 |  Monmouth
 843  Tahira Muhammad           =  +1.17      102  |   +0.87  778 |   +0.30 1217 |  +10.49  691 |  Dartmouth
 844  Maria Konstantinidou      =  +1.17       91  |   +0.51 1036 |   +0.65  862 |   +6.87  917 |  San Diego St.
 845  Kimora Hughes             =  +1.16      128  |   -1.30 2619 |   +2.47   59 |   -3.28 1686 |  Troy
 846  Tamya Smith               =  +1.16      170  |   +1.82  338 |   -0.66 2203 |   +4.69 1051 |  Memphis
 847  Josie Agnew               =  +1.16      213  |   -0.10 1591 |   +1.26  441 |   +7.17  894 |  California Baptist
 848  Kyla Abraham              =  +1.16      108  |   +0.20 1283 |   +0.96  632 |  +25.87  225 |  Baylor
 849  Brooke Walker             =  +1.15      105  |   +0.67  922 |   +0.48 1053 |  +16.63  464 |  Colorado
 850  Karisma Flores            =  +1.15      131  |   -0.10 1587 |   +1.25  445 |   +9.83  730 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Brianna Mead              =  +1.15      167  |   +0.51 1039 |   +0.64  878 |   +3.97 1113 |  North Florida
 852  Atlee Vanesko             =  +1.14       98  |   +0.79  825 |   +0.35 1178 |  +26.62  206 |  Ohio St.
 853  Aima Ofunrein             =  +1.13      201  |   +1.57  417 |   -0.43 2011 |   +2.21 1240 |  Brown
 854  Hadley Thul               =  +1.13      200  |   +1.72  364 |   -0.58 2148 |   +0.23 1400 |  South Dakota St.
 855  Nicole Torresani          =  +1.13      289  |   +0.12 1373 |   +1.02  585 |   +8.33  809 |  VCU
 856  Gift Ezekiel              =  +1.13       96  |   +0.57  997 |   +0.56  971 |  +22.68  295 |  Iowa St.
 857  Neleigh Gessert           =  +1.13      180  |   +0.72  882 |   +0.40 1122 |   +1.11 1330 |  Creighton
 858  Kate Novik                =  +1.12      255  |   +0.22 1271 |   +0.90  657 |  +10.44  695 |  South Fla.
 859  Caroline Dotsey           =  +1.12      202  |   +0.65  939 |   +0.47 1058 |   -0.12 1437 |  Massachusetts
 860  Amiyah Reynolds           =  +1.12      128  |   +0.79  829 |   +0.33 1194 |   +2.42 1224 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Rachael Okokoh            =  +1.12      121  |   -0.89 2325 |   +2.00  142 |  +18.95  395 |  Ole Miss
 862  Naomy Zonzon-Huyghe       =  +1.11      174  |   -0.35 1804 |   +1.46  338 |   +8.33  811 |  UC Santa Barbara
 863  Karina Gordon             =  +1.11      170  |   +0.91  746 |   +0.20 1334 |   +1.14 1324 |  FGCU
 864  Angelica Velez            =  +1.11      142  |   +0.95  718 |   +0.16 1378 |  +13.63  559 |  Syracuse
 865  Ashlynn Brooke            =  +1.11      167  |   +0.78  837 |   +0.33 1196 |   +2.48 1222 |  NIU
 866  Kam Herring               =  +1.11       82  |   +0.71  895 |   +0.40 1121 |  +11.90  643 |  Marquette
 867  Aolani Woldai             =  +1.11      181  |   -0.38 1837 |   +1.49  321 |   +9.65  742 |  UTEP
 868  Alyssa Ervin              =  +1.10      263  |   +0.98  699 |   +0.12 1412 |   +7.33  878 |  Furman
 869  Theresa Hagans            =  +1.10      332  |   -0.16 1641 |   +1.26  444 |   +9.49  749 |  SMU
 870  Stephanie Okechukwu       =  +1.10      160  |   -0.25 1712 |   +1.35  400 |  +15.71  494 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Kayla Mount               =  +1.09      134  |   +0.49 1057 |   +0.60  920 |  +10.38  699 |  Western Caro.
 872  Talayah Walker            =  +1.09      292  |   +1.20  590 |   -0.10 1662 |   +2.58 1210 |  Georgia Tech
 873  Marta Guilera             =  +1.09      126  |   -0.07 1571 |   +1.16  499 |   +4.17 1095 |  Winthrop
 874  Kassidy Thompson          =  +1.09      166  |   +0.04 1453 |   +1.05  564 |   +9.55  748 |  New Hampshire
 875  Keira Lindemans           =  +1.09       98  |   +1.23  570 |   -0.15 1711 |   +6.14  957 |  Oregon St.
 876  Sintija Aukštikalnytė     =  +1.09      141  |   +0.97  705 |   +0.12 1420 |  +12.49  613 |  Virginia
 877  Kejia Ran                 =  +1.09      163  |   +0.00 1489 |   +1.08  552 |  +10.86  674 |  Xavier
 878  Kierra Merchant           =  +1.08      150  |   +0.54 1016 |   +0.54  983 |   +5.21 1014 |  UTSA
 879  Brooke Winchester         =  +1.08      124  |   +0.94  724 |   +0.14 1392 |   +5.77  982 |  North Florida
 880  Marie Outlay              =  +1.08      228  |   +0.59  986 |   +0.50 1034 |   -0.26 1451 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Heather Baymon            =  +1.08      182  |   +1.34  516 |   -0.26 1839 |   -2.68 1644 |  Northern Colo.
 882  Anna Liepina              =  +1.08      124  |   +0.97  710 |   +0.12 1418 |  +23.00  287 |  Miami (FL)
 883  Laura Williams            =  +1.08      123  |   +0.36 1152 |   +0.72  805 |  +20.08  361 |  Southern California
 884  Mikayla Werner            =  +1.08      188  |   -0.73 2199 |   +1.82  198 |   +5.28 1008 |  St. Thomas (MN)
 885  Teryn Gardner             =  +1.08      266  |   +2.17  223 |   -1.09 2555 |   +5.72  984 |  Gonzaga
 886  Keslyn Secrist            =  +1.07      261  |   +1.53  428 |   -0.46 2041 |   +6.89  915 |  Murray St.
 887  Hannah Kohn               =  +1.07      312  |   +1.11  643 |   -0.04 1585 |  +10.09  713 |  South Fla.
 888  Camryn Collins            =  +1.07      216  |   +0.64  943 |   +0.42 1097 |   +4.46 1070 |  Northeastern
 889  Kira Reynolds             =  +1.06      134  |   -0.12 1604 |   +1.18  481 |  +14.02  552 |  Colorado
 890  Jordana Codio             =  +1.06      189  |   +0.23 1259 |   +0.83  721 |  +14.46  535 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Jazzy Gipson              =  +1.06       79  |   +1.38  497 |   -0.32 1913 |   +1.91 1265 |  Fla. Atlantic
 892  Jasia Ross                =  +1.05       80  |   -0.23 1696 |   +1.28  428 |  +16.04  487 |  Austin Peay
 893  Kendall Carruthers        =  +1.05      195  |   -0.16 1640 |   +1.21  468 |   +1.58 1292 |  Toledo
 894  Marley Washenitz          =  +1.05      171  |   +1.08  653 |   -0.03 1576 |   -1.51 1543 |  UNLV
 895  Emmy Ersdala              =  +1.04       80  |   +0.34 1167 |   +0.70  826 |   +9.91  720 |  UC Davis
 896  Jess Ross                 =  +1.04      183  |   +0.65  938 |   +0.39 1136 |   -1.64 1553 |  Massachusetts
 897  Hodaya Kabada             =  +1.04      101  |   +0.30 1191 |   +0.74  793 |   +1.78 1275 |  CSUN
 898  Tish Blackwood            =  +1.04      110  |   -0.13 1611 |   +1.17  494 |  +12.76  604 |  Austin Peay
 899  Isi Etute                 =  +1.04      150  |   +0.92  740 |   +0.11 1425 |  +25.65  231 |  Texas
 900  Jyah LoVett               =  +1.04      218  |   +0.23 1260 |   +0.81  731 |   +2.01 1257 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  McKynnlie Dalan           =  +1.03      160  |   +0.28 1215 |   +0.76  769 |   +7.50  866 |  Gonzaga
 902  De'Naya Rippey            =  +1.03      170  |   +1.25  561 |   -0.22 1780 |   +7.77  846 |  Duquesne
 903  Quanirah Montague         =  +1.03      168  |   +0.20 1287 |   +0.83  717 |   +8.26  814 |  Auburn
 904  Alaina Williams           =  +1.03      186  |   +0.80  823 |   +0.24 1299 |   +9.68  740 |  UMBC
 905  Brooke Carlson            =  +1.03      131  |   +0.82  810 |   +0.21 1328 |  +21.40  329 |  Washington
 906  Nile Muguira Orbe         =  +1.03      108  |   +0.22 1263 |   +0.81  732 |   +2.65 1203 |  Western Mich.
 907  Eva Agba                  =  +1.03      228  |   +0.85  788 |   +0.18 1355 |   +6.95  910 |  New Mexico St.
 908  Keira Scott               =  +1.03      179  |   +0.05 1444 |   +0.98  614 |  +14.80  524 |  Syracuse
 909  Adriana Robles            =  +1.03      184  |   +0.93  735 |   +0.10 1445 |   +4.53 1065 |  UTSA
 910  Monet Dance               =  +1.03      175  |   +0.37 1147 |   +0.66  861 |   +6.25  952 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Aniyah Ruddock            =  +1.03      138  |   +0.28 1212 |   +0.75  786 |   +6.80  922 |  Arkansas St.
 912  Leah Brooks               =  +1.02      118  |   -0.10 1586 |   +1.12  527 |  +25.82  226 |  Alabama
 913  CJ Latta                  =  +1.02      148  |   +1.24  566 |   -0.22 1790 |   +6.22  954 |  Boise St.
 914  Maggie Cavanaugh          =  +1.02      262  |   +0.58  991 |   +0.44 1087 |   +6.85  920 |  New Hampshire
 915  Ella Ryan                 =  +1.02      109  |   -0.01 1510 |   +1.03  579 |  +24.11  267 |  Arizona St.
 916  Amanda Muse               =  +1.02       83  |   +0.41 1120 |   +0.60  919 |  +20.66  339 |  UCLA
 917  Laine McGurk              =  +1.02      255  |   -0.00 1497 |   +1.02  587 |   +2.17 1243 |  Drexel
 918  Stella Szabo              =  +1.01      169  |   +1.23  573 |   -0.22 1782 |   -5.31 1858 |  Pacific
 919  Evyn Carrier              =  +1.01      134  |   +1.27  550 |   -0.26 1841 |  +11.08  669 |  UIC
 920  J'Niya Weaver             =  +1.01      125  |   +1.38  496 |   -0.37 1950 |   -0.01 1432 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Aiyanna Perkins           =  +1.01      212  |   -0.17 1648 |   +1.18  486 |   -0.73 1487 |  Massachusetts
 922  Marta Moscarella          =  +1.01      138  |   +0.98  697 |   +0.03 1522 |  +10.67  683 |  Xavier
 923  Layla Hays                =  +1.00       81  |   +0.02 1478 |   +0.99  608 |  +21.84  320 |  Iowa
 924  Gabby Spink               =  +1.00      162  |   -0.41 1866 |   +1.41  362 |   +6.64  930 |  Saint Louis
 925  Cyriah Griffin            =  +1.00      201  |   -0.22 1687 |   +1.22  462 |   +8.88  775 |  VCU
 926  Melicia Nelson            =  +1.00      113  |   +1.23  576 |   -0.23 1800 |   +5.27 1010 |  Southern Utah
 927  Magdalena Winter          =  +1.00      166  |   -0.28 1735 |   +1.28  431 |   +9.56  747 |  UIC
 928  Amaia Jackson             =  +1.00       90  |   +1.16  607 |   -0.16 1722 |  +20.12  358 |  Clemson
 929  Gerda Raulusaityte        =  +1.00      177  |   +0.25 1241 |   +0.75  781 |   +0.13 1414 |  Arizona
 930  Belle Ratliff             =  +1.00      157  |   +0.45 1087 |   +0.54  980 |   +2.32 1232 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Anala Nelson              =  +1.00      221  |   +0.10 1393 |   +0.89  665 |   +4.16 1096 |  ETSU
 932  Mya Pauldo                =  +1.00      193  |   -0.78 2237 |   +1.77  216 |  +18.64  406 |  Rutgers
 933  Regan Williams            =  +0.99      144  |   +0.76  851 |   +0.23 1302 |   +8.14  823 |  Kansas
 934  Ella Johnson              =  +0.99      100  |   -0.50 1960 |   +1.48  328 |   -3.75 1735 |  Montana St.
 935  Aspen Caldwell            =  +0.99      282  |   +0.27 1219 |   +0.71  810 |   +2.84 1190 |  Idaho St.
 936  Evie Bruce                =  +0.99       87  |   +0.28 1209 |   +0.71  820 |  +11.91  642 |  Chattanooga
 937  Summer Bostock            =  +0.98       78  |   -0.32 1777 |   +1.31  424 |   +7.64  855 |  Northeastern
 938  Raven Preston             =  +0.98      187  |   +1.03  677 |   -0.05 1587 |   +3.87 1121 |  App State
 939  Jasleen Green             =  +0.98      197  |   +1.67  382 |   -0.69 2235 |   +0.57 1368 |  Arizona
 940  Trinity Moore             =  +0.97      222  |   +0.08 1417 |   +0.89  669 |   +7.05  906 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Ava Andrews               =  +0.97      224  |   +0.76  853 |   +0.21 1323 |   +0.17 1409 |  Delaware
 942  Terrayah McCoy            =  +0.97      197  |   +1.75  349 |   -0.78 2331 |   -2.09 1585 |  East Texas A&M
 943  Sina Höllerl              =  +0.97      117  |   +0.60  978 |   +0.36 1165 |  +27.94  167 |  Oklahoma
 944  Joanie Quinn              =  +0.97      211  |   +0.30 1192 |   +0.67  852 |   -3.01 1665 |  La Salle
 945  Dally Moreno              =  +0.96      100  |   +0.85  785 |   +0.11 1427 |   +5.23 1013 |  Howard
 946  Tessa Grady               =  +0.96      201  |   +1.50  440 |   -0.54 2109 |   +1.59 1290 |  Coastal Carolina
 947  Khia Miller               =  +0.96      281  |   +1.24  565 |   -0.28 1862 |   +7.42  872 |  Georgetown
 948  Aaliyah Blanchard         =  +0.96      248  |   -0.06 1556 |   +1.02  588 |   +2.63 1206 |  Middle Tenn.
 949  Esther Rodellar           =  +0.96      134  |   +0.08 1416 |   +0.88  683 |   +4.43 1072 |  Sam Houston
 950  Naya Ojukwu               =  +0.96      119  |   +0.68  911 |   +0.28 1253 |  +17.47  440 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Cha Gardner               =  +0.96      116  |   +0.11 1377 |   +0.84  704 |   +2.96 1179 |  SFA
 952  Hilary Behrens            =  +0.96       88  |   +1.47  448 |   -0.52 2091 |   +4.49 1067 |  South Dakota St.
 953  Dee Alexander             =  +0.96      184  |   +1.43  465 |   -0.47 2047 |   +6.48  936 |  Cincinnati
 954  Kyndal Graham             =  +0.95      130  |   +0.48 1070 |   +0.47 1060 |   +7.58  858 |  North Texas
 955  Kylie Ray                 =  +0.95      305  |   +1.16  609 |   -0.20 1765 |   +2.37 1228 |  San Diego
 956  Kyndall Hunter            =  +0.95      272  |   +0.83  808 |   +0.13 1408 |   +8.80  779 |  Purdue
 957  Maliyah Meeks             =  +0.95      117  |   +0.41 1125 |   +0.54  981 |   -3.28 1685 |  Troy
 958  Claudia Acin              =  +0.95       92  |   +1.32  523 |   -0.37 1953 |   +1.75 1277 |  Liberty
 959  Naylee Cortes             =  +0.95      112  |   +0.39 1135 |   +0.56  965 |  +14.28  544 |  UNCW
 960  McKinley Willardson       =  +0.94      162  |   -0.41 1869 |   +1.35  397 |   +8.24  815 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Winner Bartholomew        =  +0.94      173  |   +0.96  713 |   -0.03 1565 |   +8.10  825 |  Georgetown
 962  Taylor Henderson          =  +0.93      261  |   +1.59  409 |   -0.66 2199 |   +7.51  864 |  Purdue
 963  Tiara Bellamy             =  +0.93      197  |   +0.20 1293 |   +0.73  798 |   +8.58  793 |  UMBC
 964  Claire Sheppard           =  +0.92      143  |   +0.46 1082 |   +0.47 1068 |   +1.42 1300 |  South Dakota St.
 965  Ashlinn James             =  +0.92      132  |   +0.86  783 |   +0.07 1471 |  +19.92  368 |  Indiana
 966  Brooke McLeod             =  +0.92      221  |   -0.05 1554 |   +0.97  617 |   +0.05 1420 |  Dayton
 967  Khloe Ford                =  +0.92      233  |   +1.46  453 |   -0.54 2118 |   +7.73  853 |  Missouri
 968  Ericka Huggins            =  +0.92       99  |   +1.51  435 |   -0.59 2154 |   +0.42 1382 |  Northern Colo.
 969  Maddy Potts               =  +0.92      126  |   -0.47 1939 |   +1.39  367 |   -2.65 1640 |  Saint Joseph's
 970  Mackenzie Pettinelli      =  +0.92      172  |   +0.98  695 |   -0.06 1612 |   +5.86  976 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Nadia Moore               =  +0.92      260  |   +1.29  544 |   -0.37 1958 |   +5.84  977 |  Duquesne
 972  Adja Kane                 =  +0.92      270  |   +1.17  604 |   -0.25 1826 |  +10.80  680 |  SMU
 973  Jenna Lawrence            =  +0.91       87  |   +0.84  793 |   +0.07 1470 |  +17.84  427 |  Clemson
 974  Kamari Sims               =  +0.91      179  |   +1.31  527 |   -0.41 1990 |   +3.80 1125 |  George Washington
 975  Zaniyah Williams          =  +0.90       85  |   +0.25 1243 |   +0.65  866 |   +9.06  765 |  Auburn
 976  Whitney Stafford          =  +0.90      226  |   +0.06 1437 |   +0.84  711 |   -2.62 1637 |  Kent St.
 977  Jalayah Ingram            =  +0.89      153  |   +1.17  602 |   -0.28 1860 |  +14.40  538 |  Texas Tech
 978  Amaya Williams            =  +0.89      111  |   +0.31 1186 |   +0.58  938 |  +22.17  307 |  Arizona St.
 979  Ni'Kiah Chesterfield      =  +0.89      165  |   +0.72  887 |   +0.17 1361 |   +7.30  880 |  Marshall
 980  Jade Jones                =  +0.89      237  |   -0.46 1927 |   +1.35  396 |   +5.96  965 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Vanessa Harris            =  +0.89      265  |   +0.44 1097 |   +0.45 1076 |   +3.94 1117 |  Florida
 982  Claire Fraser             =  +0.89      252  |   +1.30  535 |   -0.42 1997 |   +1.77 1276 |  Seattle U
 983  Makena Christian          =  +0.88       92  |   +0.11 1382 |   +0.77  751 |  +20.64  340 |  Minnesota
 984  Michelle Ugwah            =  +0.88      137  |   -0.49 1952 |   +1.37  379 |   +9.84  729 |  Eastern Ky.
 985  Macy Spencer              =  +0.88      314  |   -0.30 1757 |   +1.18  487 |   +7.16  895 |  VCU
 986  Candace Kpetikou          =  +0.87      286  |   +0.41 1119 |   +0.46 1070 |   +8.50  800 |  UCF
 987  Morgan Trigueiro          =  +0.87      116  |   +0.97  708 |   -0.09 1648 |   +4.86 1043 |  Southern Utah
 988  Raiane Dos Santos         =  +0.87      118  |   +0.65  940 |   +0.23 1308 |   +8.45  804 |  Stony Brook
 989  Ava Leroux                =  +0.87      186  |   +0.68  912 |   +0.19 1344 |   +3.65 1145 |  Robert Morris
 990  Sara Caetano              =  +0.87      214  |   +1.07  659 |   -0.20 1764 |   +3.69 1139 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Kayl Petersen             =  +0.86      256  |   +0.94  728 |   -0.07 1620 |   +2.35 1229 |  Marquette
 992  Isabella Wesley           =  +0.86      225  |   +0.78  831 |   +0.08 1460 |   +0.12 1415 |  Brown
 993  Athena Tomlinson          =  +0.86      346  |   +0.14 1336 |   +0.72  804 |   +2.67 1199 |  Boston College
 994  Madison Howard            =  +0.86      158  |   +0.84  798 |   +0.02 1527 |   +8.58  792 |  Syracuse
 995  Jessica Ajayi             =  +0.86      134  |   +0.83  805 |   +0.03 1524 |   +8.01  835 |  San Diego
 996  Kate Wernli               =  +0.86      161  |   +0.94  729 |   -0.08 1629 |   +0.08 1416 |  New Mexico
 997  Alannah Nerocker          =  +0.86      140  |   -1.01 2408 |   +1.86  180 |   -0.46 1464 |  Bethune-Cookman
 998  Mariyah Noel              =  +0.85      126  |   -0.31 1764 |   +1.16  501 |   +3.60 1149 |  Kansas
 999  Laylah Reese              =  +0.85      197  |   -0.25 1713 |   +1.11  536 |   -3.05 1672 |  Central Ark.
1000  Trynce Taylor             =  +0.85      153  |   -0.66 2127 |   +1.52  314 |   +9.84  727 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Grace Sundback            =  +0.85      135  |   +0.10 1401 |   +0.75  777 |   +2.15 1246 |  Siena
1002  Taylee Chirrick           =  +0.85      136  |   -0.57 2033 |   +1.42  357 |   -4.81 1820 |  Montana St.
1003  Justice Tramble           =  +0.84      184  |   +1.42  467 |   -0.58 2142 |   +4.87 1041 |  Northeastern
1004  Hayven Smith              =  +0.84      169  |   +1.28  547 |   -0.44 2020 |   +1.19 1318 |  Western Ky.
1005  Rose Simpson              =  +0.84      163  |   +0.55 1007 |   +0.29 1241 |   +4.17 1093 |  UNC Greensboro
1006  Gabby Casey               =  +0.84      238  |   +0.81  817 |   +0.03 1523 |   -2.41 1618 |  Saint Joseph's
1007  Princess Okafor Nweze     =  +0.84      114  |   +0.28 1210 |   +0.56  963 |   -2.18 1594 |  CSUN
1008  Janessa Kelley            =  +0.84      136  |   -0.01 1503 |   +0.85  702 |   -9.19 2117 |  Alabama A&M
1009  Dorja Zaja                =  +0.84       94  |   +0.44 1098 |   +0.40 1125 |  +17.29  445 |  Wisconsin
1010  Sofia Munoz               =  +0.84      118  |   +1.54  425 |   -0.70 2247 |   +8.77  780 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Miriley Simon             =  +0.84      160  |   +0.85  792 |   -0.01 1552 |   +1.21 1317 |  North Dakota St.
1012  Stella Mavuanga           =  +0.84      144  |   +0.56 1006 |   +0.28 1247 |   +8.36  806 |  Xavier
1013  Jim'Miyah Branton         =  +0.83      135  |   -0.31 1770 |   +1.15  510 |  +10.47  693 |  Austin Peay
1014  Madisyn Jordan            =  +0.83      106  |   -0.04 1540 |   +0.87  686 |  +12.05  634 |  Wake Forest
1015  Jovi Lefotu               =  +0.83      208  |   -0.60 2059 |   +1.43  352 |   -3.47 1711 |  Hawaii
1016  Summer Yancy              =  +0.83      274  |   +0.15 1320 |   +0.67  846 |   +4.05 1102 |  George Mason
1017  Carletta Bennett          =  +0.83      248  |   -0.07 1570 |   +0.90  663 |   +1.13 1326 |  Binghamton
1018  Kendall Perry             =  +0.82      119  |   -0.22 1691 |   +1.04  570 |  +12.13  628 |  Georgetown
1019  Brooklynn Renn            =  +0.82      175  |   +0.74  867 |   +0.08 1461 |   +5.96  964 |  Kansas
1020  Shadasia Brackens         =  +0.82      234  |   +0.79  828 |   +0.03 1516 |   -1.49 1540 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Krystal Arnason           =  +0.81      205  |   -0.15 1627 |   +0.96  628 |   +2.90 1185 |  Idaho St.
1022  Breauna Ware              =  +0.81      249  |   +0.11 1386 |   +0.70  825 |   +8.77  781 |  Wake Forest
1023  Natalie Picton            =  +0.81      249  |   -0.36 1815 |   +1.17  497 |   +7.22  886 |  Sacramento St.
1024  Gabriela Escorial Ferrero =  +0.81      116  |   +0.28 1214 |   +0.53  995 |   +5.57  994 |  Seattle U
1025  Piper Engelby             =  +0.81      239  |   -0.17 1649 |   +0.98  615 |   +4.67 1056 |  NJIT
1026  Heloisa Carrera           =  +0.81      170  |   +0.10 1398 |   +0.71  822 |  +19.63  380 |  Arizona St.
1027  Aubrie Kierscht           =  +0.80      117  |   -0.61 2076 |   +1.42  359 |   +5.24 1011 |  USC Upstate
1028  Olivia Olson              =  +0.80      247  |   +0.47 1075 |   +0.33 1193 |   +2.99 1175 |  Marshall
1029  Jorey Buwalda             =  +0.80      138  |   +0.42 1117 |   +0.38 1150 |   +2.94 1182 |  Green Bay
1030  Amiya Moses               =  +0.80      162  |   +0.09 1411 |   +0.71  821 |   -2.65 1642 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Zara Russell              =  +0.80      149  |   +0.88  766 |   -0.09 1637 |  +15.63  501 |  California
1032  Natalie Fox               =  +0.79      188  |   -0.69 2148 |   +1.48  330 |   +4.85 1044 |  William & Mary
1033  Xamiya Walton             =  +0.79      150  |   +0.62  965 |   +0.17 1358 |   +3.75 1132 |  Northwestern
1034  Teagan Mallegni           =  +0.79      238  |   +0.29 1201 |   +0.50 1027 |  +13.53  563 |  Wisconsin
1035  Angela Williams           =  +0.79      195  |   +0.49 1063 |   +0.30 1224 |   +5.68  987 |  UMBC
1036  Mauriana Hashemian-Orr    =  +0.79       77  |   +0.52 1027 |   +0.27 1262 |  +13.60  560 |  UC Santa Barbara
1037  Amandine Amorich          =  +0.79      184  |   -0.25 1711 |   +1.04  574 |   +4.69 1053 |  Loyola Maryland
1038  Addie Biel                =  +0.79      134  |   +0.81  816 |   -0.02 1564 |   +6.72  926 |  App State
1039  Skylar Jones              =  +0.79      167  |   +1.21  585 |   -0.42 2004 |  +20.08  360 |  Baylor
1040  Haven Ford                =  +0.78      272  |   +1.97  274 |   -1.19 2629 |   +5.59  993 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  S'Mya Nichols             =  +0.78      262  |   +0.49 1056 |   +0.29 1244 |   +4.96 1033 |  Kansas
1042  Cambree Blackham          =  +0.78      191  |   -0.60 2066 |   +1.38  372 |   +0.33 1396 |  Utah Valley
1043  Moriah Murray             =  +0.78      258  |   +0.92  744 |   -0.14 1704 |   +4.06 1101 |  Florida
1044  Aubree Hupp               =  +0.77      187  |   +0.04 1449 |   +0.73  801 |   +0.02 1424 |  Canisius
1045  Nevaeh Lucious            =  +0.77      146  |   -0.39 1847 |   +1.16  500 |   +6.35  943 |  Missouri St.
1046  Kailyn Gilbert            =  +0.77      322  |   +0.08 1421 |   +0.70  835 |  +11.46  656 |  Texas A&M
1047  Jaidyn Gunter             =  +0.77      118  |   -0.11 1595 |   +0.88  679 |   +7.28  881 |  Cincinnati
1048  Lucia France              =  +0.77      130  |   +0.35 1161 |   +0.42 1098 |   +4.28 1086 |  ETSU
1049  Key Roseby                =  +0.77      327  |   +1.53  429 |   -0.77 2319 |   +8.07  829 |  UCF
1050  Ramiah Augurson           =  +0.77      165  |   -0.34 1800 |   +1.11  534 |  +10.40  697 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Alyssa Berry              =  +0.77      144  |   +0.95  722 |   -0.18 1741 |   +1.98 1259 |  Purdue Fort Wayne
1052  Jayden McBride            =  +0.77      122  |   +0.83  804 |   -0.07 1614 |   +7.20  891 |  App State
1053  Marisa Frost              =  +0.77      215  |   +1.59  407 |   -0.82 2363 |   -0.48 1465 |  North Dakota St.
1054  Shannon Blacher           =  +0.76      210  |   -0.02 1515 |   +0.78  742 |   -9.50 2141 |  Southern Ind.
1055  Noa Morro                 =  +0.76      124  |   -0.13 1609 |   +0.89  674 |  +32.14  104 |  LSU
1056  Evelyn McKnight           =  +0.75      178  |   +0.99  688 |   -0.24 1807 |   +4.29 1085 |  Youngstown St.
1057  Imani Lester              =  +0.75      135  |   -0.71 2175 |   +1.46  336 |  +19.06  390 |  Rutgers
1058  Elyn Bowers               =  +0.75      202  |   +1.17  601 |   -0.42 2005 |   +2.57 1212 |  Eastern Wash.
1059  Arianna Jackson           =  +0.75      253  |   +0.26 1229 |   +0.49 1046 |  +14.21  545 |  Iowa St.
1060  Kennedy Henry             =  +0.75      328  |   +1.67  383 |   -0.92 2433 |   -1.47 1538 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Katie Donovan             =  +0.75      240  |   +0.16 1318 |   +0.58  936 |   +2.37 1227 |  Davidson
1062  Ivy Brown                 =  +0.75      177  |   +0.10 1397 |   +0.65  868 |   +7.74  851 |  Fresno St.
1063  Kiera Pemberton           =  +0.75      217  |   +0.57  999 |   +0.18 1353 |   +4.22 1089 |  San Diego
1064  Jamila Ray                =  +0.74       93  |   +0.65  934 |   +0.09 1449 |   +2.08 1252 |  Western Ky.
1065  Grace Slaughter           =  +0.74      333  |   +1.64  391 |   -0.90 2421 |   +7.21  888 |  Missouri
1066  Ashleigh Battle           =  +0.74      200  |   -0.49 1956 |   +1.23  455 |   -7.44 2006 |  Charleston So.
1067  Addisen Mastriano         =  +0.74       89  |   +0.03 1461 |   +0.71  823 |   -2.49 1625 |  Detroit Mercy
1068  Gabby White               =  +0.74      176  |   +0.35 1154 |   +0.39 1144 |   +8.06  832 |  North Carolina
1069  Savanna Creal             =  +0.74      212  |   +0.62  958 |   +0.11 1424 |   +1.92 1264 |  Vermont
1070  Jayci Rath                =  +0.73      128  |   -0.31 1771 |   +1.05  566 |   +6.41  940 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Evelyn Shane              =  +0.73      169  |   +0.37 1146 |   +0.36 1164 |   +5.54  996 |  Saint Louis
1072  Asha Nightingale          =  +0.73      116  |   +0.49 1062 |   +0.24 1295 |   +8.18  820 |  Davidson
1073  Angeliki Ziaka            =  +0.73      268  |   -0.38 1835 |   +1.11  535 |   +1.51 1295 |  UC Davis
1074  Abby Tuttle               =  +0.73      217  |   +0.85  787 |   -0.12 1686 |   -9.27 2124 |  UNI
1075  Gabbie Grooms             =  +0.72      174  |   +0.49 1053 |   +0.23 1306 |   +6.24  953 |  Chattanooga
1076  Rebecca Osei-Owusu        =  +0.72      228  |   +1.00  687 |   -0.27 1852 |  -11.12 2235 |  FDU
1077  Olivia Ostoni             =  +0.72      146  |   +0.23 1257 |   +0.49 1043 |   -0.92 1502 |  La Salle
1078  Greta Ramon               =  +0.72       97  |   +0.11 1383 |   +0.61  910 |   -3.73 1734 |  North Ala.
1079  Stella Lockhart           =  +0.72      112  |   +0.30 1196 |   +0.42 1100 |   +7.55  861 |  Georgetown
1080  Hannah Linthacum          =  +0.72      186  |   +0.69  908 |   +0.03 1520 |   +6.29  950 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Brooke Suttle             =  +0.72      277  |   +0.66  924 |   +0.05 1495 |   +6.20  955 |  Penn
1082  Amourie Porter            =  +0.71      268  |   +0.64  948 |   +0.07 1464 |   +8.03  833 |  South Fla.
1083  Erica Moon                =  +0.71      262  |   +0.34 1168 |   +0.37 1159 |   +3.91 1118 |  Georgia Tech
1084  Jazzy Wilkerson           =  +0.71      170  |   -0.74 2205 |   +1.45  342 |   +2.71 1197 |  Idaho St.
1085  Kaylah Thornton           =  +0.71      181  |   +0.24 1244 |   +0.47 1069 |  -10.29 2181 |  Akron
1086  Georgia Simonsen          =  +0.71      173  |   +0.58  990 |   +0.13 1406 |   -0.88 1497 |  Radford
1087  Oshauna Holland           =  +0.71      227  |   +1.72  363 |   -1.01 2498 |   +8.76  782 |  Wake Forest
1088  Izzie Harms               =  +0.71       80  |   +0.00 1491 |   +0.70  824 |  +10.36  700 |  Boise St.
1089  Kaleigh Thompson          =  +0.71      156  |   +0.89  764 |   -0.18 1738 |  +11.34  658 |  Louisiana Tech
1090  Jelena Savic              =  +0.71      164  |   -0.16 1645 |   +0.87  688 |   +8.21  818 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Rieyan DeSouze            =  +0.71      137  |   +0.07 1424 |   +0.63  884 |  +13.39  567 |  Texas A&M
1092  Isabella Casey            =  +0.71      197  |   +1.47  450 |   -0.76 2317 |   +4.07 1100 |  Bucknell
1093  Rylie Hite                =  +0.71      166  |   +0.88  765 |   -0.18 1739 |   -4.42 1788 |  East Carolina
1094  Tessa Liggio              =  +0.70      237  |   +1.22  581 |   -0.52 2089 |   +3.02 1173 |  Bucknell
1095  Julia Corsentino          =  +0.70      162  |   +1.40  484 |   -0.71 2254 |   -0.49 1468 |  Marist
1096  Knisha Godfrey            =  +0.70      130  |   +0.11 1388 |   +0.59  932 |  +18.10  415 |  Ole Miss
1097  Holland Harris            =  +0.69      130  |   -0.20 1681 |   +0.90  664 |  +12.88  594 |  Clemson
1098  Stella Sakalas            =  +0.69       88  |   +1.31  531 |   -0.62 2165 |  +19.14  389 |  BYU
1099  Emilia Coleman            =  +0.69      175  |   -0.20 1677 |   +0.89  671 |   -2.96 1663 |  La Salle
1100  Brooke Nichelson          =  +0.69      116  |   +0.28 1216 |   +0.41 1110 |   +9.13  761 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Peris Smith               =  +0.69      140  |   +0.04 1457 |   +0.65  867 |   -3.46 1709 |  Campbell
1102  Shakira Gresham           =  +0.69      155  |   -0.36 1818 |   +1.04  569 |   -2.19 1595 |  Longwood
1103  Natalia Martinez          =  +0.68      320  |   -0.01 1509 |   +0.70  836 |   +1.14 1325 |  San Diego St.
1104  Meghan Schultz            =  +0.68      135  |   +0.13 1351 |   +0.55  973 |   +4.03 1105 |  Green Bay
1105  Alexis Cortez             =  +0.68      234  |   +0.43 1106 |   +0.25 1284 |   +2.22 1239 |  Air Force
1106  Ines Bettencourt          =  +0.68      268  |   -0.21 1686 |   +0.89  670 |   +4.51 1066 |  Gonzaga
1107  Nastja Claessens          =  +0.68      366  |   -0.33 1782 |   +1.00  600 |   +8.35  807 |  Kansas St.
1108  Keiara Curtis             =  +0.68      134  |   +0.34 1170 |   +0.33 1192 |   -0.40 1462 |  New Mexico
1109  Reagan Bender             =  +0.67       97  |   -0.12 1603 |   +0.79  735 |  +23.35  278 |  Louisville
1110  Mearah Whitehead          =  +0.67      244  |   +0.76  855 |   -0.09 1634 |   -4.63 1804 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Deniya Prawl              =  +0.67      112  |   -0.66 2120 |   +1.33  406 |  +23.07  286 |  Louisville
1112  Sofia Alonso              =  +0.67      249  |   +2.24  204 |   -1.56 2807 |   +6.91  912 |  California Baptist
1113  Millie Pearson            =  +0.67      116  |   +0.93  733 |   -0.26 1838 |   -7.25 1995 |  Morehead St.
1114  Pien Steenbergen          =  +0.67      145  |   -0.12 1601 |   +0.79  739 |  +10.50  690 |  Texas A&M
1115  Ella Trinkaus             =  +0.67      128  |   +0.32 1181 |   +0.36 1174 |   +4.48 1068 |  St. Bonaventure
1116  Kloe Froebe               =  +0.67      229  |   +0.96  714 |   -0.29 1876 |  +12.01  636 |  Colorado St.
1117  Sanaa Tripp               =  +0.67      112  |   +0.14 1334 |   +0.53  998 |  +15.62  502 |  St. John's (NY)
1118  Luisa Vydrova             =  +0.67      193  |   -0.44 1894 |   +1.11  538 |   +1.33 1305 |  Yale
1119  Salma Khedr               =  +0.67      203  |   -0.45 1907 |   +1.11  532 |   +7.86  840 |  UIC
1120  Haven Joseph              =  +0.67      102  |   -0.33 1788 |   +1.00  604 |  -12.65 2319 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Lia Anderson              =  +0.67      122  |   +0.20 1291 |   +0.47 1065 |   +3.96 1114 |  Ga. Southern
1122  Sophia Mindermann         =  +0.66      195  |   -0.10 1588 |   +0.77  759 |   -5.75 1896 |  Pacific
1123  Destiny Bynum-Johnson     =  +0.66      201  |   +0.35 1155 |   +0.31 1210 |   -2.95 1661 |  Howard
1124  Indiah Hutchinson         =  +0.66       86  |   +0.79  827 |   -0.13 1692 |   +0.52 1371 |  Howard
1125  Chinenye Odenigbo         =  +0.66      152  |   +0.13 1347 |   +0.53 1001 |   -0.18 1445 |  Massachusetts
1126  Lynn Peters               =  +0.66       83  |   +0.65  933 |   +0.00 1539 |   +2.42 1223 |  Liberty
1127  Chauncey Andersen         =  +0.66      143  |   +0.08 1419 |   +0.58  943 |   +9.39  751 |  UC Santa Barbara
1128  Yohana Fami               =  +0.66      109  |   -0.28 1732 |   +0.93  646 |  +16.75  462 |  St. John's (NY)
1129  Lauren Jacobs             =  +0.65      122  |   +0.40 1130 |   +0.25 1276 |  +15.45  508 |  Ole Miss
1130  Camryn O'Neil             =  +0.65      162  |   +0.22 1267 |   +0.43 1090 |   -6.57 1949 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Lorena Awou               =  +0.65       92  |   +0.48 1069 |   +0.17 1364 |  +26.30  217 |  Baylor
1132  JaNyla Bush               =  +0.65      163  |   -0.89 2326 |   +1.54  310 |   +5.18 1017 |  Missouri St.
1133  Tatum Woodson             =  +0.65      173  |   -0.06 1562 |   +0.71  819 |   -6.17 1928 |  Belmont
1134  Kyara Champagne           =  +0.64      108  |   +0.97  707 |   -0.32 1915 |  -10.32 2182 |  Chicago St.
1135  Eanae Dagons              =  +0.64      176  |   -0.15 1633 |   +0.79  736 |   +8.87  776 |  Indiana St.
1136  Liv Collins               =  +0.64       78  |   +0.58  988 |   +0.06 1489 |   -3.04 1670 |  Portland St.
1137  Lara Alonso               =  +0.64      173  |   +0.14 1333 |   +0.50 1032 |   +3.97 1111 |  Oregon St.
1138  Jaleesa Molina            =  +0.64      168  |   +0.01 1488 |   +0.63  885 |   +9.00  770 |  Syracuse
1139  Aimee Michel              =  +0.64      274  |   +0.46 1084 |   +0.18 1350 |   +5.04 1028 |  New Mexico St.
1140  Lucía Martínez López      =  +0.64      137  |   +0.24 1245 |   +0.39 1135 |  +12.05  632 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Cerina Rolle              =  +0.63      254  |   +1.08  656 |   -0.44 2018 |   -2.21 1599 |  FGCU
1142  Karrington Asp            =  +0.63      200  |   +0.34 1164 |   +0.29 1240 |   -0.92 1504 |  North Dakota St.
1143  Filippa Tilliander        =  +0.63       83  |   -1.16 2515 |   +1.79  209 |  +12.79  600 |  Oregon
1144  Autumn McCall             =  +0.63      128  |   -0.01 1504 |   +0.64  882 |   +3.86 1123 |  St. Thomas (MN)
1145  Shay Ijiwoye              =  +0.63      379  |   +0.82  811 |   -0.20 1755 |   -3.27 1684 |  Stanford
1146  Aryelle Stevens           =  +0.62      151  |   +0.91  749 |   -0.29 1870 |   -8.37 2060 |  Georgia St.
1147  Zeryhia Aokuso            =  +0.62      199  |   +0.84  794 |   -0.22 1788 |   +5.78  980 |  Gonzaga
1148  Vivian Iwuchukwu          =  +0.62      241  |   +1.31  530 |   -0.69 2232 |   +2.08 1253 |  Florida
1149  Dakota Nap                =  +0.61      112  |   +0.25 1237 |   +0.37 1161 |   +8.64  790 |  Weber St.
1150  Courtney Smith            =  +0.61      129  |   +0.73  880 |   -0.12 1676 |   -5.97 1914 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Jordin Richardson         =  +0.61      112  |   -0.56 2019 |   +1.17  493 |   -2.15 1592 |  Radford
1152  Caroline Mullins          =  +0.61      143  |   +1.27  552 |   -0.65 2198 |   +1.67 1284 |  Coastal Carolina
1153  Julia Coleman             =  +0.61      229  |   +1.29  546 |   -0.68 2219 |   +8.14  822 |  UIC
1154  Jada Gay                  =  +0.61      150  |   -0.39 1854 |   +1.00  599 |   +9.06  763 |  Southern Miss.
1155  E'Marriha Johnson         =  +0.61      100  |   +0.96  716 |   -0.35 1937 |  +10.80  679 |  Louisiana Tech
1156  Angelina Hodgens          =  +0.61       95  |   -0.14 1620 |   +0.75  783 |   -8.38 2061 |  Sacred Heart
1157  Tyonna Bailey             =  +0.61      304  |   +0.45 1088 |   +0.16 1374 |   +4.21 1091 |  Saint Louis
1158  Reagan Wilson             =  +0.60      133  |   +0.50 1050 |   +0.10 1433 |   +2.03 1255 |  Toledo
1159  Haeli Tart                =  +0.60       81  |   +0.21 1274 |   +0.39 1145 |   +7.54  862 |  Southern Ill.
1160  Avery Sussex              =  +0.60      290  |   +0.71  894 |   -0.11 1667 |   +1.10 1331 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Destinee Hooks            =  +0.60      287  |   +0.07 1423 |   +0.53 1003 |  +10.91  672 |  Texas Tech
1162  Izzy Adams                =  +0.60      190  |   -0.30 1748 |   +0.89  666 |   +7.15  897 |  Bryant
1163  Emani Bennett             =  +0.60      269  |   +1.35  512 |   -0.75 2307 |   -5.32 1860 |  Kansas City
1164  Francie Morris            =  +0.60      177  |   -0.59 2041 |   +1.18  482 |   -7.63 2019 |  Samford
1165  Keiara Gregory            =  +0.60      112  |   -0.61 2071 |   +1.21  471 |   +3.79 1129 |  Bethune-Cookman
1166  Jayla Hearp               =  +0.60      202  |   +0.87  774 |   -0.28 1861 |   -3.77 1739 |  East Carolina
1167  Julia Leach               =  +0.59      176  |   -0.86 2298 |   +1.45  341 |   +1.74 1279 |  Air Force
1168  Isla Juffermans           =  +0.59      168  |   +0.25 1236 |   +0.34 1183 |   -1.83 1568 |  Col. of Charleston
1169  Nia Scott                 =  +0.59      207  |   -0.51 1971 |   +1.10  543 |   +6.98  909 |  Bryant
1170  Jayda McNabb              =  +0.59      275  |   -0.29 1747 |   +0.88  678 |   +2.02 1256 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Grace Galbavy             =  +0.58      193  |   -1.18 2527 |   +1.76  223 |   +9.23  758 |  Wake Forest
1172  Tahys Da Silva            =  +0.58      238  |   -0.37 1830 |   +0.96  630 |  +10.44  694 |  Texas Tech
1173  Bella Pucci               =  +0.58      350  |   -0.18 1659 |   +0.76  768 |   -0.64 1478 |  Binghamton
1174  Maria Sánchez Pitarch     =  +0.58      219  |   -0.01 1506 |   +0.59  933 |   -2.31 1606 |  Canisius
1175  Xai Whitfield             =  +0.58      180  |   -0.41 1868 |   +0.99  611 |   +0.35 1392 |  Middle Tenn.
1176  Fanta Kone                =  +0.57      186  |   -0.46 1921 |   +1.03  580 |   +0.71 1362 |  Sam Houston
1177  Lev Feiman                =  +0.57      199  |   +0.28 1211 |   +0.29 1231 |   +4.67 1057 |  UC San Diego
1178  Tamia Watkins             =  +0.57      217  |   +0.55 1009 |   +0.02 1526 |   +1.49 1297 |  Elon
1179  Antonicia Moultrie        =  +0.57      121  |   +0.04 1455 |   +0.53  994 |   -0.18 1444 |  Ohio
1180  Taylah Murtagh            =  +0.57      200  |   -0.05 1548 |   +0.62  905 |   -2.06 1580 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Laura Silva               =  +0.57      184  |   -0.48 1951 |   +1.05  563 |   +0.04 1421 |  Winthrop
1182  Amit Arieli               =  +0.56      169  |   +0.69  905 |   -0.13 1690 |   -4.94 1831 |  Campbell
1183  Casey Harter              =  +0.56      317  |   +1.46  454 |   -0.90 2419 |   +1.63 1287 |  Northwestern
1184  Celena Grant              =  +0.56      161  |   +0.68  913 |   -0.12 1678 |   -1.88 1571 |  Canisius
1185  Ada Toribio               =  +0.56      305  |   +0.46 1080 |   +0.10 1440 |   +7.84  841 |  VCU
1186  Elli Guiney               =  +0.56      240  |   -0.85 2294 |   +1.41  361 |   +1.53 1294 |  Pepperdine
1187  Soma Okolo                =  +0.56       88  |   +0.03 1468 |   +0.53  996 |  +24.33  261 |  Miami (FL)
1188  Karsen Marshall           =  +0.55      160  |   -0.23 1697 |   +0.79  740 |   +8.28  813 |  Indiana St.
1189  Shakara McCline           =  +0.55      166  |   -0.44 1901 |   +1.00  605 |   +7.74  852 |  Southern Ill.
1190  Eleecia Carter            =  +0.55      145  |   +0.39 1133 |   +0.16 1371 |   +5.18 1016 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Alayna Rocco              =  +0.55      137  |   -0.06 1561 |   +0.61  911 |   +2.98 1177 |  Harvard
1192  Brynn Smith               =  +0.55      102  |   +0.21 1276 |   +0.33 1191 |  +14.17  549 |  Portland
1193  Kya Hurt                  =  +0.55      102  |   +0.96  712 |   -0.42 1998 |  +10.62  687 |  UCF
1194  Maggie Taylor             =  +0.55       86  |   +0.49 1055 |   +0.05 1494 |   -2.81 1651 |  Drake
1195  Aurora Almón              =  +0.54       96  |   -0.29 1738 |   +0.83  723 |   +9.87  723 |  Florida
1196  Caia Rose                 =  +0.54      157  |   +0.24 1249 |   +0.30 1221 |  +14.79  525 |  Wisconsin
1197  Gracyn Lovette            =  +0.54      302  |   +0.56 1002 |   -0.02 1563 |   -0.60 1475 |  Lehigh
1198  Hailee Swain              =  +0.54      395  |   +0.39 1136 |   +0.15 1386 |   -3.61 1727 |  Stanford
1199  Alexis Leyva              =  +0.53      278  |   -0.30 1760 |   +0.84  707 |   -1.42 1536 |  Wichita St.
1200  Mahogany Chandler-Roberts =  +0.53      414  |   +1.30  536 |   -0.77 2324 |   +6.55  934 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jovana Jevtovic           =  +0.53      109  |   +0.32 1179 |   +0.21 1329 |  +15.74  492 |  California
1202  Milana Nenadic            =  +0.53      107  |   +1.16  605 |   -0.64 2181 |   +0.72 1359 |  Seattle U
1203  Mya Kone                  =  +0.53      276  |   -0.78 2236 |   +1.31  423 |   +1.16 1321 |  Middle Tenn.
1204  Angela Carroll            =  +0.53      165  |   +0.30 1193 |   +0.23 1310 |   +2.33 1230 |  Arkansas St.
1205  Keandra Koorits           =  +0.53      141  |   +0.67  921 |   -0.14 1710 |   +3.06 1167 |  Pepperdine
1206  Sophie Hawkinson          =  +0.52      179  |   +0.70  898 |   -0.17 1732 |   -1.33 1531 |  North Dakota St.
1207  Kennedy Harris            =  +0.52      212  |   +0.25 1238 |   +0.28 1252 |  +12.19  626 |  West Virginia
1208  Alyvia McCorkle           =  +0.52      204  |   +0.85  790 |   -0.33 1917 |  +15.14  513 |  Houston
1209  Luna Ueda                 =  +0.52      242  |   +0.02 1469 |   +0.50 1031 |   +7.20  890 |  Eastern Ky.
1210  Amya Moody                =  +0.52       88  |   +0.09 1407 |   +0.43 1093 |   -3.21 1681 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Hanna Medina Kajevic      =  +0.52      106  |   -0.97 2386 |   +1.49  322 |   +6.76  924 |  Cleveland St.
1212  Samara Morrow             =  +0.52      145  |   +1.53  432 |   -1.01 2499 |  +10.82  676 |  Abilene Christian
1213  Komari Booker             =  +0.51       85  |   +0.84  801 |   -0.32 1914 |   +4.60 1062 |  NIU
1214  Drew Jordon               =  +0.51      129  |   -0.66 2117 |   +1.17  495 |   -1.78 1564 |  New Mexico
1215  Bergan Kinnebrew          =  +0.51      200  |   +0.37 1150 |   +0.14 1389 |   -5.76 1898 |  UNLV
1216  Hilary Fuller             =  +0.51      115  |   -0.59 2050 |   +1.10  541 |  +13.03  588 |  Oregon
1217  Elisha Dykstra            =  +0.51      105  |   -0.36 1816 |   +0.86  692 |   -3.81 1742 |  Lindenwood
1218  Aicha Bah                 =  +0.51      135  |   +0.18 1304 |   +0.32 1201 |   -3.83 1745 |  Washington St.
1219  Kaylinn Bethea            =  +0.50      149  |   +1.22  579 |   -0.71 2264 |   -2.68 1645 |  Saint Joseph's
1220  Ella Wigal                =  +0.50      120  |   -1.15 2512 |   +1.66  266 |   -0.35 1457 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Emma Briggs               =  +0.50      217  |   -0.09 1580 |   +0.59  930 |   +7.24  884 |  Furman
1222  Ally Timm                 =  +0.50      299  |   +1.13  629 |   -0.63 2175 |   +9.62  744 |  DePaul
1223  Cora Horvath              =  +0.50      208  |   +0.75  861 |   -0.26 1836 |   -2.31 1607 |  East Texas A&M
1224  Crislyn Rose              =  +0.49      301  |   +0.55 1013 |   -0.05 1594 |   +0.50 1375 |  Arkansas St.
1225  Chelsea Bishop            =  +0.49      148  |   +0.62  967 |   -0.12 1685 |   +1.18 1319 |  UT Arlington
1226  Shamira Morton            =  +0.49      155  |   +1.53  433 |   -1.04 2513 |   -1.11 1513 |  Seton Hall
1227  Isabel Joao               =  +0.49      223  |   -0.38 1841 |   +0.88  684 |   +5.91  971 |  UTEP
1228  Caitlin Frost             =  +0.49      141  |   +0.17 1313 |   +0.32 1202 |   +8.33  812 |  Stony Brook
1229  Holly Ensoll              =  +0.49       76  |   -0.37 1822 |   +0.85  698 |   +4.02 1106 |  UC Davis
1230  Avery Mier                =  +0.48       91  |   -0.54 2001 |   +1.03  581 |   -1.78 1563 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jeriyah Baines            =  +0.48       88  |   +0.50 1052 |   -0.02 1558 |   -4.54 1799 |  East Texas A&M
1232  AVERY.HURST               =  +0.48      203  |   +0.91  751 |   -0.43 2006 |   -8.29 2056 |  Kansas City
1233  Madison Roman             =  +0.48      235  |   +0.07 1429 |   +0.41 1111 |   +2.88 1186 |  UAlbany
1234  Celeste Harper            =  +0.48      155  |   +0.17 1310 |   +0.30 1216 |   -0.22 1446 |  Manhattan
1235  Anna Stromberg            =  +0.48       89  |   +0.06 1439 |   +0.42 1104 |   -0.82 1494 |  NIU
1236  Danae Powell              =  +0.48      182  |   -1.62 2805 |   +2.09  120 |  +10.39  698 |  LMU (CA)
1237  Abigail Casper            =  +0.47      150  |   +0.38 1139 |   +0.09 1451 |   -1.07 1511 |  Holy Cross
1238  Meredith Tippner          =  +0.47      320  |   -0.27 1729 |   +0.74  790 |   +5.15 1018 |  High Point
1239  Jelena Bulajic            =  +0.47      277  |   +0.77  846 |   -0.30 1887 |   +7.35  876 |  Purdue
1240  Claudia Lazaro            =  +0.47      184  |   +0.12 1358 |   +0.34 1182 |   -4.29 1780 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Grace Booth               =  +0.47      210  |   -0.15 1630 |   +0.61  906 |   -0.08 1436 |  USC Upstate
1242  Jing Xuan Zheng           =  +0.46      247  |   -0.16 1644 |   +0.63  892 |   -6.58 1951 |  Tennessee St.
1243  Sienna Dauer              =  +0.46      148  |   -0.44 1900 |   +0.90  659 |  +10.15  710 |  UNCW
1244  Tanyuel Welch             =  +0.46      215  |   +1.18  597 |   -0.72 2269 |   +7.44  870 |  Missouri
1245  Audrey Shindelar          =  +0.46      176  |   +0.75  863 |   -0.29 1879 |   -0.91 1500 |  South Dakota St.
1246  Diamond Watters           =  +0.46      134  |   +0.77  847 |   -0.31 1901 |   -0.66 1480 |  Towson
1247  Maya Anderson             =  +0.46       81  |   -0.70 2164 |   +1.16  503 |  +14.51  533 |  Ole Miss
1248  Lamiracle Lebon           =  +0.45      145  |   -0.13 1606 |   +0.58  942 |   -5.00 1835 |  Pacific
1249  Quinn Vice                =  +0.45      207  |   +0.70  897 |   -0.25 1820 |   -3.95 1757 |  Drake
1250  Taliyah Parker            =  +0.45      115  |   -0.47 1935 |   +0.92  649 |   +1.73 1281 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Kaemyn Bekemeier          =  +0.44      260  |   -0.76 2222 |   +1.20  474 |   +4.05 1103 |  Missouri St.
1252  Chaney Spencer            =  +0.44      155  |   +0.06 1436 |   +0.39 1146 |  +16.12  484 |  Texas A&M
1253  Kaliyah Sain              =  +0.44      241  |   +1.07  661 |   -0.63 2171 |   -5.85 1906 |  Maine
1254  Sophie Nascimento         =  +0.44      212  |   -0.42 1877 |   +0.86  696 |   -4.69 1808 |  Sacred Heart
1255  Makenzie Luehring         =  +0.44      192  |   +0.77  844 |   -0.33 1925 |   -7.06 1985 |  Oakland
1256  Opal Bird                 =  +0.44      249  |   -0.07 1569 |   +0.51 1023 |   +8.08  827 |  Wake Forest
1257  Harissoum Coulibaly       =  +0.44      159  |   +0.95  720 |   -0.52 2090 |  +11.80  647 |  Tennessee
1258  Toni Smith                =  +0.44       79  |   +1.04  673 |   -0.60 2158 |   -2.02 1578 |  American
1259  Paris Santacaterina       =  +0.43      133  |   -0.88 2320 |   +1.31  422 |   -3.36 1695 |  Central Ark.
1260  Miyah Brown               =  +0.43      230  |   +0.54 1019 |   -0.11 1664 |   +7.58  857 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Lydia Ledford             =  +0.43      160  |   -1.37 2670 |   +1.80  201 |   +5.64  990 |  Chattanooga
1262  Justice Zimmerman         =  +0.43       88  |   -0.46 1928 |   +0.89  668 |  +10.30  705 |  Western Caro.
1263  Abbey Vallance            =  +0.43      142  |   -1.52 2749 |   +1.94  159 |   +2.65 1205 |  St. Thomas (MN)
1264  Ava Sawi                  =  +0.42      147  |   -0.03 1520 |   +0.45 1078 |   +7.45  869 |  Furman
1265  Ayala Oren                =  +0.42      261  |   +0.44 1091 |   -0.02 1560 |   +4.92 1036 |  Duquesne
1266  Olivia Leung              =  +0.42      292  |   +0.67  923 |   -0.25 1821 |   -0.86 1495 |  Dayton
1267  Zhen Craft                =  +0.42      117  |   -0.29 1746 |   +0.71  815 |  +19.35  384 |  Tennessee
1268  Claudia Clement Marsan    =  +0.42       82  |   +0.48 1071 |   -0.06 1602 |   +1.39 1302 |  Marist
1269  Anaiah Jenkins            =  +0.42      102  |   -0.57 2027 |   +0.99  610 |   -1.57 1550 |  Radford
1270  Hillary Dawson            =  +0.42      132  |   +0.22 1273 |   +0.20 1333 |   +9.91  721 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Olivia O'Meally           =  +0.42       96  |   -0.48 1948 |   +0.90  662 |   +5.19 1015 |  NJIT
1272  Ashlyn Rean               =  +0.41      172  |   +0.00 1492 |   +0.41 1112 |   +6.26  951 |  Fresno St.
1273  Kyra Bruyndoncx           =  +0.41      210  |   +0.19 1297 |   +0.22 1315 |   +2.66 1201 |  Davidson
1274  Maria Burliga             =  +0.41      208  |   -0.67 2134 |   +1.09  548 |   +8.76  783 |  San Francisco
1275  Sadie Sin                 =  +0.41      197  |   +0.72  885 |   -0.31 1900 |   +3.67 1143 |  UC San Diego
1276  Ari Woodard               =  +0.41      232  |   +1.15  617 |   -0.74 2294 |   -0.28 1453 |  Seton Hall
1277  JaKayla Thompson          =  +0.40      121  |   -0.87 2316 |   +1.28  433 |   -2.11 1587 |  Liberty
1278  Simone Pelish             =  +0.40      150  |   +0.72  883 |   -0.32 1912 |   +1.08 1334 |  Villanova
1279  Allie Ziebell             =  +0.40      114  |   +0.46 1079 |   -0.06 1610 |   +8.34  808 |  UConn
1280  Taryn Campbell            =  +0.40      200  |   +0.67  918 |   -0.27 1854 |   -5.74 1893 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Emilie Brzoňová           =  +0.39       97  |   +0.31 1185 |   +0.08 1457 |   +1.28 1309 |  Virginia
1282  Mahli Abdouch             =  +0.39      211  |   +0.87  777 |   -0.48 2052 |   -1.52 1544 |  South Dakota St.
1283  Emmah McAmis              =  +0.39      227  |   +0.93  738 |   -0.54 2112 |   +1.88 1269 |  ETSU
1284  Caitlin Staley            =  +0.38      103  |   +0.99  694 |   -0.60 2160 |  +25.66  230 |  Alabama
1285  Marisa Chapman            =  +0.38      190  |   -0.70 2160 |   +1.08  550 |   +1.05 1335 |  Yale
1286  Jasmyn Lott               =  +0.38      260  |   +0.18 1302 |   +0.19 1338 |   -5.60 1880 |  UNLV
1287  Mackenzie Wright-Rawls    =  +0.38      186  |   -0.59 2048 |   +0.97  621 |   +4.60 1061 |  NJIT
1288  Anyla Herbert             =  +0.37      226  |   +0.51 1037 |   -0.14 1701 |   -0.98 1505 |  Iona
1289  Lauren Bailey             =  +0.37       77  |   -0.38 1833 |   +0.75  779 |  +12.47  614 |  Furman
1290  Mary Amoateng             =  +0.37      342  |   +0.13 1350 |   +0.25 1288 |   +3.16 1163 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jazmyne Jackson           =  +0.37      241  |   +1.30  538 |   -0.93 2438 |   -0.26 1450 |  Louisiana
1292  Xiao Zhang                =  +0.37      133  |   +0.43 1104 |   -0.06 1606 |  +12.80  598 |  Iowa St.
1293  Akeelah Lafleur           =  +0.36       92  |   -0.35 1806 |   +0.71  816 |   +0.74 1356 |  Towson
1294  ZaRihanna Rudolph         =  +0.36      131  |   +1.08  654 |   -0.72 2271 |   -3.05 1673 |  Jacksonville
1295  Jada Williams             =  +0.36      121  |   +1.18  595 |   -0.82 2359 |   -1.99 1574 |  Milwaukee
1296  Ines Zounia               =  +0.35      122  |   +0.65  937 |   -0.30 1886 |   +3.25 1159 |  Grand Canyon
1297  Anika Hyland              =  +0.35       94  |   -0.05 1546 |   +0.40 1131 |   +0.14 1413 |  SFA
1298  Delaney White             =  +0.35      143  |   -0.56 2016 |   +0.91  654 |   +3.87 1122 |  UC Irvine
1299  Olivia McGhee             =  +0.35      140  |   -0.39 1845 |   +0.74  794 |   +7.22  887 |  Virginia
1300  J'Adore Young             =  +0.35      256  |   +0.85  784 |   -0.51 2081 |   -3.04 1671 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jayla McClinton           =  +0.34      116  |   +0.61  969 |   -0.27 1848 |   -1.66 1554 |  SIUE
1302  Aysia Hinton              =  +0.34      158  |   -0.06 1558 |   +0.40 1129 |  -12.76 2327 |  N.C. Central
1303  Nilah Rivera              =  +0.34       90  |   +0.06 1432 |   +0.28 1251 |   -3.92 1755 |  Hampton
1304  Taliah Lee                =  +0.34      162  |   +0.65  936 |   -0.31 1904 |   -6.96 1977 |  Lipscomb
1305  Hannah Robbins            =  +0.33      156  |   +0.56 1000 |   -0.23 1796 |   +5.14 1020 |  Weber St.
1306  Paige Kohler              =  +0.33      190  |   -0.62 2078 |   +0.95  635 |   +2.08 1251 |  Fairfield
1307  Giana Hoddinott           =  +0.33      151  |   -0.40 1862 |   +0.73  800 |   -1.23 1520 |  Rider
1308  Reganne Reardon           =  +0.33      191  |   +0.46 1085 |   -0.12 1682 |   +2.55 1215 |  Army West Point
1309  Avory DeCoite             =  +0.33       82  |   +0.16 1319 |   +0.18 1354 |   +0.37 1388 |  Montana
1310  Madison Fitzgibbon        =  +0.33      233  |   +0.84  799 |   -0.51 2079 |   -1.40 1534 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Madison Eddings           =  +0.33      117  |   +0.28 1213 |   +0.05 1492 |   -6.74 1968 |  Jackson St.
1312  Erin Sellers              =  +0.33      119  |   +0.14 1341 |   +0.19 1343 |   -0.60 1474 |  Seattle U
1313  NYA.ROBERTSON             =  +0.32       94  |   +0.29 1197 |   +0.03 1521 |   +9.04  767 |  Tennessee
1314  Ruke Ogbevire             =  +0.32       80  |   +0.45 1089 |   -0.13 1688 |   +1.90 1267 |  Sam Houston
1315  E'Zaria Adams             =  +0.32      141  |   +1.17  603 |   -0.85 2388 |   -0.04 1435 |  IU Indy
1316  Aubrey Hishaw             =  +0.32      159  |   +0.13 1348 |   +0.18 1348 |  -12.67 2322 |  Oral Roberts
1317  Tristan Rickenbacker      =  +0.31      143  |   +0.43 1102 |   -0.12 1680 |   -3.38 1697 |  East Carolina
1318  Madison Austin            =  +0.31      110  |   +0.80  820 |   -0.49 2061 |  +12.01  638 |  Illinois St.
1319  Lilyana Fontcha           =  +0.31      136  |   -0.31 1772 |   +0.62  899 |   +5.70  985 |  New Mexico St.
1320  Ilse de Vries             =  +0.31      155  |   +0.18 1308 |   +0.13 1404 |   -1.94 1572 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Caitlyn Martin            =  +0.30       84  |   -0.37 1823 |   +0.67  847 |   +4.41 1074 |  Fordham
1322  Lanaijha Johnson          =  +0.30      130  |   -0.15 1629 |   +0.45 1077 |   +0.83 1352 |  Sam Houston
1323  Laura Hauge               =  +0.30      141  |   -0.00 1498 |   +0.30 1219 |   +2.71 1198 |  St. Thomas (MN)
1324  Grace Nelson              =  +0.30      149  |   -0.06 1557 |   +0.36 1175 |  +11.70  649 |  Illinois St.
1325  Maeva GAUFFRENET          =  +0.29      130  |   +0.31 1182 |   -0.02 1559 |   +0.31 1397 |  Idaho St.
1326  Yanniah Boyd              =  +0.29      309  |   +1.11  641 |   -0.82 2354 |   -1.61 1551 |  Binghamton
1327  Emily Eadie               =  +0.29      151  |   -0.40 1863 |   +0.70  833 |   +0.89 1348 |  Princeton
1328  Olivia Rodrigues          =  +0.29      183  |   -0.46 1919 |   +0.75  782 |   -2.45 1621 |  Providence
1329  Taia McMechan             =  +0.29      136  |   +0.67  919 |   -0.38 1965 |   -0.88 1498 |  Sacred Heart
1330  Emerald Parker            =  +0.29      206  |   -0.03 1531 |   +0.33 1199 |  +12.32  620 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Jahda Denis               =  +0.29      316  |   +1.14  624 |   -0.85 2384 |   +3.40 1154 |  Saint Louis
1332  Julia Wilson              =  +0.29      100  |   +0.91  750 |   -0.62 2164 |   +6.39  941 |  Gonzaga
1333  Kayleigh Heckel           =  +0.29       84  |   -0.34 1794 |   +0.63  886 |   +2.50 1217 |  UConn
1334  Delilah Soltys            =  +0.29      221  |   -0.51 1973 |   +0.80  733 |   +4.72 1049 |  James Madison
1335  Alicia Mitchell           =  +0.28       81  |   +0.51 1040 |   -0.23 1793 |   +1.56 1293 |  Columbia
1336  Zoe Stewart               =  +0.28      321  |   -0.08 1574 |   +0.36 1171 |   -1.20 1519 |  Howard
1337  Khadee Hession            =  +0.28      185  |   +0.34 1172 |   -0.06 1595 |  +14.18  548 |  Tulane
1338  Sharnecce Currie-Jelks    =  +0.28      264  |   +0.98  698 |   -0.70 2244 |   +4.40 1075 |  Murray St.
1339  Macey Fegan               =  +0.28      253  |   +0.70  899 |   -0.42 2002 |  -10.78 2210 |  Akron
1340  Ava Zediker               =  +0.28      263  |   +0.37 1148 |   -0.09 1643 |   -0.38 1459 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Adama Badjie Coly         =  +0.28      105  |   -0.12 1598 |   +0.39 1138 |   -1.25 1524 |  FIU
1342  Mia Nicastro              =  +0.28      205  |   +0.27 1225 |   +0.01 1536 |   +0.29 1398 |  Western Ill.
1343  Caitie Gingras            =  +0.28       93  |   +1.11  638 |   -0.84 2378 |   -1.76 1560 |  Eastern Wash.
1344  Katie Diao                =  +0.27       95  |   +0.52 1033 |   -0.24 1814 |   +0.82 1353 |  Yale
1345  Reese Zemitis             =  +0.27      261  |   +0.69  906 |   -0.42 2001 |   +1.11 1329 |  Bucknell
1346  Nicole Steiner            =  +0.27      138  |   +0.34 1166 |   -0.07 1619 |   +7.49  867 |  UC Santa Barbara
1347  Delainey Miller           =  +0.27      217  |   +0.58  993 |   -0.31 1895 |   +3.88 1120 |  Santa Clara
1348  Ariadna Termis            =  +0.27      250  |   -0.20 1680 |   +0.47 1066 |   +0.46 1378 |  Georgia Tech
1349  Grace O'Sullivan          =  +0.26      236  |   +1.22  583 |   -0.95 2453 |   +1.85 1272 |  Princeton
1350  Kennedy Holman            =  +0.26      105  |   -1.08 2464 |   +1.34  402 |  +12.98  590 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Izzy Sullivan             =  +0.26      104  |   -0.01 1502 |   +0.27 1259 |   -5.68 1887 |  Nevada
1352  Mia James                 =  +0.26      170  |   +0.26 1233 |   +0.00 1541 |   -3.60 1724 |  Col. of Charleston
1353  Johanna Flores            =  +0.26      182  |   -0.13 1607 |   +0.38 1147 |   -3.44 1705 |  Iona
1354  Denza Allen               =  +0.26      159  |   +0.02 1472 |   +0.24 1297 |   -5.89 1910 |  Valparaiso
1355  Kirston Verhulst          =  +0.25      258  |   +0.16 1316 |   +0.09 1450 |   +0.21 1403 |  Middle Tenn.
1356  Alyse Aby                 =  +0.25      139  |   +0.19 1294 |   +0.06 1486 |   +1.05 1336 |  Eastern Wash.
1357  Shay Shippen              =  +0.25      129  |   +0.59  985 |   -0.34 1926 |   -4.31 1781 |  Montana
1358  Erica King                =  +0.25      177  |   +0.19 1299 |   +0.07 1480 |   +2.09 1250 |  Youngstown St.
1359  Sydney White              =  +0.25      164  |   -0.14 1622 |   +0.39 1134 |   +4.88 1040 |  Weber St.
1360  Jordan Jones              =  +0.25      145  |   -0.27 1728 |   +0.52 1010 |   +5.95  966 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Laia Crespin Pastor       =  +0.25      263  |   +0.63  953 |   -0.38 1971 |   +4.88 1039 |  VCU
1362  Jordan Barnes             =  +0.25       86  |   +0.49 1065 |   -0.24 1812 |   -0.30 1454 |  Rider
1363  Tkiyah Nelson             =  +0.24      253  |   +0.49 1060 |   -0.25 1823 |   +6.05  963 |  Southern Ill.
1364  Alexis Hess               =  +0.24      112  |   -0.48 1942 |   +0.72  808 |   +6.85  921 |  Sacramento St.
1365  Kayla Washington          =  +0.24       89  |   +0.92  741 |   -0.68 2227 |   -4.41 1787 |  Longwood
1366  Morgan Hawkins            =  +0.24      148  |   +0.53 1025 |   -0.29 1869 |  -17.13 2534 |  Northern Ariz.
1367  Bailey Flavell            =  +0.24      305  |   +0.18 1307 |   +0.06 1488 |   -5.36 1862 |  Hawaii
1368  Ella Wickstrom            =  +0.24      172  |   +0.13 1349 |   +0.11 1428 |   -2.13 1589 |  Buffalo
1369  Angelina Pelayo           =  +0.24      108  |   -0.23 1704 |   +0.47 1064 |   -4.71 1811 |  Wofford
1370  Stacy Chovino             =  +0.24      221  |   -0.38 1839 |   +0.62  904 |   +4.18 1092 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Nila Giraud               =  +0.24      100  |   -0.34 1797 |   +0.58  948 |   +1.15 1323 |  Siena
1372  Ally Hollifield           =  +0.23      220  |   -0.55 2007 |   +0.78  746 |   +6.60  932 |  Western Caro.
1373  Gia Vukona                =  +0.23       91  |   -0.61 2072 |   +0.84  712 |   -1.26 1525 |  Idaho St.
1374  Jordyn DeVaughn           =  +0.22      274  |   +0.22 1269 |   +0.00 1538 |   +1.36 1304 |  Air Force
1375  Doyinsola Modesayor Lijir =  +0.22      183  |   +1.35  514 |   -1.13 2580 |   +8.23  817 |  DePaul
1376  Kirstine Munk             =  +0.22      176  |   -0.28 1733 |   +0.50 1028 |   -9.74 2155 |  Portland St.
1377  Amirah Anderson           =  +0.22      246  |   +1.43  463 |   -1.21 2644 |  +17.23  449 |  Alabama
1378  CJ Wilson                 =  +0.22      287  |   -0.03 1526 |   +0.25 1283 |   -4.26 1778 |  South Alabama
1379  Pahlyss Hokianga          =  +0.22      129  |   +0.28 1207 |   -0.06 1605 |   +9.04  768 |  Portland
1380  McKayla Hosley            =  +0.22      138  |   +0.04 1451 |   +0.17 1356 |   -3.97 1760 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Idaysia Mercer            =  +0.22      100  |   +0.35 1156 |   -0.13 1697 |   -1.04 1510 |  Longwood
1382  Ava Persichetti           =  +0.22      289  |   +1.16  608 |   -0.94 2444 |   +8.72  786 |  Richmond
1383  SaBreya Monsanto          =  +0.21      136  |   -1.28 2602 |   +1.50  318 |   +0.38 1387 |  ETSU
1384  Shirel Nahum              =  +0.21      172  |   +0.43 1103 |   -0.22 1786 |   +3.88 1119 |  UC Irvine
1385  Imani Daniel              =  +0.21      238  |   -0.50 1965 |   +0.71  813 |   -0.33 1456 |  Louisiana
1386  Tierney Kelsey            =  +0.21      209  |   +1.00  686 |   -0.79 2333 |   +2.87 1187 |  Memphis
1387  Averi Aaron               =  +0.21      205  |   +0.07 1426 |   +0.14 1394 |   +7.20  889 |  Purdue
1388  Shariah Gailes            =  +0.21      182  |   +1.36  505 |   -1.15 2600 |   -3.07 1674 |  Canisius
1389  Madison Carlton           =  +0.21      149  |   +0.45 1086 |   -0.25 1819 |  +14.55  530 |  Houston
1390  Marta Forsline            =  +0.21      249  |   +0.33 1173 |   -0.13 1689 |   +0.20 1404 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Maya Linton               =  +0.21       91  |   +0.28 1208 |   -0.07 1622 |   +2.99 1176 |  UTSA
1392  Savannah Curry            =  +0.21      176  |   -0.30 1755 |   +0.51 1024 |   +9.29  754 |  South Fla.
1393  Janae Kent                =  +0.20      254  |   -0.16 1636 |   +0.36 1172 |   +9.36  752 |  Texas A&M
1394  Idara Udo                 =  +0.20      167  |   -0.26 1723 |   +0.47 1067 |   +1.67 1285 |  UTSA
1395  Adrianna Gonzalez         =  +0.20      265  |   +1.11  645 |   -0.91 2426 |   -0.74 1490 |  Iona
1396  Naia Tanuvasa             =  +0.20      152  |   -0.65 2105 |   +0.84  706 |   +2.24 1238 |  Utah Valley
1397  Mackenzie Chatfield       =  +0.20      256  |   +0.83  807 |   -0.63 2177 |   -5.17 1848 |  Washington St.
1398  MADDIE.LEACH              =  +0.19      135  |   +0.19 1295 |   +0.00 1543 |   +7.76  848 |  James Madison
1399  Jorah Eppley              =  +0.19      223  |   +0.01 1483 |   +0.18 1349 |  -10.96 2226 |  Stetson
1400  Cate MacDonald            =  +0.19      187  |   +0.27 1226 |   -0.07 1621 |   +2.78 1193 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Allie Daniels             =  +0.19      169  |   +0.93  731 |   -0.74 2295 |  -11.85 2277 |  Wright St.
1402  Hayden Hearst             =  +0.19       83  |   +0.61  972 |   -0.42 2000 |  +16.58  468 |  Texas St.
1403  Joniyah Bland-Fitzpatrick =  +0.19      211  |   -0.27 1725 |   +0.46 1071 |   +2.07 1254 |  Bowling Green
1404  Nyla McFadden             =  +0.19      189  |   +0.13 1354 |   +0.06 1485 |   +7.28  882 |  UCF
1405  Avery Waddington          =  +0.19      194  |   +0.89  761 |   -0.70 2250 |   -5.78 1900 |  Montana
1406  Emma Haan                 =  +0.18      281  |   +1.40  487 |   -1.22 2648 |   -0.15 1438 |  Vermont
1407  Jada Hunter               =  +0.18      169  |   -1.24 2579 |   +1.43  354 |   +3.66 1144 |  Fresno St.
1408  Alli Zajac                =  +0.18       91  |   +0.94  727 |   -0.76 2313 |  -17.59 2564 |  Eastern Mich.
1409  Finley van Bree           =  +0.18       95  |   -0.22 1689 |   +0.40 1127 |   +6.31  948 |  Western Caro.
1410  Kyraha Parnell            =  +0.18      124  |   +0.27 1221 |   -0.09 1645 |   +7.07  904 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Sara Schmerbach           =  +0.18      136  |   +0.71  893 |   -0.53 2106 |   +2.65 1204 |  Santa Clara
1412  Mackenzie Shivers         =  +0.18      104  |   +0.01 1480 |   +0.16 1368 |   +7.11  901 |  Oregon St.
1413  Audrey Annee              =  +0.17       91  |   -0.69 2150 |   +0.86  691 |   +4.40 1076 |  Army West Point
1414  Sania Richardson          =  +0.17      229  |   -1.02 2415 |   +1.20  476 |   +5.78  981 |  Auburn
1415  Mia Bergstrom             =  +0.17      272  |   +0.29 1198 |   -0.12 1677 |   +3.36 1155 |  Saint Louis
1416  Alexandra Eschmeyer       =  +0.17      291  |   -0.06 1563 |   +0.23 1307 |   -3.87 1748 |  Stanford
1417  Joi Williams              =  +0.17      263  |   +0.91  748 |   -0.75 2301 |   +1.23 1311 |  App State
1418  Johlana Tatum             =  +0.16      126  |   -0.71 2176 |   +0.88  682 |   -7.30 1997 |  Grambling
1419  Nayli Padilla             =  +0.16      222  |   -0.08 1577 |   +0.25 1282 |   +0.48 1376 |  San Diego St.
1420  Mia Mancini               =  +0.16      232  |   -0.23 1701 |   +0.39 1140 |   +5.44 1000 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Tina Njike                =  +0.16      234  |   -0.37 1828 |   +0.53  993 |   +4.17 1094 |  Penn
1422  Bella Hasan               =  +0.16      100  |   +0.11 1387 |   +0.05 1499 |   -1.73 1556 |  Southern Utah
1423  Laila Abdurraqib          =  +0.16      163  |   +1.04  671 |   -0.89 2412 |   -4.46 1791 |  New Mexico
1424  Olivia Medford            =  +0.15      178  |   -0.74 2203 |   +0.89  672 |   -7.94 2036 |  Tarleton St.
1425  Payton Muma               =  +0.15      144  |   +0.77  842 |   -0.62 2169 |   -6.67 1960 |  Wyoming
1426  Gina Nikola Pirjak        =  +0.15      153  |   -0.60 2057 |   +0.75  787 |  +12.44  616 |  Tulsa
1427  Rayne Wright              =  +0.15      165  |   +1.69  375 |   -1.54 2798 |   +7.48  868 |  Richmond
1428  Amaya Redd                =  +0.15      155  |   -0.68 2143 |   +0.83  720 |   -2.13 1590 |  Tennessee Tech
1429  Ava Raymond               =  +0.15      187  |   +0.05 1447 |   +0.10 1443 |   +1.23 1312 |  UT Arlington
1430  Ify Nwaobi                =  +0.14      143  |   -0.64 2099 |   +0.78  749 |   -2.33 1609 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Yana Karamfilova          =  +0.14      146  |   -0.25 1714 |   +0.40 1132 |   -6.73 1966 |  Pacific
1432  Kate Schat                =  +0.14      160  |   +0.62  964 |   -0.48 2054 |   +3.97 1112 |  Santa Clara
1433  Nevaeh Scott              =  +0.13      219  |   -0.03 1529 |   +0.17 1365 |   +1.12 1328 |  ULM
1434  Julianna Almeida          =  +0.13      247  |   +1.65  389 |   -1.52 2784 |   -3.56 1720 |  Navy
1435  Grace Koepke              =  +0.13      131  |   -0.47 1940 |   +0.61  915 |   -7.55 2015 |  American
1436  Reagan Hurst              =  +0.13      128  |   +0.78  841 |   -0.64 2189 |   -1.81 1565 |  Massachusetts
1437  Amanda Ajobiewe           =  +0.13      217  |   -0.13 1608 |   +0.26 1270 |   +4.97 1031 |  Georgetown
1438  Jordyn Dyer               =  +0.13      216  |   -0.43 1884 |   +0.56  970 |   -6.72 1965 |  Pacific
1439  Tyler Edwards             =  +0.13      154  |   +0.40 1129 |   -0.27 1849 |   +2.57 1213 |  Loyola Maryland
1440  Ashleigh Connor           =  +0.13      236  |   +0.05 1443 |   +0.07 1467 |  +12.28  622 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Trinity Rowe              =  +0.13      205  |   +0.90  755 |   -0.78 2330 |   -0.59 1473 |  Western Ky.
1442  Crystal Hardy             =  +0.12      102  |   -0.72 2183 |   +0.84  710 |   -8.38 2062 |  N.C. A&T
1443  Ema Rychtecka             =  +0.12      175  |   +0.89  763 |   -0.77 2320 |   -2.06 1582 |  Delaware
1444  Kaylee Yarbrough          =  +0.12      190  |   -0.44 1906 |   +0.56  960 |  -10.38 2187 |  Samford
1445  Ava Gugliuzza             =  +0.12      216  |   +0.36 1151 |   -0.24 1816 |   -1.53 1545 |  SIUE
1446  Anna Gooden               =  +0.11      185  |   -0.16 1642 |   +0.27 1256 |   +5.00 1029 |  Kansas
1447  Timberlynn Yeast          =  +0.11      103  |   +0.66  930 |   -0.54 2115 |   +2.32 1231 |  Robert Morris
1448  Mya Nicholson             =  +0.11      148  |   -0.68 2140 |   +0.78  744 |   -9.99 2167 |  UNI
1449  Ariana Meriedy            =  +0.10      107  |   +0.38 1141 |   -0.28 1858 |   +2.27 1234 |  Temple
1450  Madison Davis             =  +0.10      187  |   +0.16 1317 |   -0.06 1601 |   +1.02 1338 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Cate Carlson              =  +0.10      188  |   +0.24 1251 |   -0.14 1699 |   -3.25 1683 |  Radford
1452  Tyana Walker              =  +0.10      233  |   +0.06 1434 |   +0.04 1513 |   +1.29 1308 |  Elon
1453  Olivia Fleming            =  +0.10      249  |   -0.32 1779 |   +0.42 1101 |   -1.54 1547 |  Lehigh
1454  Taylor Smith              =  +0.10      260  |   +0.64  947 |   -0.54 2113 |   +3.19 1162 |  Gonzaga
1455  Braxcynn Baker            =  +0.10      239  |   -0.53 1990 |   +0.63  890 |   +4.65 1059 |  Southern Ill.
1456  Brianna Byars             =  +0.10      316  |   +0.99  689 |   -0.89 2417 |   +3.03 1170 |  Georgetown
1457  Summah Hanson             =  +0.10      136  |   -0.53 1983 |   +0.62  901 |   +3.71 1137 |  UC Irvine
1458  Caitlyn Kramer            =  +0.09      234  |   +0.56 1004 |   -0.46 2043 |   -2.42 1620 |  Brown
1459  Kiyoko Proctor            =  +0.09      224  |   -0.12 1602 |   +0.21 1321 |   -2.11 1588 |  SIUE
1460  Izzy McPherson            =  +0.09      223  |   -0.30 1756 |   +0.39 1141 |   +3.70 1138 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Elizabeth Gentry          =  +0.09      183  |   -1.54 2760 |   +1.63  279 |   +0.17 1411 |  Utah Valley
1462  Kya Smith                 =  +0.09      238  |   -0.00 1496 |   +0.09 1453 |   +2.84 1189 |  Army West Point
1463  Rylee Bess                =  +0.08      233  |   -1.48 2730 |   +1.56  299 |   +3.08 1165 |  High Point
1464  Ashley Redd               =  +0.08      173  |   -1.07 2449 |   +1.15  509 |   -1.01 1507 |  Binghamton
1465  Emma Hart                 =  +0.08      127  |   -0.66 2113 |   +0.74  795 |  -14.04 2379 |  Denver
1466  Jadeah Marshall           =  +0.08      104  |   -0.04 1541 |   +0.13 1409 |   -1.84 1569 |  Buffalo
1467  Daria Shishkina           =  +0.08      217  |   -0.19 1669 |   +0.27 1258 |   +0.90 1347 |  UAlbany
1468  Sophia Askew-Goncalves    =  +0.08      108  |   +0.17 1312 |   -0.09 1638 |  -10.95 2225 |  Grambling
1469  Saniya Jackson            =  +0.08      154  |   +1.06  663 |   -0.98 2473 |  -13.65 2367 |  Troy
1470  Liz Freihofer             =  +0.08      276  |   -0.62 2086 |   +0.70  827 |   +5.80  979 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Janie Bachmann            =  +0.08      219  |   -0.40 1858 |   +0.47 1062 |   -4.04 1762 |  Holy Cross
1472  Ritorya Tamilo            =  +0.07      264  |   -0.15 1626 |   +0.22 1316 |   -6.04 1917 |  Hawaii
1473  Eleonora Villa            =  +0.07      266  |   -0.54 1996 |   +0.61  913 |   -6.07 1920 |  Washington St.
1474  NaTallia Urlacher         =  +0.07      187  |   -0.65 2108 |   +0.72  809 |   -5.48 1872 |  Saint Mary's (CA)
1475  Brooklyn Hall             =  +0.07      186  |   +0.10 1400 |   -0.03 1573 |   +0.87 1349 |  Marquette
1476  Talia Maxwell             =  +0.06      147  |   +1.18  596 |   -1.11 2574 |   -4.07 1764 |  Cal St. Fullerton
1477  PATIENCE JOHN             =  +0.06       92  |   +0.17 1314 |   -0.10 1658 |  -16.37 2501 |  UMES
1478  Micah O'Dell              =  +0.06      229  |   -1.07 2457 |   +1.13  517 |   +0.71 1361 |  Mercer
1479  Chloe Mann                =  +0.05      232  |   +0.24 1250 |   -0.19 1748 |   +0.96 1341 |  Grand Canyon
1480  Jasmynne Gibson           =  +0.05      197  |   +0.20 1288 |   -0.15 1714 |   +6.87  919 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Jordan Thomas             =  +0.05      133  |   +0.06 1431 |   -0.02 1557 |  +10.31  704 |  Georgia
1482  Caylee Simpson            =  +0.05      115  |   -0.73 2202 |   +0.78  745 |  -11.83 2275 |  Alabama St.
1483  Nevaeh Parrish            =  +0.05       81  |   +0.74  874 |   -0.69 2230 |   +0.99 1340 |  Eastern Wash.
1484  Neso Anisiobi             =  +0.05      166  |   +0.63  955 |   -0.58 2143 |   -9.20 2118 |  Little Rock
1485  Alexis Eberz              =  +0.04      176  |   +1.12  635 |   -1.08 2547 |   -0.25 1448 |  Villanova
1486  Madison Lepley            =  +0.04      128  |   -0.22 1688 |   +0.26 1274 |   -2.99 1664 |  Purdue Fort Wayne
1487  Grace Hintz               =  +0.03      165  |   +1.07  660 |   -1.04 2516 |   +2.18 1241 |  Weber St.
1488  Lizzy Gruber              =  +0.03      213  |   +0.88  767 |   -0.85 2386 |   -4.34 1782 |  Maine
1489  Solenne Olenga            =  +0.03      164  |   +0.02 1470 |   +0.01 1537 |  -11.69 2267 |  Lamar University
1490  T'yana Todd               =  +0.03      229  |   +0.74  873 |   -0.71 2258 |   +1.60 1289 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Chloe Oliver              =  +0.03      234  |   +0.26 1228 |   -0.24 1805 |   +0.84 1351 |  Cleveland St.
1492  Marina Radocaj            =  +0.02       97  |   -0.60 2064 |   +0.63  893 |   -8.69 2085 |  Pacific
1493  Cortney Howell            =  +0.02      121  |   -0.65 2111 |   +0.67  849 |   -3.02 1667 |  Manhattan
1494  Elizabeth Johnson         =  +0.02       96  |   -0.09 1579 |   +0.11 1430 |  -11.15 2236 |  CSU Bakersfield
1495  Abby Jegede               =  +0.02      152  |   -0.85 2293 |   +0.87  689 |   -2.33 1608 |  Col. of Charleston
1496  Katlin Kangur             =  +0.02       92  |   +0.41 1118 |   -0.40 1980 |   +5.61  992 |  Idaho
1497  Zoli Khalil               =  +0.02      217  |   -0.21 1684 |   +0.22 1313 |   -3.76 1738 |  Towson
1498  Mason Quinn               =  +0.02      205  |   +0.82  813 |   -0.80 2345 |   +3.33 1156 |  Boise St.
1499  Teriyah McFadden          =  +0.02      219  |   -1.35 2654 |   +1.37  380 |  -11.28 2247 |  LIU
1500  Morgan Maldonado          =  +0.02      182  |   +0.22 1272 |   -0.20 1763 |   +4.22 1090 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Jala Wilson               =  +0.02      159  |   -0.82 2272 |   +0.84  709 |   +1.95 1261 |  Mercer
1502  Kamryn Doty               =  +0.01      179  |   -0.76 2223 |   +0.77  755 |   +0.17 1407 |  Elon
1503  Monajah Ford              =  +0.01      209  |   -0.60 2055 |   +0.61  912 |   -4.49 1794 |  South Carolina St.
1504  Chloe Dix                 =  +0.01      117  |   +0.02 1477 |   -0.00 1550 |   -3.31 1690 |  Columbia
1505  Francesca Schiro          =  +0.01      328  |   +0.20 1290 |   -0.19 1750 |   +0.34 1393 |  Siena
1506  Alexandra Cummins         =  +0.01      155  |   +0.06 1440 |   -0.05 1589 |   +0.02 1427 |  UC San Diego
1507  Savannah White            =  +0.01      224  |   +0.10 1395 |   -0.09 1647 |  -10.59 2200 |  Penn St.
1508  Believe Tshibangu         =  +0.01      144  |   +0.14 1340 |   -0.13 1694 |  -14.13 2388 |  Eastern Mich.
1509  Sydney Huber              =  +0.01      219  |   +1.48  446 |   -1.48 2768 |   +5.06 1025 |  Murray St.
1510  Karma Wynn                =  +0.00      128  |   +0.14 1337 |   -0.14 1702 |   -9.45 2136 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Mia Moore                 =  +0.00      131  |   -1.60 2795 |   +1.60  285 |   -7.72 2024 |  Queens (NC)
1512  Anastasija Veljovic       =  +0.00      193  |   -1.16 2521 |   +1.17  498 |   -3.90 1752 |  Fordham
1513  Anjanae Richardson        =  +0.00      239  |   +0.76  858 |   -0.76 2311 |   +1.71 1283 |  Memphis
1514  Savannah Scott            =  -0.00      104  |   +0.26 1227 |   -0.26 1843 |   +5.42 1002 |  Auburn
1515  Aidan Langley             =  -0.00      179  |   +0.12 1369 |   -0.12 1679 |   +1.91 1266 |  Loyola Maryland
1516  Nal'La Bennett            =  -0.00      191  |   -1.20 2546 |   +1.19  477 |   -4.82 1821 |  Longwood
1517  Veronaye Charlton         =  -0.00      116  |   -0.48 1944 |   +0.47 1059 |   +5.28 1009 |  Austin Peay
1518  Maya Chocano              =  -0.02      119  |   -0.71 2172 |   +0.69  837 |   -1.12 1515 |  Arkansas St.
1519  Jaidyn Elam               =  -0.02       77  |   -0.69 2146 |   +0.67  851 |   -0.52 1469 |  Arkansas St.
1520  Nevaeh Caffey             =  -0.02      329  |   +1.02  680 |   -1.04 2517 |   +5.35 1004 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Amor Harris               =  -0.02      126  |   +0.27 1218 |   -0.29 1880 |   -0.02 1433 |  George Washington
1522  Daisia Mitchell           =  -0.02      193  |   -1.17 2525 |   +1.15  508 |   +1.22 1316 |  App State
1523  Sydney Mobley             =  -0.02      134  |   +0.02 1476 |   -0.04 1583 |  +16.56  469 |  Ohio St.
1524  Amy Jakpa                 =  -0.02      117  |   -1.02 2416 |   +1.00  601 |   -2.55 1632 |  UNC Greensboro
1525  Theresa Biladi            =  -0.03      223  |   +0.24 1252 |   -0.26 1842 |  -12.21 2297 |  FDU
1526  Madison Huhn              =  -0.03       92  |   +0.81  818 |   -0.84 2374 |  -12.16 2295 |  UTRGV
1527  Eva Levingston            =  -0.03      126  |   -0.18 1657 |   +0.15 1383 |   -2.49 1627 |  Robert Morris
1528  D'Myjah Bolds             =  -0.03      270  |   +1.15  618 |   -1.18 2619 |   +2.98 1178 |  Saint Louis
1529  Brecken Snotherly         =  -0.03      324  |   +0.14 1335 |   -0.17 1729 |   +3.79 1128 |  High Point
1530  Zuri Ransom               =  -0.03      178  |   -0.86 2303 |   +0.83  718 |   -2.14 1591 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  D'Asia Thomas-Harris      =  -0.03      208  |   -0.10 1585 |   +0.07 1478 |   +9.74  734 |  Arkansas
1532  Talasia Thomas            =  -0.03      134  |   +0.33 1175 |   -0.36 1948 |   -6.64 1956 |  Kansas City
1533  Cori Allen                =  -0.03      152  |   +0.39 1131 |   -0.43 2007 |   -5.91 1912 |  Dayton
1534  Skylie Barker             =  -0.03       83  |   +0.85  789 |   -0.89 2413 |   -3.43 1703 |  Idaho St.
1535  Amber Scalia              =  -0.04      165  |   -0.59 2042 |   +0.55  975 |   +9.04  766 |  Miami (OH)
1536  Juliana Rodger            =  -0.04      132  |   +1.30  539 |   -1.34 2704 |   -4.25 1777 |  Morehead St.
1537  Nicole Ogun               =  -0.04      192  |   -0.19 1668 |   +0.15 1379 |  -14.38 2402 |  Utah St.
1538  Emma Zuniga               =  -0.04      213  |   +0.97  706 |   -1.01 2494 |   -9.95 2165 |  Portland St.
1539  Gabby Mundy               =  -0.04      114  |   +0.33 1177 |   -0.37 1951 |   -7.41 2005 |  Wofford
1540  Kenleigh Woods            =  -0.04      239  |   -0.93 2357 |   +0.89  673 |   +5.35 1005 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Whitney Hart              =  -0.04      140  |   +0.44 1094 |   -0.49 2056 |   +5.23 1012 |  Southern Miss.
1542  Anna Wypych               =  -0.05       91  |   -0.62 2088 |   +0.58  944 |  +15.71  495 |  Michigan St.
1543  Aliyah Green              =  -0.05      118  |   -0.30 1759 |   +0.26 1273 |   -6.48 1942 |  North Dakota
1544  Vera Söderblom            =  -0.05      127  |   -0.14 1619 |   +0.09 1454 |   -2.56 1633 |  USC Upstate
1545  Maya Aguilar              =  -0.05       92  |   +0.26 1231 |   -0.31 1902 |  -12.35 2304 |  Mercyhurst
1546  Destini Craig             =  -0.05      212  |   +1.34  518 |   -1.39 2728 |   +0.41 1385 |  IU Indy
1547  Eunicia Salgado           =  -0.06      283  |   +0.24 1247 |   -0.30 1889 |   +1.04 1337 |  Boston College
1548  Molly Ladwig              =  -0.06      106  |   -0.39 1843 |   +0.33 1197 |   +1.08 1333 |  Arizona
1549  Jayla Constant            =  -0.06      235  |   -0.23 1699 |   +0.17 1362 |   -7.39 2002 |  UNLV
1550  Kennedy Hall              =  -0.06       98  |   -0.29 1742 |   +0.23 1311 |   -7.14 1987 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Karolina Padilla          =  -0.06       79  |   -0.56 2022 |   +0.50 1035 |  -15.07 2438 |  Denver
1552  Tali Fa'i                 =  -0.07      117  |   -0.50 1959 |   +0.43 1091 |   +4.03 1104 |  Sacramento St.
1553  Aliyah Duval              =  -0.07      139  |   +0.21 1278 |   -0.28 1856 |  -16.72 2516 |  Oral Roberts
1554  Promise Njoku             =  -0.07       97  |   -1.42 2706 |   +1.35  388 |   +5.43 1001 |  UNCW
1555  A'Maya Holton             =  -0.07      189  |   -0.16 1646 |   +0.10 1448 |   -9.20 2119 |  UIW
1556  Gracie Gallegos           =  -0.07      214  |   -0.36 1814 |   +0.28 1246 |   +2.25 1237 |  UC Irvine
1557  Sophie Lentfer            =  -0.08      199  |   -0.78 2233 |   +0.70  828 |   -0.56 1472 |  UC Davis
1558  Frances Ulysse            =  -0.08      205  |   +1.19  591 |   -1.27 2677 |   -1.75 1558 |  Delaware
1559  Jacklynn Hosier           =  -0.08      263  |   +1.24  569 |   -1.31 2693 |   -0.15 1441 |  Vermont
1560  Jorynn Ross               =  -0.08      118  |   +0.12 1357 |   -0.20 1767 |  +13.04  587 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Kimora Jenkins            =  -0.08      100  |   +0.19 1296 |   -0.27 1847 |   -3.09 1676 |  Mercer
1562  Tatum West                =  -0.08      173  |   -0.14 1623 |   +0.06 1481 |   -6.64 1957 |  Northern Colo.
1563  Dayana Mendes             =  -0.08      136  |   +0.22 1262 |   -0.31 1896 |  +18.88  396 |  Miami (FL)
1564  Anja Ekstrom              =  -0.08      119  |   +0.97  704 |   -1.06 2530 |  -11.76 2271 |  McNeese
1565  Aiyanna Culver            =  -0.08      100  |   +0.48 1068 |   -0.57 2134 |   +1.17 1320 |  ULM
1566  Jasmine Timmerson         =  -0.09      107  |   -0.58 2040 |   +0.50 1030 |   +4.83 1045 |  Davidson
1567  Karis Thomas              =  -0.09      189  |   +0.08 1418 |   -0.17 1727 |   -1.86 1570 |  Purdue Fort Wayne
1568  Kayte-Madison Bjornstad   =  -0.09      176  |   +0.35 1159 |   -0.43 2012 |  -10.83 2215 |  Samford
1569  Kaiya Rain Tucker         =  -0.09      282  |   -0.39 1848 |   +0.30 1223 |   +0.51 1373 |  Siena
1570  Nuria Mucongo             =  -0.09       79  |   -0.37 1824 |   +0.28 1250 |   -2.19 1596 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Norah Gessert             =  -0.09      157  |   -0.40 1861 |   +0.31 1212 |   -0.69 1483 |  Creighton
1572  Ariella Henigan           =  -0.09      261  |   -0.97 2385 |   +0.87  685 |   -2.74 1648 |  Howard
1573  Alanna Benoit             =  -0.10      159  |   -0.36 1821 |   +0.27 1261 |   -5.89 1908 |  Quinnipiac
1574  Mya Wardle                =  -0.10      307  |   -1.04 2426 |   +0.94  641 |   -3.16 1679 |  Bradley
1575  Kobi Barnes               =  -0.10      178  |   +1.13  628 |   -1.23 2656 |   +0.45 1380 |  West Ga.
1576  Lanelle Wright            =  -0.10      152  |   -0.11 1593 |   +0.00 1540 |   +0.93 1345 |  Grand Canyon
1577  Danni Scully              =  -0.10       83  |   +0.39 1137 |   -0.49 2063 |   -1.53 1546 |  Ohio
1578  Kiarra McElrath           =  -0.11      242  |   -1.53 2754 |   +1.42  358 |   -6.68 1962 |  Hampton
1579  Gabby Reynolds            =  -0.11      228  |   +0.77  848 |   -0.88 2408 |   +0.18 1406 |  George Washington
1580  Sophie Sene               =  -0.11       91  |   -0.54 1998 |   +0.43 1092 |   +7.50  865 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Aeris Macon               =  -0.11      131  |   -0.47 1938 |   +0.36 1169 |   -6.54 1947 |  Grambling
1582  Valerie Norwood           =  -0.11      101  |   -0.51 1975 |   +0.40 1123 |   -4.88 1828 |  New Mexico
1583  Janna Vogelaar            =  -0.11      204  |   +0.13 1346 |   -0.25 1817 |   -3.76 1737 |  Col. of Charleston
1584  Brynn Lusby               =  -0.11       89  |   +0.05 1446 |   -0.16 1723 |   -8.49 2074 |  North Ala.
1585  Tatiana Collazo           =  -0.12      121  |   -1.36 2663 |   +1.25  447 |   +2.14 1247 |  UTEP
1586  Seleh Harmon              =  -0.12      184  |   +0.50 1048 |   -0.62 2168 |   +0.22 1401 |  Pepperdine
1587  Kenley McCarn             =  -0.12      306  |   +0.30 1194 |   -0.42 1999 |   -8.96 2100 |  Belmont
1588  Daniele Paunksnyte        =  -0.12      315  |   -0.09 1582 |   -0.03 1567 |   +0.68 1365 |  Boston College
1589  Kaylea Lacey              =  -0.12      225  |   +0.08 1415 |   -0.21 1769 |   -2.47 1622 |  Wichita St.
1590  Cece McNair               =  -0.12      142  |   +0.28 1206 |   -0.40 1986 |   -3.35 1694 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Felicia Jacobs            =  -0.13      147  |   -1.41 2693 |   +1.28  429 |   -2.06 1581 |  Hofstra
1592  Jenna Villa               =  -0.13      257  |   +0.47 1078 |   -0.59 2155 |   +1.29 1306 |  Oregon St.
1593  Kat Righeimer             =  -0.13      128  |   +1.79  343 |   -1.92 2899 |   +0.56 1369 |  Northwestern
1594  Morgan Sieper             =  -0.13      225  |   +0.40 1128 |   -0.53 2102 |   -7.47 2008 |  Tennessee Tech
1595  Peyton Jones              =  -0.13      203  |   +0.12 1366 |   -0.25 1829 |   +9.73  736 |  Utah
1596  Aili Tanke                =  -0.13      225  |   -0.42 1880 |   +0.29 1236 |   -8.63 2080 |  Nevada
1597  Georgi Buzzetti           =  -0.13       92  |   -0.38 1838 |   +0.25 1278 |   -2.23 1600 |  North Florida
1598  Carol Silva               =  -0.13      224  |   -0.05 1544 |   -0.09 1631 |   +1.89 1268 |  Bowling Green
1599  Lianna Baxter             =  -0.14      133  |   -0.40 1859 |   +0.26 1269 |   -3.23 1682 |  Oakland
1600  Norah Clark               =  -0.14      223  |   -0.67 2131 |   +0.53 1000 |   -8.96 2101 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Ellie Richardson          =  -0.14      178  |   -0.30 1749 |   +0.15 1382 |   +6.70  927 |  Western Caro.
1602  Emma Blair                =  -0.14      129  |   -0.57 2028 |   +0.43 1096 |   -2.90 1656 |  USC Upstate
1603  Anna Bassett              =  -0.15      175  |   -0.33 1783 |   +0.18 1351 |   -0.78 1491 |  UC Davis
1604  Hope Counts               =  -0.15      165  |   +0.10 1390 |   -0.25 1830 |   -8.96 2102 |  Lipscomb
1605  Cherie Spencer            =  -0.15      181  |   +0.16 1315 |   -0.31 1905 |   +4.26 1087 |  North Texas
1606  Kaitlyn Duhon             =  -0.15      218  |   +0.02 1473 |   -0.17 1728 |   +4.73 1048 |  Auburn
1607  KaMyra Barber             =  -0.15      165  |   +0.10 1391 |   -0.25 1833 |   +1.67 1286 |  North Texas
1608  Ave Odegard               =  -0.15       95  |   +0.80  822 |   -0.95 2454 |   -5.93 1913 |  Saint Mary's (CA)
1609  Nika Lokica               =  -0.16      265  |   +0.83  803 |   -0.99 2480 |   -2.38 1615 |  Purdue Fort Wayne
1610  Kiaya Davis               =  -0.16      139  |   +0.55 1011 |   -0.71 2256 |   -7.74 2027 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Makayla Johnson           =  -0.16      248  |   -1.23 2569 |   +1.07  557 |   +1.29 1307 |  George Mason
1612  Kamille Brown             =  -0.16      171  |   +0.84  797 |   -1.00 2487 |   -2.56 1635 |  Western Ky.
1613  Zahra King                =  -0.16      229  |   -0.48 1949 |   +0.32 1205 |   +6.10  961 |  SMU
1614  Torri James               =  -0.17      159  |   +0.77  843 |   -0.94 2443 |   -2.01 1577 |  Western Ky.
1615  Emily Bratton             =  -0.17      168  |   +0.22 1266 |   -0.39 1975 |   -1.03 1508 |  Marshall
1616  Sienna Papanastasiou-Thom =  -0.17      239  |   +1.22  582 |   -1.39 2725 |   -0.69 1481 |  Vermont
1617  Yirsy Quéliz              =  -0.17      242  |   -0.72 2179 |   +0.55  978 |   +0.74 1357 |  Northeastern
1618  Braylee Winfrey           =  -0.17      169  |   +0.51 1045 |   -0.68 2223 |   -3.83 1743 |  SFA
1619  Grace Foster              =  -0.17      188  |   +0.18 1305 |   -0.36 1941 |   +3.22 1161 |  Boise St.
1620  Gabby Wilke               =  -0.18      141  |   -0.39 1842 |   +0.21 1327 |   -4.55 1800 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Rosa Smith                =  -0.18      141  |   -0.96 2375 |   +0.78  747 |   +0.74 1355 |  UC San Diego
1622  Silvia Gonzalez           =  -0.18      183  |   +0.49 1054 |   -0.67 2214 |   +1.45 1299 |  Cleveland St.
1623  Carla Viegas              =  -0.18      262  |   +0.49 1066 |   -0.67 2209 |   +1.83 1274 |  Duquesne
1624  Clara Koulibaly           =  -0.18      134  |   -0.20 1674 |   +0.02 1531 |   -3.01 1666 |  Wichita St.
1625  Raina McGowens            =  -0.18      233  |   -0.43 1887 |   +0.25 1287 |   +3.94 1116 |  Furman
1626  Mary Gibbons              =  -0.18      212  |   -0.32 1780 |   +0.14 1396 |   -5.19 1849 |  Navy
1627  Desireck Nieves           =  -0.19      241  |   -0.43 1889 |   +0.24 1293 |  -12.63 2318 |  Stetson
1628  Jaeda Murphy              =  -0.19      243  |   -0.43 1886 |   +0.24 1300 |   -3.15 1678 |  Milwaukee
1629  Lexi Carnegie             =  -0.19      110  |   -0.31 1763 |   +0.12 1421 |   +4.69 1052 |  Monmouth
1630  Clearia Peterson          =  -0.19       99  |   -0.77 2228 |   +0.58  945 |   +4.77 1047 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Princess Moody            =  -0.19      294  |   -1.40 2689 |   +1.21  469 |   -3.58 1722 |  Providence
1632  Carmaya Bowman            =  -0.19      101  |   -0.50 1964 |   +0.31 1215 |   -8.68 2084 |  Mercyhurst
1633  Angelina Nice             =  -0.20      219  |   -0.82 2268 |   +0.63  891 |   -4.87 1827 |  Radford
1634  Allison Clarke            =  -0.20      192  |   +1.35  509 |   -1.55 2802 |   +8.09  826 |  LMU (CA)
1635  Carolina Williams         =  -0.20      213  |   -0.00 1495 |   -0.20 1754 |   +4.66 1058 |  New Hampshire
1636  Olivia Shaughnessy        =  -0.20      122  |   -0.95 2372 |   +0.76  774 |   +3.22 1160 |  Loyola Maryland
1637  Milagros Morell           =  -0.20      149  |   +0.04 1460 |   -0.23 1803 |   -7.82 2031 |  Oakland
1638  Channing Williams         =  -0.20      131  |   -0.43 1890 |   +0.23 1303 |  -17.38 2552 |  Delaware St.
1639  Maia Rhay                 =  -0.20       81  |   -0.30 1752 |   +0.10 1444 |   -7.89 2035 |  Utah Tech
1640  Jocelyn Tate              =  -0.20      139  |   -0.44 1898 |   +0.24 1301 |  -24.32 2797 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  AISSATOU.KEITA            =  -0.20       87  |   -0.58 2035 |   +0.37 1155 |   +2.63 1207 |  New Mexico St.
1642  Mya Skoff                 =  -0.20      270  |   +0.82  812 |   -1.03 2502 |   -4.16 1770 |  Omaha
1643  Caroline Lyles            =  -0.21      185  |   -0.80 2252 |   +0.59  925 |   -9.79 2159 |  Tarleton St.
1644  Madison Ruff              =  -0.21      166  |   -0.65 2112 |   +0.45 1082 |   -2.83 1654 |  Winthrop
1645  Inés Sotelo Míguez        =  -0.21      352  |   -0.30 1758 |   +0.10 1446 |   -5.09 1845 |  Stanford
1646  Quinn Boettinger          =  -0.21      152  |   -0.16 1647 |   -0.04 1586 |   -4.21 1774 |  Navy
1647  Dylan Mogel               =  -0.21       76  |   -0.05 1552 |   -0.16 1721 |   +2.76 1195 |  Seattle U
1648  Sara Lewis                =  -0.21      247  |   +0.66  926 |   -0.88 2406 |   -0.15 1439 |  George Washington
1649  Ma'Riya Vincent           =  -0.22      217  |   -0.73 2198 |   +0.52 1015 |   -2.93 1659 |  Wichita St.
1650  Fabiana Poindujour        =  -0.22      200  |   +0.12 1361 |   -0.34 1928 |   -5.74 1895 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Ali'a Matavao             =  -0.22       97  |   -0.97 2384 |   +0.75  784 |   +5.13 1021 |  LMU (CA)
1652  Marya Hudgins             =  -0.22      107  |   -0.47 1929 |   +0.24 1290 |  +13.29  572 |  West Virginia
1653  Joi Johnson               =  -0.22       94  |   +0.05 1445 |   -0.27 1851 |  -11.31 2249 |  Jackson St.
1654  Celaine Ricco             =  -0.22      112  |   -0.67 2135 |   +0.45 1079 |  +10.82  678 |  Syracuse
1655  Kiara Croskey             =  -0.22      142  |   -1.07 2456 |   +0.85  700 |   +5.34 1006 |  Austin Peay
1656  Jada Graves               =  -0.23      141  |   -1.13 2496 |   +0.90  658 |  -11.46 2258 |  Lamar University
1657  Fatima Ibrahim            =  -0.23      107  |   +0.61  973 |   -0.84 2373 |   +0.68 1364 |  Dayton
1658  Sumayah Sugapong          =  -0.23      219  |   -0.12 1599 |   -0.11 1669 |   -1.77 1562 |  Arizona
1659  Maya Woodson              =  -0.23      159  |   -0.74 2216 |   +0.51 1017 |   -7.61 2018 |  Hampton
1660  Alanna Tatum              =  -0.23      107  |   -1.25 2581 |   +1.02  586 |   -2.35 1611 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Macie Taylor              =  -0.23      244  |   +0.34 1165 |   -0.58 2141 |   +0.00 1430 |  Cleveland St.
1662  Alana Rouser              =  -0.24      138  |   +0.06 1433 |   -0.30 1891 |   -2.92 1658 |  Charlotte
1663  Taelar Felton             =  -0.24      117  |   -0.29 1743 |   +0.05 1505 |  -26.21 2849 |  Southern U.
1664  Deja Evans                =  -0.24      188  |   -0.03 1525 |   -0.22 1781 |   -5.56 1876 |  Saint Joseph's
1665  Elizaveta Filchagina      =  -0.24       80  |   +0.78  833 |   -1.03 2506 |   -8.03 2039 |  Washington St.
1666  Leah West                 =  -0.25       83  |   +0.74  871 |   -0.99 2476 |  -11.04 2230 |  Belmont
1667  Savannah Stricker         =  -0.25      119  |   -0.23 1700 |   -0.02 1555 |   -4.37 1784 |  New Mexico
1668  Liv Yergensen             =  -0.25      127  |   -1.24 2575 |   +0.99  609 |   -6.92 1975 |  Pacific
1669  Kirsten Lewis-Williams    =  -0.25      237  |   -0.77 2230 |   +0.52 1007 |   +4.99 1030 |  Eastern Ky.
1670  Kaleigh Heywood           =  -0.25       78  |   -0.13 1614 |   -0.12 1681 |  -14.74 2418 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Morgan Matthews           =  -0.26      228  |   -0.13 1613 |   -0.12 1687 |   +0.53 1370 |  Northeastern
1672  Nia Chima                 =  -0.26      182  |   -0.43 1885 |   +0.17 1363 |   +2.30 1233 |  UMass Lowell
1673  Niera Stevens             =  -0.26       76  |   -1.05 2439 |   +0.79  737 |   -5.68 1889 |  Mercyhurst
1674  Peyton White              =  -0.26       99  |   -0.73 2200 |   +0.47 1056 |   -5.51 1873 |  Towson
1675  Ashley Garner             =  -0.26      146  |   -0.90 2335 |   +0.64  881 |   -0.74 1489 |  UAB
1676  ALEX.CROUSE               =  -0.26      152  |   +0.01 1486 |   -0.27 1846 |   -3.67 1731 |  SFA
1677  Brenna Burk               =  -0.26      206  |   -0.16 1643 |   -0.10 1659 |   -9.95 2164 |  Little Rock
1678  Elle Blatchford           =  -0.26      168  |   +0.15 1326 |   -0.41 1994 |   -1.50 1541 |  North Florida
1679  Lina Falk                 =  -0.26      197  |   -1.02 2417 |   +0.76  766 |   -0.26 1449 |  Pepperdine
1680  Blayke Brackens           =  -0.27      114  |   -0.47 1941 |   +0.21 1326 |   -7.03 1983 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Lizzie Holder             =  -0.27      146  |   -0.05 1553 |   -0.21 1779 |   -6.44 1939 |  Navy
1682  Feryal Defne Atli         =  -0.27      175  |   +0.71  891 |   -0.98 2469 |   -0.40 1463 |  App State
1683  Mariah Cross              =  -0.27      146  |   -0.23 1698 |   -0.04 1580 |   +1.37 1303 |  Temple
1684  Samantha Serrano          =  -0.27      145  |   -0.69 2147 |   +0.42 1105 |   -7.82 2030 |  East Texas A&M
1685  Paige Engels              =  -0.27      115  |   -0.44 1892 |   +0.16 1366 |   -9.80 2160 |  Cornell
1686  Payton Rechlicz           =  -0.27      286  |   +0.01 1485 |   -0.28 1859 |   -3.51 1717 |  Milwaukee
1687  Skye Owen                 =  -0.28      105  |   -0.26 1724 |   -0.02 1556 |   -2.48 1623 |  Florida
1688  Osadebamwen Igbinedion Om =  -0.28      162  |   -0.62 2080 |   +0.34 1189 |   -9.51 2143 |  Valparaiso
1689  Anna Kunzwiler            =  -0.28      176  |   -0.33 1787 |   +0.05 1507 |   -0.27 1452 |  Bucknell
1690  Erin Rodgers              =  -0.28      122  |   -0.66 2122 |   +0.38 1152 |   -5.59 1879 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Mya Moore                 =  -0.29      105  |   -1.07 2455 |   +0.78  741 |   +2.95 1180 |  Xavier
1692  Sanai Tyler               =  -0.29       83  |   -0.79 2247 |   +0.50 1026 |   +3.46 1151 |  Monmouth
1693  Anja Djukic               =  -0.30      162  |   -0.59 2046 |   +0.29 1235 |   -3.78 1740 |  Coastal Carolina
1694  Skyla Tuthill             =  -0.30      215  |   -0.34 1793 |   +0.04 1514 |   -6.20 1931 |  Fla. Atlantic
1695  Makayla Presser-Palmer    =  -0.30      199  |   +0.06 1441 |   -0.36 1943 |   -3.96 1758 |  Arizona
1696  Alden Yergey              =  -0.30      158  |   +0.20 1289 |   -0.50 2073 |   +2.79 1192 |  UMBC
1697  Kaitlin Cassidy           =  -0.31      125  |   +0.24 1254 |   -0.54 2116 |   -3.50 1714 |  SIUE
1698  Chloe Vasquez             =  -0.31      285  |   -0.65 2109 |   +0.35 1180 |   -2.19 1597 |  Iona
1699  Da’Nae Jefferson          =  -0.31       93  |   -0.30 1753 |   -0.01 1551 |   -9.09 2107 |  Northern Colo.
1700  Aniya Palmer              =  -0.31      127  |   -1.38 2677 |   +1.08  556 |   -9.46 2138 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Da'Brya Clark             =  -0.31      180  |   -0.05 1547 |   -0.26 1840 |   -2.36 1613 |  Charlotte
1702  Eva Wilkerson             =  -0.31      201  |   -1.34 2648 |   +1.03  577 |   -4.55 1802 |  Towson
1703  Logan Luebbers Palmer     =  -0.31      141  |   -0.02 1512 |   -0.29 1883 |   -5.41 1866 |  Radford
1704  Kendal Brueggen           =  -0.31      140  |   -0.18 1654 |   -0.13 1696 |   +1.13 1327 |  Missouri St.
1705  Julia Karpell             =  -0.31       99  |   +0.03 1463 |   -0.34 1931 |   -3.88 1749 |  Rider
1706  Ella Mahaffey             =  -0.31      162  |   -0.29 1744 |   -0.02 1562 |   -3.17 1680 |  Colgate
1707  Ally Pape                 =  -0.31      134  |   -0.87 2318 |   +0.56  959 |   -6.95 1976 |  Cornell
1708  Kyra Perkins              =  -0.31      138  |   -0.03 1524 |   -0.29 1868 |   -2.68 1646 |  Ga. Southern
1709  Ofek Talker               =  -0.31      119  |   +0.28 1217 |   -0.59 2152 |   +7.78  843 |  DePaul
1710  Monica Williams           =  -0.32      133  |   -1.33 2633 |   +1.01  594 |   -4.40 1786 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Rezia Castillo            =  -0.32      232  |   -0.28 1737 |   -0.03 1577 |   -4.52 1797 |  East Texas A&M
1712  Amina Gray                =  -0.32      275  |   -0.75 2218 |   +0.43 1095 |   -0.61 1476 |  Arkansas St.
1713  Lily Graves               =  -0.32      129  |   -0.91 2347 |   +0.59  931 |  -11.81 2274 |  Southern Ind.
1714  Myriam Traore             =  -0.33      238  |   -0.46 1922 |   +0.13 1400 |   -0.23 1447 |  Robert Morris
1715  Reagan Sipla              =  -0.33      220  |   -0.32 1773 |   -0.01 1553 |   -1.81 1566 |  IU Indy
1716  Alena Fusetti             =  -0.33      167  |   -0.10 1592 |   -0.22 1792 |   -7.54 2014 |  Mercyhurst
1717  Mary Copple               =  -0.33       94  |   -1.27 2594 |   +0.94  639 |   -5.57 1877 |  Canisius
1718  Bailey Timmons            =  -0.33      210  |   -1.14 2506 |   +0.81  729 |   -1.44 1537 |  Louisiana
1719  Helena Danielewicz        =  -0.34      169  |   +0.25 1240 |   -0.58 2146 |   +6.34  945 |  Wake Forest
1720  Maeve McErlane            =  -0.34       83  |   -0.09 1583 |   -0.25 1827 |   +6.87  918 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Rory Conboy               =  -0.35       79  |   -0.31 1762 |   -0.04 1584 |   -5.05 1838 |  SIUE
1722  Makiah Asidanya           =  -0.35       98  |   -1.00 2402 |   +0.65  863 |   -1.48 1539 |  UC Irvine
1723  Sophia Rampulla           =  -0.35       88  |   +0.29 1202 |   -0.64 2183 |   -5.07 1841 |  Milwaukee
1724  Marta Fernandez           =  -0.35      166  |   +0.03 1462 |   -0.39 1972 |   +0.08 1418 |  Cincinnati
1725  Grace Carstensen          =  -0.35      122  |   -1.11 2488 |   +0.76  764 |   -8.04 2040 |  Fla. Atlantic
1726  Megan Hollingsworth       =  -0.35      256  |   -1.26 2586 |   +0.91  653 |   -0.02 1434 |  Boston College
1727  Chikae Desdunes           =  -0.36      127  |   -1.04 2427 |   +0.68  840 |  +10.33  703 |  Rutgers
1728  Alaina Dadzie             =  -0.36       95  |   +0.98  700 |   -1.34 2702 |   +0.02 1425 |  Bucknell
1729  Khloe Lemon               =  -0.36      167  |   -0.33 1790 |   -0.03 1568 |   +0.93 1346 |  High Point
1730  Maria Stefancova          =  -0.36       77  |   -1.18 2532 |   +0.82  726 |  -17.43 2554 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jalyn Brown               =  -0.36      222  |   +0.88  773 |   -1.24 2657 |   -1.73 1555 |  UT Arlington
1732  Kourtney Grossman         =  -0.36      123  |   -0.26 1720 |   -0.10 1656 |   +0.07 1419 |  Eastern Wash.
1733  Charlotte Tuhy            =  -0.36      117  |   +0.10 1405 |   -0.46 2036 |   -5.66 1886 |  Stanford
1734  Beautiful Waheed          =  -0.36      181  |   -0.96 2378 |   +0.60  924 |   +6.30  949 |  Arkansas
1735  Emory Klatt               =  -0.36      182  |   +0.71  890 |   -1.08 2544 |   -5.89 1909 |  Kent St.
1736  Yahmani McKayle           =  -0.36      253  |   -0.44 1893 |   +0.07 1468 |   -5.20 1850 |  Massachusetts
1737  Olivia Moore              =  -0.36      138  |   +0.35 1160 |   -0.71 2261 |  -14.51 2409 |  Northern Ariz.
1738  Nina Horvath              =  -0.37      109  |   -0.79 2240 |   +0.42 1102 |   -4.71 1813 |  East Texas A&M
1739  Bolanle Yussuf            =  -0.37      108  |   -0.68 2139 |   +0.31 1207 |  +11.17  665 |  BYU
1740  Josie Gilvin              =  -0.37      190  |   -0.43 1891 |   +0.07 1474 |   -3.90 1753 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Ryann Jennings            =  -0.37      271  |   +0.52 1028 |   -0.89 2415 |   -2.03 1579 |  Lehigh
1742  Keyarah Rainey            =  -0.37       88  |   +0.61  970 |   -0.98 2474 |   -3.68 1733 |  Towson
1743  Molly O'Riordan           =  -0.38      225  |   -0.67 2132 |   +0.29 1237 |   -3.51 1716 |  Dayton
1744  Jestiny Dixon             =  -0.38      134  |   -0.74 2212 |   +0.36 1170 |  -25.78 2843 |  Southern U.
1745  Eva Bradshaw              =  -0.38       76  |   -0.08 1573 |   -0.31 1897 |   -5.87 1907 |  Stetson
1746  Emerie Bohanon            =  -0.39       85  |   +0.13 1355 |   -0.51 2084 |   -3.58 1723 |  Central Ark.
1747  Olivia Brown              =  -0.39      197  |   +0.18 1306 |   -0.57 2129 |  -13.98 2375 |  Wright St.
1748  Linda Amaning             =  -0.39      124  |   -0.33 1784 |   -0.06 1600 |   -5.72 1892 |  Central Ark.
1749  Elise Hill                =  -0.39      143  |   -1.23 2563 |   +0.84  713 |   +4.00 1108 |  SMU
1750  Kodee Williams-Sefo       =  -0.39      142  |   -0.73 2193 |   +0.34 1190 |   +2.49 1221 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Chelsy Singleton          =  -0.40      118  |   -0.78 2234 |   +0.38 1153 |   -8.44 2071 |  A&M-Corpus Christi
1752  Avery Gordon              =  -0.40      138  |   +0.10 1399 |   -0.50 2071 |   +3.78 1130 |  Purdue
1753  Tessa Towers              =  -0.40      231  |   +0.41 1124 |   -0.81 2347 |   -8.39 2063 |  Ball St.
1754  Kylie Diaz                =  -0.40      122  |   -0.03 1521 |   -0.38 1960 |   -0.91 1501 |  UMass Lowell
1755  Joy Madison-Key           =  -0.40      180  |   -0.70 2162 |   +0.30 1225 |   +5.90  972 |  Louisiana Tech
1756  Jailah Pelly              =  -0.40      216  |   +0.44 1093 |   -0.84 2381 |  -15.03 2434 |  Ark.-Pine Bluff
1757  Sarah Owona               =  -0.40      194  |   -0.45 1908 |   +0.04 1510 |   +1.42 1301 |  Chattanooga
1758  JoJo Nworie               =  -0.41      164  |   -0.26 1721 |   -0.14 1708 |  -11.65 2264 |  Pacific
1759  Emma Najjuma              =  -0.41      133  |   -0.34 1803 |   -0.06 1603 |   +1.15 1322 |  Santa Clara
1760  Charia Smith              =  -0.41      259  |   +0.64  946 |   -1.05 2523 |   -2.29 1603 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Niveya Henley             =  -0.41      118  |   +0.43 1108 |   -0.84 2372 |   -9.25 2123 |  Saint Mary's (CA)
1762  Constanza Aravena         =  -0.41      126  |   -0.64 2103 |   +0.24 1298 |   -8.40 2066 |  Valparaiso
1763  Neenah George             =  -0.41      172  |   +0.62  960 |   -1.03 2508 |   -9.95 2163 |  Northern Colo.
1764  Maxine Sutisna            =  -0.41       86  |   +0.67  916 |   -1.08 2548 |   -6.06 1919 |  Cal St. Fullerton
1765  Terryauna Griffin         =  -0.41       80  |   -0.47 1933 |   +0.06 1482 |   -0.80 1493 |  UAB
1766  Olivia Smith              =  -0.41      233  |   -0.03 1532 |   -0.38 1966 |   -2.07 1583 |  IU Indy
1767  Maiesha Washington        =  -0.41      181  |   -0.92 2355 |   +0.51 1021 |   +0.51 1372 |  Missouri St.
1768  Elizabeth Abiara          =  -0.42      156  |   +0.41 1121 |   -0.83 2364 |   +2.91 1184 |  Sacramento St.
1769  Aurelie Vanderstraeten    =  -0.42      151  |   -0.67 2130 |   +0.25 1281 |   -2.25 1601 |  Bowling Green
1770  Dany Diaz                 =  -0.42      127  |   -0.70 2161 |   +0.28 1245 |   -2.56 1634 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Mable Doumbia             =  -0.42      121  |   -0.72 2182 |   +0.30 1222 |   -3.58 1721 |  FIU
1772  Dionne Madjo              =  -0.42      160  |   -0.35 1810 |   -0.07 1617 |   +0.21 1402 |  San Diego St.
1773  Sophia Pearl              =  -0.42      226  |   +0.62  961 |   -1.04 2519 |   +3.98 1110 |  Furman
1774  Yaiza Paredes Diaz        =  -0.42      118  |   +0.09 1414 |   -0.51 2078 |   +5.06 1026 |  Southern Ill.
1775  Taylor Barner             =  -0.42      112  |   -0.04 1539 |   -0.38 1962 |   -3.67 1730 |  Providence
1776  Denver Carlton            =  -0.42      174  |   -0.22 1690 |   -0.20 1762 |   +1.25 1310 |  William & Mary
1777  Kayla Lorenz              =  -0.42      177  |   -0.22 1692 |   -0.20 1759 |  -10.34 2186 |  San Jose St.
1778  Jayla Williams            =  -0.42      117  |   -1.19 2537 |   +0.76  762 |   -4.15 1768 |  Creighton
1779  Myka Perry                =  -0.42      188  |   -0.07 1568 |   -0.35 1939 |   -4.43 1789 |  SFA
1780  Tegan Young               =  -0.42      122  |   -0.12 1600 |   -0.31 1898 |   -3.64 1729 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Casey Vyverman            =  -0.43      172  |   -0.95 2368 |   +0.52 1005 |   -3.11 1677 |  Western Mich.
1782  Cheyanne Kemp             =  -0.43      109  |   -0.20 1678 |   -0.23 1801 |   -3.54 1719 |  Central Ark.
1783  Mia Broom                 =  -0.43      290  |   +0.11 1389 |   -0.54 2108 |   -0.48 1466 |  Columbia
1784  Emma Lizotte              =  -0.43       76  |   -0.71 2173 |   +0.28 1249 |   -4.83 1822 |  Holy Cross
1785  Mary Carden               =  -0.43       87  |   -0.34 1799 |   -0.09 1641 |   -2.30 1605 |  Cincinnati
1786  Kylee Hunt                =  -0.44      242  |   -1.41 2697 |   +0.97  618 |   -2.82 1653 |  ULM
1787  Mylea Monahan             =  -0.44      248  |   -0.91 2348 |   +0.47 1061 |   -5.23 1854 |  Drake
1788  Alexandra Eldredge        =  -0.44      147  |   -1.61 2800 |   +1.17  496 |   +0.37 1390 |  Dartmouth
1789  Chanel Ndi                =  -0.44       97  |   -0.08 1576 |   -0.36 1946 |   -8.41 2067 |  Col. of Charleston
1790  Dagny Slomack             =  -0.44      151  |   +0.01 1482 |   -0.45 2035 |   +5.94  968 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  MG Talle                  =  -0.45      216  |   -0.71 2166 |   +0.26 1266 |   -3.41 1699 |  Dayton
1792  Larissa Hubbard           =  -0.45       78  |   -0.92 2352 |   +0.47 1063 |  -11.02 2228 |  Lamar University
1793  Inieye Oruh               =  -0.45      117  |   -1.04 2430 |   +0.59  927 |   -4.94 1830 |  Seton Hall
1794  Paula Pique               =  -0.45      264  |   -0.31 1769 |   -0.14 1706 |   +0.18 1405 |  Cleveland St.
1795  Melissa Odom              =  -0.45      110  |   -0.27 1726 |   -0.18 1746 |  +10.09  714 |  Florida St.
1796  Payton Dulin              =  -0.46      144  |   -0.15 1634 |   -0.30 1892 |   -8.48 2073 |  Quinnipiac
1797  Rylie Whitehair           =  -0.46      108  |   +0.51 1042 |   -0.97 2462 |  -14.46 2407 |  UTRGV
1798  Rita Nazario              =  -0.46      166  |   +0.01 1487 |   -0.47 2044 |   -8.62 2079 |  CSUN
1799  Ava Marr                  =  -0.46      166  |   -0.38 1834 |   -0.08 1627 |   +3.29 1157 |  Fresno St.
1800  Miya Giles-Jones          =  -0.46      122  |   +0.06 1435 |   -0.52 2093 |  -12.89 2333 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Karissa Antoine           =  -0.46      176  |   +0.18 1303 |   -0.64 2190 |   -1.95 1573 |  Siena
1802  Sarah Taub                =  -0.46       79  |   -1.30 2613 |   +0.83  715 |  -15.56 2458 |  McNeese
1803  Halle Dolliver            =  -0.46      254  |   +0.75  865 |   -1.21 2645 |   -6.79 1971 |  Omaha
1804  Layla Gold                =  -0.47      165  |   -0.40 1864 |   -0.06 1607 |  -12.15 2293 |  Oakland
1805  Maayan Cohen              =  -0.47      164  |   +0.04 1448 |   -0.51 2087 |   +1.22 1314 |  Middle Tenn.
1806  Reagan Jackson            =  -0.47      153  |   -0.54 2004 |   +0.08 1462 |   +0.72 1360 |  Cincinnati
1807  Cherish Haywood           =  -0.47      165  |   -0.52 1982 |   +0.05 1493 |   -4.17 1772 |  Radford
1808  Madison Ohm               =  -0.47      255  |   +0.31 1188 |   -0.77 2328 |   -5.74 1894 |  Marist
1809  Karis Finley              =  -0.47      148  |   -0.73 2201 |   +0.27 1263 |   -4.85 1824 |  Drake
1810  Anna Habra                =  -0.47      183  |   -0.92 2353 |   +0.45 1075 |  -18.19 2580 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Micaela Carter            =  -0.47      268  |   +0.51 1043 |   -0.98 2470 |   -8.20 2046 |  Kansas City
1812  Vanessa Sepulveda         =  -0.47      149  |   -0.63 2090 |   +0.15 1381 |   -6.98 1980 |  Old Dominion
1813  Angel Jones               =  -0.47      212  |   -1.23 2570 |   +0.76  771 |   -2.48 1624 |  Hofstra
1814  Sarah Deng                =  -0.47      170  |   -1.12 2492 |   +0.64  875 |   +5.05 1027 |  LMU (CA)
1815  Trinity Massenberg        =  -0.48      149  |   -0.03 1523 |   -0.45 2033 |   -1.24 1522 |  George Mason
1816  Stephie Salumu            =  -0.48      167  |   -0.97 2387 |   +0.49 1042 |  -14.87 2422 |  Northwestern St.
1817  Sydney-James Desroches    =  -0.48      203  |   -0.97 2389 |   +0.49 1044 |   -0.86 1496 |  ETSU
1818  Jarahle Daniels           =  -0.48      188  |   -0.82 2271 |   +0.34 1187 |   -1.15 1516 |  Bethune-Cookman
1819  Sophia LeGoullon          =  -0.49       83  |   -0.63 2092 |   +0.14 1391 |   -2.41 1619 |  William & Mary
1820  Kamryn Kitchen            =  -0.49      182  |   +0.72  888 |   -1.20 2640 |   -2.63 1638 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Valencia Fontenelle-Posso =  -0.49      234  |   +0.07 1422 |   -0.56 2126 |  -15.04 2435 |  McNeese
1822  Jermesha Frierson         =  -0.49      227  |   -0.85 2295 |   +0.36 1167 |   -1.19 1518 |  Arkansas St.
1823  LAKIARA ALEXANDER         =  -0.49      218  |   -0.08 1572 |   -0.41 1991 |   -9.39 2133 |  Tennessee St.
1824  Noa Lopez Tallon          =  -0.49      162  |   +0.24 1253 |   -0.73 2282 |   -3.60 1726 |  UAlbany
1825  Bailey Barnhard           =  -0.49      268  |   -0.17 1653 |   -0.31 1906 |   -1.24 1521 |  San Diego St.
1826  Alayna Kraus              =  -0.49      167  |   -0.41 1871 |   -0.08 1625 |   -1.41 1535 |  San Diego St.
1827  Carsyn Swaney             =  -0.49      169  |   -0.36 1812 |   -0.14 1703 |   -3.45 1707 |  Middle Tenn.
1828  Alex Newson               =  -0.50      190  |   -0.01 1507 |   -0.49 2057 |   +3.08 1164 |  Rhode Island
1829  Rose Azmoudeh             =  -0.50      199  |   +0.04 1450 |   -0.54 2114 |   -4.80 1818 |  Boston U.
1830  Leyocha Marigney          =  -0.50      118  |   -0.82 2267 |   +0.32 1203 |   -5.81 1903 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Rubi Gray                 =  -0.50      165  |   -0.60 2061 |   +0.10 1438 |   +3.04 1169 |  Fresno St.
1832  Kayanna Cox               =  -0.50      172  |   +0.14 1343 |   -0.64 2184 |  -10.09 2173 |  UIW
1833  Jayda Holiman             =  -0.50       77  |   -0.15 1631 |   -0.35 1938 |  -12.79 2331 |  East Carolina
1834  Quinn Eubank              =  -0.50      288  |   -0.38 1832 |   -0.13 1693 |   -9.54 2145 |  Belmont
1835  Klarissa Goode            =  -0.51      105  |   +0.29 1199 |   -0.80 2337 |   -4.80 1817 |  Binghamton
1836  Sam Wills                 =  -0.51      106  |   -0.18 1655 |   -0.33 1921 |   -4.76 1815 |  Harvard
1837  Madilyn Dogs              =  -0.51      177  |   -1.18 2535 |   +0.68  844 |   +0.01 1429 |  NJIT
1838  Keelie O'Hollaren         =  -0.51      261  |   -0.39 1855 |   -0.12 1675 |   -0.80 1492 |  Air Force
1839  Madyson Elliott           =  -0.51       95  |   -0.42 1876 |   -0.09 1649 |   -9.56 2146 |  Kennesaw St.
1840  Peyton Hoblock            =  -0.51       99  |   -0.80 2256 |   +0.29 1238 |   +0.02 1426 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Lexi Blue                 =  -0.52      230  |   +0.58  989 |   -1.10 2561 |   +0.35 1391 |  Northwestern
1842  Alisha Murray             =  -0.52      155  |   -1.03 2422 |   +0.51 1018 |  -13.43 2363 |  Alabama A&M
1843  Alex Covill               =  -0.52      163  |   -0.63 2095 |   +0.11 1426 |   -8.83 2090 |  Washington St.
1844  Jaida Mcdonald            =  -0.52      137  |   -1.10 2472 |   +0.58  946 |   -8.29 2055 |  Old Dominion
1845  Sini Luukkonen            =  -0.52      211  |   -0.03 1530 |   -0.49 2059 |   -5.90 1911 |  Kent St.
1846  London Harvey             =  -0.52      147  |   -1.11 2484 |   +0.59  934 |   -6.07 1921 |  Longwood
1847  Zeynep Ozel               =  -0.52      190  |   -0.66 2126 |   +0.14 1393 |   +0.37 1389 |  Dartmouth
1848  Markayla Holland          =  -0.53      246  |   -1.02 2412 |   +0.49 1039 |   -3.84 1746 |  Ga. Southern
1849  MELONEY.THAMES            =  -0.53      165  |   +0.03 1464 |   -0.56 2122 |   +5.84  978 |  Southern Miss.
1850  Deborah Ogayemi           =  -0.53      169  |   -1.02 2411 |   +0.48 1050 |   -2.25 1602 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Makayla Jackson           =  -0.53      280  |   -0.73 2191 |   +0.19 1340 |   -6.35 1935 |  Detroit Mercy
1852  Elizabeth Lavoie          =  -0.54       93  |   -0.04 1537 |   -0.50 2068 |   -0.71 1485 |  New Hampshire
1853  Tiani Ellison             =  -0.54      124  |   -0.13 1612 |   -0.40 1987 |   -7.41 2003 |  Central Ark.
1854  Aaryn Battle              =  -0.54      214  |   -1.40 2688 |   +0.86  694 |   -9.09 2106 |  Hampton
1855  Asa Wolfram               =  -0.54      124  |   -0.74 2208 |   +0.19 1337 |   -1.29 1527 |  Idaho St.
1856  Nadia Bernard             =  -0.55      131  |   -0.32 1776 |   -0.23 1794 |   -9.14 2112 |  CSUN
1857  Paula Lopez               =  -0.55      316  |   -0.01 1505 |   -0.54 2107 |   -4.95 1833 |  Detroit Mercy
1858  Cloe Vecina               =  -0.55      228  |   +0.04 1459 |   -0.58 2145 |   -1.82 1567 |  Yale
1859  Vivian Onugha             =  -0.55      126  |   -0.93 2356 |   +0.38 1151 |   -8.26 2052 |  Fla. Atlantic
1860  Brianna Hill              =  -0.55      102  |   -1.07 2453 |   +0.52 1012 |  -17.48 2557 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Aniya Hubbard             =  -0.55      234  |   -0.19 1665 |   -0.36 1949 |  -10.48 2194 |  Troy
1862  Kate Holmquist            =  -0.55       86  |   -0.77 2227 |   +0.22 1320 |   -8.47 2072 |  Montana
1863  Ari Turla                 =  -0.55       95  |   +0.15 1330 |   -0.70 2246 |   -8.76 2086 |  FGCU
1864  Jasmine Fearne            =  -0.56      124  |   +0.73  877 |   -1.29 2687 |  -10.98 2227 |  Wright St.
1865  Claudia Fiel              =  -0.56      207  |   -1.04 2435 |   +0.48 1048 |   +0.08 1417 |  Iona
1866  Aoibhe Gormley            =  -0.56      146  |   +0.00 1490 |   -0.57 2131 |   -4.21 1773 |  Boston U.
1867  Antil Snoddy              =  -0.56       94  |   -0.45 1918 |   -0.11 1666 |   +1.50 1296 |  Missouri St.
1868  Giselle Grant             =  -0.57      138  |   -1.29 2611 |   +0.73  802 |   -4.70 1810 |  Iona
1869  Danielle Cameron          =  -0.57      220  |   -0.03 1527 |   -0.54 2111 |   +0.01 1428 |  Youngstown St.
1870  Allison Schwertner        =  -0.57      162  |   +0.15 1321 |   -0.72 2273 |   -5.14 1846 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Tatum Brown               =  -0.57      138  |   +0.38 1138 |   -0.96 2455 |   -7.82 2028 |  Jacksonville
1872  Da'Naya Ross              =  -0.57      249  |   +0.27 1222 |   -0.84 2380 |  -10.79 2212 |  Grambling
1873  Malaya Jones              =  -0.57      289  |   -1.17 2524 |   +0.59  928 |   -2.16 1593 |  Louisiana
1874  Justus Fitzgerald         =  -0.58      110  |   -0.74 2209 |   +0.16 1370 |   -7.83 2032 |  Hampton
1875  Kearra Jones              =  -0.58      161  |   -0.68 2142 |   +0.10 1435 |   -3.60 1725 |  Howard
1876  Lexi Carlsen              =  -0.58      171  |   +0.64  942 |   -1.22 2649 |   -7.65 2021 |  Drake
1877  Summer Faleafa            =  -0.58      191  |   -0.71 2168 |   +0.13 1405 |   -1.75 1557 |  ULM
1878  Maria Anais Rodriguez     =  -0.58      167  |   -1.10 2480 |   +0.53 1004 |   +0.41 1386 |  Xavier
1879  Ava Markowski             =  -0.58      198  |   -0.35 1808 |   -0.23 1804 |   -7.07 1986 |  Omaha
1880  Isabella Miljkovic        =  -0.58       82  |   -0.50 1966 |   -0.08 1626 |   -5.31 1859 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Sahnya Jah                =  -0.59      155  |   -0.53 1984 |   -0.06 1604 |   -3.07 1675 |  Cincinnati
1882  Shyla Montgomery          =  -0.59      237  |   -1.40 2685 |   +0.81  730 |   +0.03 1423 |  UAlbany
1883  Jaelynn Housey            =  -0.59      210  |   -0.66 2116 |   +0.07 1469 |   -6.61 1954 |  Fla. Atlantic
1884  Meghan Murray             =  -0.59      177  |   +0.61  974 |   -1.20 2636 |   -0.18 1443 |  Robert Morris
1885  Charish Thompson          =  -0.59      160  |   -0.74 2213 |   +0.15 1384 |   -3.32 1691 |  Charlotte
1886  Tayla Barros              =  -0.59      163  |   -0.90 2337 |   +0.31 1214 |  -10.89 2220 |  Troy
1887  Maren Schmotzer           =  -0.59      159  |   -0.90 2339 |   +0.31 1209 |  -11.62 2263 |  UNI
1888  Kailah Correa             =  -0.59      117  |   -0.73 2194 |   +0.13 1403 |   +2.10 1249 |  Monmouth
1889  Roge'Ne' Hillard          =  -0.60       80  |   -1.04 2428 |   +0.44 1083 |  -12.16 2294 |  ULM
1890  Sa'Mahn Johnson           =  -0.60      185  |   +0.58  987 |   -1.18 2623 |   -4.80 1819 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Anya George               =  -0.60      189  |   -1.33 2632 |   +0.73  803 |  -19.09 2627 |  Coppin St.
1892  Kayden Clark              =  -0.61      164  |   +0.34 1169 |   -0.95 2450 |  -13.45 2364 |  Le Moyne
1893  Peyton Bradley            =  -0.61      156  |   -0.15 1635 |   -0.45 2029 |   -2.37 1614 |  UAB
1894  Mackenzie Blackford       =  -0.61      224  |   -0.63 2094 |   +0.02 1525 |   -1.99 1575 |  Robert Morris
1895  Gianna Angiolet           =  -0.61      146  |   -0.73 2195 |   +0.12 1417 |  -15.45 2451 |  UTRGV
1896  Oralye Kiefer             =  -0.61      183  |   -0.32 1778 |   -0.29 1878 |   -6.36 1936 |  Sacred Heart
1897  Breah Franks              =  -0.62       80  |   -0.68 2137 |   +0.06 1484 |  -12.11 2287 |  Queens (NC)
1898  Amiyah Buchanan           =  -0.62      160  |   +0.15 1322 |   -0.77 2318 |  -14.31 2396 |  Southern Ind.
1899  Brooklyn Vaughn           =  -0.62      234  |   +0.21 1280 |   -0.82 2360 |   -6.16 1927 |  Loyola Chicago
1900  Noelle Anthon             =  -0.62       82  |   -0.58 2039 |   -0.04 1579 |   +0.43 1381 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Olivia Flynn              =  -0.62      155  |   +0.43 1110 |   -1.05 2524 |   -1.55 1549 |  IU Indy
1902  Avani Tella               =  -0.62      124  |   -1.64 2815 |   +1.02  584 |   -2.00 1576 |  Mercer
1903  Addison Godby             =  -0.62      191  |   -1.35 2658 |   +0.73  799 |  -13.13 2347 |  Stetson
1904  Sofia Moschen             =  -0.62       76  |   -0.81 2260 |   +0.19 1341 |  -17.25 2544 |  Stetson
1905  Cora Olsen                =  -0.62      147  |   -1.01 2404 |   +0.38 1149 |   -6.38 1937 |  Omaha
1906  Anaya Karriem             =  -0.62      138  |   -0.62 2084 |   -0.00 1545 |  -14.28 2395 |  N.C. A&T
1907  Deborah Orianegbena       =  -0.63      232  |   +0.54 1018 |   -1.17 2614 |   -5.77 1899 |  South Alabama
1908  Maria Serrano             =  -0.63      105  |   -0.86 2297 |   +0.22 1314 |  -19.35 2639 |  Evansville
1909  Carrington Jones          =  -0.63      237  |   +0.31 1187 |   -0.94 2442 |  -16.63 2512 |  Southeast Mo. St.
1910  Keke Butler               =  -0.63      152  |   -1.07 2451 |   +0.43 1089 |   -8.06 2041 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Chloe Escanillas          =  -0.63      149  |   +0.52 1029 |   -1.15 2601 |   -6.46 1940 |  Marist
1912  Nicole Melious            =  -0.63      326  |   +0.61  971 |   -1.25 2665 |   +0.17 1410 |  Siena
1913  Cameron McNamara          =  -0.63      199  |   -0.57 2032 |   -0.06 1608 |   +2.93 1183 |  Bryant
1914  Mirembe Twehamye Montanan =  -0.64      203  |   +0.69  903 |   -1.33 2699 |  -17.27 2546 |  Utah St.
1915  Mia Hammonds              =  -0.64      174  |   -0.36 1817 |   -0.28 1863 |   -1.03 1509 |  UTSA
1916  Molly Joyce               =  -0.64      260  |   -0.68 2144 |   +0.04 1509 |   +2.87 1188 |  South Dakota
1917  Anaya Harris              =  -0.64      129  |   -0.11 1596 |   -0.53 2097 |   -5.84 1905 |  Marshall
1918  Kennedy Lee               =  -0.64      172  |   -1.06 2442 |   +0.41 1107 |   -2.52 1628 |  San Diego St.
1919  Laniah Davis              =  -0.64      114  |   -0.87 2312 |   +0.23 1309 |   -7.29 1996 |  NIU
1920  Alli Carlson              =  -0.64      207  |   -1.84 2878 |   +1.20  475 |   -3.89 1751 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Maddie Fitzpatrick        =  -0.64      304  |   -0.56 2024 |   -0.08 1630 |   -7.18 1991 |  Maine
1922  McKenna Johnson           =  -0.65       89  |   -0.72 2185 |   +0.07 1465 |   -6.69 1963 |  North Dakota St.
1923  Skyler Walker             =  -0.65      115  |   -1.13 2499 |   +0.48 1049 |  -15.92 2482 |  Stonehill
1924  Jasmine Davis             =  -0.65      204  |   -0.51 1977 |   -0.14 1700 |  -17.00 2526 |  Ark.-Pine Bluff
1925  Charlotte Abraham         =  -0.65      191  |   -0.34 1795 |   -0.31 1899 |   -8.18 2045 |  Washington St.
1926  Hannah Coons              =  -0.65      119  |   +0.97  703 |   -1.63 2833 |  -19.21 2631 |  Oral Roberts
1927  Jocelyne Grier            =  -0.65      348  |   -0.44 1899 |   -0.21 1776 |   -0.16 1442 |  Boston College
1928  Mariah Sain               =  -0.66      237  |   -0.15 1625 |   -0.51 2082 |   -3.02 1668 |  Charlotte
1929  Mildred Dibua             =  -0.66      201  |   -0.55 2012 |   -0.11 1663 |   -6.55 1948 |  East Carolina
1930  Abby Duchscherer          =  -0.66       80  |   -0.00 1499 |   -0.66 2200 |  -11.65 2265 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Maya Thompson             =  -0.66      105  |   +1.44  462 |   -2.10 2943 |   -9.05 2104 |  New Mexico
1932  Jasmine Nivar             =  -0.67      134  |   -1.18 2528 |   +0.51 1019 |   +7.12  900 |  Florida St.
1933  Maria Messling            =  -0.67      149  |   -0.31 1766 |   -0.36 1940 |   -2.80 1650 |  Western Ill.
1934  Sira Diarra               =  -0.67       85  |   -0.88 2321 |   +0.21 1322 |   -2.60 1636 |  Robert Morris
1935  Zoey Rixter               =  -0.67      164  |   -1.20 2550 |   +0.53  989 |  -10.32 2184 |  Hampton
1936  Sravya Janapati           =  -0.67      149  |   -0.42 1875 |   -0.26 1834 |   -6.51 1945 |  Brown
1937  Maddie Rice               =  -0.67      189  |   +0.15 1328 |   -0.82 2357 |   +1.84 1273 |  UMass Lowell
1938  Ella Kreuzer              =  -0.67      190  |   +0.08 1420 |   -0.75 2304 |   -2.93 1660 |  Bucknell
1939  Wilma Tuomi               =  -0.68      198  |   -0.98 2390 |   +0.29 1230 |   -2.88 1655 |  Iona
1940  MD Ntambue                =  -0.68      271  |   -0.62 2079 |   -0.06 1609 |   -6.67 1961 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Nuria Ausaverri           =  -0.68      104  |   +0.18 1301 |   -0.87 2397 |   -0.70 1484 |  Boston College
1942  KK Brodie                 =  -0.68      206  |   -0.91 2346 |   +0.23 1305 |  -11.46 2259 |  Belmont
1943  Gabby Scott               =  -0.69       90  |   +0.56 1005 |   -1.24 2663 |   -1.38 1533 |  UMBC
1944  Caitlyn Jones             =  -0.69      399  |   +0.47 1076 |   -1.16 2602 |   +4.39 1077 |  UCF
1945  Aisha Dabo                =  -0.69      116  |   -0.57 2029 |   -0.12 1684 |   -4.85 1826 |  Drexel
1946  Nia Coleman               =  -0.69      253  |   +0.27 1220 |   -0.96 2460 |  -11.89 2283 |  West Florida
1947  Hannah Moss               =  -0.69      125  |   -0.24 1708 |   -0.45 2031 |   +1.88 1270 |  Western Caro.
1948  Audrey Shields            =  -0.69      136  |   -0.45 1915 |   -0.24 1815 |   -5.08 1842 |  Providence
1949  Ineivi Plata              =  -0.70      209  |   -0.42 1879 |   -0.28 1857 |  -17.74 2569 |  Saint Peter's
1950  Kaylin Jackson            =  -0.70      132  |   -1.47 2726 |   +0.77  752 |   +4.00 1107 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Amy Kurkowski             =  -0.70      173  |   -0.70 2155 |   -0.00 1548 |  -10.23 2179 |  North Ala.
1952  Nora Arozena              =  -0.70       77  |   -1.41 2699 |   +0.71  817 |   -5.61 1881 |  Boston College
1953  Ava Card                  =  -0.70      107  |   +0.13 1352 |   -0.83 2365 |   +0.41 1383 |  Chattanooga
1954  Nya Burns                 =  -0.70      186  |   -0.74 2214 |   +0.04 1512 |   -1.27 1526 |  UAB
1955  SAMIAH.PUCKETT            =  -0.70       99  |   -0.48 1945 |   -0.23 1795 |  -10.70 2203 |  South Carolina St.
1956  Cristina Sánchez Cerqueir =  -0.71      188  |   -1.00 2403 |   +0.30 1227 |  -12.17 2296 |  San Jose St.
1957  Morgan Borgstadt          =  -0.71      196  |   -1.89 2887 |   +1.18  484 |  -11.17 2238 |  UIW
1958  Destiny Macharia          =  -0.71       95  |   -0.26 1722 |   -0.45 2023 |  +12.08  631 |  Butler
1959  Sophia Loden              =  -0.71      193  |   +0.09 1412 |   -0.80 2341 |  -15.32 2445 |  Southern Ind.
1960  Taylor Derkack            =  -0.71      113  |   -0.05 1542 |   -0.67 2212 |   -8.40 2064 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Alma Rashelbach           =  -0.71      107  |   -1.33 2635 |   +0.61  909 |  -23.17 2760 |  Northern Ky.
1962  Izzy Pugh                 =  -0.72      186  |   -0.06 1555 |   -0.66 2205 |   -5.42 1868 |  Milwaukee
1963  Taylor Spencer            =  -0.72       77  |   -0.09 1578 |   -0.63 2176 |   -5.43 1869 |  Sam Houston
1964  Helen Holley              =  -0.72      146  |   -0.13 1615 |   -0.59 2150 |  -13.35 2358 |  Ball St.
1965  Rita Gomes                =  -0.72       98  |   -0.03 1519 |   -0.70 2239 |   -8.89 2096 |  Milwaukee
1966  Colleena Bryant           =  -0.73      125  |   +0.85  786 |   -1.58 2814 |   -7.37 2001 |  Detroit Mercy
1967  Jamiria Jones             =  -0.73      181  |   -0.79 2241 |   +0.06 1487 |   -4.65 1805 |  Ga. Southern
1968  Genevive Wedemeyer        =  -0.73      169  |   -0.54 1994 |   -0.19 1752 |   +1.86 1271 |  Bryant
1969  Abbie Boutilier           =  -0.73      175  |   -2.07 2923 |   +1.34  405 |  -17.10 2533 |  Eastern Ill.
1970  Colleen Phiri             =  -0.73      226  |   -0.80 2255 |   +0.07 1473 |   -5.58 1878 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Mikayla Johnson           =  -0.73      105  |   -0.46 1923 |   -0.27 1855 |   +4.56 1063 |  UCF
1972  Jada Mills                =  -0.73      127  |   -0.93 2358 |   +0.19 1336 |  -17.92 2575 |  Saint Peter's
1973  Taylor Ross               =  -0.74      121  |   +0.49 1064 |   -1.23 2652 |   -3.52 1718 |  UTSA
1974  Esther Kursite            =  -0.74      149  |   -0.83 2278 |   +0.09 1452 |   -5.82 1904 |  South Alabama
1975  Myah Hazelton             =  -0.74      114  |   -1.64 2812 |   +0.90  660 |   +9.84  728 |  Rice
1976  Kendall Barnes            =  -0.74      101  |   -0.29 1741 |   -0.45 2028 |   -7.18 1990 |  Milwaukee
1977  Paris Lauro               =  -0.74       96  |   +0.43 1101 |   -1.18 2621 |   -1.25 1523 |  Weber St.
1978  Alexica Murphy            =  -0.74      150  |   +0.28 1203 |   -1.03 2504 |  -10.70 2205 |  South Carolina St.
1979  Briana Rivera             =  -0.75      220  |   -0.80 2254 |   +0.05 1498 |  -12.32 2301 |  Samford
1980  Emma Deste                =  -0.75       98  |   -1.01 2409 |   +0.26 1264 |  -19.12 2628 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Anilys Rolon              =  -0.75      172  |   -0.67 2129 |   -0.09 1632 |   -5.70 1891 |  Col. of Charleston
1982  Angela Le Faou            =  -0.75      156  |   -0.05 1545 |   -0.71 2253 |   -8.43 2070 |  Loyola Chicago
1983  Maddie Heiss              =  -0.75      244  |   -0.03 1522 |   -0.73 2281 |  -10.03 2168 |  Wofford
1984  Rissi Smith               =  -0.75       87  |   +0.11 1378 |   -0.87 2400 |  -18.41 2594 |  Stonehill
1985  Sophia Dignadice          =  -0.75       91  |   +0.43 1111 |   -1.18 2624 |  -12.30 2300 |  CSUN
1986  Carla Ramirez             =  -0.76      281  |   -0.66 2118 |   -0.10 1651 |   -8.24 2049 |  New Haven
1987  Alexis Riggs              =  -0.76      129  |   -0.54 2002 |   -0.21 1777 |   -2.65 1641 |  VCU
1988  Kasey Bretones            =  -0.76      228  |   +0.35 1157 |   -1.11 2567 |   -6.12 1923 |  Marist
1989  Maeva Fotsa               =  -0.76       86  |   -0.02 1516 |   -0.74 2293 |   -7.50 2010 |  Robert Morris
1990  Jada Cook                 =  -0.76      129  |   +0.11 1375 |   -0.87 2405 |   +0.04 1422 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Kylie Marshall            =  -0.76      142  |   -1.01 2406 |   +0.25 1286 |   +5.11 1022 |  Southern Miss.
1992  Ellery Minch              =  -0.76       82  |   -0.21 1685 |   -0.55 2120 |   -8.29 2054 |  Western Ky.
1993  Sophi Hutchison           =  -0.76       90  |   -1.16 2518 |   +0.40 1130 |   -9.08 2105 |  La Salle
1994  Fantasia James            =  -0.76      146  |   -1.48 2729 |   +0.71  811 |   -9.38 2130 |  FIU
1995  Brynna Pukis              =  -0.76      122  |   -1.50 2739 |   +0.74  797 |   +0.59 1366 |  Idaho
1996  Averie Harding            =  -0.77      141  |   -0.39 1852 |   -0.37 1956 |   -0.37 1458 |  New Hampshire
1997  Shelcie LeBlanc           =  -0.77      114  |   -0.59 2049 |   -0.17 1731 |   -5.64 1883 |  Nicholls
1998  Lilli Barnes              =  -0.77      261  |   +0.43 1100 |   -1.20 2638 |   -9.62 2148 |  Ball St.
1999  Kelsey Langston           =  -0.77      202  |   -1.27 2598 |   +0.51 1022 |   -9.72 2151 |  Cornell
2000  Dani Guedet               =  -0.77      168  |   +0.49 1067 |   -1.25 2667 |  -10.45 2192 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Camri Hobbs               =  -0.77      124  |   -0.28 1734 |   -0.49 2064 |   +3.02 1171 |  Western Caro.
2002  Tia Bryant                =  -0.77       83  |   -0.02 1514 |   -0.75 2306 |  -17.78 2570 |  Gardner-Webb
2003  Gabriella Morales         =  -0.77      114  |   -0.56 2018 |   -0.21 1775 |  -10.83 2214 |  Jacksonville St.
2004  Julia Hall                =  -0.77      201  |   +0.41 1127 |   -1.18 2622 |   -3.38 1696 |  IU Indy
2005  Kali Barrett              =  -0.78       78  |   -1.32 2627 |   +0.54  987 |   -1.32 1530 |  Cincinnati
2006  Mari Milton               =  -0.78      282  |   -1.01 2407 |   +0.23 1312 |   -4.53 1798 |  Wichita St.
2007  Erica Carr                =  -0.78      157  |   -0.07 1566 |   -0.72 2265 |  -16.15 2494 |  Northwestern St.
2008  Amany Lopez               =  -0.78       80  |   -0.63 2096 |   -0.15 1718 |  -14.26 2394 |  UNC Asheville
2009  Meghan Gentile            =  -0.78      206  |   +0.73  879 |   -1.52 2785 |   -1.33 1532 |  West Ga.
2010  Bailey Breen              =  -0.79      110  |   -0.64 2101 |   -0.15 1712 |  -15.14 2439 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jada Leonard              =  -0.79      128  |   -0.96 2377 |   +0.17 1359 |   -2.49 1626 |  Youngstown St.
2012  Elyse MacDonough          =  -0.79      189  |   -0.51 1969 |   -0.28 1864 |   -0.65 1479 |  St. Bonaventure
2013  Alanna Neale              =  -0.79      262  |   +0.01 1481 |   -0.80 2342 |   -2.19 1598 |  Seattle U
2014  Cam Ward                  =  -0.79      170  |   +0.53 1024 |   -1.32 2697 |  -10.05 2170 |  Jacksonville St.
2015  Allie Roden               =  -0.79       83  |   +0.02 1474 |   -0.81 2349 |   +2.78 1194 |  Colorado St.
2016  Jenna Cook                =  -0.79       81  |   -0.48 1943 |   -0.32 1907 |  -14.24 2392 |  Central Ark.
2017  Kayla Cleaveland          =  -0.79      260  |   -0.68 2141 |   -0.12 1673 |   -4.13 1767 |  Ga. Southern
2018  Mimi Moon                 =  -0.80       80  |   -0.61 2069 |   -0.19 1747 |  -11.03 2229 |  Cal St. Fullerton
2019  Marley Long               =  -0.80      134  |   -0.29 1739 |   -0.51 2083 |   -3.02 1669 |  William & Mary
2020  Amiyah Donaldson          =  -0.80      114  |   -1.44 2714 |   +0.64  872 |   -8.89 2097 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Sara Barhoum              =  -0.80      173  |   +0.12 1374 |   -0.92 2430 |  -12.73 2324 |  Portland St.
2022  Belle Bramer              =  -0.80       79  |   -0.36 1813 |   -0.45 2025 |  -10.68 2202 |  Lehigh
2023  Mia Gaines                =  -0.81       81  |   -0.88 2322 |   +0.08 1463 |   -4.72 1814 |  Southern Ill.
2024  Sofia Vitucci             =  -0.81      228  |   +0.61  976 |   -1.41 2741 |   -5.05 1839 |  Canisius
2025  Jessie Joaquim            =  -0.81      205  |   -1.10 2479 |   +0.29 1232 |  -12.94 2338 |  Akron
2026  Nalyce Dudley             =  -0.81      227  |   -1.46 2717 |   +0.65  865 |   -8.83 2091 |  Sacred Heart
2027  Malia Tharpe              =  -0.81       95  |   +0.12 1356 |   -0.93 2440 |   -4.94 1832 |  FIU
2028  Audrey Bhesania           =  -0.81      116  |   -0.94 2363 |   +0.13 1402 |  -10.49 2195 |  Saint Mary's (CA)
2029  Tracey Bershers           =  -0.81      139  |   -0.46 1926 |   -0.35 1936 |  -10.50 2196 |  Kennesaw St.
2030  Jasmine Mckay             =  -0.81      198  |   -0.87 2309 |   +0.06 1490 |  -11.29 2248 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Audreonia Benson          =  -0.81      143  |   -1.83 2871 |   +1.01  590 |   -4.58 1803 |  Arkansas St.
2032  Ashlynn Chlarson          =  -0.81      118  |   -0.31 1768 |   -0.50 2074 |   -2.54 1631 |  Grand Canyon
2033  Elyse Mitchell            =  -0.82      113  |   -0.80 2258 |   -0.01 1554 |  -15.33 2446 |  CSU Bakersfield
2034  Skylar Durley             =  -0.82      147  |   -0.19 1667 |   -0.63 2174 |  -12.58 2315 |  Penn St.
2035  Olivia Stephens           =  -0.82       78  |   -0.02 1513 |   -0.80 2344 |   -7.03 1984 |  Utah Valley
2036  Destinee Salgado          =  -0.82       90  |   -0.05 1549 |   -0.77 2325 |   -5.80 1902 |  Charlotte
2037  Lexi Sepulveda            =  -0.83      165  |   -0.48 1950 |   -0.34 1935 |  -14.57 2410 |  Southern Ind.
2038  Dianna Blake              =  -0.83      112  |   -0.95 2373 |   +0.13 1407 |  -24.01 2784 |  N.C. Central
2039  Indya Davis               =  -0.83      188  |   -1.13 2497 |   +0.30 1220 |  -23.68 2773 |  Central Mich.
2040  Lucia Moreno              =  -0.83       87  |   -0.61 2067 |   -0.22 1791 |  -16.78 2518 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Isa Grant                 =  -0.83      109  |   +0.61  977 |   -1.44 2751 |   -9.21 2120 |  Navy
2042  Sarah Miller              =  -0.83      131  |   -1.31 2623 |   +0.48 1051 |   -2.10 1586 |  UC Irvine
2043  Takeira Ramey             =  -0.83      123  |   -1.07 2452 |   +0.23 1304 |   -3.68 1732 |  Loyola Maryland
2044  Kelyn Johnson             =  -0.84       90  |   -0.84 2284 |   +0.00 1544 |  -18.58 2605 |  Evansville
2045  Jenna Twedt               =  -0.84      164  |   +0.30 1195 |   -1.13 2588 |  -16.58 2510 |  UNI
2046  Mame Kane                 =  -0.84      127  |   -1.13 2500 |   +0.30 1228 |  -29.78 2912 |  Texas Southern
2047  Ayianna Johnson           =  -0.84      132  |   -0.35 1807 |   -0.49 2065 |   +5.31 1007 |  Arkansas
2048  Shakirah Edwards          =  -0.84      191  |   -1.30 2615 |   +0.45 1074 |  -12.98 2341 |  Troy
2049  Lili Harrison             =  -0.84       80  |   -1.13 2498 |   +0.29 1242 |   -9.51 2142 |  Wichita St.
2050  Justine Henry             =  -0.85      282  |   +0.71  892 |   -1.56 2803 |   -6.77 1969 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Haya Abdel Aal            =  -0.85       92  |   -0.72 2189 |   -0.12 1683 |  -22.28 2729 |  Bellarmine
2052  Catherine Gilwee          =  -0.85      286  |   +1.26  553 |   -2.11 2946 |   -2.39 1617 |  Vermont
2053  Nora Ezike                =  -0.85      278  |   +0.13 1345 |   -0.98 2472 |   -6.65 1958 |  Stanford
2054  Mahaila Harrison          =  -0.85      214  |   +0.49 1061 |   -1.34 2705 |  -10.92 2223 |  Nevada
2055  Tabi Clark                =  -0.85      105  |   -1.38 2676 |   +0.53  990 |   -5.02 1836 |  Utah Valley
2056  Mya Zaccagnini            =  -0.85      101  |   +0.99  692 |   -1.84 2880 |  -15.55 2457 |  Iona
2057  MORGAN.COCHRAN            =  -0.85       98  |   -1.81 2867 |   +0.96  626 |   -9.42 2135 |  South Carolina St.
2058  Kyaija Stewart            =  -0.86      101  |   -0.60 2060 |   -0.26 1835 |  -15.74 2468 |  Presbyterian
2059  Leila Nunez               =  -0.86      271  |   -0.57 2031 |   -0.28 1866 |  -10.88 2217 |  LIU
2060  Jaety Mandaquit           =  -0.86       82  |   -0.56 2017 |   -0.30 1890 |   -0.91 1499 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Mylee Stiefel             =  -0.86       82  |   -1.48 2732 |   +0.62  896 |   -9.11 2109 |  Western Ill.
2062  Dora Kastl                =  -0.86      119  |   +0.04 1452 |   -0.90 2422 |   -5.02 1837 |  Yale
2063  Abigail Holtman           =  -0.86      212  |   -0.79 2248 |   -0.07 1613 |   -2.33 1610 |  Mercer
2064  Jade Clack                =  -0.86      172  |   -0.54 2003 |   -0.32 1908 |   +8.83  777 |  Tulsa
2065  Emilie Beggs              =  -0.86       99  |   +0.51 1044 |   -1.37 2718 |   +0.41 1384 |  San Francisco
2066  Jessica Wangolo           =  -0.86      104  |   -0.33 1792 |   -0.53 2101 |  -15.93 2483 |  Le Moyne
2067  Katelyn Field             =  -0.87       76  |   -0.34 1802 |   -0.52 2095 |   -1.11 1514 |  Oregon St.
2068  Jana Falsdottir           =  -0.87      193  |   -0.16 1638 |   -0.71 2260 |   -8.53 2076 |  Cal St. Fullerton
2069  Mary-Kate Tshibuabua      =  -0.87      220  |   +0.20 1285 |   -1.07 2538 |   -0.39 1461 |  George Mason
2070  Meegan Fahy               =  -0.87      197  |   -0.45 1913 |   -0.42 2003 |   -4.47 1792 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Hildur Gunnsteinsdóttir   =  -0.87      159  |   -0.71 2165 |   -0.17 1724 |   -6.22 1932 |  Boston U.
2072  Kylie Morris              =  -0.87      135  |   -0.66 2123 |   -0.21 1774 |  -11.32 2251 |  LIU
2073  Zia-Daye Anderson         =  -0.88      227  |   +0.74  868 |   -1.62 2827 |   -0.71 1486 |  Boise St.
2074  Tiana Thompson            =  -0.88      214  |   -0.10 1590 |   -0.77 2329 |   -7.53 2012 |  La Salle
2075  Jayci Allen               =  -0.88      222  |   +0.92  739 |   -1.80 2872 |   +1.62 1288 |  Indiana St.
2076  Carly Sweazie             =  -0.88       92  |   -0.75 2221 |   -0.13 1691 |   -5.08 1843 |  NJIT
2077  Laynee Torres-Kahapea     =  -0.88      265  |   -0.36 1820 |   -0.52 2094 |  -12.59 2317 |  Portland St.
2078  Ella Wedin                =  -0.88      114  |   -0.65 2106 |   -0.24 1806 |  -11.24 2241 |  Saint Mary's (CA)
2079  Jadyn Fife                =  -0.88      172  |   -0.55 2009 |   -0.33 1923 |   -6.15 1926 |  East Texas A&M
2080  Britiya Curtis            =  -0.88      264  |   -0.90 2333 |   +0.01 1533 |   -5.22 1852 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Marckalia Celestine       =  -0.88       85  |   -0.75 2220 |   -0.13 1698 |   -9.56 2147 |  North Ala.
2082  Bailey Tabeling           =  -0.89      155  |   +0.04 1458 |   -0.92 2435 |   -6.98 1979 |  Ohio
2083  Alex Pirog                =  -0.89      107  |   -0.82 2264 |   -0.07 1618 |  -13.06 2346 |  Northern Colo.
2084  Savannah McGowan          =  -0.89       93  |   -0.56 2023 |   -0.33 1920 |   -7.02 1981 |  St. Thomas (MN)
2085  Jade Rucker               =  -0.89      101  |   -1.52 2748 |   +0.62  900 |   +2.67 1200 |  Austin Peay
2086  Victoria Rivera           =  -0.90      209  |   -1.08 2463 |   +0.18 1346 |  -11.27 2245 |  Pacific
2087  Lucia Navarro             =  -0.90      111  |   -0.86 2304 |   -0.03 1574 |  -15.68 2464 |  Tarleton St.
2088  Ari Mason                 =  -0.90       78  |   -1.02 2413 |   +0.12 1416 |  -21.49 2708 |  LSU New Orleans
2089  Shariah Baynes            =  -0.90      179  |   -0.70 2159 |   -0.20 1757 |   +0.95 1343 |  UMBC
2090  Denver Anderson           =  -0.90      136  |   -1.57 2779 |   +0.66  853 |   -5.42 1867 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Na-kyah Williams          =  -0.91      168  |   -1.32 2628 |   +0.41 1116 |  -10.40 2188 |  Central Conn. St.
2092  Hayden Kaut               =  -0.91      101  |   +0.25 1234 |   -1.16 2605 |   -9.11 2110 |  Montana
2093  Drew Alexander            =  -0.91       78  |   -0.53 1991 |   -0.38 1964 |  -22.11 2722 |  N.C. A&T
2094  Ruth Banjoko              =  -0.91      160  |   +0.13 1353 |   -1.04 2515 |  -19.02 2626 |  Ark.-Pine Bluff
2095  Malvina Haziri            =  -0.91      100  |   -0.58 2036 |   -0.33 1922 |  -12.59 2316 |  Washington St.
2096  Brooklyn Fely             =  -0.92      171  |   -0.31 1761 |   -0.61 2162 |   -3.83 1744 |  Southern Utah
2097  Janyah Bohanon            =  -0.92      259  |   -0.20 1676 |   -0.72 2267 |  -16.48 2506 |  Eastern Ill.
2098  Mia Davis                 =  -0.92      243  |   -0.16 1639 |   -0.76 2316 |   -6.74 1967 |  Old Dominion
2099  Jada Kennedy              =  -0.93       99  |   +0.26 1230 |   -1.19 2626 |   +4.44 1071 |  Portland
2100  Helena Keane              =  -0.93      118  |   -0.71 2171 |   -0.22 1789 |   -4.22 1776 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Tylissa Henderson         =  -0.93      165  |   +0.12 1365 |   -1.05 2529 |  -11.45 2256 |  Grambling
2102  Caydence Hadley           =  -0.93      273  |   +0.28 1204 |   -1.22 2646 |   -1.19 1517 |  Siena
2103  Viktoria Ranisavljevic    =  -0.93      155  |   -0.79 2242 |   -0.15 1715 |   -3.92 1754 |  UAB
2104  Erika Mace                =  -0.94      267  |   -0.41 1867 |   -0.53 2099 |  -11.75 2270 |  San Jose St.
2105  Emma Zuccon               =  -0.94      111  |   -0.11 1594 |   -0.83 2368 |   -7.55 2016 |  UAlbany
2106  Ella Corry                =  -0.94      272  |   +0.42 1113 |   -1.36 2715 |   -5.62 1882 |  Buffalo
2107  Amijah Price              =  -0.94      188  |   -0.20 1673 |   -0.74 2299 |   -3.50 1713 |  Louisiana
2108  Stephany Goncalves        =  -0.94      161  |   -0.86 2302 |   -0.08 1624 |  -12.90 2335 |  Tarleton St.
2109  Aminata Sowe              =  -0.94      250  |   -0.66 2125 |   -0.27 1853 |   -3.29 1688 |  Louisiana
2110  Jade Crook                =  -0.94      154  |   -0.43 1888 |   -0.51 2085 |   +5.89  973 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Claire Gregwer            =  -0.94      290  |   -0.30 1751 |   -0.65 2193 |   -4.10 1766 |  Purdue Fort Wayne
2112  Tuana Coskun              =  -0.95      223  |   -0.80 2250 |   -0.15 1717 |   -7.16 1988 |  East Carolina
2113  Kinley Paterson           =  -0.95      106  |   -0.37 1826 |   -0.58 2139 |   -6.57 1950 |  USC Upstate
2114  Damara Allen              =  -0.95      159  |   -0.80 2257 |   -0.14 1709 |   -3.33 1692 |  UTSA
2115  Bailey Hape               =  -0.96      100  |   -0.71 2170 |   -0.25 1822 |  -17.52 2561 |  Samford
2116  Lena Walz                 =  -0.96      215  |   -0.79 2245 |   -0.17 1725 |   -9.78 2158 |  Mercyhurst
2117  Zyriah Price              =  -0.96      137  |   -0.40 1865 |   -0.56 2123 |   -8.83 2092 |  Hawaii
2118  Savanna Jones             =  -0.97      103  |   -0.82 2270 |   -0.14 1707 |   -2.81 1652 |  Seton Hall
2119  Laura Molnárová           =  -0.97      111  |   +0.32 1180 |   -1.29 2685 |  -19.76 2656 |  LIU
2120  Maya Robinson             =  -0.97       83  |   -1.02 2414 |   +0.05 1496 |   -8.23 2048 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Lea Bartelme              =  -0.97      130  |   -0.52 1980 |   -0.45 2024 |   +7.08  903 |  Maryland
2122  Fernanda Ovalle           =  -0.97      211  |   -0.68 2136 |   -0.29 1882 |  -18.97 2624 |  Eastern Mich.
2123  Taler Thornton            =  -0.97      174  |   -0.23 1703 |   -0.74 2292 |  -12.78 2330 |  Jackson St.
2124  Akilah Shelton            =  -0.97      182  |   -1.38 2674 |   +0.41 1117 |   -5.06 1840 |  Bethune-Cookman
2125  Olivia Austin             =  -0.97      149  |   -1.98 2905 |   +1.01  595 |   -1.55 1548 |  Dartmouth
2126  Maja Rohkohl              =  -0.97       82  |   -0.50 1968 |   -0.47 2045 |   -3.43 1701 |  Duquesne
2127  Christina Liggio          =  -0.98      135  |   -0.74 2207 |   -0.24 1809 |   -6.70 1964 |  Navy
2128  Hannah Griffin            =  -0.98      249  |   +0.47 1077 |   -1.45 2759 |   -6.41 1938 |  Holy Cross
2129  Olivia Kulyk              =  -0.98      134  |   -1.09 2467 |   +0.11 1429 |  -11.33 2252 |  Fordham
2130  Eva DeChent               =  -0.98      258  |   -0.76 2225 |   -0.22 1783 |   -2.70 1647 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Ava Locklear              =  -0.98      236  |   -1.27 2595 |   +0.29 1234 |   +0.15 1412 |  NJIT
2132  Kendall Eddy              =  -0.98      245  |   -0.45 1914 |   -0.53 2104 |   -6.13 1924 |  Holy Cross
2133  LaReesha Cawthorn         =  -0.98      169  |   +0.06 1430 |   -1.05 2522 |  -12.13 2289 |  Tennessee Tech
2134  Teyahna Bond              =  -0.98      155  |   +0.01 1479 |   -1.00 2482 |  -12.45 2310 |  Hawaii
2135  Milly Sharp               =  -0.98      111  |   -0.04 1535 |   -0.95 2447 |   -1.10 1512 |  Boise St.
2136  Faith Walker              =  -0.98      163  |   +0.11 1376 |   -1.10 2560 |  -10.27 2180 |  Ball St.
2137  Ari Mercado               =  -0.99       96  |   -1.31 2624 |   +0.33 1195 |   -5.20 1851 |  William & Mary
2138  Katie Fox                 =  -0.99       91  |   -0.95 2371 |   -0.03 1578 |   -9.00 2103 |  SFA
2139  Juju Leroux               =  -0.99      190  |   -1.52 2750 |   +0.54  985 |   -8.82 2089 |  Fla. Atlantic
2140  Christa Ramos             =  -0.99       85  |   -0.56 2020 |   -0.43 2009 |  -16.03 2490 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Madison Bob               =  -0.99      182  |   +0.11 1381 |   -1.10 2558 |   -2.35 1612 |  George Mason
2142  Kaylen Reed               =  -0.99      224  |   -0.24 1707 |   -0.75 2305 |   -3.44 1704 |  Western Ill.
2143  My'Asia Young             =  -0.99      145  |   -0.61 2075 |   -0.38 1969 |   +1.99 1258 |  Western Caro.
2144  Emma Bryant               =  -0.99      108  |   -2.12 2933 |   +1.12  526 |   -6.59 1952 |  Idaho St.
2145  Madisyn Moore-Nicholson   =  -1.00      135  |   -0.54 2000 |   -0.45 2034 |  -10.86 2216 |  American
2146  Lydia Cajuste             =  -1.00      121  |   -0.27 1731 |   -0.73 2279 |   -7.63 2020 |  SFA
2147  Dylande Innocent          =  -1.00       96  |   +0.26 1232 |   -1.26 2671 |  -18.41 2593 |  Presbyterian
2148  Otaifo Esenabhalu         =  -1.00      145  |   -0.70 2154 |   -0.31 1894 |   +0.33 1395 |  North Texas
2149  Camille Wiley             =  -1.00      117  |   -1.22 2561 |   +0.22 1318 |  -24.23 2793 |  LIU
2150  Zaviyana Madison          =  -1.00      154  |   -0.71 2174 |   -0.29 1875 |  -12.93 2337 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Jaeda Wilson              =  -1.00      156  |   -0.35 1805 |   -0.66 2201 |   -5.51 1874 |  George Washington
2152  Aina Grane Torres         =  -1.00      151  |   -1.62 2804 |   +0.61  907 |   -7.71 2022 |  Boston U.
2153  Keira Hudson              =  -1.00      158  |   -1.29 2610 |   +0.29 1239 |   -6.04 1918 |  USC Upstate
2154  Mikaylah Manley           =  -1.01       99  |   -0.72 2188 |   -0.29 1872 |   -8.20 2047 |  Louisiana
2155  Jizelle James             =  -1.01      122  |   -1.66 2827 |   +0.65  864 |  -11.47 2260 |  Norfolk St.
2156  Madison Hall              =  -1.01       90  |   +0.09 1406 |   -1.11 2569 |   -9.31 2127 |  Vermont
2157  Genesis Harris            =  -1.01      142  |   -1.49 2735 |   +0.48 1054 |  -13.39 2361 |  Tennessee St.
2158  Dylan Philip              =  -1.02       81  |   -1.23 2565 |   +0.20 1332 |  -18.46 2596 |  Montana St.
2159  Elauni Bennett            =  -1.02      211  |   -0.32 1781 |   -0.70 2242 |  -10.46 2193 |  Kansas City
2160  Siena Guttadauro          =  -1.03      139  |   +0.52 1031 |   -1.55 2800 |   -3.44 1706 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Maraja Pass               =  -1.03      150  |   -0.54 1995 |   -0.50 2067 |  -15.81 2475 |  N.C. A&T
2162  Autumn Simon              =  -1.03      115  |   -1.21 2556 |   +0.18 1352 |  -22.69 2745 |  Delaware St.
2163  Yves Cox                  =  -1.03      123  |   -0.47 1932 |   -0.57 2128 |  -15.95 2485 |  N.C. A&T
2164  Olivia Owens              =  -1.04      177  |   +0.09 1410 |   -1.13 2585 |   -4.09 1765 |  San Diego
2165  Madison Ayers             =  -1.05      215  |   +0.12 1371 |   -1.16 2610 |  -16.79 2519 |  Southeast Mo. St.
2166  Ada Anamekwe              =  -1.05      195  |   -1.10 2477 |   +0.05 1491 |   -3.62 1728 |  Mercer
2167  Jacei Denley              =  -1.05      191  |   -0.94 2364 |   -0.10 1660 |  -15.30 2443 |  Lamar University
2168  Callie Levin              =  -1.05      248  |   +0.73  878 |   -1.78 2863 |  -12.75 2325 |  UNI
2169  Karsyn Norman             =  -1.05      301  |   +0.12 1364 |   -1.17 2616 |  -12.27 2299 |  Ball St.
2170  Leah Middleton            =  -1.05      277  |   +0.33 1178 |   -1.38 2722 |   -4.85 1825 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Preslee Hartsock          =  -1.05      181  |   -0.05 1550 |   -1.00 2492 |  -17.51 2560 |  Oral Roberts
2172  Tyja Beans                =  -1.06      115  |   -0.18 1656 |   -0.88 2407 |  -10.56 2197 |  Col. of Charleston
2173  Emma Kirby                =  -1.06      198  |   -1.30 2612 |   +0.24 1296 |   -8.41 2068 |  Sacred Heart
2174  Addison Rhodes            =  -1.06      154  |   -0.53 1987 |   -0.53 2105 |   -2.96 1662 |  Fairfield
2175  Sa'lah Hemingway          =  -1.06      158  |   -0.23 1702 |   -0.83 2367 |   -5.29 1856 |  Howard
2176  Elizabeth Archer          =  -1.07      105  |   +0.23 1255 |   -1.30 2689 |  -14.11 2387 |  American
2177  Kamryn Corporan           =  -1.07      205  |   -0.26 1717 |   -0.81 2352 |   -9.21 2121 |  Jacksonville St.
2178  Hailey Smith              =  -1.07      121  |   -0.51 1976 |   -0.56 2124 |   -8.60 2078 |  IU Indy
2179  Sierra Carson             =  -1.08      139  |   -1.47 2725 |   +0.39 1137 |   -2.53 1630 |  Dartmouth
2180  Samari Bankhead           =  -1.08      183  |   +0.50 1051 |   -1.58 2813 |   -7.71 2023 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Paulina Reichenauer       =  -1.08       78  |   -0.51 1972 |   -0.57 2133 |  -16.80 2520 |  Queens (NC)
2182  Cristina Osazuwa          =  -1.08      126  |   -0.71 2169 |   -0.37 1954 |   -0.32 1455 |  Kansas St.
2183  Jasmine Matthews          =  -1.08      163  |   -0.26 1719 |   -0.82 2361 |   -6.82 1972 |  Nicholls
2184  Tasha Chudy               =  -1.09      152  |   +0.12 1360 |   -1.22 2647 |  -11.25 2243 |  Lafayette
2185  Trinity Vance             =  -1.10      270  |   +0.35 1153 |   -1.45 2760 |   -6.34 1934 |  Old Dominion
2186  Arynn Finley              =  -1.10      156  |   -1.70 2839 |   +0.60  917 |   -7.73 2025 |  Arizona
2187  Anna McCarn               =  -1.10      129  |   -1.24 2574 |   +0.14 1397 |  -16.34 2499 |  Lindenwood
2188  Shayla Cordis             =  -1.11      103  |   -0.44 1897 |   -0.67 2211 |  -19.56 2647 |  Northern Ariz.
2189  Alena Cofield             =  -1.11      115  |   -0.72 2181 |   -0.39 1974 |   -9.37 2129 |  Rider
2190  Amelia Hobson             =  -1.11      192  |   +0.58  992 |   -1.68 2843 |   -8.10 2042 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Chloe Chard Peloquin      =  -1.11      142  |   -0.70 2157 |   -0.41 1993 |  -19.89 2662 |  UT Martin
2192  Kailee Beaudion-Foliaki   =  -1.11      184  |   +0.30 1190 |   -1.41 2742 |   -2.77 1649 |  Northeastern
2193  N'na Konate               =  -1.11      107  |   -0.47 1934 |   -0.65 2192 |   -7.17 1989 |  George Washington
2194  Tyra Robinson             =  -1.12      117  |   -0.93 2361 |   -0.18 1743 |   -6.50 1943 |  SIUE
2195  Malohni Warren            =  -1.12       98  |   -0.75 2219 |   -0.37 1957 |  -19.86 2661 |  CSU Bakersfield
2196  Maddie Kiper              =  -1.12       78  |   -1.24 2578 |   +0.12 1414 |  -15.87 2479 |  Kent St.
2197  Anyra Wilson              =  -1.13      258  |   -1.03 2419 |   -0.10 1653 |   -5.68 1888 |  Nicholls
2198  Naiya Carney              =  -1.13      122  |   -1.47 2723 |   +0.34 1185 |  -18.21 2581 |  A&M-Corpus Christi
2199  Aliya McIver              =  -1.13      215  |   -1.28 2600 |   +0.15 1385 |   -6.78 1970 |  Rider
2200  Jade Brown                =  -1.13      163  |   -1.62 2807 |   +0.49 1037 |   -9.71 2150 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Graecyn Parahi            =  -1.13      172  |   -0.77 2229 |   -0.36 1944 |  -14.42 2405 |  UC Riverside
2202  Nikola Zdenkova           =  -1.13       91  |   -0.49 1955 |   -0.64 2188 |  -19.81 2657 |  Saint Peter's
2203  Mia Gestosani             =  -1.13      253  |   -1.72 2842 |   +0.58  940 |   +0.51 1374 |  NJIT
2204  Ciniya Moore              =  -1.14      150  |   -0.51 1974 |   -0.63 2173 |   -5.16 1847 |  Yale
2205  Mikayla Parks             =  -1.14      203  |   -0.39 1849 |   -0.75 2303 |   +2.57 1211 |  Kansas St.
2206  Savannah Robinson-Holmes  =  -1.14      162  |   -1.44 2712 |   +0.30 1229 |   -4.39 1785 |  UNC Greensboro
2207  Cassidy Gladney           =  -1.14      159  |   -0.37 1829 |   -0.77 2322 |  -14.34 2398 |  Jackson St.
2208  Millie Perry              =  -1.14      102  |   -0.33 1789 |   -0.81 2353 |  -10.70 2204 |  Rider
2209  Makayla Minshall          =  -1.15      144  |   -0.41 1873 |   -0.73 2289 |  -17.16 2535 |  Queens (NC)
2210  Dariasia Pitts            =  -1.15      145  |   -1.76 2856 |   +0.61  908 |  -14.10 2386 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Mallory McQuietor         =  -1.15      167  |   -0.71 2177 |   -0.43 2013 |  -16.64 2513 |  Denver
2212  Khloe Miller              =  -1.15      110  |   -0.87 2307 |   -0.28 1867 |   -4.51 1796 |  Temple
2213  Lucy Hood                 =  -1.15      123  |   -0.19 1670 |   -0.96 2458 |   -4.92 1829 |  ETSU
2214  Naomi Wilson              =  -1.16       95  |   -2.01 2911 |   +0.86  695 |  -25.91 2845 |  Merrimack
2215  Taylor Johnson            =  -1.16      102  |   -0.83 2280 |   -0.33 1918 |  -26.55 2855 |  Central Mich.
2216  Carlota Rey Martinez      =  -1.16       80  |   -1.21 2553 |   +0.05 1502 |  -10.32 2183 |  Bradley
2217  Ryiah Wilson              =  -1.16       95  |   -1.56 2776 |   +0.41 1119 |  -11.06 2232 |  Winthrop
2218  Va'Nyah Otey              =  -1.16      170  |   -0.46 1925 |   -0.70 2245 |  -12.70 2323 |  Central Conn. St.
2219  Amaya Williams            =  -1.16      113  |   -0.49 1957 |   -0.67 2215 |   -5.65 1885 |  UT Arlington
2220  Dekyra Mitchell           =  -1.17       98  |   -0.31 1767 |   -0.86 2389 |  -24.91 2814 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Amiyah Ferguson           =  -1.17      137  |   -1.27 2593 |   +0.10 1447 |   -3.46 1708 |  Bethune-Cookman
2222  Kelian Cedano             =  -1.17      169  |   -0.17 1651 |   -1.00 2486 |   -5.97 1915 |  Hofstra
2223  Kendall Scott             =  -1.18      135  |   -0.54 1999 |   -0.63 2180 |  -15.72 2466 |  Delaware
2224  Jordanna Schrecker        =  -1.18      194  |   -1.93 2894 |   +0.75  788 |  -10.45 2190 |  Sacred Heart
2225  Lara Langermann           =  -1.18      250  |   -1.07 2450 |   -0.11 1671 |   -2.67 1643 |  UAlbany
2226  Carley Voce               =  -1.18       87  |   -1.21 2558 |   +0.03 1519 |  -15.54 2455 |  Lafayette
2227  Anna Campanelli           =  -1.19      127  |   -1.29 2609 |   +0.11 1431 |  -12.09 2286 |  Kent St.
2228  Alex Brown                =  -1.19      100  |   -1.07 2454 |   -0.12 1674 |   -1.76 1559 |  Stony Brook
2229  Alyssa Bartlett           =  -1.19      149  |   -1.26 2587 |   +0.07 1466 |   -4.21 1775 |  South Dakota
2230  Arionna Patterson         =  -1.19      119  |   -0.70 2163 |   -0.49 2058 |   -7.94 2037 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Hailey Jackson            =  -1.20      188  |   -0.47 1936 |   -0.73 2280 |   -2.08 1584 |  UAB
2232  Mya Jones                 =  -1.20      150  |   +0.20 1281 |   -1.40 2737 |   -3.76 1736 |  West Ga.
2233  Ema Karim                 =  -1.20      187  |   -0.38 1831 |   -0.82 2362 |   -4.04 1761 |  Hofstra
2234  Bojana Radnjic            =  -1.20      188  |   -1.62 2806 |   +0.42 1103 |   -3.47 1710 |  Idaho St.
2235  Keshia Vitalicio          =  -1.20      113  |   -0.63 2093 |   -0.57 2137 |   -7.22 1992 |  Lehigh
2236  Zoe Guice                 =  -1.21      240  |   -0.20 1679 |   -1.00 2491 |  -18.47 2599 |  Eastern Mich.
2237  Teresa Kiewiet            =  -1.22      142  |   -1.16 2516 |   -0.06 1597 |  -11.17 2237 |  Lafayette
2238  Kailani Lindsey           =  -1.22      154  |   -0.81 2261 |   -0.40 1985 |   +0.72 1358 |  Eastern Ky.
2239  Zanai Barnett-Gay         =  -1.22      332  |   -0.33 1791 |   -0.88 2410 |   -5.97 1916 |  Navy
2240  Corniya Clay              =  -1.22      160  |   -0.72 2186 |   -0.50 2070 |   -7.59 2017 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Dru Carlton               =  -1.22      212  |   +1.18  593 |   -2.41 2992 |  -24.73 2810 |  Morgan St.
2242  Nyaluak Dak               =  -1.23      110  |   -0.69 2153 |   -0.53 2103 |  -13.76 2369 |  Omaha
2243  Chloe Donnell             =  -1.23      148  |   -0.50 1962 |   -0.73 2288 |  -23.33 2763 |  Northwestern St.
2244  Leyla Minor               =  -1.23      194  |   -1.20 2548 |   -0.03 1570 |   -4.15 1769 |  UNC Greensboro
2245  Kitali Youmans            =  -1.23      130  |   -1.15 2513 |   -0.08 1623 |  -16.93 2523 |  Chicago St.
2246  Destiny Robinson          =  -1.23      140  |   -0.36 1819 |   -0.87 2403 |   -6.27 1933 |  Toledo
2247  Laila Tull                =  -1.23      152  |   -0.84 2290 |   -0.39 1973 |  -14.51 2408 |  Gardner-Webb
2248  Laryn Scott               =  -1.23      202  |   -0.55 2013 |   -0.68 2224 |   -5.08 1844 |  Nicholls
2249  Asianae Nicholson         =  -1.24      159  |   -0.59 2053 |   -0.64 2191 |  -22.94 2753 |  Alabama A&M
2250  Kira-May Filemu           =  -1.24      181  |   -1.00 2398 |   -0.24 1811 |  -11.25 2242 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Atreonia Garner           =  -1.24       81  |   -1.03 2425 |   -0.21 1770 |  -19.29 2635 |  Little Rock
2252  Molly Mescall             =  -1.24      117  |   -1.82 2869 |   +0.58  937 |   -9.39 2132 |  Canisius
2253  Ysabella Von Seipler      =  -1.24      106  |   -0.45 1910 |   -0.79 2336 |  -27.46 2871 |  Cal Poly
2254  Carys Roy                 =  -1.25      178  |   -0.30 1754 |   -0.95 2451 |  -17.18 2538 |  Saint Peter's
2255  Katie Duncan              =  -1.25      165  |   -0.45 1912 |   -0.80 2338 |   -9.73 2153 |  New Mexico
2256  Teaira Kelley             =  -1.25      261  |   +0.11 1380 |   -1.36 2714 |  -12.06 2285 |  New Haven
2257  Ana Oliveira Dias         =  -1.25      138  |   +0.22 1265 |   -1.47 2766 |  -16.17 2495 |  Georgia St.
2258  Kiera Neal                =  -1.25      103  |   -1.49 2734 |   +0.24 1292 |   -7.82 2029 |  Bethune-Cookman
2259  Pearson McVay             =  -1.25       92  |   -1.33 2638 |   +0.08 1458 |  -19.25 2633 |  Little Rock
2260  Taryn Bond                =  -1.25      148  |   -1.21 2557 |   -0.04 1582 |  -12.40 2306 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Dresha Moore              =  -1.25      170  |   -0.31 1765 |   -0.95 2448 |  -17.17 2537 |  CSU Bakersfield
2262  Danielle Bennett          =  -1.26      115  |   -0.55 2006 |   -0.71 2257 |   -8.55 2077 |  Nicholls
2263  N'Kiyah Burge             =  -1.26      105  |   -0.85 2296 |   -0.41 1989 |  -16.90 2522 |  UIW
2264  Diana Szakolczi           =  -1.26      188  |   -0.83 2283 |   -0.43 2008 |  -23.35 2764 |  Southeastern La.
2265  Violet McNece             =  -1.26      248  |   -1.72 2843 |   +0.45 1073 |  -12.44 2308 |  Lindenwood
2266  Payton Dunbar             =  -1.26      180  |   +0.09 1413 |   -1.35 2712 |   -6.53 1946 |  Providence
2267  Selenay Tanik             =  -1.27      232  |   -0.15 1628 |   -1.12 2577 |  -14.90 2424 |  Charleston So.
2268  Rania Curry               =  -1.27      123  |   -0.24 1709 |   -1.03 2505 |  -18.46 2597 |  N.C. A&T
2269  Kam'Ren Rhodes            =  -1.27       83  |   +0.25 1239 |   -1.52 2783 |  -23.61 2770 |  Akron
2270  Jenna Hopp                =  -1.27      124  |   -0.88 2319 |   -0.39 1978 |   -3.95 1756 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Riley Milausnic           =  -1.27       80  |   -1.29 2605 |   +0.02 1530 |  -19.34 2637 |  UNC Asheville
2272  Kennedy Younkin           =  -1.27      125  |   -1.12 2495 |   -0.15 1716 |  -24.23 2794 |  Northern Ky.
2273  Precious Omoshola         =  -1.28      115  |   -0.68 2145 |   -0.59 2153 |  -10.77 2209 |  Fordham
2274  Kristina Rakotobe         =  -1.28      180  |   -1.10 2478 |   -0.18 1737 |   -4.66 1807 |  UNC Greensboro
2275  Kristian Hieskill         =  -1.28      116  |   -0.18 1661 |   -1.10 2557 |  -17.80 2572 |  Tarleton St.
2276  Kaila Francis             =  -1.28      124  |   -1.38 2679 |   +0.10 1434 |  -11.33 2253 |  Colgate
2277  Jayda Queeley             =  -1.28       85  |   -0.59 2043 |   -0.70 2237 |   -3.51 1715 |  San Francisco
2278  Adriana Blazquez          =  -1.28      198  |   -1.06 2446 |   -0.22 1787 |   -6.10 1922 |  SIUE
2279  Rosalie Mercille          =  -1.29      254  |   +0.15 1332 |   -1.44 2752 |   -8.78 2087 |  Loyola Chicago
2280  Laura Di Stefano          =  -1.30      114  |   -1.57 2780 |   +0.28 1254 |   +4.94 1034 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Allyson Ferguson          =  -1.30      115  |   -1.84 2877 |   +0.54  984 |   -8.24 2050 |  Arkansas St.
2282  Chania Price              =  -1.30      179  |   -0.26 1718 |   -1.04 2518 |   -0.69 1482 |  North Texas
2283  Haley Poser               =  -1.30      229  |   -0.89 2323 |   -0.41 1992 |   -8.36 2059 |  Lafayette
2284  Rachel Griffin            =  -1.30       99  |   -1.40 2687 |   +0.10 1442 |  -22.15 2725 |  Alabama St.
2285  Cire Worley               =  -1.30      210  |   -1.30 2614 |   -0.00 1546 |  -14.35 2399 |  Norfolk St.
2286  Giselle Eke               =  -1.30      102  |   +0.41 1123 |   -1.71 2851 |  -18.82 2617 |  West Florida
2287  Ne'vaeh Buntley           =  -1.30      169  |   +0.10 1394 |   -1.40 2735 |  -14.04 2380 |  Jackson St.
2288  Terren Coffil             =  -1.31      258  |   +0.07 1427 |   -1.38 2721 |   -8.51 2075 |  South Alabama
2289  Olivia Tredrea            =  -1.31       87  |   -0.46 1920 |   -0.86 2390 |  -15.26 2441 |  North Ala.
2290  Tiarna Chambers-Desmond   =  -1.31      130  |   -0.86 2301 |   -0.45 2032 |   -6.85 1973 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Maddison Krug             =  -1.31      111  |   -1.32 2625 |   +0.00 1542 |  -10.45 2191 |  Lafayette
2292  Addison Klosterbuer       =  -1.32      141  |   -0.62 2081 |   -0.70 2241 |  -11.83 2276 |  North Dakota
2293  Denika Lightbourne        =  -1.32      203  |   -0.55 2008 |   -0.77 2323 |   -9.52 2144 |  FGCU
2294  Riley Smith               =  -1.32       95  |   -1.64 2810 |   +0.32 1206 |  -27.25 2866 |  Central Mich.
2295  Naomi Benson              =  -1.32       81  |   -1.14 2502 |   -0.18 1745 |   -4.27 1779 |  Cincinnati
2296  Lisa Thompson             =  -1.32      173  |   -0.58 2038 |   -0.74 2300 |  -20.93 2696 |  Utah St.
2297  Elana Weisman             =  -1.32      243  |   -0.22 1693 |   -1.10 2559 |   -3.30 1689 |  Bucknell
2298  Leah Crosby               =  -1.33      268  |   -0.61 2073 |   -0.71 2263 |  -16.73 2517 |  FDU
2299  Riley Stack               =  -1.33      261  |   +0.93  732 |   -2.26 2972 |   -8.41 2069 |  Old Dominion
2300  Gia Powell                =  -1.33      253  |   -0.99 2395 |   -0.33 1924 |   -6.62 1955 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ana Zesati                =  -1.33      155  |   -0.55 2015 |   -0.77 2326 |   -9.14 2113 |  Manhattan
2302  Devyn Quigley             =  -1.33      266  |   +0.49 1058 |   -1.82 2876 |  -15.37 2449 |  Penn St.
2303  Jameela James             =  -1.33      113  |   -0.89 2324 |   -0.44 2021 |   -7.47 2009 |  Saint Louis
2304  Matilde Motta             =  -1.34      154  |   -1.63 2809 |   +0.30 1226 |  -18.93 2623 |  McNeese
2305  Anna Lassan               =  -1.34      103  |   -0.83 2276 |   -0.51 2086 |  -14.65 2415 |  Detroit Mercy
2306  Yolanda Floyd             =  -1.34      174  |   -0.66 2124 |   -0.68 2222 |  -16.66 2515 |  Presbyterian
2307  Katarina Knezevic         =  -1.35       93  |   -0.78 2235 |   -0.57 2135 |   +0.57 1367 |  VCU
2308  Ashley Chea               =  -1.35      265  |   -0.07 1567 |   -1.28 2682 |   -2.39 1616 |  Princeton
2309  Ava Lamonica              =  -1.35      311  |   -0.84 2288 |   -0.51 2080 |   -6.67 1959 |  Buffalo
2310  Evelini Smith             =  -1.36      126  |   +0.59  979 |   -1.95 2909 |   -4.78 1816 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Laura Frances Willis      =  -1.36      140  |   -1.37 2669 |   +0.01 1534 |  -16.34 2500 |  A&M-Corpus Christi
2312  Ellie Taylor              =  -1.36       90  |   -0.66 2119 |   -0.70 2240 |  -18.78 2615 |  Utah Tech
2313  Ava Miller                =  -1.36       98  |   -1.90 2888 |   +0.54  988 |   -6.14 1925 |  South Dakota
2314  KP Parr                   =  -1.36       99  |   -0.61 2068 |   -0.76 2314 |  -31.40 2942 |  Northwestern St.
2315  Carley Hamilton           =  -1.37      128  |   -0.04 1533 |   -1.33 2700 |  -20.99 2697 |  McNeese
2316  Amina Traore              =  -1.37      210  |   -0.05 1551 |   -1.32 2695 |   -3.97 1759 |  Marquette
2317  Kimora Berry              =  -1.37       90  |   -0.30 1750 |   -1.07 2541 |  -20.06 2670 |  Niagara
2318  Grace O'Gara              =  -1.37      273  |   +0.13 1344 |   -1.50 2777 |   -1.51 1542 |  West Ga.
2319  April Edwards             =  -1.37      185  |   -0.28 1736 |   -1.08 2550 |   -7.45 2007 |  Howard
2320  Hannah Richardson         =  -1.37       98  |   -0.49 1953 |   -0.88 2409 |  -19.95 2665 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Lexi Castator             =  -1.37      140  |   -0.56 2021 |   -0.81 2351 |   -8.40 2065 |  USC Upstate
2322  Rachel Kaus               =  -1.37      217  |   -0.42 1881 |   -0.95 2452 |   -9.33 2128 |  Cornell
2323  Mya Cotto                 =  -1.37      219  |   -1.17 2526 |   -0.20 1766 |  -13.29 2356 |  Little Rock
2324  Nevaeh Wingate            =  -1.38      142  |   -2.05 2921 |   +0.67  848 |  -10.89 2219 |  NIU
2325  Finley Kennedy            =  -1.38      242  |   -0.34 1801 |   -1.03 2510 |  -14.40 2403 |  West Florida
2326  Lilly Thomas              =  -1.38      200  |   +0.44 1096 |   -1.82 2874 |  -10.95 2224 |  Quinnipiac
2327  Madeline Gibbs            =  -1.38       96  |   +0.56 1003 |   -1.94 2903 |   -8.33 2057 |  Eastern Wash.
2328  Sanyiah Littlejohn        =  -1.38      128  |   +0.12 1367 |   -1.50 2778 |  -12.54 2312 |  Delaware
2329  Gloria Tony               =  -1.39      196  |   -1.29 2603 |   -0.10 1654 |   -5.36 1861 |  UNC Greensboro
2330  Enjulina Gonzalez         =  -1.39      238  |   +0.69  902 |   -2.08 2933 |  -15.46 2452 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Reese Downey              =  -1.39      301  |   -1.51 2747 |   +0.12 1415 |  -15.79 2471 |  FDU
2332  Ni'Rah Clark              =  -1.40       85  |   -0.59 2045 |   -0.81 2348 |  -24.24 2795 |  Eastern Mich.
2333  Janae Tyler               =  -1.40       79  |   -1.18 2530 |   -0.22 1784 |  -15.80 2474 |  Kent St.
2334  Anica Skrivan             =  -1.40       91  |   -0.66 2115 |   -0.74 2296 |  -29.16 2899 |  Charleston So.
2335  Liana Salamone            =  -1.40      258  |   -0.93 2359 |   -0.47 2046 |  -10.43 2189 |  Central Conn. St.
2336  Lea Vukic                 =  -1.40      140  |   -1.82 2868 |   +0.42 1106 |   -4.51 1795 |  Yale
2337  Zoie Lofton               =  -1.40       78  |   -1.35 2651 |   -0.05 1593 |  -27.65 2873 |  Stetson
2338  Brenae Jones-Grant        =  -1.40      156  |   -1.35 2655 |   -0.05 1591 |  -13.41 2362 |  Queens (NC)
2339  Samiya Jones              =  -1.40      133  |   -0.33 1786 |   -1.07 2542 |  -12.11 2288 |  Belmont
2340  London Harris             =  -1.40      130  |   -0.74 2210 |   -0.66 2208 |  -12.37 2305 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Rachael Chilicki          =  -1.40      120  |   -0.44 1905 |   -0.96 2457 |  -23.67 2772 |  Mount St. Mary's
2342  Ugne Sirtautaite          =  -1.40      197  |   -1.36 2660 |   -0.05 1588 |   -8.66 2082 |  Fordham
2343  Shaine Parker             =  -1.41      114  |   -1.11 2487 |   -0.29 1881 |  -27.45 2870 |  Southeastern La.
2344  Mya Hamilton              =  -1.41      139  |   -1.05 2438 |   -0.36 1942 |   -6.48 1941 |  Winthrop
2345  Ava Thomas                =  -1.41      174  |   +0.02 1475 |   -1.43 2747 |  -10.81 2213 |  Quinnipiac
2346  Mydrea Moore              =  -1.42      153  |   -1.04 2433 |   -0.38 1963 |  -18.57 2604 |  CSU Bakersfield
2347  Kayla Lee                 =  -1.42       89  |   -1.04 2431 |   -0.38 1967 |  -13.37 2360 |  Bethune-Cookman
2348  Ashantay Noble            =  -1.43      171  |   -1.92 2892 |   +0.49 1040 |  -14.91 2426 |  Queens (NC)
2349  Olivia Grgicevich Lassey  =  -1.43      221  |   -0.99 2396 |   -0.44 2016 |   -8.15 2043 |  Manhattan
2350  Alli Harness              =  -1.43      104  |   -1.15 2510 |   -0.28 1865 |  -11.18 2239 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Venla Ulander             =  -1.43      152  |   -1.53 2759 |   +0.10 1437 |  -14.76 2419 |  North Ala.
2352  Hillary Offing            =  -1.43      129  |   -0.44 1904 |   -0.99 2477 |  -13.21 2348 |  Valparaiso
2353  Emily Monson              =  -1.43      193  |   -0.57 2025 |   -0.87 2401 |  -10.57 2198 |  Jacksonville St.
2354  Emilie Sorensen           =  -1.43      241  |   -0.91 2344 |   -0.52 2096 |   -5.38 1864 |  NIU
2355  Mariah Knight             =  -1.43      103  |   -0.87 2308 |   -0.57 2132 |  -23.73 2776 |  Georgia St.
2356  Faith McCallop            =  -1.44      108  |   -0.83 2277 |   -0.61 2161 |  -14.05 2381 |  Central Ark.
2357  Paris Bass                =  -1.44      111  |   -1.64 2816 |   +0.21 1331 |  -20.02 2669 |  Chicago St.
2358  Alahnna Simpson           =  -1.44      139  |   -0.01 1511 |   -1.42 2746 |  -21.24 2700 |  Eastern Ill.
2359  Maya Layton               =  -1.44      162  |   -1.48 2727 |   +0.03 1517 |  -24.78 2812 |  Northern Ky.
2360  Riley Stoker              =  -1.45       81  |   -0.05 1543 |   -1.40 2734 |   -7.87 2034 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Unique Horton             =  -1.45      168  |   -0.87 2306 |   -0.58 2144 |   -8.85 2095 |  Ga. Southern
2362  Shaila Forman             =  -1.45      220  |   -0.54 1993 |   -0.91 2429 |  -16.11 2492 |  Lamar University
2363  Breayah Jefferson         =  -1.45      118  |   -0.40 1856 |   -1.06 2531 |  -24.05 2786 |  Morehead St.
2364  Voldie Basana             =  -1.46      122  |   -1.56 2773 |   +0.10 1436 |  -10.74 2207 |  Providence
2365  Kamrah Banks              =  -1.46      102  |   -1.81 2865 |   +0.35 1176 |  -20.68 2688 |  Penn St.
2366  Mya Alston                =  -1.46       98  |   -0.39 1846 |   -1.07 2543 |  -13.83 2373 |  Quinnipiac
2367  Jazlyn Powell             =  -1.46       88  |   -0.60 2062 |   -0.86 2393 |  -21.45 2707 |  Lindenwood
2368  Juliana Aragon            =  -1.46      193  |   +0.88  772 |   -2.34 2984 |   -9.90 2161 |  Cal St. Fullerton
2369  Maleyni Tolliver          =  -1.47      147  |   -0.44 1896 |   -1.03 2507 |  -18.32 2587 |  San Jose St.
2370  Diamond Hunter            =  -1.47      100  |   -1.27 2596 |   -0.20 1760 |  -36.44 2990 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Danijela Kujovic          =  -1.48      131  |   -0.34 1798 |   -1.14 2594 |  -22.63 2744 |  Long Beach St.
2372  Jolie Bonderer            =  -1.49      173  |   -2.25 2961 |   +0.76  767 |  -20.88 2695 |  Southeast Mo. St.
2373  Ryan Oldaker              =  -1.49      190  |   -1.19 2543 |   -0.30 1888 |   -9.16 2115 |  Marist
2374  Mani Piljevic             =  -1.49      176  |   -1.41 2701 |   -0.08 1628 |  -10.08 2172 |  Fla. Atlantic
2375  Evelyn Freeman            =  -1.49      176  |   -0.24 1706 |   -1.26 2670 |  -10.77 2208 |  Tennessee Tech
2376  Mylee Guinn               =  -1.50      129  |   -1.65 2819 |   +0.15 1380 |   +6.07  962 |  Rice
2377  Kensley Feltner           =  -1.50      307  |   -0.15 1632 |   -1.35 2709 |  -14.24 2393 |  Morehead St.
2378  Reneyia Pickering         =  -1.50      203  |   -0.06 1560 |   -1.44 2755 |   -8.82 2088 |  Lafayette
2379  Kendall Lacoste           =  -1.50      116  |   -0.95 2367 |   -0.55 2121 |  -17.90 2574 |  West Florida
2380  Madison Watts             =  -1.50      161  |   -1.10 2473 |   -0.41 1988 |  -21.25 2701 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Amaya Robinson            =  -1.51      110  |   +0.59  981 |   -2.10 2941 |   -7.96 2038 |  Duquesne
2382  Milee Smith               =  -1.51      132  |   -1.25 2582 |   -0.26 1837 |   -4.04 1763 |  Dayton
2383  Kamryn Wilson             =  -1.51      215  |   -0.85 2292 |   -0.66 2207 |  -15.64 2461 |  Lamar University
2384  Morane Dossou             =  -1.51      175  |   -0.17 1652 |   -1.34 2706 |   -6.60 1953 |  UT Arlington
2385  Ella Averill              =  -1.52      131  |   -1.34 2647 |   -0.18 1733 |  -11.43 2255 |  Fordham
2386  Clarke Jackson            =  -1.52      215  |   -1.12 2494 |   -0.40 1983 |  -10.18 2175 |  Cornell
2387  Jessica Borders           =  -1.52       94  |   -0.66 2121 |   -0.86 2392 |  -21.40 2705 |  UTRGV
2388  Kendall Sneed             =  -1.52      180  |   -0.79 2249 |   -0.73 2286 |  -11.81 2272 |  East Carolina
2389  Kaylyn Lelie              =  -1.52       78  |   -1.15 2511 |   -0.37 1955 |  -31.59 2945 |  Bellarmine
2390  Arissa Jenkins            =  -1.52       82  |   -0.44 1902 |   -1.08 2546 |  -18.50 2602 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Kylah Silver              =  -1.53      178  |   -1.20 2547 |   -0.33 1919 |   -5.48 1871 |  Providence
2392  Presly Samz               =  -1.53      123  |   -1.19 2544 |   -0.34 1930 |  -18.32 2588 |  Lipscomb
2393  Arly Zapata               =  -1.53      114  |   -0.91 2342 |   -0.62 2170 |  -24.39 2800 |  Coppin St.
2394  Lana Korićanac            =  -1.53       90  |   -0.82 2263 |   -0.72 2266 |  -18.84 2619 |  Eastern Ill.
2395  Lucy Aherne               =  -1.53      133  |   -0.79 2243 |   -0.75 2302 |  -14.41 2404 |  Saint Mary's (CA)
2396  Kailey Starks             =  -1.54      200  |   -0.42 1878 |   -1.12 2576 |   -7.74 2026 |  Western Mich.
2397  Alejandra Rioja           =  -1.54      145  |   +0.09 1408 |   -1.63 2834 |  -22.87 2750 |  Niagara
2398  Kyra Taylor               =  -1.54       79  |   -1.29 2607 |   -0.25 1825 |  -13.00 2343 |  Winthrop
2399  Peyton Hill               =  -1.54      246  |   -0.13 1616 |   -1.41 2739 |  -19.91 2664 |  Eastern Mich.
2400  Jaida Redwine             =  -1.54      216  |   -1.49 2737 |   -0.05 1590 |   -9.10 2108 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Carla Baguda              =  -1.55      104  |   -1.24 2576 |   -0.31 1893 |  -21.41 2706 |  Samford
2402  Shanaii Gamble            =  -1.55      179  |   -1.20 2551 |   -0.34 1933 |  -23.54 2768 |  Coppin St.
2403  Braelynn Barnett          =  -1.55       93  |   -0.85 2291 |   -0.71 2255 |   -9.78 2157 |  San Diego
2404  Sophie Chard Peloquin     =  -1.55       81  |   +0.10 1392 |   -1.66 2836 |  -25.48 2828 |  UT Martin
2405  Kayla Stidham             =  -1.56      119  |   -0.87 2310 |   -0.69 2229 |   -5.65 1884 |  Bowling Green
2406  Bria Watkins              =  -1.56      215  |   -1.09 2468 |   -0.47 2048 |   -4.84 1823 |  Drexel
2407  Tess Wiczek               =  -1.56      165  |   +0.14 1342 |   -1.70 2846 |  -15.06 2437 |  Lipscomb
2408  Jesstynie Scott           =  -1.56      178  |   -0.89 2327 |   -0.67 2216 |   -9.30 2126 |  Longwood
2409  Emmanuelle Kaldjob        =  -1.57      125  |   -0.91 2341 |   -0.66 2206 |  -21.68 2713 |  Chicago St.
2410  Sophia Georgiades         =  -1.57      213  |   -0.87 2317 |   -0.70 2236 |   -7.51 2011 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Lauren Wright             =  -1.57      129  |   -1.06 2447 |   -0.51 2077 |  -14.15 2389 |  American
2412  Natiah Nelson             =  -1.57      200  |   -1.30 2618 |   -0.27 1845 |   -6.51 1944 |  Toledo
2413  Mia Galbraith             =  -1.57      120  |   -0.74 2204 |   -0.84 2376 |  -15.71 2465 |  Northern Colo.
2414  Senoj Jones               =  -1.58      226  |   -1.49 2733 |   -0.09 1640 |  -13.04 2345 |  Little Rock
2415  Ashari Cassell            =  -1.58      126  |   -0.06 1565 |   -1.51 2779 |  -14.33 2397 |  Cal St. Fullerton
2416  Meioshe Mason             =  -1.58      141  |   -0.39 1844 |   -1.19 2632 |  -19.44 2641 |  Eastern Ill.
2417  Savannah Stoker           =  -1.58      180  |   +0.51 1038 |   -2.09 2935 |  -15.31 2444 |  Utah Tech
2418  Makennah Alexis           =  -1.58       77  |   -0.89 2328 |   -0.69 2231 |  -25.00 2815 |  Georgia St.
2419  Shaneka Campbell          =  -1.59       85  |   -0.10 1589 |   -1.48 2771 |   -7.03 1982 |  Richmond
2420  Madison Williams          =  -1.59      123  |   -0.13 1610 |   -1.45 2761 |  -17.08 2530 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Jana Nogues               =  -1.59      245  |   -0.87 2311 |   -0.72 2270 |  -11.85 2278 |  Valparaiso
2422  Ana Conde                 =  -1.59      104  |   -0.02 1517 |   -1.57 2810 |  -23.07 2757 |  Denver
2423  Angie Smith               =  -1.59      181  |   -0.87 2313 |   -0.72 2276 |  -14.66 2416 |  Oakland
2424  Shiloh Kalenga            =  -1.60      176  |   -0.46 1924 |   -1.13 2586 |  -14.08 2383 |  Kansas City
2425  Comari Mitchell           =  -1.60      110  |   -1.92 2893 |   +0.32 1200 |   -8.17 2044 |  Hofstra
2426  Gwendlyn McGrew           =  -1.60      200  |   -0.26 1715 |   -1.35 2710 |  -13.74 2368 |  UIW
2427  NyAsia McKelvey           =  -1.60      182  |   -2.04 2918 |   +0.44 1086 |  -12.77 2328 |  Central Conn. St.
2428  Anistan Leu               =  -1.61      146  |   -0.92 2350 |   -0.69 2233 |  -12.76 2326 |  Omaha
2429  Breaunna Ward             =  -1.62      122  |   -1.89 2886 |   +0.27 1260 |  -11.32 2250 |  FIU
2430  Acacia Hayes              =  -1.62      201  |   -1.09 2470 |   -0.53 2100 |  -21.64 2712 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Maliyah Lofton            =  -1.62      140  |   -1.68 2833 |   +0.07 1477 |   -5.38 1863 |  Mercer
2432  Karson Martin             =  -1.62      314  |   -0.42 1883 |   -1.20 2633 |   -8.84 2094 |  Tennessee Tech
2433  Sarah Baker               =  -1.62      133  |   -1.41 2698 |   -0.21 1772 |   -5.70 1890 |  Youngstown St.
2434  Olivia Johnson            =  -1.62      103  |   -1.40 2686 |   -0.23 1798 |  -19.48 2644 |  UNC Asheville
2435  Brooklin Dailey           =  -1.62      214  |   -1.34 2646 |   -0.29 1871 |   -8.90 2098 |  Drake
2436  Meg Lucas                 =  -1.63      312  |   -0.59 2051 |   -1.04 2514 |   -6.91 1974 |  Buffalo
2437  Kaylani Polk              =  -1.63      195  |   -0.90 2336 |   -0.73 2285 |  -16.02 2488 |  UC Riverside
2438  Kiara Williams            =  -1.63      175  |   -1.19 2538 |   -0.45 2022 |  -11.46 2257 |  La Salle
2439  Hayley Johnson            =  -1.63       78  |   -1.60 2798 |   -0.03 1571 |  -19.14 2630 |  Wyoming
2440  Delora Pricop             =  -1.63       81  |   -0.62 2085 |   -1.01 2495 |  -32.09 2950 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Jovana Spasovski          =  -1.63      118  |   -1.57 2778 |   -0.07 1615 |  -19.61 2652 |  Tarleton St.
2442  Eva Love                  =  -1.64      123  |   -1.17 2522 |   -0.48 2050 |   -7.30 1998 |  Air Force
2443  Stephanie Utomi           =  -1.65      223  |   -1.23 2568 |   -0.42 1995 |   -9.17 2116 |  Detroit Mercy
2444  Chelsea Dike              =  -1.65       83  |   -0.98 2392 |   -0.67 2217 |  -18.40 2592 |  East Carolina
2445  Elise Jaeger              =  -1.65      214  |   -0.57 2030 |   -1.09 2551 |  -15.93 2484 |  UNI
2446  Caroline Thiel            =  -1.66       83  |   -0.72 2190 |   -0.94 2441 |  -15.05 2436 |  Charlotte
2447  Ongolea Afu               =  -1.66      131  |   -0.18 1662 |   -1.48 2770 |   -5.48 1870 |  West Ga.
2448  Mireia Mustaros           =  -1.67      217  |   -0.53 1988 |   -1.14 2589 |  -18.68 2609 |  Evansville
2449  Maci Rhoades              =  -1.67      172  |   -0.86 2299 |   -0.81 2350 |  -15.36 2447 |  Valparaiso
2450  Emma Heaney               =  -1.67      124  |   -1.35 2649 |   -0.32 1911 |  -10.89 2218 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Amerie Flowers            =  -1.68      140  |   -0.49 1958 |   -1.18 2625 |   -4.55 1801 |  Indiana St.
2452  Gentry Baldwin            =  -1.68      280  |   -0.14 1624 |   -1.53 2793 |  -19.75 2655 |  Oral Roberts
2453  Raven Sims                =  -1.68      200  |   +0.78  836 |   -2.46 3001 |  -17.24 2543 |  UT Martin
2454  Jolie Mantz               =  -1.68      155  |   -1.72 2844 |   +0.04 1511 |  -10.33 2185 |  South Alabama
2455  Hannah Smith              =  -1.68      201  |   -0.55 2005 |   -1.13 2587 |  -16.27 2497 |  Troy
2456  Cristina Jones            =  -1.68      288  |   -0.32 1775 |   -1.37 2717 |   -3.34 1693 |  Seattle U
2457  Anna Hamilton             =  -1.69      164  |   -0.53 1986 |   -1.16 2606 |  -24.25 2796 |  Northern Ky.
2458  Asiah Baxter              =  -1.69      133  |   -0.58 2037 |   -1.11 2573 |  -11.40 2254 |  Ohio
2459  Aaliyah Grant             =  -1.69      206  |   -1.59 2792 |   -0.10 1657 |  -22.16 2726 |  N.C. Central
2460  Amarah Streiff            =  -1.70      165  |   -1.01 2405 |   -0.69 2234 |   -8.67 2083 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Maya Anderson             =  -1.70      195  |   -0.97 2382 |   -0.73 2290 |  -11.81 2273 |  Detroit Mercy
2462  Aina Perez Mesquida       =  -1.70      151  |   -1.33 2643 |   -0.37 1952 |   -9.73 2154 |  Rider
2463  Hannah Wallace            =  -1.70      102  |   -0.97 2388 |   -0.73 2291 |  -12.52 2311 |  Sam Houston
2464  Savannah Rowland          =  -1.71      114  |   -1.51 2746 |   -0.20 1753 |  -29.53 2905 |  Bellarmine
2465  Parris Parham             =  -1.71      237  |   -1.28 2599 |   -0.43 2010 |   -2.65 1639 |  West Ga.
2466  Camille Nesmith           =  -1.71      117  |   -1.41 2695 |   -0.30 1885 |   +0.00 1431 |  SMU
2467  Megan Campbell            =  -1.71      102  |   +0.10 1396 |   -1.81 2873 |  -17.19 2540 |  Wright St.
2468  Skylar White              =  -1.71       81  |   -1.23 2573 |   -0.48 2051 |  -31.79 2946 |  Alabama A&M
2469  Kamryn Grant              =  -1.72      170  |   -0.89 2330 |   -0.82 2358 |  -18.25 2583 |  Florida A&M
2470  Jordan Meulemans          =  -1.72      272  |   +0.20 1286 |   -1.92 2900 |   -4.99 1834 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Maya Zilbershlag          =  -1.72      111  |   -0.78 2238 |   -0.94 2446 |   -3.85 1747 |  Purdue
2472  Lily Espelet              =  -1.72      184  |   -0.48 1947 |   -1.25 2664 |  -19.59 2648 |  UT Martin
2473  Kendal Moxey              =  -1.73      194  |   -0.37 1825 |   -1.36 2713 |  -17.79 2571 |  Le Moyne
2474  Evelyn Tounkara           =  -1.73      242  |   -1.11 2486 |   -0.61 2163 |  -10.90 2222 |  Saint Mary's (CA)
2475  Yonta Vaughn              =  -1.73      243  |   -0.42 1882 |   -1.31 2691 |  -27.76 2877 |  Morgan St.
2476  Monet Witherspoon         =  -1.73       87  |   -1.03 2424 |   -0.70 2243 |  -14.70 2417 |  Brown
2477  Carlotta Cocuzza          =  -1.73      135  |   -0.87 2315 |   -0.86 2391 |  -14.76 2420 |  CSUN
2478  Zoe Richardson            =  -1.74      100  |   -1.71 2840 |   -0.03 1569 |  -13.99 2376 |  USC Upstate
2479  Ashley Childers           =  -1.74      136  |   -0.77 2232 |   -0.97 2465 |  -14.93 2427 |  Cornell
2480  Maddie Vejsicky           =  -1.75      162  |   -0.95 2366 |   -0.80 2339 |  -15.63 2460 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ciona Wells               =  -1.75      159  |   -1.37 2668 |   -0.38 1961 |  -12.89 2334 |  North Dakota
2482  Jayden Sonnenberg         =  -1.75       80  |   -0.78 2239 |   -0.97 2463 |  -20.55 2686 |  North Dakota
2483  Shaena Brew               =  -1.75      258  |   -0.27 1727 |   -1.48 2769 |  -16.52 2508 |  Akron
2484  Ane Valle                 =  -1.75      228  |   -1.31 2621 |   -0.44 2017 |  -15.81 2476 |  FDU
2485  Laia Izquierdo Altimira   =  -1.75      158  |   -2.00 2908 |   +0.25 1279 |   -9.75 2156 |  Manhattan
2486  Dylan Swindle             =  -1.75      199  |   +0.25 1235 |   -2.00 2923 |  -11.07 2233 |  Cal St. Fullerton
2487  Alexa Washington          =  -1.75      193  |   -1.25 2580 |   -0.50 2075 |   -5.23 1855 |  North Florida
2488  Saniah Tyler              =  -1.76      225  |   -1.66 2826 |   -0.10 1652 |  -14.45 2406 |  Lindenwood
2489  Sara Menendez             =  -1.76       95  |   -0.53 1992 |   -1.23 2653 |  -20.01 2668 |  Gardner-Webb
2490  Simone Lewis              =  -1.76       94  |   -1.00 2399 |   -0.76 2315 |  -16.38 2502 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Sumer Lee                 =  -1.76      135  |   -0.71 2167 |   -1.05 2528 |  -23.52 2767 |  Cal Poly
2492  Aaliyah Broadus           =  -1.76      138  |   -1.15 2508 |   -0.62 2166 |   -9.13 2111 |  Wichita St.
2493  Madison Bush-Lewis        =  -1.76      182  |   -2.20 2950 |   +0.43 1088 |   -7.86 2033 |  Winthrop
2494  Kailani Merrell           =  -1.77      106  |   -1.50 2738 |   -0.27 1844 |   -9.72 2152 |  George Mason
2495  Lilah Turnbull            =  -1.77      159  |   -2.02 2914 |   +0.25 1277 |  -28.72 2893 |  Central Mich.
2496  Faith Acker               =  -1.78       97  |   -0.51 1978 |   -1.26 2673 |  -14.98 2429 |  SFA
2497  Delaney Arredondo         =  -1.78       95  |   -1.52 2751 |   -0.25 1828 |  -16.54 2509 |  Nevada
2498  Rebecca Moors             =  -1.78      231  |   -0.32 1774 |   -1.46 2764 |  -11.25 2244 |  Hawaii
2499  Audrey Chen               =  -1.78      178  |   -0.86 2305 |   -0.91 2428 |  -11.86 2279 |  Cornell
2500  Janavia Gage              =  -1.79      104  |   -1.79 2857 |   -0.00 1549 |  -13.52 2365 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Avery Knapp               =  -1.79       83  |   -1.14 2501 |   -0.66 2202 |  -30.10 2920 |  Cal Poly
2502  Fleur Gamal               =  -1.80      143  |   -1.51 2744 |   -0.29 1873 |  -11.08 2234 |  Colgate
2503  Kennedy Horton            =  -1.80      123  |   -0.37 1827 |   -1.42 2745 |  -23.69 2775 |  UT Martin
2504  Page Greenburg            =  -1.80      138  |   -0.67 2133 |   -1.12 2579 |   -7.41 2004 |  Robert Morris
2505  Iva Medugorac             =  -1.80      251  |   -1.41 2700 |   -0.39 1976 |  -16.64 2514 |  Charleston So.
2506  Lilly Amor                =  -1.80      207  |   +0.63  951 |   -2.43 2995 |   -5.80 1901 |  San Diego
2507  Kyla Hayes                =  -1.80      160  |   +0.33 1174 |   -2.13 2950 |   -5.76 1897 |  St. Bonaventure
2508  Keiryn McGuff             =  -1.81       84  |   -0.79 2244 |   -1.02 2501 |   -6.96 1978 |  San Francisco
2509  Maya Summerville          =  -1.82      120  |   -1.73 2848 |   -0.09 1636 |  -10.15 2174 |  Northeastern
2510  Oliwia Pelka              =  -1.82      179  |   -0.18 1663 |   -1.63 2835 |  -22.04 2721 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Anna Rodgers              =  -1.82      155  |   -1.38 2673 |   -0.44 2019 |  -25.77 2842 |  Bellarmine
2512  Anise Geiger              =  -1.82      133  |   +0.27 1224 |   -2.09 2938 |  -30.48 2924 |  Delaware St.
2513  Emily VanTimmeren         =  -1.82      136  |   -1.03 2423 |   -0.79 2334 |  -12.02 2284 |  Western Mich.
2514  Nykira Arrington          =  -1.83      104  |   -1.43 2709 |   -0.40 1982 |  -18.50 2601 |  Queens (NC)
2515  Sydney Pettis             =  -1.83       96  |   -1.37 2666 |   -0.46 2038 |  -38.57 3001 |  Texas Southern
2516  Desi Taylor               =  -1.83      176  |   -1.33 2640 |   -0.50 2069 |  -23.94 2781 |  UMES
2517  Ava Sollenne              =  -1.83       84  |   -1.10 2476 |   -0.73 2284 |  -17.09 2532 |  Quinnipiac
2518  Gemma Wichmann            =  -1.83      183  |   -1.43 2711 |   -0.40 1984 |  -12.56 2313 |  Loyola Chicago
2519  Arlisha Boston            =  -1.83       98  |   -1.15 2514 |   -0.68 2221 |  -18.36 2589 |  Hampton
2520  Rhianna Battles           =  -1.83      110  |   -1.29 2608 |   -0.54 2117 |  -20.84 2692 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Noelia Mourino            =  -1.84      125  |   -1.00 2401 |   -0.83 2371 |   -3.80 1741 |  San Francisco
2522  Brenna Rucker             =  -1.84      260  |   -1.64 2814 |   -0.20 1761 |  -14.35 2400 |  Lindenwood
2523  Brooke Paquette           =  -1.85      222  |   -0.84 2289 |   -1.00 2489 |  -18.68 2610 |  Stonehill
2524  Lina Fimbo                =  -1.85      182  |   -0.67 2128 |   -1.19 2628 |  -20.35 2679 |  UTRGV
2525  Chrishawn Coleman         =  -1.85      224  |   -0.73 2192 |   -1.13 2582 |  -13.61 2366 |  Kansas City
2526  Emmanuelle Broude         =  -1.85      126  |   -1.19 2536 |   -0.67 2213 |  -17.30 2548 |  Wofford
2527  Maddie Moody              =  -1.86      148  |   -0.19 1664 |   -1.67 2839 |  -10.78 2211 |  Marshall
2528  Yasmeen Brightwell        =  -1.86      105  |   -1.11 2481 |   -0.75 2308 |  -24.71 2809 |  Presbyterian
2529  Kylani Rookstool          =  -1.86      265  |   -0.25 1710 |   -1.62 2828 |  -21.38 2704 |  Utah St.
2530  Aaliyah Gayles            =  -1.86      228  |   -0.40 1860 |   -1.46 2765 |  -22.90 2752 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Sophie Buzzard            =  -1.86      194  |   -0.60 2058 |   -1.27 2675 |   -4.48 1793 |  Seattle U
2532  Mason Borcherding         =  -1.86      104  |   -0.69 2149 |   -1.18 2618 |   -9.67 2149 |  Boise St.
2533  Kamora Morgan             =  -1.86      205  |   -0.60 2065 |   -1.26 2674 |  -18.29 2585 |  Morehead St.
2534  Ashley Buragas            =  -1.87      192  |   -0.82 2269 |   -1.04 2521 |  -17.49 2559 |  Le Moyne
2535  Raegan Starks             =  -1.87      181  |   -0.18 1658 |   -1.68 2842 |  -13.25 2352 |  Tennessee St.
2536  Anna Becker               =  -1.87      218  |   -1.01 2410 |   -0.85 2385 |   -9.38 2131 |  Drake
2537  Kailey Kalet              =  -1.87      157  |   -0.71 2178 |   -1.16 2603 |   -5.56 1875 |  Loyola Maryland
2538  Grecia Ferrer Leal        =  -1.88      232  |   -2.44 2989 |   +0.56  961 |   -7.54 2013 |  FIU
2539  Riley Rismiller           =  -1.88      159  |   -0.95 2369 |   -0.93 2437 |  -13.23 2350 |  Kent St.
2540  Alexis Davis              =  -1.88      148  |   -2.14 2940 |   +0.26 1265 |  -17.57 2563 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Liv Blomkvist             =  -1.88      169  |   -0.96 2381 |   -0.92 2432 |  -15.86 2477 |  Wyoming
2542  Abby Eller                =  -1.88      100  |   -1.50 2740 |   -0.38 1968 |  -17.24 2542 |  Wofford
2543  Kate McGinnis             =  -1.88      155  |   +0.10 1404 |   -1.98 2915 |  -14.17 2390 |  Belmont
2544  Amaris Timmons            =  -1.88       86  |   -1.60 2794 |   -0.29 1874 |  -16.04 2491 |  Purdue Fort Wayne
2545  Achol Agok                =  -1.90      223  |   -2.04 2919 |   +0.14 1390 |   -3.48 1712 |  UMass Lowell
2546  Armanda Sindalawa         =  -1.90      179  |   -1.19 2540 |   -0.71 2262 |   -3.42 1700 |  UTEP
2547  Princess Anderson         =  -1.90      224  |   -1.36 2664 |   -0.54 2110 |  -15.60 2459 |  Grambling
2548  Kamryn McLaurin           =  -1.90      200  |   -1.56 2772 |   -0.34 1932 |  -19.26 2634 |  UTRGV
2549  Amaya Harris              =  -1.90      208  |   -0.84 2285 |   -1.06 2533 |  -21.80 2715 |  N.C. Central
2550  Justine Mouyokolo         =  -1.90       79  |   -0.50 1967 |   -1.40 2733 |  -10.71 2206 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Zala Srot                 =  -1.91      189  |   -0.59 2044 |   -1.32 2696 |  -11.88 2281 |  Fordham
2552  Tre'Miyah Berry           =  -1.91      111  |   -1.19 2541 |   -0.72 2268 |  -18.24 2582 |  UNC Asheville
2553  Imani Warren              =  -1.91      205  |   -1.43 2708 |   -0.48 2055 |   -0.48 1467 |  UTEP
2554  Rylie Beers               =  -1.91      116  |   -1.68 2832 |   -0.23 1802 |  -19.35 2638 |  Belmont
2555  Isis Johnson-Musah        =  -1.92      148  |   -1.19 2545 |   -0.72 2275 |  -10.07 2171 |  Charlotte
2556  Molly Driscoll            =  -1.92      196  |   -0.82 2265 |   -1.10 2556 |  -13.78 2370 |  American
2557  NiYonna Asbelle           =  -1.92      227  |   -1.54 2763 |   -0.38 1959 |  -15.86 2478 |  UNC Asheville
2558  Niylia Wilkins            =  -1.92       95  |   -1.08 2465 |   -0.84 2375 |  -25.15 2817 |  Norfolk St.
2559  Ryan Davis                =  -1.92      153  |   -1.03 2418 |   -0.90 2420 |  -17.08 2531 |  Queens (NC)
2560  Alanah Pooler             =  -1.92      140  |   -1.23 2564 |   -0.70 2238 |  -19.71 2654 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Trista Whitney            =  -1.93       89  |   -0.41 1870 |   -1.52 2789 |  -25.53 2832 |  UMES
2562  Kateri Poole              =  -1.94      138  |   -1.18 2531 |   -0.76 2312 |   +1.72 1282 |  Arkansas
2563  Raimi McCrary             =  -1.94       84  |   +0.21 1279 |   -2.14 2954 |   -9.49 2140 |  Abilene Christian
2564  Annika Corcoran           =  -1.94      144  |   -1.38 2672 |   -0.56 2127 |   -8.94 2099 |  Cleveland St.
2565  Ebba Zalamans             =  -1.94      162  |   -0.74 2211 |   -1.20 2641 |  -18.63 2606 |  West Florida
2566  Dalanna Carter            =  -1.95      289  |   -0.45 1911 |   -1.50 2776 |   -8.65 2081 |  Old Dominion
2567  Josefine Enander          =  -1.95      119  |   -1.11 2482 |   -0.85 2383 |  -21.06 2699 |  McNeese
2568  Samaria Taylor            =  -1.96       94  |   -1.46 2719 |   -0.49 2066 |  -29.31 2903 |  Morehead St.
2569  Sidni Middleton           =  -1.96      164  |   -0.96 2380 |   -1.00 2483 |  -20.24 2675 |  UT Martin
2570  Jade Hamilton-Gill        =  -1.96      122  |   -0.82 2273 |   -1.14 2590 |  -25.35 2824 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  McKayla Miller            =  -1.96      223  |   -1.11 2485 |   -0.85 2387 |  -15.66 2462 |  Lipscomb
2572  Kennedy Moore             =  -1.97       96  |   -0.97 2383 |   -1.00 2485 |  -22.31 2731 |  Montana
2573  Zoe Mesuch                =  -1.97      320  |   +0.25 1242 |   -2.21 2966 |   -7.37 2000 |  Navy
2574  Sidney Skrobot            =  -1.97       79  |   -2.09 2929 |   +0.13 1410 |  -18.30 2586 |  Western Ill.
2575  Talia Kemp                =  -1.97      218  |   -0.75 2217 |   -1.22 2650 |  -15.80 2473 |  Little Rock
2576  Angel Wilkinson           =  -1.97      224  |   -2.21 2954 |   +0.24 1291 |  -13.22 2349 |  Grambling
2577  Aretha Linger             =  -1.97      195  |   -0.96 2374 |   -1.01 2497 |  -19.30 2636 |  Presbyterian
2578  Jaida Helm                =  -1.97      140  |   -0.53 1985 |   -1.44 2757 |  -28.28 2886 |  Delaware St.
2579  Peyton Olufson            =  -1.97      106  |   -0.49 1954 |   -1.48 2772 |   -9.40 2134 |  Saint Louis
2580  Jarius Powers             =  -1.98      211  |   -1.86 2880 |   -0.12 1672 |  -14.61 2413 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Kailee Bransford          =  -1.98      151  |   -0.96 2379 |   -1.02 2500 |  -19.59 2649 |  Akron
2582  Katie Criswell            =  -1.98      218  |   -1.16 2517 |   -0.82 2356 |  -13.01 2344 |  Belmont
2583  Lea Nadolny               =  -1.98      194  |   -2.08 2927 |   +0.10 1441 |   -9.24 2122 |  ULM
2584  Paige Lofing              =  -1.98      165  |   -0.59 2052 |   -1.39 2727 |  -13.79 2372 |  Montana
2585  Kayla Hopson              =  -1.99      214  |   -0.84 2286 |   -1.14 2595 |  -11.73 2269 |  Quinnipiac
2586  Eryn McKinzie             =  -1.99      149  |   -0.20 1675 |   -1.79 2868 |  -31.09 2932 |  Southeastern La.
2587  Kimora Fagan              =  -1.99       81  |   -0.45 1916 |   -1.54 2797 |  -20.40 2682 |  Kansas City
2588  Wesleigh Fergsuon         =  -1.99      122  |   -0.77 2226 |   -1.23 2651 |  -25.97 2846 |  Mount St. Mary's
2589  Jah'Naesia Spiers         =  -1.99       81  |   -1.51 2743 |   -0.49 2060 |  -18.85 2620 |  Mercer
2590  Jailyn Williams           =  -1.99      207  |   -1.27 2597 |   -0.72 2274 |   -8.28 2053 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ophir Weintraub           =  -2.00      134  |   -1.62 2803 |   -0.39 1977 |  -27.75 2876 |  FDU
2592  Kenaya Klintman           =  -2.01      230  |   -0.84 2287 |   -1.17 2613 |  -16.18 2496 |  Georgia St.
2593  Sol Depetris              =  -2.02      138  |   -0.20 1672 |   -1.82 2875 |   -9.29 2125 |  Bowling Green
2594  MADDIE.PENNEY             =  -2.02      162  |   -0.65 2107 |   -1.37 2719 |  -23.00 2755 |  UT Martin
2595  Hana Predojevic           =  -2.02      249  |   +0.29 1200 |   -2.31 2981 |  -15.72 2467 |  Campbell
2596  Jalei Pillow              =  -2.02      164  |   +0.06 1442 |   -2.08 2932 |  -15.36 2448 |  FGCU
2597  Elle Snyder               =  -2.02      231  |   -1.97 2901 |   -0.06 1596 |  -10.90 2221 |  Quinnipiac
2598  Sille-Liis Mölder         =  -2.02      122  |   -1.39 2681 |   -0.63 2179 |  -18.83 2618 |  A&M-Corpus Christi
2599  Emma Dasovich             =  -2.02      163  |   -0.90 2338 |   -1.12 2578 |  -23.69 2774 |  Northern Ariz.
2600  Briana Young              =  -2.03      138  |   -1.32 2631 |   -0.70 2248 |  -11.27 2246 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Claudia Crespo Sanchez    =  -2.03      161  |   -1.04 2434 |   -0.98 2471 |  -25.50 2831 |  Merrimack
2602  Shun'teria Anumele        =  -2.03      117  |   -1.31 2620 |   -0.72 2272 |  -24.64 2806 |  Alabama A&M
2603  Makayla Roberson          =  -2.03      212  |   -1.14 2503 |   -0.89 2416 |  -15.78 2470 |  Samford
2604  Petra Bozan               =  -2.03      239  |   -0.24 1705 |   -1.80 2870 |  -15.87 2480 |  Penn St.
2605  Erin Edmonds              =  -2.03      189  |   -0.94 2365 |   -1.09 2553 |   -1.76 1561 |  New Hampshire
2606  Susan Fahnbulleh          =  -2.04      147  |   -1.36 2662 |   -0.68 2226 |  -31.18 2936 |  Southeastern La.
2607  Elliott Jessup            =  -2.04      103  |   -1.75 2852 |   -0.30 1884 |  -23.38 2765 |  Alabama St.
2608  Charlese McClendon        =  -2.05      129  |   -1.80 2860 |   -0.25 1824 |  -22.14 2724 |  Alabama St.
2609  Jessica Woods             =  -2.05      297  |   -0.79 2246 |   -1.26 2668 |  -14.03 2378 |  Campbell
2610  Joya Crawford             =  -2.05      192  |   -0.53 1989 |   -1.52 2790 |   -4.17 1771 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Persais Williams          =  -2.06      163  |   -1.38 2675 |   -0.67 2218 |  -21.58 2711 |  Florida A&M
2612  Riley Talbert             =  -2.06      177  |   -0.72 2180 |   -1.34 2707 |  -17.17 2536 |  Kennesaw St.
2613  Mecca Alexander           =  -2.06       94  |   -0.44 1895 |   -1.62 2831 |  -29.02 2898 |  Cal Poly
2614  Maren McKenna             =  -2.06       81  |   -1.35 2657 |   -0.71 2259 |  -18.28 2584 |  Utah Valley
2615  Tanavia Turpin            =  -2.07      251  |   -1.54 2765 |   -0.53 2098 |  -12.56 2314 |  New Haven
2616  Remy Hearn                =  -2.07      176  |   -0.69 2151 |   -1.38 2724 |  -26.57 2856 |  Houston Christian
2617  Madison Johnson           =  -2.08      173  |   -2.34 2980 |   +0.26 1268 |  -19.81 2659 |  CSU Bakersfield
2618  Brooke Murrell            =  -2.08      180  |   -1.23 2571 |   -0.85 2382 |  -20.84 2693 |  Denver
2619  Zhen Verburgt             =  -2.08      201  |   -1.35 2656 |   -0.72 2277 |  -16.03 2489 |  Ball St.
2620  Skyla Mastronardi         =  -2.08      127  |   -1.21 2555 |   -0.87 2395 |  -10.04 2169 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Ava Stoller               =  -2.08      292  |   -0.98 2391 |   -1.10 2563 |  -18.49 2600 |  Eastern Ill.
2622  Karly Fischer             =  -2.08      185  |   -1.70 2838 |   -0.38 1970 |  -11.86 2280 |  Marist
2623  Eve Blagrove              =  -2.08      160  |   -0.94 2362 |   -1.14 2593 |  -20.48 2684 |  San Jose St.
2624  Paula Acin                =  -2.08      103  |   -2.20 2949 |   +0.11 1422 |  -16.42 2503 |  FIU
2625  Colleen Besachio          =  -2.09      107  |   -0.96 2376 |   -1.13 2581 |  -16.14 2493 |  Rider
2626  Tyra Taylor               =  -2.09      195  |   -1.22 2562 |   -0.86 2394 |  -21.56 2710 |  Ark.-Pine Bluff
2627  Jasmine Perry             =  -2.09      165  |   -0.17 1650 |   -1.92 2901 |  -14.10 2385 |  Loyola Chicago
2628  Isys Dunphy               =  -2.10       93  |   -1.33 2639 |   -0.77 2321 |  -22.62 2743 |  Central Conn. St.
2629  Claudia Marina Gonzalez   =  -2.11      193  |   -1.33 2634 |   -0.78 2332 |  -20.87 2694 |  Merrimack
2630  Lexi Primus               =  -2.11      205  |   -0.87 2314 |   -1.24 2659 |  -16.44 2504 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Cece Bonner               =  -2.11      195  |   -0.40 1857 |   -1.72 2856 |  -15.01 2433 |  Oakland
2632  Kristen Johnson           =  -2.12      146  |   -0.61 2070 |   -1.52 2781 |  -21.82 2716 |  Florida A&M
2633  Merit Innocent            =  -2.13      208  |   -0.29 1740 |   -1.84 2881 |  -28.25 2883 |  Morgan St.
2634  Haylie Adamski            =  -2.13      252  |   -1.83 2876 |   -0.29 1877 |  -10.20 2176 |  Lafayette
2635  Missy Nuku                =  -2.13      173  |   -2.51 2998 |   +0.38 1148 |  -14.01 2377 |  Sacred Heart
2636  Mya Mayberry              =  -2.13       98  |   -0.64 2097 |   -1.50 2774 |  -16.32 2498 |  North Florida
2637  Audia Young               =  -2.13       77  |   -0.52 1979 |   -1.61 2825 |  -21.34 2702 |  Charlotte
2638  Olivia Poulivaati         =  -2.13      197  |   -0.61 2074 |   -1.52 2791 |  -14.99 2430 |  Nevada
2639  Olivia Young              =  -2.14      310  |   -1.49 2736 |   -0.64 2187 |   -7.34 1999 |  Brown
2640  Asia Wilson               =  -2.14      260  |   -1.03 2420 |   -1.11 2571 |   -8.25 2051 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Norah Moo                 =  -2.14      207  |   -0.99 2394 |   -1.15 2596 |  -14.07 2382 |  UNLV
2642  Janette Aarnio            =  -2.15      260  |   -0.14 1618 |   -2.01 2927 |  -18.47 2598 |  UTRGV
2643  Payton Miller             =  -2.15      205  |   -1.18 2533 |   -0.97 2466 |  -20.38 2680 |  Northwestern St.
2644  Giselle Dogan             =  -2.16       97  |   -1.16 2520 |   -0.99 2481 |  -15.80 2472 |  SIUE
2645  Evangelia Paulk           =  -2.16       89  |   -0.64 2102 |   -1.52 2786 |   -7.24 1993 |  Iowa St.
2646  Dezuray McGill            =  -2.16      142  |   -1.36 2661 |   -0.80 2346 |  -11.06 2231 |  North Florida
2647  Kyera Thornsbury          =  -2.16      201  |   -0.62 2087 |   -1.54 2796 |  -12.78 2329 |  Jacksonville St.
2648  Lauren Gerken             =  -2.16      275  |   -0.74 2215 |   -1.42 2743 |   -3.39 1698 |  Bowling Green
2649  Natalia Williams          =  -2.17      121  |   -0.16 1637 |   -2.01 2924 |   -9.92 2162 |  Indiana St.
2650  Alexa Hocevar             =  -2.17      207  |   -0.83 2275 |   -1.34 2708 |   -6.18 1930 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Draya Wacker              =  -2.17      110  |   -0.39 1853 |   -1.78 2860 |  -11.59 2261 |  Weber St.
2652  Londyn Walker             =  -2.17      156  |   -1.80 2861 |   -0.36 1947 |  -21.50 2709 |  Alabama St.
2653  Sidney Smith              =  -2.17       97  |   -0.90 2334 |   -1.27 2676 |  -17.47 2556 |  Elon
2654  Tocarra Johnson           =  -2.18       92  |   -1.59 2789 |   -0.59 2151 |  -14.96 2428 |  Winthrop
2655  Jordyn Coleman            =  -2.18      112  |   -1.45 2716 |   -0.73 2287 |  -18.81 2616 |  Delaware
2656  Erin Henry                =  -2.18      197  |   -1.35 2653 |   -0.83 2366 |  -10.22 2178 |  ULM
2657  Kate Donovan              =  -2.18      177  |   -1.33 2642 |   -0.84 2379 |   -6.17 1929 |  NJIT
2658  Jamaria Freeman           =  -2.18      205  |   -1.53 2752 |   -0.65 2196 |  -15.68 2463 |  UNC Asheville
2659  Jaela Smith               =  -2.18      133  |   -1.08 2461 |   -1.10 2562 |  -29.58 2908 |  Alcorn
2660  Nisaa Muhammad            =  -2.18      100  |   -1.58 2784 |   -0.60 2157 |  -14.63 2414 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Azjah Reeves              =  -2.18      150  |   -1.15 2509 |   -1.03 2511 |  -21.86 2718 |  Presbyterian
2662  Kyra Webb                 =  -2.18      152  |   -1.85 2879 |   -0.34 1927 |  -12.42 2307 |  Hawaii
2663  Asha Walker               =  -2.19       86  |   -1.50 2741 |   -0.68 2228 |  -27.44 2869 |  A&M-Corpus Christi
2664  Sumayah McIntosh          =  -2.19      116  |   -2.04 2916 |   -0.15 1713 |  -24.01 2785 |  Alabama A&M
2665  Cadence Dykstra           =  -2.19      277  |   -2.11 2931 |   -0.09 1639 |  -14.59 2411 |  Lindenwood
2666  Janiya Murphy             =  -2.20       99  |   -1.33 2637 |   -0.87 2399 |  -33.61 2968 |  Prairie View
2667  Meja Jägerskog            =  -2.20      101  |   -0.00 1500 |   -2.19 2962 |  -12.82 2332 |  Vermont
2668  Carla Subirats            =  -2.20      187  |   -1.33 2636 |   -0.87 2402 |   -8.34 2058 |  UMass Lowell
2669  Ella Pelletier            =  -2.20      242  |   -0.41 1872 |   -1.79 2869 |  -19.49 2645 |  Stonehill
2670  Taliah Martin             =  -2.20       81  |   -1.99 2907 |   -0.21 1778 |  -28.39 2888 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Mya Crawford              =  -2.20      202  |   -0.92 2351 |   -1.28 2683 |  -13.36 2359 |  Drake
2672  Kayla Sullivan            =  -2.20       80  |   -0.64 2098 |   -1.57 2808 |  -26.64 2858 |  Kennesaw St.
2673  Lily Esparza              =  -2.20       77  |   -1.06 2448 |   -1.14 2592 |  -33.68 2969 |  Denver
2674  Kaitlyn Adams             =  -2.21      214  |   -1.38 2671 |   -0.83 2370 |  -34.22 2974 |  Texas Southern
2675  Danyelle London           =  -2.21       79  |   -1.11 2483 |   -1.11 2566 |   -9.48 2139 |  UIC
2676  Jesslynn Jalomo           =  -2.22      108  |   -1.56 2774 |   -0.65 2197 |  -23.77 2779 |  UTRGV
2677  Miracle Akpotayobo        =  -2.22       87  |   -1.70 2837 |   -0.52 2092 |  -31.23 2939 |  Alabama A&M
2678  Allia von Schlegell       =  -2.22      247  |   -0.91 2343 |   -1.31 2692 |  -13.25 2353 |  Valparaiso
2679  Kennedi Alexander         =  -2.22      177  |   -0.83 2281 |   -1.39 2726 |  -20.78 2691 |  Lamar University
2680  Macy Wike                 =  -2.22       78  |   -0.23 1694 |   -2.00 2921 |  -18.45 2595 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Aliyah Collins            =  -2.22      225  |   -0.38 1836 |   -1.84 2882 |  -26.30 2850 |  Southeastern La.
2682  Simran Williams           =  -2.22       92  |   -1.81 2863 |   -0.42 1996 |  -39.16 3006 |  Morgan St.
2683  Yasmyn Palmer             =  -2.23      187  |   -1.07 2458 |   -1.15 2599 |  -22.21 2727 |  Ark.-Pine Bluff
2684  Lila Posthuma             =  -2.23      158  |   -0.69 2152 |   -1.53 2794 |  -11.61 2262 |  Bradley
2685  Yasmine Djibril           =  -2.23      194  |   -2.39 2986 |   +0.16 1372 |  -10.65 2201 |  Canisius
2686  London Gamble             =  -2.23      171  |   -1.32 2629 |   -0.91 2425 |  -18.67 2608 |  UC Riverside
2687  Liem Bastekar             =  -2.23       79  |   -1.29 2604 |   -0.94 2445 |  -33.44 2965 |  Niagara
2688  Tiauna King               =  -2.23      158  |   -1.65 2820 |   -0.58 2147 |  -17.22 2541 |  Troy
2689  Kyori Lloyd               =  -2.24      113  |   -1.59 2790 |   -0.65 2194 |  -23.26 2762 |  UC Riverside
2690  Kayla Solomon             =  -2.24      213  |   -1.56 2770 |   -0.68 2220 |   -5.30 1857 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Gianna Nichols            =  -2.24      223  |   -0.63 2091 |   -1.62 2829 |  -17.96 2576 |  Le Moyne
2692  Aitana Rosello Lopez      =  -2.24       76  |   -1.18 2529 |   -1.07 2536 |  -31.49 2944 |  Utah St.
2693  Kenedie Haruna            =  -2.25      168  |   -1.26 2588 |   -0.99 2479 |  -20.39 2681 |  Niagara
2694  Avery Simmons             =  -2.25      103  |   -1.08 2462 |   -1.17 2617 |  -12.67 2321 |  Loyola Maryland
2695  Lakresha Edwards          =  -2.25      263  |   -1.27 2592 |   -0.99 2475 |   -8.84 2093 |  Fordham
2696  Nyah Hardy                =  -2.25      121  |   -1.81 2862 |   -0.45 2026 |  -25.75 2840 |  Eastern Ill.
2697  Sofia Wilson              =  -2.25      189  |   -1.33 2641 |   -0.92 2434 |  -15.95 2486 |  Mercyhurst
2698  Sophie Alexander          =  -2.26       91  |   -1.86 2881 |   -0.39 1979 |  -13.25 2354 |  Bowling Green
2699  Kendall Dykstra           =  -2.26      166  |   -1.10 2474 |   -1.16 2604 |  -19.12 2629 |  Utah Tech
2700  Aloni Oliver              =  -2.26      107  |   -1.06 2445 |   -1.20 2639 |  -25.30 2821 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Ava Smith                 =  -2.26      181  |   -1.06 2444 |   -1.20 2642 |  -17.64 2567 |  Utah Tech
2702  Amber Howard              =  -2.27      143  |   -1.03 2421 |   -1.24 2658 |  -24.62 2804 |  Coppin St.
2703  Alyssa Bowen              =  -2.27      143  |   -0.70 2158 |   -1.57 2809 |  -19.61 2651 |  Utah Tech
2704  Naima Diawara             =  -2.27      196  |   -0.55 2014 |   -1.72 2855 |  -12.13 2290 |  Detroit Mercy
2705  Arene Iyekekpolor         =  -2.28      110  |   -1.21 2554 |   -1.06 2534 |  -30.79 2929 |  Alcorn
2706  Kaila Richards            =  -2.28       76  |   -0.18 1660 |   -2.09 2939 |  -20.18 2673 |  Bucknell
2707  Adlee Blacklock           =  -2.28      256  |   -0.68 2138 |   -1.61 2823 |  -15.40 2450 |  San Jose St.
2708  Jayda Maves               =  -2.28      197  |   -1.64 2818 |   -0.64 2185 |  -13.35 2357 |  North Dakota
2709  Karris Allen              =  -2.28      234  |   -0.38 1840 |   -1.90 2896 |  -20.69 2689 |  Southeast Mo. St.
2710  Johari Hall               =  -2.29      112  |   -0.89 2329 |   -1.39 2729 |  -19.47 2643 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Celina Vilcinskas         =  -2.29      142  |   -2.20 2952 |   -0.09 1635 |  -24.88 2813 |  Charleston So.
2712  Jayden Terry              =  -2.29      218  |   -0.10 1584 |   -2.20 2963 |  -19.46 2642 |  Wright St.
2713  Taniya Lawson             =  -2.29      149  |   -1.95 2898 |   -0.34 1929 |  -36.16 2988 |  Southern U.
2714  Avary Brewer              =  -2.30       81  |   -1.46 2721 |   -0.83 2369 |  -29.73 2911 |  Samford
2715  Nevaeh Williams           =  -2.30      160  |   -2.10 2930 |   -0.20 1768 |  -26.98 2862 |  Central Mich.
2716  Mahogany Cottingham       =  -2.31      121  |   -2.56 3003 |   +0.25 1280 |  -29.86 2914 |  Delaware St.
2717  Megan Sias                =  -2.31      165  |   -0.45 1917 |   -1.86 2886 |  -25.20 2818 |  Stonehill
2718  Lanae Riley               =  -2.31      237  |   -0.65 2110 |   -1.66 2838 |  -18.14 2579 |  Morehead St.
2719  Faye Williams             =  -2.32      159  |   -1.61 2801 |   -0.70 2249 |  -26.36 2851 |  Southeast Mo. St.
2720  Eszter Turi               =  -2.32       98  |   -1.40 2691 |   -0.91 2427 |  -35.43 2984 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Nicole Willardson         =  -2.32      148  |   -1.22 2559 |   -1.10 2565 |   -7.24 1994 |  Weber St.
2722  Frode Flos van der Schans =  -2.32       96  |   -2.18 2947 |   -0.14 1705 |  -22.34 2733 |  FIU
2723  Gracie Kelsey             =  -2.33      172  |   -0.06 1564 |   -2.27 2973 |  -13.00 2342 |  New Mexico
2724  Janessa Williams          =  -2.33      260  |   -1.26 2589 |   -1.07 2535 |  -14.36 2401 |  LIU
2725  Sydne Tolbert             =  -2.33      243  |   -0.73 2196 |   -1.60 2822 |   -4.45 1790 |  West Ga.
2726  Chasity Wilson            =  -2.34      188  |   -1.34 2645 |   -1.00 2484 |  -26.08 2848 |  UMES
2727  Chazlyn Dettor            =  -2.34      111  |   -1.68 2830 |   -0.66 2204 |  -25.81 2844 |  UTRGV
2728  Nalah Smith               =  -2.34      160  |   -2.25 2964 |   -0.09 1633 |  -15.47 2453 |  Brown
2729  Savannah Davis            =  -2.34      269  |   -0.04 1536 |   -2.30 2978 |  -12.32 2302 |  Tennessee Tech
2730  Nyodie Guerard            =  -2.34      200  |   -2.24 2959 |   -0.10 1655 |  -26.53 2854 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Julieta Ceja              =  -2.37      296  |   -2.34 2981 |   -0.03 1566 |  -10.21 2177 |  South Alabama
2732  Yazmin Edwards            =  -2.37      119  |   -1.88 2885 |   -0.49 2062 |  -12.95 2339 |  UMass Lowell
2733  Kaliya Perry              =  -2.37      233  |   -1.20 2549 |   -1.17 2615 |  -24.14 2790 |  UMES
2734  Irene Asensio Mañosa      =  -2.37       93  |   -1.47 2724 |   -0.90 2424 |  -20.22 2674 |  Ohio
2735  Ana Milanovic             =  -2.38       86  |   -1.37 2667 |   -1.01 2493 |  -11.89 2282 |  LMU (CA)
2736  Makylah Moore             =  -2.38      253  |   -0.80 2253 |   -1.58 2816 |  -22.61 2741 |  UMES
2737  Liz Udeze                 =  -2.39      138  |   -0.09 1581 |   -2.30 2980 |  -17.37 2551 |  Hawaii
2738  Tea Cleante               =  -2.40      129  |   -2.44 2991 |   +0.05 1508 |   -4.36 1783 |  Kansas St.
2739  Kyleigh Brown             =  -2.40      294  |   -0.51 1970 |   -1.89 2893 |  -15.75 2469 |  Portland St.
2740  Caroline Eaglin           =  -2.40      130  |   -1.35 2652 |   -1.05 2527 |  -28.10 2882 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jailynn Clayton           =  -2.41      249  |   -1.83 2875 |   -0.57 2138 |  -22.70 2746 |  UMES
2742  Cici Hernandez            =  -2.41      205  |   -0.29 1745 |   -2.12 2947 |  -15.27 2442 |  Mercyhurst
2743  Sana'a Garrett            =  -2.41      183  |   -1.41 2694 |   -1.00 2490 |  -19.95 2666 |  Norfolk St.
2744  Hailey Buckman            =  -2.42      265  |   -0.76 2224 |   -1.66 2837 |  -21.35 2703 |  Southeast Mo. St.
2745  Kendal Robinson           =  -2.42      145  |   -1.29 2606 |   -1.13 2584 |  -12.14 2292 |  Wichita St.
2746  Avery Blue                =  -2.43       95  |   -1.61 2799 |   -0.82 2355 |  -34.94 2980 |  Wagner
2747  Teagan Colvin             =  -2.43      292  |   -1.27 2590 |   -1.16 2608 |  -16.45 2505 |  Portland St.
2748  Tyla Heard                =  -2.44      242  |   -1.16 2519 |   -1.28 2679 |  -18.65 2607 |  Akron
2749  Nevaeh Dickman            =  -2.44      312  |   -0.82 2274 |   -1.61 2826 |  -18.86 2621 |  Eastern Ill.
2750  Kayla Martin              =  -2.45      185  |   -1.97 2904 |   -0.47 2049 |  -17.85 2573 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Laura Vera Ramirez        =  -2.45      256  |   -1.42 2705 |   -1.03 2512 |  -11.70 2268 |  New Haven
2752  Tahjae Hawes              =  -2.46      141  |   -0.86 2300 |   -1.60 2821 |  -13.27 2355 |  Bethune-Cookman
2753  Karen Nimo                =  -2.47      220  |   -1.04 2432 |   -1.42 2744 |  -24.41 2801 |  Coppin St.
2754  Laura Martinez            =  -2.48      173  |   -0.44 1903 |   -2.03 2928 |  -24.76 2811 |  McNeese
2755  Kaylee Ward               =  -2.49      147  |   -0.54 1997 |   -1.95 2907 |  -27.21 2864 |  Oral Roberts
2756  Charlotte Adams-Lopez     =  -2.49      251  |   -0.60 2063 |   -1.88 2891 |   -9.16 2114 |  Brown
2757  Demya Porter              =  -2.49      141  |   -1.39 2683 |   -1.10 2564 |  -32.77 2958 |  Southern U.
2758  Addison Melton            =  -2.49      227  |   +0.38 1142 |   -2.87 3028 |  -15.01 2432 |  Tennessee St.
2759  Amira Ofunniyin           =  -2.50      145  |   -1.83 2873 |   -0.67 2210 |  -19.40 2640 |  Gardner-Webb
2760  Nandinkhusel Nyamjav      =  -2.50      230  |   -0.72 2184 |   -1.78 2861 |  -17.38 2553 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Sydney Piekny             =  -2.51      166  |   -0.64 2104 |   -1.86 2887 |  -15.97 2487 |  North Dakota
2762  Kaelyn Flowers            =  -2.51      180  |   -0.81 2259 |   -1.70 2848 |  -16.61 2511 |  Kennesaw St.
2763  Layke Fields              =  -2.51       94  |   -2.26 2965 |   -0.25 1832 |  -24.11 2789 |  Mercyhurst
2764  Simone Pugh-Greaves       =  -2.52       84  |   -2.37 2984 |   -0.15 1720 |  -28.26 2884 |  New Haven
2765  Ella Meabon               =  -2.52      215  |   -1.73 2847 |   -0.79 2335 |  -10.58 2199 |  Colgate
2766  Rayne Durant              =  -2.53      216  |   -1.65 2822 |   -0.87 2404 |   -9.96 2166 |  Howard
2767  Mia Jordan                =  -2.53      134  |   -1.53 2753 |   -1.00 2488 |  -16.51 2507 |  Fla. Atlantic
2768  Ebony Taylor-Smith        =  -2.53      162  |   -0.58 2034 |   -1.95 2908 |  -25.64 2835 |  Long Beach St.
2769  Noemi Arvai               =  -2.53      201  |   -1.42 2704 |   -1.11 2575 |  -25.47 2827 |  Long Beach St.
2770  Dalayja Hurt-Floyd        =  -2.53      136  |   -1.57 2777 |   -0.97 2464 |  -40.13 3009 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Jayla Koser               =  -2.54      180  |   -1.26 2585 |   -1.28 2684 |  -28.81 2894 |  Mount St. Mary's
2772  Olivia Smith              =  -2.55      267  |   -0.50 1961 |   -2.06 2930 |  -20.29 2678 |  UT Martin
2773  Dejah Morris              =  -2.56      133  |   -1.67 2828 |   -0.89 2414 |  -39.16 3005 |  Texas Southern
2774  JADORE.HAYES.HAYES        =  -2.56      131  |   -1.04 2429 |   -1.52 2782 |  -19.01 2625 |  South Carolina St.
2775  Jordan Jackson            =  -2.57      216  |   -0.59 2054 |   -1.98 2914 |  -25.22 2819 |  Houston Christian
2776  Ashanti Dias              =  -2.57      143  |   -1.26 2584 |   -1.32 2694 |  -27.94 2878 |  Long Beach St.
2777  Taylor Donaldson          =  -2.58      188  |   -1.23 2566 |   -1.35 2711 |  -17.46 2555 |  Wyoming
2778  Olivia Alvarez            =  -2.58      290  |   -1.08 2466 |   -1.50 2775 |  -12.92 2336 |  Maine
2779  Madison Butcher           =  -2.59      116  |   -1.61 2802 |   -0.97 2467 |  -29.86 2913 |  Cal Poly
2780  Myla Benton               =  -2.59      105  |   -1.43 2707 |   -1.16 2607 |  -13.24 2351 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Anja Bukvic               =  -2.59      135  |   -1.05 2436 |   -1.54 2799 |  -11.20 2240 |  Northeastern
2782  Sydnie Rodriguez          =  -2.59      202  |   -1.56 2771 |   -1.03 2509 |  -18.06 2577 |  San Jose St.
2783  Chloe Sisco               =  -2.59      143  |   -1.58 2787 |   -1.01 2496 |  -24.37 2798 |  Chicago St.
2784  Samari Taylor             =  -2.60      228  |   -1.42 2703 |   -1.18 2620 |  -25.57 2833 |  Coppin St.
2785  Jayleen Jones             =  -2.60      148  |   -1.05 2440 |   -1.55 2801 |  -27.24 2865 |  Coppin St.
2786  Kenadi Banks              =  -2.61       96  |   -1.09 2469 |   -1.52 2788 |  -40.75 3013 |  N.C. Central
2787  Aaliyah Youngblood        =  -2.61      265  |   -0.60 2056 |   -2.01 2925 |   -1.30 1528 |  Indiana St.
2788  Peyton Wohlford           =  -2.61      108  |   -1.69 2834 |   -0.92 2431 |  -22.00 2720 |  Wyoming
2789  Avril Smith               =  -2.62      216  |   -0.35 1809 |   -2.27 2974 |  -14.09 2384 |  Omaha
2790  Talia Harris              =  -2.62      180  |   -1.75 2855 |   -0.87 2398 |  -14.21 2391 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Aaliyah Smith             =  -2.63      185  |   -0.62 2077 |   -2.01 2926 |  -23.62 2771 |  Northern Ariz.
2792  Stella Allison            =  -2.63      198  |   -1.60 2797 |   -1.03 2503 |  -25.34 2823 |  Northwestern St.
2793  Mariah Hardy              =  -2.63      131  |   -1.66 2823 |   -0.98 2468 |  -12.66 2320 |  Bucknell
2794  Cristen Carter            =  -2.64      178  |   -2.31 2973 |   -0.32 1916 |  -21.86 2717 |  Penn St.
2795  Saoirse Smart             =  -2.64       87  |   -1.58 2786 |   -1.06 2532 |  -30.82 2930 |  Presbyterian
2796  Ruzgar Christina Boyle    =  -2.64       84  |   -1.54 2761 |   -1.11 2568 |  -22.12 2723 |  Manhattan
2797  Kate Allard               =  -2.65      249  |   -0.47 1930 |   -2.18 2960 |   -9.46 2137 |  Boston U.
2798  Heidi Smith               =  -2.65      282  |   -1.54 2762 |   -1.11 2570 |  -17.30 2547 |  Morehead St.
2799  Mariam Alowonle           =  -2.66       92  |   -2.07 2926 |   -0.58 2149 |  -32.99 2961 |  Grambling
2800  Teniesha Clarke           =  -2.66      153  |   -0.55 2011 |   -2.11 2944 |  -22.98 2754 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Jakyra Jackson            =  -2.66      208  |   -0.95 2370 |   -1.71 2852 |  -24.18 2792 |  Ark.-Pine Bluff
2802  Kati Ollilainen           =  -2.67      243  |   -2.02 2913 |   -0.65 2195 |  -14.59 2412 |  Wyoming
2803  Deniya Thornton           =  -2.67      157  |   -1.83 2872 |   -0.84 2377 |  -37.55 2996 |  Southern U.
2804  Grace Okih                =  -2.68      112  |   -0.90 2332 |   -1.79 2865 |  -29.91 2916 |  Wright St.
2805  Telynn Lee-Rose           =  -2.69      229  |   -1.59 2791 |   -1.09 2554 |  -25.75 2839 |  Mississippi Val.
2806  Julia Webster             =  -2.69      156  |   -1.41 2702 |   -1.27 2678 |  -24.66 2808 |  Stonehill
2807  Tyler Jones               =  -2.69      172  |   -1.25 2583 |   -1.44 2754 |  -25.37 2825 |  UT Martin
2808  Camryn Golston            =  -2.71      203  |   +0.15 1324 |   -2.86 3026 |  -12.45 2309 |  South Alabama
2809  Eli Clark                 =  -2.71      225  |   -1.32 2626 |   -1.39 2730 |  -19.21 2632 |  Le Moyne
2810  Ava Black                 =  -2.71      246  |   -1.27 2591 |   -1.45 2758 |  -17.49 2558 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Konstantina Mantziori     =  -2.72      189  |   -1.39 2680 |   -1.33 2701 |  -18.51 2603 |  Lindenwood
2812  Lauren Walker             =  -2.72      106  |   -1.53 2758 |   -1.19 2631 |  -25.09 2816 |  UNI
2813  Tove Caesar               =  -2.73      165  |   -1.35 2650 |   -1.38 2720 |  -29.23 2901 |  Houston Christian
2814  Jada Bates                =  -2.73      212  |   -1.34 2644 |   -1.40 2731 |  -18.91 2622 |  N.C. A&T
2815  Jawelle Daquin            =  -2.74      122  |   -2.01 2910 |   -0.73 2278 |  -36.77 2992 |  Central Mich.
2816  Iriona Gravley            =  -2.74      126  |   -1.57 2781 |   -1.17 2612 |  -33.26 2963 |  FDU
2817  Nseije Ortiz              =  -2.74      137  |   -1.53 2757 |   -1.21 2643 |  -24.62 2805 |  CSU Bakersfield
2818  Katarina Veljovic         =  -2.75      192  |   -1.55 2768 |   -1.20 2634 |  -27.52 2872 |  Niagara
2819  Lily Deng Lual            =  -2.75       96  |   -2.07 2924 |   -0.68 2225 |  -38.99 3003 |  Niagara
2820  Taylor Swanson            =  -2.75      150  |   -1.66 2825 |   -1.09 2552 |  -22.38 2734 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Abby Price                =  -2.75      145  |   -1.56 2769 |   -1.20 2635 |  -22.46 2738 |  Maine
2822  Victoria Baker            =  -2.76      234  |   -0.93 2360 |   -1.82 2877 |  -20.59 2687 |  Denver
2823  Natalie Huff              =  -2.76      191  |   +0.02 1471 |   -2.78 3021 |  -27.98 2879 |  Southeastern La.
2824  Olivia Borsutzki          =  -2.76      217  |   -2.33 2978 |   -0.44 2015 |  -23.59 2769 |  Merrimack
2825  Amaya Shaw                =  -2.76      128  |   -1.40 2690 |   -1.36 2716 |  -23.97 2783 |  UNC Asheville
2826  Rylan Buschell            =  -2.78      166  |   -2.14 2938 |   -0.63 2178 |  -34.27 2975 |  Central Mich.
2827  Erica Hall                =  -2.79      213  |   -1.18 2534 |   -1.61 2824 |  -16.85 2521 |  Mercyhurst
2828  Hedda Hakanson            =  -2.79      112  |   -1.93 2895 |   -0.87 2396 |  -13.78 2371 |  UMass Lowell
2829  Candela Garcia-Escribano  =  -2.80      265  |   -2.80 3014 |   -0.00 1547 |  -19.50 2646 |  Stetson
2830  Lexi Salazar              =  -2.82      162  |   -0.83 2282 |   -1.99 2916 |  -17.08 2529 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Alecia Doyle              =  -2.82      182  |   -2.05 2922 |   -0.77 2327 |  -12.14 2291 |  NIU
2832  Sara Basaran              =  -2.83      217  |   -0.99 2397 |   -1.83 2879 |  -26.77 2859 |  Northern Ky.
2833  Laia Monclova             =  -2.83      248  |   -1.24 2577 |   -1.59 2818 |  -20.29 2677 |  Denver
2834  Lihi Azouri               =  -2.83      155  |   -0.72 2187 |   -2.11 2945 |  -17.73 2568 |  Saint Mary's (CA)
2835  Alexis Swillis            =  -2.84      200  |   -1.79 2858 |   -1.05 2526 |  -17.37 2550 |  Nevada
2836  Paris Locke               =  -2.84      200  |   -1.54 2764 |   -1.30 2690 |  -20.18 2672 |  N.C. A&T
2837  Chloe Gannon              =  -2.84      163  |   -1.06 2443 |   -1.79 2864 |  -23.74 2777 |  Southern Ind.
2838  Mariah Reed-Jones         =  -2.85      122  |   -1.59 2793 |   -1.25 2666 |  -32.09 2949 |  Mississippi Val.
2839  Amy Pateman               =  -2.85       86  |   -1.08 2459 |   -1.78 2862 |  -31.18 2935 |  UC Riverside
2840  TRINITY.BUTLER            =  -2.87      141  |   -1.30 2617 |   -1.57 2812 |  -17.06 2527 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  LeAire Nicks              =  -2.87      125  |   -2.17 2945 |   -0.70 2252 |  -25.72 2838 |  Norfolk St.
2842  Praise Matthews           =  -2.88      108  |   -2.63 3006 |   -0.25 1831 |  -28.97 2896 |  Le Moyne
2843  Olivia Hilliard           =  -2.88      126  |   -1.37 2665 |   -1.51 2780 |  -19.91 2663 |  East Carolina
2844  Kaylynn Janes             =  -2.89      134  |   -2.65 3010 |   -0.25 1818 |  -24.16 2791 |  UNI
2845  Aaliyah Baldwin           =  -2.90      213  |   -1.60 2796 |   -1.30 2688 |  -19.82 2660 |  Georgia St.
2846  CHASE.THOMAS              =  -2.90      280  |   -1.96 2899 |   -0.95 2449 |  -12.35 2303 |  South Carolina St.
2847  Gabby Sweeney             =  -2.91      169  |   -2.31 2971 |   -0.60 2156 |  -14.79 2421 |  Rider
2848  Aliza Murray              =  -2.91      150  |   -2.51 3000 |   -0.40 1981 |  -29.65 2909 |  UMES
2849  Laura Ring                =  -2.91      183  |   -0.59 2047 |   -2.32 2982 |  -12.96 2340 |  Manhattan
2850  Maria Kealy               =  -2.92      149  |   -0.83 2279 |   -2.09 2937 |  -17.18 2539 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Erin Maguire              =  -2.92      114  |   -1.46 2718 |   -1.45 2762 |  -28.04 2881 |  UTRGV
2852  CC Quigley                =  -2.92       87  |   -2.31 2970 |   -0.62 2167 |  -29.02 2897 |  Lipscomb
2853  Jadaya Branch             =  -2.93      217  |   -0.99 2393 |   -1.94 2905 |  -30.67 2928 |  LSU New Orleans
2854  Mikayla Taborn            =  -2.93      130  |   -1.94 2897 |   -0.99 2478 |  -22.90 2751 |  Campbell
2855  Kayten Donley             =  -2.93      303  |   -0.73 2197 |   -2.20 2965 |  -21.80 2714 |  Oral Roberts
2856  Jaida Cameron             =  -2.94      163  |   -1.53 2756 |   -1.41 2738 |  -27.05 2863 |  UMES
2857  Kambili Nelson            =  -2.94      110  |   -1.51 2745 |   -1.43 2748 |  -32.43 2954 |  Mississippi Val.
2858  Sophia Zufelt             =  -2.94      170  |   -1.10 2471 |   -1.85 2885 |  -20.70 2690 |  Utah Tech
2859  Danaeja Romero- Ah Sam    =  -2.95      222  |   -1.54 2766 |   -1.40 2736 |  -22.61 2742 |  Georgia St.
2860  Diamond Fields            =  -2.95      109  |   -1.75 2853 |   -1.20 2637 |  -15.89 2481 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Mireia Jurado             =  -2.95      207  |   -1.06 2441 |   -1.89 2894 |  -15.01 2431 |  Loyola Chicago
2862  Mihjae Hayes              =  -2.96      284  |   -1.55 2767 |   -1.41 2740 |  -28.63 2890 |  Morgan St.
2863  Emerson Thompson          =  -2.98      215  |   -1.10 2475 |   -1.88 2890 |  -18.68 2611 |  Campbell
2864  Blessing Teamer           =  -2.98      105  |   -2.02 2912 |   -0.96 2459 |  -27.73 2875 |  Little Rock
2865  Solene Jackson            =  -2.98      119  |   -2.35 2982 |   -0.63 2172 |  -22.22 2728 |  Jacksonville St.
2866  Phoena Dadson             =  -2.99      107  |   -1.73 2846 |   -1.26 2672 |  -35.45 2985 |  Stonehill
2867  Zoe Newland               =  -3.00      250  |   -1.00 2400 |   -1.99 2920 |  -22.59 2740 |  Southeast Mo. St.
2868  Safiyah Sugapong          =  -3.02       94  |   -1.98 2906 |   -1.04 2520 |  -30.52 2926 |  Denver
2869  Jasmine Felton            =  -3.02      334  |   -0.90 2340 |   -2.12 2948 |  -15.17 2440 |  Campbell
2870  Kiyla Fowler              =  -3.03      157  |   -1.58 2788 |   -1.44 2756 |  -28.38 2887 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Keanna Coburn             =  -3.03      118  |   -1.63 2808 |   -1.40 2732 |  -34.38 2977 |  Mississippi Val.
2872  Hana Abdel Aal            =  -3.03      144  |   -1.41 2696 |   -1.62 2830 |  -34.29 2976 |  Bellarmine
2873  Sydney Postell            =  -3.04       81  |   -1.31 2622 |   -1.73 2857 |  -39.10 3004 |  Le Moyne
2874  Morgan Boyd               =  -3.05      132  |   -0.62 2082 |   -2.43 2994 |  -28.50 2889 |  McNeese
2875  Favour Anyaele            =  -3.06      182  |   -2.55 3002 |   -0.51 2076 |  -23.13 2758 |  Stetson
2876  Ebere Egbirika            =  -3.07      138  |   -1.44 2713 |   -1.63 2832 |  -31.06 2931 |  Saint Peter's
2877  Nikki Stanic              =  -3.07      117  |   -1.51 2742 |   -1.56 2804 |  -31.36 2941 |  Houston Christian
2878  Jah'Nae Stevens           =  -3.07      100  |   -0.90 2331 |   -2.17 2957 |  -26.48 2852 |  Central Conn. St.
2879  Lauren Nelson             =  -3.08      125  |   -1.38 2678 |   -1.70 2847 |  -35.46 2986 |  Alcorn
2880  Grace Lanier              =  -3.09      270  |   -1.23 2567 |   -1.86 2888 |  -19.81 2658 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Marley Jeffers            =  -3.11      213  |   -2.63 3007 |   -0.48 2053 |  -28.83 2895 |  UMES
2882  Daniella Matus            =  -3.12      130  |   -1.17 2523 |   -1.96 2910 |  -20.53 2685 |  Delaware
2883  Taryn Thompson            =  -3.12      133  |   -2.19 2948 |   -0.93 2439 |  -23.89 2780 |  Gardner-Webb
2884  Payton Futch              =  -3.12      145  |   -2.05 2920 |   -1.08 2545 |  -22.45 2737 |  Little Rock
2885  Alana Shields             =  -3.13       87  |   -0.62 2083 |   -2.51 3007 |  -46.09 3030 |  Prairie View
2886  Leah Bullard              =  -3.14      110  |   -2.00 2909 |   -1.14 2591 |  -31.21 2937 |  Northern Ariz.
2887  Agatha Agba               =  -3.15      127  |   -1.58 2785 |   -1.57 2811 |  -32.99 2962 |  Wagner
2888  Valentina Vrcan           =  -3.16      228  |   -1.30 2616 |   -1.86 2889 |  -14.90 2425 |  Central Conn. St.
2889  Jada Landers              =  -3.17      179  |   -2.46 2992 |   -0.70 2251 |  -35.56 2987 |  Texas Southern
2890  Rosie Akot                =  -3.18      116  |   -2.11 2932 |   -1.07 2537 |  -35.28 2982 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Lamaria Estridge          =  -3.19      193  |   -0.66 2114 |   -2.53 3011 |  -24.10 2788 |  Saint Peter's
2892  Delaney Cooper            =  -3.19      138  |   -1.91 2889 |   -1.28 2680 |  -31.09 2933 |  Coppin St.
2893  Gabrielle Edo             =  -3.19      177  |   -1.75 2854 |   -1.44 2753 |  -35.26 2981 |  LSU New Orleans
2894  Dasia Hyams               =  -3.20      224  |   -1.74 2851 |   -1.46 2763 |  -27.26 2867 |  Houston Christian
2895  Somah Kamara              =  -3.21      282  |   -0.70 2156 |   -2.51 3008 |  -17.63 2566 |  Tennessee St.
2896  Hannah Fields             =  -3.21      190  |   -2.64 3009 |   -0.57 2130 |  -29.54 2906 |  Houston Christian
2897  Maddy Tauro               =  -3.21       85  |   -2.14 2939 |   -1.07 2539 |  -45.57 3027 |  Cal Poly
2898  Lucia Chico Fernandez     =  -3.21       87  |   -1.32 2630 |   -1.89 2892 |  -42.15 3021 |  Long Beach St.
2899  Laila Hankerson           =  -3.21      153  |   -2.29 2968 |   -0.93 2436 |  -17.60 2565 |  Colgate
2900  Makayla Legette           =  -3.22      220  |   -1.64 2813 |   -1.58 2815 |  -18.37 2591 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Avery Kelley              =  -3.22      285  |   -1.12 2491 |   -2.10 2942 |  -21.01 2698 |  Evansville
2902  Madison Holden            =  -3.22      245  |   -0.82 2266 |   -2.40 2991 |  -16.94 2524 |  Grambling
2903  Raven LeXander            =  -3.22      149  |   -2.47 2994 |   -0.75 2309 |  -24.56 2803 |  Stetson
2904  Marianah Achol            =  -3.23      210  |   -2.09 2928 |   -1.15 2598 |  -39.40 3007 |  Texas Southern
2905  ADENA.WEBSTER             =  -3.24      269  |   -1.53 2755 |   -1.72 2853 |  -15.50 2454 |  South Carolina St.
2906  Nina Višnjevac            =  -3.26      166  |   -0.34 1796 |   -2.92 3030 |  -20.00 2667 |  American
2907  Indiya Bowen              =  -3.26      248  |   -1.57 2782 |   -1.69 2845 |  -23.22 2761 |  Ark.-Pine Bluff
2908  Bailey Burns              =  -3.27      174  |   -2.70 3011 |   -0.57 2136 |  -41.23 3015 |  Texas Southern
2909  Kayla Lindsey             =  -3.27      195  |   -2.64 3008 |   -0.64 2182 |  -14.88 2423 |  ULM
2910  Summer Davis              =  -3.28      225  |   -2.04 2917 |   -1.24 2662 |  -30.16 2921 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Krystal Haddock           =  -3.29      192  |   -2.22 2955 |   -1.07 2540 |  -23.49 2766 |  Presbyterian
2912  Mia Smith                 =  -3.30      125  |   -0.92 2354 |   -2.38 2988 |  -29.17 2900 |  Lipscomb
2913  Kailyn Berry              =  -3.30      164  |   -1.05 2437 |   -2.25 2970 |  -30.43 2923 |  Long Beach St.
2914  Sophia Ross               =  -3.30       92  |   -1.87 2884 |   -1.43 2749 |  -29.54 2907 |  UNC Asheville
2915  Sydney Huskey             =  -3.32       83  |   -1.56 2775 |   -1.76 2859 |  -41.37 3017 |  LIU
2916  Karmen McDuffie           =  -3.34       88  |   -1.39 2684 |   -1.94 2906 |  -42.61 3023 |  Mount St. Mary's
2917  Reese Roggenburk          =  -3.34      193  |   -1.87 2883 |   -1.48 2767 |  -25.32 2822 |  Stonehill
2918  Avari Berry               =  -3.35      280  |   -1.44 2715 |   -1.91 2898 |  -20.27 2676 |  McNeese
2919  Jordan Brooks             =  -3.35      150  |   -1.83 2870 |   -1.52 2792 |  -24.10 2787 |  Gardner-Webb
2920  Kristen Kelly             =  -3.35      254  |   -2.47 2993 |   -0.89 2411 |  -22.84 2749 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Elena Bertrand            =  -3.36      138  |   -2.12 2934 |   -1.24 2661 |  -22.80 2747 |  Lipscomb
2922  LaNicia Parker            =  -3.36      211  |   -2.13 2937 |   -1.23 2654 |  -19.60 2650 |  UNC Asheville
2923  Joy Osigwe                =  -3.36      122  |   -1.12 2489 |   -2.25 2969 |  -25.45 2826 |  Fordham
2924  Neta Mayshar              =  -3.37      111  |   -1.65 2821 |   -1.72 2854 |  -18.78 2614 |  Vermont
2925  Kennedy Coles             =  -3.37      170  |   -1.41 2692 |   -1.97 2913 |  -27.98 2880 |  Niagara
2926  Annarose Tyre             =  -3.38      290  |   -0.57 2026 |   -2.81 3022 |  -17.56 2562 |  West Florida
2927  Shania Nichols            =  -3.38      182  |   -1.39 2682 |   -1.99 2919 |  -18.70 2613 |  Kennesaw St.
2928  Vanessa Wimberly          =  -3.38      222  |   -1.68 2829 |   -1.71 2849 |  -22.42 2735 |  Alabama A&M
2929  Breana Delaney            =  -3.38      187  |   -1.48 2728 |   -1.90 2897 |  -26.59 2857 |  Stonehill
2930  Gaia Castelli             =  -3.39      198  |   -0.92 2349 |   -2.47 3002 |  -29.37 2904 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Marina Artero             =  -3.40      271  |   -2.02 2915 |   -1.38 2723 |  -22.00 2719 |  Evansville
2932  Taziya Harris             =  -3.41      140  |   -1.14 2504 |   -2.27 2975 |  -28.64 2891 |  Alabama A&M
2933  Dessirae Ulmer            =  -3.41       89  |   -1.08 2460 |   -2.33 2983 |  -42.87 3024 |  Cal Poly
2934  Sarah Hurley              =  -3.42      183  |   -0.74 2206 |   -2.68 3017 |  -13.98 2374 |  Cleveland St.
2935  Jade Campbell             =  -3.43      130  |   -1.87 2882 |   -1.56 2806 |  -36.68 2991 |  Niagara
2936  Iva Cholakoska            =  -3.43      200  |   -2.20 2951 |   -1.23 2655 |  -27.69 2874 |  Charleston So.
2937  Nicora Patrick            =  -3.45      132  |   -1.96 2900 |   -1.49 2773 |  -22.43 2736 |  Central Conn. St.
2938  Amanda Baumgarte          =  -3.47      246  |   -1.66 2824 |   -1.80 2871 |  -12.26 2298 |  Manhattan
2939  Yar Manyiel               =  -3.49      112  |   -2.44 2990 |   -1.05 2525 |  -33.92 2970 |  Southeast Mo. St.
2940  Anaja Hall                =  -3.49       93  |   -2.17 2946 |   -1.32 2698 |  -55.91 3038 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Nahia Esnaola             =  -3.50      132  |   -1.81 2866 |   -1.69 2844 |  -34.21 2973 |  Wagner
2942  Clara Glad                =  -3.51      293  |   -2.23 2958 |   -1.28 2681 |  -22.34 2732 |  Eastern Ill.
2943  Leigha Acoff              =  -3.52      126  |   -1.69 2835 |   -1.83 2878 |  -37.15 2993 |  Bellarmine
2944  Tajenae Gooden            =  -3.54      238  |   -0.20 1682 |   -3.34 3035 |  -34.58 2979 |  LSU New Orleans
2945  Asia Keels                =  -3.55      172  |   -2.31 2972 |   -1.24 2660 |  -23.95 2782 |  Norfolk St.
2946  Cadence Johnson           =  -3.58      119  |   -1.73 2849 |   -1.85 2884 |  -24.64 2807 |  UAlbany
2947  Katie Leonard             =  -3.58      182  |   -1.28 2601 |   -2.30 2979 |  -18.36 2590 |  Cornell
2948  Dacarra Ward              =  -3.60      231  |   -1.46 2720 |   -2.14 2951 |  -25.29 2820 |  Southeast Mo. St.
2949  Sophia Priestley          =  -3.61      155  |   -2.32 2977 |   -1.29 2686 |  -31.91 2947 |  Wagner
2950  Kalise Hill               =  -3.63      225  |   -0.91 2345 |   -2.72 3018 |  -28.27 2885 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Lenora Nkangwen           =  -3.63      119  |   -1.93 2896 |   -1.71 2850 |  -40.19 3011 |  Mount St. Mary's
2952  Shaniyah McCarthy         =  -3.65      127  |   -1.19 2542 |   -2.45 2999 |  -32.76 2957 |  Florida A&M
2953  Ahmani Klabunde           =  -3.65      184  |   -1.21 2552 |   -2.44 2998 |  -20.08 2671 |  Queens (NC)
2954  DeAvion Wilson            =  -3.65      284  |   -1.14 2507 |   -2.51 3006 |  -34.48 2978 |  Texas Southern
2955  Lillian Merow             =  -3.66       90  |   -0.81 2262 |   -2.85 3024 |  -50.90 3035 |  Southeastern La.
2956  Chloe Crawford            =  -3.67      134  |   -2.07 2925 |   -1.60 2820 |  -38.35 3000 |  N.C. Central
2957  Izabella Asp              =  -3.67      137  |   -1.22 2560 |   -2.45 3000 |  -17.35 2549 |  UMass Lowell
2958  Skylah Kemp               =  -3.68      198  |   -1.47 2722 |   -2.21 2967 |  -30.00 2918 |  Delaware St.
2959  Michaela Bogans           =  -3.68      245  |   -3.23 3030 |   -0.45 2030 |  -37.92 2998 |  Texas Southern
2960  Ja'la Douglas             =  -3.68      203  |   -1.43 2710 |   -2.25 2971 |  -30.66 2927 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Abigail Shoff             =  -3.69      228  |   -1.69 2836 |   -2.00 2922 |  -17.00 2525 |  Saint Mary's (CA)
2962  Sophie Locatelli          =  -3.71      287  |   -3.07 3025 |   -0.64 2186 |  -19.70 2653 |  Stetson
2963  Keona McGee               =  -3.71      255  |   -1.19 2539 |   -2.52 3010 |  -24.37 2799 |  Chicago St.
2964  Keelie Kronberger         =  -3.71      214  |   -1.36 2659 |   -2.36 2985 |  -25.68 2837 |  Oral Roberts
2965  Zainab Olalekan           =  -3.73      128  |   -1.64 2817 |   -2.09 2936 |  -17.07 2528 |  UTEP
2966  Corynne Hauser            =  -3.74      156  |   -1.12 2490 |   -2.63 3013 |  -18.68 2612 |  Kent St.
2967  Molly Masingale           =  -3.75      270  |   -2.16 2942 |   -1.59 2819 |  -15.55 2456 |  Wofford
2968  Jamie Kent                =  -3.76      249  |   -1.58 2783 |   -2.18 2959 |  -23.76 2778 |  Merrimack
2969  Aunyai' Deere             =  -3.76      231  |   -1.97 2902 |   -1.79 2867 |  -24.49 2802 |  Chicago St.
2970  Natalie Barnes            =  -3.79      158  |   -1.72 2845 |   -2.06 2931 |  -26.79 2860 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Kaylie Carr               =  -3.79      117  |   -2.21 2953 |   -1.59 2817 |  -41.22 3014 |  Prairie View
2972  Sierra Chambers           =  -3.82      248  |   -1.68 2831 |   -2.14 2953 |  -17.27 2545 |  Nevada
2973  Triniti Ralston           =  -3.82      138  |   -2.39 2985 |   -1.44 2750 |  -37.15 2994 |  Bellarmine
2974  Jayden Scott              =  -3.85      280  |   -1.48 2731 |   -2.37 2986 |  -22.30 2730 |  Evansville
2975  Zaria Hurston             =  -3.86      177  |   -2.32 2976 |   -1.54 2795 |  -41.87 3018 |  Southern U.
2976  Maya McCorkle             =  -3.89      190  |   -2.55 3001 |   -1.34 2703 |  -31.13 2934 |  Delaware St.
2977  Nihoa Dunn                =  -3.89      247  |   -1.12 2493 |   -2.77 3020 |  -20.41 2683 |  Portland St.
2978  Mackenzie Joseph          =  -3.92      111  |   -2.84 3016 |   -1.08 2549 |  -44.67 3026 |  LSU New Orleans
2979  Zara Sestan               =  -3.93      289  |   -2.77 3013 |   -1.16 2609 |  -22.83 2748 |  Charleston So.
2980  Gianna Ericksen           =  -3.98      179  |   -2.84 3015 |   -1.15 2597 |  -39.52 3008 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Joi Williams              =  -3.99      226  |   -3.19 3029 |   -0.80 2343 |  -25.49 2829 |  Merrimack
2982  Jazlyn Johnson            =  -4.04       84  |   -1.79 2859 |   -2.24 2968 |  -50.09 3034 |  Alcorn
2983  Alyssa Febres             =  -4.06      195  |   -1.91 2891 |   -2.15 2955 |  -25.61 2834 |  Presbyterian
2984  Jacque Giron              =  -4.06       96  |   -2.50 2997 |   -1.56 2805 |  -49.37 3032 |  Prairie View
2985  Janai Jordan              =  -4.07      217  |   -2.23 2956 |   -1.84 2883 |  -22.50 2739 |  West Florida
2986  Dzenifera Rieksta         =  -4.07      175  |   -2.28 2967 |   -1.79 2866 |  -33.59 2967 |  Northern Ky.
2987  Mazzy O'Brien             =  -4.08      177  |   -2.90 3019 |   -1.19 2630 |  -28.69 2892 |  Chicago St.
2988  Chrishunti Walker         =  -4.09       88  |   -2.15 2941 |   -1.94 2902 |  -49.24 3031 |  Alcorn
2989  Niah Rhodes               =  -4.20      203  |   -0.39 1850 |   -3.81 3037 |  -26.04 2847 |  Florida A&M
2990  Alivia Landy              =  -4.21      166  |   -3.24 3031 |   -0.97 2461 |  -32.30 2951 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Shiriah Harris            =  -4.22      138  |   -2.32 2975 |   -1.90 2895 |  -27.40 2868 |  Gardner-Webb
2992  Rylee Sagester            =  -4.22      220  |   -1.14 2505 |   -3.08 3033 |  -25.50 2830 |  Wright St.
2993  Becca Milon               =  -4.23      172  |   -1.73 2850 |   -2.50 3005 |  -29.72 2910 |  Northwestern St.
2994  Alisha Nunley             =  -4.24      174  |   -3.06 3023 |   -1.19 2627 |  -42.47 3022 |  Southern U.
2995  Genesis Schneeberg        =  -4.30      214  |   -2.12 2935 |   -2.18 2958 |  -23.15 2759 |  Campbell
2996  Kara Bartels              =  -4.31      163  |   -3.05 3022 |   -1.26 2669 |  -38.87 3002 |  Central Mich.
2997  Jailenn Green             =  -4.31      178  |   -2.13 2936 |   -2.18 2961 |  -37.50 2995 |  Central Mich.
2998  Coumba Keita              =  -4.36      129  |   -3.47 3035 |   -0.90 2418 |  -41.99 3019 |  Bellarmine
2999  Noelle Hubert             =  -4.38      221  |   -2.42 2987 |   -1.96 2912 |  -31.22 2938 |  Northern Ky.
3000  Skye Pepp                 =  -4.41      217  |   -1.97 2903 |   -2.44 2997 |  -30.50 2925 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kayce Hyman               =  -4.42      161  |   -2.33 2979 |   -2.09 2934 |  -37.58 2997 |  Bellarmine
3002  Jayla Cornelius           =  -4.44      235  |   -2.48 2996 |   -1.96 2911 |  -41.32 3016 |  Texas Southern
3003  Maja Dilen                =  -4.44      145  |   -2.16 2944 |   -2.28 2977 |  -32.66 2956 |  Wright St.
3004  Jalyn Moore               =  -4.45      272  |   -2.36 2983 |   -2.10 2940 |  -26.52 2853 |  Niagara
3005  Taylor Crawford           =  -4.46       93  |   -1.64 2811 |   -2.83 3023 |  -45.77 3028 |  Mississippi Val.
3006  Kaiden Kreinhagen         =  -4.48      291  |   -2.28 2966 |   -2.20 2964 |  -23.01 2756 |  Evansville
3007  Destinie Gordon           =  -4.51      248  |   -1.83 2874 |   -2.68 3016 |  -34.20 2972 |  LSU New Orleans
3008  Jahzara Leamon            =  -4.55      104  |   -2.16 2943 |   -2.39 2990 |  -49.87 3033 |  Morgan St.
3009  Sydnei Marshall           =  -4.56      271  |   -1.91 2890 |   -2.65 3015 |  -30.06 2919 |  Mississippi Val.
3010  Violeta Rojas             =  -4.57      201  |   -2.51 2999 |   -2.06 2929 |  -32.48 2955 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Valentina Saric           =  -4.61      203  |   -3.09 3027 |   -1.52 2787 |  -32.96 2960 |  Mount St. Mary's
3012  Sophia Edwin              =  -4.61      274  |   -2.62 3004 |   -1.99 2918 |  -32.85 2959 |  LSU New Orleans
3013  Bray'ana Miles            =  -4.69      320  |   -2.30 2969 |   -2.39 2989 |  -26.94 2861 |  Coppin St.
3014  Sami Mancini              =  -4.74      193  |   -2.24 2960 |   -2.50 3004 |  -33.39 2964 |  Utah St.
3015  Courtney Swider           =  -4.75      176  |   -2.32 2974 |   -2.44 2996 |  -25.77 2841 |  Wofford
3016  Lauren Cummings           =  -4.76      189  |   -2.62 3005 |   -2.14 2952 |  -33.57 2966 |  Charleston So.
3017  Eva Andrews               =  -4.77      191  |   -2.25 2963 |   -2.52 3009 |  -34.02 2971 |  Mount St. Mary's
3018  Micah Cooper              =  -4.83      182  |   -0.77 2231 |   -4.05 3038 |  -38.13 2999 |  Southeastern La.
3019  Alana Powell              =  -4.84      217  |   -2.25 2962 |   -2.59 3012 |  -32.39 2952 |  Mount St. Mary's
3020  Sierra Patricio           =  -4.84      222  |   -2.86 3017 |   -1.99 2917 |  -30.20 2922 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Bryana Block              =  -4.86      295  |   -3.12 3028 |   -1.74 2858 |  -29.30 2902 |  Mississippi Val.
3022  Sofia Ekh                 =  -4.91      284  |   -2.42 2988 |   -2.49 3003 |  -25.64 2836 |  Charleston So.
3023  Jillian Dingler           =  -4.92      302  |   -3.25 3032 |   -1.67 2841 |  -18.10 2578 |  Central Conn. St.
3024  Jada Morgan               =  -4.92      116  |   -2.76 3012 |   -2.16 2956 |  -46.02 3029 |  Alcorn
3025  Kenya Ramsey              =  -5.05      104  |   -2.91 3020 |   -2.13 2949 |  -55.57 3037 |  Morgan St.
3026  Rhian Comery              =  -5.13      249  |   -1.81 2864 |   -3.32 3034 |  -36.21 2989 |  LSU New Orleans
3027  Victoria Morris           =  -5.16      314  |   -2.88 3018 |   -2.27 2976 |  -30.00 2917 |  N.C. Central
3028  Shrouq Amer               =  -5.19      265  |   -2.23 2957 |   -2.95 3032 |  -31.99 2948 |  N.C. Central
3029  Ixana Winters             =  -5.23      292  |   -2.47 2995 |   -2.75 3019 |  -29.90 2915 |  Mississippi Val.
3030  Saray White               =  -5.31      142  |   -1.71 2841 |   -3.60 3036 |  -31.32 2940 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Eboni Clay                =  -5.51      244  |   -3.84 3038 |   -1.67 2840 |  -35.31 2983 |  N.C. Central
3032  Chardae Rumph             =  -5.72      133  |   -3.07 3026 |   -2.65 3014 |  -51.01 3036 |  Morgan St.
3033  Mia Carter                =  -5.74      217  |   -3.37 3034 |   -2.37 2987 |  -31.41 2943 |  Chicago St.
3034  Marisa Gant               =  -5.91      227  |   -3.06 3024 |   -2.85 3025 |  -32.40 2953 |  Chicago St.
3035  Joyce Mulumba             =  -5.92      172  |   -2.97 3021 |   -2.95 3031 |  -42.07 3020 |  Mississippi Val.
3036  Grace Strickland          =  -6.07      232  |   -3.66 3037 |   -2.41 2993 |  -43.80 3025 |  Texas Southern
3037  Jisca Bila                =  -6.17      190  |   -3.30 3033 |   -2.86 3027 |  -40.23 3012 |  Niagara
3038  Lana Beslic               =  -6.44      178  |   -3.55 3036 |   -2.89 3029 |  -40.15 3010 |  Wagner
```
