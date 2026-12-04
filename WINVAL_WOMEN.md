# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-03. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 03 Thursday, 1450 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 76+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.2 points
per 40 minutes; pace = 71.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.34      351  |   +5.42    2 |   +3.92    4 |  +51.25    4 |  LSU
   2  Ajsa Sivka                =  +8.45      228  |   +4.38   17 |   +4.07    2 |  +50.11    6 |  Kentucky
   3  JuJu Watkins              =  +8.04      250  |   +4.31   18 |   +3.73    5 |  +36.99   67 |  Southern California
   4  Dallas Loughridge         =  +7.96      245  |   +5.38    3 |   +2.58   52 |  +45.14   17 |  Michigan
   5  Breya Cunningham          =  +7.84      223  |   +5.51    1 |   +2.33   79 |  +45.30   15 |  Texas
   6  Jada Williams             =  +7.68      347  |   +4.22   21 |   +3.46    8 |  +48.36   10 |  LSU
   7  Zamareya Jones            =  +7.56      297  |   +4.59   10 |   +2.98   24 |  +38.58   55 |  Louisville
   8  Tessa Johnson             =  +7.54      304  |   +4.40   16 |   +3.14   14 |  +30.09  130 |  South Carolina
   9  Aubrey Galvan             =  +7.35      318  |   +4.94    5 |   +2.41   70 |  +34.71   80 |  Vanderbilt
  10  Jadyn Wooten              =  +7.26      287  |   +4.57   11 |   +2.68   39 |  +43.06   26 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.21      263  |   +3.78   37 |   +3.43    9 |  +53.91    2 |  LSU
  12  Bryanna Preston           =  +7.05      234  |   +4.92    6 |   +2.13  111 |  +41.52   35 |  Texas
  13  ZaKiyah Johnson           =  +6.74      276  |   +3.65   44 |   +3.09   17 |  +52.15    3 |  LSU
  14  Clara Strack              =  +6.69      200  |   +3.60   46 |   +3.09   16 |  +48.87    8 |  Kentucky
  15  Olivia Olson              =  +6.64      242  |   +4.12   22 |   +2.52   57 |  +42.25   33 |  Michigan
  16  Amiah Hargrove            =  +6.61      175  |   +3.10   83 |   +3.52    7 |  +49.41    7 |  Nebraska
  17  Tianna Thompson           =  +6.61      263  |   +3.91   32 |   +2.70   36 |  +38.96   52 |  Baylor
  18  KK Arnold                 =  +6.60      233  |   +3.68   41 |   +2.92   26 |  +24.51  259 |  UConn
  19  Avery Howell              =  +6.59      231  |   +4.69    8 |   +1.90  167 |  +38.44   57 |  Washington
  20  Jaloni Cambridge          =  +6.52      289  |   +4.46   14 |   +2.06  126 |  +29.19  146 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Sienna Betts              =  +6.50      213  |   +2.32  192 |   +4.18    1 |  +34.30   84 |  UCLA
  22  Joyce Edwards             =  +6.48      252  |   +3.47   52 |   +3.01   21 |  +31.16  117 |  South Carolina
  23  Tajianna Roberts          =  +6.45      300  |   +4.47   12 |   +1.99  145 |  +33.93   88 |  Louisville
  24  Kennedy Smith             =  +6.38      240  |   +4.07   25 |   +2.31   81 |  +33.38   96 |  Southern California
  25  Yuting Deng               =  +6.31      256  |   +4.96    4 |   +1.35  381 |  +35.89   74 |  Oklahoma St.
  26  Sarah Strong              =  +6.30      275  |   +3.13   81 |   +3.18   13 |  +19.65  378 |  UConn
  27  Berry Wallace             =  +6.25      180  |   +4.61    9 |   +1.64  267 |  +44.41   18 |  Illinois
  28  Jenica Lewis              =  +6.21      244  |   +4.90    7 |   +1.31  409 |  +33.46   95 |  Notre Dame
  29  Tara Daye                 =  +6.13      327  |   +4.10   23 |   +2.03  133 |  +29.05  149 |  Rutgers
  30  Saniyah Hall              =  +6.11      222  |   +3.31   67 |   +2.80   31 |  +35.35   77 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Hannah Hidalgo            =  +6.09      305  |   +4.00   29 |   +2.09  117 |  +31.12  118 |  Notre Dame
  32  Sahara Williams           =  +6.07      287  |   +3.43   58 |   +2.64   43 |  +33.48   94 |  Oklahoma
  33  Jayda Clark               =  +6.03      249  |   +3.77   38 |   +2.27   89 |  +37.41   61 |  Texas
  34  Monique Bobongie          =  +6.02      232  |   +3.17   79 |   +2.86   29 |  +34.48   82 |  Michigan St.
  35  Laila Reynolds            =  +5.99      236  |   +2.67  126 |   +3.32   10 |  +48.48    9 |  LSU
  36  Donovyn Hunter            =  +5.97      247  |   +3.19   76 |   +2.78   33 |  +29.76  135 |  UCLA
  37  Gal Raviv                 =  +5.93      325  |   +3.48   51 |   +2.45   64 |  +29.69  137 |  Miami (FL)
  38  Addi Mack                 =  +5.91      238  |   +3.22   75 |   +2.69   37 |  +30.92  120 |  Maryland
  39  Te'Yala Delfosse          =  +5.91      234  |   +4.09   24 |   +1.82  194 |  +41.03   39 |  Michigan
  40  Syla Swords               =  +5.90      245  |   +3.32   66 |   +2.58   53 |  +40.16   44 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Emely Rodriguez           =  +5.88      256  |   +1.95  279 |   +3.92    3 |  +22.18  306 |  Syracuse
  42  Kate Koval                =  +5.85      257  |   +3.65   45 |   +2.20   95 |  +35.94   72 |  Baylor
  43  Agot Makeer               =  +5.81      245  |   +3.90   33 |   +1.91  163 |  +26.26  218 |  South Carolina
  44  Jerzy Robinson            =  +5.77      211  |   +3.66   43 |   +2.11  114 |  +31.98  109 |  South Carolina
  45  Addy Nyemchek             =  +5.76      268  |   +4.02   26 |   +1.74  224 |  +29.31  144 |  Indiana
  46  Jovana Popovic            =  +5.76      277  |   +2.78  110 |   +2.98   23 |  +17.79  426 |  UConn
  47  Sayvia Sellers            =  +5.74      217  |   +4.47   13 |   +1.28  425 |  +37.53   59 |  Washington
  48  Madison Booker            =  +5.72      256  |   +3.46   54 |   +2.26   90 |  +35.94   73 |  Texas
  49  Trinity Turner            =  +5.71      302  |   +4.01   27 |   +1.69  243 |  +33.26   98 |  Baylor
  50  Brooklyn Stewart          =  +5.69      191  |   +3.25   74 |   +2.44   65 |  +41.36   37 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Britt Prince              =  +5.69      223  |   +3.67   42 |   +2.02  137 |  +41.13   38 |  Nebraska
  52  Chloe Kitts               =  +5.63      212  |   +3.00   89 |   +2.63   46 |  +28.85  153 |  South Carolina
  53  Liv McGill                =  +5.54      234  |   +3.37   62 |   +2.17  104 |  +37.30   64 |  Oklahoma St.
  54  Jazzy Davidson            =  +5.54      242  |   +4.30   19 |   +1.24  446 |  +33.04  100 |  Southern California
  55  Riley Nelson              =  +5.45      197  |   +1.88  304 |   +3.57    6 |  +27.54  174 |  Duke
  56  Milou van Vliet           =  +5.40      132  |   +3.27   71 |   +2.13  110 |  +30.08  131 |  Fairfield
  57  Theryn Hallock            =  +5.40      254  |   +2.75  117 |   +2.65   41 |  +31.33  115 |  Michigan St.
  58  Mikayla Blakes            =  +5.39      333  |   +2.96   94 |   +2.42   69 |  +29.87  134 |  Vanderbilt
  59  Kendall Dudley            =  +5.34      200  |   +3.30   69 |   +2.04  131 |  +42.43   30 |  Michigan
  60  MiLaysia Fulwiley         =  +5.32      228  |   +2.20  212 |   +3.12   15 |  +47.36   11 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jada Eads                 =  +5.32      249  |   +2.60  139 |   +2.72   35 |  +27.63  173 |  Tennessee
  62  Jessie-May Hall           =  +5.31      220  |   +4.41   15 |   +0.90  659 |  +40.72   41 |  TCU
  63  Tilda Trygger             =  +5.30      179  |   +3.71   39 |   +1.59  287 |  +39.81   45 |  Washington
  64  Imari Berry               =  +5.29      260  |   +3.98   30 |   +1.31  411 |  +35.43   76 |  Louisville
  65  Kaylene Smikle            =  +5.23      256  |   +2.94   96 |   +2.29   86 |  +27.30  178 |  Tennessee
  66  Ashlynn Shade             =  +5.20      254  |   +3.47   53 |   +1.73  228 |  +18.51  405 |  UConn
  67  Aaliyah Crump             =  +5.17      200  |   +2.49  151 |   +2.68   40 |  +27.16  180 |  Duke
  68  LeeLee Bell               =  +5.15      244  |   +2.08  240 |   +3.07   19 |  +33.61   90 |  Oklahoma
  69  Alayna West               =  +5.13      276  |   +3.34   65 |   +1.79  205 |  +31.62  111 |  Alabama
  70  Clara Silva               =  +5.13      226  |   +3.25   73 |   +1.87  175 |  +41.50   36 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Asia Boone                =  +5.12      216  |   +3.01   88 |   +2.12  113 |  +41.89   34 |  Kentucky
  72  Lanie Grant               =  +5.09      227  |   +4.22   20 |   +0.86  685 |  +40.37   42 |  TCU
  73  Kylee Kitts               =  +5.03      242  |   +2.51  148 |   +2.52   56 |  +28.71  155 |  Ohio St.
  74  Madison St. Rose          =  +5.01      279  |   +3.71   40 |   +1.30  413 |  +29.96  133 |  Notre Dame
  75  Toby Fournier             =  +5.00      173  |   +2.57  141 |   +2.43   66 |  +28.34  163 |  Duke
  76  Amarachi Kimpson          =  +4.97      302  |   +2.66  130 |   +2.31   82 |  +29.06  148 |  Miami (FL)
  77  Kate Harpring             =  +4.94      320  |   +2.75  115 |   +2.19   98 |  +14.39  536 |  North Carolina
  78  Diana Collins             =  +4.93      201  |   +2.13  231 |   +2.80   32 |  +42.76   29 |  Kentucky
  79  Chazadi Wright            =  +4.89      297  |   +3.38   61 |   +1.51  309 |  +22.94  286 |  Iowa
  80  McKenna Woliczko          =  +4.89      236  |   +3.92   31 |   +0.97  608 |  +26.48  211 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Gabby Minus               =  +4.88      199  |   +2.30  197 |   +2.58   51 |  +32.13  107 |  Tennessee
  82  Aaliyah Chavez            =  +4.86      204  |   +2.33  188 |   +2.53   55 |  +30.41  125 |  Oklahoma
  83  Gretchen Dolan            =  +4.85      144  |   +3.35   64 |   +1.50  311 |  +44.15   21 |  Illinois
  84  Kennedy Blair             =  +4.85      257  |   +3.10   82 |   +1.75  222 |  +29.71  136 |  Michigan St.
  85  Devin Coppinger           =  +4.85      217  |   +4.00   28 |   +0.85  699 |  +34.44   83 |  Washington
  86  Nevaeh Jackson            =  +4.81      281  |   +2.16  223 |   +2.65   42 |  +32.36  104 |  Butler
  87  Mykelle Richards          =  +4.77      182  |   +1.57  416 |   +3.20   12 |  +37.11   65 |  Alabama
  88  Libby Fandel              =  +4.76      297  |   +2.93   97 |   +1.83  190 |  +13.20  579 |  Kansas
  89  Lara Somfai               =  +4.75      227  |   +2.97   93 |   +1.78  212 |  +40.21   43 |  TCU
  90  Courtney Ogden            =  +4.74      153  |   +2.50  150 |   +2.25   91 |  +44.22   20 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Daniela Abies             =  +4.73      202  |   +2.68  125 |   +2.06  128 |  +22.61  296 |  St. John's (NY)
  92  Allison Weidner           =  +4.73      152  |   +2.88   98 |   +1.85  183 |  +45.15   16 |  Nebraska
  93  Uche Izoje                =  +4.73      284  |   +2.46  160 |   +2.27   88 |  +19.69  374 |  Syracuse
  94  Clara Bielefeld           =  +4.73      192  |   +2.14  227 |   +2.59   49 |  +42.40   31 |  TCU
  95  Solè Williams             =  +4.71      269  |   +3.46   55 |   +1.24  444 |  +25.29  242 |  Florida St.
  96  Naomi White               =  +4.69      227  |   +3.48   50 |   +1.21  465 |  +24.52  258 |  Tennessee
  97  Favour Nwaedozi           =  +4.69      240  |   +2.86  100 |   +1.83  188 |  +25.41  240 |  Mississippi St.
  98  Grace Grocholski          =  +4.67      276  |   +2.49  152 |   +2.18  102 |  +23.46  274 |  Minnesota
  99  Ahnay Adams               =  +4.66      288  |   +2.61  137 |   +2.06  127 |  +28.43  161 |  Miami (FL)
 100  Shawnee Nordstrom         =  +4.57      231  |   +2.63  136 |   +1.94  156 |  +22.02  315 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Ava Heiden                =  +4.56      232  |   +1.94  283 |   +2.62   47 |  +25.25  244 |  Iowa
 102  Savannah Swords           =  +4.56      206  |   +2.69  124 |   +1.87  176 |  +38.71   53 |  Kentucky
 103  Jacy Abii                 =  +4.56      246  |   +2.82  108 |   +1.74  225 |  +30.61  124 |  Notre Dame
 104  Achol Akot                =  +4.56      232  |   +2.82  106 |   +1.73  233 |  +17.58  430 |  North Carolina
 105  KK Bransford              =  +4.50      216  |   +2.30  196 |   +2.20   97 |  +27.00  186 |  UCLA
 106  Oluchi Okananwa           =  +4.49      197  |   +3.53   48 |   +0.96  614 |  +29.58  140 |  Maryland
 107  Jordyn Jackson            =  +4.43      151  |   +2.79  109 |   +1.65  266 |  +32.59  101 |  Maryland
 108  Samyha Suffren            =  +4.43      228  |   +2.84  102 |   +1.59  286 |  +27.44  176 |  Virginia Tech
 109  Zya Vann                  =  +4.43      182  |   +2.74  119 |   +1.68  247 |  +36.95   68 |  Texas
 110  Gisella Maul              =  +4.40      262  |   +2.53  146 |   +1.87  177 |  +24.64  251 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Cearah Parchment          =  +4.39      142  |   +2.72  121 |   +1.67  255 |  +43.30   22 |  Illinois
 112  Jess-Mine Zodia           =  +4.39      170  |   +2.48  154 |   +1.92  162 |  +34.66   81 |  Miami (FL)
 113  Mackenly Randolph         =  +4.38      184  |   +3.78   36 |   +0.61  909 |  +33.51   93 |  Louisville
 114  Jada Richard              =  +4.38      256  |   +1.99  266 |   +2.38   74 |  +22.03  314 |  Ole Miss
 115  Giselle Janowski          =  +4.37      168  |   +1.94  284 |   +2.43   68 |  +28.13  167 |  Wisconsin
 116  Malia Samuels             =  +4.36      276  |   +2.12  232 |   +2.24   92 |  +26.43  214 |  Indiana
 117  Vernell Atamah            =  +4.35      183  |   +2.39  170 |   +1.96  151 |  +39.01   51 |  Vanderbilt
 118  Ashlyn Watkins            =  +4.34      192  |   +2.46  161 |   +1.88  172 |  +29.00  151 |  South Carolina
 119  Camille Williams          =  +4.29      107  |   +3.18   78 |   +1.11  520 |  +50.95    5 |  TCU
 120  Jessica Dimaro            =  +4.29      208  |   +1.82  328 |   +2.47   61 |  +28.76  154 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Nene Ndiaye               =  +4.28      294  |   +2.84  103 |   +1.45  338 |  +29.49  143 |  Oklahoma St.
 122  Amari Whiting             =  +4.28      223  |   +1.82  332 |   +2.46   63 |  +25.43  239 |  Iowa
 123  Taylor Feldman            =  +4.28      157  |   +2.20  211 |   +2.08  123 |  +25.62  234 |  High Point
 124  Me'Arah O'Neal            =  +4.27      199  |   +1.68  380 |   +2.59   50 |  +40.76   40 |  Kentucky
 125  Ashlyn Koupal             =  +4.27      168  |   +2.99   90 |   +1.28  424 |  +39.42   47 |  Nebraska
 126  Brihanna Crittendon       =  +4.26      149  |   +1.20  580 |   +3.05   20 |  +37.38   63 |  Texas
 127  Marta Llompart            =  +4.24      317  |   +2.95   95 |   +1.28  419 |  +24.39  261 |  Houston
 128  Sofia Ceppellotti         =  +4.17      283  |   +2.33  189 |   +1.84  185 |  +26.54  210 |  Texas St.
 129  Carys Baker               =  +4.15      233  |   +2.36  178 |   +1.79  204 |  +34.03   87 |  Louisville
 130  Maddie Webber             =  +4.14      119  |   +2.38  172 |   +1.76  217 |  +43.12   24 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Laci Steele               =  +4.13      204  |   +1.05  659 |   +3.08   18 |  +26.09  221 |  Wisconsin
 132  Desiree Wooten            =  +4.11      332  |   +2.76  112 |   +1.35  387 |  +13.77  554 |  NC State
 133  Tianna Chambers           =  +4.09      267  |   +2.19  215 |   +1.90  168 |  +28.65  156 |  Alabama
 134  Taliyah Henderson         =  +4.08      241  |   +1.96  276 |   +2.12  112 |  +22.49  298 |  Clemson
 135  Rashunda Jones            =  +4.08      248  |   +2.14  229 |   +1.94  158 |  +26.91  192 |  Arizona St.
 136  Destiny Jackson           =  +4.08       80  |   +2.34  187 |   +1.74  226 |  +59.01    1 |  Illinois
 137  Elif Istanbulluoglu       =  +4.08      186  |   +1.80  340 |   +2.28   87 |  +34.86   79 |  Louisville
 138  Taylor Stremlow           =  +4.07      184  |   +2.83  105 |   +1.24  445 |  +26.89  193 |  Iowa
 139  Khamil Pierre             =  +4.06      307  |   +2.85  101 |   +1.20  466 |  +14.09  548 |  NC State
 140  Zakiya Stephenson         =  +4.05      262  |   +1.51  438 |   +2.54   54 |  +14.54  527 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Divine Tumba              =  +4.04      158  |   +2.21  206 |   +1.83  191 |  +26.45  213 |  West Virginia
 142  Meredith Mayes            =  +4.02      153  |   +2.43  163 |   +1.59  285 |  +24.77  248 |  Abilene Christian
 143  Timea Gardiner            =  +4.02      195  |   +2.21  210 |   +1.81  196 |  +28.22  166 |  UCLA
 144  Kiyomi McMiller           =  +4.02      282  |   +2.53  145 |   +1.48  324 |  +12.66  609 |  Florida
 145  Sara Okeke                =  +4.02      176  |   +3.42   60 |   +0.60  917 |  +33.81   89 |  Southern California
 146  Alex-Anne Bessette        =  +4.00      179  |   +3.44   57 |   +0.55  966 |  +27.79  170 |  Iowa St.
 147  Chyra Evans               =  +3.99      233  |   +2.35  180 |   +1.64  269 |  +20.92  337 |  Utah
 148  Delaney Thomas            =  +3.99      173  |   +1.90  295 |   +2.08  119 |  +25.61  236 |  Duke
 149  Blanca Quinonez           =  +3.98      217  |   +1.10  637 |   +2.89   28 |  +15.58  499 |  UConn
 150  Shaila Nde                =  +3.97      335  |   +2.39  168 |   +1.57  291 |  +14.48  531 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Adriana Díaz              =  +3.96      170  |   +3.78   35 |   +0.17 1355 |  +29.67  139 |  Ohio St.
 152  Leila Wells               =  +3.95      261  |   +1.66  387 |   +2.29   84 |  +24.29  264 |  Virginia Tech
 153  Reese Beaty               =  +3.94      284  |   +2.21  209 |   +1.73  232 |  +21.05  336 |  Mississippi St.
 154  Jade Tillman              =  +3.93      168  |   +2.47  157 |   +1.46  336 |  +26.99  187 |  Ole Miss
 155  Zahirah Walton            =  +3.93      249  |   +1.75  354 |   +2.18  100 |  +17.81  423 |  West Virginia
 156  Leah Macy                 =  +3.92      279  |   +2.17  222 |   +1.75  219 |  +26.98  189 |  Notre Dame
 157  Talaysia Cooper           =  +3.92      213  |   +1.10  629 |   +2.81   30 |  +21.92  319 |  Ole Miss
 158  Jordan Lee                =  +3.91      278  |   +2.01  259 |   +1.89  169 |  +23.36  276 |  South Carolina
 159  Chloe Briggs              =  +3.89      246  |   +1.98  270 |   +1.91  164 |  +15.00  513 |  California Baptist
 160  Bri McDaniel              =  +3.89      172  |   +1.84  319 |   +2.05  129 |  +24.78  247 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Audi Crooks               =  +3.89      262  |   +2.63  134 |   +1.26  437 |  +30.10  129 |  Oklahoma St.
 162  McKinna Brackens          =  +3.88      242  |   +2.67  129 |   +1.22  455 |  +26.78  201 |  Arizona St.
 163  Taliah Scott              =  +3.88      306  |   +3.18   77 |   +0.70  823 |  +29.05  150 |  Baylor
 164  Fadima Tall               =  +3.88      290  |   +2.75  116 |   +1.13  506 |   +9.63  740 |  Princeton
 165  Kate Sears                =  +3.87      212  |   +2.21  207 |   +1.66  260 |  +26.84  197 |  Virginia Tech
 166  Sienna Harvey             =  +3.87      285  |   +2.01  262 |   +1.86  182 |  +21.51  328 |  Iowa St.
 167  Laila Hull                =  +3.87      175  |   +1.37  501 |   +2.50   58 |  +20.30  350 |  North Carolina
 168  Jana Sallman              =  +3.86      176  |   +1.54  430 |   +2.32   80 |  +16.43  472 |  Grand Canyon
 169  Tamar Singer              =  +3.85      285  |   +0.84  787 |   +3.01   22 |  +30.03  132 |  Butler
 170  Ashley Sofilkanich        =  +3.85      128  |   +1.94  286 |   +1.91  166 |  +45.52   14 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Amori Jarrett             =  +3.85      146  |   +2.17  220 |   +1.67  253 |  +22.28  301 |  Rhode Island
 172  Saniya Jackson            =  +3.84      239  |   +1.46  458 |   +2.38   76 |  +31.65  110 |  Butler
 173  Tatum Greene              =  +3.83      230  |   +1.88  305 |   +1.95  152 |  +26.56  209 |  Florida St.
 174  Kathy-Emma Otto           =  +3.82      160  |   +1.48  450 |   +2.34   78 |  +31.23  116 |  Michigan St.
 175  Brooklyn Meyer            =  +3.81      215  |   +3.60   47 |   +0.21 1319 |   +8.52  801 |  South Dakota St.
 176  Logan Nissley             =  +3.80      106  |   +1.96  277 |   +1.84  186 |  +43.26   23 |  Nebraska
 177  Alana Obianozie           =  +3.80      195  |   +1.82  334 |   +1.98  148 |  +21.38  331 |  Louisiana Tech
 178  Elodie Lutbert            =  +3.79      249  |   +2.67  127 |   +1.12  512 |  +26.99  188 |  Houston
 179  Kenzie Hare               =  +3.78      301  |   +2.11  233 |   +1.67  257 |  +24.59  254 |  Indiana
 180  Stailee Heard             =  +3.77      310  |   +2.84  104 |   +0.93  632 |  +26.79  200 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ryann Bennett             =  +3.77      158  |   +3.36   63 |   +0.40 1111 |  +32.06  108 |  Southern California
 182  Mia Woolfolk              =  +3.76      264  |   +2.14  228 |   +1.62  278 |  +28.86  152 |  Vanderbilt
 183  Bella Hines               =  +3.75      182  |   +2.00  264 |   +1.75  221 |  +39.74   46 |  TCU
 184  Aaliyah Moore             =  +3.74      186  |   +2.02  255 |   +1.72  235 |  +24.32  263 |  Tennessee
 185  Fatou Diakite             =  +3.74      243  |   +2.75  118 |   +1.00  590 |  +16.37  473 |  South Fla.
 186  Aaliyah Guyton            =  +3.74      147  |   +3.06   86 |   +0.68  841 |  +37.08   66 |  Illinois
 187  Avary Cain                =  +3.74      273  |   +3.08   84 |   +0.65  868 |  +21.52  327 |  Oregon
 188  Brynn McGaughy            =  +3.73      191  |   +2.47  159 |   +1.26  436 |  +34.07   86 |  Washington
 189  Karlee White              =  +3.71      324  |   +2.87   99 |   +0.85  702 |   +9.38  753 |  Harvard
 190  Meredith Venner           =  +3.70      157  |   +2.56  143 |   +1.14  504 |  +36.87   69 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Filipa Barros             =  +3.70      279  |   +2.39  169 |   +1.31  412 |  +17.55  432 |  Utah
 192  Olivia Jones              =  +3.69      330  |   +2.47  155 |   +1.22  456 |   +9.60  743 |  Harvard
 193  Taryn Barbot              =  +3.68      305  |   +2.43  164 |   +1.25  438 |  +27.13  181 |  Pittsburgh
 194  Kambree Taylor            =  +3.68      182  |   +2.17  221 |   +1.51  308 |  +26.09  222 |  BYU
 195  Trista Fayta              =  +3.68      289  |   +2.52  147 |   +1.15  493 |  +20.08  361 |  Illinois St.
 196  Rusne Augustinaite        =  +3.67      223  |   +1.54  431 |   +2.14  109 |  +23.41  275 |  Clemson
 197  Tjasa Turnsek             =  +3.67      251  |   +1.94  287 |   +1.73  230 |  +22.65  294 |  Iowa St.
 198  Sophia Vital              =  +3.65      235  |   +2.27  200 |   +1.38  362 |  +15.25  509 |  Rhode Island
 199  Naomi Jones               =  +3.64      226  |   +2.47  156 |   +1.17  484 |  +26.84  196 |  Alabama
 200  Mecailin Marshall         =  +3.64      205  |   +1.55  424 |   +2.09  118 |  +19.28  385 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Mia Pauldo                =  +3.63      375  |   +2.98   91 |   +0.65  871 |  +22.20  304 |  Rutgers
 202  Hannah Chicken            =  +3.63      239  |   +1.63  399 |   +2.00  141 |  +21.95  318 |  Illinois St.
 203  Tori Oehrlein             =  +3.63      165  |   +3.16   80 |   +0.47 1054 |  +27.17  179 |  Minnesota
 204  Maya Makalusky            =  +3.62      209  |   +2.36  179 |   +1.27  432 |  +28.49  160 |  Indiana
 205  Reese Ross                =  +3.60      263  |   +1.87  307 |   +1.73  229 |  +31.47  114 |  Baylor
 206  Macie Arzner              =  +3.60      159  |   +1.89  300 |   +1.71  237 |  +33.60   91 |  Pittsburgh
 207  Natalie Potts             =  +3.58      161  |   +1.94  285 |   +1.64  270 |  +39.37   48 |  Nebraska
 208  Maddi Stewart             =  +3.58      127  |   +0.95  721 |   +2.63   45 |  +42.78   28 |  Nebraska
 209  Justine Loubens           =  +3.56       76  |   +1.89  301 |   +1.68  251 |  +47.02   12 |  South Carolina
 210  Ace Austin                =  +3.56      364  |   +2.21  208 |   +1.35  380 |  +23.23  280 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jade Weathersby           =  +3.56      204  |   +2.20  214 |   +1.36  374 |  +13.37  569 |  Florida
 212  Kailey Woolston           =  +3.55      265  |   +1.92  290 |   +1.63  277 |  +21.05  335 |  BYU
 213  Danyella Mporokoso        =  +3.55      242  |   +3.29   70 |   +0.26 1260 |  +21.98  317 |  Illinois St.
 214  Gia Cooke                 =  +3.55      283  |   +2.50  149 |   +1.04  552 |  +16.70  457 |  West Virginia
 215  Alexia Weaver             =  +3.54      250  |   +1.84  318 |   +1.70  242 |  +16.32  475 |  Louisiana Tech
 216  Kymora Johnson            =  +3.54      322  |   +3.26   72 |   +0.27 1245 |  +11.47  659 |  Virginia
 217  Nunu Agara                =  +3.53      203  |   +1.52  435 |   +2.01  138 |  +26.97  190 |  Maryland
 218  Brooke Quarles-Daniels    =  +3.52       83  |   +1.48  451 |   +2.05  130 |  +43.10   25 |  South Carolina
 219  Diawna Carter-Hartley     =  +3.52      181  |   +2.64  132 |   +0.87  678 |  +17.42  436 |  Xavier
 220  Brinley Cannon            =  +3.51      250  |   +1.83  325 |   +1.69  246 |  +21.24  332 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Sara Sambolic             =  +3.49       98  |   +2.09  238 |   +1.40  358 |  +39.17   50 |  Michigan St.
 222  Autumn Fleary             =  +3.49      182  |   +1.86  311 |   +1.64  273 |  +22.58  297 |  Duke
 223  Erin Woodson              =  +3.48      214  |   +2.64  133 |   +0.85  703 |  +17.57  431 |  Abilene Christian
 224  Kennadi Williams          =  +3.48      160  |   +1.62  405 |   +1.87  178 |  +38.59   54 |  Nebraska
 225  Alicia Tournebize         =  +3.46       94  |   +1.17  595 |   +2.29   85 |  +42.36   32 |  South Carolina
 226  Edina Strausz             =  +3.45      227  |   +1.75  353 |   +1.70  241 |  +23.22  282 |  Tulane
 227  Cassie Gallagher          =  +3.44      254  |   +2.35  183 |   +1.09  535 |   +8.07  833 |  Marshall
 228  Lourdes Da Silva Costa    =  +3.43      243  |   +1.76  345 |   +1.67  256 |  +12.55  614 |  George Mason
 229  Lola Lampley              =  +3.43      159  |   +1.83  322 |   +1.60  284 |  +44.27   19 |  LSU
 230  Lena Girardi              =  +3.41      262  |   +2.38  173 |   +1.03  557 |  +18.34  407 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ari Long                  =  +3.41      333  |   +2.36  177 |   +1.04  551 |  +17.90  418 |  Oregon
 232  Meeyah Green              =  +3.40      136  |   +1.91  293 |   +1.49  321 |  +29.52  142 |  Clemson
 233  Laia Conesa               =  +3.40      237  |   +2.72  120 |   +0.67  847 |  +18.72  401 |  Utah
 234  Taissa Queiroz            =  +3.36      175  |   +1.57  414 |   +1.79  209 |  +18.10  413 |  North Carolina
 235  Anna Minaeva              =  +3.35      174  |   +2.22  204 |   +1.14  505 |  +42.97   27 |  LSU
 236  Meghan Andersen           =  +3.34      273  |   +1.71  366 |   +1.63  276 |   +9.68  738 |  Fairfield
 237  Natalie Kussow            =  +3.34      259  |   +2.35  181 |   +0.99  596 |  +21.60  325 |  Minnesota
 238  Melissa Guillet           =  +3.33      207  |   +2.47  158 |   +0.86  689 |  +21.47  329 |  Mississippi St.
 239  Madison Francis           =  +3.33      263  |   +2.75  114 |   +0.57  948 |  +20.23  351 |  Mississippi St.
 240  Janeya Grant              =  +3.32      201  |   +1.22  569 |   +2.10  115 |  +19.00  390 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ava Watson                =  +3.32      253  |   +1.55  425 |   +1.77  215 |  +21.83  322 |  Ohio St.
 242  Ehis Etute                =  +3.31      312  |   +3.45   56 |   -0.14 1700 |  +18.81  395 |  Oregon
 243  Ruby Whitehorn            =  +3.31      220  |   +1.96  275 |   +1.35  389 |  +26.38  215 |  Arizona St.
 244  Anovia Sheals             =  +3.30      313  |   +2.63  135 |   +0.67  850 |   +9.50  748 |  George Mason
 245  Shannon Dowell            =  +3.30      253  |   +1.95  281 |   +1.35  383 |  +21.70  323 |  California
 246  Lucia Yenes               =  +3.30      158  |   +2.36  176 |   +0.94  630 |  +19.29  384 |  San Francisco
 247  Macie Phifer              =  +3.30      206  |   +1.14  611 |   +2.16  106 |  +20.14  356 |  Mississippi St.
 248  Mailien Rolf              =  +3.29      252  |   +1.70  372 |   +1.59  288 |  +16.30  476 |  SMU
 249  Rachel Thatcher           =  +3.28      259  |   +2.46  162 |   +0.82  723 |  +12.35  622 |  Penn
 250  Fliss Henderson           =  +3.27      273  |   +1.83  326 |   +1.45  340 |   +7.94  841 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jessica Peterson          =  +3.27      255  |   +1.29  541 |   +1.98  149 |  +14.54  526 |  Auburn
 252  Saniya Burks              =  +3.26      279  |   +1.82  333 |   +1.45  341 |  +24.63  253 |  Texas St.
 253  Keziah Lofton             =  +3.26       99  |   +1.10  631 |   +2.16  107 |  +46.62   13 |  Oklahoma
 254  Claire O'Connor           =  +3.26      156  |   +1.89  299 |   +1.37  369 |  +22.04  312 |  Colorado
 255  Keanna Salave'a           =  +3.25      166  |   +1.06  654 |   +2.19   99 |  +18.77  398 |  Idaho
 256  Grace Ezebilo             =  +3.25      304  |   +1.34  513 |   +1.91  165 |  +13.75  555 |  SMU
 257  Sydney Benally            =  +3.24      251  |   +1.69  377 |   +1.55  301 |  +22.07  311 |  BYU
 258  Olivia Vukosa             =  +3.23      155  |   +0.54 1011 |   +2.69   38 |  +18.06  414 |  UConn
 259  Mary Moses Amaniyo        =  +3.22      202  |   +1.23  561 |   +1.98  147 |  +16.12  483 |  UTEP
 260  Ky'She Lunan              =  +3.22      263  |   +1.39  485 |   +1.82  193 |  +16.13  481 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Ambrosia Cole             =  +3.21      328  |   +0.91  741 |   +2.30   83 |  +16.00  487 |  Texas Tech
 262  Kennedy Sanders           =  +3.20      219  |   +1.42  471 |   +1.78  210 |  +17.29  441 |  Colorado
 263  Nevaeh Thomas             =  +3.20      279  |   +2.05  245 |   +1.15  497 |  +19.06  389 |  Illinois St.
 264  Taylor Barbot             =  +3.19      265  |   +2.36  175 |   +0.83  713 |  +27.46  175 |  Pittsburgh
 265  Ayanna-Sarai Darrington   =  +3.19      135  |   +2.09  237 |   +1.10  528 |  +32.22  105 |  Arizona St.
 266  Nya Smith                 =  +3.18      334  |   +1.75  352 |   +1.43  347 |  +16.19  479 |  Georgia
 267  Julia Scott               =  +3.18      130  |   +2.03  250 |   +1.15  499 |  +28.40  162 |  Clemson
 268  Anaya Hardy               =  +3.17      230  |   +1.30  539 |   +1.88  173 |  +27.03  184 |  Notre Dame
 269  Kennedy Cambridge         =  +3.16      276  |   +0.53 1019 |   +2.63   44 |  +21.18  333 |  Ohio St.
 270  Shania James              =  +3.16      279  |   +1.29  542 |   +1.86  179 |  +14.78  521 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Lili Krasovec             =  +3.14      202  |   +0.96  708 |   +2.18  103 |  +31.62  112 |  Butler
 272  Trinity Jones             =  +3.13      174  |   +1.85  312 |   +1.27  428 |  +25.89  224 |  Maryland
 273  Shay Bollin               =  +3.12      170  |   +2.02  257 |   +1.10  525 |  +23.98  268 |  Wisconsin
 274  Rhyan Mogel               =  +3.11      181  |   +1.25  557 |   +1.86  180 |  +20.23  352 |  Portland
 275  Hope Hassmann             =  +3.11      203  |   +2.38  171 |   +0.73  796 |  +15.32  508 |  Idaho
 276  Aniya Trent               =  +3.09      223  |   +1.38  493 |   +1.71  238 |  +23.30  278 |  Virginia Tech
 277  Katie Fiso                =  +3.08      367  |   +3.81   34 |   -0.73 2271 |  +16.44  471 |  Oregon
 278  Madison Greene            =  +3.08      201  |   +1.08  646 |   +2.00  143 |  +29.69  138 |  Vanderbilt
 279  Claire Johnson            =  +3.07      236  |   +1.96  274 |   +1.10  524 |  +12.53  615 |  Murray St.
 280  Mara Braun                =  +3.06      269  |   +2.07  242 |   +0.99  595 |  +20.16  355 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Gianna Corbitt            =  +3.04      211  |   +1.40  483 |   +1.64  274 |  +27.08  183 |  Miami (FL)
 282  Anete Adler               =  +3.02      106  |   +2.01  260 |   +1.01  578 |  +27.13  182 |  Colorado
 283  Aiyana Mitchell           =  +3.01      182  |   +1.63  400 |   +1.38  364 |  +28.65  157 |  Vanderbilt
 284  Olivia Hutcherson         =  +3.00      258  |   +1.31  528 |   +1.69  245 |   +7.33  880 |  Princeton
 285  Emilee Fox                =  +3.00      212  |   +3.31   68 |   -0.32 1896 |   +7.19  896 |  South Dakota St.
 286  Gina Garcia               =  +2.99      331  |   +2.24  202 |   +0.76  771 |  +12.78  602 |  Kansas St.
 287  Katie Collins             =  +2.98      241  |   +2.41  166 |   +0.57  946 |  +11.77  650 |  Penn
 288  Milan Brown               =  +2.98      319  |   +0.09 1411 |   +2.89   27 |  +15.13  511 |  Georgia
 289  Addison Bjorn             =  +2.97      128  |   +2.58  140 |   +0.40 1118 |  +36.43   71 |  Texas
 290  Kennedy Fauntleroy        =  +2.97      234  |   +2.57  142 |   +0.40 1112 |  +18.79  396 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Kennedie Shuler           =  +2.97      265  |   +2.06  244 |   +0.91  645 |   +8.65  792 |  Oregon St.
 292  Jayda Brown               =  +2.97      187  |   +0.21 1285 |   +2.76   34 |  +26.25  219 |  Tulane
 293  Mackenzie Nelson          =  +2.96      305  |   +0.02 1475 |   +2.94   25 |  +17.13  447 |  Clemson
 294  Maddyn Greenway           =  +2.95      150  |   +1.71  369 |   +1.25  441 |  +38.47   56 |  Kentucky
 295  Grace McCallop            =  +2.95      198  |   +1.12  625 |   +1.83  189 |  +21.68  324 |  Arkansas
 296  Arisa Ihara               =  +2.94      276  |   +2.18  216 |   +0.76  776 |  +15.67  495 |  Richmond
 297  Lay Fantroy               =  +2.94      249  |   +1.13  617 |   +1.81  197 |  +24.55  255 |  Texas St.
 298  Emily McDonald            =  +2.93      155  |   +2.16  225 |   +0.78  755 |  +35.16   78 |  Kentucky
 299  Qadence Samuels           =  +2.93      304  |   +2.31  195 |   +0.62  897 |  +11.22  668 |  NC State
 300  Mya Babbitt               =  +2.92      212  |   +2.08  239 |   +0.84  709 |  +23.23  281 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Aneisha Scott             =  +2.92      321  |   +2.29  198 |   +0.63  891 |  +14.09  547 |  Richmond
 302  Candy Edokpaigbe          =  +2.91      234  |   +1.08  644 |   +1.83  187 |  +14.09  549 |  San Francisco
 303  Kassie Ingram             =  +2.90      215  |   +1.24  560 |   +1.66  264 |   +9.71  734 |  Marshall
 304  Tabitha Betson            =  +2.90      169  |   +1.82  330 |   +1.08  539 |  +30.36  127 |  Michigan St.
 305  Nikki Kerstein            =  +2.89      156  |   +1.21  576 |   +1.68  248 |  +25.63  233 |  Wisconsin
 306  Jacey Boesel              =  +2.87      145  |   +1.55  420 |   +1.32  405 |  +17.79  425 |  Idaho
 307  Zennia Thomas             =  +2.87      219  |   +2.34  186 |   +0.52  999 |  +25.64  232 |  Rutgers
 308  Skye Belker               =  +2.87      290  |   +1.30  533 |   +1.56  297 |   +7.79  845 |  Princeton
 309  Lulu Twidale              =  +2.86      292  |   +1.74  357 |   +1.12  517 |  +20.06  363 |  California
 310  Alancia Ramsey            =  +2.86      228  |   +1.69  378 |   +1.17  481 |  +26.57  207 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lainie Douglas            =  +2.86      217  |   +1.49  445 |   +1.37  366 |  +11.61  653 |  Missouri St.
 312  Savannah Henderson        =  +2.84      228  |   +2.61  138 |   +0.23 1291 |  +23.49  272 |  Florida St.
 313  Bree Robinson             =  +2.83      301  |   +0.84  786 |   +1.99  144 |  +10.25  708 |  James Madison
 314  Sa'Myah Smith             =  +2.83      220  |   +1.94  288 |   +0.89  662 |  +26.82  198 |  Oklahoma
 315  Esmeralda Enriquez        =  +2.83      283  |   +2.03  251 |   +0.80  735 |  +23.23  279 |  Houston
 316  Kaniya Boyd               =  +2.83      254  |   +1.04  665 |   +1.79  207 |  +15.65  497 |  Texas A&M
 317  Hilke Feldrappe           =  +2.82      274  |   +0.41 1115 |   +2.41   71 |   +6.56  941 |  Columbia
 318  Ruby Perkins              =  +2.82      286  |   +1.01  675 |   +1.81  199 |  +20.06  362 |  California
 319  Zoey Ward                 =  +2.81      343  |   +2.76  111 |   +0.05 1489 |  +13.20  580 |  DePaul
 320  Natasa Tausova            =  +2.80      122  |   +1.79  341 |   +1.02  570 |  +22.00  316 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Ny'Ceara Pryor            =  +2.80      239  |   +1.41  480 |   +1.39  359 |  +15.52  502 |  St. John's (NY)
 322  Elsa Lemmilä              =  +2.79      216  |   +0.40 1124 |   +2.38   72 |  +22.26  303 |  Ohio St.
 323  Jocelyn Faison            =  +2.78      147  |   +1.15  604 |   +1.64  272 |  +23.94  269 |  Iowa
 324  Bella Flemings            =  +2.77      166  |   +1.80  338 |   +0.97  607 |  +20.49  345 |  Duke
 325  Cali Smallwood            =  +2.77      136  |   +2.02  254 |   +0.75  786 |  +25.58  237 |  Mississippi St.
 326  Isimenme Ozzy-Momodu      =  +2.76      153  |   +2.01  258 |   +0.75  785 |  +30.90  121 |  Oklahoma
 327  Addison Baxter            =  +2.74      221  |   +0.95  718 |   +1.79  208 |  +16.92  453 |  Miami (OH)
 328  Emily McElmurry           =  +2.73      171  |   +1.75  350 |   +0.97  606 |  +10.30  706 |  Eastern Wash.
 329  Nevaeh Foster             =  +2.73      248  |   +1.82  327 |   +0.90  656 |  +12.22  627 |  UIC
 330  Gracie Merkle             =  +2.72      160  |   +1.39  487 |   +1.33  394 |  +24.55  257 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Judit Valero              =  +2.72      243  |   +0.77  831 |   +1.94  155 |  +29.18  147 |  Butler
 332  Kennedy Klick             =  +2.71      121  |   +1.62  404 |   +1.09  533 |  +26.92  191 |  Minnesota
 333  Madalena Amaro            =  +2.71      263  |   +0.77  838 |   +1.94  157 |  +14.01  551 |  Monmouth
 334  Mafalda Monteiro          =  +2.71      174  |   +0.76  848 |   +1.95  154 |  +13.03  590 |  Bowling Green
 335  Shailyn Pinkney           =  +2.71       85  |   +1.22  573 |   +1.49  318 |  +22.09  309 |  Seton Hall
 336  Khady Leye                =  +2.71      249  |   +3.49   49 |   -0.78 2322 |  +12.20  628 |  NC State
 337  Sophie Glancey            =  +2.71      245  |   +3.08   85 |   -0.38 1957 |   +9.63  741 |  Santa Clara
 338  Samantha Voll             =  +2.71      157  |   +1.37  495 |   +1.34  393 |  +12.57  613 |  St. Thomas (MN)
 339  Jhai Johnson              =  +2.70      163  |   +1.13  615 |   +1.57  296 |  +30.10  128 |  Vanderbilt
 340  Taylor Barnes             =  +2.70      289  |   +1.42  473 |   +1.28  426 |  +20.37  349 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Crystal Henderson         =  +2.70      292  |   +1.66  386 |   +1.04  553 |  +22.88  287 |  Texas St.
 342  Rylie Theuerkauf          =  +2.69      219  |   +1.37  499 |   +1.33  398 |  +21.54  326 |  Tennessee
 343  Rainey Welson             =  +2.69      155  |   +0.98  694 |   +1.71  236 |  +28.29  164 |  Maryland
 344  Halle Vice                =  +2.69       97  |   +1.31  529 |   +1.38  363 |  +25.96  223 |  Marquette
 345  Saniyah Craig             =  +2.69      230  |   +1.84  320 |   +0.85  693 |  +12.01  640 |  Temple
 346  Phoenix Stotijn           =  +2.69      236  |   +1.35  508 |   +1.33  395 |  +14.91  514 |  Auburn
 347  Amiya Joyner              =  +2.68      179  |   +2.11  234 |   +0.57  945 |  +30.89  122 |  Louisville
 348  Adaline Sheplee           =  +2.67      235  |   +2.03  249 |   +0.64  881 |  +17.94  417 |  Wisconsin
 349  Fatmata Janneh            =  +2.67      196  |   +2.18  218 |   +0.49 1029 |  +20.20  354 |  Tennessee
 350  Zania Socka-Nguemen       =  +2.66      216  |   +1.45  461 |   +1.21  464 |  +24.27  265 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Kennedy Simpson           =  +2.66      144  |   +1.54  428 |   +1.12  513 |  +29.58  141 |  Tulane
 352  Pania Davis               =  +2.65      100  |   +1.80  339 |   +0.85  698 |  +34.14   85 |  Southern California
 353  Jordan Speiser            =  +2.65      254  |   +1.64  391 |   +1.00  579 |  +25.29  241 |  Oklahoma
 354  Mary-Anna Asare           =  +2.64      323  |   +2.13  230 |   +0.51 1010 |   +9.68  736 |  Virginia
 355  Ines Goryanova            =  +2.63      143  |   +1.64  398 |   +1.00  587 |  +35.76   75 |  Baylor
 356  Kylie Torrence            =  +2.63      215  |   +0.68  900 |   +1.95  153 |  +26.33  216 |  Alabama
 357  Stefanie Ingram           =  +2.63      303  |   +1.85  316 |   +0.78  750 |  +12.16  629 |  South Fla.
 358  Mia Moore                 =  +2.63      290  |   +1.15  600 |   +1.48  328 |  +15.35  507 |  Clemson
 359  Aaliyah Roberson          =  +2.62      250  |   +2.54  144 |   +0.08 1453 |  +24.71  249 |  Alabama
 360  Kalysta Martin            =  +2.62      139  |   +1.58  409 |   +1.03  556 |  +13.29  573 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Tori Schlagel             =  +2.61      205  |   +0.95  717 |   +1.66  261 |  +11.36  664 |  South Dakota
 362  Reniya Kelly              =  +2.61      239  |   +2.02  253 |   +0.58  934 |   +9.70  735 |  North Carolina
 363  Ja'Mia Harris             =  +2.60      247  |   +0.52 1035 |   +2.08  120 |  +13.09  585 |  Auburn
 364  Hailey Adams              =  +2.60      294  |   +0.13 1356 |   +2.47   62 |  +17.86  420 |  Rice
 365  Emily Fisher              =  +2.60      123  |   +0.85  784 |   +1.75  220 |  +36.46   70 |  Nebraska
 366  Callin Hake               =  +2.60      242  |   +0.66  921 |   +1.94  159 |  +24.63  252 |  Oklahoma St.
 367  Alisa Williams            =  +2.59      154  |   +1.23  567 |   +1.37  370 |  +26.56  208 |  Indiana
 368  Evelina Otto              =  +2.59      146  |   +1.88  306 |   +0.71  810 |  +20.58  342 |  Utah
 369  Jordin Blackmon           =  +2.59      200  |   +1.09  640 |   +1.50  314 |  +22.85  288 |  Rice
 370  Kyndal Walker             =  +2.59      117  |   +0.88  760 |   +1.71  239 |   +1.73 1276 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Madison Morson            =  +2.58      155  |   +1.14  606 |   +1.44  342 |  +24.89  245 |  Arizona St.
 372  Blessing Adebanjo         =  +2.58      173  |   +0.15 1338 |   +2.43   67 |  +19.88  368 |  Georgia
 373  Aurora Sørbye             =  +2.58      273  |   +2.22  205 |   +0.36 1154 |  +14.72  524 |  Wake Forest
 374  Zoe Borter                =  +2.58      213  |   +0.78  824 |   +1.80  201 |  +12.81  598 |  UC Santa Barbara
 375  Aga Makurat               =  +2.57      285  |   +1.49  443 |   +1.08  537 |  +19.92  366 |  Florida St.
 376  Dakota Howard             =  +2.57      220  |   +0.41 1116 |   +2.16  108 |  +17.72  428 |  Georgia
 377  Talexa Weeter             =  +2.56      151  |   +0.54 1015 |   +2.02  136 |  +28.22  165 |  Oklahoma St.
 378  LA Sneed                  =  +2.56      206  |   +2.82  107 |   -0.26 1832 |  +27.00  185 |  Oklahoma St.
 379  Jana El Alfy              =  +2.55      106  |   +0.89  754 |   +1.66  263 |  +22.80  289 |  UConn
 380  Nuria Jurjo               =  +2.55      181  |   +1.20  582 |   +1.35  385 |  +19.69  375 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Lauren Olsen              =  +2.55      259  |   +2.14  226 |   +0.41 1103 |  +11.07  674 |  California Baptist
 382  Johnea Donahue            =  +2.55      249  |   +2.06  243 |   +0.48 1035 |   +8.21  823 |  Georgetown
 383  Alexis Bordas             =  +2.53       97  |   +0.68  899 |   +1.85  184 |  +33.12   99 |  West Virginia
 384  Josephine Fontana         =  +2.53      238  |   +1.73  359 |   +0.80  732 |  +16.32  474 |  Richmond
 385  Leah Harmon               =  +2.53      187  |   +2.00  265 |   +0.53  990 |  +22.30  300 |  Minnesota
 386  Delaney Gibb              =  +2.53      268  |   +1.90  296 |   +0.63  895 |  +19.58  380 |  BYU
 387  Alisha Peavy              =  +2.53      200  |   +1.19  585 |   +1.33  396 |  +18.67  403 |  Tulsa
 388  Jill Jekot                =  +2.52      172  |   +1.64  392 |   +0.88  671 |   +3.93 1116 |  Saint Joseph's
 389  Maya Hernandez            =  +2.52      210  |   +1.45  462 |   +1.07  541 |  +17.39  437 |  LMU (CA)
 390  Maysen Hill               =  +2.52      215  |   +1.82  336 |   +0.70  822 |  +28.50  159 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Mataya Gayle              =  +2.51      235  |   +2.35  184 |   +0.17 1357 |  +10.57  690 |  Penn
 392  Zoe Best                  =  +2.51      237  |   +0.94  726 |   +1.57  295 |   +4.93 1039 |  Charlotte
 393  Rhema Collins             =  +2.50      193  |   +1.75  355 |   +0.75  783 |  +16.08  484 |  Texas Tech
 394  Brooke Moore              =  +2.50      134  |   +1.03  668 |   +1.46  333 |  +22.76  291 |  St. John's (NY)
 395  Morgan Stewart            =  +2.49      263  |   +2.38  174 |   +0.11 1418 |  +19.77  370 |  Florida St.
 396  Leah Philpotts            =  +2.48      134  |   +0.10 1398 |   +2.38   73 |  +20.01  365 |  Stony Brook
 397  Ellie Muller              =  +2.48      164  |   +2.32  193 |   +0.16 1367 |  +18.77  399 |  Missouri
 398  Johanna Potter            =  +2.47      142  |   +0.31 1188 |   +2.17  105 |  +17.59  429 |  Stony Brook
 399  Mary Carter               =  +2.45      295  |   +1.63  402 |   +0.83  715 |  +12.63  611 |  Wake Forest
 400  Lola Donez                =  +2.45      167  |   +0.96  712 |   +1.49  317 |  +13.30  572 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Jaylah Lampley            =  +2.43      300  |   +1.49  447 |   +0.94  629 |  +22.11  308 |  Rutgers
 402  Ella Uriarte              =  +2.42      198  |   +1.76  346 |   +0.66  858 |  +13.50  564 |  Idaho
 403  Taryn Sides               =  +2.42      369  |   +0.34 1167 |   +2.08  122 |  +11.10  672 |  Kansas St.
 404  Ahrray Young              =  +2.41      166  |   +0.88  758 |   +1.53  304 |  +11.90  646 |  UC Irvine
 405  Breona Hurd               =  +2.41      256  |   +1.83  324 |   +0.58  942 |  +10.22  709 |  Virginia
 406  Aniah Alexis              =  +2.40      279  |   +0.68  905 |   +1.73  234 |  +18.21  409 |  Rice
 407  Bralyah Miller            =  +2.40       86  |   +1.72  364 |   +0.68  843 |  +20.44  346 |  North Texas
 408  Carleigh Wenzel           =  +2.39      196  |   +0.99  687 |   +1.41  354 |  +23.63  271 |  Virginia Tech
 409  Olivia Tucker             =  +2.39       93  |   +1.41  476 |   +0.97  604 |  +27.70  172 |  St. John's (NY)
 410  Martina Anyango           =  +2.38      194  |   +1.69  376 |   +0.69  832 |  +17.11  449 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Evalyse Cole              =  +2.38      227  |   +0.60  972 |   +1.77  214 |   +5.70  988 |  Toledo
 412  Leia Edwards              =  +2.37      180  |   +1.84  317 |   +0.53  989 |   +6.35  948 |  Lehigh
 413  Lainey Spear              =  +2.37      159  |   +1.46  460 |   +0.91  649 |  +18.98  391 |  Portland
 414  Ja'Quoia Jones-Brown      =  +2.36      156  |   +1.36  502 |   +1.00  581 |  +15.73  491 |  James Madison
 415  Gigi Bower                =  +2.36      101  |   +1.36  503 |   +1.00  586 |  +13.60  560 |  Ohio
 416  Aryss Macktoon            =  +2.36      144  |   +0.99  685 |   +1.36  372 |  +22.20  305 |  Mississippi St.
 417  Mary Ashley Stevenson     =  +2.35      248  |   +0.62  958 |   +1.73  231 |   +6.12  965 |  Columbia
 418  Adeang Ring               =  +2.35      158  |   +1.23  562 |   +1.12  514 |  +14.39  537 |  Virginia
 419  Tiffany Barbosa           =  +2.34       94  |   +1.96  278 |   +0.39 1129 |  +26.45  212 |  Portland
 420  Asha Sra                  =  +2.34      145  |   -0.01 1501 |   +2.35   77 |  +24.83  246 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Julianna LaMendola        =  +2.34      212  |   +1.41  475 |   +0.92  635 |  +16.59  463 |  Miami (OH)
 422  Journey Houston           =  +2.33      177  |   +1.56  417 |   +0.77  762 |  +20.38  348 |  Iowa
 423  Aubrey Shaw               =  +2.32      163  |   +0.51 1039 |   +1.81  198 |  +11.56  654 |  Harvard
 424  Amber Tretter             =  +2.32      172  |   +0.63  954 |   +1.69  244 |  +20.09  358 |  Miami (OH)
 425  Kristina Ouimette         =  +2.31      193  |   +1.72  362 |   +0.59  930 |   +6.79  928 |  Green Bay
 426  Kendall Bennett           =  +2.31      330  |   +1.33  516 |   +0.97  603 |   +2.61 1209 |  Binghamton
 427  Kathy Kersaint            =  +2.31      236  |   +0.80  817 |   +1.51  310 |  +12.28  625 |  Monmouth
 428  Payton Hull               =  +2.30      210  |   +1.30  540 |   +1.01  577 |  +14.86  515 |  Abilene Christian
 429  Nyla Brooks               =  +2.30      299  |   +2.35  182 |   -0.05 1584 |   +8.98  772 |  North Carolina
 430  Jamisyn Stinson           =  +2.30      164  |   +1.83  321 |   +0.47 1053 |   +8.05  836 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Alana Reddy               =  +2.30      179  |   +0.63  950 |   +1.67  258 |   +7.39  877 |  Lehigh
 432  Ariyana Cradle            =  +2.29      179  |   +0.89  756 |   +1.41  355 |  +26.89  194 |  Louisville
 433  Mikaia Litza              =  +2.29      359  |   +2.32  190 |   -0.03 1562 |  +12.35  621 |  DePaul
 434  Gracie Grzesk             =  +2.29      155  |   +2.72  122 |   -0.43 2003 |  +10.01  716 |  Green Bay
 435  Albina Syla               =  +2.28      191  |   +1.41  479 |   +0.86  682 |  +23.09  283 |  California
 436  Kamora Pruitt             =  +2.27      177  |   +0.84  792 |   +1.43  346 |  +12.70  607 |  NC State
 437  Julia Dalan               =  +2.27      153  |   +0.96  710 |   +1.31  407 |  +19.66  377 |  Portland
 438  Tateyoina Harris          =  +2.27      172  |   +1.38  489 |   +0.89  666 |   +6.93  916 |  Coastal Carolina
 439  Natassja Kolff            =  +2.27       78  |   +0.69  890 |   +1.57  292 |  +37.45   60 |  Rutgers
 440  Daniela López             =  +2.26      228  |   +0.53 1027 |   +1.74  227 |   +7.15  898 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Tanja Valancic            =  +2.26      208  |   +1.11  626 |   +1.15  491 |   +0.77 1359 |  Washington St.
 442  Alyssa Latham             =  +2.26      177  |   +1.58  410 |   +0.68  840 |  +20.39  347 |  Virginia Tech
 443  Aliyahna Morris           =  +2.26      227  |   +1.58  412 |   +0.68  842 |   +3.67 1143 |  Arizona
 444  Olivia Anderson           =  +2.26      115  |   +0.63  948 |   +1.62  279 |  +17.80  424 |  UC Santa Barbara
 445  GiGi Gamble               =  +2.25      282  |   +1.13  621 |   +1.12  509 |  +11.47  660 |  Monmouth
 446  Alyssa Sand               =  +2.25      183  |   +0.94  725 |   +1.31  410 |   +9.26  756 |  St. Thomas (MN)
 447  Divine Dibula             =  +2.25      225  |   +1.85  315 |   +0.40 1121 |  +12.81  600 |  Monmouth
 448  Jailyn Banks              =  +2.24      231  |   +0.21 1280 |   +2.03  134 |  +14.43  533 |  Georgia
 449  Jillian Huerter           =  +2.24      217  |   +1.82  329 |   +0.42 1096 |   +7.75  852 |  Fairfield
 450  Kaelyn Hamilton           =  +2.24      220  |   +1.88  303 |   +0.36 1161 |  +22.26  302 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Kayla Nelms               =  +2.24      144  |   +2.65  131 |   -0.42 1986 |  +31.12  119 |  Baylor
 452  Laniah Wills              =  +2.23      144  |   +2.32  191 |   -0.09 1633 |  +27.98  168 |  Butler
 453  Kaleo Anderson            =  +2.21      158  |   +0.43 1099 |   +1.78  211 |  +22.47  299 |  Virginia Tech
 454  Jadyn Donovan             =  +2.21       91  |   +0.59  980 |   +1.62  280 |  +25.62  235 |  Duke
 455  Ann Zachariah             =  +2.21      206  |   +1.67  383 |   +0.54  983 |  +14.25  542 |  VCU
 456  Anya McKenzie             =  +2.21      115  |   +1.43  466 |   +0.78  754 |  +19.20  386 |  New Hampshire
 457  Taya Ellis                =  +2.20      170  |   +0.53 1026 |   +1.67  252 |  +26.81  199 |  Butler
 458  Brooke Coffey             =  +2.20       92  |   +0.32 1177 |   +1.88  174 |  +39.23   49 |  Alabama
 459  Clare Coyle               =  +2.19      246  |   +0.88  761 |   +1.31  408 |   +9.56  745 |  Furman
 460  Tootie Lockett            =  +2.19      204  |   +1.28  545 |   +0.91  643 |  +17.87  419 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Reychel Douglas           =  +2.19      136  |   +0.69  891 |   +1.49  315 |  +22.61  295 |  Rice
 462  Maggie Mendelson          =  +2.19      183  |   -0.42 1861 |   +2.60   48 |   +8.90  775 |  Pepperdine
 463  Jasmine Brown-Hagger      =  +2.18      134  |   +2.48  153 |   -0.29 1875 |  +32.51  103 |  Illinois
 464  Natalia Chavez            =  +2.18      117  |   +1.60  407 |   +0.58  940 |  +18.17  410 |  Abilene Christian
 465  Aubrey Beckham            =  +2.18      243  |   +0.10 1393 |   +2.08  121 |  +17.27  443 |  Georgia
 466  Laura Vilcinskas          =  +2.18      111  |   +1.54  429 |   +0.64  878 |  +38.19   58 |  TCU
 467  Anisa Akinola             =  +2.18      130  |   -0.31 1760 |   +2.49   59 |   +8.31  815 |  Queens (NC)
 468  Addison Deal              =  +2.18      255  |   +2.97   92 |   -0.80 2332 |  +16.61  461 |  Wisconsin
 469  Raegan McCowan            =  +2.17      316  |   +2.18  219 |   -0.00 1532 |  +19.34  383 |  Houston
 470  Emilee Skinner            =  +2.17      163  |   +1.04  663 |   +1.13  507 |  +17.29  442 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Amaya Stewart             =  +2.16      168  |   +1.95  282 |   +0.22 1308 |  +13.56  561 |  Rhode Island
 472  Averie Lower              =  +2.16      151  |   +1.30  536 |   +0.86  687 |  +25.70  229 |  Arizona St.
 473  Louann Battiston          =  +2.15      302  |   +0.14 1344 |   +2.01  139 |  +16.83  455 |  Rice
 474  Thalia Shepard            =  +2.15      229  |   -0.05 1538 |   +2.20   96 |   +1.97 1256 |  Towson
 475  Aina Cargol               =  +2.14      245  |   +0.54 1012 |   +1.60  283 |  +12.62  612 |  San Francisco
 476  Charnelle Hoof            =  +2.14      206  |   +0.50 1047 |   +1.64  271 |   +2.53 1217 |  Nicholls
 477  Brooklynn Haywood         =  +2.14      241  |   +1.72  363 |   +0.42 1100 |  +15.79  489 |  Oregon
 478  Riley Weiss               =  +2.13      312  |   +2.07  241 |   +0.06 1477 |   +4.14 1095 |  Columbia
 479  Emma Troxell              =  +2.13      140  |   +1.21  579 |   +0.92  634 |  +17.12  448 |  Abilene Christian
 480  Taylor Wilson             =  +2.13      237  |   +0.55 1008 |   +1.58  290 |   +7.53  868 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Kelsey Joens              =  +2.13      244  |   +0.76  842 |   +1.37  368 |   +2.17 1236 |  Villanova
 482  Kate Clarke               =  +2.12      343  |   +1.41  482 |   +0.71  808 |  +12.82  597 |  DePaul
 483  Sophie Swanson            =  +2.11      225  |   +2.18  217 |   -0.07 1605 |   +3.90 1118 |  Dayton
 484  Amayah Garcia             =  +2.11      164  |   +1.95  280 |   +0.17 1358 |  +25.54  238 |  Washington
 485  Ellie Brueggemann         =  +2.11      153  |   +2.31  194 |   -0.20 1764 |  +26.69  203 |  Oklahoma St.
 486  Safi Kolliegbo            =  +2.11      252  |   +1.32  524 |   +0.79  742 |   +3.62 1148 |  Delaware
 487  Camdyn Nelson             =  +2.10      304  |   +1.92  291 |   +0.18 1350 |   +5.40 1008 |  Northwestern
 488  Vittoria Blasigh          =  +2.10      423  |   +1.86  310 |   +0.24 1287 |   +9.06  765 |  UCF
 489  Camryn Tade               =  +2.10      271  |   +1.39  486 |   +0.71  817 |   +7.03  911 |  Army West Point
 490  Adora Nwude               =  +2.10      152  |   +0.52 1029 |   +1.57  293 |  +17.18  445 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Doneelah Washington       =  +2.09      190  |   +1.13  618 |   +0.97  612 |  +19.70  373 |  Ole Miss
 492  Libby Hutton              =  +2.09      169  |   +1.93  289 |   +0.16 1366 |  +12.76  604 |  Boise St.
 493  Marya Boiko               =  +2.09       90  |   +0.77  837 |   +1.32  399 |  +31.62  113 |  Maryland
 494  Jaeden Pratt              =  +2.09      198  |   +1.33  519 |   +0.77  766 |  +19.52  381 |  Illinois St.
 495  Olivia Hamlin             =  +2.09      269  |   +1.99  268 |   +0.10 1438 |  +18.43  406 |  BYU
 496  Michaela Fairwell         =  +2.08      104  |   +2.10  236 |   -0.02 1553 |  +18.10  412 |  UC San Diego
 497  Savannah Catalon          =  +2.08      316  |   +0.41 1118 |   +1.67  254 |   +3.23 1164 |  Seton Hall
 498  Fiona Hastick             =  +2.08      243  |   +1.02  673 |   +1.06  547 |   +7.24  886 |  Army West Point
 499  Heidi Williams            =  +2.07      260  |   +1.21  575 |   +0.86  688 |   +8.92  774 |  UMBC
 500  Jordan Marshall           =  +2.07      226  |   +0.37 1148 |   +1.70  240 |  +14.20  544 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  EJ Bender                 =  +2.07      137  |   +2.03  252 |   +0.04 1500 |   +6.19  961 |  Villanova
 502  Delanie Hill              =  +2.07      219  |   +1.92  292 |   +0.15 1381 |  +11.66  652 |  Rhode Island
 503  Niamya Holloway           =  +2.06      178  |   +0.20 1299 |   +1.86  181 |   +5.45 1003 |  Creighton
 504  Lilly Williams            =  +2.06      100  |   +1.41  477 |   +0.65  875 |  +30.61  123 |  Michigan St.
 505  Clare Valentine           =  +2.05      221  |   +0.42 1113 |   +1.63  275 |   +6.45  944 |  Idaho St.
 506  Sharni Reisinger          =  +2.05      160  |   +0.11 1381 |   +1.94  160 |  +16.63  459 |  Davidson
 507  Taliyah Logwood           =  +2.04      151  |   +1.78  344 |   +0.26 1259 |  +13.77  553 |  Temple
 508  Tiara Thompson            =  +2.04      121  |   -0.20 1663 |   +2.24   93 |  +20.21  353 |  UNCW
 509  Lani Smallwood            =  +2.04       96  |   +0.81  812 |   +1.23  449 |  +27.32  177 |  Mississippi St.
 510  Abbey Schreacke           =  +2.04      146  |   +1.61  406 |   +0.43 1084 |  +15.65  496 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Mariam Traore             =  +2.03       98  |   +1.73  361 |   +0.30 1216 |  +26.65  204 |  BYU
 512  Shayla Smith              =  +2.03      242  |   +0.93  732 |   +1.10  529 |  +10.06  715 |  Temple
 513  Sydney Bass               =  +2.03      175  |   +0.71  878 |   +1.31  406 |   +9.99  717 |  Loyola Maryland
 514  Bri Robinson              =  +2.03      139  |   +1.41  481 |   +0.62  903 |  +16.06  485 |  South Dakota
 515  LaNae' Corbett            =  +2.02      169  |   +0.04 1456 |   +1.99  146 |  +10.13  713 |  Elon
 516  Sitaya Fagan              =  +2.02      120  |   +1.70  371 |   +0.32 1196 |  +30.38  126 |  Southern California
 517  Marley Bell               =  +2.01      129  |   +1.82  335 |   +0.20 1331 |   +9.43  751 |  Bethune-Cookman
 518  Saniyah King              =  +2.01      209  |   -0.37 1814 |   +2.38   75 |   +5.95  974 |  Seton Hall
 519  Kyiah Prestridge          =  +2.01      214  |   +1.65  388 |   +0.36 1157 |  +16.16  480 |  Arkansas
 520  Journee Hampton           =  +2.01      211  |   +1.10  632 |   +0.91  648 |   +6.33  950 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Tutu Clayton              =  +2.01      264  |   +1.01  677 |   +1.00  588 |  +10.41  697 |  UIC
 522  Jalynn Bristow            =  +2.00      310  |   +0.11 1382 |   +1.89  170 |  +12.90  594 |  Texas Tech
 523  Ally Sweeney              =  +2.00      346  |   +2.20  213 |   -0.20 1761 |  +11.79  649 |  Richmond
 524  Savi Mi                   =  +2.00      145  |   +1.70  370 |   +0.30 1222 |  +15.39  506 |  San Francisco
 525  Elisabeth Aegisdottir     =  +2.00      140  |   +0.65  927 |   +1.35  390 |   +4.90 1042 |  Liberty
 526  Brooke Winchester         =  +1.99      111  |   +1.76  349 |   +0.24 1285 |  +11.54  657 |  North Florida
 527  Kyra Anderson             =  +1.99      163  |   +1.20  581 |   +0.79  747 |  +25.27  243 |  Texas St.
 528  Martina Borrellas         =  +1.98      178  |   +1.65  389 |   +0.33 1180 |  +12.13  631 |  Rhode Island
 529  GiGi Battle               =  +1.98      120  |   +1.56  419 |   +0.42 1091 |  +26.59  206 |  Indiana
 530  Ashley Knox               =  +1.98       88  |   +1.64  396 |   +0.34 1170 |  +21.92  320 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Danielle Osho             =  +1.98      233  |   +0.73  862 |   +1.24  443 |  +12.01  642 |  Auburn
 532  Carmen Richardson         =  +1.97      176  |   -1.23 2549 |   +3.20   11 |   +6.70  936 |  ETSU
 533  Edessa Noyan              =  +1.97       93  |   +1.67  384 |   +0.29 1228 |  +37.38   62 |  Nebraska
 534  Jianna Morris             =  +1.97      305  |   +1.89  298 |   +0.07 1461 |  +12.71  606 |  Arkansas
 535  Natalie Wetzel            =  +1.96      156  |   +1.58  411 |   +0.38 1134 |  +26.77  202 |  Miami (FL)
 536  Latazia Williamson        =  +1.96      177  |   +1.26  553 |   +0.70  824 |  +11.05  675 |  South Dakota
 537  Jami Hill                 =  +1.96      144  |   +1.69  375 |   +0.27 1255 |  +28.51  158 |  Pittsburgh
 538  Brianna McDermott         =  +1.96      173  |   +1.42  472 |   +0.54  984 |   +3.60 1151 |  Holy Cross
 539  Camryn Runner             =  +1.94      239  |   +1.26  555 |   +0.69  837 |  +14.32  539 |  Colorado St.
 540  Mallory Heyer             =  +1.94      288  |   +2.04  248 |   -0.10 1638 |  +16.91  454 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Kristen McMillan          =  +1.94      190  |   +0.58  990 |   +1.36  377 |  +13.25  574 |  Indiana St.
 542  Landon Forbes             =  +1.94      157  |   +1.44  465 |   +0.49 1027 |  +12.64  610 |  Missouri St.
 543  Ashanti Fox               =  +1.94      256  |   +1.37  496 |   +0.57  952 |   +5.08 1027 |  Elon
 544  Yasmeen Schmidt           =  +1.94      134  |   +1.35  507 |   +0.58  935 |  +12.15  630 |  Grand Canyon
 545  Emilie Bessell            =  +1.94      196  |   +1.14  607 |   +0.79  740 |  +11.56  655 |  Davidson
 546  Addy Brown                =  +1.94      180  |   +0.98  693 |   +0.96  618 |  +19.68  376 |  UCLA
 547  Ella Weaver               =  +1.93      248  |   +0.67  913 |   +1.26  433 |   +4.55 1068 |  Toledo
 548  Rachel Wirts              =  +1.93       81  |   +0.41 1114 |   +1.51  306 |  +13.08  586 |  Villanova
 549  Victoria Flores           =  +1.93       77  |   +0.44 1092 |   +1.48  325 |  +22.04  313 |  Rice
 550  Maya Foz                  =  +1.93      208  |   +0.98  695 |   +0.95  623 |   +7.58  864 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Dasha Biriuk              =  +1.92       79  |   +0.98  692 |   +0.95  625 |  +18.73  400 |  Grand Canyon
 552  Olivia Klanac             =  +1.92      209  |   +3.03   87 |   -1.10 2547 |   +4.37 1082 |  Coastal Carolina
 553  Grace Mbugua              =  +1.92      109  |   +0.65  934 |   +1.27  431 |  +33.31   97 |  Louisville
 554  Cristina Parrella         =  +1.91      116  |   +0.11 1385 |   +1.80  200 |  +11.50  658 |  Princeton
 555  Riley Makalusky           =  +1.91      135  |   +1.73  360 |   +0.18 1347 |  +18.71  402 |  Tennessee
 556  Orlagh Gormley            =  +1.91      266  |   +1.90  294 |   +0.00 1530 |   +2.81 1192 |  Providence
 557  Nyadieng Yiech            =  +1.90      273  |   +1.18  588 |   +0.72  801 |   +6.13  963 |  Grand Canyon
 558  Caitlin Kramer            =  +1.90      232  |   +0.93  731 |   +0.97  611 |  +14.84  516 |  Colorado St.
 559  Meadow Roland             =  +1.89      227  |   +1.22  570 |   +0.68  844 |   -0.92 1504 |  UNLV
 560  Dyani Ananiev             =  +1.89      160  |   +1.14  610 |   +0.76  774 |  +15.12  512 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Jaida Civil               =  +1.89      219  |   +0.72  869 |   +1.17  483 |  +17.15  446 |  Ole Miss
 562  Cyanne Coe                =  +1.89      204  |   +0.56  999 |   +1.33  397 |   +8.47  804 |  Fairfield
 563  Skylar Forbes             =  +1.88      261  |   +1.48  448 |   +0.40 1120 |  +13.54  562 |  West Virginia
 564  Myanna Hatchette          =  +1.88      274  |   +0.69  893 |   +1.19  468 |   +5.48 1002 |  Siena
 565  Jaliya Davis              =  +1.88      266  |   +1.37  494 |   +0.50 1017 |   +8.97  773 |  Kansas
 566  Sophie Burrows            =  +1.87      160  |   +1.98  269 |   -0.11 1655 |  +13.21  578 |  North Carolina
 567  Kinley Lewis              =  +1.87      130  |   +0.19 1308 |   +1.68  249 |  +13.15  582 |  James Madison
 568  Madison Naro              =  +1.86      203  |   +0.75  849 |   +1.11  523 |  +10.64  688 |  UC Santa Barbara
 569  Natalya Hodge             =  +1.86      204  |   +0.44 1095 |   +1.42  350 |  +13.65  556 |  Missouri
 570  Mariah Clayton            =  +1.86      212  |   +1.42  474 |   +0.45 1069 |  +13.37  570 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Alonya Waldon             =  +1.86      112  |   +2.43  165 |   -0.56 2122 |   +9.97  718 |  North Florida
 572  Jasmine Bascoe            =  +1.86      370  |   +2.10  235 |   -0.24 1811 |   +0.87 1355 |  Villanova
 573  Prasayus Notoa            =  +1.86      204  |   +1.55  421 |   +0.31 1208 |  +19.76  371 |  BYU
 574  Brianna Mead              =  +1.86      141  |   +0.97  702 |   +0.89  663 |   +7.69  858 |  North Florida
 575  Kaylah Turner             =  +1.86      235  |   +2.40  167 |   -0.55 2110 |   +9.17  759 |  Temple
 576  Lizzy Spaight             =  +1.85       98  |   +0.64  942 |   +1.21  459 |  +29.31  145 |  Texas
 577  Jacy Weisbrod             =  +1.85       81  |   +0.50 1053 |   +1.35  379 |  +33.55   92 |  Butler
 578  Karina Bystry             =  +1.85      176  |   +0.75  853 |   +1.10  527 |  +24.69  250 |  Butler
 579  Tyreona Sibley            =  +1.85      187  |   +1.26  556 |   +0.59  926 |  +17.05  452 |  Georgia
 580  Sarah Rambus              =  +1.84      244  |   +1.12  622 |   +0.72  799 |  +14.30  540 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Alexa Kinas               =  +1.84      247  |   +0.36 1155 |   +1.48  327 |  +16.20  478 |  Tulsa
 582  Ainaya Williams           =  +1.83      157  |   +0.88  769 |   +0.96  617 |  +11.44  662 |  Memphis
 583  MacKenzie Givens          =  +1.83      176  |   +1.53  434 |   +0.31 1210 |   +8.88  776 |  Marquette
 584  Hila Karsh                =  +1.82      125  |   +1.98  271 |   -0.15 1719 |  +13.14  583 |  Xavier
 585  Ja'Kahla Craft            =  +1.82      259  |   +0.25 1243 |   +1.57  294 |   +4.39 1079 |  Seton Hall
 586  Tayla Thomas              =  +1.82      151  |   +1.76  348 |   +0.06 1479 |  +20.58  343 |  Minnesota
 587  Gabby Grantham-Medley     =  +1.82      210  |   +2.05  246 |   -0.23 1800 |   +7.99  839 |  Duquesne
 588  Vivien Nejašmić           =  +1.82      146  |   +0.16 1328 |   +1.65  265 |   +3.62 1147 |  La Salle
 589  Riley Grohman             =  +1.80      156  |   +1.14  613 |   +0.67  854 |  +13.11  584 |  Abilene Christian
 590  Macie Mays                =  +1.80      226  |   +0.95  716 |   +0.84  705 |   +8.57  798 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Lily Zeinstra             =  +1.80      280  |   +1.43  467 |   +0.37 1144 |   -0.39 1461 |  FGCU
 592  Leyre Urdiain             =  +1.79       87  |   +0.88  766 |   +0.92  639 |  +25.79  228 |  Georgia Tech
 593  Lauren Johnson            =  +1.79      169  |   -0.23 1692 |   +2.02  135 |   +6.11  966 |  Utah Valley
 594  Rebecca Donnelly          =  +1.79      249  |   +1.99  267 |   -0.20 1760 |   +4.68 1058 |  UC Davis
 595  Olivia Downs              =  +1.79      190  |   +0.99  686 |   +0.80  733 |   +9.49  750 |  South Dakota
 596  Dee Alexander             =  +1.79      163  |   +1.68  382 |   +0.11 1422 |  +10.29  707 |  Cincinnati
 597  Brooke Zartman            =  +1.79      120  |   -0.39 1843 |   +2.18  101 |  +22.73  292 |  Miami (OH)
 598  Lauryn Madsen             =  +1.78      175  |   +0.60  976 |   +1.18  475 |   +7.66  860 |  UC Irvine
 599  Logyn Greer               =  +1.78      209  |   +0.64  945 |   +1.14  503 |  +13.60  559 |  Colorado
 600  Kennedy Austin            =  +1.77      236  |   +1.21  577 |   +0.56  960 |   +9.03  770 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Molly Lavin               =  +1.77      197  |   +1.00  681 |   +0.77  765 |   +5.88  981 |  Drexel
 602  Ja'Kyah Smith             =  +1.75      224  |   +0.68  907 |   +1.08  538 |  +20.56  344 |  Tulane
 603  Lauryn Swann              =  +1.75      143  |   +0.23 1269 |   +1.52  305 |  +26.87  195 |  Rutgers
 604  Jordan Hunter             =  +1.75      209  |   +1.30  532 |   +0.45 1071 |   +9.17  760 |  Memphis
 605  Emma Broliron             =  +1.74      121  |   +0.29 1201 |   +1.46  337 |  +23.48  273 |  Michigan St.
 606  Juliann Woodard           =  +1.74      337  |   +0.38 1141 |   +1.36  371 |   +6.90  919 |  High Point
 607  Raina Tomasicka           =  +1.74      207  |   +0.15 1336 |   +1.59  289 |   +9.75  730 |  New Mexico St.
 608  Channah Gannon            =  +1.74      148  |   +0.13 1353 |   +1.60  282 |   -3.29 1680 |  Southern Ind.
 609  Kendall Hendrix           =  +1.73      185  |   +0.30 1195 |   +1.43  348 |   +2.95 1180 |  Loyola Chicago
 610  Dymonique Maxie           =  +1.72      140  |   +0.78  825 |   +0.95  624 |   +8.08  831 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kylee Fox                 =  +1.72      215  |   +2.29  199 |   -0.56 2119 |   +8.21  824 |  Santa Clara
 612  Zachara Perkins           =  +1.72      314  |   +1.64  394 |   +0.08 1452 |  +18.96  392 |  Rutgers
 613  Halli Poock               =  +1.71      307  |   +2.67  128 |   -0.96 2440 |   +7.39  878 |  Murray St.
 614  Abigail Wright            =  +1.71      293  |   +0.91  746 |   +0.80  730 |   +6.20  959 |  Harvard
 615  Addison Harris            =  +1.71      113  |   -0.36 1800 |   +2.06  125 |   -0.74 1489 |  Montana St.
 616  Florence Dallow           =  +1.70      143  |   +0.38 1135 |   +1.32  403 |  +17.86  421 |  Portland
 617  Lydia Chatira             =  +1.70      327  |   +1.49  446 |   +0.21 1316 |   +6.23  958 |  Harvard
 618  Zawadi Ogot               =  +1.70      126  |   +0.40 1126 |   +1.30  416 |  +12.28  626 |  Fresno St.
 619  Emma Schoen               =  +1.69      126  |   +1.75  351 |   -0.06 1595 |  +17.44  434 |  Richmond
 620  Lilly Taulelei            =  +1.69      144  |   +1.05  656 |   +0.64  879 |  +19.71  372 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Allie Turner              =  +1.69      298  |   +0.55 1004 |   +1.14  501 |   +4.80 1051 |  Gonzaga
 622  Olivia Jones              =  +1.69      267  |   +1.20  583 |   +0.49 1030 |  +22.07  310 |  Vanderbilt
 623  Ashley Singhateh          =  +1.69      271  |   +1.85  313 |   -0.17 1728 |   +7.40  876 |  Indiana St.
 624  Deborah Davenport         =  +1.68      104  |   +0.02 1469 |   +1.66  259 |  +25.83  227 |  Arizona St.
 625  Lyriq Mastin              =  +1.68      158  |   +0.18 1312 |   +1.50  312 |   +3.27 1162 |  Tennessee Tech
 626  Torin Rogers              =  +1.68      186  |   +0.04 1452 |   +1.64  268 |   +7.05  909 |  App State
 627  Sammie Wagner             =  +1.68      221  |   +1.82  331 |   -0.14 1703 |   +7.25  884 |  San Diego
 628  Inia Jones                =  +1.68      234  |   +1.78  343 |   -0.11 1649 |   +3.07 1168 |  Bradley
 629  Amy Terrian               =  +1.67      193  |   +0.24 1263 |   +1.44  344 |  +20.73  338 |  Michigan St.
 630  Caya Smith                =  +1.66      214  |   +1.34  512 |   +0.32 1189 |  +26.12  220 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Maddy Skorupski           =  +1.66      280  |   +1.83  323 |   -0.17 1733 |   +3.69 1140 |  Green Bay
 632  Peyton Gerdes             =  +1.65      277  |   +0.58  987 |   +1.07  543 |   +7.78  848 |  High Point
 633  Syvannah Dawson           =  +1.65      120  |   +0.86  778 |   +0.79  739 |  +16.62  460 |  St. John's (NY)
 634  Arianna Roberson          =  +1.65      141  |   +0.99  688 |   +0.66  856 |  +16.55  467 |  Duke
 635  Jadyn Atchison            =  +1.65      167  |   +1.50  440 |   +0.15 1378 |   +7.12  901 |  App State
 636  Lala Woods                =  +1.65      171  |   +1.10  634 |   +0.55  970 |   +7.01  912 |  Maine
 637  Lauren Whittaker          =  +1.65      245  |   +1.14  608 |   +0.51 1012 |   +5.63  995 |  Gonzaga
 638  Eva Ruse                  =  +1.65      234  |   +2.02  256 |   -0.37 1948 |   +6.67  937 |  San Diego
 639  Nylah Wilson              =  +1.64      137  |   +0.52 1038 |   +1.12  510 |  +17.43  435 |  West Virginia
 640  Sylvie Jackson            =  +1.64       78  |   +0.36 1150 |   +1.28  427 |  +19.82  369 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Taylor Young              =  +1.64      255  |   +1.68  381 |   -0.04 1573 |   +5.53 1001 |  Oregon St.
 642  Darrionna Howard          =  +1.64      159  |   +1.10  630 |   +0.53  987 |   -4.66 1794 |  N.C. A&T
 643  Desrae Kyles              =  +1.64      124  |   +0.66  919 |   +0.98  602 |  +16.45  469 |  Ole Miss
 644  Bonnie Deas               =  +1.63      162  |   -0.11 1594 |   +1.74  223 |  +20.05  364 |  UCLA
 645  Paris Gilmore             =  +1.63       85  |   +0.91  744 |   +0.72  800 |  +12.75  605 |  Marshall
 646  Zyanna Walker             =  +1.63      233  |   +0.53 1021 |   +1.10  530 |  +13.44  565 |  Colorado
 647  Tyi Skinner               =  +1.63      221  |   +1.13  620 |   +0.50 1021 |  +13.36  571 |  Syracuse
 648  Allison Kaminski          =  +1.63       83  |   +1.26  552 |   +0.36 1148 |   -4.70 1797 |  FDU
 649  Sara Mangan               =  +1.63      185  |   +1.87  308 |   -0.24 1808 |  +12.77  603 |  Portland
 650  Dani Ceseretti            =  +1.62      275  |   +1.85  314 |   -0.23 1795 |   +1.75 1274 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Kaety L'Amoreaux          =  +1.62      305  |   +1.72  365 |   -0.09 1636 |   +5.15 1022 |  Fairfield
 652  Kendall Puryear           =  +1.62      276  |   +0.70  888 |   +0.92  636 |  +10.14  712 |  South Fla.
 653  Madison O'Connor          =  +1.62       79  |   +0.41 1121 |   +1.21  458 |   +1.10 1334 |  Montana St.
 654  Eve Alexander             =  +1.62      134  |   +0.77  839 |   +0.85  692 |   +5.65  993 |  FGCU
 655  Maya Braxton-Young        =  +1.62      206  |   +0.96  706 |   +0.65  865 |   +9.90  722 |  New Hampshire
 656  Alicia Newell             =  +1.61      254  |   +1.05  658 |   +0.56  956 |   +3.77 1130 |  George Washington
 657  Dora Toman                =  +1.61      188  |   +0.73  866 |   +0.88  668 |  +15.69  494 |  Tulsa
 658  Kimora Fields             =  +1.61      143  |   +1.27  550 |   +0.34 1172 |  +18.21  408 |  Clemson
 659  Carmen Morales Romero     =  +1.61      144  |   +1.44  464 |   +0.16 1362 |  +14.75  523 |  Southern Ill.
 660  Aleah Snead               =  +1.60      160  |   +1.07  653 |   +0.54  982 |   +1.15 1325 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Emma Risch                =  +1.60      201  |   +1.10  628 |   +0.50 1025 |  +17.97  416 |  Florida St.
 662  Saroiya Ajomale           =  +1.60      246  |   +1.22  571 |   +0.38 1136 |   +9.57  744 |  Indiana St.
 663  Marissa Gingrich          =  +1.60      114  |   +0.13 1363 |   +1.47  330 |  +15.56  501 |  NJIT
 664  Ines Noguero              =  +1.60      219  |   +0.95  719 |   +0.65  873 |   +3.05 1170 |  Georgia Tech
 665  Amber Bullard             =  +1.59      176  |   +0.67  908 |   +0.91  642 |   +8.34  812 |  Cincinnati
 666  Kinley Asp                =  +1.58      239  |   +1.32  520 |   +0.26 1262 |   +5.19 1017 |  Marquette
 667  Ella Bobe                 =  +1.58      144  |   +1.05  661 |   +0.54  985 |   -3.89 1735 |  Southern Ind.
 668  Chloe Spreen              =  +1.58      121  |   +0.63  949 |   +0.95  627 |  +17.07  451 |  Illinois St.
 669  Dionna Gray               =  +1.57      128  |   -0.64 2080 |   +2.22   94 |   +7.75  851 |  Arizona
 670  La'Nya Foster             =  +1.57      235  |   +2.69  123 |   -1.12 2562 |   +8.50  803 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Lucile Jerome             =  +1.56      259  |   +2.26  201 |   -0.69 2228 |   +7.10  905 |  Xavier
 672  Erin Condron              =  +1.56      177  |   +0.16 1331 |   +1.41  356 |   +3.45 1156 |  UC San Diego
 673  Alicia Courthiau          =  +1.56      236  |   +1.54  427 |   +0.02 1515 |  +14.84  517 |  Wisconsin
 674  Ariel Little              =  +1.56      173  |   -0.19 1658 |   +1.76  218 |  +12.10  634 |  Stony Brook
 675  Queen Ikhiuwu             =  +1.56      127  |   +0.12 1366 |   +1.44  343 |  +14.54  528 |  Rhode Island
 676  Chelby Jordan             =  +1.56      298  |   +1.75  356 |   -0.19 1751 |   -5.23 1838 |  Belmont
 677  Aniya Hooker              =  +1.55      229  |   +2.01  261 |   -0.46 2026 |   +7.69  857 |  Santa Clara
 678  Louis Volker              =  +1.55      305  |   +1.86  309 |   -0.31 1894 |  +12.46  618 |  DePaul
 679  Kayla King                =  +1.54      172  |   +0.39 1130 |   +1.15  496 |  +17.38  438 |  Houston
 680  Grace Oliver              =  +1.54      219  |   +1.27  549 |   +0.27 1247 |   +4.80 1050 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Sa'Mya Wyatt              =  +1.54      189  |   +0.84  790 |   +0.70  825 |  +14.80  519 |  St. John's (NY)
 682  Ella Riggs                =  +1.54      122  |   +0.93  733 |   +0.61  908 |   -2.91 1652 |  Oakland
 683  Anna Shreeve              =  +1.54      141  |   -0.53 1966 |   +2.07  124 |   +8.46  805 |  Utah Valley
 684  Kyla Bryant               =  +1.53      186  |   +0.76  846 |   +0.77  758 |   +3.61 1150 |  Ga. Southern
 685  Mya Moore                 =  +1.53      231  |   +1.13  619 |   +0.40 1108 |   +3.02 1173 |  Creighton
 686  Emilija Dakic             =  +1.53      104  |   +0.71  875 |   +0.82  724 |  +20.64  341 |  Iowa St.
 687  Gabriella Kelley          =  +1.53      100  |   +0.88  763 |   +0.65  869 |  +14.40  534 |  Penn
 688  Allison Heathcock         =  +1.53      227  |   +0.30 1199 |   +1.23  448 |   +2.56 1215 |  Creighton
 689  Cassidy Geddes            =  +1.53      225  |   -0.45 1891 |   +1.97  150 |   +6.47  943 |  William & Mary
 690  Samirah Mamoudou          =  +1.53      140  |   +1.70  373 |   -0.17 1732 |   +0.28 1406 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Erica Gribble             =  +1.52       77  |   +1.48  449 |   +0.04 1496 |  +24.40  260 |  Virginia
 692  Emmie Streams-Stevens     =  +1.52      155  |   +1.48  452 |   +0.05 1491 |   -1.31 1527 |  Maine
 693  Whitley Rogers            =  +1.52      193  |   +1.40  484 |   +0.12 1412 |  +13.40  568 |  Arkansas
 694  Heidur Karlsdottir        =  +1.52      131  |   +1.16  598 |   +0.36 1158 |  +17.09  450 |  Colorado St.
 695  Hannah Wickstrom          =  +1.51      289  |   +1.70  374 |   -0.18 1745 |   +9.15  761 |  Purdue
 696  Jocelyn Land              =  +1.51      150  |   +1.37  500 |   +0.15 1380 |   +2.16 1239 |  Montana
 697  Brooke Bender             =  +1.51       97  |   +0.62  959 |   +0.89  664 |  +10.82  680 |  Villanova
 698  Júlia Garcia Roig         =  +1.51      249  |   +0.26 1233 |   +1.25  439 |   +3.68 1141 |  Drexel
 699  Teigh Yeast               =  +1.50      292  |   +0.07 1427 |   +1.44  345 |   +4.36 1083 |  Robert Morris
 700  Tzoana Tampakou           =  +1.50      189  |   +0.23 1268 |   +1.27  429 |  +12.00  643 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Brooke Wilson             =  +1.50      211  |   -0.06 1551 |   +1.56  299 |   +6.91  918 |  Army West Point
 702  Martina Boba              =  +1.50      170  |   +0.38 1136 |   +1.12  516 |  +10.85  678 |  Bryant
 703  Lily Carmody              =  +1.49      289  |   +0.95  722 |   +0.55  972 |   +4.97 1036 |  Northwestern
 704  Kate Hollifield           =  +1.49      200  |   +0.90  752 |   +0.59  921 |  +10.54  691 |  Western Caro.
 705  Aima Ofunrein             =  +1.49      176  |   +1.56  418 |   -0.07 1610 |   +3.89 1120 |  Brown
 706  Kamie Ellis               =  +1.49      112  |   +1.47  457 |   +0.02 1514 |   +7.42  875 |  Ohio
 707  Ivana Krajina             =  +1.49      105  |   +0.17 1325 |   +1.32  402 |  +21.12  334 |  LMU (CA)
 708  Dominique Nesland         =  +1.49      176  |   +1.57  413 |   -0.09 1628 |   +0.45 1385 |  Montana
 709  Gina Davorija             =  +1.49      262  |   +3.43   59 |   -1.94 2882 |  +12.38  620 |  DePaul
 710  McKenna Murphy            =  +1.48      231  |   +1.57  415 |   -0.09 1629 |  +12.85  596 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Elena Alvarez Castellanos =  +1.48      190  |   +0.26 1228 |   +1.22  454 |   +8.83  780 |  Davidson
 712  Ava Miles                 =  +1.48      105  |   +1.23  568 |   +0.25 1270 |  +32.52  102 |  Nebraska
 713  Tristen Taylor            =  +1.47      209  |   +0.75  855 |   +0.72  798 |   +9.77  729 |  Temple
 714  Sophia Gregory            =  +1.47      150  |   -0.33 1777 |   +1.80  202 |   +2.26 1229 |  Liberty
 715  Kejia Ran                 =  +1.46      139  |   +0.28 1205 |   +1.18  479 |  +13.07  587 |  Xavier
 716  Jenessa Cotton            =  +1.46      106  |   +0.19 1307 |   +1.27  430 |  +13.24  576 |  Sacramento St.
 717  Rayna Williams            =  +1.45      129  |   -0.55 1982 |   +2.00  142 |   -2.30 1610 |  A&M-Corpus Christi
 718  Olivia Johnston           =  +1.45      188  |   +0.40 1123 |   +1.05  550 |   +4.86 1046 |  Lehigh
 719  Aniah Smith               =  +1.45      121  |   +1.90  297 |   -0.45 2023 |   +0.95 1349 |  Jacksonville
 720  Brittany Harshaw          =  +1.45      247  |   +0.66  924 |   +0.79  743 |   +9.95  719 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Kate Novik                =  +1.45      230  |   +0.24 1259 |   +1.21  462 |  +10.90  677 |  South Fla.
 722  Harmonie Ware             =  +1.44      140  |   +0.43 1102 |   +1.01  573 |  +16.23  477 |  Georgia
 723  Erica Finney              =  +1.44      144  |   +1.64  395 |   -0.20 1767 |  +13.40  566 |  LMU (CA)
 724  Kortney Doman             =  +1.44      228  |   +0.55 1003 |   +0.88  669 |   +2.75 1197 |  Southern Utah
 725  Jaecy Eggers              =  +1.43      201  |   +1.55  422 |   -0.12 1666 |   +4.38 1080 |  Eastern Wash.
 726  Jamison Philip            =  +1.43       95  |   +0.15 1342 |   +1.28  420 |   +0.34 1399 |  Montana St.
 727  Kailyn Fields             =  +1.43      198  |   +0.91  740 |   +0.51 1006 |   +1.95 1258 |  Radford
 728  Jailynn Brill             =  +1.42      207  |   +0.46 1079 |   +0.96  616 |   +0.69 1368 |  East Texas A&M
 729  Awa Fane                  =  +1.42       94  |   +0.84  797 |   +0.59  932 |  +16.72  456 |  Stony Brook
 730  Yu Han Lin                =  +1.42      213  |   +0.84  795 |   +0.58  936 |   +3.98 1109 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Joy Egbuna                =  +1.42       91  |   +0.85  781 |   +0.57  953 |  +24.55  256 |  Florida St.
 732  Kayla Cooper              =  +1.42      291  |   +0.93  728 |   +0.48 1038 |   +8.44  807 |  Southern Ill.
 733  Kate Amelotte             =  +1.42      121  |   -0.26 1721 |   +1.68  250 |   +5.75  986 |  Creighton
 734  Grace Ndubueze            =  +1.42       81  |   -0.14 1613 |   +1.56  300 |  +23.88  270 |  Mississippi St.
 735  Hayleigh Breland          =  +1.41      257  |   +1.36  504 |   +0.06 1481 |  +10.65  686 |  Southern Miss.
 736  Hannah Kohn               =  +1.41      284  |   +1.19  586 |   +0.22 1304 |  +10.42  696 |  South Fla.
 737  Baylee Lowder             =  +1.41      170  |   +0.79  821 |   +0.63  896 |   +3.72 1136 |  Coastal Carolina
 738  Maren Westin              =  +1.41      123  |   +0.83  799 |   +0.58  939 |   +9.29  755 |  Green Bay
 739  Brittani Wells            =  +1.41      254  |   +1.27  547 |   +0.14 1388 |  +12.11  633 |  Louisiana Tech
 740  Grace Kingery             =  +1.41      297  |   +0.36 1149 |   +1.05  548 |   -5.87 1885 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Elina Aarnisalo           =  +1.41      151  |   +1.46  459 |   -0.05 1586 |  +15.51  503 |  UCLA
 742  Breanna Williams          =  +1.41      131  |   +1.63  401 |   -0.22 1788 |   +7.55  865 |  Arizona
 743  Shorna Preston            =  +1.41      106  |   -0.62 2059 |   +2.03  132 |  +10.36  701 |  FIU
 744  Taija Sta. Maria          =  +1.41      209  |   +0.02 1465 |   +1.38  361 |   +4.30 1085 |  Pepperdine
 745  Ines Garcia Monje         =  +1.41      131  |   +0.46 1081 |   +0.94  628 |   +9.74  732 |  Davidson
 746  Emmy Stout                =  +1.40      142  |   -0.00 1490 |   +1.40  357 |   +2.12 1243 |  Liberty
 747  Shelby Bowman             =  +1.40      137  |   +1.32  523 |   +0.08 1450 |   +5.88  980 |  Western Ill.
 748  Daejah Richmond           =  +1.40      200  |   +0.34 1161 |   +1.06  546 |  +10.49  694 |  Memphis
 749  Emma Leon                 =  +1.40       79  |   +1.31  531 |   +0.09 1444 |   +8.17  826 |  Liberty
 750  Chrysta Narcisse          =  +1.40      221  |   +0.04 1457 |   +1.36  375 |  +11.13  671 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Asani Ceaser              =  +1.40      150  |   +1.17  594 |   +0.22 1302 |   +7.22  888 |  Harvard
 752  Blair Baugus              =  +1.39      312  |   -0.08 1570 |   +1.47  331 |   +3.74 1133 |  Middle Tenn.
 753  Ksenija Scepanovic        =  +1.39      242  |   +0.53 1028 |   +0.87  680 |   +4.89 1043 |  Seton Hall
 754  Meri Kanerva              =  +1.38      282  |   +0.47 1073 |   +0.91  650 |   +6.80  927 |  Xavier
 755  Ava Schmidt               =  +1.38      109  |   +0.72  871 |   +0.66  862 |  +16.45  468 |  Santa Clara
 756  London Weaver             =  +1.38      134  |   -0.07 1560 |   +1.45  339 |  +10.71  684 |  Chattanooga
 757  Jasmyn Cooper-Derba       =  +1.38      301  |   +1.73  358 |   -0.35 1930 |   +4.12 1096 |  Northwestern
 758  Nohealani Stores          =  +1.38       80  |   +0.03 1463 |   +1.35  382 |  +16.01  486 |  UC Irvine
 759  Maia Jones                =  +1.38      223  |   +2.75  113 |   -1.38 2700 |   +6.94  915 |  Santa Clara
 760  Khyala Ngodu              =  +1.37      201  |   -0.10 1582 |   +1.47  332 |  +13.15  581 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Dani Carnegie             =  +1.37      236  |   +1.23  564 |   +0.14 1386 |  +17.37  439 |  Iowa
 762  Tierney Madigan           =  +1.37      248  |   +1.97  272 |   -0.59 2143 |   +0.46 1383 |  Milwaukee
 763  Molly Rullo               =  +1.37      256  |   +0.75  854 |   +0.62  898 |   +2.66 1203 |  Drexel
 764  Paloma Garcia Rosado      =  +1.37      151  |   +0.30 1197 |   +1.07  542 |   +2.88 1185 |  Hofstra
 765  Edie Clarke               =  +1.36      213  |   -0.46 1910 |   +1.82  192 |  +13.24  575 |  Clemson
 766  Koko Akridge              =  +1.36      245  |   -0.13 1606 |   +1.49  316 |   +8.58  797 |  Sacramento St.
 767  Ayanna Franks             =  +1.36      223  |   +0.96  705 |   +0.40 1119 |   -0.54 1471 |  Massachusetts
 768  Ava Uhrich                =  +1.36      214  |   +1.32  526 |   +0.04 1492 |   +2.61 1208 |  Southern Utah
 769  Cyriah Griffin            =  +1.35      176  |   +0.23 1265 |   +1.12  511 |  +10.64  687 |  VCU
 770  Marta Moscarella          =  +1.35      126  |   +1.27  551 |   +0.08 1446 |  +12.69  608 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Mary Hollensteiner        =  +1.35      165  |   +0.50 1048 |   +0.85  695 |   +8.68  791 |  Harvard
 772  Milena Lund               =  +1.35       83  |   +0.92  736 |   +0.43 1083 |  +14.52  529 |  UMass Lowell
 773  Addison Carr              =  +1.35      114  |   +0.70  887 |   +0.65  872 |  +24.23  266 |  Texas St.
 774  Raevin Washington         =  +1.35      215  |   +1.13  614 |   +0.22 1313 |   +8.54  799 |  Duquesne
 775  Maggie Hutka              =  +1.34      181  |   +0.65  925 |   +0.69  833 |   +3.99 1108 |  Idaho St.
 776  Bryn Martin               =  +1.34      131  |   +0.90  753 |   +0.45 1070 |  +22.77  290 |  Ohio St.
 777  Lilah Moore               =  +1.34       98  |   +0.58  986 |   +0.76  769 |   +1.22 1316 |  Northern Colo.
 778  TaTianna Stovall          =  +1.34      161  |   +1.09  639 |   +0.24 1276 |   +7.94  842 |  Chattanooga
 779  Trystan James             =  +1.34      198  |   +1.41  478 |   -0.08 1616 |   -2.53 1631 |  UNLV
 780  Caterina Piatti           =  +1.33      253  |   +1.51  437 |   -0.18 1744 |   +9.08  763 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Krista Lukasevica         =  +1.33      132  |   +0.76  841 |   +0.57  949 |  +11.43  663 |  UTEP
 782  Mekhia Chase              =  +1.33      176  |   +1.03  667 |   +0.30 1226 |   +8.62  794 |  Fresno St.
 783  Nasi Simmons              =  +1.32      134  |   +0.21 1287 |   +1.12  518 |   +6.44  945 |  Columbia
 784  Kameryn Dorsey            =  +1.32      208  |   +0.17 1319 |   +1.15  498 |   +3.43 1158 |  Binghamton
 785  Anna Foley                =  +1.32      152  |   +0.79  822 |   +0.54  981 |   +3.74 1134 |  Villanova
 786  Alyssa Jackson            =  +1.32      141  |   +0.89  755 |   +0.43 1082 |   +8.84  778 |  San Diego St.
 787  Avery Wagner              =  +1.32      221  |   +0.67  914 |   +0.66  864 |   +2.25 1230 |  Purdue Fort Wayne
 788  Malia Ruud                =  +1.32      151  |   -0.03 1522 |   +1.35  386 |   -0.99 1508 |  Washington St.
 789  Isabella Wesley           =  +1.32      208  |   +0.94  724 |   +0.37 1138 |   +1.83 1269 |  Brown
 790  Alexia Bujold             =  +1.31      240  |   +0.10 1394 |   +1.21  461 |   +5.55 1000 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Alice Veilleux            =  +1.31      255  |   +1.10  638 |   +0.22 1312 |   -0.61 1479 |  Bradley
 792  Kayla Jones               =  +1.31      212  |   +0.22 1275 |   +1.09  534 |  +12.98  592 |  LMU (CA)
 793  Destiny Thomas            =  +1.31      112  |   +2.05  247 |   -0.74 2287 |  +12.91  593 |  Murray St.
 794  Caliyah DeVillasee        =  +1.30      253  |   +0.85  780 |   +0.45 1065 |   +5.67  990 |  Cincinnati
 795  Paulina Hernandez         =  +1.30      162  |   +0.82  809 |   +0.48 1036 |   +5.67  991 |  Youngstown St.
 796  Destiny Agubata           =  +1.30      244  |   +1.33  518 |   -0.03 1558 |   +4.09 1097 |  Georgetown
 797  Amelia Pfeiffer           =  +1.30      116  |   +0.48 1071 |   +0.82  719 |   +7.13  900 |  Tennessee Tech
 798  Daniah Trammell           =  +1.29      179  |   +0.07 1426 |   +1.22  451 |  +13.90  552 |  Arkansas
 799  Emily Robinson            =  +1.27      343  |   +1.01  678 |   +0.27 1252 |  +11.24  667 |  Arkansas
 800  Kennedy Umeh              =  +1.27       94  |   +0.10 1407 |   +1.18  478 |   +3.48 1154 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Lana McCarthy             =  +1.27      130  |   +0.50 1055 |   +0.77  759 |   +7.79  847 |  Fairfield
 802  Eva Hamlil                =  +1.27      161  |   +0.72  872 |   +0.55  968 |   +8.72  787 |  New Mexico St.
 803  Anne Bair                 =  +1.27      205  |   +1.88  302 |   -0.61 2157 |   +3.72 1135 |  George Washington
 804  Ande'a Cherisier          =  +1.27       83  |   +0.66  916 |   +0.61  911 |  +27.72  171 |  Pittsburgh
 805  Kynnedi Davis             =  +1.27      212  |   +0.69  892 |   +0.57  944 |   +8.24  820 |  Southern Ill.
 806  Kierra Morrow             =  +1.27      175  |   -0.04 1528 |   +1.30  414 |   +4.25 1089 |  Elon
 807  Sienna Wolfe              =  +1.26      126  |   +2.00  263 |   -0.74 2282 |   +1.59 1288 |  Wofford
 808  Spela Brecelj             =  +1.26      204  |   +1.00  679 |   +0.26 1264 |   +9.81  728 |  California Baptist
 809  Reyleigh Hess             =  +1.26      169  |   +1.10  636 |   +0.16 1365 |  +10.35  702 |  California Baptist
 810  Mady Cartwright           =  +1.26      199  |   +0.51 1046 |   +0.75  780 |  +15.57  500 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Blanca Thomas             =  +1.26      134  |   +0.73  861 |   +0.52  997 |  +11.54  656 |  North Carolina
 812  Viki Matulevicius         =  +1.25      133  |   +0.62  962 |   +0.64  884 |   +3.01 1175 |  Towson
 813  Ana Pinheiro              =  +1.24      165  |   +0.90  750 |   +0.34 1168 |  +11.81  647 |  Idaho
 814  Hodaya Kabada             =  +1.24       86  |   +0.64  943 |   +0.60  915 |   +1.44 1299 |  CSUN
 815  Kobe Johnson              =  +1.24       89  |   +1.12  624 |   +0.12 1413 |  +11.27  666 |  UTEP
 816  London Caldwell           =  +1.23      142  |   +1.04  662 |   +0.19 1338 |   +4.33 1084 |  Delaware
 817  Ellie McDermid            =  +1.23      291  |   -0.13 1603 |   +1.36  376 |   -0.15 1442 |  Bradley
 818  Shelley Duchemin          =  +1.23      167  |   -0.26 1713 |   +1.49  320 |   +2.16 1238 |  Seattle U
 819  Grace McDonough           =  +1.23      207  |   +0.87  773 |   +0.36 1156 |   +8.74  785 |  James Madison
 820  Layla Davis               =  +1.22       91  |   +0.91  749 |   +0.31 1203 |   -5.41 1847 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Zoe Brooks                =  +1.22      154  |   +1.06  655 |   +0.16 1372 |   +8.07  834 |  NC State
 822  McKenzie Mathurin         =  +1.22      299  |   +2.35  185 |   -1.13 2567 |   +8.68  790 |  Missouri
 823  Evelyn Shane              =  +1.22      148  |   +1.10  633 |   +0.12 1414 |   +7.97  840 |  Saint Louis
 824  Katie Vasecka             =  +1.21      219  |   +1.81  337 |   -0.60 2148 |   +0.95 1347 |  South Dakota St.
 825  Kylie Ray                 =  +1.21      269  |   +1.49  444 |   -0.27 1848 |   +4.62 1063 |  San Diego
 826  Elisa Mevius              =  +1.21      266  |   +0.86  779 |   +0.36 1160 |   +2.82 1190 |  Green Bay
 827  Jessica Petrie            =  +1.21      167  |   +0.52 1037 |   +0.69  829 |  +18.00  415 |  Indiana
 828  Katie Reed                =  +1.21      137  |   +0.72  870 |   +0.49 1034 |  +13.21  577 |  Murray St.
 829  Jocelyn Schiller          =  +1.21      206  |   +0.65  926 |   +0.56  965 |   +1.47 1297 |  North Dakota St.
 830  Brooke Suttle             =  +1.20      243  |   +0.82  807 |   +0.38 1133 |   +7.24  887 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Diann Jackson             =  +1.20      144  |   +0.84  791 |   +0.36 1150 |   +0.17 1415 |  Buffalo
 832  Rylee Little              =  +1.20      165  |   +0.88  765 |   +0.32 1191 |  +15.93  488 |  Utah
 833  McKenna Johnson           =  +1.19      187  |   +1.37  498 |   -0.18 1737 |   +3.84 1125 |  Green Bay
 834  Loghan Johnson            =  +1.19      143  |   +0.57  995 |   +0.62  899 |  +14.35  538 |  UNCW
 835  Tahira Muhammad           =  +1.19      102  |   +0.88  764 |   +0.31 1199 |  +10.49  693 |  Dartmouth
 836  Lilli Onnela              =  +1.19      170  |   -0.00 1492 |   +1.19  469 |   +4.42 1074 |  Davidson
 837  Miyah Verse               =  +1.18      233  |   +0.34 1160 |   +0.84  708 |  +12.06  636 |  Texas A&M
 838  Kimmie Hicks              =  +1.18      114  |   +0.73  863 |   +0.45 1067 |  +15.46  504 |  UNCW
 839  Nataliyah Gray            =  +1.18      150  |   +0.21 1284 |   +0.97  609 |  +17.74  427 |  Tulane
 840  Kassidy Thompson          =  +1.18      166  |   +0.07 1429 |   +1.11  521 |   +9.56  747 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Mia Kalich                =  +1.18      185  |   +0.54 1016 |   +0.64  877 |   +5.92  976 |  Youngstown St.
 842  Kanija Daniel             =  +1.17      205  |   +0.51 1041 |   +0.66  860 |  +18.78  397 |  Tulane
 843  Sinai Douglas             =  +1.17      229  |   +1.38  492 |   -0.21 1770 |   -1.63 1552 |  FGCU
 844  Jordan Ode                =  +1.17      284  |   +1.34  511 |   -0.17 1734 |   +2.38 1222 |  Georgia Tech
 845  Maggie Warpus             =  +1.17      142  |   -0.01 1499 |   +1.18  476 |   +7.90  843 |  Oregon St.
 846  Praise Egharevba          =  +1.17      107  |   +0.62  961 |   +0.55  967 |   +8.53  800 |  UTSA
 847  Kimora Hughes             =  +1.17      128  |   -1.31 2593 |   +2.47   60 |   -3.28 1679 |  Troy
 848  Kyla Abraham              =  +1.16      108  |   +0.16 1333 |   +1.00  583 |  +25.88  225 |  Baylor
 849  Karisma Flores            =  +1.15      131  |   -0.11 1589 |   +1.26  435 |   +9.83  727 |  UC Santa Barbara
 850  Josie Agnew               =  +1.15      213  |   -0.11 1595 |   +1.26  434 |   +7.17  897 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Brooke Walker             =  +1.15      105  |   +0.69  897 |   +0.46 1058 |  +16.63  458 |  Colorado
 852  Maggie Cavanaugh          =  +1.14      262  |   +0.63  956 |   +0.52 1004 |   +6.85  923 |  New Hampshire
 853  Kayla Mount               =  +1.14      134  |   +0.52 1036 |   +0.62  900 |  +10.39  700 |  Western Caro.
 854  Caroline Dotsey           =  +1.14      202  |   +0.66  920 |   +0.48 1043 |   -0.12 1439 |  Massachusetts
 855  Hadley Thul               =  +1.13      200  |   +1.71  368 |   -0.58 2134 |   +0.23 1408 |  South Dakota St.
 856  Amiyah Reynolds           =  +1.13      128  |   +0.77  834 |   +0.35 1163 |   +2.42 1221 |  UT Arlington
 857  Neleigh Gessert           =  +1.12      180  |   +0.71  876 |   +0.41 1104 |   +1.11 1332 |  Creighton
 858  Kam Herring               =  +1.12       82  |   +0.68  903 |   +0.44 1074 |  +11.90  645 |  Marquette
 859  Atlee Vanesko             =  +1.12       98  |   +0.77  830 |   +0.35 1165 |  +26.63  205 |  Ohio St.
 860  Angelica Velez            =  +1.12      142  |   +0.96  713 |   +0.16 1360 |  +13.64  557 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Gift Ezekiel              =  +1.12       96  |   +0.56 1000 |   +0.56  962 |  +22.69  293 |  Iowa St.
 862  Rachael Okokoh            =  +1.12      121  |   -0.89 2304 |   +2.01  140 |  +18.95  393 |  Ole Miss
 863  Vanessa McManus           =  +1.12      189  |   +1.01  676 |   +0.11 1423 |  +10.70  685 |  Monmouth
 864  J'Adore Young             =  +1.12      224  |   +1.22  574 |   -0.10 1641 |   +1.68 1280 |  Providence
 865  Aolani Woldai             =  +1.11      180  |   -0.38 1817 |   +1.49  319 |   +9.65  739 |  UTEP
 866  Naomy Zonzon-Huyghe       =  +1.11      174  |   -0.35 1795 |   +1.46  335 |   +8.33  813 |  UC Santa Barbara
 867  Stephanie Okechukwu       =  +1.11      160  |   -0.24 1701 |   +1.35  384 |  +15.72  492 |  Texas Tech
 868  Karina Gordon             =  +1.11      170  |   +0.91  748 |   +0.20 1326 |   +1.14 1327 |  FGCU
 869  Winner Bartholomew        =  +1.11      154  |   +1.08  643 |   +0.03 1511 |   +6.73  932 |  Georgetown
 870  Ashlynn Brooke            =  +1.11      167  |   +0.78  826 |   +0.33 1181 |   +2.48 1219 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Alyssa Ervin              =  +1.11      262  |   +0.98  691 |   +0.13 1402 |   +7.33  881 |  Furman
 872  Theresa Hagans            =  +1.10      332  |   -0.18 1649 |   +1.28  422 |   +9.49  749 |  SMU
 873  Marie Outlay              =  +1.10      228  |   +0.58  993 |   +0.52 1003 |   -0.26 1453 |  Detroit Mercy
 874  Camryn Collins            =  +1.09      216  |   +0.65  929 |   +0.44 1073 |   +4.46 1071 |  Northeastern
 875  Marta Guilera             =  +1.09      126  |   -0.07 1562 |   +1.16  488 |   +4.17 1093 |  Winthrop
 876  Kierra Merchant           =  +1.09      150  |   +0.55 1005 |   +0.54  980 |   +5.21 1016 |  UTSA
 877  Destiny Thomas            =  +1.09      170  |   +1.11  627 |   -0.02 1547 |   +8.72  789 |  Memphis
 878  Keira Lindemans           =  +1.09       98  |   +1.23  565 |   -0.15 1715 |   +6.14  962 |  Oregon St.
 879  Laura Williams            =  +1.08      123  |   +0.36 1153 |   +0.73  795 |  +20.08  360 |  Southern California
 880  Sintija Aukštikalnytė     =  +1.08      141  |   +0.97  698 |   +0.11 1419 |  +12.49  616 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Anna Liepina              =  +1.08      124  |   +0.96  707 |   +0.12 1407 |  +23.01  285 |  Miami (FL)
 882  Gabby Casey               =  +1.08      208  |   +1.07  651 |   +0.01 1526 |   -1.99 1577 |  Saint Joseph's
 883  Kira Reynolds             =  +1.08      134  |   -0.09 1578 |   +1.17  482 |  +14.03  550 |  Colorado
 884  Heather Baymon            =  +1.07      182  |   +1.33  515 |   -0.26 1831 |   -2.68 1642 |  Northern Colo.
 885  Jess Ross                 =  +1.07      183  |   +0.67  912 |   +0.40 1106 |   -1.64 1553 |  Massachusetts
 886  Alaina Williams           =  +1.07      186  |   +0.83  801 |   +0.24 1279 |   +9.68  737 |  UMBC
 887  Keslyn Secrist            =  +1.07      261  |   +1.53  432 |   -0.46 2030 |   +6.90  920 |  Murray St.
 888  Talayah Walker            =  +1.06      292  |   +1.14  605 |   -0.08 1626 |   +2.58 1211 |  Georgia Tech
 889  Brooke Carlson            =  +1.06      131  |   +0.83  804 |   +0.24 1289 |  +21.41  330 |  Washington
 890  Amanda Muse               =  +1.06       83  |   +0.42 1109 |   +0.64  886 |  +20.67  339 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Amiya Moses               =  +1.05      148  |   +0.20 1294 |   +0.85  690 |   -1.48 1538 |  La Salle
 892  Eva Agba                  =  +1.05      228  |   +0.86  776 |   +0.19 1340 |   +6.95  914 |  New Mexico St.
 893  Belle Ratliff             =  +1.05      149  |   +0.61  967 |   +0.44 1076 |   +3.41 1159 |  North Florida
 894  Emmy Ersdala              =  +1.05       80  |   +0.34 1165 |   +0.71  816 |   +9.92  720 |  UC Davis
 895  Kendall Carruthers        =  +1.05      195  |   -0.17 1635 |   +1.21  460 |   +1.59 1289 |  Toledo
 896  Jordana Codio             =  +1.05      189  |   +0.22 1272 |   +0.82  720 |  +14.46  532 |  Georgia
 897  Laine McGurk              =  +1.04      255  |   +0.02 1476 |   +1.03  563 |   +2.17 1237 |  Drexel
 898  Nicole Torresani          =  +1.04      247  |   +0.17 1321 |   +0.87  679 |   +8.42  808 |  VCU
 899  Ivy Brown                 =  +1.04      158  |   +0.48 1068 |   +0.56  959 |   +8.37  809 |  Fresno St.
 900  Melicia Nelson            =  +1.04      113  |   +1.24  559 |   -0.20 1762 |   +5.27 1014 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Marley Washenitz          =  +1.04      171  |   +1.08  647 |   -0.04 1574 |   -1.51 1542 |  UNLV
 902  Macy Spencer              =  +1.04      271  |   +0.01 1484 |   +1.03  558 |   +7.71  856 |  VCU
 903  Nile Muguira Orbe         =  +1.04      108  |   +0.21 1283 |   +0.82  716 |   +2.65 1204 |  Western Mich.
 904  Jyah LoVett               =  +1.04      218  |   +0.23 1271 |   +0.81  728 |   +2.01 1253 |  Toledo
 905  Aspen Caldwell            =  +1.04      281  |   +0.28 1211 |   +0.76  772 |   +2.84 1189 |  Idaho St.
 906  Isi Etute                 =  +1.03      150  |   +0.92  737 |   +0.11 1416 |  +25.66  231 |  Texas
 907  Tamya Smith               =  +1.03      150  |   +1.50  441 |   -0.47 2034 |   +7.22  889 |  Memphis
 908  Leah Brooks               =  +1.03      118  |   -0.10 1584 |   +1.13  508 |  +25.83  226 |  Alabama
 909  Monet Dance               =  +1.03      175  |   +0.37 1145 |   +0.65  866 |   +6.25  955 |  William & Mary
 910  Cha Gardner               =  +1.03       92  |   +0.36 1152 |   +0.67  852 |   +3.76 1131 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  De'Naya Rippey            =  +1.02      170  |   +1.23  563 |   -0.21 1773 |   +7.78  849 |  Duquesne
 912  Aiyanna Perkins           =  +1.02      212  |   -0.16 1627 |   +1.18  474 |   -0.73 1488 |  Massachusetts
 913  Keira Scott               =  +1.02      179  |   +0.05 1448 |   +0.98  601 |  +14.80  518 |  Syracuse
 914  Jazzy Gipson              =  +1.02       79  |   +1.34  510 |   -0.32 1899 |   +1.92 1260 |  Fla. Atlantic
 915  Adriana Robles            =  +1.02      184  |   +0.92  738 |   +0.10 1430 |   +4.53 1069 |  UTSA
 916  Quanirah Montague         =  +1.02      168  |   +0.19 1306 |   +0.83  711 |   +8.26  817 |  Auburn
 917  Stella Szabo              =  +1.02      169  |   +1.23  566 |   -0.21 1775 |   -5.31 1841 |  Pacific
 918  Rhian Stokes              =  +1.02      103  |   -0.20 1671 |   +1.22  453 |   +1.04 1339 |  Saint Joseph's
 919  Aniyah Ruddock            =  +1.02      138  |   +0.26 1230 |   +0.76  768 |   +6.81  926 |  Arkansas St.
 920  J'Niya Weaver             =  +1.02      125  |   +1.38  490 |   -0.36 1940 |   -0.01 1435 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Mikayla Werner            =  +1.02      188  |   -0.78 2206 |   +1.80  203 |   +5.29 1013 |  St. Thomas (MN)
 922  Evyn Carrier              =  +1.01      134  |   +1.27  548 |   -0.26 1825 |  +11.09  673 |  UIC
 923  Ella Ryan                 =  +1.01      109  |   -0.02 1507 |   +1.03  561 |  +24.12  267 |  Arizona St.
 924  Magdalena Winter          =  +1.01      166  |   -0.27 1725 |   +1.28  423 |   +9.56  746 |  UIC
 925  Amaia Jackson             =  +1.01       90  |   +1.15  601 |   -0.14 1711 |  +20.13  357 |  Clemson
 926  Regan Williams            =  +1.00      144  |   +0.76  847 |   +0.25 1274 |   +8.14  828 |  Kansas
 927  Summer Bostock            =  +1.00       78  |   -0.31 1764 |   +1.32  404 |   +7.64  861 |  Northeastern
 928  Kiera Pemberton           =  +1.00      196  |   +0.79  820 |   +0.21 1315 |   +6.71  934 |  San Diego
 929  Layla Hays                =  +1.00       81  |   +0.01 1480 |   +0.99  594 |  +21.85  321 |  Iowa
 930  Evie Bruce                =  +1.00       86  |   +0.28 1206 |   +0.72  803 |  +11.91  644 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Gerda Raulusaityte        =  +1.00      177  |   +0.24 1250 |   +0.75  778 |   +0.13 1420 |  Arizona
 932  Anala Nelson              =  +1.00      221  |   +0.10 1400 |   +0.90  660 |   +4.16 1094 |  ETSU
 933  Ivona Djikanovic          =  +0.99      170  |   +1.03  666 |   -0.04 1577 |   +5.42 1006 |  St. Bonaventure
 934  Natalia Martinez          =  +0.99      291  |   -0.08 1566 |   +1.06  545 |   +3.59 1153 |  San Diego St.
 935  Ella Johnson              =  +0.99      100  |   -0.50 1939 |   +1.49  322 |   -3.75 1722 |  Montana St.
 936  Sina Höllerl              =  +0.98      117  |   +0.63  951 |   +0.35 1162 |  +27.95  169 |  Oklahoma
 937  Ava Andrews               =  +0.98      223  |   +0.75  856 |   +0.24 1288 |   +0.17 1416 |  Delaware
 938  Raven Preston             =  +0.98      187  |   +1.03  670 |   -0.04 1580 |   +3.87 1122 |  App State
 939  Kaylinn Bethea            =  +0.98      129  |   +1.35  506 |   -0.37 1949 |   -0.60 1475 |  Saint Joseph's
 940  Terrayah McCoy            =  +0.98      197  |   +1.76  347 |   -0.79 2325 |   -2.09 1589 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jasleen Green             =  +0.97      197  |   +1.67  385 |   -0.69 2227 |   +0.57 1373 |  Arizona
 942  Mya Pauldo                =  +0.97      193  |   -0.80 2231 |   +1.77  213 |  +18.65  404 |  Rutgers
 943  Trinity Moore             =  +0.97      221  |   +0.05 1441 |   +0.92  637 |   +7.05  910 |  James Madison
 944  Tessa Grady               =  +0.96      201  |   +1.49  442 |   -0.53 2094 |   +1.59 1287 |  Coastal Carolina
 945  Delainey Miller           =  +0.96      199  |   +1.02  672 |   -0.06 1596 |   +5.04 1033 |  Santa Clara
 946  Aaliyah Blanchard         =  +0.96      248  |   -0.06 1555 |   +1.02  568 |   +2.63 1206 |  Middle Tenn.
 947  Esther Rodellar           =  +0.96      134  |   +0.08 1416 |   +0.87  677 |   +4.43 1073 |  Sam Houston
 948  Hilary Behrens            =  +0.95       88  |   +1.47  454 |   -0.52 2073 |   +4.50 1070 |  South Dakota St.
 949  Maliyah Meeks             =  +0.95      117  |   +0.41 1119 |   +0.55  975 |   -3.28 1678 |  Troy
 950  Kyndall Hunter            =  +0.95      272  |   +0.83  803 |   +0.13 1401 |   +8.80  781 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Naya Ojukwu               =  +0.95      119  |   +0.68  901 |   +0.27 1242 |  +17.47  433 |  California
 952  Claudia Acin              =  +0.95       92  |   +1.32  525 |   -0.37 1941 |   +1.75 1273 |  Liberty
 953  Naylee Cortes             =  +0.95      112  |   +0.39 1134 |   +0.56  961 |  +14.28  541 |  UNCW
 954  Tiara Bellamy             =  +0.95      197  |   +0.23 1270 |   +0.72  804 |   +8.58  796 |  UMBC
 955  Kyndal Graham             =  +0.94      130  |   +0.48 1066 |   +0.46 1055 |   +7.58  863 |  North Texas
 956  Jenna Lawrence            =  +0.94       87  |   +0.85  785 |   +0.09 1442 |  +17.85  422 |  Clemson
 957  McKinley Willardson       =  +0.94      162  |   -0.41 1858 |   +1.35  388 |   +8.25  818 |  California Baptist
 958  Taylor Henderson          =  +0.93      261  |   +1.59  408 |   -0.66 2194 |   +7.52  869 |  Purdue
 959  Claire Fraser             =  +0.93      252  |   +1.31  527 |   -0.39 1963 |   +1.77 1272 |  Seattle U
 960  Khloe Ford                =  +0.92      233  |   +1.47  456 |   -0.54 2106 |   +7.73  855 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Ashlinn James             =  +0.92      132  |   +0.85  782 |   +0.07 1464 |  +19.92  367 |  Indiana
 962  Claire Sheppard           =  +0.92      143  |   +0.45 1087 |   +0.47 1050 |   +1.42 1300 |  South Dakota St.
 963  Adja Kane                 =  +0.92      269  |   +1.15  603 |   -0.23 1797 |  +10.80  683 |  SMU
 964  Kendall Perry             =  +0.91      119  |   -0.05 1546 |   +0.96  613 |  +12.13  632 |  Georgetown
 965  Ericka Huggins            =  +0.91       99  |   +1.51  439 |   -0.59 2142 |   +0.42 1387 |  Northern Colo.
 966  Jade Jones                =  +0.91      210  |   -0.38 1825 |   +1.29  418 |   +6.31  952 |  Cincinnati
 967  Amaya Williams            =  +0.91      111  |   +0.31 1184 |   +0.60  918 |  +22.18  307 |  Arizona St.
 968  Morgan Trigueiro          =  +0.91      116  |   +0.98  690 |   -0.08 1617 |   +4.86 1047 |  Southern Utah
 969  Nadia Moore               =  +0.90      260  |   +1.28  544 |   -0.38 1961 |   +5.84  982 |  Duquesne
 970  Whitney Stafford          =  +0.90      226  |   +0.05 1445 |   +0.85  694 |   -2.62 1638 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Zaniyah Williams          =  +0.90       85  |   +0.24 1252 |   +0.65  867 |   +9.06  766 |  Auburn
 972  Laylah Reese              =  +0.89      197  |   -0.26 1715 |   +1.15  492 |   -3.05 1664 |  Central Ark.
 973  Dally Moreno              =  +0.89       89  |   +0.80  819 |   +0.10 1436 |   +4.58 1066 |  Howard
 974  Jalayah Ingram            =  +0.89      153  |   +1.18  591 |   -0.29 1864 |  +14.40  535 |  Texas Tech
 975  Makena Christian          =  +0.89       92  |   +0.11 1388 |   +0.78  752 |  +20.65  340 |  Minnesota
 976  Ni'Kiah Chesterfield      =  +0.89      165  |   +0.71  880 |   +0.17 1352 |   +7.30  882 |  Marshall
 977  Kylie Buckley             =  +0.88      108  |   +0.65  928 |   +0.23 1294 |   +7.67  859 |  St. Bonaventure
 978  Michelle Ugwah            =  +0.88      137  |   -0.49 1932 |   +1.37  367 |   +9.84  726 |  Eastern Ky.
 979  Madison Howard            =  +0.88      158  |   +0.84  788 |   +0.03 1502 |   +8.58  795 |  Syracuse
 980  Sara Caetano              =  +0.87      214  |   +1.07  649 |   -0.20 1758 |   +3.70 1139 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Vanessa Harris            =  +0.87      265  |   +0.45 1090 |   +0.43 1087 |   +3.94 1115 |  Florida
 982  Sanaa Tripp               =  +0.87      100  |   +0.53 1024 |   +0.34 1167 |  +16.44  470 |  St. John's (NY)
 983  Athena Tomlinson          =  +0.87      346  |   +0.14 1345 |   +0.73  792 |   +2.67 1201 |  Boston College
 984  Raiane Dos Santos         =  +0.87      118  |   +0.64  939 |   +0.23 1296 |   +8.46  806 |  Stony Brook
 985  Ella Trinkaus             =  +0.87      120  |   +0.18 1311 |   +0.69  836 |   +6.13  964 |  St. Bonaventure
 986  Ava Leroux                =  +0.87      186  |   +0.69  894 |   +0.18 1346 |   +3.65 1145 |  Robert Morris
 987  Justice Tramble           =  +0.87      184  |   +1.43  468 |   -0.56 2118 |   +4.87 1045 |  Northeastern
 988  Kamari Sims               =  +0.87      179  |   +1.30  534 |   -0.43 2001 |   +3.81 1126 |  George Washington
 989  Alannah Nerocker          =  +0.87      140  |   -1.02 2393 |   +1.89  171 |   -0.46 1466 |  Bethune-Cookman
 990  Izzie Harms               =  +0.87       79  |   +0.17 1324 |   +0.70  827 |  +12.05  638 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Indiah Hutchinson         =  +0.87       81  |   +0.66  918 |   +0.21 1323 |   +1.56 1290 |  Howard
 992  Khia Miller               =  +0.86      252  |   +0.52 1031 |   +0.34 1171 |   +5.13 1024 |  Georgetown
 993  Candace Kpetikou          =  +0.86      286  |   +0.37 1144 |   +0.49 1031 |   +8.51  802 |  UCF
 994  Carletta Bennett          =  +0.86      248  |   -0.05 1547 |   +0.91  647 |   +1.13 1328 |  Binghamton
 995  Mariyah Noel              =  +0.85      126  |   -0.31 1763 |   +1.16  487 |   +3.60 1152 |  Kansas
 996  Grace Sundback            =  +0.85      135  |   +0.09 1408 |   +0.75  777 |   +2.15 1240 |  Siena
 997  Trynce Taylor             =  +0.85      153  |   -0.69 2128 |   +1.53  303 |   +9.85  724 |  James Madison
 998  Alayna Rocco              =  +0.85      121  |   +0.05 1446 |   +0.80  731 |   +7.11  903 |  Harvard
 999  Olivia Leung              =  +0.85      253  |   +1.08  648 |   -0.23 1802 |   +1.08 1337 |  Dayton
1000  Mackenzie Pettinelli      =  +0.85      139  |   +0.65  931 |   +0.20 1332 |   +6.75  930 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Emilia Coleman            =  +0.84      146  |   +0.21 1288 |   +0.64  885 |   -2.33 1613 |  La Salle
1002  Hayven Smith              =  +0.84      168  |   +1.28  543 |   -0.44 2014 |   +1.19 1320 |  Western Ky.
1003  Taylee Chirrick           =  +0.84      136  |   -0.58 2013 |   +1.42  351 |   -4.81 1806 |  Montana St.
1004  Luisa Vydrova             =  +0.84      164  |   -0.16 1633 |   +1.00  582 |   +6.25  956 |  Yale
1005  Janessa Kelley            =  +0.83      136  |   -0.01 1498 |   +0.84  706 |   -9.19 2091 |  Alabama A&M
1006  Gabriela Escorial Ferrero =  +0.83      116  |   +0.28 1207 |   +0.55  969 |   +5.57  999 |  Seattle U
1007  Dorja Zaja                =  +0.83       94  |   +0.43 1108 |   +0.40 1109 |  +17.29  440 |  Wisconsin
1008  Krystal Arnason           =  +0.83      204  |   -0.15 1624 |   +0.98  598 |   +2.90 1184 |  Idaho St.
1009  Madisyn Jordan            =  +0.83      106  |   -0.05 1544 |   +0.88  675 |  +12.05  637 |  Wake Forest
1010  Destiny Bynum-Johnson     =  +0.83      183  |   +0.13 1358 |   +0.70  826 |   -3.43 1695 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kate Wernli               =  +0.82      161  |   +0.91  747 |   -0.08 1627 |   +0.08 1421 |  New Mexico
1012  Brooklynn Renn            =  +0.82      175  |   +0.74  860 |   +0.08 1448 |   +5.96  972 |  Kansas
1013  Rose Simpson              =  +0.82      163  |   +0.55 1010 |   +0.27 1240 |   +4.17 1092 |  UNC Greensboro
1014  Shadasia Brackens         =  +0.82      234  |   +0.78  828 |   +0.04 1494 |   -1.49 1540 |  Old Dominion
1015  Sofia Munoz               =  +0.82      118  |   +1.54  426 |   -0.73 2272 |   +8.78  782 |  Georgia Tech
1016  Miriley Simon             =  +0.81      160  |   +0.82  806 |   -0.01 1540 |   +1.21 1319 |  North Dakota St.
1017  Breauna Ware              =  +0.81      249  |   +0.10 1399 |   +0.71  818 |   +8.78  783 |  Wake Forest
1018  Jovi Lefotu               =  +0.80      208  |   -0.61 2046 |   +1.42  352 |   -3.47 1703 |  Hawaii
1019  Natalie Picton            =  +0.80      249  |   -0.37 1815 |   +1.18  480 |   +7.22  890 |  Sacramento St.
1020  Amandine Amorich          =  +0.80      184  |   -0.22 1689 |   +1.03  562 |   +4.69 1057 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Heloisa Carrera           =  +0.80      170  |   +0.10 1406 |   +0.71  815 |  +19.64  379 |  Arizona St.
1022  Piper Engelby             =  +0.80      239  |   -0.18 1647 |   +0.98  600 |   +4.67 1059 |  NJIT
1023  Jorey Buwalda             =  +0.80      138  |   +0.41 1117 |   +0.39 1130 |   +2.94 1181 |  Green Bay
1024  Natalie Fox               =  +0.80      188  |   -0.68 2124 |   +1.48  326 |   +4.85 1048 |  William & Mary
1025  Moriah Murray             =  +0.79      258  |   +0.94  727 |   -0.14 1707 |   +4.06 1099 |  Florida
1026  Addie Biel                =  +0.79      134  |   +0.81  810 |   -0.02 1554 |   +6.72  933 |  App State
1027  Teagan Mallegni           =  +0.79      238  |   +0.28 1209 |   +0.51 1009 |  +13.54  563 |  Wisconsin
1028  Mauriana Hashemian-Orr    =  +0.79       77  |   +0.52 1030 |   +0.27 1249 |  +13.61  558 |  UC Santa Barbara
1029  Olivia Olson              =  +0.79      247  |   +0.46 1083 |   +0.33 1179 |   +2.99 1178 |  Marshall
1030  Zara Russell              =  +0.79      149  |   +0.88  767 |   -0.09 1631 |  +15.63  498 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Angela Williams           =  +0.79      195  |   +0.48 1065 |   +0.30 1215 |   +5.68  989 |  UMBC
1032  Skylar Jones              =  +0.79      167  |   +1.16  597 |   -0.37 1952 |  +20.09  359 |  Baylor
1033  Stella Lockhart           =  +0.78      112  |   +0.47 1076 |   +0.31 1202 |   +7.55  866 |  Georgetown
1034  Nevaeh Lucious            =  +0.78      146  |   -0.39 1831 |   +1.17  485 |   +6.36  947 |  Missouri St.
1035  S'Mya Nichols             =  +0.78      262  |   +0.49 1061 |   +0.30 1227 |   +4.97 1037 |  Kansas
1036  Maddy Potts               =  +0.78      104  |   -0.23 1691 |   +1.01  574 |   -4.09 1748 |  Saint Joseph's
1037  Key Roseby                =  +0.78      327  |   +1.53  433 |   -0.75 2300 |   +8.08  832 |  UCF
1038  Aubree Hupp               =  +0.78      187  |   +0.04 1449 |   +0.73  791 |   +0.02 1427 |  Canisius
1039  Haven Ford                =  +0.77      272  |   +1.96  273 |   -1.19 2609 |   +5.59  997 |  Murray St.
1040  Tina Njike                =  +0.77      208  |   -0.01 1496 |   +0.78  753 |   +5.66  992 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Summer Yancy              =  +0.77      240  |   +0.47 1074 |   +0.30 1223 |   +4.04 1101 |  George Mason
1042  Jayden McBride            =  +0.77      122  |   +0.83  800 |   -0.06 1603 |   +7.20  895 |  App State
1043  Lucia France              =  +0.77      130  |   +0.34 1164 |   +0.43 1086 |   +4.28 1087 |  ETSU
1044  Kailyn Gilbert            =  +0.77      322  |   +0.07 1431 |   +0.70  821 |  +11.46  661 |  Texas A&M
1045  Xamiya Walton             =  +0.77      150  |   +0.62  960 |   +0.15 1376 |   +3.75 1132 |  Northwestern
1046  Ramiah Augurson           =  +0.76      165  |   -0.35 1790 |   +1.11  522 |  +10.41  698 |  Southern Miss.
1047  Shannon Blacher           =  +0.76      210  |   -0.03 1517 |   +0.79  744 |   -9.50 2116 |  Southern Ind.
1048  Alyssa Berry              =  +0.76      144  |   +0.94  723 |   -0.18 1747 |   +1.98 1255 |  Purdue Fort Wayne
1049  Gabby White               =  +0.75      176  |   +0.37 1147 |   +0.39 1127 |   +8.07  835 |  North Carolina
1050  Noa Morro                 =  +0.75      124  |   -0.14 1609 |   +0.89  667 |  +32.15  106 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Imani Lester              =  +0.75      135  |   -0.74 2170 |   +1.49  323 |  +19.07  388 |  Rutgers
1052  Evelyn McKnight           =  +0.75      178  |   +0.99  689 |   -0.24 1805 |   +4.29 1086 |  Youngstown St.
1053  Jamila Ray                =  +0.75       93  |   +0.65  932 |   +0.10 1437 |   +2.08 1247 |  Western Ky.
1054  Gabbie Grooms             =  +0.75      174  |   +0.51 1040 |   +0.23 1293 |   +6.24  957 |  Chattanooga
1055  Kennedy Henry             =  +0.74      327  |   +1.64  397 |   -0.90 2399 |   -1.47 1536 |  Villanova
1056  Cambree Blackham          =  +0.74      191  |   -0.62 2052 |   +1.36  373 |   +0.33 1401 |  Utah Valley
1057  Olivia Ostoni             =  +0.74      122  |   +0.52 1032 |   +0.22 1306 |   -0.68 1482 |  La Salle
1058  Arianna Jackson           =  +0.74      253  |   +0.25 1242 |   +0.49 1032 |  +14.22  543 |  Iowa St.
1059  Katie Donovan             =  +0.74      240  |   +0.15 1337 |   +0.59  928 |   +2.38 1223 |  Davidson
1060  Veronaye Charlton         =  +0.74       96  |   +0.16 1335 |   +0.58  941 |   +9.21  758 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Addisen Mastriano         =  +0.73       89  |   +0.02 1471 |   +0.71  809 |   -2.49 1627 |  Detroit Mercy
1062  Grace Slaughter           =  +0.73      333  |   +1.64  393 |   -0.91 2404 |   +7.21  892 |  Missouri
1063  Ashleigh Battle           =  +0.73      199  |   -0.49 1934 |   +1.22  450 |   -7.44 1987 |  Charleston So.
1064  Asha Nightingale          =  +0.73      115  |   +0.49 1058 |   +0.24 1280 |   +8.18  825 |  Davidson
1065  Rebecca Osei-Owusu        =  +0.73      228  |   +1.00  680 |   -0.27 1846 |  -11.12 2207 |  FDU
1066  Greta Ramon               =  +0.73       97  |   +0.11 1384 |   +0.61  904 |   -3.73 1721 |  North Ala.
1067  Marisa Frost              =  +0.72      215  |   +1.55  423 |   -0.83 2351 |   -0.48 1467 |  North Dakota St.
1068  Savanna Creal             =  +0.72      211  |   +0.59  982 |   +0.14 1390 |   +1.92 1259 |  Vermont
1069  Anjanae Richardson        =  +0.72      213  |   +1.32  522 |   -0.60 2146 |   +6.03  970 |  Memphis
1070  Jazzy Wilkerson           =  +0.72      170  |   -0.74 2176 |   +1.46  334 |   +2.71 1198 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Angeliki Ziaka            =  +0.72      268  |   -0.38 1818 |   +1.09  532 |   +1.51 1294 |  UC Davis
1072  Shakira Gresham           =  +0.71      155  |   -0.37 1812 |   +1.08  536 |   -2.19 1601 |  Longwood
1073  Georgia Simonsen          =  +0.71      173  |   +0.58  992 |   +0.14 1391 |   -0.88 1500 |  Radford
1074  Abby Tuttle               =  +0.71      216  |   +0.85  783 |   -0.13 1692 |   -9.28 2100 |  UNI
1075  Isabella Casey            =  +0.71      197  |   +1.47  455 |   -0.76 2305 |   +4.07 1098 |  Bucknell
1076  Kaleigh Thompson          =  +0.71      156  |   +0.88  757 |   -0.18 1738 |  +11.34  665 |  Louisiana Tech
1077  Rylie Hite                =  +0.71      166  |   +0.88  759 |   -0.18 1739 |   -4.42 1775 |  East Carolina
1078  Elyn Bowers               =  +0.71      202  |   +1.14  609 |   -0.43 2002 |   +2.57 1213 |  Eastern Wash.
1079  Rieyan DeSouze            =  +0.71      137  |   +0.07 1428 |   +0.64  882 |  +13.40  567 |  Texas A&M
1080  Kaylah Thornton           =  +0.70      181  |   +0.24 1262 |   +0.47 1052 |  -10.29 2154 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Jelena Savic              =  +0.70      164  |   -0.17 1644 |   +0.88  676 |   +8.21  822 |  Sacramento St.
1082  Tessa Liggio              =  +0.70      237  |   +1.22  572 |   -0.52 2082 |   +3.02 1174 |  Bucknell
1083  Knisha Godfrey            =  +0.70      130  |   +0.10 1392 |   +0.59  924 |  +18.11  411 |  Ole Miss
1084  Hannah Linthacum          =  +0.70      186  |   +0.66  917 |   +0.03 1503 |   +6.29  954 |  Missouri St.
1085  Haven Joseph              =  +0.70      102  |   -0.33 1773 |   +1.02  567 |  -12.66 2292 |  Oral Roberts
1086  Alexis Cortez             =  +0.69      234  |   +0.43 1103 |   +0.26 1258 |   +2.22 1233 |  Air Force
1087  Stella Sakalas            =  +0.69       88  |   +1.31  530 |   -0.62 2160 |  +19.14  387 |  BYU
1088  Brooke Nichelson          =  +0.69      116  |   +0.27 1212 |   +0.41 1101 |   +9.14  762 |  Eastern Ky.
1089  Peris Smith               =  +0.69      140  |   +0.04 1451 |   +0.65  870 |   -3.46 1701 |  Campbell
1090  Oshauna Holland           =  +0.69      227  |   +1.71  367 |   -1.02 2486 |   +8.77  784 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Holland Harris            =  +0.69      130  |   -0.19 1654 |   +0.88  672 |  +12.89  595 |  Clemson
1092  Yohana Fami               =  +0.68      108  |   -0.27 1727 |   +0.96  619 |  +16.56  466 |  St. John's (NY)
1093  Kloe Froebe               =  +0.68      228  |   +0.97  704 |   -0.28 1858 |  +12.02  639 |  Colorado St.
1094  Jayci Rath                =  +0.68      128  |   -0.35 1796 |   +1.03  559 |   +6.42  946 |  St. Thomas (MN)
1095  Meghan Schultz            =  +0.68      135  |   +0.12 1371 |   +0.56  963 |   +4.03 1103 |  Green Bay
1096  Erica Moon                =  +0.68      262  |   +0.29 1203 |   +0.39 1123 |   +3.91 1117 |  Georgia Tech
1097  Keiara Curtis             =  +0.68      134  |   +0.33 1170 |   +0.34 1169 |   -0.40 1462 |  New Mexico
1098  Deniya Prawl              =  +0.68      112  |   -0.67 2102 |   +1.34  391 |  +23.08  284 |  Louisville
1099  Mearah Whitehead          =  +0.68      244  |   +0.75  851 |   -0.08 1621 |   -4.63 1792 |  Wofford
1100  Salma Khedr               =  +0.67      203  |   -0.44 1882 |   +1.11  519 |   +7.87  844 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Reagan Bender             =  +0.67       97  |   -0.12 1602 |   +0.80  734 |  +23.35  277 |  Louisville
1102  Millie Pearson            =  +0.67      116  |   +0.93  734 |   -0.26 1826 |   -7.25 1976 |  Morehead St.
1103  Aimee Michel              =  +0.67      274  |   +0.47 1078 |   +0.20 1329 |   +5.04 1032 |  New Mexico St.
1104  Sophia Mindermann         =  +0.67      195  |   -0.10 1585 |   +0.77  760 |   -5.75 1877 |  Pacific
1105  Pien Steenbergen          =  +0.67      145  |   -0.12 1599 |   +0.79  741 |  +10.51  692 |  Texas A&M
1106  Lia Anderson              =  +0.67      122  |   +0.19 1303 |   +0.47 1047 |   +3.96 1113 |  Ga. Southern
1107  Jaidyn Gunter             =  +0.67      115  |   -0.00 1493 |   +0.67  851 |   +6.74  931 |  Cincinnati
1108  Nastja Claessens          =  +0.66      365  |   -0.34 1782 |   +1.00  584 |   +8.36  810 |  Kansas St.
1109  Sofia Alonso              =  +0.66      249  |   +2.23  203 |   -1.56 2782 |   +6.92  917 |  California Baptist
1110  Chinenye Odenigbo         =  +0.66      151  |   +0.14 1347 |   +0.53  992 |   -0.18 1447 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Lynn Peters               =  +0.66       83  |   +0.65  930 |   +0.01 1525 |   +2.43 1220 |  Liberty
1112  Chauncey Andersen         =  +0.66      143  |   +0.07 1423 |   +0.59  931 |   +9.40  752 |  UC Santa Barbara
1113  Camryn O'Neil             =  +0.66      162  |   +0.22 1279 |   +0.44 1075 |   -6.57 1929 |  Jackson St.
1114  Lauren Jacobs             =  +0.66      122  |   +0.39 1132 |   +0.27 1253 |  +15.46  505 |  Ole Miss
1115  Lorena Awou               =  +0.65       91  |   +0.48 1067 |   +0.17 1351 |  +26.31  217 |  Baylor
1116  Tatum Woodson             =  +0.65      173  |   -0.06 1554 |   +0.71  812 |   -6.17 1906 |  Belmont
1117  JaNyla Bush               =  +0.65      163  |   -0.90 2309 |   +1.55  302 |   +5.18 1020 |  Missouri St.
1118  Kyara Champagne           =  +0.65      108  |   +0.97  700 |   -0.32 1903 |  -10.32 2155 |  Chicago St.
1119  Jaleesa Molina            =  +0.65      168  |   +0.01 1481 |   +0.64  888 |   +9.00  771 |  Syracuse
1120  Liv Collins               =  +0.64       78  |   +0.58  991 |   +0.07 1467 |   -3.04 1662 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Lucía Martínez López      =  +0.64      137  |   +0.24 1249 |   +0.40 1117 |  +12.06  635 |  Miami (OH)
1122  Eanae Dagons              =  +0.64      176  |   -0.16 1630 |   +0.80  729 |   +8.88  777 |  Indiana St.
1123  Keiara Gregory            =  +0.64      112  |   -0.61 2044 |   +1.25  442 |   +3.79 1128 |  Bethune-Cookman
1124  Lara Alonso               =  +0.63      173  |   +0.14 1350 |   +0.50 1024 |   +3.97 1112 |  Oregon St.
1125  Filippa Tilliander        =  +0.63       83  |   -1.16 2500 |   +1.79  206 |  +12.80  601 |  Oregon
1126  Lev Feiman                =  +0.63      199  |   +0.31 1183 |   +0.32 1195 |   +4.67 1060 |  UC San Diego
1127  Aryelle Stevens           =  +0.63      151  |   +0.91  743 |   -0.28 1859 |   -8.37 2037 |  Georgia St.
1128  Izzy Adams                =  +0.62      190  |   -0.29 1740 |   +0.91  644 |   +7.15  899 |  Bryant
1129  Aniss Tagayi              =  +0.62      195  |   +0.75  852 |   -0.13 1687 |   -6.11 1900 |  Ball St.
1130  Brooke McLeod             =  +0.62      189  |   +0.26 1237 |   +0.37 1145 |   +0.31 1402 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Nia Scott                 =  +0.62      207  |   -0.50 1936 |   +1.12  515 |   +6.98  913 |  Bryant
1132  Dakota Nap                =  +0.62      112  |   +0.25 1248 |   +0.37 1140 |   +8.64  793 |  Weber St.
1133  Angelina Hodgens          =  +0.62       95  |   -0.14 1612 |   +0.76  775 |   -8.38 2038 |  Sacred Heart
1134  Julia Coleman             =  +0.62      229  |   +1.30  538 |   -0.68 2218 |   +8.15  827 |  UIC
1135  Jordin Richardson         =  +0.62      112  |   -0.56 2000 |   +1.18  477 |   -2.15 1599 |  Radford
1136  Tyonna Bailey             =  +0.61      266  |   +0.45 1088 |   +0.16 1359 |   +4.37 1081 |  Saint Louis
1137  Courtney Smith            =  +0.61      129  |   +0.73  867 |   -0.11 1662 |   -5.97 1893 |  Morehead St.
1138  Bella Pucci               =  +0.61      350  |   -0.16 1629 |   +0.77  757 |   -0.64 1480 |  Binghamton
1139  Jada Gay                  =  +0.61      150  |   -0.40 1844 |   +1.01  576 |   +9.06  764 |  Southern Miss.
1140  Caroline Mullins          =  +0.61      143  |   +1.26  554 |   -0.65 2185 |   +1.67 1281 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  E'Marriha Johnson         =  +0.61      100  |   +0.96  709 |   -0.35 1927 |  +10.80  682 |  Louisiana Tech
1142  Ari Woodard               =  +0.61      208  |   +1.38  488 |   -0.77 2315 |   +1.82 1271 |  Seton Hall
1143  Amourie Porter            =  +0.61      246  |   +0.51 1043 |   +0.10 1434 |   +7.10  906 |  South Fla.
1144  Isla Juffermans           =  +0.61      168  |   +0.25 1247 |   +0.36 1153 |   -1.83 1569 |  Col. of Charleston
1145  Vivian Iwuchukwu          =  +0.61      241  |   +1.32  521 |   -0.72 2254 |   +2.08 1248 |  Florida
1146  Jessica Ajayi             =  +0.61      134  |   +0.64  941 |   -0.03 1565 |   +8.01  838 |  San Diego
1147  Reagan Wilson             =  +0.60      133  |   +0.50 1054 |   +0.11 1427 |   +2.03 1251 |  Toledo
1148  Haeli Tart                =  +0.60       81  |   +0.21 1281 |   +0.39 1126 |   +7.54  867 |  Southern Ill.
1149  Julia Leach               =  +0.60      176  |   -0.87 2293 |   +1.48  329 |   +1.74 1275 |  Air Force
1150  Kiarra McElrath           =  +0.60      209  |   -0.83 2257 |   +1.43  349 |   -4.43 1776 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Destinee Hooks            =  +0.60      287  |   +0.08 1418 |   +0.52 1002 |  +10.91  676 |  Texas Tech
1152  Francie Morris            =  +0.60      177  |   -0.59 2019 |   +1.18  473 |   -7.63 1996 |  Samford
1153  Jayda McNabb              =  +0.60      275  |   -0.30 1750 |   +0.90  658 |   +2.02 1252 |  Air Force
1154  Cerina Rolle              =  +0.60      254  |   +1.05  660 |   -0.45 2021 |   -2.21 1605 |  FGCU
1155  Jayla Hearp               =  +0.60      202  |   +0.87  771 |   -0.27 1850 |   -3.77 1727 |  East Carolina
1156  Karrington Asp            =  +0.60      199  |   +0.31 1185 |   +0.29 1232 |   -0.92 1505 |  North Dakota St.
1157  Shay Ijiwoye              =  +0.59      379  |   +0.80  815 |   -0.21 1774 |   -3.27 1677 |  Stanford
1158  Grace Galbavy             =  +0.59      192  |   -1.18 2513 |   +1.77  216 |   +9.23  757 |  Wake Forest
1159  Autumn McCall             =  +0.59      128  |   -0.04 1533 |   +0.63  894 |   +3.87 1124 |  St. Thomas (MN)
1160  Kayl Petersen             =  +0.59      237  |   +0.98  697 |   -0.39 1967 |   +2.36 1224 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Avery Sussex              =  +0.59      290  |   +0.71  881 |   -0.12 1680 |   +1.11 1333 |  UC Davis
1162  Tahys Da Silva            =  +0.58      238  |   -0.37 1811 |   +0.95  621 |  +10.45  695 |  Texas Tech
1163  Xai Whitfield             =  +0.58      180  |   -0.42 1865 |   +1.00  589 |   +0.35 1397 |  Middle Tenn.
1164  Laura Silva               =  +0.57      184  |   -0.48 1920 |   +1.05  549 |   +0.04 1424 |  Winthrop
1165  Taylah Murtagh            =  +0.57      200  |   -0.04 1534 |   +0.62  902 |   -2.06 1585 |  Manhattan
1166  Maria Sánchez Pitarch     =  +0.57      219  |   -0.02 1503 |   +0.59  927 |   -2.31 1611 |  Canisius
1167  Jada Kendrick             =  +0.57      157  |   -0.50 1942 |   +1.07  540 |   +0.98 1343 |  Howard
1168  Fanta Kone                =  +0.57      186  |   -0.46 1905 |   +1.02  565 |   +0.71 1366 |  Sam Houston
1169  Amit Arieli               =  +0.57      169  |   +0.69  889 |   -0.13 1681 |   -4.94 1816 |  Campbell
1170  Celena Grant              =  +0.56      161  |   +0.68  906 |   -0.11 1657 |   -1.88 1572 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Gabby Spink               =  +0.56      144  |   -0.22 1682 |   +0.78  751 |   +4.92 1041 |  Saint Louis
1172  Elli Guiney               =  +0.56      240  |   -0.85 2279 |   +1.41  353 |   +1.53 1292 |  Pepperdine
1173  Gracyn Lovette            =  +0.56      302  |   +0.57  994 |   -0.02 1548 |   -0.60 1477 |  Lehigh
1174  Shakara McCline           =  +0.55      166  |   -0.45 1893 |   +1.00  585 |   +7.74  853 |  Southern Ill.
1175  Soma Okolo                =  +0.55       88  |   +0.02 1466 |   +0.53  991 |  +24.34  262 |  Miami (FL)
1176  Tamia Watkins             =  +0.55      216  |   +0.53 1022 |   +0.02 1516 |   +1.49 1296 |  Elon
1177  Maggie Taylor             =  +0.55       86  |   +0.49 1060 |   +0.06 1469 |   -2.81 1647 |  Drake
1178  Casey Harter              =  +0.55      317  |   +1.45  463 |   -0.90 2400 |   +1.63 1284 |  Northwestern
1179  Karsen Marshall           =  +0.55      160  |   -0.25 1706 |   +0.79  738 |   +8.28  816 |  Indiana St.
1180  Antonicia Moultrie        =  +0.55      121  |   -0.00 1491 |   +0.55  974 |   -0.18 1446 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Caia Rose                 =  +0.54      157  |   +0.24 1258 |   +0.30 1213 |  +14.79  520 |  Wisconsin
1182  Brynn Smith               =  +0.54      102  |   +0.21 1286 |   +0.33 1178 |  +14.17  546 |  Portland
1183  Mahogany Chandler-Roberts =  +0.54      414  |   +1.28  546 |   -0.73 2278 |   +6.55  942 |  UCF
1184  CJ Wilson                 =  +0.54      266  |   +0.51 1042 |   +0.03 1510 |   -4.30 1764 |  South Alabama
1185  Tish Blackwood            =  +0.54       84  |   -0.31 1755 |   +0.85  697 |  +10.15  711 |  Austin Peay
1186  Jovana Jevtovic           =  +0.54      109  |   +0.33 1171 |   +0.21 1322 |  +15.74  490 |  California
1187  Aurora Almón              =  +0.54       96  |   -0.28 1735 |   +0.82  721 |   +9.87  723 |  Florida
1188  Angela Carroll            =  +0.53      165  |   +0.30 1189 |   +0.23 1295 |   +2.33 1225 |  Arkansas St.
1189  Sara Schmerbach           =  +0.53      108  |   +0.68  904 |   -0.14 1712 |   +2.60 1210 |  Santa Clara
1190  Bergan Kinnebrew          =  +0.53      199  |   +0.38 1138 |   +0.15 1375 |   -5.77 1878 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Keandra Koorits           =  +0.53      141  |   +0.67  910 |   -0.14 1708 |   +3.06 1169 |  Pepperdine
1192  Julia Corsentino          =  +0.53      138  |   +1.62  403 |   -1.10 2536 |   -1.74 1558 |  Marist
1193  Luna Ueda                 =  +0.52      242  |   +0.02 1467 |   +0.50 1020 |   +7.21  894 |  Eastern Ky.
1194  Hanna Medina Kajevic      =  +0.52      106  |   -0.99 2376 |   +1.51  307 |   +6.76  929 |  Cleveland St.
1195  Kya Hurt                  =  +0.52      102  |   +0.95  720 |   -0.43 1998 |  +10.62  689 |  UCF
1196  Anika Hyland              =  +0.52       77  |   +0.26 1224 |   +0.25 1266 |   +1.17 1323 |  SFA
1197  Samara Morrow             =  +0.52      144  |   +1.52  436 |   -1.00 2474 |  +10.83  679 |  Abilene Christian
1198  Sophie Hawkinson          =  +0.52      179  |   +0.68  902 |   -0.16 1726 |   -1.33 1528 |  North Dakota St.
1199  Milana Nenadic            =  +0.51      107  |   +1.16  599 |   -0.64 2180 |   +0.72 1364 |  Seattle U
1200  Kennedy Harris            =  +0.51      192  |   +0.30 1196 |   +0.22 1310 |  +11.16  670 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Komari Booker             =  +0.51       85  |   +0.83  798 |   -0.32 1900 |   +4.60 1065 |  NIU
1202  Hailee Swain              =  +0.51      395  |   +0.37 1142 |   +0.14 1392 |   -3.61 1714 |  Stanford
1203  Alyvia McCorkle           =  +0.51      204  |   +0.81  811 |   -0.30 1883 |  +15.14  510 |  Houston
1204  Teryn Gardner             =  +0.51      242  |   +2.16  224 |   -1.65 2805 |   +2.31 1227 |  Gonzaga
1205  Mya Kone                  =  +0.51      276  |   -0.79 2222 |   +1.30  415 |   +1.16 1324 |  Middle Tenn.
1206  Marisa Chapman            =  +0.51      165  |   -0.43 1870 |   +0.93  631 |   +5.30 1012 |  Yale
1207  Hilary Fuller             =  +0.51      115  |   -0.59 2029 |   +1.10  526 |  +13.04  589 |  Oregon
1208  Aicha Bah                 =  +0.50      135  |   +0.18 1317 |   +0.32 1188 |   -3.83 1730 |  Washington St.
1209  Cora Horvath              =  +0.50      208  |   +0.76  840 |   -0.26 1833 |   -2.31 1612 |  East Texas A&M
1210  Ella Wigal                =  +0.50      120  |   -1.16 2499 |   +1.66  262 |   -0.35 1458 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Emma Briggs               =  +0.50      217  |   -0.10 1580 |   +0.60  919 |   +7.25  885 |  Furman
1212  Eleecia Carter            =  +0.50      145  |   +0.33 1175 |   +0.17 1354 |   +5.18 1019 |  UAB
1213  Isabel Joao               =  +0.50      223  |   -0.38 1821 |   +0.88  674 |   +5.92  977 |  UTEP
1214  Avery Mier                =  +0.50       91  |   -0.54 1973 |   +1.04  555 |   -1.78 1565 |  Central Ark.
1215  Kiara Croskey             =  +0.50      119  |   -0.42 1863 |   +0.91  641 |   +8.24  819 |  Austin Peay
1216  Abigail Casper            =  +0.50      150  |   +0.39 1131 |   +0.11 1424 |   -1.07 1514 |  Holy Cross
1217  Ally Timm                 =  +0.49      298  |   +1.12  623 |   -0.63 2166 |   +9.62  742 |  DePaul
1218  Caitlin Frost             =  +0.49      141  |   +0.16 1330 |   +0.33 1186 |   +8.33  814 |  Stony Brook
1219  Mary Amoateng             =  +0.49      307  |   +0.70  886 |   -0.21 1781 |   +3.31 1161 |  George Mason
1220  Alexis Leyva              =  +0.49      278  |   -0.36 1802 |   +0.85  700 |   -1.42 1534 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Madison Roman             =  +0.48      235  |   +0.06 1435 |   +0.43 1089 |   +2.88 1186 |  UAlbany
1222  Jeriyah Baines            =  +0.48       88  |   +0.50 1052 |   -0.01 1543 |   -4.54 1785 |  East Texas A&M
1223  Danae Powell              =  +0.48      182  |   -1.62 2784 |   +2.10  116 |  +10.39  699 |  LMU (CA)
1224  Holly Ensoll              =  +0.48       76  |   -0.36 1808 |   +0.85  701 |   +4.02 1105 |  UC Davis
1225  Celeste Harper            =  +0.48      155  |   +0.18 1318 |   +0.31 1212 |   -0.22 1448 |  Manhattan
1226  Toni Smith                =  +0.48       79  |   +1.04  664 |   -0.56 2116 |   -2.02 1582 |  American
1227  Joanie Quinn              =  +0.48      181  |   +0.61  970 |   -0.13 1684 |   -5.06 1826 |  La Salle
1228  Drew Jordon               =  +0.48      129  |   -0.69 2129 |   +1.16  486 |   -1.78 1566 |  New Mexico
1229  Crislyn Rose              =  +0.48      301  |   +0.53 1020 |   -0.06 1592 |   +0.50 1381 |  Arkansas St.
1230  Anna Stromberg            =  +0.48       89  |   +0.06 1437 |   +0.42 1092 |   -0.82 1497 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Tanyuel Welch             =  +0.47      215  |   +1.17  592 |   -0.70 2238 |   +7.45  874 |  Missouri
1232  Jelena Bulajic            =  +0.47      277  |   +0.76  843 |   -0.30 1879 |   +7.35  879 |  Purdue
1233  Sadie Sin                 =  +0.47      197  |   +0.75  850 |   -0.28 1862 |   +3.67 1144 |  UC San Diego
1234  Kaliyah Sain              =  +0.47      241  |   +1.08  645 |   -0.61 2158 |   -5.85 1883 |  Maine
1235  Meredith Tippner          =  +0.47      320  |   -0.28 1731 |   +0.74  788 |   +5.15 1021 |  High Point
1236  Diamond Watters           =  +0.46      134  |   +0.77  835 |   -0.31 1889 |   -0.66 1481 |  Towson
1237  Justice Zimmerman         =  +0.46       88  |   -0.45 1898 |   +0.91  651 |  +10.31  705 |  Western Caro.
1238  Lydia Ledford             =  +0.46      160  |   -1.36 2634 |   +1.82  195 |   +5.64  994 |  Chattanooga
1239  Sienna Dauer              =  +0.46      148  |   -0.45 1890 |   +0.90  655 |  +10.15  710 |  UNCW
1240  Stella Mavuanga           =  +0.46      124  |   +0.33 1173 |   +0.13 1399 |   +6.20  960 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Lamiracle Lebon           =  +0.46      144  |   -0.13 1605 |   +0.58  933 |   -5.00 1820 |  Pacific
1242  Chelsea Bishop            =  +0.45      148  |   +0.59  983 |   -0.13 1690 |   +1.18 1321 |  UT Arlington
1243  Audrey Shindelar          =  +0.45      176  |   +0.74  859 |   -0.29 1869 |   -0.91 1503 |  South Dakota St.
1244  Maya Anderson             =  +0.45       81  |   -0.70 2145 |   +1.16  490 |  +14.51  530 |  Ole Miss
1245  Makenzie Luehring         =  +0.45      192  |   +0.77  832 |   -0.33 1905 |   -7.06 1964 |  Oakland
1246  Paris Santacaterina       =  +0.45      133  |   -0.88 2298 |   +1.32  400 |   -3.36 1688 |  Central Ark.
1247  Sophie Nascimento         =  +0.45      212  |   -0.42 1862 |   +0.86  683 |   -4.69 1796 |  Sacred Heart
1248  Chaney Spencer            =  +0.44      155  |   +0.05 1439 |   +0.39 1124 |  +16.13  482 |  Texas A&M
1249  Taliyah Parker            =  +0.44      115  |   -0.47 1916 |   +0.91  646 |   +1.73 1277 |  Florida
1250  Harissoum Coulibaly       =  +0.44      159  |   +0.95  715 |   -0.52 2080 |  +11.80  648 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Kaemyn Bekemeier          =  +0.43      259  |   -0.77 2201 |   +1.21  463 |   +4.05 1100 |  Missouri St.
1252  Quinn Vice                =  +0.43      207  |   +0.69  895 |   -0.26 1823 |   -3.95 1741 |  Drake
1253  Morgan Maldonado          =  +0.43      167  |   +0.45 1089 |   -0.02 1545 |   +6.81  925 |  Boise St.
1254  Miyah Brown               =  +0.43      230  |   +0.53 1018 |   -0.10 1646 |   +7.59  862 |  UIC
1255  Ava Sawi                  =  +0.43      147  |   -0.02 1515 |   +0.45 1062 |   +7.45  873 |  Furman
1256  Zeryhia Aokuso            =  +0.43      185  |   +0.58  984 |   -0.16 1723 |   +3.44 1157 |  Gonzaga
1257  Jing Xuan Zheng           =  +0.43      247  |   -0.18 1651 |   +0.61  907 |   -6.58 1930 |  Tennessee St.
1258  Claudia Lazaro            =  +0.42      184  |   +0.11 1389 |   +0.32 1194 |   -4.29 1763 |  New Haven
1259  Anaiah Jenkins            =  +0.42      102  |   -0.57 2007 |   +0.99  592 |   -1.57 1550 |  Radford
1260  Hillary Dawson            =  +0.42      132  |   +0.21 1282 |   +0.20 1324 |   +9.91  721 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Opal Bird                 =  +0.42      249  |   -0.08 1573 |   +0.50 1016 |   +8.08  830 |  Wake Forest
1262  Olivia O'Meally           =  +0.42       96  |   -0.48 1926 |   +0.90  661 |   +5.19 1018 |  NJIT
1263  Zhen Craft                =  +0.41      117  |   -0.29 1743 |   +0.71  813 |  +19.36  382 |  Tennessee
1264  Ayala Oren                =  +0.41      261  |   +0.43 1101 |   -0.02 1557 |   +4.92 1040 |  Duquesne
1265  Kyra Bruyndoncx           =  +0.41      210  |   +0.18 1310 |   +0.23 1300 |   +2.67 1202 |  Davidson
1266  JaKayla Thompson          =  +0.41      121  |   -0.88 2295 |   +1.28  421 |   -2.11 1592 |  Liberty
1267  Giana Hoddinott           =  +0.40      151  |   -0.37 1810 |   +0.77  761 |   -1.23 1520 |  Rider
1268  Simone Pelish             =  +0.40      150  |   +0.71  883 |   -0.30 1887 |   +1.08 1336 |  Villanova
1269  McKynnlie Dalan           =  +0.40      149  |   -0.21 1674 |   +0.60  913 |   +3.03 1171 |  Gonzaga
1270  Caitlin Staley            =  +0.40      103  |   +0.99  684 |   -0.60 2144 |  +25.67  230 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Emani Bennett             =  +0.39      237  |   +1.03  669 |   -0.64 2178 |   -5.05 1822 |  Kansas City
1272  Allie Ziebell             =  +0.39      114  |   +0.45 1086 |   -0.06 1593 |   +8.34  811 |  UConn
1273  Maria Burliga             =  +0.39      177  |   -0.59 2025 |   +0.99  597 |   +8.74  786 |  San Francisco
1274  Emilie Brzoňová           =  +0.39       97  |   +0.31 1186 |   +0.08 1451 |   +1.28 1309 |  Virginia
1275  Jim'Miyah Branton         =  +0.39      103  |   -0.77 2197 |   +1.16  489 |   +8.01  837 |  Austin Peay
1276  Emmah McAmis              =  +0.39      227  |   +0.92  735 |   -0.54 2100 |   +1.89 1264 |  ETSU
1277  Jasmyn Lott               =  +0.39      259  |   +0.18 1315 |   +0.20 1325 |   -5.61 1862 |  UNLV
1278  Mahli Abdouch             =  +0.39      211  |   +0.86  777 |   -0.48 2041 |   -1.52 1543 |  South Dakota St.
1279  Delaney White             =  +0.38      143  |   -0.55 1984 |   +0.93  633 |   +3.87 1123 |  UC Irvine
1280  Taryn Campbell            =  +0.38      200  |   +0.65  935 |   -0.26 1836 |   -5.74 1875 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Alyssa Koerkenmeier       =  +0.38      220  |   -0.17 1639 |   +0.54  978 |   +4.22 1090 |  Saint Louis
1282  Mackenzie Wright-Rawls    =  +0.37      186  |   -0.59 2026 |   +0.97  610 |   +4.61 1064 |  NJIT
1283  Jazmyne Jackson           =  +0.37      241  |   +1.30  535 |   -0.93 2418 |   -0.26 1452 |  Louisiana
1284  Anyla Herbert             =  +0.37      226  |   +0.46 1080 |   -0.09 1635 |   -0.98 1507 |  Iona
1285  Lauren Bailey             =  +0.37       77  |   -0.38 1826 |   +0.75  781 |  +12.47  617 |  Furman
1286  Ada Toribio               =  +0.37      262  |   +0.64  938 |   -0.28 1852 |   +7.73  854 |  VCU
1287  Xiao Zhang                =  +0.37      133  |   +0.43 1106 |   -0.06 1599 |  +12.81  599 |  Iowa St.
1288  ZaRihanna Rudolph         =  +0.36      131  |   +1.09  642 |   -0.72 2263 |   -3.05 1665 |  Jacksonville
1289  Akeelah Lafleur           =  +0.36       92  |   -0.35 1799 |   +0.71  807 |   +0.74 1361 |  Towson
1290  Jada Williams             =  +0.36      121  |   +1.16  596 |   -0.81 2337 |   -1.99 1578 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Lilyana Fontcha           =  +0.36      136  |   -0.30 1748 |   +0.66  863 |   +5.70  987 |  New Mexico St.
1292  Marta Fernandez           =  +0.35      152  |   +0.39 1129 |   -0.04 1571 |   +3.01 1176 |  Cincinnati
1293  Abbey Vallance            =  +0.35      142  |   -1.57 2757 |   +1.92  161 |   +2.65 1205 |  St. Thomas (MN)
1294  Olivia McGhee             =  +0.35      140  |   -0.38 1829 |   +0.73  793 |   +7.22  891 |  Virginia
1295  Jayla McClinton           =  +0.35      116  |   +0.61  964 |   -0.27 1839 |   -1.66 1555 |  SIUE
1296  Amanda Ajobiewe           =  +0.34      197  |   -0.09 1579 |   +0.44 1078 |   +3.63 1146 |  Georgetown
1297  Hannah Robbins            =  +0.34      156  |   +0.56  998 |   -0.22 1787 |   +5.14 1023 |  Weber St.
1298  Aysia Hinton              =  +0.34      158  |   -0.05 1537 |   +0.39 1131 |  -12.76 2299 |  N.C. Central
1299  Taliah Lee                =  +0.34      162  |   +0.65  936 |   -0.31 1890 |   -6.96 1956 |  Lipscomb
1300  Ilse de Vries             =  +0.34      155  |   +0.21 1290 |   +0.13 1396 |   -1.94 1574 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Aubrie Kierscht           =  +0.34       94  |   -0.89 2303 |   +1.22  452 |   +0.96 1346 |  USC Upstate
1302  Reganne Reardon           =  +0.33      191  |   +0.44 1093 |   -0.11 1650 |   +2.55 1216 |  Army West Point
1303  Madison Eddings           =  +0.33      117  |   +0.27 1214 |   +0.06 1478 |   -6.75 1948 |  Jackson St.
1304  Erin Sellers              =  +0.33      119  |   +0.14 1346 |   +0.19 1336 |   -0.60 1476 |  Seattle U
1305  Yanniah Boyd              =  +0.33      309  |   +1.14  612 |   -0.81 2336 |   -1.61 1551 |  Binghamton
1306  Paige Kohler              =  +0.33      190  |   -0.63 2071 |   +0.96  620 |   +2.08 1246 |  Fairfield
1307  NYA.ROBERTSON             =  +0.32       94  |   +0.30 1198 |   +0.03 1509 |   +9.05  768 |  Tennessee
1308  Aubrey Hishaw             =  +0.32      159  |   +0.12 1364 |   +0.19 1335 |  -12.67 2295 |  Oral Roberts
1309  Ines Zounia               =  +0.32      122  |   +0.64  937 |   -0.33 1906 |   +3.25 1163 |  Grand Canyon
1310  Ja'naya Meyers            =  +0.32      111  |   +0.24 1251 |   +0.07 1458 |  -18.39 2569 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  E'Zaria Adams             =  +0.32      141  |   +1.17  593 |   -0.85 2372 |   -0.04 1438 |  IU Indy
1312  Ruke Ogbevire             =  +0.32       80  |   +0.45 1091 |   -0.13 1686 |   +1.90 1262 |  Sam Houston
1313  Madison Fitzgibbon        =  +0.32      233  |   +0.83  802 |   -0.51 2068 |   -1.40 1533 |  Milwaukee
1314  Madison Austin            =  +0.31      110  |   +0.81  814 |   -0.49 2054 |  +12.01  641 |  Illinois St.
1315  Tristan Rickenbacker      =  +0.31      143  |   +0.43 1105 |   -0.12 1668 |   -3.38 1690 |  East Carolina
1316  Marya Hudgins             =  +0.31      103  |   -0.17 1637 |   +0.48 1044 |  +16.59  462 |  West Virginia
1317  Ines Bettencourt          =  +0.30      243  |   -0.45 1895 |   +0.75  784 |   +1.53 1293 |  Gonzaga
1318  Lanaijha Johnson          =  +0.30      130  |   -0.15 1619 |   +0.45 1068 |   +0.83 1357 |  Sam Houston
1319  Taia McMechan             =  +0.30      136  |   +0.67  909 |   -0.37 1954 |   -0.89 1501 |  Sacred Heart
1320  Grace Nelson              =  +0.29      149  |   -0.07 1563 |   +0.37 1146 |  +11.71  651 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Caitlyn Martin            =  +0.29       84  |   -0.45 1897 |   +0.74  790 |   +4.41 1075 |  Fordham
1322  Mia Nicastro              =  +0.29      205  |   +0.26 1225 |   +0.03 1508 |   +0.29 1405 |  Western Ill.
1323  Emerald Parker            =  +0.29      206  |   -0.04 1532 |   +0.33 1184 |  +12.33  623 |  Texas A&M
1324  Reese Zemitis             =  +0.29      261  |   +0.71  884 |   -0.41 1985 |   +1.11 1331 |  Bucknell
1325  Avory DeCoite             =  +0.29       82  |   +0.13 1355 |   +0.16 1370 |   +0.38 1393 |  Montana
1326  Mia James                 =  +0.29      170  |   +0.26 1232 |   +0.03 1506 |   -3.60 1712 |  Col. of Charleston
1327  Jordan Barnes             =  +0.29       86  |   +0.50 1049 |   -0.21 1780 |   -0.30 1455 |  Rider
1328  Delilah Soltys            =  +0.29      221  |   -0.54 1971 |   +0.82  717 |   +4.72 1054 |  James Madison
1329  Kayla Washington          =  +0.29       89  |   +0.96  711 |   -0.67 2211 |   -4.41 1774 |  Longwood
1330  Adama Badjie Coly         =  +0.28      105  |   -0.11 1591 |   +0.39 1122 |   -1.25 1522 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kayleigh Heckel           =  +0.28       84  |   -0.35 1794 |   +0.63  890 |   +2.50 1218 |  UConn
1332  Alicia Mitchell           =  +0.28       81  |   +0.51 1045 |   -0.23 1794 |   +1.56 1291 |  Columbia
1333  Khadee Hession            =  +0.28      185  |   +0.34 1169 |   -0.06 1590 |  +14.18  545 |  Tulane
1334  Maeva GAUFFRENET          =  +0.28      130  |   +0.31 1187 |   -0.03 1559 |   +0.31 1403 |  Idaho St.
1335  Caitlyn Kramer            =  +0.28      213  |   +0.55 1009 |   -0.27 1845 |   -2.11 1591 |  Brown
1336  Rose Azmoudeh             =  +0.28      175  |   +0.32 1181 |   -0.04 1572 |   -1.37 1530 |  Boston U.
1337  Sharnecce Currie-Jelks    =  +0.28      264  |   +0.98  696 |   -0.70 2236 |   +4.41 1076 |  Murray St.
1338  Jahda Denis               =  +0.27      284  |   +0.86  775 |   -0.59 2138 |   +3.33 1160 |  Saint Louis
1339  Nicole Steiner            =  +0.27      138  |   +0.34 1163 |   -0.07 1604 |   +7.49  871 |  UC Santa Barbara
1340  Ava Zediker               =  +0.27      263  |   +0.35 1158 |   -0.08 1619 |   -0.38 1460 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Emily Eadie               =  +0.27      151  |   -0.44 1880 |   +0.71  814 |   +0.89 1354 |  Princeton
1342  Tierney Kelsey            =  +0.27      186  |   +0.66  923 |   -0.39 1964 |   +5.58  998 |  Memphis
1343  Kennedy Holman            =  +0.27      105  |   -1.07 2436 |   +1.34  392 |  +12.98  591 |  Oregon
1344  Stacy Chovino             =  +0.27      221  |   -0.37 1813 |   +0.64  880 |   +4.18 1091 |  New Mexico St.
1345  Ally Hollifield           =  +0.27      220  |   -0.53 1963 |   +0.80  736 |   +6.60  939 |  Western Caro.
1346  Shirel Nahum              =  +0.27      172  |   +0.45 1085 |   -0.18 1746 |   +3.89 1121 |  UC Irvine
1347  Laura Hauge               =  +0.26      141  |   -0.03 1519 |   +0.29 1231 |   +2.71 1199 |  St. Thomas (MN)
1348  Bailey Flavell            =  +0.26      305  |   +0.20 1300 |   +0.06 1475 |   -5.37 1844 |  Hawaii
1349  Denza Allen               =  +0.26      159  |   +0.02 1473 |   +0.24 1281 |   -5.89 1888 |  Valparaiso
1350  Johanna Flores            =  +0.26      182  |   -0.10 1587 |   +0.36 1155 |   -3.44 1697 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Sydney White              =  +0.26      164  |   -0.14 1615 |   +0.40 1114 |   +4.89 1044 |  Weber St.
1352  Izzy Sullivan             =  +0.26      104  |   -0.01 1500 |   +0.27 1250 |   -5.68 1869 |  Nevada
1353  Elle Blatchford           =  +0.26      152  |   +0.18 1314 |   +0.07 1460 |   +0.71 1367 |  North Florida
1354  Olivia Rodrigues          =  +0.25      169  |   -0.31 1757 |   +0.56  958 |   -0.83 1498 |  Providence
1355  Jordan Jones              =  +0.25      145  |   -0.26 1716 |   +0.51 1005 |   +5.95  973 |  Florida
1356  Caitie Gingras            =  +0.25       93  |   +1.10  635 |   -0.85 2368 |   -1.76 1562 |  Eastern Wash.
1357  Ella Wickstrom            =  +0.25      172  |   +0.13 1359 |   +0.12 1408 |   -2.13 1596 |  Buffalo
1358  Erica King                =  +0.25      177  |   +0.18 1313 |   +0.06 1470 |   +2.09 1245 |  Youngstown St.
1359  Jordyn DeVaughn           =  +0.24      274  |   +0.22 1273 |   +0.03 1512 |   +1.36 1303 |  Air Force
1360  Tkiyah Nelson             =  +0.24      253  |   +0.49 1057 |   -0.24 1813 |   +6.05  969 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Grace O'Sullivan          =  +0.24      236  |   +1.18  590 |   -0.94 2422 |   +1.85 1267 |  Princeton
1362  Kirston Verhulst          =  +0.24      258  |   +0.16 1332 |   +0.08 1447 |   +0.21 1410 |  Middle Tenn.
1363  Gia Vukona                =  +0.24       91  |   -0.61 2041 |   +0.85  696 |   -1.26 1523 |  Idaho St.
1364  Alexis Hess               =  +0.24      112  |   -0.48 1927 |   +0.72  797 |   +6.85  924 |  Sacramento St.
1365  Angelina Pelayo           =  +0.24      108  |   -0.24 1699 |   +0.47 1045 |   -4.71 1799 |  Wofford
1366  Amirah Anderson           =  +0.24      246  |   +1.43  469 |   -1.19 2610 |  +17.23  444 |  Alabama
1367  Macey Fegan               =  +0.23      253  |   +0.63  957 |   -0.39 1968 |  -10.78 2180 |  Akron
1368  Kirstine Munk             =  +0.23      175  |   -0.27 1724 |   +0.50 1015 |   -9.75 2133 |  Portland St.
1369  Shay Shippen              =  +0.23      129  |   +0.58  985 |   -0.35 1931 |   -4.31 1765 |  Montana
1370  McKayla Hosley            =  +0.23      138  |   +0.03 1458 |   +0.19 1333 |   -3.97 1743 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Nila Giraud               =  +0.23      100  |   -0.35 1798 |   +0.58  943 |   +1.15 1326 |  Siena
1372  Alyse Aby                 =  +0.22      139  |   +0.17 1326 |   +0.05 1485 |   +1.05 1338 |  Eastern Wash.
1373  Doyinsola Modesayor Lijir =  +0.22      183  |   +1.34  509 |   -1.12 2563 |   +8.23  821 |  DePaul
1374  Madison Carlton           =  +0.22      149  |   +0.44 1094 |   -0.22 1791 |  +14.55  525 |  Houston
1375  Ariadna Termis            =  +0.22      250  |   -0.24 1705 |   +0.46 1059 |   +0.46 1384 |  Georgia Tech
1376  SaBreya Monsanto          =  +0.21      136  |   -1.28 2579 |   +1.50  313 |   +0.38 1392 |  ETSU
1377  Imani Daniel              =  +0.21      238  |   -0.50 1946 |   +0.72  805 |   -0.33 1457 |  Louisiana
1378  Pahlyss Hokianga          =  +0.21      129  |   +0.27 1215 |   -0.06 1597 |   +9.04  769 |  Portland
1379  Cate MacDonald            =  +0.21      187  |   +0.27 1220 |   -0.06 1601 |   +2.78 1194 |  Dartmouth
1380  Averi Aaron               =  +0.21      204  |   +0.07 1430 |   +0.14 1383 |   +7.21  893 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Nyla McFadden             =  +0.21      189  |   +0.10 1395 |   +0.11 1428 |   +7.28  883 |  UCF
1382  Shariah Gailes            =  +0.21      182  |   +1.37  497 |   -1.16 2585 |   -3.07 1667 |  Canisius
1383  Maya Linton               =  +0.21       91  |   +0.28 1210 |   -0.07 1611 |   +2.99 1179 |  UTSA
1384  Cori Allen                =  +0.21      113  |   +0.54 1014 |   -0.33 1914 |   -4.35 1768 |  Dayton
1385  Idaysia Mercer            =  +0.20      100  |   +0.32 1176 |   -0.12 1673 |   -1.04 1512 |  Longwood
1386  Janae Kent                =  +0.20      254  |   -0.16 1631 |   +0.36 1147 |   +9.36  754 |  Texas A&M
1387  Morgan Hawkins            =  +0.20      148  |   +0.49 1056 |   -0.29 1874 |  -17.14 2511 |  Northern Ariz.
1388  Finley van Bree           =  +0.20       95  |   -0.21 1675 |   +0.41 1102 |   +6.32  951 |  Western Caro.
1389  Idara Udo                 =  +0.20      167  |   -0.28 1733 |   +0.48 1040 |   +1.67 1282 |  UTSA
1390  Tessa Towers              =  +0.20      203  |   +0.60  974 |   -0.40 1978 |   -7.00 1959 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Ava Persichetti           =  +0.20      289  |   +1.15  602 |   -0.95 2435 |   +8.72  788 |  Richmond
1392  Grace Koepke              =  +0.20      131  |   -0.44 1884 |   +0.64  883 |   -7.55 1993 |  American
1393  Mia Mancini               =  +0.19      232  |   -0.22 1685 |   +0.42 1098 |   +5.45 1004 |  Bryant
1394  Joniyah Bland-Fitzpatrick =  +0.19      211  |   -0.27 1723 |   +0.46 1056 |   +2.07 1249 |  Bowling Green
1395  Marta Forsline            =  +0.19      249  |   +0.33 1174 |   -0.13 1693 |   +0.20 1411 |  UC Davis
1396  Allie Daniels             =  +0.19      169  |   +0.93  730 |   -0.74 2283 |  -11.85 2252 |  Wright St.
1397  Alli Zajac                =  +0.19       91  |   +0.93  729 |   -0.74 2288 |  -17.60 2541 |  Eastern Mich.
1398  Hayden Hearst             =  +0.19       83  |   +0.61  969 |   -0.42 1988 |  +16.58  464 |  Texas St.
1399  Adrianna Gonzalez         =  +0.19      265  |   +1.05  657 |   -0.86 2377 |   -0.74 1492 |  Iona
1400  Mackenzie Chatfield       =  +0.19      256  |   +0.82  805 |   -0.63 2172 |   -5.17 1832 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  MADDIE.LEACH              =  +0.19      135  |   +0.17 1323 |   +0.02 1518 |   +7.76  850 |  James Madison
1402  Jorah Eppley              =  +0.19      223  |   +0.00 1489 |   +0.19 1341 |  -10.96 2199 |  Stetson
1403  Grace Booth               =  +0.18      181  |   -0.20 1670 |   +0.39 1128 |   -3.04 1663 |  USC Upstate
1404  Kyraha Parnell            =  +0.18      124  |   +0.27 1219 |   -0.09 1632 |   +7.07  908 |  Furman
1405  CJ Latta                  =  +0.18      115  |   +0.66  915 |   -0.48 2044 |   +6.59  940 |  Boise St.
1406  Brianna Byars             =  +0.18      293  |   +0.87  772 |   -0.69 2226 |   +1.35 1304 |  Georgetown
1407  Bella Hasan               =  +0.18      100  |   +0.12 1377 |   +0.06 1472 |   -1.73 1557 |  Southern Utah
1408  Emma Haan                 =  +0.18      281  |   +1.38  491 |   -1.20 2621 |   -0.15 1440 |  Vermont
1409  Dora Kastl                =  +0.18       96  |   +0.22 1277 |   -0.04 1578 |   +5.06 1030 |  Yale
1410  Joi Williams              =  +0.17      263  |   +0.91  742 |   -0.74 2286 |   +1.24 1313 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Sania Richardson          =  +0.17      229  |   -1.03 2404 |   +1.20  467 |   +5.78  985 |  Auburn
1412  Audrey Annee              =  +0.17       91  |   -0.70 2139 |   +0.87  681 |   +4.40 1077 |  Army West Point
1413  Mackenzie Shivers         =  +0.17      104  |   +0.01 1482 |   +0.16 1363 |   +7.11  904 |  Oregon St.
1414  Johlana Tatum             =  +0.17      126  |   -0.71 2151 |   +0.88  670 |   -7.30 1978 |  Grambling
1415  Naia Tanuvasa             =  +0.17      152  |   -0.66 2097 |   +0.83  714 |   +2.24 1232 |  Utah Valley
1416  Payton Muma               =  +0.16      144  |   +0.78  827 |   -0.62 2162 |   -6.67 1938 |  Wyoming
1417  Olivia Medford            =  +0.16      178  |   -0.75 2186 |   +0.90  657 |   -7.94 2012 |  Tarleton St.
1418  Amaya Redd                =  +0.15      155  |   -0.68 2120 |   +0.84  710 |   -2.14 1597 |  Tennessee Tech
1419  Summah Hanson             =  +0.15      136  |   -0.51 1950 |   +0.66  861 |   +3.71 1137 |  UC Irvine
1420  Ify Nwaobi                =  +0.15      143  |   -0.64 2076 |   +0.79  749 |   -2.33 1615 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Avery Waddington          =  +0.15      194  |   +0.87  774 |   -0.72 2257 |   -5.79 1879 |  Montana
1422  Alexandra Eschmeyer       =  +0.15      291  |   -0.07 1564 |   +0.22 1307 |   -3.87 1733 |  Stanford
1423  Yana Karamfilova          =  +0.14      146  |   -0.26 1711 |   +0.40 1116 |   -6.73 1946 |  Pacific
1424  Gina Nikola Pirjak        =  +0.14      153  |   -0.62 2050 |   +0.76  773 |  +12.44  619 |  Tulsa
1425  Braylee Winfrey           =  +0.14      129  |   +0.74  858 |   -0.60 2149 |   -3.75 1723 |  SFA
1426  Julianna Almeida          =  +0.14      247  |   +1.65  390 |   -1.51 2757 |   -3.56 1709 |  Navy
1427  Crystal Hardy             =  +0.14      102  |   -0.72 2158 |   +0.86  684 |   -8.38 2039 |  N.C. A&T
1428  Rayne Wright              =  +0.14      165  |   +1.68  379 |   -1.55 2775 |   +7.48  872 |  Richmond
1429  Ema Rychtecka             =  +0.13      175  |   +0.88  768 |   -0.74 2290 |   -2.07 1586 |  Delaware
1430  Jordyn Dyer               =  +0.13      216  |   -0.43 1872 |   +0.56  957 |   -6.72 1945 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Reagan Hurst              =  +0.13      127  |   +0.77  833 |   -0.64 2179 |   -1.81 1567 |  Massachusetts
1432  Trinity Rowe              =  +0.13      205  |   +0.90  751 |   -0.77 2318 |   -0.59 1474 |  Western Ky.
1433  Tyler Edwards             =  +0.12      154  |   +0.42 1112 |   -0.29 1877 |   +2.57 1214 |  Loyola Maryland
1434  Laila Abdurraqib          =  +0.12      163  |   +1.02  674 |   -0.89 2395 |   -4.47 1778 |  New Mexico
1435  Kaylee Yarbrough          =  +0.12      190  |   -0.44 1886 |   +0.56  955 |  -10.38 2158 |  Samford
1436  Anna Gooden               =  +0.12      185  |   -0.16 1632 |   +0.28 1236 |   +5.00 1034 |  Kansas
1437  Kennedy Hall              =  +0.12       79  |   -0.45 1900 |   +0.57  954 |   -5.94 1891 |  Hampton
1438  Madison Davis             =  +0.12      187  |   +0.16 1334 |   -0.04 1575 |   +1.02 1341 |  Western Ill.
1439  Ava Gugliuzza             =  +0.12      216  |   +0.36 1154 |   -0.24 1810 |   -1.53 1544 |  SIUE
1440  Timberlynn Yeast          =  +0.12      103  |   +0.65  933 |   -0.53 2096 |   +2.32 1226 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Olivia Fleming            =  +0.11      249  |   -0.31 1759 |   +0.42 1090 |   -1.54 1546 |  Lehigh
1442  Izzy McPherson            =  +0.11      223  |   -0.29 1739 |   +0.40 1113 |   +3.70 1138 |  Chattanooga
1443  Ashleigh Connor           =  +0.11      235  |   +0.04 1455 |   +0.07 1459 |  +12.29  624 |  Iowa St.
1444  AVERY.HURST               =  +0.11      171  |   +0.69  898 |   -0.58 2132 |   -9.37 2105 |  Kansas City
1445  Ava Raymond               =  +0.11      187  |   +0.01 1477 |   +0.09 1441 |   +1.23 1314 |  UT Arlington
1446  Cate Carlson              =  +0.11      188  |   +0.23 1264 |   -0.13 1683 |   -3.25 1676 |  Radford
1447  Janie Bachmann            =  +0.10      219  |   -0.39 1838 |   +0.49 1028 |   -4.04 1745 |  Holy Cross
1448  Nevaeh Scott              =  +0.10      219  |   -0.05 1549 |   +0.15 1373 |   +1.12 1330 |  ULM
1449  Ariana Meriedy            =  +0.10      107  |   +0.37 1146 |   -0.27 1841 |   +2.28 1228 |  Temple
1450  Braxcynn Baker            =  +0.10      239  |   -0.53 1970 |   +0.63  889 |   +4.65 1062 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Keira Hudson              =  +0.09      139  |   -0.82 2252 |   +0.92  638 |   -2.84 1650 |  USC Upstate
1452  Kiyoko Proctor            =  +0.09      224  |   -0.12 1601 |   +0.22 1311 |   -2.11 1593 |  SIUE
1453  Sophi Hutchison           =  +0.09       78  |   -0.94 2341 |   +1.03  560 |   -3.09 1669 |  La Salle
1454  Kya Smith                 =  +0.09      238  |   -0.02 1502 |   +0.11 1425 |   +2.84 1188 |  Army West Point
1455  Mya Nicholson             =  +0.09      148  |   -0.70 2138 |   +0.79  745 |  -10.00 2142 |  UNI
1456  Alayna Kraus              =  +0.09      150  |   -0.01 1494 |   +0.09 1439 |   +2.68 1200 |  San Diego St.
1457  Ashley Redd               =  +0.09      173  |   -1.06 2423 |   +1.14  500 |   -1.01 1509 |  Binghamton
1458  Saniya Jackson            =  +0.09      154  |   +1.07  652 |   -0.98 2457 |  -13.65 2338 |  Troy
1459  Emma Hart                 =  +0.09      127  |   -0.66 2095 |   +0.74  787 |  -14.04 2353 |  Denver
1460  Jadeah Marshall           =  +0.08      104  |   -0.04 1536 |   +0.13 1397 |   -1.84 1570 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Jasmynne Gibson           =  +0.08      197  |   +0.18 1309 |   -0.10 1643 |   +6.87  922 |  UCF
1462  Ritorya Tamilo            =  +0.08      264  |   -0.14 1611 |   +0.22 1303 |   -6.04 1896 |  Hawaii
1463  Sam Wills                 =  +0.08       95  |   +0.21 1289 |   -0.12 1676 |   +0.98 1344 |  Harvard
1464  Neso Anisiobi             =  +0.08      166  |   +0.60  978 |   -0.52 2077 |   -9.20 2092 |  Little Rock
1465  Tyana Walker              =  +0.08      233  |   +0.04 1454 |   +0.04 1495 |   +1.29 1308 |  Elon
1466  Sophia Askew-Goncalves    =  +0.08      108  |   +0.17 1327 |   -0.09 1630 |  -10.95 2198 |  Grambling
1467  Rylee Bess                =  +0.08      233  |   -1.48 2713 |   +1.56  298 |   +3.08 1167 |  High Point
1468  Daria Shishkina           =  +0.08      217  |   -0.20 1666 |   +0.28 1239 |   +0.90 1353 |  UAlbany
1469  Liz Freihofer             =  +0.08      276  |   -0.63 2068 |   +0.70  820 |   +5.80  984 |  Eastern Ky.
1470  Grace Foster              =  +0.07      162  |   +0.15 1339 |   -0.08 1623 |   +5.99  971 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Shamira Morton            =  +0.07      144  |   +1.33  517 |   -1.26 2651 |   -2.27 1608 |  Seton Hall
1472  NaTallia Urlacher         =  +0.07      187  |   -0.65 2088 |   +0.72  802 |   -5.48 1854 |  Saint Mary's (CA)
1473  Nayli Padilla             =  +0.06      196  |   -0.26 1712 |   +0.32 1192 |   +2.21 1234 |  San Diego St.
1474  Talia Maxwell             =  +0.06      147  |   +1.18  589 |   -1.12 2553 |   -4.07 1747 |  Cal St. Fullerton
1475  Eleonora Villa            =  +0.06      266  |   -0.54 1980 |   +0.61  910 |   -6.07 1898 |  Washington St.
1476  Micah O'Dell              =  +0.06      229  |   -1.08 2439 |   +1.14  502 |   +0.71 1365 |  Mercer
1477  Elizabeth Gentry          =  +0.05      183  |   -1.55 2746 |   +1.61  281 |   +0.17 1418 |  Utah Valley
1478  Caylee Simpson            =  +0.05      115  |   -0.73 2166 |   +0.79  748 |  -11.83 2250 |  Alabama St.
1479  Elizabeth Johnson         =  +0.05       96  |   -0.06 1558 |   +0.11 1417 |  -11.16 2208 |  CSU Bakersfield
1480  Grace Hintz               =  +0.04      165  |   +1.07  650 |   -1.03 2491 |   +2.18 1235 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Chloe Oliver              =  +0.04      233  |   +0.26 1238 |   -0.22 1783 |   +0.84 1356 |  Cleveland St.
1482  Jordan Thomas             =  +0.04      133  |   +0.06 1433 |   -0.02 1555 |  +10.31  704 |  Georgia
1483  Alexandra Cummins         =  +0.04      155  |   +0.08 1420 |   -0.04 1567 |   +0.02 1430 |  UC San Diego
1484  Lizzy Gruber              =  +0.04      213  |   +0.88  770 |   -0.84 2361 |   -4.34 1767 |  Maine
1485  Madison Lepley            =  +0.04      127  |   -0.24 1697 |   +0.27 1243 |   -2.99 1657 |  Purdue Fort Wayne
1486  Alexis Eberz              =  +0.03      175  |   +1.09  641 |   -1.06 2514 |   -0.25 1450 |  Villanova
1487  Deja Evans                =  +0.03      163  |   +0.17 1322 |   -0.14 1699 |   -5.21 1836 |  Saint Joseph's
1488  Nal'La Bennett            =  +0.03      191  |   -1.20 2531 |   +1.24  447 |   -4.83 1807 |  Longwood
1489  D'Myjah Bolds             =  +0.03      242  |   +0.64  947 |   -0.60 2150 |   +3.00 1177 |  Saint Louis
1490  Allison Schwertner        =  +0.03      132  |   +0.47 1077 |   -0.44 2011 |   -1.56 1549 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Solenne Olenga            =  +0.03      164  |   +0.02 1472 |   +0.01 1524 |  -11.70 2241 |  Lamar University
1492  Talasia Thomas            =  +0.03      128  |   +0.54 1013 |   -0.51 2070 |   -6.00 1895 |  Kansas City
1493  Abby Jegede               =  +0.03      152  |   -0.85 2276 |   +0.88  673 |   -2.33 1614 |  Col. of Charleston
1494  Mya Moore                 =  +0.03       90  |   -0.97 2360 |   +0.99  593 |   +4.71 1055 |  Xavier
1495  Marina Radocaj            =  +0.02       97  |   -0.60 2036 |   +0.63  892 |   -8.70 2061 |  Pacific
1496  Cortney Howell            =  +0.02      121  |   -0.65 2090 |   +0.67  846 |   -3.02 1659 |  Manhattan
1497  Savannah White            =  +0.02      224  |   +0.11 1383 |   -0.09 1634 |  -10.59 2170 |  Penn St.
1498  Believe Tshibangu         =  +0.02      144  |   +0.14 1349 |   -0.12 1667 |  -14.13 2361 |  Eastern Mich.
1499  Francesca Schiro          =  +0.02      328  |   +0.20 1302 |   -0.18 1741 |   +0.34 1398 |  Siena
1500  Teriyah McFadden          =  +0.02      219  |   -1.36 2631 |   +1.38  365 |  -11.28 2220 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Zoli Khalil               =  +0.02      217  |   -0.21 1679 |   +0.23 1298 |   -3.76 1726 |  Towson
1502  Jala Wilson               =  +0.02      159  |   -0.83 2256 |   +0.84  704 |   +1.95 1257 |  Mercer
1503  Nevaeh Parrish            =  +0.01       81  |   +0.72  873 |   -0.70 2235 |   +0.99 1342 |  Eastern Wash.
1504  Aidan Langley             =  +0.01      179  |   +0.14 1351 |   -0.12 1677 |   +1.91 1261 |  Loyola Maryland
1505  Kamryn Doty               =  +0.01      179  |   -0.76 2194 |   +0.78  756 |   +0.17 1414 |  Elon
1506  T'yana Todd               =  +0.01      229  |   +0.74  857 |   -0.74 2279 |   +1.61 1286 |  Grand Canyon
1507  Cloe Vecina               =  +0.00      199  |   +0.26 1236 |   -0.25 1817 |   +3.13 1166 |  Yale
1508  Chloe Dix                 =  +0.00      117  |   +0.00 1486 |   -0.00 1533 |   -3.31 1683 |  Columbia
1509  Sydney Huber              =  +0.00      219  |   +1.48  453 |   -1.48 2745 |   +5.06 1028 |  Murray St.
1510  Chloe Mann                =  +0.00      232  |   +0.24 1256 |   -0.24 1809 |   +0.96 1345 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Savannah Scott            =  -0.00      104  |   +0.26 1229 |   -0.26 1835 |   +5.42 1007 |  Auburn
1512  Karma Wynn                =  -0.00      128  |   +0.12 1375 |   -0.12 1672 |   -9.45 2112 |  Northwestern St.
1513  Monajah Ford              =  -0.01      209  |   -0.61 2038 |   +0.60  916 |   -4.50 1781 |  South Carolina St.
1514  Anastasija Veljovic       =  -0.01      193  |   -1.19 2524 |   +1.19  472 |   -3.90 1737 |  Fordham
1515  Brooklyn Hall             =  -0.01      165  |   +0.42 1111 |   -0.43 1999 |   +1.70 1279 |  Marquette
1516  Daisia Mitchell           =  -0.01      193  |   -1.17 2507 |   +1.15  494 |   +1.22 1317 |  App State
1517  Jaidyn Elam               =  -0.01       77  |   -0.68 2116 |   +0.66  855 |   -0.52 1470 |  Arkansas St.
1518  Amy Jakpa                 =  -0.02      117  |   -1.02 2395 |   +1.00  580 |   -2.55 1634 |  UNC Greensboro
1519  Nevaeh Caffey             =  -0.02      329  |   +1.03  671 |   -1.05 2506 |   +5.36 1009 |  Missouri
1520  Theresa Biladi            =  -0.02      223  |   +0.24 1260 |   -0.26 1828 |  -12.22 2272 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Taylor Barner             =  -0.02      103  |   +0.23 1267 |   -0.25 1818 |   +0.30 1404 |  Providence
1522  Zuri Ransom               =  -0.02      178  |   -0.88 2297 |   +0.85  691 |   -2.14 1598 |  Western Mich.
1523  Nicole Ogun               =  -0.02      192  |   -0.19 1657 |   +0.17 1356 |  -14.38 2378 |  Utah St.
1524  Alanna Benoit             =  -0.03      159  |   -0.34 1785 |   +0.31 1201 |   -5.89 1886 |  Quinnipiac
1525  Gracie Gallegos           =  -0.03      214  |   -0.34 1787 |   +0.31 1198 |   +2.25 1231 |  UC Irvine
1526  Amber Scalia              =  -0.03      165  |   -0.57 2008 |   +0.55  973 |   +9.05  767 |  Miami (OH)
1527  D'Asia Thomas-Harris      =  -0.03      208  |   -0.09 1575 |   +0.06 1474 |   +9.74  731 |  Arkansas
1528  Zoe Stewart               =  -0.03      295  |   +0.09 1409 |   -0.12 1675 |   -2.80 1645 |  Howard
1529  Mia Bergstrom             =  -0.03      240  |   +0.20 1301 |   -0.23 1793 |   +2.81 1191 |  Saint Louis
1530  Maya Chocano              =  -0.03      119  |   -0.72 2162 |   +0.69  830 |   -1.12 1516 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Madison Huhn              =  -0.03       92  |   +0.80  816 |   -0.83 2357 |  -12.17 2270 |  UTRGV
1532  Juliana Rodger            =  -0.03      132  |   +1.30  537 |   -1.33 2681 |   -4.25 1759 |  Morehead St.
1533  Sydney Mobley             =  -0.03      134  |   +0.00 1487 |   -0.04 1566 |  +16.56  465 |  Ohio St.
1534  Brecken Snotherly         =  -0.03      324  |   +0.14 1343 |   -0.18 1740 |   +3.79 1127 |  High Point
1535  Ashlyn Rean               =  -0.04      149  |   -0.20 1668 |   +0.16 1361 |   +4.03 1104 |  Fresno St.
1536  Gabby Mundy               =  -0.04      114  |   +0.32 1178 |   -0.36 1935 |   -7.42 1986 |  Wofford
1537  Emma Zuniga               =  -0.04      213  |   +0.97  701 |   -1.01 2480 |   -9.96 2141 |  Portland St.
1538  Whitney Hart              =  -0.04      139  |   +0.44 1097 |   -0.48 2042 |   +5.24 1015 |  Southern Miss.
1539  Eunicia Salgado           =  -0.04      283  |   +0.25 1244 |   -0.29 1872 |   +1.04 1340 |  Boston College
1540  Makayla Johnson           =  -0.04      248  |   -1.43 2685 |   +1.39  360 |   +1.29 1307 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Amor Harris               =  -0.04      126  |   +0.26 1234 |   -0.30 1881 |   -0.02 1436 |  George Washington
1542  Jayla Constant            =  -0.04      235  |   -0.22 1687 |   +0.18 1348 |   -7.39 1982 |  UNLV
1543  Kenleigh Woods            =  -0.05      239  |   -0.93 2337 |   +0.89  665 |   +5.35 1010 |  Eastern Ky.
1544  Eva Levingston            =  -0.05      126  |   -0.19 1652 |   +0.14 1387 |   -2.49 1629 |  Robert Morris
1545  Aliyah Green              =  -0.05      118  |   -0.31 1754 |   +0.26 1261 |   -6.48 1923 |  North Dakota
1546  Taylor Smith              =  -0.05      237  |   +0.52 1034 |   -0.57 2124 |   +0.78 1358 |  Gonzaga
1547  Karolina Padilla          =  -0.05       79  |   -0.56 1995 |   +0.51 1011 |  -15.08 2410 |  Denver
1548  Anna Wypych               =  -0.05       91  |   -0.63 2072 |   +0.58  938 |  +15.72  493 |  Michigan St.
1549  Skylie Barker             =  -0.05       83  |   +0.84  794 |   -0.89 2394 |   -3.43 1694 |  Idaho St.
1550  Destini Craig             =  -0.05      212  |   +1.34  514 |   -1.39 2705 |   +0.41 1389 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Maya Aguilar              =  -0.05       91  |   +0.26 1235 |   -0.31 1892 |  -12.36 2278 |  Mercyhurst
1552  Aliyah Duval              =  -0.06      139  |   +0.20 1296 |   -0.26 1822 |  -16.72 2495 |  Oral Roberts
1553  Katlin Kangur             =  -0.06       92  |   +0.35 1157 |   -0.41 1982 |   +5.62  996 |  Idaho
1554  Olivia Owens              =  -0.06      149  |   +0.60  977 |   -0.66 2200 |   +0.53 1376 |  San Diego
1555  Frances Ulysse            =  -0.06      205  |   +1.19  587 |   -1.25 2642 |   -1.75 1560 |  Delaware
1556  Molly Ladwig              =  -0.07      106  |   -0.39 1840 |   +0.32 1187 |   +1.08 1335 |  Arizona
1557  A'Maya Holton             =  -0.07      189  |   -0.17 1638 |   +0.10 1433 |   -9.20 2093 |  UIW
1558  Micaela Carter            =  -0.07      238  |   +0.63  952 |   -0.70 2231 |   -6.72 1944 |  Kansas City
1559  Tali Fa'i                 =  -0.07      117  |   -0.50 1940 |   +0.43 1080 |   +4.03 1102 |  Sacramento St.
1560  Promise Njoku             =  -0.07       97  |   -1.43 2683 |   +1.36  378 |   +5.44 1005 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Kimora Jenkins            =  -0.08      100  |   +0.19 1305 |   -0.27 1840 |   -3.09 1670 |  Mercer
1562  Julia Wilson              =  -0.08       88  |   +0.60  979 |   -0.68 2215 |   +1.83 1268 |  Gonzaga
1563  Jorynn Ross               =  -0.08      118  |   +0.10 1403 |   -0.18 1743 |  +13.04  588 |  Houston
1564  Nuria Mucongo             =  -0.08       79  |   -0.36 1805 |   +0.28 1235 |   -2.19 1602 |  ULM
1565  Anja Ekstrom              =  -0.09      119  |   +0.97  699 |   -1.06 2512 |  -11.77 2246 |  McNeese
1566  Janna Vogelaar            =  -0.09      204  |   +0.13 1352 |   -0.22 1789 |   -3.76 1725 |  Col. of Charleston
1567  Kaiya Rain Tucker         =  -0.09      282  |   -0.39 1842 |   +0.31 1209 |   +0.51 1379 |  Siena
1568  Jacklynn Hosier           =  -0.09      262  |   +1.21  578 |   -1.30 2668 |   -0.15 1443 |  Vermont
1569  Dayana Mendes             =  -0.09      136  |   +0.22 1274 |   -0.31 1888 |  +18.88  394 |  Miami (FL)
1570  Norah Gessert             =  -0.09      157  |   -0.41 1857 |   +0.32 1190 |   -0.69 1485 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Tatum West                =  -0.09      173  |   -0.15 1623 |   +0.06 1468 |   -6.64 1934 |  Northern Colo.
1572  Kayte-Madison Bjornstad   =  -0.09      175  |   +0.35 1159 |   -0.44 2007 |  -10.83 2187 |  Samford
1573  Karis Thomas              =  -0.09      189  |   +0.08 1417 |   -0.17 1731 |   -1.86 1571 |  Purdue Fort Wayne
1574  Aiyanna Culver            =  -0.09      100  |   +0.48 1069 |   -0.57 2126 |   +1.17 1322 |  ULM
1575  Bailey Barnhard           =  -0.09      253  |   +0.02 1468 |   -0.11 1661 |   +1.21 1318 |  San Diego St.
1576  Jasmine Timmerson         =  -0.09      107  |   -0.59 2028 |   +0.50 1019 |   +4.84 1049 |  Davidson
1577  Sophie Lentfer            =  -0.09      199  |   -0.78 2208 |   +0.69  834 |   -0.56 1472 |  UC Davis
1578  Carolina Williams         =  -0.09      213  |   +0.04 1453 |   -0.13 1688 |   +4.67 1061 |  New Hampshire
1579  Ellie Richardson          =  -0.09      178  |   -0.27 1728 |   +0.18 1345 |   +6.70  935 |  Western Caro.
1580  Mya Wardle                =  -0.09      307  |   -1.04 2409 |   +0.95  626 |   -3.16 1673 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Kobi Barnes               =  -0.10      178  |   +1.13  616 |   -1.23 2630 |   +0.45 1386 |  West Ga.
1582  Mya Skoff                 =  -0.10      226  |   +0.96  714 |   -1.06 2511 |   -4.41 1773 |  Omaha
1583  Sophie Sene               =  -0.10       91  |   -0.54 1978 |   +0.44 1077 |   +7.51  870 |  Colorado St.
1584  Kenley McCarn             =  -0.10      306  |   +0.30 1192 |   -0.41 1980 |   -8.96 2080 |  Belmont
1585  Tatiana Collazo           =  -0.11      121  |   -1.36 2633 |   +1.25  440 |   +2.14 1241 |  UTEP
1586  Brynn Lusby               =  -0.11       89  |   +0.05 1444 |   -0.16 1724 |   -8.50 2050 |  North Ala.
1587  Aeris Macon               =  -0.11      131  |   -0.47 1919 |   +0.36 1152 |   -6.54 1927 |  Grambling
1588  Kodee Williams-Sefo       =  -0.12      132  |   -0.43 1871 |   +0.31 1200 |   +3.61 1149 |  Xavier
1589  Seleh Harmon              =  -0.12      184  |   +0.50 1050 |   -0.62 2161 |   +0.22 1409 |  Pepperdine
1590  Danni Scully              =  -0.12       83  |   +0.36 1151 |   -0.48 2045 |   -1.53 1545 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Daniele Paunksnyte        =  -0.12      315  |   -0.10 1586 |   -0.02 1550 |   +0.68 1370 |  Boston College
1592  Carol Silva               =  -0.13      224  |   -0.05 1540 |   -0.08 1622 |   +1.89 1263 |  Bowling Green
1593  Rosa Smith                =  -0.13      141  |   -0.94 2345 |   +0.81  727 |   +0.74 1360 |  UC San Diego
1594  Lanelle Wright            =  -0.13      152  |   -0.10 1588 |   -0.02 1556 |   +0.94 1350 |  Grand Canyon
1595  Cece McNair               =  -0.13      142  |   +0.27 1216 |   -0.40 1975 |   -3.35 1687 |  Milwaukee
1596  Clearia Peterson          =  -0.13       86  |   -1.11 2467 |   +0.98  599 |   +4.78 1052 |  Austin Peay
1597  Kat Righeimer             =  -0.13      128  |   +1.78  342 |   -1.92 2874 |   +0.56 1374 |  Northwestern
1598  Norah Clark               =  -0.13      223  |   -0.66 2096 |   +0.53  993 |   -8.96 2081 |  Wyoming
1599  Ally Pape                 =  -0.13      131  |   -0.80 2233 |   +0.67  853 |   -6.45 1921 |  Cornell
1600  Ava Marr                  =  -0.13      147  |   +0.05 1443 |   -0.19 1752 |   +3.68 1142 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Lianna Baxter             =  -0.14      132  |   -0.40 1850 |   +0.26 1257 |   -3.23 1675 |  Oakland
1602  Jenna Villa               =  -0.14      257  |   +0.46 1082 |   -0.60 2145 |   +1.30 1306 |  Oregon St.
1603  Gabby Reynolds            =  -0.14      228  |   +0.76  845 |   -0.90 2401 |   +0.18 1413 |  George Washington
1604  Yirsy Quéliz              =  -0.14      242  |   -0.71 2148 |   +0.57  950 |   +0.74 1362 |  Northeastern
1605  Valerie Norwood           =  -0.14      101  |   -0.54 1979 |   +0.40 1115 |   -4.88 1814 |  New Mexico
1606  Hope Counts               =  -0.14      165  |   +0.10 1402 |   -0.24 1807 |   -8.96 2082 |  Lipscomb
1607  Cherie Spencer            =  -0.14      180  |   +0.17 1320 |   -0.32 1897 |   +4.26 1088 |  North Texas
1608  Peyton Jones              =  -0.14      203  |   +0.12 1376 |   -0.26 1827 |   +9.73  733 |  Utah
1609  Aili Tanke                =  -0.15      225  |   -0.43 1874 |   +0.29 1234 |   -8.64 2055 |  Nevada
1610  KaMyra Barber             =  -0.15      165  |   +0.11 1379 |   -0.26 1829 |   +1.67 1283 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Ariella Henigan           =  -0.15      242  |   -0.67 2109 |   +0.52 1001 |   -3.93 1740 |  Howard
1612  Kaylea Lacey              =  -0.15      225  |   +0.05 1442 |   -0.21 1768 |   -2.47 1625 |  Wichita St.
1613  Ave Odegard               =  -0.15       95  |   +0.80  818 |   -0.95 2434 |   -5.93 1890 |  Saint Mary's (CA)
1614  Anna Bassett              =  -0.15      175  |   -0.33 1779 |   +0.18 1349 |   -0.78 1493 |  UC Davis
1615  Nika Lokica               =  -0.16      265  |   +0.82  808 |   -0.98 2453 |   -2.38 1621 |  Purdue Fort Wayne
1616  Morgan Sieper             =  -0.16      225  |   +0.38 1139 |   -0.53 2097 |   -7.47 1988 |  Tennessee Tech
1617  Kamille Brown             =  -0.16      171  |   +0.84  796 |   -1.00 2471 |   -2.57 1636 |  Western Ky.
1618  Kaitlyn Duhon             =  -0.16      218  |   +0.00 1488 |   -0.17 1727 |   +4.73 1053 |  Auburn
1619  Zahra King                =  -0.17      229  |   -0.50 1935 |   +0.33 1183 |   +6.11  967 |  SMU
1620  Silvia Gonzalez           =  -0.17      183  |   +0.48 1064 |   -0.65 2187 |   +1.45 1298 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Torri James               =  -0.17      159  |   +0.77  836 |   -0.94 2423 |   -2.01 1581 |  Western Ky.
1622  Kiaya Davis               =  -0.17      139  |   +0.55 1006 |   -0.72 2267 |   -7.74 2003 |  Campbell
1623  Maia Rhay                 =  -0.17       81  |   -0.29 1741 |   +0.12 1406 |   -7.89 2011 |  Utah Tech
1624  Sienna Papanastasiou-Thom =  -0.17      238  |   +1.20  584 |   -1.37 2697 |   -0.69 1483 |  Vermont
1625  Raina McGowens            =  -0.18      233  |   -0.43 1868 |   +0.25 1271 |   +3.94 1114 |  Furman
1626  Gabby Wilke               =  -0.18      141  |   -0.39 1837 |   +0.21 1317 |   -4.55 1788 |  Loyola Chicago
1627  Olivia Shaughnessy        =  -0.18      122  |   -0.88 2296 |   +0.70  828 |   +3.23 1165 |  Loyola Maryland
1628  Emma Blair                =  -0.18      118  |   -0.43 1876 |   +0.25 1267 |   -3.97 1744 |  USC Upstate
1629  ALEX.CROUSE               =  -0.18      117  |   -0.20 1659 |   +0.01 1521 |   -4.55 1786 |  SFA
1630  Mary Gibbons              =  -0.18      211  |   -0.33 1772 |   +0.14 1384 |   -5.19 1833 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Carmaya Bowman            =  -0.19      101  |   -0.50 1943 |   +0.32 1197 |   -8.69 2060 |  Mercyhurst
1632  Emily Bratton             =  -0.19      168  |   +0.20 1291 |   -0.39 1973 |   -1.03 1510 |  Marshall
1633  Madison Ruff              =  -0.19      166  |   -0.65 2091 |   +0.46 1057 |   -2.84 1649 |  Winthrop
1634  Dylan Mogel               =  -0.19       76  |   -0.05 1539 |   -0.15 1716 |   +2.76 1196 |  Seattle U
1635  Angelina Nice             =  -0.19      219  |   -0.83 2258 |   +0.64  887 |   -4.87 1813 |  Radford
1636  Savannah Curry            =  -0.19      156  |   -0.46 1907 |   +0.26 1256 |   +6.65  938 |  South Fla.
1637  Carla Viegas              =  -0.19      262  |   +0.48 1072 |   -0.67 2207 |   +1.83 1270 |  Duquesne
1638  Allison Clarke            =  -0.19      192  |   +1.35  505 |   -1.55 2776 |   +8.09  829 |  LMU (CA)
1639  Milagros Morell           =  -0.20      149  |   +0.03 1459 |   -0.23 1796 |   -7.83 2007 |  Oakland
1640  Channing Williams         =  -0.20      131  |   -0.43 1867 |   +0.23 1301 |  -17.39 2528 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Quinn Boettinger          =  -0.21      151  |   -0.16 1634 |   -0.04 1579 |   -4.21 1758 |  Navy
1642  Caroline Lyles            =  -0.21      185  |   -0.81 2237 |   +0.60  914 |   -9.79 2136 |  Tarleton St.
1643  Jocelyn Tate              =  -0.21      139  |   -0.45 1892 |   +0.24 1284 |  -24.33 2771 |  Southern U.
1644  Clara Koulibaly           =  -0.21      134  |   -0.23 1694 |   +0.02 1513 |   -3.01 1658 |  Wichita St.
1645  Desireck Nieves           =  -0.21      241  |   -0.43 1873 |   +0.22 1305 |  -12.63 2291 |  Stetson
1646  Jaeda Murphy              =  -0.21      243  |   -0.44 1881 |   +0.23 1297 |   -3.15 1672 |  Milwaukee
1647  AISSATOU.KEITA            =  -0.21       87  |   -0.58 2010 |   +0.36 1151 |   +2.63 1207 |  New Mexico St.
1648  Fabiana Poindujour        =  -0.21      200  |   +0.12 1373 |   -0.33 1916 |   -5.74 1876 |  LIU
1649  Emma Najjuma              =  -0.22      118  |   -0.57 2004 |   +0.35 1164 |   +0.91 1352 |  Santa Clara
1650  Ali'a Matavao             =  -0.22       97  |   -0.97 2367 |   +0.75  782 |   +5.13 1025 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Macie Taylor              =  -0.22      244  |   +0.34 1162 |   -0.56 2120 |   +0.00 1433 |  Cleveland St.
1652  Celaine Ricco             =  -0.22      112  |   -0.68 2111 |   +0.45 1064 |  +10.82  681 |  Syracuse
1653  Joi Johnson               =  -0.22       94  |   +0.05 1447 |   -0.27 1842 |  -11.31 2222 |  Jackson St.
1654  Inés Sotelo Míguez        =  -0.22      352  |   -0.32 1767 |   +0.09 1443 |   -5.10 1830 |  Stanford
1655  Morgan Matthews           =  -0.22      228  |   -0.13 1604 |   -0.10 1639 |   +0.53 1377 |  Northeastern
1656  Lexi Carnegie             =  -0.22      110  |   -0.33 1778 |   +0.11 1426 |   +4.69 1056 |  Monmouth
1657  Jada Graves               =  -0.23      141  |   -1.13 2483 |   +0.91  653 |  -11.47 2230 |  Lamar University
1658  Alanna Tatum              =  -0.23      107  |   -1.25 2563 |   +1.02  566 |   -2.35 1617 |  ETSU
1659  Sumayah Sugapong          =  -0.24      219  |   -0.12 1600 |   -0.11 1660 |   -1.77 1564 |  Arizona
1660  Brenna Burk               =  -0.24      206  |   -0.18 1650 |   -0.05 1589 |   -9.95 2140 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jada Hunter               =  -0.24      152  |   -1.33 2613 |   +1.09  531 |   +1.27 1310 |  Fresno St.
1662  Alana Rouser              =  -0.24      138  |   +0.06 1432 |   -0.30 1884 |   -2.92 1653 |  Charlotte
1663  Ma'Riya Vincent           =  -0.24      216  |   -0.77 2196 |   +0.53  994 |   -2.93 1654 |  Wichita St.
1664  Taelar Felton             =  -0.24      117  |   -0.30 1744 |   +0.05 1487 |  -26.21 2824 |  Southern U.
1665  Alden Yergey              =  -0.25      158  |   +0.26 1226 |   -0.51 2062 |   +2.79 1193 |  UMBC
1666  Fatima Ibrahim            =  -0.25      107  |   +0.57  997 |   -0.81 2342 |   +0.68 1369 |  Dayton
1667  Liv Yergensen             =  -0.25      127  |   -1.24 2554 |   +0.99  591 |   -6.92 1955 |  Pacific
1668  Elizaveta Filchagina      =  -0.25       79  |   +0.78  823 |   -1.03 2490 |   -8.04 2017 |  Washington St.
1669  Kaleigh Heywood           =  -0.25       78  |   -0.13 1607 |   -0.12 1669 |  -14.74 2393 |  Alabama St.
1670  Leah West                 =  -0.25       83  |   +0.73  865 |   -0.98 2461 |  -11.04 2203 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Peyton White              =  -0.25       99  |   -0.74 2168 |   +0.48 1037 |   -5.51 1855 |  Towson
1672  Kirsten Lewis-Williams    =  -0.25      237  |   -0.78 2203 |   +0.52  998 |   +4.99 1035 |  Eastern Ky.
1673  Savannah Stricker         =  -0.26      119  |   -0.24 1702 |   -0.02 1544 |   -4.38 1770 |  New Mexico
1674  Blayke Brackens           =  -0.26      114  |   -0.47 1914 |   +0.21 1320 |   -7.03 1962 |  East Texas A&M
1675  Sara Lewis                =  -0.26      247  |   +0.64  946 |   -0.89 2396 |   -0.15 1441 |  George Washington
1676  Feryal Defne Atli         =  -0.26      175  |   +0.71  874 |   -0.98 2450 |   -0.40 1463 |  App State
1677  Lina Falk                 =  -0.27      197  |   -1.03 2401 |   +0.76  767 |   -0.26 1451 |  Pepperdine
1678  Felicia Jacobs            =  -0.27      124  |   -0.81 2236 |   +0.54  977 |   -4.26 1760 |  Hofstra
1679  Niera Stevens             =  -0.27       76  |   -1.05 2420 |   +0.79  746 |   -5.69 1871 |  Mercyhurst
1680  Lizzie Holder             =  -0.27      146  |   -0.05 1550 |   -0.21 1777 |   -6.45 1920 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Erin Rodgers              =  -0.27      122  |   -0.65 2085 |   +0.38 1135 |   -5.59 1861 |  Fla. Atlantic
1682  Anna Kunzwiler            =  -0.27      175  |   -0.32 1768 |   +0.05 1484 |   -0.27 1454 |  Bucknell
1683  Samantha Serrano          =  -0.27      144  |   -0.67 2110 |   +0.40 1110 |   -7.82 2006 |  East Texas A&M
1684  Mariah Cross              =  -0.27      146  |   -0.22 1688 |   -0.05 1583 |   +1.37 1302 |  Temple
1685  Mia Moore                 =  -0.28      120  |   -1.57 2759 |   +1.30  417 |   -8.77 2063 |  Queens (NC)
1686  Molly O'Riordan           =  -0.28      191  |   -0.69 2134 |   +0.42 1095 |   -2.51 1630 |  Dayton
1687  Osadebamwen Igbinedion Om =  -0.28      162  |   -0.63 2064 |   +0.35 1166 |   -9.52 2118 |  Valparaiso
1688  Princess Okafor Nweze     =  -0.28       97  |   -0.54 1975 |   +0.26 1263 |  -12.15 2266 |  CSUN
1689  Julia Karpell             =  -0.29       99  |   +0.04 1450 |   -0.33 1909 |   -3.88 1734 |  Rider
1690  Payton Rechlicz           =  -0.29      286  |   -0.01 1497 |   -0.28 1854 |   -3.52 1706 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Georgi Buzzetti           =  -0.29       78  |   +0.15 1340 |   -0.44 2010 |   -4.10 1749 |  North Florida
1692  Sumer Lee                 =  -0.29      105  |   +0.16 1329 |   -0.45 2025 |  -19.95 2644 |  Cal Poly
1693  Anja Djukic               =  -0.30      162  |   -0.59 2024 |   +0.30 1225 |   -3.78 1728 |  Coastal Carolina
1694  Kendal Brueggen           =  -0.30      140  |   -0.17 1642 |   -0.12 1679 |   +1.13 1329 |  Missouri St.
1695  Makayla Presser-Palmer    =  -0.30      199  |   +0.05 1440 |   -0.36 1933 |   -3.96 1742 |  Arizona
1696  Ella Mahaffey             =  -0.30      162  |   -0.29 1737 |   -0.01 1542 |   -3.18 1674 |  Colgate
1697  Da’Nae Jefferson          =  -0.30       93  |   -0.30 1747 |   -0.00 1534 |   -9.09 2085 |  Northern Colo.
1698  Eva Wilkerson             =  -0.31      201  |   -1.35 2623 |   +1.04  554 |   -4.55 1790 |  Towson
1699  Kaitlin Cassidy           =  -0.31      125  |   +0.24 1261 |   -0.54 2105 |   -3.50 1705 |  SIUE
1700  Logan Luebbers Palmer     =  -0.31      141  |   -0.02 1510 |   -0.29 1868 |   -5.42 1848 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Sanai Tyler               =  -0.31       83  |   -0.81 2235 |   +0.50 1022 |   +3.47 1155 |  Monmouth
1702  Destiny Macharia          =  -0.31       92  |   -0.24 1695 |   -0.08 1613 |  +14.77  522 |  Butler
1703  Faith Walker              =  -0.31      153  |   +0.66  922 |   -0.97 2448 |   -7.84 2008 |  Ball St.
1704  Da'Brya Clark             =  -0.31      180  |   -0.05 1543 |   -0.26 1837 |   -2.36 1619 |  Charlotte
1705  Rezia Castillo            =  -0.31      232  |   -0.27 1730 |   -0.04 1569 |   -4.53 1783 |  East Texas A&M
1706  Kyra Perkins              =  -0.31      138  |   -0.03 1521 |   -0.28 1860 |   -2.68 1643 |  Ga. Southern
1707  Ofek Talker               =  -0.31      119  |   +0.27 1213 |   -0.59 2139 |   +7.79  846 |  DePaul
1708  Aniya Palmer              =  -0.32      127  |   -1.38 2656 |   +1.07  544 |   -9.47 2113 |  Alabama A&M
1709  Ashley Garner             =  -0.32      146  |   -0.96 2359 |   +0.64  876 |   -0.74 1490 |  UAB
1710  Skye Owen                 =  -0.32      105  |   -0.27 1726 |   -0.05 1585 |   -2.48 1626 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Kennedy Lee               =  -0.32      158  |   -0.80 2230 |   +0.48 1039 |   +0.54 1375 |  San Diego St.
1712  Chloe Vasquez             =  -0.32      285  |   -0.72 2161 |   +0.40 1107 |   -2.19 1603 |  Iona
1713  Makiah Asidanya           =  -0.32       98  |   -0.99 2382 |   +0.67  845 |   -1.48 1537 |  UC Irvine
1714  Lily Graves               =  -0.32      129  |   -0.92 2324 |   +0.60  920 |  -11.81 2249 |  Southern Ind.
1715  Reagan Sipla              =  -0.32      220  |   -0.32 1766 |   -0.01 1538 |   -1.81 1568 |  IU Indy
1716  Mary Copple               =  -0.32       94  |   -1.28 2575 |   +0.95  622 |   -5.58 1859 |  Canisius
1717  Bailey Timmons            =  -0.33      210  |   -1.15 2491 |   +0.81  726 |   -1.44 1535 |  Louisiana
1718  Myriam Traore             =  -0.33      238  |   -0.45 1903 |   +0.12 1404 |   -0.23 1449 |  Robert Morris
1719  Helena Danielewicz        =  -0.33      169  |   +0.24 1253 |   -0.57 2130 |   +6.34  949 |  Wake Forest
1720  Alaina Dadzie             =  -0.34       95  |   +1.00  682 |   -1.33 2680 |   +0.02 1428 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Megan Hollingsworth       =  -0.34      256  |   -1.25 2562 |   +0.92  640 |   -0.02 1437 |  Boston College
1722  Alena Fusetti             =  -0.34      167  |   -0.12 1597 |   -0.22 1785 |   -7.55 1992 |  Mercyhurst
1723  Yahmani McKayle           =  -0.34      253  |   -0.42 1859 |   +0.08 1457 |   -5.20 1834 |  Massachusetts
1724  Skyla Tuthill             =  -0.34      215  |   -0.38 1828 |   +0.04 1499 |   -6.21 1909 |  Fla. Atlantic
1725  Amina Gray                =  -0.34      275  |   -0.76 2192 |   +0.42 1097 |   -0.61 1478 |  Arkansas St.
1726  Rory Conboy               =  -0.35       79  |   -0.31 1758 |   -0.04 1568 |   -5.05 1823 |  SIUE
1727  Maeve McErlane            =  -0.35       83  |   -0.07 1565 |   -0.27 1849 |   +6.87  921 |  Colorado
1728  Sophia Rampulla           =  -0.35       88  |   +0.28 1208 |   -0.63 2167 |   -5.07 1827 |  Milwaukee
1729  Khloe Lemon               =  -0.35      167  |   -0.34 1783 |   -0.01 1541 |   +0.93 1351 |  High Point
1730  Linda Amaning             =  -0.35      124  |   -0.33 1776 |   -0.02 1551 |   -5.72 1874 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Monica Williams           =  -0.35      133  |   -1.37 2641 |   +1.02  571 |   -4.40 1772 |  Ohio
1732  Ryann Jennings            =  -0.35      271  |   +0.53 1017 |   -0.89 2392 |   -2.03 1583 |  Lehigh
1733  Emory Klatt               =  -0.36      182  |   +0.71  882 |   -1.07 2520 |   -5.89 1887 |  Kent St.
1734  Maria Stefancova          =  -0.36       77  |   -1.18 2514 |   +0.82  718 |  -17.44 2530 |  North Ala.
1735  Emerie Bohanon            =  -0.36       85  |   +0.13 1362 |   -0.49 2052 |   -3.58 1711 |  Central Ark.
1736  Inieye Oruh               =  -0.36      114  |   -1.05 2418 |   +0.69  835 |   -4.33 1766 |  Seton Hall
1737  Josie Gilvin              =  -0.37      190  |   -0.44 1879 |   +0.07 1463 |   -3.90 1738 |  Western Ky.
1738  Keyarah Rainey            =  -0.37       88  |   +0.61  968 |   -0.98 2451 |   -3.69 1719 |  Towson
1739  Chikae Desdunes           =  -0.37      127  |   -1.06 2431 |   +0.69  831 |  +10.33  703 |  Rutgers
1740  Nina Horvath              =  -0.37      109  |   -0.79 2216 |   +0.42 1094 |   -4.71 1800 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Bolanle Yussuf            =  -0.37      108  |   -0.68 2118 |   +0.31 1205 |  +11.18  669 |  BYU
1742  Chloe Escanillas          =  -0.37      133  |   +0.39 1128 |   -0.77 2310 |   -6.35 1915 |  Marist
1743  Beautiful Waheed          =  -0.37      181  |   -0.97 2362 |   +0.59  922 |   +6.30  953 |  Arkansas
1744  Grace Carstensen          =  -0.38      122  |   -1.14 2487 |   +0.76  770 |   -8.05 2018 |  Fla. Atlantic
1745  Sarah Owona               =  -0.38      194  |   -0.43 1875 |   +0.05 1483 |   +1.42 1301 |  Chattanooga
1746  Kylie Diaz                =  -0.38      111  |   +0.25 1245 |   -0.63 2168 |   -2.05 1584 |  UMass Lowell
1747  Olivia Brown              =  -0.38      197  |   +0.18 1316 |   -0.56 2123 |  -13.99 2350 |  Wright St.
1748  Jestiny Dixon             =  -0.39      134  |   -0.75 2188 |   +0.36 1149 |  -25.79 2817 |  Southern U.
1749  Cheyanne Kemp             =  -0.39      109  |   -0.21 1676 |   -0.18 1736 |   -3.54 1708 |  Central Ark.
1750  Charlotte Tuhy            =  -0.39      117  |   +0.08 1421 |   -0.46 2028 |   -5.67 1868 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Elise Hill                =  -0.39      143  |   -1.23 2550 |   +0.84  707 |   +4.00 1107 |  SMU
1752  Zoey Rixter               =  -0.39      136  |   -0.63 2069 |   +0.24 1286 |   -9.71 2129 |  Hampton
1753  Jalyn Brown               =  -0.39      222  |   +0.84  793 |   -1.23 2635 |   -1.73 1556 |  UT Arlington
1754  Chelsy Singleton          =  -0.39      118  |   -0.77 2200 |   +0.38 1137 |   -8.45 2046 |  A&M-Corpus Christi
1755  Eva Bradshaw              =  -0.40       76  |   -0.08 1569 |   -0.32 1898 |   -5.87 1884 |  Stetson
1756  Terryauna Griffin         =  -0.40       80  |   -0.46 1909 |   +0.06 1471 |   -0.80 1495 |  UAB
1757  JoJo Nworie               =  -0.40      163  |   -0.26 1717 |   -0.14 1698 |  -11.65 2239 |  Pacific
1758  Avery Gordon              =  -0.40      138  |   +0.10 1401 |   -0.50 2057 |   +3.78 1129 |  Purdue
1759  Olivia Moore              =  -0.40      138  |   +0.32 1180 |   -0.72 2253 |  -14.51 2384 |  Northern Ariz.
1760  Constanza Aravena         =  -0.40      126  |   -0.64 2079 |   +0.24 1282 |   -8.41 2041 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Mable Doumbia             =  -0.40      121  |   -0.70 2146 |   +0.30 1218 |   -3.58 1710 |  FIU
1762  Joy Madison-Key           =  -0.40      180  |   -0.71 2147 |   +0.30 1217 |   +5.90  978 |  Louisiana Tech
1763  Charia Smith              =  -0.40      259  |   +0.64  944 |   -1.04 2500 |   -2.29 1609 |  Bradley
1764  Jailah Pelly              =  -0.41      216  |   +0.44 1098 |   -0.84 2364 |  -15.04 2406 |  Ark.-Pine Bluff
1765  Niveya Henley             =  -0.41      118  |   +0.42 1110 |   -0.83 2355 |   -9.26 2098 |  Saint Mary's (CA)
1766  Princess Moody            =  -0.41      266  |   -1.42 2680 |   +1.01  575 |   -2.11 1594 |  Providence
1767  Maxine Sutisna            =  -0.41       86  |   +0.67  911 |   -1.08 2527 |   -6.06 1897 |  Cal St. Fullerton
1768  Dany Diaz                 =  -0.41      127  |   -0.70 2136 |   +0.29 1230 |   -2.56 1635 |  Siena
1769  Kate Schat                =  -0.41      139  |   +0.01 1483 |   -0.41 1983 |   +0.50 1382 |  Santa Clara
1770  Sophia Pearl              =  -0.41      226  |   +0.63  955 |   -1.04 2499 |   +3.98 1110 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Olivia Smith              =  -0.41      233  |   -0.03 1526 |   -0.38 1956 |   -2.07 1587 |  IU Indy
1772  Dagny Slomack             =  -0.41      151  |   +0.08 1419 |   -0.49 2051 |   +5.95  975 |  UMBC
1773  Alexandra Eldredge        =  -0.41      147  |   -1.60 2774 |   +1.19  471 |   +0.37 1395 |  Dartmouth
1774  Aurelie Vanderstraeten    =  -0.41      151  |   -0.67 2103 |   +0.25 1268 |   -2.25 1606 |  Bowling Green
1775  Helena Keane              =  -0.42      106  |   -0.60 2034 |   +0.19 1342 |   +1.24 1312 |  Yale
1776  Denver Carlton            =  -0.42      174  |   -0.22 1683 |   -0.20 1759 |   +1.25 1311 |  William & Mary
1777  Neenah George             =  -0.42      172  |   +0.61  965 |   -1.03 2493 |   -9.95 2139 |  Northern Colo.
1778  Emma Lizotte              =  -0.42       76  |   -0.69 2132 |   +0.27 1241 |   -4.83 1808 |  Holy Cross
1779  Casey Vyverman            =  -0.42      172  |   -0.97 2363 |   +0.55  971 |   -3.11 1671 |  Western Mich.
1780  Mia Broom                 =  -0.42      290  |   +0.11 1390 |   -0.53 2090 |   -0.48 1468 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Yaiza Paredes Diaz        =  -0.42      118  |   +0.08 1414 |   -0.50 2059 |   +5.06 1029 |  Southern Ill.
1782  Chanel Ndi                =  -0.42       97  |   -0.08 1568 |   -0.34 1926 |   -8.41 2042 |  Col. of Charleston
1783  Kayla Lorenz              =  -0.42      177  |   -0.23 1690 |   -0.19 1755 |  -10.34 2157 |  San Jose St.
1784  Maiesha Washington        =  -0.42      181  |   -0.95 2350 |   +0.52  996 |   +0.51 1378 |  Missouri St.
1785  Elizabeth Abiara          =  -0.42      156  |   +0.40 1125 |   -0.82 2348 |   +2.91 1183 |  Sacramento St.
1786  Jayla Williams            =  -0.43      117  |   -1.19 2526 |   +0.77  764 |   -4.15 1753 |  Creighton
1787  Kourtney Grossman         =  -0.43      123  |   -0.31 1756 |   -0.12 1670 |   +0.07 1423 |  Eastern Wash.
1788  Paula Pique               =  -0.43      264  |   -0.31 1765 |   -0.11 1658 |   +0.18 1412 |  Cleveland St.
1789  Sophia Dignadice          =  -0.43       91  |   +0.56 1001 |   -0.99 2466 |  -12.31 2274 |  CSUN
1790  Tegan Young               =  -0.43      122  |   -0.11 1592 |   -0.32 1904 |   -3.64 1716 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Alex Newson               =  -0.44      163  |   +0.06 1436 |   -0.50 2056 |   +3.89 1119 |  Rhode Island
1792  Melissa Odom              =  -0.44      110  |   -0.27 1729 |   -0.17 1729 |  +10.09  714 |  Florida St.
1793  Karissa Antoine           =  -0.44      176  |   +0.20 1298 |   -0.64 2183 |   -1.95 1575 |  Siena
1794  Laia Crespin Pastor       =  -0.45      244  |   -0.09 1577 |   -0.36 1932 |   +2.85 1187 |  VCU
1795  Payton Dulin              =  -0.45      144  |   -0.15 1616 |   -0.30 1882 |   -8.48 2049 |  Quinnipiac
1796  Jarahle Daniels           =  -0.45      188  |   -0.82 2250 |   +0.37 1141 |   -1.15 1517 |  Bethune-Cookman
1797  Larissa Hubbard           =  -0.45       78  |   -0.92 2331 |   +0.47 1048 |  -11.02 2201 |  Lamar University
1798  Mylea Monahan             =  -0.45      248  |   -0.93 2334 |   +0.48 1042 |   -5.23 1839 |  Drake
1799  Anna Habra                =  -0.46      183  |   -0.93 2333 |   +0.47 1051 |  -18.19 2559 |  Eastern Mich.
1800  Miya Giles-Jones          =  -0.46      122  |   +0.06 1434 |   -0.52 2083 |  -12.89 2305 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Layla Gold                =  -0.46      165  |   -0.41 1855 |   -0.06 1591 |  -12.15 2268 |  Oakland
1802  Sarah Taub                =  -0.47       79  |   -1.30 2591 |   +0.83  712 |  -15.56 2434 |  McNeese
1803  Cherish Haywood           =  -0.47      165  |   -0.53 1962 |   +0.06 1473 |   -4.17 1756 |  Radford
1804  Rylie Whitehair           =  -0.47      108  |   +0.50 1051 |   -0.97 2445 |  -14.47 2382 |  UTRGV
1805  Sarah Deng                =  -0.47      170  |   -1.12 2474 |   +0.65  874 |   +5.05 1031 |  LMU (CA)
1806  Mason Quinn               =  -0.47      173  |   +0.38 1137 |   -0.85 2371 |   +3.97 1111 |  Boise St.
1807  Karis Finley              =  -0.47      148  |   -0.74 2184 |   +0.27 1246 |   -4.85 1810 |  Drake
1808  Maayan Cohen              =  -0.47      163  |   +0.03 1461 |   -0.51 2060 |   +1.22 1315 |  Middle Tenn.
1809  Stephie Salumu            =  -0.48      167  |   -0.98 2373 |   +0.50 1018 |  -14.88 2397 |  Northwestern St.
1810  Vanessa Sepulveda         =  -0.48      149  |   -0.63 2073 |   +0.16 1368 |   -6.98 1958 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Sydney-James Desroches    =  -0.48      203  |   -0.97 2368 |   +0.49 1033 |   -0.86 1499 |  ETSU
1812  Valencia Fontenelle-Posso =  -0.48      234  |   +0.07 1425 |   -0.56 2115 |  -15.05 2407 |  McNeese
1813  Sophia LeGoullon          =  -0.48       83  |   -0.63 2070 |   +0.14 1382 |   -2.41 1624 |  William & Mary
1814  Kamryn Kitchen            =  -0.49      182  |   +0.71  879 |   -1.20 2614 |   -2.64 1639 |  Coastal Carolina
1815  Kylee Hunt                =  -0.49      242  |   -1.45 2692 |   +0.96  615 |   -2.82 1648 |  ULM
1816  Quinn Eubank              =  -0.49      288  |   -0.38 1816 |   -0.11 1656 |   -9.55 2122 |  Belmont
1817  Noa Lopez Tallon          =  -0.49      162  |   +0.23 1266 |   -0.72 2258 |   -3.61 1713 |  UAlbany
1818  Jermesha Frierson         =  -0.49      227  |   -0.86 2280 |   +0.37 1143 |   -1.19 1519 |  Arkansas St.
1819  Keelie O'Hollaren         =  -0.49      261  |   -0.38 1824 |   -0.11 1654 |   -0.80 1494 |  Air Force
1820  Peyton Hoblock            =  -0.49       99  |   -0.79 2223 |   +0.30 1219 |   +0.02 1429 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Klarissa Goode            =  -0.49      105  |   +0.30 1193 |   -0.79 2327 |   -4.80 1804 |  Binghamton
1822  Madyson Elliott           =  -0.50       95  |   -0.40 1853 |   -0.09 1637 |   -9.56 2123 |  Kennesaw St.
1823  Kayanna Cox               =  -0.50      172  |   +0.13 1354 |   -0.63 2173 |  -10.10 2149 |  UIW
1824  Carsyn Swaney             =  -0.50      169  |   -0.36 1806 |   -0.14 1697 |   -3.46 1699 |  Middle Tenn.
1825  Jayda Holiman             =  -0.50       77  |   -0.15 1622 |   -0.35 1928 |  -12.79 2303 |  East Carolina
1826  Leyocha Marigney          =  -0.50      118  |   -0.82 2253 |   +0.32 1193 |   -5.82 1881 |  Marshall
1827  Elizabeth Lavoie          =  -0.51       93  |   -0.04 1527 |   -0.47 2038 |   -0.71 1487 |  New Hampshire
1828  Sini Luukkonen            =  -0.51      211  |   -0.04 1531 |   -0.47 2035 |   -5.90 1889 |  Kent St.
1829  London Harvey             =  -0.51      147  |   -1.12 2479 |   +0.62  901 |   -6.07 1899 |  Longwood
1830  Zeynep Ozel               =  -0.52      190  |   -0.66 2100 |   +0.15 1379 |   +0.37 1394 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jaida Mcdonald            =  -0.52      137  |   -1.10 2458 |   +0.58  937 |   -8.29 2034 |  Old Dominion
1832  Markayla Holland          =  -0.52      246  |   -1.02 2397 |   +0.50 1023 |   -3.85 1731 |  Ga. Southern
1833  Alisha Murray             =  -0.52      155  |   -1.03 2406 |   +0.51 1013 |  -13.43 2333 |  Alabama A&M
1834  Alex Covill               =  -0.52      163  |   -0.63 2074 |   +0.11 1421 |   -8.83 2068 |  Washington St.
1835  Madilyn Dogs              =  -0.52      177  |   -1.20 2529 |   +0.67  848 |   +0.01 1432 |  NJIT
1836  MELONEY.THAMES            =  -0.53      165  |   +0.02 1464 |   -0.55 2112 |   +5.84  983 |  Southern Miss.
1837  LAKIARA ALEXANDER         =  -0.53      218  |   -0.09 1576 |   -0.44 2009 |   -9.40 2110 |  Tennessee St.
1838  Tiani Ellison             =  -0.53      124  |   -0.14 1610 |   -0.39 1971 |   -7.41 1984 |  Central Ark.
1839  Asa Wolfram               =  -0.53      124  |   -0.74 2173 |   +0.21 1321 |   -1.29 1525 |  Idaho St.
1840  Makayla Jackson           =  -0.53      280  |   -0.73 2167 |   +0.20 1327 |   -6.35 1914 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Lexi Blue                 =  -0.54      230  |   +0.57  996 |   -1.11 2548 |   +0.35 1396 |  Northwestern
1842  Paula Lopez               =  -0.54      316  |   -0.02 1512 |   -0.52 2076 |   -4.95 1818 |  Detroit Mercy
1843  Deborah Ogayemi           =  -0.54      169  |   -1.02 2392 |   +0.48 1041 |   -2.25 1607 |  Sam Houston
1844  Aniya Hubbard             =  -0.55      234  |   -0.19 1653 |   -0.36 1936 |  -10.48 2164 |  Troy
1845  Molly Joyce               =  -0.55      226  |   -0.45 1894 |   -0.10 1648 |   +2.06 1250 |  South Dakota
1846  Brianna Hill              =  -0.55      102  |   -1.08 2438 |   +0.52 1000 |  -17.48 2534 |  Chicago St.
1847  Sahnya Jah                =  -0.56      155  |   -0.44 1883 |   -0.12 1664 |   -3.07 1668 |  Cincinnati
1848  Antil Snoddy              =  -0.56       94  |   -0.45 1901 |   -0.11 1653 |   +1.50 1295 |  Missouri St.
1849  Ava Markowski             =  -0.56      165  |   -0.42 1864 |   -0.14 1705 |   -8.07 2020 |  Omaha
1850  Vivian Onugha             =  -0.56      126  |   -0.94 2346 |   +0.38 1132 |   -8.26 2031 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Claudia Fiel              =  -0.56      207  |   -1.11 2462 |   +0.55  976 |   +0.08 1422 |  Iona
1852  Jasmine Fearne            =  -0.56      124  |   +0.73  864 |   -1.29 2665 |  -10.98 2200 |  Wright St.
1853  Justus Fitzgerald         =  -0.57       99  |   -1.03 2400 |   +0.46 1060 |   -7.52 1990 |  Hampton
1854  Tatum Brown               =  -0.57      138  |   +0.39 1133 |   -0.95 2437 |   -7.82 2004 |  Jacksonville
1855  Da'Naya Ross              =  -0.57      249  |   +0.27 1221 |   -0.84 2362 |  -10.80 2182 |  Grambling
1856  Giselle Grant             =  -0.57      138  |   -1.31 2599 |   +0.74  789 |   -4.70 1798 |  Iona
1857  Malaya Jones              =  -0.57      289  |   -1.17 2509 |   +0.59  923 |   -2.16 1600 |  Louisiana
1858  Deborah Orianegbena       =  -0.58      210  |   +0.34 1168 |   -0.91 2407 |   -6.32 1912 |  South Alabama
1859  Danielle Cameron          =  -0.58      220  |   -0.04 1529 |   -0.54 2104 |   +0.01 1431 |  Youngstown St.
1860  Anya George               =  -0.58      189  |   -1.40 2664 |   +0.82  725 |  -19.10 2603 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Kate Holmquist            =  -0.59       86  |   -0.78 2214 |   +0.20 1330 |   -8.48 2048 |  Montana
1862  Shyla Montgomery          =  -0.59      237  |   -1.41 2672 |   +0.82  722 |   +0.03 1426 |  UAlbany
1863  Isabella Miljkovic        =  -0.59       82  |   -0.52 1954 |   -0.07 1607 |   -5.31 1842 |  Western Mich.
1864  Lexi Carlsen              =  -0.59      171  |   +0.63  953 |   -1.22 2626 |   -7.65 1997 |  Drake
1865  Meghan Murray             =  -0.59      177  |   +0.61  963 |   -1.21 2622 |   -0.18 1445 |  Robert Morris
1866  Tayla Barros              =  -0.59      163  |   -0.90 2316 |   +0.31 1207 |  -10.90 2193 |  Troy
1867  Ari Turla                 =  -0.59       95  |   +0.12 1374 |   -0.71 2249 |   -8.77 2062 |  FGCU
1868  Summer Faleafa            =  -0.59      191  |   -0.72 2156 |   +0.13 1400 |   -1.75 1559 |  ULM
1869  Charish Thompson          =  -0.60      160  |   -0.75 2185 |   +0.15 1377 |   -3.32 1684 |  Charlotte
1870  Sa'Mahn Johnson           =  -0.60      185  |   +0.58  989 |   -1.18 2597 |   -4.80 1805 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Cameron McNamara          =  -0.60      199  |   -0.56 1998 |   -0.04 1576 |   +2.93 1182 |  Bryant
1872  Kailah Correa             =  -0.61      117  |   -0.74 2175 |   +0.13 1395 |   +2.10 1244 |  Monmouth
1873  Kayden Clark              =  -0.61      164  |   +0.33 1172 |   -0.94 2427 |  -13.45 2334 |  Le Moyne
1874  Kasey Bretones            =  -0.61      198  |   +0.27 1222 |   -0.88 2387 |   -6.82 1952 |  Marist
1875  Aaryn Battle              =  -0.61      180  |   -1.52 2728 |   +0.91  652 |   -9.64 2126 |  Hampton
1876  Alexis Riggs              =  -0.61      114  |   -0.24 1696 |   -0.37 1953 |   -3.06 1666 |  VCU
1877  Oralye Kiefer             =  -0.61      183  |   -0.32 1769 |   -0.29 1871 |   -6.36 1916 |  Sacred Heart
1878  Mackenzie Blackford       =  -0.61      223  |   -0.63 2063 |   +0.01 1520 |   -1.99 1579 |  Robert Morris
1879  Gianna Angiolet           =  -0.61      146  |   -0.74 2179 |   +0.13 1398 |  -15.46 2426 |  UTRGV
1880  Maria Anais Rodriguez     =  -0.61      167  |   -1.19 2517 |   +0.57  947 |   +0.41 1390 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Anaya Karriem             =  -0.62      138  |   -0.62 2057 |   +0.01 1529 |  -14.28 2370 |  N.C. A&T
1882  Amiyah Buchanan           =  -0.62      160  |   +0.15 1341 |   -0.76 2306 |  -14.32 2371 |  Southern Ind.
1883  Angel Jones               =  -0.62      171  |   -0.95 2354 |   +0.33 1177 |   -4.98 1819 |  Hofstra
1884  Olivia Flynn              =  -0.62      155  |   +0.43 1107 |   -1.05 2505 |   -1.55 1548 |  IU Indy
1885  Maddie Fitzpatrick        =  -0.62      304  |   -0.55 1987 |   -0.07 1609 |   -7.19 1970 |  Maine
1886  Maria Serrano             =  -0.62      105  |   -0.86 2284 |   +0.24 1277 |  -19.36 2615 |  Evansville
1887  Brooklyn Vaughn           =  -0.62      234  |   +0.20 1295 |   -0.82 2347 |   -6.16 1905 |  Loyola Chicago
1888  Avani Tella               =  -0.62      124  |   -1.65 2799 |   +1.03  564 |   -2.00 1580 |  Mercer
1889  Myka Perry                =  -0.62      148  |   -0.11 1590 |   -0.52 2075 |   -6.65 1935 |  SFA
1890  Roge'Ne' Hillard          =  -0.62       80  |   -1.06 2425 |   +0.43 1081 |  -12.16 2269 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Maren Schmotzer           =  -0.63      159  |   -0.92 2329 |   +0.30 1224 |  -11.62 2237 |  UNI
1892  Nicole Melious            =  -0.63      326  |   +0.61  966 |   -1.24 2638 |   +0.17 1417 |  Siena
1893  Jaelynn Housey            =  -0.63      209  |   -0.70 2141 |   +0.07 1462 |   -6.61 1933 |  Fla. Atlantic
1894  Sofia Moschen             =  -0.63       76  |   -0.81 2239 |   +0.18 1344 |  -17.26 2520 |  Stetson
1895  Addison Godby             =  -0.63      191  |   -1.36 2632 |   +0.73  794 |  -13.13 2319 |  Stetson
1896  Skyler Walker             =  -0.63      115  |   -1.12 2477 |   +0.49 1026 |  -15.92 2461 |  Stonehill
1897  Vera Söderblom            =  -0.63      105  |   -0.66 2099 |   +0.03 1504 |   -9.29 2101 |  USC Upstate
1898  Mirembe Twehamye Montanan =  -0.63      203  |   +0.69  896 |   -1.32 2676 |  -17.27 2522 |  Utah St.
1899  Jasmine Davis             =  -0.64      204  |   -0.50 1941 |   -0.13 1691 |  -17.01 2504 |  Ark.-Pine Bluff
1900  Alli Carlson              =  -0.64      207  |   -1.85 2852 |   +1.22  457 |   -3.90 1736 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Laniah Davis              =  -0.64      114  |   -0.87 2290 |   +0.23 1299 |   -7.29 1977 |  NIU
1902  Carrington Jones          =  -0.64      237  |   +0.30 1191 |   -0.95 2433 |  -16.64 2491 |  Southeast Mo. St.
1903  Charlotte Abraham         =  -0.65      191  |   -0.34 1788 |   -0.30 1886 |   -8.19 2025 |  Washington St.
1904  Anaya Harris              =  -0.65      129  |   -0.12 1598 |   -0.53 2091 |   -5.84 1882 |  Marshall
1905  Halle Dolliver            =  -0.65      208  |   +0.81  813 |   -1.46 2740 |   -8.48 2047 |  Omaha
1906  Mia Hammonds              =  -0.65      174  |   -0.39 1835 |   -0.26 1834 |   -1.03 1511 |  UTSA
1907  Jocelyne Grier            =  -0.65      348  |   -0.45 1888 |   -0.21 1771 |   -0.16 1444 |  Boston College
1908  Emilie Beggs              =  -0.65       96  |   +0.35 1156 |   -1.01 2477 |   +2.13 1242 |  San Francisco
1909  Maria Messling            =  -0.66      149  |   -0.31 1761 |   -0.34 1925 |   -2.80 1646 |  Western Ill.
1910  Hannah Coons              =  -0.66      119  |   +0.97  703 |   -1.63 2802 |  -19.21 2607 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Mariah Sain               =  -0.66      237  |   -0.15 1617 |   -0.51 2063 |   -3.02 1660 |  Charlotte
1912  Mildred Dibua             =  -0.66      201  |   -0.56 1997 |   -0.10 1645 |   -6.55 1928 |  East Carolina
1913  Abby Duchscherer          =  -0.66       80  |   -0.01 1495 |   -0.65 2192 |  -11.65 2240 |  North Dakota
1914  Ella Kreuzer              =  -0.66      190  |   +0.08 1413 |   -0.74 2291 |   -2.94 1655 |  Bucknell
1915  Keke Butler               =  -0.66      151  |   -1.10 2453 |   +0.44 1079 |   -8.06 2019 |  Fla. Atlantic
1916  Peyton Bradley            =  -0.66      156  |   -0.22 1681 |   -0.45 2016 |   -2.37 1620 |  UAB
1917  McKenna Johnson           =  -0.67       89  |   -0.74 2171 |   +0.07 1466 |   -6.69 1942 |  North Dakota St.
1918  Gabby Scott               =  -0.67       90  |   +0.60  975 |   -1.27 2656 |   -1.38 1531 |  UMBC
1919  Sira Diarra               =  -0.67       85  |   -0.88 2301 |   +0.21 1314 |   -2.60 1637 |  Robert Morris
1920  KK Brodie                 =  -0.67      206  |   -0.91 2318 |   +0.24 1283 |  -11.47 2231 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Paige Engels              =  -0.67       97  |   -0.52 1960 |   -0.15 1718 |  -15.43 2425 |  Cornell
1922  Nuria Ausaverri           =  -0.68      103  |   +0.19 1304 |   -0.87 2383 |   -0.70 1486 |  Boston College
1923  Maya Thompson             =  -0.68      105  |   +1.43  470 |   -2.10 2923 |   -9.05 2084 |  New Mexico
1924  Lilli Barnes              =  -0.68      239  |   +0.64  940 |   -1.32 2674 |  -10.01 2143 |  Ball St.
1925  Jasmine Nivar             =  -0.68      134  |   -1.20 2533 |   +0.52  995 |   +7.12  902 |  Florida St.
1926  Hannah Moss               =  -0.68      125  |   -0.23 1693 |   -0.45 2022 |   +1.88 1265 |  Western Caro.
1927  Hildur Gunnsteinsdóttir   =  -0.69      129  |   -0.50 1937 |   -0.19 1749 |   -5.28 1840 |  Boston U.
1928  Taylor Derkack            =  -0.69      113  |   -0.03 1524 |   -0.65 2189 |   -8.40 2040 |  Massachusetts
1929  Aisha Dabo                =  -0.69      115  |   -0.57 2002 |   -0.12 1671 |   -4.86 1812 |  Drexel
1930  MD Ntambue                =  -0.69      271  |   -0.63 2067 |   -0.06 1598 |   -6.68 1940 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Wilma Tuomi               =  -0.69      198  |   -1.02 2394 |   +0.33 1185 |   -2.88 1651 |  Iona
1932  Kaylin Jackson            =  -0.69      132  |   -1.49 2714 |   +0.80  737 |   +4.00 1106 |  SMU
1933  Nora Arozena              =  -0.69       77  |   -1.40 2671 |   +0.71  811 |   -5.62 1863 |  Boston College
1934  Nia Coleman               =  -0.69      253  |   +0.27 1218 |   -0.96 2444 |  -11.90 2256 |  West Florida
1935  Amy Kurkowski             =  -0.69      173  |   -0.69 2133 |   +0.00 1531 |  -10.24 2153 |  North Ala.
1936  Caitlyn Jones             =  -0.69      399  |   +0.44 1096 |   -1.13 2573 |   +4.39 1078 |  UCF
1937  Ineivi Plata              =  -0.70      209  |   -0.41 1856 |   -0.29 1870 |  -17.75 2546 |  Saint Peter's
1938  Averie Harding            =  -0.70      141  |   -0.37 1809 |   -0.33 1915 |   -0.37 1459 |  New Hampshire
1939  Kelian Cedano             =  -0.70      138  |   +0.26 1227 |   -0.96 2442 |   -6.78 1949 |  Hofstra
1940  Cora Olsen                =  -0.70      147  |   -1.12 2471 |   +0.42 1099 |   -6.38 1917 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Colleen Phiri             =  -0.71      226  |   -0.79 2218 |   +0.08 1449 |   -5.58 1860 |  Holy Cross
1942  Morgan Borgstadt          =  -0.71      196  |   -1.89 2860 |   +1.19  470 |  -11.18 2210 |  UIW
1943  SAMIAH.PUCKETT            =  -0.71       99  |   -0.47 1917 |   -0.24 1804 |  -10.70 2174 |  South Carolina St.
1944  Genevive Wedemeyer        =  -0.71      169  |   -0.53 1967 |   -0.18 1742 |   +1.86 1266 |  Bryant
1945  Cristina Sánchez Cerqueir =  -0.71      188  |   -1.01 2390 |   +0.30 1220 |  -12.18 2271 |  San Jose St.
1946  Ava Card                  =  -0.71      107  |   +0.11 1387 |   -0.82 2345 |   +0.41 1388 |  Chattanooga
1947  Alma Rashelbach           =  -0.71      107  |   -1.32 2606 |   +0.61  905 |  -23.18 2735 |  Northern Ky.
1948  Sophia Loden              =  -0.71      193  |   +0.08 1412 |   -0.80 2329 |  -15.33 2419 |  Southern Ind.
1949  Taylor Spencer            =  -0.72       77  |   -0.09 1574 |   -0.63 2170 |   -5.43 1851 |  Sam Houston
1950  MG Talle                  =  -0.72      178  |   -0.95 2355 |   +0.23 1292 |   -3.66 1717 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Aoibhe Gormley            =  -0.73      146  |   -0.06 1556 |   -0.66 2203 |   -4.21 1757 |  Boston U.
1952  Izzy Pugh                 =  -0.73      186  |   -0.06 1552 |   -0.67 2206 |   -5.43 1850 |  Milwaukee
1953  Jamiria Jones             =  -0.73      181  |   -0.79 2217 |   +0.06 1476 |   -4.65 1793 |  Ga. Southern
1954  Madison Ohm               =  -0.73      225  |   -0.03 1520 |   -0.70 2233 |   -7.40 1983 |  Marist
1955  Lea Vukic                 =  -0.73      125  |   -1.27 2570 |   +0.54  986 |   +1.34 1305 |  Yale
1956  Rita Gomes                =  -0.73       98  |   -0.03 1518 |   -0.71 2240 |   -8.89 2076 |  Milwaukee
1957  Colleena Bryant           =  -0.73      125  |   +0.84  789 |   -1.57 2787 |   -7.38 1981 |  Detroit Mercy
1958  Jenna Cook                =  -0.73       81  |   -0.47 1918 |   -0.26 1830 |  -14.24 2367 |  Central Ark.
1959  Taylor Ross               =  -0.73      121  |   +0.49 1059 |   -1.22 2627 |   -3.53 1707 |  UTSA
1960  Myah Hazelton             =  -0.74      114  |   -1.64 2795 |   +0.91  654 |   +9.84  725 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Kendall Barnes            =  -0.74      101  |   -0.30 1753 |   -0.43 2004 |   -7.18 1969 |  Milwaukee
1962  Maya Woodson              =  -0.74      142  |   -0.82 2243 |   +0.08 1456 |   -9.63 2125 |  Hampton
1963  Mikayla Johnson           =  -0.74      105  |   -0.45 1902 |   -0.29 1865 |   +4.56 1067 |  UCF
1964  Nya Burns                 =  -0.74      185  |   -0.78 2209 |   +0.04 1497 |   -1.27 1524 |  UAB
1965  Paris Lauro               =  -0.74       96  |   +0.43 1100 |   -1.18 2593 |   -1.25 1521 |  Weber St.
1966  Jada Mills                =  -0.75      127  |   -0.94 2339 |   +0.19 1337 |  -17.93 2552 |  Saint Peter's
1967  Maddie Heiss              =  -0.75      244  |   -0.03 1523 |   -0.71 2251 |  -10.03 2144 |  Wofford
1968  Emma Deste                =  -0.75       98  |   -1.01 2391 |   +0.27 1254 |  -19.13 2604 |  North Ala.
1969  Abbie Boutilier           =  -0.75      175  |   -2.07 2895 |   +1.32  401 |  -17.10 2510 |  Eastern Ill.
1970  Anilys Rolon              =  -0.75      172  |   -0.67 2107 |   -0.08 1618 |   -5.71 1873 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Briana Rivera             =  -0.75      220  |   -0.80 2229 |   +0.05 1488 |  -12.32 2275 |  Samford
1972  Amany Lopez               =  -0.75       80  |   -0.63 2066 |   -0.12 1674 |  -14.26 2369 |  UNC Asheville
1973  Takeira Ramey             =  -0.75      123  |   -1.10 2460 |   +0.36 1159 |   -3.69 1718 |  Loyola Maryland
1974  Camri Hobbs               =  -0.75      124  |   -0.27 1722 |   -0.49 2047 |   +3.03 1172 |  Western Caro.
1975  Rissi Smith               =  -0.75       87  |   +0.11 1386 |   -0.86 2379 |  -18.42 2572 |  Stonehill
1976  Angela Le Faou            =  -0.76      156  |   -0.05 1548 |   -0.70 2239 |   -8.43 2045 |  Loyola Chicago
1977  Fantasia James            =  -0.76      146  |   -1.48 2710 |   +0.72  806 |   -9.38 2107 |  FIU
1978  Ellery Minch              =  -0.76       82  |   -0.21 1678 |   -0.55 2111 |   -8.29 2033 |  Western Ky.
1979  Amiyah Donaldson          =  -0.76       84  |   -1.10 2459 |   +0.34 1173 |   -9.72 2130 |  Hampton
1980  Jada Cook                 =  -0.76      129  |   +0.12 1378 |   -0.88 2388 |   +0.04 1425 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Kylie Marshall            =  -0.76      142  |   -1.01 2389 |   +0.25 1273 |   +5.11 1026 |  Southern Miss.
1982  Gabriella Morales         =  -0.76      114  |   -0.56 1994 |   -0.21 1772 |  -10.83 2186 |  Jacksonville St.
1983  Alanna Neale              =  -0.76      262  |   +0.01 1478 |   -0.78 2321 |   -2.19 1604 |  Seattle U
1984  Shelcie LeBlanc           =  -0.77      114  |   -0.59 2022 |   -0.17 1735 |   -5.65 1865 |  Nicholls
1985  Maeva Fotsa               =  -0.77       86  |   -0.02 1509 |   -0.75 2296 |   -7.50 1989 |  Robert Morris
1986  Dani Guedet               =  -0.77      168  |   +0.48 1070 |   -1.25 2641 |  -10.46 2163 |  Valparaiso
1987  Tia Bryant                =  -0.77       83  |   -0.02 1508 |   -0.75 2299 |  -17.78 2547 |  Gardner-Webb
1988  Julia Hall                =  -0.77      201  |   +0.41 1122 |   -1.18 2595 |   -3.38 1689 |  IU Indy
1989  Makayla Minshall          =  -0.77      131  |   -0.29 1736 |   -0.49 2050 |  -15.73 2445 |  Queens (NC)
1990  Alexica Murphy            =  -0.77      150  |   +0.24 1257 |   -1.01 2482 |  -10.71 2176 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Carla Ramirez             =  -0.78      281  |   -0.68 2113 |   -0.10 1644 |   -8.25 2028 |  New Haven
1992  Mary-Kate Tshibuabua      =  -0.78      205  |   +0.20 1297 |   -0.98 2455 |   -0.44 1465 |  George Mason
1993  Bailey Breen              =  -0.78      110  |   -0.64 2075 |   -0.14 1706 |  -15.14 2412 |  Maine
1994  Cam Ward                  =  -0.78      170  |   +0.53 1023 |   -1.31 2671 |  -10.05 2146 |  Jacksonville St.
1995  Elauni Bennett            =  -0.78      190  |   -0.36 1804 |   -0.42 1993 |   -9.52 2119 |  Kansas City
1996  Meghan Gentile            =  -0.78      206  |   +0.73  868 |   -1.51 2758 |   -1.33 1529 |  West Ga.
1997  Erica Carr                =  -0.78      157  |   -0.08 1567 |   -0.71 2243 |  -16.15 2473 |  Northwestern St.
1998  Elyse Mitchell            =  -0.79      113  |   -0.78 2210 |   -0.01 1537 |  -15.34 2420 |  CSU Bakersfield
1999  Sarah Miller              =  -0.79      131  |   -1.30 2592 |   +0.51 1007 |   -2.10 1590 |  UC Irvine
2000  Mari Milton               =  -0.79      282  |   -1.02 2398 |   +0.23 1290 |   -4.53 1784 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Allie Roden               =  -0.79       83  |   +0.02 1470 |   -0.81 2339 |   +2.78 1195 |  Colorado St.
2002  Jada Leonard              =  -0.79      128  |   -0.97 2361 |   +0.17 1353 |   -2.49 1628 |  Youngstown St.
2003  Kayla Cleaveland          =  -0.79      260  |   -0.68 2119 |   -0.11 1659 |   -4.13 1752 |  Ga. Southern
2004  Mimi Moon                 =  -0.79       79  |   -0.61 2040 |   -0.19 1750 |  -11.03 2202 |  Cal St. Fullerton
2005  Marley Long               =  -0.80      134  |   -0.29 1738 |   -0.51 2065 |   -3.03 1661 |  William & Mary
2006  Skylar Durley             =  -0.80      147  |   -0.20 1665 |   -0.60 2151 |  -12.59 2288 |  Penn St.
2007  Nalyce Dudley             =  -0.80      227  |   -1.46 2704 |   +0.66  859 |   -8.83 2069 |  Sacred Heart
2008  Mia Gaines                =  -0.81       81  |   -0.88 2300 |   +0.08 1455 |   -4.73 1801 |  Southern Ill.
2009  Belle Bramer              =  -0.81       79  |   -0.36 1801 |   -0.45 2017 |  -10.68 2173 |  Lehigh
2010  Audrey Bhesania           =  -0.81      116  |   -0.94 2348 |   +0.13 1394 |  -10.49 2165 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Sofia Vitucci             =  -0.81      228  |   +0.61  971 |   -1.42 2718 |   -5.06 1824 |  Canisius
2012  Malia Tharpe              =  -0.81       95  |   +0.12 1372 |   -0.94 2421 |   -4.94 1817 |  FIU
2013  Olivia Stephens           =  -0.82       78  |   -0.02 1511 |   -0.80 2330 |   -7.04 1963 |  Utah Valley
2014  Audreonia Benson          =  -0.82      143  |   -1.83 2846 |   +1.01  572 |   -4.58 1791 |  Arkansas St.
2015  Noelle Anthon             =  -0.82       76  |   -0.69 2131 |   -0.13 1685 |   -0.58 1473 |  Marquette
2016  Sara Barhoum              =  -0.82      173  |   +0.11 1380 |   -0.93 2420 |  -12.74 2297 |  Portland St.
2017  Destinee Salgado          =  -0.82       90  |   -0.05 1542 |   -0.77 2317 |   -5.80 1880 |  Charlotte
2018  Ashlynn Chlarson          =  -0.82      118  |   -0.30 1752 |   -0.52 2078 |   -2.54 1633 |  Grand Canyon
2019  Dianna Blake              =  -0.83      112  |   -0.94 2349 |   +0.12 1409 |  -24.02 2758 |  N.C. Central
2020  Indya Davis               =  -0.83      188  |   -1.14 2488 |   +0.31 1204 |  -23.69 2747 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Lexi Sepulveda            =  -0.83      165  |   -0.49 1930 |   -0.34 1922 |  -14.58 2385 |  Southern Ind.
2022  Nia Chima                 =  -0.83      152  |   -0.78 2202 |   -0.05 1587 |   -1.66 1554 |  UMass Lowell
2023  Kelyn Johnson             =  -0.83       90  |   -0.84 2272 |   +0.01 1527 |  -18.59 2581 |  Evansville
2024  Isa Grant                 =  -0.83      109  |   +0.60  973 |   -1.43 2727 |   -9.21 2094 |  Navy
2025  Jenna Twedt               =  -0.83      164  |   +0.30 1194 |   -1.13 2572 |  -16.58 2489 |  UNI
2026  Shariah Baynes            =  -0.84      179  |   -0.62 2058 |   -0.21 1779 |   +0.95 1348 |  UMBC
2027  Shakirah Edwards          =  -0.84      191  |   -1.30 2589 |   +0.46 1061 |  -12.99 2313 |  Troy
2028  Ayianna Johnson           =  -0.84      132  |   -0.35 1793 |   -0.49 2055 |   +5.31 1011 |  Arkansas
2029  Lucia Moreno              =  -0.84       87  |   -0.61 2047 |   -0.23 1799 |  -16.79 2497 |  UC Riverside
2030  Tracey Bershers           =  -0.85      139  |   -0.51 1949 |   -0.34 1921 |  -10.50 2166 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jasmine Mckay             =  -0.85      198  |   -0.90 2308 |   +0.05 1490 |  -11.30 2221 |  New Haven
2032  Lili Harrison             =  -0.85       80  |   -1.13 2481 |   +0.28 1237 |   -9.51 2117 |  Wichita St.
2033  Mya Zaccagnini            =  -0.85      101  |   +0.99  683 |   -1.84 2859 |  -15.56 2433 |  Iona
2034  Mame Kane                 =  -0.85      127  |   -1.15 2494 |   +0.30 1214 |  -29.79 2885 |  Texas Southern
2035  Elyse MacDonough          =  -0.85      162  |   -0.35 1792 |   -0.50 2058 |   -0.74 1491 |  St. Bonaventure
2036  Alexa Washington          =  -0.85      152  |   -0.25 1709 |   -0.60 2147 |   -4.17 1755 |  North Florida
2037  Kelsey Langston           =  -0.85      180  |   -0.99 2378 |   +0.14 1389 |  -11.77 2245 |  Cornell
2038  Catherine Gilwee          =  -0.85      286  |   +1.24  558 |   -2.10 2919 |   -2.39 1623 |  Vermont
2039  Leila Nunez               =  -0.85      271  |   -0.58 2011 |   -0.28 1851 |  -10.89 2190 |  LIU
2040  Mylee Stiefel             =  -0.85       82  |   -1.48 2712 |   +0.63  893 |   -9.11 2086 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Brynna Pukis              =  -0.85      122  |   -1.56 2749 |   +0.70  819 |   +0.59 1371 |  Idaho
2042  Kyaija Stewart            =  -0.86      101  |   -0.60 2033 |   -0.25 1820 |  -15.74 2446 |  Presbyterian
2043  Mahaila Harrison          =  -0.86      214  |   +0.48 1063 |   -1.34 2684 |  -10.93 2196 |  Nevada
2044  Abigail Holtman           =  -0.86      211  |   -0.80 2227 |   -0.06 1600 |   -2.33 1616 |  Mercer
2045  Jaety Mandaquit           =  -0.86       82  |   -0.56 2001 |   -0.30 1880 |   -0.91 1502 |  Sacramento St.
2046  Haya Abdel Aal            =  -0.86       92  |   -0.73 2164 |   -0.13 1694 |  -22.29 2707 |  Bellarmine
2047  Audrey Shields            =  -0.86      125  |   -0.59 2021 |   -0.27 1847 |   -4.28 1762 |  Providence
2048  Jessie Joaquim            =  -0.86      205  |   -1.17 2510 |   +0.31 1206 |  -12.94 2310 |  Akron
2049  Jessica Wangolo           =  -0.87      103  |   -0.34 1786 |   -0.53 2092 |  -15.93 2462 |  Le Moyne
2050  Meegan Fahy               =  -0.87      197  |   -0.45 1896 |   -0.42 1991 |   -4.47 1779 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Jana Falsdottir           =  -0.87      192  |   -0.16 1626 |   -0.71 2248 |   -8.53 2051 |  Cal St. Fullerton
2052  Katelyn Field             =  -0.87       76  |   -0.35 1791 |   -0.52 2088 |   -1.11 1515 |  Oregon St.
2053  Nora Ezike                =  -0.87      278  |   +0.12 1370 |   -1.00 2470 |   -6.66 1936 |  Stanford
2054  Kylie Morris              =  -0.88      135  |   -0.67 2106 |   -0.21 1769 |  -11.33 2224 |  LIU
2055  Denver Anderson           =  -0.88      136  |   -1.56 2751 |   +0.68  838 |   -5.42 1849 |  Southern Utah
2056  Jade Clack                =  -0.88      172  |   -0.57 2006 |   -0.31 1891 |   +8.83  779 |  Tulsa
2057  MORGAN.COCHRAN            =  -0.88       98  |   -1.85 2851 |   +0.97  605 |   -9.43 2111 |  South Carolina St.
2058  Marckalia Celestine       =  -0.88       85  |   -0.75 2189 |   -0.13 1689 |   -9.56 2124 |  North Ala.
2059  Brooklyn Fely             =  -0.88      171  |   -0.29 1742 |   -0.59 2140 |   -3.83 1729 |  Southern Utah
2060  Ella Wedin                =  -0.88      114  |   -0.64 2081 |   -0.24 1806 |  -11.25 2215 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Laynee Torres-Kahapea     =  -0.88      265  |   -0.36 1807 |   -0.52 2081 |  -12.60 2290 |  Portland St.
2062  Jadyn Fife                =  -0.88      172  |   -0.55 1986 |   -0.33 1918 |   -6.16 1904 |  East Texas A&M
2063  Comari Mitchell           =  -0.88       86  |   -1.39 2659 |   +0.51 1014 |   -6.25 1910 |  Hofstra
2064  Britiya Curtis            =  -0.89      264  |   -0.90 2315 |   +0.02 1519 |   -5.22 1837 |  Nicholls
2065  Tabi Clark                =  -0.89      105  |   -1.40 2665 |   +0.51 1008 |   -5.02 1821 |  Utah Valley
2066  Jayci Allen               =  -0.89      222  |   +0.91  745 |   -1.80 2845 |   +1.62 1285 |  Indiana St.
2067  Alex Pirog                =  -0.89      107  |   -0.82 2251 |   -0.07 1608 |  -13.06 2318 |  Northern Colo.
2068  Victoria Rivera           =  -0.89      209  |   -1.08 2445 |   +0.19 1339 |  -11.27 2218 |  Pacific
2069  Carly Sweazie             =  -0.89       92  |   -0.77 2195 |   -0.13 1682 |   -5.08 1828 |  NJIT
2070  Madison Bob               =  -0.89      182  |   -0.02 1516 |   -0.87 2385 |   -2.35 1618 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Ciniya Moore              =  -0.90      127  |   -0.15 1618 |   -0.75 2293 |   -0.94 1506 |  Yale
2072  Lucia Navarro             =  -0.90      111  |   -0.88 2294 |   -0.02 1552 |  -15.69 2441 |  Tarleton St.
2073  Ari Mason                 =  -0.90       78  |   -1.02 2396 |   +0.12 1405 |  -21.50 2686 |  LSU New Orleans
2074  Ruth Banjoko              =  -0.91      160  |   +0.13 1361 |   -1.03 2496 |  -19.02 2602 |  Ark.-Pine Bluff
2075  Anna McCarn               =  -0.91      122  |   -1.28 2578 |   +0.37 1142 |  -15.54 2430 |  Lindenwood
2076  Na-kyah Williams          =  -0.91      168  |   -1.33 2616 |   +0.43 1085 |  -10.40 2159 |  Central Conn. St.
2077  Caydence Hadley           =  -0.91      273  |   +0.29 1204 |   -1.20 2618 |   -1.19 1518 |  Siena
2078  Jade Brown                =  -0.92      135  |   -1.39 2660 |   +0.47 1046 |  -10.62 2171 |  Omaha
2079  Malvina Haziri            =  -0.92      100  |   -0.58 2015 |   -0.34 1920 |  -12.60 2289 |  Washington St.
2080  Drew Alexander            =  -0.92       78  |   -0.53 1969 |   -0.39 1965 |  -22.12 2700 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Mia Davis                 =  -0.92      243  |   -0.17 1643 |   -0.75 2298 |   -6.74 1947 |  Old Dominion
2082  Hayden Kaut               =  -0.93      101  |   +0.24 1254 |   -1.17 2590 |   -9.11 2087 |  Montana
2083  Zyriah Price              =  -0.93      137  |   -0.38 1822 |   -0.55 2109 |   -8.83 2070 |  Hawaii
2084  Tylissa Henderson         =  -0.93      165  |   +0.12 1369 |   -1.05 2507 |  -11.46 2229 |  Grambling
2085  Janyah Bohanon            =  -0.93      259  |   -0.20 1664 |   -0.73 2275 |  -16.48 2485 |  Eastern Ill.
2086  Akilah Shelton            =  -0.93      182  |   -1.38 2653 |   +0.45 1063 |   -5.06 1825 |  Bethune-Cookman
2087  Bailey Tabeling           =  -0.93      155  |   -0.02 1506 |   -0.91 2409 |   -6.98 1957 |  Ohio
2088  Ella Corry                =  -0.93      272  |   +0.43 1104 |   -1.36 2695 |   -5.62 1864 |  Buffalo
2089  Jada Kennedy              =  -0.93       99  |   +0.25 1239 |   -1.19 2607 |   +4.44 1072 |  Portland
2090  Noelia Mourino            =  -0.93      108  |   -0.78 2211 |   -0.15 1722 |   +0.41 1391 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Amijah Price              =  -0.94      188  |   -0.20 1667 |   -0.74 2285 |   -3.50 1704 |  Louisiana
2092  Emma Zuccon               =  -0.94      111  |   -0.11 1596 |   -0.82 2350 |   -7.56 1994 |  UAlbany
2093  Erika Mace                =  -0.94      267  |   -0.42 1860 |   -0.52 2085 |  -11.75 2244 |  San Jose St.
2094  Aminata Sowe              =  -0.94      250  |   -0.67 2104 |   -0.27 1843 |   -3.30 1681 |  Louisiana
2095  Savannah McGowan          =  -0.94       93  |   -0.60 2032 |   -0.34 1924 |   -7.02 1960 |  St. Thomas (MN)
2096  Lena Walz                 =  -0.94      215  |   -0.79 2219 |   -0.15 1720 |   -9.78 2135 |  Mercyhurst
2097  Stephany Goncalves        =  -0.94      161  |   -0.87 2289 |   -0.07 1606 |  -12.90 2307 |  Tarleton St.
2098  Claire Gregwer            =  -0.94      290  |   -0.30 1751 |   -0.64 2181 |   -4.10 1750 |  Purdue Fort Wayne
2099  Hannah Griffin            =  -0.94      249  |   +0.48 1062 |   -1.43 2725 |   -6.42 1919 |  Holy Cross
2100  Tuana Coskun              =  -0.95      223  |   -0.80 2232 |   -0.15 1714 |   -7.16 1967 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Madisyn Moore-Nicholson   =  -0.95      135  |   -0.53 1968 |   -0.42 1989 |  -10.87 2188 |  American
2102  Kendall Eddy              =  -0.95      245  |   -0.43 1877 |   -0.52 2072 |   -6.14 1903 |  Holy Cross
2103  Olivia Austin             =  -0.95      149  |   -1.97 2874 |   +1.02  569 |   -1.55 1547 |  Dartmouth
2104  Teyahna Bond              =  -0.95      155  |   +0.03 1462 |   -0.99 2463 |  -12.46 2282 |  Hawaii
2105  Damara Allen              =  -0.95      159  |   -0.82 2244 |   -0.14 1696 |   -3.33 1685 |  UTSA
2106  Emma Bryant               =  -0.96      108  |   -2.11 2902 |   +1.15  495 |   -6.59 1931 |  Idaho St.
2107  Bailey Hape               =  -0.96      100  |   -0.71 2150 |   -0.25 1816 |  -17.53 2538 |  Samford
2108  Fernanda Ovalle           =  -0.96      211  |   -0.68 2117 |   -0.28 1853 |  -18.98 2600 |  Eastern Mich.
2109  Taler Thornton            =  -0.97      173  |   -0.24 1700 |   -0.73 2273 |  -12.79 2302 |  Jackson St.
2110  Maya Robinson             =  -0.97       83  |   -1.01 2388 |   +0.04 1498 |   -8.24 2027 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Viktoria Ranisavljevic    =  -0.97      155  |   -0.83 2260 |   -0.14 1702 |   -3.92 1739 |  UAB
2112  Laura Molnárová           =  -0.97      111  |   +0.31 1182 |   -1.28 2661 |  -19.76 2632 |  LIU
2113  Jade Crook                =  -0.97      154  |   -0.43 1869 |   -0.54 2107 |   +5.89  979 |  Colorado
2114  Olivia Kulyk              =  -0.97      134  |   -1.07 2433 |   +0.09 1440 |  -11.33 2225 |  Fordham
2115  LaReesha Cawthorn         =  -0.98      169  |   +0.06 1438 |   -1.03 2494 |  -12.13 2262 |  Tennessee Tech
2116  Christina Liggio          =  -0.98      135  |   -0.74 2177 |   -0.24 1803 |   -6.71 1943 |  Navy
2117  Christa Ramos             =  -0.98       85  |   -0.55 1988 |   -0.43 1996 |  -16.04 2468 |  Central Conn. St.
2118  Maja Rohkohl              =  -0.98       82  |   -0.51 1951 |   -0.47 2032 |   -3.43 1693 |  Duquesne
2119  Kaylen Reed               =  -0.98      224  |   -0.24 1704 |   -0.73 2277 |   -3.44 1696 |  Western Ill.
2120  Ava Locklear              =  -0.98      236  |   -1.28 2580 |   +0.31 1211 |   +0.15 1419 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  My'Asia Young             =  -0.98      145  |   -0.62 2049 |   -0.37 1942 |   +2.00 1254 |  Western Caro.
2122  Ari Mercado               =  -0.98       96  |   -1.31 2603 |   +0.33 1182 |   -5.21 1835 |  William & Mary
2123  Lea Bartelme              =  -0.99      130  |   -0.55 1991 |   -0.43 2005 |   +7.08  907 |  Maryland
2124  Amina Traore              =  -0.99      187  |   -0.05 1545 |   -0.94 2424 |   -1.91 1573 |  Marquette
2125  Sa'lah Hemingway          =  -0.99      138  |   +0.12 1367 |   -1.12 2551 |   -6.68 1939 |  Howard
2126  Elizabeth Archer          =  -1.00      105  |   +0.27 1223 |   -1.26 2652 |  -14.11 2360 |  American
2127  Otaifo Esenabhalu         =  -1.00      144  |   -0.68 2127 |   -0.31 1893 |   +0.33 1400 |  North Texas
2128  Katie Fox                 =  -1.00       79  |   -0.62 2051 |   -0.38 1959 |  -10.81 2184 |  SFA
2129  Zaviyana Madison          =  -1.00      154  |   -0.71 2152 |   -0.28 1861 |  -12.94 2309 |  UIW
2130  Camille Wiley             =  -1.00      117  |   -1.22 2541 |   +0.22 1309 |  -24.24 2767 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Yves Cox                  =  -1.00      123  |   -0.47 1915 |   -0.53 2093 |  -15.96 2464 |  N.C. A&T
2132  Jizelle James             =  -1.00      122  |   -1.68 2811 |   +0.68  839 |  -11.47 2232 |  Norfolk St.
2133  Dylande Innocent          =  -1.00       96  |   +0.25 1241 |   -1.26 2645 |  -18.41 2571 |  Presbyterian
2134  Maraja Pass               =  -1.01      150  |   -0.54 1976 |   -0.47 2033 |  -15.81 2453 |  N.C. A&T
2135  Mikaylah Manley           =  -1.01       99  |   -0.72 2159 |   -0.28 1863 |   -8.20 2026 |  Louisiana
2136  Tiana Thompson            =  -1.01      190  |   -0.25 1707 |   -0.76 2309 |   -8.65 2056 |  La Salle
2137  Madison Hall              =  -1.02       90  |   +0.08 1415 |   -1.10 2537 |   -9.31 2104 |  Vermont
2138  Siena Guttadauro          =  -1.02      139  |   +0.52 1033 |   -1.54 2774 |   -3.44 1698 |  Weber St.
2139  Dylan Philip              =  -1.03       81  |   -1.23 2548 |   +0.20 1328 |  -18.47 2573 |  Montana St.
2140  Juju Leroux               =  -1.03      190  |   -1.57 2756 |   +0.54  979 |   -8.83 2067 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Trinity Massenberg        =  -1.03      129  |   -0.40 1845 |   -0.63 2174 |   -4.55 1787 |  George Mason
2142  Savanna Jones             =  -1.03       88  |   -0.70 2137 |   -0.33 1919 |   -1.06 1513 |  Seton Hall
2143  Sravya Janapati           =  -1.03      146  |   -0.68 2112 |   -0.36 1934 |   -8.03 2016 |  Brown
2144  Autumn Simon              =  -1.04      115  |   -1.19 2522 |   +0.15 1374 |  -22.70 2722 |  Delaware St.
2145  Preslee Hartsock          =  -1.04      180  |   -0.05 1541 |   -0.99 2467 |  -17.52 2537 |  Oral Roberts
2146  Jaeda Wilson              =  -1.04      156  |   -0.39 1832 |   -0.66 2195 |   -5.51 1856 |  George Washington
2147  Genesis Harris            =  -1.04      142  |   -1.51 2726 |   +0.47 1049 |  -13.39 2332 |  Tennessee St.
2148  Kearra Jones              =  -1.04      136  |   -1.06 2422 |   +0.01 1522 |   -7.70 1998 |  Howard
2149  Tyja Beans                =  -1.04      115  |   -0.18 1645 |   -0.87 2381 |  -10.56 2167 |  Col. of Charleston
2150  Ada Anamekwe              =  -1.05      195  |   -1.11 2461 |   +0.06 1480 |   -3.62 1715 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Jacei Denley              =  -1.05      191  |   -0.95 2353 |   -0.10 1642 |  -15.31 2417 |  Lamar University
2152  Leah Middleton            =  -1.05      276  |   +0.32 1179 |   -1.38 2699 |   -4.85 1811 |  NIU
2153  Emma Kirby                =  -1.05      198  |   -1.30 2588 |   +0.24 1278 |   -8.41 2043 |  Sacred Heart
2154  Madison Ayers             =  -1.06      215  |   +0.10 1396 |   -1.16 2581 |  -16.79 2498 |  Southeast Mo. St.
2155  Sierra Carson             =  -1.06      139  |   -1.46 2703 |   +0.41 1105 |   -2.53 1632 |  Dartmouth
2156  Violet McNece             =  -1.06      226  |   -1.61 2781 |   +0.56  964 |  -12.15 2267 |  Lindenwood
2157  Addison Rhodes            =  -1.06      154  |   -0.53 1965 |   -0.53 2099 |   -2.96 1656 |  Fairfield
2158  Alena Cofield             =  -1.07      115  |   -0.70 2142 |   -0.36 1938 |   -9.37 2106 |  Rider
2159  Kamryn Corporan           =  -1.07      204  |   -0.26 1718 |   -0.80 2334 |   -9.21 2095 |  Jacksonville St.
2160  Aliya McIver              =  -1.07      215  |   -1.26 2569 |   +0.19 1334 |   -6.79 1950 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Aina Grane Torres         =  -1.07      144  |   -1.44 2690 |   +0.37 1139 |   -7.74 2002 |  Boston U.
2162  Hailey Smith              =  -1.08      121  |   -0.52 1955 |   -0.56 2117 |   -8.60 2054 |  IU Indy
2163  Callie Levin              =  -1.08      248  |   +0.71  877 |   -1.80 2844 |  -12.76 2298 |  UNI
2164  Jasmine Matthews          =  -1.09      163  |   -0.26 1720 |   -0.82 2349 |   -6.82 1951 |  Nicholls
2165  Cristina Osazuwa          =  -1.09      126  |   -0.71 2153 |   -0.37 1951 |   -0.32 1456 |  Kansas St.
2166  Kailee Beaudion-Foliaki   =  -1.09      184  |   +0.30 1190 |   -1.39 2707 |   -2.77 1644 |  Northeastern
2167  Trinity Vance             =  -1.10      270  |   +0.34 1166 |   -1.43 2728 |   -6.34 1913 |  Old Dominion
2168  Chloe Chard Peloquin      =  -1.10      142  |   -0.70 2144 |   -0.39 1969 |  -19.90 2639 |  UT Martin
2169  Jayda Queeley             =  -1.10       82  |   -0.39 1830 |   -0.71 2247 |   -2.13 1595 |  San Francisco
2170  Eva DeChent               =  -1.10      233  |   -0.97 2369 |   -0.12 1678 |   -1.49 1539 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Arynn Finley              =  -1.10      156  |   -1.70 2819 |   +0.60  912 |   -7.74 2000 |  Arizona
2172  Maddie Kiper              =  -1.10       78  |   -1.24 2558 |   +0.14 1385 |  -15.88 2457 |  Kent St.
2173  Rubi Gray                 =  -1.10      149  |   -0.81 2240 |   -0.29 1873 |   -0.44 1464 |  Fresno St.
2174  Tasha Chudy               =  -1.11      151  |   +0.12 1368 |   -1.23 2636 |  -11.25 2216 |  Lafayette
2175  Malohni Warren            =  -1.11       98  |   -0.74 2172 |   -0.38 1955 |  -19.86 2638 |  CSU Bakersfield
2176  Zhen Verburgt             =  -1.12      177  |   -1.21 2535 |   +0.09 1445 |  -14.20 2365 |  Ball St.
2177  N'na Konate               =  -1.12      107  |   -0.46 1911 |   -0.66 2198 |   -7.17 1968 |  George Washington
2178  Naiya Carney              =  -1.12      122  |   -1.46 2700 |   +0.34 1176 |  -18.22 2560 |  A&M-Corpus Christi
2179  Tyra Robinson             =  -1.12      117  |   -0.94 2343 |   -0.18 1748 |   -6.50 1924 |  SIUE
2180  Anyra Wilson              =  -1.13      258  |   -1.03 2403 |   -0.10 1640 |   -5.69 1870 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Clarke Jackson            =  -1.13      191  |   -1.10 2454 |   -0.03 1561 |  -10.81 2183 |  Cornell
2182  Milly Sharp               =  -1.13      100  |   +0.07 1424 |   -1.20 2617 |   -0.81 1496 |  Boise St.
2183  Amelia Hobson             =  -1.14      192  |   +0.56 1002 |   -1.69 2818 |   -8.10 2021 |  FGCU
2184  Ryiah Wilson              =  -1.14       95  |   -1.56 2747 |   +0.42 1093 |  -11.06 2204 |  Winthrop
2185  Nyaluak Dak               =  -1.14       97  |   -0.66 2101 |   -0.47 2039 |  -14.76 2394 |  Omaha
2186  Mia Gestosani             =  -1.14      252  |   -1.73 2824 |   +0.59  925 |   +0.51 1380 |  NJIT
2187  Zoe Richardson            =  -1.14       79  |   -1.08 2444 |   -0.06 1594 |  -14.10 2357 |  USC Upstate
2188  Cassidy Gladney           =  -1.14      159  |   -0.38 1820 |   -0.76 2307 |  -14.34 2374 |  Jackson St.
2189  Nikola Zdenkova           =  -1.14       91  |   -0.49 1931 |   -0.66 2196 |  -19.81 2633 |  Saint Peter's
2190  Mallory McQuietor         =  -1.14      167  |   -0.72 2157 |   -0.42 1992 |  -16.64 2492 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Mikayla Parks             =  -1.15      203  |   -0.40 1848 |   -0.75 2302 |   +2.57 1212 |  Kansas St.
2192  Lucy Hood                 =  -1.15      123  |   -0.20 1660 |   -0.96 2438 |   -4.93 1815 |  ETSU
2193  Naomi Wilson              =  -1.15       95  |   -2.01 2882 |   +0.86  686 |  -25.92 2820 |  Merrimack
2194  Amiyah Ferguson           =  -1.15      137  |   -1.27 2572 |   +0.12 1415 |   -3.46 1700 |  Bethune-Cookman
2195  Savannah Robinson-Holmes  =  -1.16      162  |   -1.45 2694 |   +0.29 1229 |   -4.40 1771 |  UNC Greensboro
2196  Dariasia Pitts            =  -1.16      145  |   -1.77 2832 |   +0.61  906 |  -14.10 2359 |  UNC Asheville
2197  Carlota Rey Martinez      =  -1.16       80  |   -1.21 2537 |   +0.05 1486 |  -10.33 2156 |  Bradley
2198  Millie Perry              =  -1.16      102  |   -0.35 1797 |   -0.81 2338 |  -10.70 2175 |  Rider
2199  Taylor Johnson            =  -1.16      102  |   -0.83 2254 |   -0.33 1917 |  -26.56 2829 |  Central Mich.
2200  Va'Nyah Otey              =  -1.16      170  |   -0.48 1921 |   -0.69 2222 |  -12.71 2296 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Dekyra Mitchell           =  -1.16       98  |   -0.31 1762 |   -0.85 2370 |  -24.91 2787 |  Alcorn
2202  Bojana Radnjic            =  -1.16      187  |   -1.61 2782 |   +0.45 1066 |   -3.47 1702 |  Idaho St.
2203  Shayla Cordis             =  -1.17      103  |   -0.49 1933 |   -0.68 2216 |  -19.57 2623 |  Northern Ariz.
2204  Khloe Miller              =  -1.17      110  |   -0.92 2322 |   -0.25 1821 |   -4.51 1782 |  Temple
2205  Jordanna Schrecker        =  -1.17      194  |   -1.93 2865 |   +0.75  779 |  -10.45 2161 |  Sacred Heart
2206  Graecyn Parahi            =  -1.18      172  |   -0.79 2226 |   -0.38 1962 |  -14.43 2381 |  UC Riverside
2207  Amaya Williams            =  -1.18      113  |   -0.51 1947 |   -0.67 2212 |   -5.65 1867 |  UT Arlington
2208  Anna Campanelli           =  -1.18      127  |   -1.30 2587 |   +0.12 1410 |  -12.10 2260 |  Kent St.
2209  Kendall Scott             =  -1.18      135  |   -0.54 1972 |   -0.64 2182 |  -15.72 2443 |  Delaware
2210  Lara Langermann           =  -1.18      250  |   -1.08 2440 |   -0.10 1647 |   -2.67 1641 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ema Karim                 =  -1.18      146  |   +0.10 1391 |   -1.29 2664 |   -6.68 1941 |  Hofstra
2212  Arionna Patterson         =  -1.19      119  |   -0.70 2143 |   -0.49 2049 |   -7.95 2013 |  Louisiana
2213  Carley Voce               =  -1.19       86  |   -1.22 2542 |   +0.03 1507 |  -15.54 2431 |  Lafayette
2214  Zoe Guice                 =  -1.19      240  |   -0.21 1677 |   -0.98 2458 |  -18.48 2576 |  Eastern Mich.
2215  April Edwards             =  -1.19      173  |   -0.48 1922 |   -0.71 2252 |   -7.71 1999 |  Howard
2216  Alex Brown                =  -1.19      100  |   -1.08 2441 |   -0.11 1663 |   -1.76 1561 |  Stony Brook
2217  Mya Jones                 =  -1.20      150  |   +0.20 1292 |   -1.40 2710 |   -3.76 1724 |  West Ga.
2218  Keshia Vitalicio          =  -1.20      113  |   -0.62 2060 |   -0.57 2128 |   -7.23 1973 |  Lehigh
2219  Dionne Madjo              =  -1.20      141  |   -0.87 2286 |   -0.33 1913 |   -1.38 1532 |  San Diego St.
2220  Laila Tull                =  -1.20      151  |   -0.84 2271 |   -0.37 1943 |  -14.51 2383 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Teresa Kiewiet            =  -1.21      142  |   -1.16 2503 |   -0.05 1581 |  -11.17 2209 |  Lafayette
2222  Zia-Daye Anderson         =  -1.21      186  |   +0.22 1278 |   -1.43 2724 |   +0.24 1407 |  Boise St.
2223  Samari Bankhead           =  -1.21      157  |   +0.29 1200 |   -1.50 2755 |   -7.20 1971 |  Seton Hall
2224  Zanai Barnett-Gay         =  -1.22      332  |   -0.34 1784 |   -0.88 2390 |   -5.97 1894 |  Navy
2225  Kailani Lindsey           =  -1.22      154  |   -0.82 2242 |   -0.40 1976 |   +0.72 1363 |  Eastern Ky.
2226  Dresha Moore              =  -1.22      170  |   -0.28 1732 |   -0.94 2430 |  -17.18 2513 |  CSU Bakersfield
2227  Hailey Jackson            =  -1.23      188  |   -0.51 1948 |   -0.72 2259 |   -2.08 1588 |  UAB
2228  Corniya Clay              =  -1.23      160  |   -0.72 2155 |   -0.51 2066 |   -7.60 1995 |  Canisius
2229  Maddie Rice               =  -1.23      160  |   -0.03 1525 |   -1.20 2613 |   -1.97 1576 |  UMass Lowell
2230  Destiny Robinson          =  -1.23      140  |   -0.36 1803 |   -0.87 2386 |   -6.27 1911 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Rania Curry               =  -1.23      123  |   -0.24 1698 |   -0.99 2469 |  -18.47 2574 |  N.C. A&T
2232  Asianae Nicholson         =  -1.24      159  |   -0.59 2023 |   -0.64 2184 |  -22.94 2728 |  Alabama A&M
2233  Laryn Scott               =  -1.24      202  |   -0.56 1999 |   -0.68 2217 |   -5.08 1829 |  Nicholls
2234  Kitali Youmans            =  -1.24      130  |   -1.16 2504 |   -0.08 1615 |  -16.94 2501 |  Chicago St.
2235  Kiera Neal                =  -1.24      103  |   -1.49 2716 |   +0.25 1269 |   -7.82 2005 |  Bethune-Cookman
2236  Molly Mescall             =  -1.24      117  |   -1.83 2845 |   +0.59  929 |   -9.39 2109 |  Canisius
2237  Ana Oliveira Dias         =  -1.25      138  |   +0.22 1276 |   -1.46 2743 |  -16.17 2474 |  Georgia St.
2238  Chloe Donnell             =  -1.25      148  |   -0.53 1964 |   -0.72 2262 |  -23.34 2738 |  Northwestern St.
2239  Leyla Minor               =  -1.25      194  |   -1.21 2534 |   -0.05 1582 |   -4.15 1754 |  UNC Greensboro
2240  Riley Milausnic           =  -1.25       80  |   -1.29 2583 |   +0.04 1501 |  -19.34 2613 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Atreonia Garner           =  -1.25       81  |   -1.03 2408 |   -0.22 1786 |  -19.30 2611 |  Little Rock
2242  Taryn Bond                =  -1.25      148  |   -1.22 2544 |   -0.03 1564 |  -12.40 2280 |  Hawaii
2243  Pearson McVay             =  -1.26       91  |   -1.33 2614 |   +0.08 1454 |  -19.26 2609 |  Little Rock
2244  Cire Worley               =  -1.26      210  |   -1.28 2577 |   +0.02 1517 |  -14.35 2375 |  Norfolk St.
2245  N'Kiyah Burge             =  -1.26      105  |   -0.85 2278 |   -0.40 1977 |  -16.91 2500 |  UIW
2246  Danielle Bennett          =  -1.26      115  |   -0.55 1990 |   -0.71 2241 |   -8.56 2052 |  Nicholls
2247  Carys Roy                 =  -1.26      178  |   -0.28 1734 |   -0.98 2454 |  -17.19 2514 |  Saint Peter's
2248  Diana Szakolczi           =  -1.26      188  |   -0.84 2274 |   -0.42 1987 |  -23.35 2739 |  Southeastern La.
2249  Terren Coffil             =  -1.26      230  |   +0.38 1140 |   -1.64 2803 |   -9.53 2121 |  South Alabama
2250  Saniah Tyler              =  -1.27      197  |   -1.15 2493 |   -0.12 1665 |  -13.74 2341 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Kaila Francis             =  -1.27      124  |   -1.38 2651 |   +0.11 1420 |  -11.34 2226 |  Colgate
2252  Selenay Tanik             =  -1.27      232  |   -0.15 1620 |   -1.12 2558 |  -14.90 2399 |  Charleston So.
2253  Justine Henry             =  -1.27      251  |   +0.40 1127 |   -1.67 2813 |   -8.86 2074 |  Marist
2254  Kennedy Younkin           =  -1.27      125  |   -1.13 2482 |   -0.15 1717 |  -24.24 2768 |  Northern Ky.
2255  Kristian Hieskill         =  -1.28      116  |   -0.19 1655 |   -1.09 2531 |  -17.81 2549 |  Tarleton St.
2256  Precious Omoshola         =  -1.28      115  |   -0.71 2149 |   -0.57 2125 |  -10.78 2179 |  Fordham
2257  Kyla Hayes                =  -1.28      136  |   +0.26 1231 |   -1.54 2773 |   -4.11 1751 |  St. Bonaventure
2258  Kam'Ren Rhodes            =  -1.28       83  |   +0.25 1240 |   -1.53 2772 |  -23.62 2744 |  Akron
2259  Katie Duncan              =  -1.28      165  |   -0.48 1923 |   -0.80 2335 |   -9.73 2131 |  New Mexico
2260  Helen Holley              =  -1.28      133  |   -0.47 1913 |   -0.82 2344 |  -17.30 2523 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Adriana Blazquez          =  -1.28      198  |   -1.07 2434 |   -0.22 1784 |   -6.11 1901 |  SIUE
2262  Teaira Kelley             =  -1.29      261  |   +0.07 1422 |   -1.36 2694 |  -12.06 2259 |  New Haven
2263  Ysabella Von Seipler      =  -1.29       93  |   -0.42 1866 |   -0.87 2382 |  -29.86 2886 |  Cal Poly
2264  Esther Kursite            =  -1.29      125  |   -0.52 1958 |   -0.77 2313 |   -8.82 2065 |  South Alabama
2265  Chania Price              =  -1.29      179  |   -0.25 1708 |   -1.04 2501 |   -0.69 1484 |  North Texas
2266  Laura Di Stefano          =  -1.30      114  |   -1.57 2763 |   +0.28 1238 |   +4.94 1038 |  Tulsa
2267  Kristina Rakotobe         =  -1.30      180  |   -1.11 2464 |   -0.19 1753 |   -4.66 1795 |  UNC Greensboro
2268  Ryan Oldaker              =  -1.30      175  |   -0.77 2198 |   -0.53 2089 |   -9.64 2127 |  Marist
2269  Rachel Griffin            =  -1.30       99  |   -1.40 2666 |   +0.10 1432 |  -22.15 2703 |  Alabama St.
2270  Giselle Eke               =  -1.30      102  |   +0.41 1120 |   -1.71 2823 |  -18.83 2593 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Ne'vaeh Buntley           =  -1.30      169  |   +0.10 1405 |   -1.40 2708 |  -14.05 2354 |  Jackson St.
2272  Rosalie Mercille          =  -1.30      254  |   +0.14 1348 |   -1.44 2729 |   -8.78 2064 |  Loyola Chicago
2273  Haley Poser               =  -1.31      229  |   -0.89 2305 |   -0.42 1990 |   -8.36 2036 |  Lafayette
2274  Olivia Tredrea            =  -1.31       86  |   -0.46 1906 |   -0.85 2373 |  -15.27 2415 |  North Ala.
2275  Tiarna Chambers-Desmond   =  -1.31      130  |   -0.86 2281 |   -0.45 2024 |   -6.85 1953 |  UNC Greensboro
2276  Riley Smith               =  -1.31       95  |   -1.65 2800 |   +0.34 1174 |  -27.25 2840 |  Central Mich.
2277  Maddison Krug             =  -1.31      111  |   -1.32 2608 |   +0.01 1523 |  -10.45 2162 |  Lafayette
2278  Devyn Quigley             =  -1.31      266  |   +0.51 1044 |   -1.82 2851 |  -15.37 2423 |  Penn St.
2279  Lisa Thompson             =  -1.32      173  |   -0.59 2018 |   -0.73 2274 |  -20.94 2675 |  Utah St.
2280  Elana Weisman             =  -1.32      243  |   -0.22 1684 |   -1.10 2535 |   -3.30 1682 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Addison Klosterbuer       =  -1.32      141  |   -0.62 2054 |   -0.70 2232 |  -11.84 2251 |  North Dakota
2282  Sophia Georgiades         =  -1.32      186  |   -0.78 2213 |   -0.54 2102 |   -6.51 1926 |  Boston U.
2283  Denika Lightbourne        =  -1.32      203  |   -0.55 1989 |   -0.77 2314 |   -9.53 2120 |  FGCU
2284  Allyson Ferguson          =  -1.32      115  |   -1.86 2853 |   +0.53  988 |   -8.25 2029 |  Arkansas St.
2285  Leah Crosby               =  -1.32      268  |   -0.61 2045 |   -0.71 2250 |  -16.74 2496 |  FDU
2286  Ana Zesati                =  -1.32      155  |   -0.55 1992 |   -0.77 2311 |   -9.14 2089 |  Manhattan
2287  Naomi Benson              =  -1.32       81  |   -1.11 2466 |   -0.21 1782 |   -4.27 1761 |  Cincinnati
2288  Riley Stack               =  -1.33      261  |   +0.92  739 |   -2.25 2946 |   -8.42 2044 |  Old Dominion
2289  Ellie Taylor              =  -1.33       90  |   -0.65 2089 |   -0.68 2219 |  -18.79 2591 |  Utah Tech
2290  Rita Nazario              =  -1.34      145  |   -0.41 1854 |   -0.93 2419 |  -16.18 2475 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Matilde Motta             =  -1.34      154  |   -1.64 2792 |   +0.30 1221 |  -18.94 2599 |  McNeese
2292  Lilly Thomas              =  -1.34      199  |   +0.45 1084 |   -1.79 2842 |  -10.95 2197 |  Quinnipiac
2293  Katarina Knezevic         =  -1.34       93  |   -0.76 2190 |   -0.58 2137 |   +0.57 1372 |  VCU
2294  Anna Lassan               =  -1.34      103  |   -0.83 2255 |   -0.51 2067 |  -14.65 2390 |  Detroit Mercy
2295  Yolanda Floyd             =  -1.34      174  |   -0.67 2108 |   -0.67 2209 |  -16.67 2494 |  Presbyterian
2296  Ashantay Noble            =  -1.34      148  |   -1.53 2733 |   +0.18 1343 |  -15.25 2414 |  Queens (NC)
2297  Alyssa Bartlett           =  -1.35      138  |   -1.40 2668 |   +0.05 1482 |   -5.95 1892 |  South Dakota
2298  Ava Lamonica              =  -1.35      311  |   -0.83 2266 |   -0.52 2074 |   -6.67 1937 |  Buffalo
2299  Mya Cotto                 =  -1.35      219  |   -1.19 2520 |   -0.16 1725 |  -13.30 2328 |  Little Rock
2300  KP Parr                   =  -1.35       99  |   -0.60 2035 |   -0.75 2301 |  -31.41 2917 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Laura Frances Willis      =  -1.35      140  |   -1.36 2637 |   +0.01 1528 |  -16.35 2480 |  A&M-Corpus Christi
2302  Hannah Richardson         =  -1.36       98  |   -0.49 1928 |   -0.87 2384 |  -19.95 2642 |  Lipscomb
2303  Carley Hamilton           =  -1.36      128  |   -0.04 1530 |   -1.33 2678 |  -21.00 2676 |  McNeese
2304  Evelini Smith             =  -1.37      126  |   +0.59  981 |   -1.95 2887 |   -4.78 1803 |  Oregon St.
2305  Grace O'Gara              =  -1.37      273  |   +0.13 1357 |   -1.50 2752 |   -1.51 1541 |  West Ga.
2306  Ashley Chea               =  -1.37      265  |   -0.10 1583 |   -1.27 2654 |   -2.39 1622 |  Princeton
2307  Enjulina Gonzalez         =  -1.37      238  |   +0.70  885 |   -2.08 2910 |  -15.46 2427 |  Penn St.
2308  Sanyiah Littlejohn        =  -1.37      127  |   +0.12 1365 |   -1.50 2753 |  -12.55 2285 |  Delaware
2309  Finley Kennedy            =  -1.37      242  |   -0.34 1789 |   -1.03 2492 |  -14.41 2379 |  West Florida
2310  Nevaeh Wingate            =  -1.38      142  |   -2.05 2891 |   +0.67  849 |  -10.90 2192 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Madeline Gibbs            =  -1.39       96  |   +0.55 1007 |   -1.94 2879 |   -8.34 2035 |  Eastern Wash.
2312  Ni'Rah Clark              =  -1.39       85  |   -0.60 2030 |   -0.79 2328 |  -24.25 2769 |  Eastern Mich.
2313  Jameela James             =  -1.39      111  |   -0.78 2204 |   -0.61 2156 |   -7.99 2015 |  Saint Louis
2314  Anica Skrivan             =  -1.39       91  |   -0.66 2094 |   -0.73 2276 |  -29.17 2871 |  Charleston So.
2315  Reese Downey              =  -1.39      300  |   -1.51 2727 |   +0.12 1403 |  -15.80 2449 |  FDU
2316  Reagan Jackson            =  -1.39      127  |   -1.19 2527 |   -0.20 1757 |   -4.78 1802 |  Cincinnati
2317  Gloria Tony               =  -1.40      196  |   -1.29 2582 |   -0.11 1652 |   -5.37 1843 |  UNC Greensboro
2318  Janae Tyler               =  -1.40       79  |   -1.18 2512 |   -0.22 1790 |  -15.81 2452 |  Kent St.
2319  Mydrea Moore              =  -1.40      153  |   -1.03 2405 |   -0.37 1945 |  -18.58 2580 |  CSU Bakersfield
2320  Samiya Jones              =  -1.40      132  |   -0.33 1775 |   -1.07 2524 |  -12.11 2261 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  London Harris             =  -1.40      130  |   -0.74 2178 |   -0.66 2202 |  -12.37 2279 |  North Dakota
2322  Ava Miller                =  -1.40       87  |   -2.07 2894 |   +0.66  857 |   -8.13 2022 |  South Dakota
2323  Shaine Parker             =  -1.40      114  |   -1.12 2470 |   -0.29 1866 |  -27.45 2844 |  Southeastern La.
2324  Ugne Sirtautaite          =  -1.40      197  |   -1.39 2663 |   -0.01 1539 |   -8.67 2058 |  Fordham
2325  Voldie Basana             =  -1.40      101  |   -1.51 2724 |   +0.10 1431 |   -8.93 2078 |  Providence
2326  Ava Thomas                =  -1.40      174  |   +0.02 1474 |   -1.42 2721 |  -10.82 2185 |  Quinnipiac
2327  Zoie Lofton               =  -1.41       78  |   -1.35 2627 |   -0.05 1588 |  -27.66 2846 |  Stetson
2328  Olivia Young              =  -1.41      281  |   -1.18 2516 |   -0.22 1792 |   -6.40 1918 |  Brown
2329  Rachael Chilicki          =  -1.41      120  |   -0.45 1899 |   -0.96 2443 |  -23.68 2746 |  Mount St. Mary's
2330  Mya Hamilton              =  -1.41      139  |   -1.05 2415 |   -0.36 1939 |   -6.48 1922 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Liana Salamone            =  -1.41      257  |   -0.94 2344 |   -0.47 2037 |  -10.43 2160 |  Central Conn. St.
2332  Arlisha Boston            =  -1.41       95  |   -1.01 2387 |   -0.40 1979 |  -15.62 2436 |  Hampton
2333  Kayla Lee                 =  -1.42       89  |   -1.05 2417 |   -0.37 1946 |  -13.38 2331 |  Bethune-Cookman
2334  Olivia Grgicevich Lassey  =  -1.42      221  |   -0.99 2380 |   -0.43 2000 |   -8.15 2023 |  Manhattan
2335  Venla Ulander             =  -1.43      152  |   -1.53 2735 |   +0.10 1429 |  -14.76 2395 |  North Ala.
2336  Emily Monson              =  -1.43      193  |   -0.57 2005 |   -0.86 2376 |  -10.57 2168 |  Jacksonville St.
2337  Alli Harness              =  -1.43      104  |   -1.16 2498 |   -0.27 1844 |  -11.18 2211 |  Western Mich.
2338  Braelynn Barnett          =  -1.43       77  |   -0.92 2325 |   -0.51 2064 |   -9.22 2096 |  San Diego
2339  Faith McCallop            =  -1.43      108  |   -0.83 2261 |   -0.60 2152 |  -14.05 2355 |  Central Ark.
2340  Alahnna Simpson           =  -1.43      139  |   -0.02 1505 |   -1.42 2719 |  -21.25 2679 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Hillary Offing            =  -1.44      129  |   -0.45 1904 |   -0.98 2459 |  -13.21 2320 |  Valparaiso
2342  Paris Bass                =  -1.44      111  |   -1.65 2797 |   +0.21 1318 |  -20.03 2648 |  Chicago St.
2343  Emilie Sorensen           =  -1.44      241  |   -0.92 2323 |   -0.52 2084 |   -5.38 1846 |  NIU
2344  Mariah Knight             =  -1.44      103  |   -0.87 2288 |   -0.57 2127 |  -23.74 2750 |  Georgia St.
2345  Riley Stoker              =  -1.44       81  |   -0.04 1535 |   -1.40 2709 |   -7.87 2010 |  App State
2346  Karsyn Norman             =  -1.44      262  |   -0.30 1745 |   -1.15 2579 |  -14.36 2377 |  Ball St.
2347  Maya Layton               =  -1.44      162  |   -1.48 2709 |   +0.03 1505 |  -24.79 2785 |  Northern Ky.
2348  Unique Horton             =  -1.45      168  |   -0.87 2285 |   -0.58 2135 |   -8.86 2073 |  Ga. Southern
2349  Shaila Forman             =  -1.45      220  |   -0.54 1977 |   -0.91 2406 |  -16.12 2471 |  Lamar University
2350  Breayah Jefferson         =  -1.45      118  |   -0.40 1849 |   -1.05 2510 |  -24.06 2760 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Brenae Jones-Grant        =  -1.45      138  |   -1.61 2780 |   +0.16 1369 |  -13.92 2348 |  Queens (NC)
2352  Mya Alston                =  -1.46       98  |   -0.39 1836 |   -1.07 2526 |  -13.84 2345 |  Quinnipiac
2353  Juliana Aragon            =  -1.46      193  |   +0.88  762 |   -2.34 2960 |   -9.91 2137 |  Cal St. Fullerton
2354  Maleyni Tolliver          =  -1.46      147  |   -0.44 1887 |   -1.02 2485 |  -18.32 2566 |  San Jose St.
2355  Kamrah Banks              =  -1.47      102  |   -1.81 2839 |   +0.34 1175 |  -20.68 2666 |  Penn St.
2356  Diamond Hunter            =  -1.47      100  |   -1.28 2576 |   -0.19 1756 |  -36.45 2965 |  Southern U.
2357  Jordan Meulemans          =  -1.47      237  |   +0.47 1075 |   -1.95 2883 |   -3.71 1720 |  Marquette
2358  Jolie Bonderer            =  -1.47      173  |   -2.24 2929 |   +0.77  763 |  -20.89 2674 |  Southeast Mo. St.
2359  Danijela Kujovic          =  -1.49      131  |   -0.34 1781 |   -1.16 2582 |  -22.64 2721 |  Long Beach St.
2360  Kensley Feltner           =  -1.50      307  |   -0.16 1625 |   -1.34 2683 |  -14.24 2368 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Mylee Guinn               =  -1.50      129  |   -1.65 2802 |   +0.16 1371 |   +6.07  968 |  Rice
2362  Kendall Lacoste           =  -1.50      116  |   -0.95 2351 |   -0.55 2113 |  -17.91 2551 |  West Florida
2363  Evelyn Freeman            =  -1.50      175  |   -0.24 1703 |   -1.26 2649 |  -10.78 2178 |  Tennessee Tech
2364  Kamryn Wilson             =  -1.51      215  |   -0.85 2277 |   -0.66 2199 |  -15.64 2438 |  Lamar University
2365  Reneyia Pickering         =  -1.51      203  |   -0.07 1561 |   -1.44 2731 |   -8.82 2066 |  Lafayette
2366  Brenna Rucker             =  -1.51      230  |   -1.34 2622 |   -0.17 1730 |  -14.17 2363 |  Lindenwood
2367  Amaya Robinson            =  -1.52      110  |   +0.58  988 |   -2.10 2921 |   -7.97 2014 |  Duquesne
2368  Peyton Hill               =  -1.52      246  |   -0.14 1614 |   -1.38 2703 |  -19.91 2641 |  Eastern Mich.
2369  Kendall Sneed             =  -1.52      180  |   -0.80 2228 |   -0.73 2269 |  -11.81 2247 |  East Carolina
2370  Milee Smith               =  -1.52      132  |   -1.32 2605 |   -0.20 1765 |   -4.04 1746 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Morane Dossou             =  -1.53      175  |   -0.20 1661 |   -1.33 2679 |   -6.60 1932 |  UT Arlington
2372  Jessica Borders           =  -1.53       94  |   -0.66 2098 |   -0.86 2378 |  -21.41 2684 |  UTRGV
2373  Kaylyn Lelie              =  -1.53       78  |   -1.15 2495 |   -0.37 1950 |  -31.61 2921 |  Bellarmine
2374  Arly Zapata               =  -1.53      114  |   -0.94 2342 |   -0.59 2141 |  -24.40 2774 |  Coppin St.
2375  Lana Korićanac            =  -1.53       90  |   -0.82 2247 |   -0.71 2245 |  -18.84 2595 |  Eastern Ill.
2376  Mani Piljevic             =  -1.53      176  |   -1.46 2699 |   -0.08 1614 |  -10.08 2148 |  Fla. Atlantic
2377  Ella Averill              =  -1.53      131  |   -1.39 2658 |   -0.14 1709 |  -11.43 2228 |  Fordham
2378  Lucy Aherne               =  -1.53      132  |   -0.79 2225 |   -0.74 2284 |  -14.41 2380 |  Saint Mary's (CA)
2379  Nadia Bernard             =  -1.54      100  |   -0.60 2031 |   -0.94 2425 |  -19.98 2645 |  CSUN
2380  Presly Samz               =  -1.54      123  |   -1.21 2536 |   -0.33 1910 |  -18.33 2567 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Senoj Jones               =  -1.54      226  |   -1.51 2725 |   -0.03 1560 |  -13.05 2317 |  Little Rock
2382  Kailey Starks             =  -1.54      200  |   -0.44 1878 |   -1.10 2542 |   -7.74 2001 |  Western Mich.
2383  Kyra Taylor               =  -1.54       79  |   -1.29 2585 |   -0.24 1814 |  -13.01 2315 |  Winthrop
2384  Nykira Arrington          =  -1.55       88  |   -1.40 2670 |   -0.14 1710 |  -18.13 2556 |  Queens (NC)
2385  Carla Baguda              =  -1.55      103  |   -1.24 2555 |   -0.30 1885 |  -21.41 2685 |  Samford
2386  Madison Watts             =  -1.55      161  |   -1.13 2484 |   -0.41 1984 |  -21.26 2680 |  Northern Ariz.
2387  Arissa Jenkins            =  -1.55       82  |   -0.48 1924 |   -1.07 2525 |  -18.51 2578 |  Kennesaw St.
2388  Bria Watkins              =  -1.55      215  |   -1.08 2447 |   -0.47 2031 |   -4.84 1809 |  Drexel
2389  Sophie Chard Peloquin     =  -1.55       81  |   +0.10 1397 |   -1.65 2807 |  -25.49 2801 |  UT Martin
2390  Kayla Stidham             =  -1.55      119  |   -0.87 2287 |   -0.69 2221 |   -5.65 1866 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Tess Wiczek               =  -1.56      165  |   +0.13 1360 |   -1.69 2816 |  -15.06 2409 |  Lipscomb
2392  Savannah Stoker           =  -1.56      180  |   +0.53 1025 |   -2.09 2915 |  -15.32 2418 |  Utah Tech
2393  Jesstynie Scott           =  -1.56      178  |   -0.92 2330 |   -0.64 2176 |   -9.30 2103 |  Longwood
2394  Anistan Leu               =  -1.57      115  |   -0.61 2048 |   -0.95 2436 |  -15.88 2459 |  Omaha
2395  Emmanuelle Kaldjob        =  -1.57      125  |   -0.91 2319 |   -0.66 2201 |  -21.69 2691 |  Chicago St.
2396  Shanaii Gamble            =  -1.57      179  |   -1.26 2565 |   -0.32 1895 |  -23.55 2742 |  Coppin St.
2397  Natiah Nelson             =  -1.57      200  |   -1.31 2594 |   -0.27 1838 |   -6.51 1925 |  Toledo
2398  Meioshe Mason             =  -1.58      141  |   -0.39 1833 |   -1.19 2608 |  -19.44 2617 |  Eastern Ill.
2399  Makennah Alexis           =  -1.58       77  |   -0.89 2307 |   -0.68 2220 |  -25.01 2788 |  Georgia St.
2400  Mia Galbraith             =  -1.58      120  |   -0.74 2183 |   -0.84 2363 |  -15.72 2442 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Madison Williams          =  -1.58      123  |   -0.13 1608 |   -1.45 2734 |  -17.09 2508 |  UIW
2402  Ashari Cassell            =  -1.58      126  |   -0.07 1559 |   -1.52 2764 |  -14.34 2372 |  Cal St. Fullerton
2403  Lauren Wright             =  -1.59      129  |   -1.07 2437 |   -0.51 2069 |  -14.15 2362 |  American
2404  Ana Conde                 =  -1.59      104  |   -0.02 1514 |   -1.57 2783 |  -23.07 2732 |  Denver
2405  Angie Smith               =  -1.59      181  |   -0.87 2292 |   -0.72 2255 |  -14.67 2391 |  Oakland
2406  Desi Taylor               =  -1.60      158  |   -1.46 2701 |   -0.14 1695 |  -24.07 2761 |  UMES
2407  Shaneka Campbell          =  -1.60       85  |   -0.11 1593 |   -1.49 2749 |   -7.03 1961 |  Richmond
2408  Jana Nogues               =  -1.60      245  |   -0.89 2302 |   -0.71 2246 |  -11.85 2253 |  Valparaiso
2409  Gwendlyn McGrew           =  -1.60      200  |   -0.26 1714 |   -1.34 2685 |  -13.75 2342 |  UIW
2410  Olivia Johnson            =  -1.60      103  |   -1.40 2667 |   -0.20 1766 |  -19.48 2620 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  NyAsia McKelvey           =  -1.60      182  |   -2.05 2890 |   +0.44 1072 |  -12.77 2300 |  Central Conn. St.
2412  Breaunna Ward             =  -1.61      122  |   -1.88 2859 |   +0.27 1244 |  -11.33 2223 |  FIU
2413  Acacia Hayes              =  -1.61      201  |   -1.09 2451 |   -0.52 2086 |  -21.65 2690 |  Utah St.
2414  Maliyah Lofton            =  -1.62      140  |   -1.69 2813 |   +0.07 1465 |   -5.38 1845 |  Mercer
2415  Kylah Silver              =  -1.62      178  |   -1.29 2584 |   -0.33 1908 |   -5.48 1853 |  Providence
2416  Meg Lucas                 =  -1.63      312  |   -0.58 2016 |   -1.04 2502 |   -6.91 1954 |  Buffalo
2417  Sarah Baker               =  -1.63      133  |   -1.41 2678 |   -0.21 1778 |   -5.70 1872 |  Youngstown St.
2418  Hayley Johnson            =  -1.63       78  |   -1.60 2773 |   -0.03 1563 |  -19.14 2606 |  Wyoming
2419  Jovana Spasovski          =  -1.64      118  |   -1.57 2762 |   -0.06 1602 |  -19.62 2628 |  Tarleton St.
2420  Karson Martin             =  -1.64      314  |   -0.44 1885 |   -1.20 2612 |   -8.84 2072 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Delora Pricop             =  -1.64       81  |   -0.64 2078 |   -1.00 2473 |  -32.10 2926 |  Northwestern St.
2422  Stephanie Utomi           =  -1.64      223  |   -1.23 2552 |   -0.41 1981 |   -9.18 2090 |  Detroit Mercy
2423  Brooklin Dailey           =  -1.64      214  |   -1.36 2635 |   -0.28 1857 |   -8.90 2077 |  Drake
2424  Eva Love                  =  -1.64      123  |   -1.16 2506 |   -0.48 2043 |   -7.30 1979 |  Air Force
2425  Gentry Baldwin            =  -1.65      280  |   -0.15 1621 |   -1.50 2754 |  -19.75 2631 |  Oral Roberts
2426  Chelsea Dike              =  -1.66       83  |   -0.98 2374 |   -0.67 2213 |  -18.41 2570 |  East Carolina
2427  Ongolea Afu               =  -1.66      131  |   -0.18 1648 |   -1.48 2746 |   -5.48 1852 |  West Ga.
2428  Caroline Thiel            =  -1.67       83  |   -0.72 2163 |   -0.94 2429 |  -15.06 2408 |  Charlotte
2429  Mireia Mustaros           =  -1.67      217  |   -0.54 1974 |   -1.13 2566 |  -18.69 2585 |  Evansville
2430  Kaylani Polk              =  -1.67      195  |   -0.92 2327 |   -0.75 2295 |  -16.02 2467 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ryan Davis                =  -1.67      138  |   -1.03 2407 |   -0.64 2175 |  -16.34 2479 |  Queens (NC)
2432  Audrey Chen               =  -1.67      173  |   -0.82 2249 |   -0.85 2369 |  -11.93 2257 |  Cornell
2433  Maci Rhoades              =  -1.67      172  |   -0.87 2291 |   -0.80 2333 |  -15.36 2421 |  Valparaiso
2434  Shiloh Kalenga            =  -1.67      156  |   -0.55 1983 |   -1.13 2565 |  -14.61 2388 |  Kansas City
2435  Dru Carlton               =  -1.67      151  |   -0.02 1513 |   -1.65 2806 |  -28.60 2862 |  Morgan St.
2436  Raven Sims                =  -1.68      199  |   +0.77  829 |   -2.45 2970 |  -17.25 2519 |  UT Martin
2437  Hannah Smith              =  -1.68      201  |   -0.54 1981 |   -1.13 2568 |  -16.28 2478 |  Troy
2438  Elise Jaeger              =  -1.68      214  |   -0.58 2014 |   -1.10 2533 |  -15.93 2463 |  UNI
2439  Amerie Flowers            =  -1.68      140  |   -0.50 1938 |   -1.18 2598 |   -4.55 1789 |  Indiana St.
2440  Cristina Jones            =  -1.68      288  |   -0.32 1770 |   -1.36 2691 |   -3.35 1686 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Emma Heaney               =  -1.68      124  |   -1.36 2630 |   -0.32 1902 |  -10.89 2191 |  Lafayette
2442  Jenna Hopp                =  -1.68      105  |   -1.15 2492 |   -0.53 2098 |   -8.15 2024 |  South Dakota
2443  Anna Hamilton             =  -1.68      163  |   -0.53 1961 |   -1.16 2583 |  -24.26 2770 |  Northern Ky.
2444  Kiara Williams            =  -1.69      146  |   -0.79 2224 |   -0.89 2397 |  -13.72 2340 |  La Salle
2445  Aina Perez Mesquida       =  -1.69      151  |   -1.34 2619 |   -0.35 1929 |   -9.74 2132 |  Rider
2446  Amarah Streiff            =  -1.69      165  |   -1.00 2385 |   -0.69 2223 |   -8.67 2059 |  Colgate
2447  Maya Anderson             =  -1.70      195  |   -0.98 2370 |   -0.72 2266 |  -11.81 2248 |  Detroit Mercy
2448  Camille Nesmith           =  -1.70      117  |   -1.42 2681 |   -0.29 1867 |   +0.00 1434 |  SMU
2449  Chrishawn Coleman         =  -1.71      190  |   -0.52 1959 |   -1.18 2601 |  -13.58 2336 |  Kansas City
2450  Hannah Wallace            =  -1.71      102  |   -0.97 2366 |   -0.74 2280 |  -12.52 2283 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Megan Campbell            =  -1.71      102  |   +0.10 1404 |   -1.81 2847 |  -17.20 2516 |  Wright St.
2452  Skylar White              =  -1.71       81  |   -1.23 2551 |   -0.47 2040 |  -31.80 2922 |  Alabama A&M
2453  Savannah Rowland          =  -1.71      114  |   -1.51 2721 |   -0.20 1763 |  -29.54 2877 |  Bellarmine
2454  Aaliyah Grant             =  -1.71      206  |   -1.63 2789 |   -0.08 1625 |  -22.17 2704 |  N.C. Central
2455  Parris Parham             =  -1.71      237  |   -1.28 2581 |   -0.43 1995 |   -2.65 1640 |  West Ga.
2456  Peyton Olufson            =  -1.71      102  |   -0.26 1719 |   -1.45 2733 |   -8.56 2053 |  Saint Louis
2457  Kamryn Grant              =  -1.71      170  |   -0.89 2306 |   -0.82 2346 |  -18.26 2562 |  Florida A&M
2458  Lily Espelet              =  -1.72      184  |   -0.49 1929 |   -1.23 2634 |  -19.59 2624 |  UT Martin
2459  Kailani Merrell           =  -1.72       88  |   -1.27 2571 |   -0.45 2020 |  -11.22 2214 |  George Mason
2460  Evelyn Tounkara           =  -1.72      242  |   -1.11 2469 |   -0.61 2154 |  -10.90 2195 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Maya Zilbershlag          =  -1.72      111  |   -0.78 2207 |   -0.94 2431 |   -3.85 1732 |  Purdue
2462  Kendal Moxey              =  -1.72      194  |   -0.38 1827 |   -1.34 2686 |  -17.79 2548 |  Le Moyne
2463  Asiah Baxter              =  -1.73      133  |   -0.63 2065 |   -1.10 2541 |  -11.40 2227 |  Ohio
2464  Sara Menendez             =  -1.73       95  |   -0.52 1956 |   -1.21 2623 |  -20.02 2647 |  Gardner-Webb
2465  Rachel Kaus               =  -1.74      191  |   -0.55 1993 |   -1.18 2603 |  -12.53 2284 |  Cornell
2466  Simone Lewis              =  -1.74       94  |   -1.00 2384 |   -0.74 2281 |  -16.38 2481 |  Holy Cross
2467  Ciona Wells               =  -1.74      159  |   -1.37 2646 |   -0.37 1947 |  -12.90 2306 |  North Dakota
2468  Payton Dunbar             =  -1.75      167  |   -0.40 1847 |   -1.35 2689 |   -7.07 1965 |  Providence
2469  Jayden Sonnenberg         =  -1.75       80  |   -0.78 2205 |   -0.97 2446 |  -20.56 2664 |  North Dakota
2470  Maddie Vejsicky           =  -1.75      162  |   -0.96 2358 |   -0.79 2324 |  -15.63 2437 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Laia Izquierdo Altimira   =  -1.75      158  |   -2.00 2880 |   +0.25 1265 |   -9.76 2134 |  Manhattan
2472  Dylan Swindle             =  -1.75      199  |   +0.25 1246 |   -2.00 2897 |  -11.08 2205 |  Cal St. Fullerton
2473  Ane Valle                 =  -1.75      228  |   -1.31 2600 |   -0.44 2012 |  -15.82 2454 |  FDU
2474  Lilly Amor                =  -1.75      178  |   +0.76  844 |   -2.52 2978 |   -5.17 1831 |  San Diego
2475  Lilah Turnbull            =  -1.76      159  |   -2.03 2887 |   +0.27 1248 |  -28.73 2865 |  Central Mich.
2476  Madison Bush-Lewis        =  -1.77      182  |   -2.20 2922 |   +0.43 1088 |   -7.86 2009 |  Winthrop
2477  Aaliyah Broadus           =  -1.77      138  |   -1.16 2496 |   -0.62 2159 |   -9.13 2088 |  Wichita St.
2478  Lydia Cajuste             =  -1.78       88  |   -0.66 2093 |   -1.12 2554 |  -15.92 2460 |  SFA
2479  Shaena Brew               =  -1.78      258  |   -0.32 1771 |   -1.45 2736 |  -16.52 2487 |  Akron
2480  Fleur Gamal               =  -1.79      143  |   -1.51 2720 |   -0.28 1855 |  -11.08 2206 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Delaney Arredondo         =  -1.79       95  |   -1.53 2736 |   -0.25 1819 |  -16.55 2488 |  Nevada
2482  Dezuray McGill            =  -1.79      123  |   -1.35 2628 |   -0.44 2006 |  -10.88 2189 |  North Florida
2483  Janavia Gage              =  -1.79      104  |   -1.79 2833 |   -0.00 1535 |  -13.53 2335 |  Charlotte
2484  Kennedy Horton            =  -1.80      123  |   -0.38 1819 |   -1.42 2720 |  -23.70 2749 |  UT Martin
2485  Page Greenburg            =  -1.80      138  |   -0.68 2115 |   -1.12 2559 |   -7.41 1985 |  Robert Morris
2486  Maya Summerville          =  -1.80      120  |   -1.73 2823 |   -0.08 1620 |  -10.15 2150 |  Northeastern
2487  Monet Witherspoon         =  -1.80       86  |   -1.06 2424 |   -0.75 2294 |  -14.70 2392 |  Brown
2488  Iva Medugorac             =  -1.81      251  |   -1.41 2677 |   -0.39 1970 |  -16.65 2493 |  Charleston So.
2489  Rebecca Moors             =  -1.81      231  |   -0.33 1780 |   -1.47 2744 |  -11.26 2217 |  Hawaii
2490  Brooke Paquette           =  -1.81      222  |   -0.83 2262 |   -0.98 2456 |  -18.69 2586 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Sophie Buzzard            =  -1.81      194  |   -0.58 2012 |   -1.23 2633 |   -4.49 1780 |  Seattle U
2492  Oliwia Pelka              =  -1.81      179  |   -0.19 1656 |   -1.62 2800 |  -22.05 2699 |  Eastern Mich.
2493  Anna Rodgers              =  -1.81      155  |   -1.38 2648 |   -0.44 2008 |  -25.78 2816 |  Bellarmine
2494  Emily VanTimmeren         =  -1.82      136  |   -1.04 2410 |   -0.77 2320 |  -12.02 2258 |  Western Mich.
2495  Kailey Kalet              =  -1.82      157  |   -0.70 2140 |   -1.12 2555 |   -5.56 1858 |  Loyola Maryland
2496  Sydney Pettis             =  -1.82       96  |   -1.36 2639 |   -0.46 2027 |  -38.59 2976 |  Texas Southern
2497  Anise Geiger              =  -1.82      132  |   +0.27 1217 |   -2.10 2920 |  -30.49 2898 |  Delaware St.
2498  Ava Sollenne              =  -1.83       84  |   -1.11 2463 |   -0.72 2265 |  -17.10 2509 |  Quinnipiac
2499  Gemma Wichmann            =  -1.83      183  |   -1.44 2687 |   -0.40 1974 |  -12.56 2286 |  Loyola Chicago
2500  Rhianna Battles           =  -1.84      110  |   -1.30 2586 |   -0.54 2103 |  -20.84 2671 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Diamond Fields            =  -1.84       84  |   -0.81 2234 |   -1.03 2495 |  -11.48 2233 |  St. Bonaventure
2502  Aaliyah Gayles            =  -1.85      228  |   -0.40 1852 |   -1.44 2732 |  -22.91 2727 |  Utah St.
2503  Raegan Starks             =  -1.85      181  |   -0.17 1640 |   -1.68 2814 |  -13.25 2324 |  Tennessee St.
2504  Keiryn McGuff             =  -1.85       82  |   -0.67 2105 |   -1.18 2600 |   -7.13 1966 |  San Francisco
2505  Kylani Rookstool          =  -1.85      265  |   -0.25 1710 |   -1.60 2792 |  -21.39 2683 |  Utah St.
2506  Alexis Davis              =  -1.85      148  |   -2.14 2909 |   +0.29 1233 |  -17.58 2540 |  Norfolk St.
2507  Emmanuelle Broude         =  -1.85      126  |   -1.19 2519 |   -0.67 2204 |  -17.31 2525 |  Wofford
2508  Lina Fimbo                =  -1.85      182  |   -0.68 2123 |   -1.17 2591 |  -20.35 2657 |  UTRGV
2509  Molly Driscoll            =  -1.86      196  |   -0.79 2221 |   -1.07 2521 |  -13.78 2343 |  American
2510  Grecia Ferrer Leal        =  -1.86      232  |   -2.43 2961 |   +0.57  951 |   -7.54 1991 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Madison Butcher           =  -1.86       95  |   -1.05 2419 |   -0.81 2340 |  -29.56 2880 |  Cal Poly
2512  Yasmeen Brightwell        =  -1.86      105  |   -1.12 2472 |   -0.74 2292 |  -24.71 2783 |  Presbyterian
2513  Ashley Buragas            =  -1.86      192  |   -0.83 2259 |   -1.04 2497 |  -17.50 2536 |  Le Moyne
2514  Kamora Morgan             =  -1.86      205  |   -0.61 2043 |   -1.26 2646 |  -18.30 2564 |  Morehead St.
2515  Mason Borcherding         =  -1.87       87  |   -0.68 2122 |   -1.19 2605 |   -9.28 2099 |  Boise St.
2516  Maddie Moody              =  -1.87      148  |   -0.21 1673 |   -1.66 2812 |  -10.79 2181 |  Marshall
2517  Riley Rismiller           =  -1.88      159  |   -0.96 2357 |   -0.92 2413 |  -13.24 2322 |  Kent St.
2518  Liv Blomkvist             =  -1.88      169  |   -0.95 2356 |   -0.93 2415 |  -15.86 2455 |  Wyoming
2519  Abby Eller                =  -1.88      100  |   -1.50 2719 |   -0.38 1960 |  -17.25 2518 |  Wofford
2520  Kate McGinnis             =  -1.88      155  |   +0.09 1410 |   -1.97 2890 |  -14.17 2364 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  NiYonna Asbelle           =  -1.88      227  |   -1.54 2741 |   -0.34 1923 |  -15.86 2456 |  UNC Asheville
2522  Amaris Timmons            =  -1.88       86  |   -1.60 2777 |   -0.28 1856 |  -16.05 2469 |  Purdue Fort Wayne
2523  Anna Becker               =  -1.89      218  |   -1.03 2402 |   -0.86 2375 |   -9.38 2108 |  Drake
2524  Princess Anderson         =  -1.90      224  |   -1.36 2640 |   -0.53 2095 |  -15.61 2435 |  Grambling
2525  Armanda Sindalawa         =  -1.90      179  |   -1.19 2523 |   -0.71 2242 |   -3.42 1692 |  UTEP
2526  Zala Srot                 =  -1.90      189  |   -0.63 2062 |   -1.28 2657 |  -11.88 2254 |  Fordham
2527  Alejandra Rioja           =  -1.90      136  |   -0.06 1553 |   -1.84 2857 |  -25.84 2819 |  Niagara
2528  Tre'Miyah Berry           =  -1.91      111  |   -1.20 2530 |   -0.71 2244 |  -18.25 2561 |  UNC Asheville
2529  Imani Warren              =  -1.91      204  |   -1.42 2682 |   -0.48 2046 |   -0.48 1469 |  UTEP
2530  Kamryn McLaurin           =  -1.91      200  |   -1.58 2765 |   -0.33 1912 |  -19.27 2610 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Justine Mouyokolo         =  -1.92       79  |   -0.51 1952 |   -1.40 2713 |  -10.71 2177 |  New Mexico St.
2532  Rylie Beers               =  -1.92      116  |   -1.69 2814 |   -0.23 1798 |  -19.36 2614 |  Belmont
2533  Amaya Harris              =  -1.92      208  |   -0.86 2282 |   -1.06 2519 |  -21.81 2693 |  N.C. Central
2534  Isis Johnson-Musah        =  -1.92      148  |   -1.19 2525 |   -0.73 2270 |  -10.07 2147 |  Charlotte
2535  Alanah Pooler             =  -1.92      139  |   -1.22 2546 |   -0.70 2230 |  -19.71 2630 |  Alabama St.
2536  Niylia Wilkins            =  -1.93       95  |   -1.09 2452 |   -0.83 2358 |  -25.16 2790 |  Norfolk St.
2537  Kayla Hopson              =  -1.93      214  |   -0.83 2263 |   -1.10 2538 |  -11.73 2243 |  Quinnipiac
2538  Annika Corcoran           =  -1.93      144  |   -1.38 2654 |   -0.55 2108 |   -8.94 2079 |  Cleveland St.
2539  Raimi McCrary             =  -1.94       84  |   +0.20 1293 |   -2.14 2929 |   -9.50 2115 |  Abilene Christian
2540  Kateri Poole              =  -1.94      138  |   -1.18 2515 |   -0.76 2304 |   +1.72 1278 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ebba Zalamans             =  -1.94      162  |   -0.74 2174 |   -1.20 2619 |  -18.64 2582 |  West Florida
2542  Talia Kemp                =  -1.94      218  |   -0.76 2193 |   -1.18 2599 |  -15.81 2451 |  Little Rock
2543  McKayla Miller            =  -1.95      223  |   -1.12 2475 |   -0.83 2352 |  -15.67 2439 |  Lipscomb
2544  Dalanna Carter            =  -1.95      289  |   -0.46 1912 |   -1.49 2750 |   -8.66 2057 |  Old Dominion
2545  Samaria Taylor            =  -1.95       94  |   -1.46 2705 |   -0.49 2053 |  -29.32 2875 |  Morehead St.
2546  Josefine Enander          =  -1.96      119  |   -1.11 2468 |   -0.84 2366 |  -21.07 2678 |  McNeese
2547  Elle Snyder               =  -1.96      231  |   -1.95 2871 |   -0.00 1536 |  -10.90 2194 |  Quinnipiac
2548  Yonta Vaughn              =  -1.96      175  |   -1.52 2730 |   -0.44 2013 |  -31.43 2919 |  Morgan St.
2549  Ashley Childers           =  -1.96      111  |   -0.94 2340 |   -1.03 2489 |  -20.48 2660 |  Cornell
2550  Sidni Middleton           =  -1.96      163  |   -0.98 2371 |   -0.99 2464 |  -20.25 2652 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jade Hamilton-Gill        =  -1.96      122  |   -0.83 2264 |   -1.13 2569 |  -25.36 2797 |  Chicago St.
2552  Sidney Skrobot            =  -1.96       79  |   -2.10 2900 |   +0.13 1393 |  -18.31 2565 |  Western Ill.
2553  Angel Wilkinson           =  -1.97      224  |   -2.21 2925 |   +0.25 1275 |  -13.23 2321 |  Grambling
2554  Zoe Mesuch                =  -1.97      320  |   +0.24 1255 |   -2.21 2942 |   -7.37 1980 |  Navy
2555  Aretha Linger             =  -1.97      195  |   -0.97 2364 |   -1.00 2475 |  -19.30 2612 |  Presbyterian
2556  Katie Criswell            =  -1.97      218  |   -1.16 2502 |   -0.81 2341 |  -13.02 2316 |  Belmont
2557  Joya Crawford             =  -1.98      160  |   -0.90 2313 |   -1.08 2528 |   -5.53 1857 |  Cincinnati
2558  Jaida Helm                =  -1.98      140  |   -0.52 1953 |   -1.46 2742 |  -28.29 2856 |  Delaware St.
2559  Gia Powell                =  -1.99      230  |   -1.36 2636 |   -0.63 2165 |   -8.88 2075 |  Brown
2560  Jaida Redwine             =  -1.99      197  |   -1.95 2870 |   -0.04 1570 |  -11.53 2234 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Jah'Naesia Spiers         =  -1.99       81  |   -1.51 2723 |   -0.49 2048 |  -18.86 2596 |  Mercer
2562  Karly Fischer             =  -1.99      166  |   -1.67 2807 |   -0.32 1901 |  -12.98 2312 |  Marist
2563  Jailyn Williams           =  -1.99      207  |   -1.27 2574 |   -0.72 2260 |   -8.29 2032 |  Ga. Southern
2564  Lea Nadolny               =  -1.99      194  |   -2.09 2898 |   +0.10 1435 |   -9.25 2097 |  ULM
2565  Eryn McKinzie             =  -2.00      149  |   -0.21 1680 |   -1.78 2840 |  -31.10 2908 |  Southeastern La.
2566  Kennedy Moore             =  -2.00       96  |   -0.98 2375 |   -1.02 2483 |  -22.32 2709 |  Montana
2567  Petra Bozan               =  -2.00      239  |   -0.22 1686 |   -1.78 2838 |  -15.88 2458 |  Penn St.
2568  Ophir Weintraub           =  -2.00      134  |   -1.62 2783 |   -0.39 1966 |  -27.76 2850 |  FDU
2569  MADDIE.PENNEY             =  -2.01      162  |   -0.65 2084 |   -1.36 2692 |  -23.01 2730 |  UT Martin
2570  Wesleigh Fergsuon         =  -2.01      122  |   -0.78 2212 |   -1.23 2632 |  -25.98 2821 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Kenaya Klintman           =  -2.01      230  |   -0.84 2270 |   -1.17 2592 |  -16.18 2476 |  Georgia St.
2572  Erin Edmonds              =  -2.01      189  |   -0.93 2338 |   -1.08 2529 |   -1.76 1563 |  New Hampshire
2573  Kailee Bransford          =  -2.01      151  |   -1.00 2386 |   -1.01 2479 |  -19.59 2625 |  Akron
2574  Paige Lofing              =  -2.01      165  |   -0.61 2039 |   -1.41 2714 |  -13.79 2344 |  Montana
2575  Sol Depetris              =  -2.01      138  |   -0.20 1662 |   -1.82 2850 |   -9.29 2102 |  Bowling Green
2576  Sille-Liis Mölder         =  -2.02      122  |   -1.38 2652 |   -0.64 2177 |  -18.84 2594 |  A&M-Corpus Christi
2577  Hana Predojevic           =  -2.02      249  |   +0.29 1202 |   -2.31 2956 |  -15.72 2444 |  Campbell
2578  Shun'teria Anumele        =  -2.03      117  |   -1.31 2598 |   -0.72 2256 |  -24.65 2780 |  Alabama A&M
2579  Briana Young              =  -2.03      138  |   -1.33 2609 |   -0.70 2234 |  -11.28 2219 |  Buffalo
2580  Claudia Crespo Sanchez    =  -2.03      161  |   -1.05 2414 |   -0.98 2462 |  -25.51 2804 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Makayla Roberson          =  -2.03      211  |   -1.14 2486 |   -0.89 2398 |  -15.78 2448 |  Samford
2582  Charlotte Adams-Lopez     =  -2.03      222  |   -0.33 1774 |   -1.70 2822 |   -8.96 2083 |  Brown
2583  Susan Fahnbulleh          =  -2.04      147  |   -1.37 2643 |   -0.67 2210 |  -31.19 2912 |  Southeastern La.
2584  Elliott Jessup            =  -2.04      103  |   -1.75 2828 |   -0.29 1876 |  -23.39 2740 |  Alabama St.
2585  Emma Dasovich             =  -2.04      163  |   -0.92 2326 |   -1.12 2556 |  -23.70 2748 |  Northern Ariz.
2586  Charlese McClendon        =  -2.04      129  |   -1.80 2836 |   -0.25 1815 |  -22.15 2702 |  Alabama St.
2587  Jessica Woods             =  -2.04      297  |   -0.79 2220 |   -1.26 2644 |  -14.04 2352 |  Campbell
2588  Madison Johnson           =  -2.05      173  |   -2.31 2943 |   +0.27 1251 |  -19.82 2636 |  CSU Bakersfield
2589  Jalei Pillow              =  -2.05      164  |   +0.03 1460 |   -2.08 2911 |  -15.37 2422 |  FGCU
2590  Persais Williams          =  -2.05      163  |   -1.38 2650 |   -0.67 2214 |  -21.59 2689 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Paula Acin                =  -2.06      103  |   -2.18 2916 |   +0.12 1411 |  -16.42 2482 |  FIU
2592  Remy Hearn                =  -2.07      176  |   -0.69 2130 |   -1.38 2702 |  -26.58 2830 |  Houston Christian
2593  Tanavia Turpin            =  -2.07      251  |   -1.56 2748 |   -0.51 2071 |  -12.57 2287 |  New Haven
2594  Tyra Taylor               =  -2.08      195  |   -1.22 2543 |   -0.86 2374 |  -21.56 2688 |  Ark.-Pine Bluff
2595  Eve Blagrove              =  -2.08      160  |   -0.95 2352 |   -1.13 2570 |  -20.49 2661 |  San Jose St.
2596  Brooke Murrell            =  -2.08      180  |   -1.24 2553 |   -0.84 2365 |  -20.85 2672 |  Denver
2597  Claudia Marina Gonzalez   =  -2.08      193  |   -1.31 2596 |   -0.77 2316 |  -20.88 2673 |  Merrimack
2598  Skyla Mastronardi         =  -2.08      127  |   -1.21 2539 |   -0.87 2380 |  -10.04 2145 |  William & Mary
2599  Riley Talbert             =  -2.08      177  |   -0.75 2187 |   -1.34 2682 |  -17.17 2512 |  Kennesaw St.
2600  Ava Stoller               =  -2.08      291  |   -0.98 2372 |   -1.11 2549 |  -18.49 2577 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Colleen Besachio          =  -2.08      107  |   -0.97 2365 |   -1.12 2552 |  -16.15 2472 |  Rider
2602  Maren McKenna             =  -2.09       81  |   -1.36 2638 |   -0.73 2268 |  -18.29 2563 |  Utah Valley
2603  Jasmine Perry             =  -2.09      165  |   -0.17 1641 |   -1.92 2875 |  -14.10 2358 |  Loyola Chicago
2604  Merit Innocent            =  -2.10      168  |   -0.48 1925 |   -1.62 2799 |  -30.38 2896 |  Morgan St.
2605  Isys Dunphy               =  -2.10       93  |   -1.34 2617 |   -0.76 2308 |  -22.63 2720 |  Central Conn. St.
2606  Lexi Primus               =  -2.11      204  |   -0.88 2299 |   -1.23 2631 |  -16.45 2483 |  Lipscomb
2607  Cece Bonner               =  -2.11      195  |   -0.40 1851 |   -1.71 2828 |  -15.02 2405 |  Oakland
2608  Norah Moo                 =  -2.12      207  |   -0.99 2379 |   -1.13 2564 |  -14.08 2356 |  UNLV
2609  Kristen Johnson           =  -2.12      146  |   -0.61 2037 |   -1.52 2763 |  -21.83 2694 |  Florida A&M
2610  Missy Nuku                =  -2.13      173  |   -2.51 2969 |   +0.39 1125 |  -14.01 2351 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Audia Young               =  -2.13       77  |   -0.52 1957 |   -1.61 2797 |  -21.34 2681 |  Charlotte
2612  Jarius Powers             =  -2.14      183  |   -1.71 2820 |   -0.43 1994 |  -16.10 2470 |  Lindenwood
2613  Trista Whitney            =  -2.14       81  |   -0.58 2009 |   -1.56 2780 |  -28.55 2861 |  UMES
2614  Jamaria Freeman           =  -2.14      204  |   -1.52 2732 |   -0.62 2163 |  -15.68 2440 |  UNC Asheville
2615  Haylie Adamski            =  -2.14      252  |   -1.85 2850 |   -0.29 1878 |  -10.21 2151 |  Lafayette
2616  Olivia Poulivaati         =  -2.15      197  |   -0.62 2055 |   -1.52 2766 |  -14.99 2402 |  Nevada
2617  Jolie Mantz               =  -2.15      129  |   -1.62 2788 |   -0.52 2087 |  -13.87 2346 |  South Alabama
2618  Asia Wilson               =  -2.15      259  |   -1.03 2399 |   -1.12 2560 |   -8.26 2030 |  Buffalo
2619  Kinley Paterson           =  -2.15       84  |   -0.84 2268 |   -1.31 2672 |  -20.31 2656 |  USC Upstate
2620  Kyera Thornsbury          =  -2.15      201  |   -0.63 2061 |   -1.53 2767 |  -12.78 2301 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Alexa Hocevar             =  -2.16      207  |   -0.84 2269 |   -1.32 2675 |   -6.18 1908 |  Cleveland St.
2622  Lauren Gerken             =  -2.16      275  |   -0.74 2181 |   -1.41 2717 |   -3.39 1691 |  Bowling Green
2623  Kayla Solomon             =  -2.16      189  |   -1.62 2785 |   -0.54 2101 |   -7.22 1972 |  UMass Lowell
2624  Tocarra Johnson           =  -2.16       92  |   -1.58 2767 |   -0.58 2131 |  -14.96 2401 |  Winthrop
2625  Giselle Dogan             =  -2.16       97  |   -1.17 2508 |   -0.99 2468 |  -15.80 2450 |  SIUE
2626  Evangelia Paulk           =  -2.16       89  |   -0.64 2082 |   -1.52 2761 |   -7.24 1974 |  Iowa St.
2627  Janette Aarnio            =  -2.16      260  |   -0.16 1628 |   -2.00 2901 |  -18.47 2575 |  UTRGV
2628  Payton Miller             =  -2.16      205  |   -1.20 2532 |   -0.96 2441 |  -20.39 2658 |  Northwestern St.
2629  Draya Wacker              =  -2.16      110  |   -0.39 1841 |   -1.77 2835 |  -11.60 2235 |  Weber St.
2630  Ella Pelletier            =  -2.16      242  |   -0.40 1846 |   -1.77 2834 |  -19.49 2621 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Londyn Walker             =  -2.17      156  |   -1.80 2837 |   -0.36 1937 |  -21.51 2687 |  Alabama St.
2632  Natalia Williams          =  -2.17      121  |   -0.17 1636 |   -2.00 2900 |   -9.93 2138 |  Indiana St.
2633  Jordyn Coleman            =  -2.17      112  |   -1.45 2695 |   -0.72 2264 |  -18.82 2592 |  Delaware
2634  Sidney Smith              =  -2.17       97  |   -0.90 2314 |   -1.27 2655 |  -17.47 2533 |  Elon
2635  Jaela Smith               =  -2.17      133  |   -1.08 2442 |   -1.09 2532 |  -29.59 2881 |  Alcorn
2636  Avery Simmons             =  -2.18      103  |   -1.06 2426 |   -1.12 2561 |  -12.67 2294 |  Loyola Maryland
2637  Kate Donovan              =  -2.18      177  |   -1.35 2626 |   -0.83 2354 |   -6.17 1907 |  NJIT
2638  Azjah Reeves              =  -2.18      150  |   -1.16 2497 |   -1.02 2488 |  -21.87 2696 |  Presbyterian
2639  Asha Walker               =  -2.18       86  |   -1.50 2717 |   -0.69 2224 |  -27.45 2843 |  A&M-Corpus Christi
2640  Sumayah McIntosh          =  -2.19      116  |   -2.04 2888 |   -0.15 1721 |  -24.02 2759 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Nisaa Muhammad            =  -2.19      100  |   -1.59 2769 |   -0.61 2153 |  -14.64 2389 |  UT Arlington
2642  Meja Jägerskog            =  -2.20      101  |   +0.00 1485 |   -2.20 2941 |  -12.82 2304 |  Vermont
2643  Taliah Martin             =  -2.20       81  |   -1.99 2878 |   -0.21 1776 |  -28.40 2858 |  Troy
2644  Kaitlyn Adams             =  -2.20      214  |   -1.37 2642 |   -0.84 2360 |  -34.23 2947 |  Texas Southern
2645  Mya Crawford              =  -2.21      202  |   -0.93 2335 |   -1.28 2658 |  -13.37 2330 |  Drake
2646  Lily Esparza              =  -2.21       77  |   -1.07 2435 |   -1.14 2576 |  -33.69 2942 |  Denver
2647  Erin Henry                =  -2.21      197  |   -1.37 2647 |   -0.84 2359 |  -10.23 2152 |  ULM
2648  Yasmyn Palmer             =  -2.21      187  |   -1.06 2430 |   -1.15 2580 |  -22.22 2705 |  Ark.-Pine Bluff
2649  Achol Agok                =  -2.21      203  |   -2.19 2921 |   -0.02 1546 |   -6.13 1902 |  UMass Lowell
2650  Danyelle London           =  -2.21       79  |   -1.11 2465 |   -1.10 2546 |   -9.48 2114 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Miracle Akpotayobo        =  -2.22       87  |   -1.70 2818 |   -0.52 2079 |  -31.24 2915 |  Alabama A&M
2652  Kennedi Alexander         =  -2.22      177  |   -0.83 2267 |   -1.38 2704 |  -20.79 2669 |  Lamar University
2653  Jesslynn Jalomo           =  -2.22      108  |   -1.56 2752 |   -0.66 2197 |  -23.78 2753 |  UTRGV
2654  Allia von Schlegell       =  -2.22      247  |   -0.92 2328 |   -1.30 2669 |  -13.25 2325 |  Valparaiso
2655  Aliyah Collins            =  -2.22      225  |   -0.39 1839 |   -1.83 2853 |  -26.31 2825 |  Southeastern La.
2656  Lila Posthuma             =  -2.23      158  |   -0.70 2135 |   -1.53 2769 |  -11.61 2236 |  Bradley
2657  Tiauna King               =  -2.23      158  |   -1.65 2801 |   -0.58 2133 |  -17.22 2517 |  Troy
2658  Kayla Sullivan            =  -2.23       79  |   -0.68 2114 |   -1.56 2778 |  -26.65 2832 |  Kennesaw St.
2659  Sofia Wilson              =  -2.24      189  |   -1.32 2607 |   -0.91 2408 |  -15.96 2465 |  Mercyhurst
2660  Gianna Nichols            =  -2.24      223  |   -0.64 2077 |   -1.60 2796 |  -17.96 2553 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Aitana Rosello Lopez      =  -2.24       76  |   -1.17 2511 |   -1.07 2522 |  -31.50 2920 |  Utah St.
2662  Ava Smith                 =  -2.24      181  |   -1.04 2413 |   -1.20 2615 |  -17.65 2544 |  Utah Tech
2663  Yasmine Djibril           =  -2.24      194  |   -2.41 2957 |   +0.16 1364 |  -10.66 2172 |  Canisius
2664  Kyra Webb                 =  -2.25      151  |   -1.88 2858 |   -0.37 1944 |  -12.42 2281 |  Hawaii
2665  Kendall Dykstra           =  -2.25      166  |   -1.09 2448 |   -1.16 2584 |  -19.13 2605 |  Utah Tech
2666  Alyssa Bowen              =  -2.25      143  |   -0.68 2121 |   -1.57 2786 |  -19.62 2627 |  Utah Tech
2667  Nyah Hardy                =  -2.25      121  |   -1.81 2838 |   -0.45 2019 |  -25.76 2814 |  Eastern Ill.
2668  London Gamble             =  -2.26      171  |   -1.33 2610 |   -0.93 2414 |  -18.68 2584 |  UC Riverside
2669  Lakresha Edwards          =  -2.26      263  |   -1.33 2611 |   -0.93 2417 |   -8.84 2071 |  Fordham
2670  Amber Howard              =  -2.26      143  |   -1.04 2412 |   -1.21 2625 |  -24.63 2778 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Sophie Alexander          =  -2.26       91  |   -1.87 2855 |   -0.39 1972 |  -13.26 2326 |  Bowling Green
2672  Aloni Oliver              =  -2.26      107  |   -1.06 2429 |   -1.20 2616 |  -25.30 2794 |  CSU Bakersfield
2673  Kaila Richards            =  -2.26       76  |   -0.18 1646 |   -2.08 2914 |  -20.19 2650 |  Bucknell
2674  Naima Diawara             =  -2.27      196  |   -0.56 1996 |   -1.71 2827 |  -12.13 2263 |  Detroit Mercy
2675  Yazmin Edwards            =  -2.27      112  |   -1.81 2840 |   -0.46 2029 |  -13.89 2347 |  UMass Lowell
2676  Arene Iyekekpolor         =  -2.27      110  |   -1.21 2538 |   -1.06 2517 |  -30.80 2904 |  Alcorn
2677  Avril Smith               =  -2.27      192  |   -0.02 1504 |   -2.26 2949 |  -14.34 2373 |  Omaha
2678  Kyori Lloyd               =  -2.28      113  |   -1.61 2779 |   -0.67 2205 |  -23.27 2737 |  UC Riverside
2679  Kenedie Haruna            =  -2.28      138  |   -1.31 2595 |   -0.97 2449 |  -23.94 2755 |  Niagara
2680  Jayda Maves               =  -2.28      197  |   -1.65 2798 |   -0.63 2171 |  -13.35 2329 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Karris Allen              =  -2.28      234  |   -0.38 1823 |   -1.90 2872 |  -20.69 2667 |  Southeast Mo. St.
2682  Adlee Blacklock           =  -2.28      256  |   -0.68 2126 |   -1.60 2794 |  -15.41 2424 |  San Jose St.
2683  Celina Vilcinskas         =  -2.28      142  |   -2.20 2923 |   -0.08 1624 |  -24.89 2786 |  Charleston So.
2684  Jayden Terry              =  -2.29      218  |   -0.10 1581 |   -2.19 2940 |  -19.46 2618 |  Wright St.
2685  Taniya Lawson             =  -2.29      149  |   -1.96 2873 |   -0.33 1911 |  -36.17 2963 |  Southern U.
2686  Avary Brewer              =  -2.30       81  |   -1.47 2706 |   -0.83 2356 |  -29.74 2884 |  Samford
2687  Johari Hall               =  -2.30      112  |   -0.90 2311 |   -1.40 2711 |  -19.47 2619 |  Lafayette
2688  Nevaeh Williams           =  -2.30      160  |   -2.11 2903 |   -0.19 1754 |  -26.98 2836 |  Central Mich.
2689  Megan Sias                =  -2.31      165  |   -0.46 1908 |   -1.85 2860 |  -25.20 2791 |  Stonehill
2690  Lanae Riley               =  -2.31      237  |   -0.66 2092 |   -1.65 2809 |  -18.14 2557 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Nicole Willardson         =  -2.31      148  |   -1.22 2540 |   -1.10 2534 |   -7.25 1975 |  Weber St.
2692  Mahogany Cottingham       =  -2.31      121  |   -2.56 2973 |   +0.25 1272 |  -29.87 2887 |  Delaware St.
2693  Lexi Castator             =  -2.32      126  |   -1.33 2615 |   -0.98 2460 |  -15.13 2411 |  USC Upstate
2694  Kira-May Filemu           =  -2.32      153  |   -1.53 2734 |   -0.79 2326 |  -19.82 2634 |  CSUN
2695  Frode Flos van der Schans =  -2.32       96  |   -2.18 2918 |   -0.14 1701 |  -22.35 2711 |  FIU
2696  Faye Williams             =  -2.32      159  |   -1.62 2786 |   -0.70 2237 |  -26.37 2826 |  Southeast Mo. St.
2697  Eszter Turi               =  -2.33       98  |   -1.41 2676 |   -0.92 2411 |  -35.44 2957 |  Saint Peter's
2698  Chazlyn Dettor            =  -2.33      111  |   -1.67 2808 |   -0.65 2193 |  -25.82 2818 |  UTRGV
2699  Janessa Williams          =  -2.33      260  |   -1.27 2573 |   -1.06 2515 |  -14.36 2376 |  LIU
2700  Chasity Wilson            =  -2.33      177  |   -1.58 2764 |   -0.75 2303 |  -27.03 2837 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Sydne Tolbert             =  -2.33      243  |   -0.74 2169 |   -1.60 2793 |   -4.45 1777 |  West Ga.
2702  Rayne Durant              =  -2.35      189  |   -1.44 2688 |   -0.91 2405 |  -11.63 2238 |  Howard
2703  Nyodie Guerard            =  -2.35      199  |   -2.24 2930 |   -0.11 1651 |  -26.54 2828 |  Mount St. Mary's
2704  Gracie Kelsey             =  -2.35      172  |   -0.08 1572 |   -2.27 2951 |  -13.00 2314 |  New Mexico
2705  Savannah Davis            =  -2.36      269  |   -0.06 1557 |   -2.29 2954 |  -12.33 2276 |  Tennessee Tech
2706  Sana'a Garrett            =  -2.36      183  |   -1.39 2661 |   -0.97 2447 |  -19.95 2643 |  Norfolk St.
2707  Ana Milanovic             =  -2.37       86  |   -1.37 2645 |   -1.00 2476 |  -11.90 2255 |  LMU (CA)
2708  Liz Udeze                 =  -2.38      138  |   -0.08 1571 |   -2.30 2955 |  -17.38 2527 |  Hawaii
2709  Cici Hernandez            =  -2.39      205  |   -0.30 1746 |   -2.09 2917 |  -15.27 2416 |  Mercyhurst
2710  Irene Asensio Mañosa      =  -2.39       93  |   -1.50 2718 |   -0.89 2393 |  -20.23 2651 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Caroline Eaglin           =  -2.40      130  |   -1.35 2625 |   -1.05 2508 |  -28.11 2854 |  Northern Ky.
2712  Cadence Dykstra           =  -2.40      276  |   -2.33 2949 |   -0.08 1612 |  -14.59 2386 |  Lindenwood
2713  Kyleigh Brown             =  -2.41      294  |   -0.50 1945 |   -1.90 2871 |  -15.75 2447 |  Portland St.
2714  Tea Cleante               =  -2.41      129  |   -2.45 2963 |   +0.04 1493 |   -4.37 1769 |  Kansas St.
2715  Teagan Colvin             =  -2.42      291  |   -1.26 2566 |   -1.17 2588 |  -16.46 2484 |  Portland St.
2716  Hailey Buckman            =  -2.42      264  |   -0.76 2191 |   -1.66 2811 |  -21.36 2682 |  Southeast Mo. St.
2717  Avery Blue                =  -2.44       95  |   -1.62 2787 |   -0.82 2343 |  -34.95 2953 |  Wagner
2718  Carla Subirats            =  -2.44      166  |   -1.26 2567 |   -1.18 2602 |  -11.19 2212 |  UMass Lowell
2719  Nevaeh Dickman            =  -2.45      312  |   -0.82 2246 |   -1.63 2801 |  -18.86 2597 |  Eastern Ill.
2720  Kayla Martin              =  -2.45      185  |   -1.98 2876 |   -0.47 2036 |  -17.85 2550 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Tahjae Hawes              =  -2.46      141  |   -0.86 2283 |   -1.60 2795 |  -13.27 2327 |  Bethune-Cookman
2722  Kendal Robinson           =  -2.47      145  |   -1.35 2629 |   -1.12 2557 |  -12.14 2265 |  Wichita St.
2723  Amira Ofunniyin           =  -2.47      145  |   -1.82 2842 |   -0.65 2190 |  -19.40 2616 |  Gardner-Webb
2724  Laura Martinez            =  -2.48      173  |   -0.45 1889 |   -2.03 2904 |  -24.77 2784 |  McNeese
2725  Kaylee Ward               =  -2.48      147  |   -0.55 1985 |   -1.93 2877 |  -27.22 2838 |  Oral Roberts
2726  Laura Vera Ramirez        =  -2.49      256  |   -1.45 2693 |   -1.04 2503 |  -11.70 2242 |  New Haven
2727  Demya Porter              =  -2.49      141  |   -1.39 2662 |   -1.10 2540 |  -32.78 2933 |  Southern U.
2728  Layke Fields              =  -2.50       94  |   -2.27 2934 |   -0.23 1801 |  -24.12 2764 |  Mercyhurst
2729  Karen Nimo                =  -2.50      220  |   -1.09 2450 |   -1.41 2715 |  -24.42 2775 |  Coppin St.
2730  Sydney Piekny             =  -2.50      166  |   -0.65 2086 |   -1.86 2861 |  -15.98 2466 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Addison Melton            =  -2.50      226  |   +0.37 1143 |   -2.88 2996 |  -15.02 2404 |  Tennessee St.
2732  Nandinkhusel Nyamjav      =  -2.51      230  |   -0.73 2165 |   -1.78 2837 |  -17.39 2529 |  Tennessee St.
2733  Simone Pugh-Greaves       =  -2.51       84  |   -2.36 2955 |   -0.15 1713 |  -28.26 2855 |  New Haven
2734  Ella Meabon               =  -2.51      215  |   -1.72 2822 |   -0.78 2323 |  -10.59 2169 |  Colgate
2735  Tyla Heard                =  -2.51      242  |   -1.25 2560 |   -1.26 2648 |  -18.66 2583 |  Akron
2736  Katarina Veljovic         =  -2.52      174  |   -1.41 2679 |   -1.10 2544 |  -29.12 2870 |  Niagara
2737  Dalayja Hurt-Floyd        =  -2.53      136  |   -1.57 2760 |   -0.96 2439 |  -40.14 2982 |  Southern U.
2738  Jayla Koser               =  -2.53      180  |   -1.25 2561 |   -1.28 2660 |  -28.82 2866 |  Mount St. Mary's
2739  Noemi Arvai               =  -2.54      201  |   -1.41 2674 |   -1.13 2571 |  -25.47 2800 |  Long Beach St.
2740  Kaelyn Flowers            =  -2.54      180  |   -0.84 2273 |   -1.70 2820 |  -16.62 2490 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Ashanti Dias              =  -2.54      143  |   -1.24 2556 |   -1.30 2670 |  -27.95 2851 |  Long Beach St.
2742  Ebony Taylor-Smith        =  -2.55      162  |   -0.58 2017 |   -1.96 2888 |  -25.64 2808 |  Long Beach St.
2743  Olivia Smith              =  -2.55      267  |   -0.50 1944 |   -2.04 2906 |  -20.30 2655 |  UT Martin
2744  Dejah Morris              =  -2.56      132  |   -1.67 2806 |   -0.89 2391 |  -39.17 2979 |  Texas Southern
2745  Mia Jordan                =  -2.56      134  |   -1.56 2750 |   -1.00 2472 |  -16.51 2486 |  Fla. Atlantic
2746  Olivia Alvarez            =  -2.57      290  |   -1.08 2443 |   -1.48 2747 |  -12.92 2308 |  Maine
2747  Nalah Smith               =  -2.57      149  |   -2.19 2919 |   -0.38 1958 |  -17.45 2531 |  Brown
2748  Jordan Jackson            =  -2.57      216  |   -0.59 2027 |   -1.97 2891 |  -25.23 2792 |  Houston Christian
2749  JADORE.HAYES.HAYES        =  -2.58      131  |   -1.06 2428 |   -1.52 2762 |  -19.01 2601 |  South Carolina St.
2750  Anja Bukvic               =  -2.58      135  |   -1.05 2416 |   -1.53 2770 |  -11.21 2213 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Mihjae Hayes              =  -2.58      225  |   -1.83 2847 |   -0.75 2297 |  -30.06 2892 |  Morgan St.
2752  Chloe Sisco               =  -2.59      143  |   -1.58 2766 |   -1.01 2478 |  -24.38 2772 |  Chicago St.
2753  Taylor Donaldson          =  -2.59      187  |   -1.23 2547 |   -1.36 2693 |  -17.46 2532 |  Wyoming
2754  Sydnie Rodriguez          =  -2.59      202  |   -1.57 2754 |   -1.02 2487 |  -18.07 2554 |  San Jose St.
2755  Peyton Wohlford           =  -2.59      108  |   -1.68 2810 |   -0.92 2410 |  -22.01 2698 |  Wyoming
2756  Myla Benton               =  -2.59      105  |   -1.46 2697 |   -1.14 2575 |  -13.25 2323 |  Temple
2757  Talia Harris              =  -2.60      180  |   -1.75 2831 |   -0.85 2367 |  -14.22 2366 |  Kent St.
2758  Kenadi Banks              =  -2.60       96  |   -1.10 2455 |   -1.51 2756 |  -40.76 2986 |  N.C. Central
2759  Aaliyah Youngblood        =  -2.61      265  |   -0.61 2042 |   -2.00 2898 |   -1.30 1526 |  Indiana St.
2760  Jayleen Jones             =  -2.61      148  |   -1.09 2449 |   -1.52 2765 |  -27.25 2839 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Cristen Carter            =  -2.63      178  |   -2.30 2941 |   -0.33 1907 |  -21.86 2695 |  Penn St.
2762  Samari Taylor             =  -2.63      228  |   -1.45 2696 |   -1.18 2594 |  -25.58 2806 |  Coppin St.
2763  Dessirae Ulmer            =  -2.63       77  |   -0.77 2199 |   -1.86 2862 |  -41.09 2987 |  Cal Poly
2764  Mariah Hardy              =  -2.64      131  |   -1.66 2803 |   -0.98 2452 |  -12.66 2293 |  Bucknell
2765  Ruzgar Christina Boyle    =  -2.64       84  |   -1.54 2739 |   -1.10 2543 |  -22.13 2701 |  Manhattan
2766  Saoirse Smart             =  -2.65       87  |   -1.59 2770 |   -1.06 2513 |  -30.83 2905 |  Presbyterian
2767  Heidi Smith               =  -2.65      281  |   -1.55 2744 |   -1.10 2545 |  -17.31 2524 |  Morehead St.
2768  Jakyra Jackson            =  -2.65      208  |   -0.94 2347 |   -1.71 2826 |  -24.19 2766 |  Ark.-Pine Bluff
2769  Mariam Alowonle           =  -2.66       92  |   -2.07 2896 |   -0.58 2136 |  -33.00 2936 |  Grambling
2770  Aaliyah Smith             =  -2.66      185  |   -0.64 2083 |   -2.01 2902 |  -23.63 2745 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Kati Ollilainen           =  -2.66      243  |   -2.00 2881 |   -0.65 2188 |  -14.60 2387 |  Wyoming
2772  Stella Allison            =  -2.66      198  |   -1.64 2793 |   -1.02 2484 |  -25.35 2796 |  Northwestern St.
2773  Deniya Thornton           =  -2.66      157  |   -1.84 2849 |   -0.83 2353 |  -37.57 2971 |  Southern U.
2774  Marley Jeffers            =  -2.67      201  |   -2.52 2970 |   -0.14 1704 |  -28.49 2859 |  UMES
2775  Hedda Hakanson            =  -2.67      110  |   -1.92 2863 |   -0.74 2289 |  -13.63 2337 |  UMass Lowell
2776  Julia Webster             =  -2.67      156  |   -1.41 2675 |   -1.26 2650 |  -24.67 2782 |  Stonehill
2777  Grace Okih                =  -2.68      112  |   -0.90 2312 |   -1.78 2841 |  -29.92 2889 |  Wright St.
2778  Telynn Lee-Rose           =  -2.69      229  |   -1.59 2771 |   -1.10 2539 |  -25.76 2813 |  Mississippi Val.
2779  Tyler Jones               =  -2.69      172  |   -1.26 2568 |   -1.43 2723 |  -25.38 2798 |  UT Martin
2780  Jada Bates                =  -2.71      211  |   -1.34 2618 |   -1.37 2696 |  -18.92 2598 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Ava Black                 =  -2.71      245  |   -1.25 2564 |   -1.46 2737 |  -17.50 2535 |  Penn St.
2782  Eli Clark                 =  -2.71      225  |   -1.33 2612 |   -1.38 2701 |  -19.22 2608 |  Le Moyne
2783  Teniesha Clarke           =  -2.71      153  |   -0.62 2053 |   -2.09 2918 |  -22.99 2729 |  Akron
2784  Lauren Walker             =  -2.72      106  |   -1.54 2738 |   -1.19 2604 |  -25.10 2789 |  UNI
2785  Tove Caesar               =  -2.72      165  |   -1.35 2624 |   -1.38 2698 |  -29.24 2873 |  Houston Christian
2786  Nseije Ortiz              =  -2.73      137  |   -1.52 2731 |   -1.21 2624 |  -24.63 2779 |  CSU Bakersfield
2787  Lexi Salazar              =  -2.73      162  |   -0.83 2265 |   -1.90 2870 |  -17.09 2507 |  American
2788  Kate Allard               =  -2.73      220  |   -0.68 2125 |   -2.05 2907 |   -9.65 2128 |  Boston U.
2789  Abby Price                =  -2.73      145  |   -1.55 2745 |   -1.19 2606 |  -22.47 2716 |  Maine
2790  Carlotta Cocuzza          =  -2.74      110  |   -1.24 2557 |   -1.49 2751 |  -26.02 2822 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Jawelle Daquin            =  -2.74      122  |   -2.02 2884 |   -0.72 2261 |  -36.78 2967 |  Central Mich.
2792  Iriona Gravley            =  -2.74      126  |   -1.57 2761 |   -1.17 2589 |  -33.27 2938 |  FDU
2793  Victoria Baker            =  -2.74      234  |   -0.93 2336 |   -1.81 2849 |  -20.60 2665 |  Denver
2794  Olivia Borsutzki          =  -2.75      217  |   -2.32 2946 |   -0.43 1997 |  -23.60 2743 |  Merrimack
2795  Amaya Shaw                =  -2.76      128  |   -1.41 2673 |   -1.35 2688 |  -23.98 2757 |  UNC Asheville
2796  Natalie Huff              =  -2.76      191  |   +0.01 1479 |   -2.78 2989 |  -27.99 2852 |  Southeastern La.
2797  Aliza Murray              =  -2.77      149  |   -2.32 2947 |   -0.45 2018 |  -29.61 2882 |  UMES
2798  Mya Mayberry              =  -2.78       93  |   -0.85 2275 |   -1.93 2876 |  -20.53 2662 |  North Florida
2799  Rylan Buschell            =  -2.78      166  |   -2.15 2910 |   -0.63 2169 |  -34.28 2948 |  Central Mich.
2800  Erica Hall                =  -2.79      213  |   -1.19 2528 |   -1.59 2791 |  -16.86 2499 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Taylor Swanson            =  -2.80      150  |   -1.69 2815 |   -1.11 2550 |  -22.39 2712 |  UC Riverside
2802  Paris Locke               =  -2.81      200  |   -1.54 2740 |   -1.27 2653 |  -20.18 2649 |  N.C. A&T
2803  Candela Garcia-Escribano  =  -2.82      265  |   -2.80 2985 |   -0.02 1549 |  -19.50 2622 |  Stetson
2804  Konstantina Mantziori     =  -2.82      189  |   -1.48 2711 |   -1.34 2687 |  -18.52 2579 |  Lindenwood
2805  Laia Monclova             =  -2.82      248  |   -1.25 2559 |   -1.58 2788 |  -20.30 2654 |  Denver
2806  Sara Basaran              =  -2.83      217  |   -0.99 2381 |   -1.83 2852 |  -26.78 2833 |  Northern Ky.
2807  Alecia Doyle              =  -2.83      182  |   -2.06 2893 |   -0.77 2312 |  -12.14 2264 |  NIU
2808  LeAire Nicks              =  -2.83      125  |   -2.16 2913 |   -0.67 2208 |  -25.73 2811 |  Norfolk St.
2809  Lihi Azouri               =  -2.83      155  |   -0.72 2160 |   -2.11 2924 |  -17.74 2545 |  Saint Mary's (CA)
2810  Kaliya Perry              =  -2.84      196  |   -1.55 2743 |   -1.29 2666 |  -27.73 2848 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Chloe Gannon              =  -2.85      163  |   -1.06 2432 |   -1.78 2839 |  -23.75 2751 |  Southern Ind.
2812  Maria Kealy               =  -2.85      149  |   -0.81 2238 |   -2.04 2905 |  -17.19 2515 |  Quinnipiac
2813  Mariah Reed-Jones         =  -2.85      122  |   -1.61 2778 |   -1.25 2640 |  -32.10 2925 |  Mississippi Val.
2814  Alexis Swillis            =  -2.85      200  |   -1.80 2835 |   -1.05 2509 |  -17.38 2526 |  Nevada
2815  Gabby Sweeney             =  -2.85      169  |   -2.30 2939 |   -0.56 2114 |  -14.80 2396 |  Rider
2816  Lily Deng Lual            =  -2.86       92  |   -2.17 2915 |   -0.69 2225 |  -41.28 2989 |  Niagara
2817  Praise Matthews           =  -2.88      108  |   -2.64 2977 |   -0.24 1812 |  -28.98 2867 |  Le Moyne
2818  Olivia Hilliard           =  -2.88      126  |   -1.37 2644 |   -1.51 2759 |  -19.91 2640 |  East Carolina
2819  TRINITY.BUTLER            =  -2.88      141  |   -1.32 2604 |   -1.57 2784 |  -17.06 2505 |  South Carolina St.
2820  Aaliyah Baldwin           =  -2.89      213  |   -1.60 2776 |   -1.29 2662 |  -19.83 2637 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Jailynn Clayton           =  -2.89      216  |   -1.88 2857 |   -1.01 2481 |  -25.74 2812 |  UMES
2822  Amy Pateman               =  -2.91       86  |   -1.10 2457 |   -1.81 2848 |  -31.19 2911 |  UC Riverside
2823  Kaylynn Janes             =  -2.91      134  |   -2.65 2979 |   -0.26 1824 |  -24.17 2765 |  UNI
2824  Laura Ring                =  -2.91      183  |   -0.59 2020 |   -2.32 2957 |  -12.96 2311 |  Manhattan
2825  Kayten Donley             =  -2.92      303  |   -0.74 2180 |   -2.18 2934 |  -21.80 2692 |  Oral Roberts
2826  Sophia Zufelt             =  -2.92      170  |   -1.08 2446 |   -1.84 2856 |  -20.71 2668 |  Utah Tech
2827  CC Quigley                =  -2.93       87  |   -2.32 2944 |   -0.61 2155 |  -29.03 2868 |  Lipscomb
2828  Jadaya Branch             =  -2.93      216  |   -0.99 2377 |   -1.94 2881 |  -30.68 2903 |  LSU New Orleans
2829  Erin Maguire              =  -2.93      114  |   -1.47 2707 |   -1.46 2738 |  -28.05 2853 |  UTRGV
2830  Mikayla Taborn            =  -2.93      130  |   -1.94 2868 |   -0.99 2465 |  -22.91 2726 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Kambili Nelson            =  -2.94      110  |   -1.52 2729 |   -1.42 2722 |  -32.44 2930 |  Mississippi Val.
2832  Danaeja Romero- Ah Sam    =  -2.95      222  |   -1.54 2742 |   -1.40 2712 |  -22.62 2719 |  Georgia St.
2833  Mireia Jurado             =  -2.95      207  |   -1.06 2427 |   -1.89 2867 |  -15.01 2403 |  Loyola Chicago
2834  Blessing Teamer           =  -2.96      105  |   -2.02 2885 |   -0.94 2426 |  -27.73 2849 |  Little Rock
2835  CHASE.THOMAS              =  -2.97      279  |   -2.02 2883 |   -0.95 2432 |  -12.35 2277 |  South Carolina St.
2836  Makylah Moore             =  -2.97      230  |   -0.91 2320 |   -2.06 2908 |  -25.52 2805 |  UMES
2837  Emerson Thompson          =  -2.97      215  |   -1.10 2456 |   -1.88 2865 |  -18.69 2587 |  Campbell
2838  Solene Jackson            =  -2.98      119  |   -2.36 2954 |   -0.62 2164 |  -22.22 2706 |  Jacksonville St.
2839  Phoena Dadson             =  -2.98      107  |   -1.73 2825 |   -1.25 2643 |  -35.46 2958 |  Stonehill
2840  Ahmani Klabunde           =  -2.99      166  |   -0.81 2241 |   -2.18 2935 |  -18.15 2558 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Zoe Newland               =  -3.00      250  |   -1.00 2383 |   -2.00 2896 |  -22.60 2718 |  Southeast Mo. St.
2842  Hana Abdel Aal            =  -3.02      144  |   -1.40 2669 |   -1.61 2798 |  -34.30 2949 |  Bellarmine
2843  Safiyah Sugapong          =  -3.02       94  |   -1.98 2877 |   -1.04 2498 |  -30.54 2900 |  Denver
2844  Jasmine Felton            =  -3.02      334  |   -0.90 2317 |   -2.12 2925 |  -15.18 2413 |  Campbell
2845  Keanna Coburn             =  -3.03      118  |   -1.64 2791 |   -1.39 2706 |  -34.39 2950 |  Mississippi Val.
2846  Kiyla Fowler              =  -3.04      157  |   -1.59 2768 |   -1.45 2735 |  -28.39 2857 |  Mount St. Mary's
2847  Sydney Postell            =  -3.04       81  |   -1.31 2601 |   -1.73 2830 |  -39.12 2978 |  Le Moyne
2848  Morgan Boyd               =  -3.05      132  |   -0.62 2056 |   -2.43 2968 |  -28.51 2860 |  McNeese
2849  Kalise Hill               =  -3.06      216  |   -1.06 2421 |   -2.00 2899 |  -27.51 2845 |  UMES
2850  Favour Anyaele            =  -3.06      182  |   -2.55 2971 |   -0.51 2061 |  -23.14 2733 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Nikki Stanic              =  -3.07      117  |   -1.51 2722 |   -1.56 2779 |  -31.37 2916 |  Houston Christian
2852  Jah'Nae Stevens           =  -3.08      100  |   -0.90 2310 |   -2.18 2936 |  -26.49 2827 |  Central Conn. St.
2853  Lauren Nelson             =  -3.08      125  |   -1.39 2657 |   -1.69 2819 |  -35.47 2959 |  Alcorn
2854  Ebere Egbirika            =  -3.08      138  |   -1.43 2684 |   -1.66 2810 |  -31.07 2907 |  Saint Peter's
2855  Grace Lanier              =  -3.09      270  |   -1.22 2545 |   -1.86 2863 |  -19.82 2635 |  Georgia St.
2856  Daniella Matus            =  -3.12      130  |   -1.16 2505 |   -1.95 2885 |  -20.54 2663 |  Delaware
2857  Taryn Thompson            =  -3.12      133  |   -2.19 2920 |   -0.93 2416 |  -23.90 2754 |  Gardner-Webb
2858  Payton Futch              =  -3.12      145  |   -2.05 2892 |   -1.07 2523 |  -22.45 2715 |  Little Rock
2859  Izabella Asp              =  -3.12      129  |   -1.13 2485 |   -1.99 2894 |  -16.22 2477 |  UMass Lowell
2860  Leah Bullard              =  -3.13      110  |   -2.00 2879 |   -1.13 2574 |  -31.22 2913 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Agatha Agba               =  -3.16      127  |   -1.59 2772 |   -1.57 2785 |  -33.00 2937 |  Wagner
2862  Valentina Vrcan           =  -3.16      228  |   -1.30 2590 |   -1.87 2864 |  -14.90 2400 |  Central Conn. St.
2863  Jada Landers              =  -3.18      179  |   -2.48 2968 |   -0.70 2229 |  -35.57 2960 |  Texas Southern
2864  Rosie Akot                =  -3.18      116  |   -2.12 2905 |   -1.06 2518 |  -35.30 2955 |  Long Beach St.
2865  Gabrielle Edo             =  -3.19      177  |   -1.75 2830 |   -1.44 2730 |  -35.28 2954 |  LSU New Orleans
2866  Dasia Hyams               =  -3.19      224  |   -1.74 2826 |   -1.46 2741 |  -27.27 2841 |  Houston Christian
2867  Laila Hankerson           =  -3.20      153  |   -2.28 2936 |   -0.92 2412 |  -17.61 2542 |  Colgate
2868  Makayla Legette           =  -3.20      220  |   -1.63 2790 |   -1.56 2781 |  -18.38 2568 |  Gardner-Webb
2869  Lamaria Estridge          =  -3.20      192  |   -0.65 2087 |   -2.56 2982 |  -24.11 2763 |  Saint Peter's
2870  Hannah Fields             =  -3.21      190  |   -2.64 2978 |   -0.56 2121 |  -29.55 2878 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Lucia Chico Fernandez     =  -3.21       87  |   -1.31 2602 |   -1.90 2868 |  -42.17 2995 |  Long Beach St.
2872  Avery Kelley              =  -3.21      285  |   -1.12 2478 |   -2.09 2916 |  -21.02 2677 |  Evansville
2873  Madison Holden            =  -3.22      245  |   -0.82 2245 |   -2.40 2965 |  -16.95 2502 |  Grambling
2874  Delaney Cooper            =  -3.22      138  |   -1.92 2862 |   -1.30 2667 |  -31.10 2909 |  Coppin St.
2875  Marianah Achol            =  -3.23      210  |   -2.09 2899 |   -1.14 2577 |  -39.42 2980 |  Texas Southern
2876  Somah Kamara              =  -3.24      282  |   -0.71 2154 |   -2.52 2980 |  -17.64 2543 |  Tennessee St.
2877  Nina Višnjevac            =  -3.24      166  |   -0.30 1749 |   -2.93 3000 |  -20.00 2646 |  American
2878  Raven LeXander            =  -3.24      149  |   -2.47 2965 |   -0.77 2319 |  -24.56 2777 |  Stetson
2879  Indiya Bowen              =  -3.26      248  |   -1.57 2755 |   -1.69 2817 |  -23.22 2736 |  Ark.-Pine Bluff
2880  Kennedy Coles             =  -3.26      148  |   -1.31 2597 |   -1.95 2884 |  -30.88 2906 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Bailey Burns              =  -3.27      174  |   -2.70 2982 |   -0.57 2129 |  -41.24 2988 |  Texas Southern
2882  Mia Smith                 =  -3.28      125  |   -0.93 2332 |   -2.35 2961 |  -29.18 2872 |  Lipscomb
2883  Camryn Golston            =  -3.28      191  |   -0.20 1672 |   -3.07 3002 |  -15.50 2428 |  South Alabama
2884  Jaida Cameron             =  -3.28      141  |   -1.53 2737 |   -1.75 2832 |  -30.64 2901 |  UMES
2885  Summer Davis              =  -3.28      225  |   -2.05 2889 |   -1.24 2637 |  -30.17 2894 |  Central Mich.
2886  Sophia Ross               =  -3.29       92  |   -1.87 2856 |   -1.41 2716 |  -29.55 2879 |  UNC Asheville
2887  Krystal Haddock           =  -3.29      192  |   -2.23 2926 |   -1.06 2516 |  -23.50 2741 |  Presbyterian
2888  Kailyn Berry              =  -3.30      164  |   -1.04 2411 |   -2.26 2950 |  -30.44 2897 |  Long Beach St.
2889  ADENA.WEBSTER             =  -3.30      269  |   -1.60 2775 |   -1.71 2824 |  -15.51 2429 |  South Carolina St.
2890  Reese Roggenburk          =  -3.32      193  |   -1.86 2854 |   -1.46 2739 |  -25.33 2795 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Sydney Huskey             =  -3.32       83  |   -1.57 2753 |   -1.75 2833 |  -41.38 2991 |  LIU
2892  Julieta Ceja              =  -3.32      260  |   -2.42 2959 |   -0.90 2402 |  -13.71 2339 |  South Alabama
2893  Karmen McDuffie           =  -3.32       88  |   -1.38 2655 |   -1.94 2880 |  -42.62 2997 |  Mount St. Mary's
2894  Kayla Lindsey             =  -3.33      195  |   -2.68 2981 |   -0.65 2191 |  -14.88 2398 |  ULM
2895  LaNicia Parker            =  -3.33      211  |   -2.13 2907 |   -1.20 2620 |  -19.60 2626 |  UNC Asheville
2896  Kristen Kelly             =  -3.34      254  |   -2.46 2964 |   -0.88 2389 |  -22.85 2725 |  Merrimack
2897  Jordan Brooks             =  -3.34      150  |   -1.83 2844 |   -1.52 2760 |  -24.11 2762 |  Gardner-Webb
2898  Avari Berry               =  -3.35      280  |   -1.45 2691 |   -1.90 2873 |  -20.27 2653 |  McNeese
2899  Joy Osigwe                =  -3.36      122  |   -1.12 2473 |   -2.24 2945 |  -25.46 2799 |  Fordham
2900  Breana Delaney            =  -3.37      187  |   -1.47 2708 |   -1.90 2869 |  -26.60 2831 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Neta Mayshar              =  -3.37      111  |   -1.67 2805 |   -1.70 2821 |  -18.79 2590 |  Vermont
2902  Annarose Tyre             =  -3.37      290  |   -0.57 2003 |   -2.81 2991 |  -17.57 2539 |  West Florida
2903  Elena Bertrand            =  -3.38      138  |   -2.13 2906 |   -1.24 2639 |  -22.81 2723 |  Lipscomb
2904  Marina Artero             =  -3.38      271  |   -2.02 2886 |   -1.36 2690 |  -22.00 2697 |  Evansville
2905  Vanessa Wimberly          =  -3.38      222  |   -1.68 2809 |   -1.71 2825 |  -22.42 2713 |  Alabama A&M
2906  Gaia Castelli             =  -3.38      198  |   -0.91 2321 |   -2.47 2973 |  -29.38 2876 |  Northern Ky.
2907  Taziya Harris             =  -3.41      140  |   -1.14 2489 |   -2.27 2952 |  -28.65 2863 |  Alabama A&M
2908  Sarah Hurley              =  -3.41      183  |   -0.74 2182 |   -2.67 2986 |  -13.99 2349 |  Cleveland St.
2909  Shania Nichols            =  -3.42      182  |   -1.44 2689 |   -1.98 2892 |  -18.71 2589 |  Kennesaw St.
2910  Iva Cholakoska            =  -3.43      200  |   -2.20 2924 |   -1.22 2628 |  -27.70 2847 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Nicora Patrick            =  -3.45      132  |   -1.96 2872 |   -1.49 2748 |  -22.43 2714 |  Central Conn. St.
2912  Amanda Baumgarte          =  -3.46      246  |   -1.66 2804 |   -1.80 2846 |  -12.26 2273 |  Manhattan
2913  Jade Campbell             =  -3.48      130  |   -1.93 2864 |   -1.55 2777 |  -36.69 2966 |  Niagara
2914  Yar Manyiel               =  -3.48      112  |   -2.44 2962 |   -1.04 2504 |  -33.93 2943 |  Southeast Mo. St.
2915  Anaja Hall                =  -3.49       93  |   -2.18 2917 |   -1.31 2673 |  -55.93 3008 |  Southern U.
2916  Maddy Tauro               =  -3.50       85  |   -2.33 2950 |   -1.16 2586 |  -45.58 3000 |  Cal Poly
2917  Nahia Esnaola             =  -3.51      132  |   -1.83 2843 |   -1.68 2815 |  -34.22 2946 |  Wagner
2918  Leigha Acoff              =  -3.52      126  |   -1.69 2812 |   -1.84 2855 |  -37.17 2968 |  Bellarmine
2919  Clara Glad                =  -3.52      293  |   -2.24 2928 |   -1.29 2663 |  -22.34 2710 |  Eastern Ill.
2920  Asia Keels                =  -3.53      172  |   -2.30 2940 |   -1.23 2629 |  -23.96 2756 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Tajenae Gooden            =  -3.54      238  |   -0.20 1669 |   -3.34 3005 |  -34.59 2952 |  LSU New Orleans
2922  Cadence Johnson           =  -3.58      119  |   -1.74 2827 |   -1.84 2858 |  -24.65 2781 |  UAlbany
2923  Dacarra Ward              =  -3.60      231  |   -1.46 2698 |   -2.14 2931 |  -25.30 2793 |  Southeast Mo. St.
2924  Sophia Priestley          =  -3.62      155  |   -2.34 2952 |   -1.28 2659 |  -31.92 2923 |  Wagner
2925  Shaniyah McCarthy         =  -3.64      127  |   -1.19 2518 |   -2.45 2971 |  -32.77 2932 |  Florida A&M
2926  Lenora Nkangwen           =  -3.66      119  |   -1.93 2867 |   -1.72 2829 |  -40.20 2984 |  Mount St. Mary's
2927  DeAvion Wilson            =  -3.66      284  |   -1.16 2501 |   -2.50 2977 |  -34.49 2951 |  Texas Southern
2928  Lillian Merow             =  -3.67       90  |   -0.82 2248 |   -2.85 2994 |  -50.92 3005 |  Southeastern La.
2929  Skylah Kemp               =  -3.67      197  |   -1.46 2702 |   -2.21 2943 |  -30.01 2891 |  Delaware St.
2930  Chloe Crawford            =  -3.68      134  |   -2.09 2897 |   -1.59 2790 |  -38.36 2975 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Michaela Bogans           =  -3.68      245  |   -3.24 3000 |   -0.44 2015 |  -37.94 2973 |  Texas Southern
2932  Ja'la Douglas             =  -3.69      203  |   -1.44 2686 |   -2.25 2948 |  -30.67 2902 |  Mississippi Val.
2933  Abigail Shoff             =  -3.69      228  |   -1.70 2817 |   -1.99 2895 |  -17.00 2503 |  Saint Mary's (CA)
2934  Katie Leonard             =  -3.70      168  |   -1.34 2620 |   -2.36 2962 |  -20.84 2670 |  Cornell
2935  Keona McGee               =  -3.71      255  |   -1.19 2521 |   -2.52 2979 |  -24.38 2773 |  Chicago St.
2936  Sophie Locatelli          =  -3.72      286  |   -3.07 2994 |   -0.65 2186 |  -19.71 2629 |  Stetson
2937  Keelie Kronberger         =  -3.72      214  |   -1.38 2649 |   -2.34 2959 |  -25.69 2810 |  Oral Roberts
2938  Zainab Olalekan           =  -3.73      128  |   -1.64 2796 |   -2.08 2913 |  -17.08 2506 |  UTEP
2939  Corynne Hauser            =  -3.74      156  |   -1.13 2480 |   -2.62 2984 |  -18.69 2588 |  Kent St.
2940  Molly Masingale           =  -3.74      270  |   -2.16 2914 |   -1.58 2789 |  -15.55 2432 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jamie Kent                =  -3.75      249  |   -1.57 2758 |   -2.18 2933 |  -23.77 2752 |  Merrimack
2942  Aunyai' Deere             =  -3.75      231  |   -1.97 2875 |   -1.78 2836 |  -24.50 2776 |  Chicago St.
2943  Natalie Barnes            =  -3.79      158  |   -1.72 2821 |   -2.07 2909 |  -26.80 2834 |  Samford
2944  Triniti Ralston           =  -3.80      138  |   -2.37 2956 |   -1.43 2726 |  -37.17 2969 |  Bellarmine
2945  Jayden Scott              =  -3.83      280  |   -1.49 2715 |   -2.34 2958 |  -22.30 2708 |  Evansville
2946  Sierra Chambers           =  -3.83      248  |   -1.69 2816 |   -2.14 2930 |  -17.27 2521 |  Nevada
2947  Zaria Hurston             =  -3.86      177  |   -2.33 2951 |   -1.53 2768 |  -41.89 2992 |  Southern U.
2948  Maya McCorkle             =  -3.88      190  |   -2.56 2972 |   -1.33 2677 |  -31.14 2910 |  Delaware St.
2949  Nihoa Dunn                =  -3.90      247  |   -1.12 2476 |   -2.78 2990 |  -20.42 2659 |  Portland St.
2950  Mackenzie Joseph          =  -3.92      111  |   -2.84 2987 |   -1.08 2530 |  -44.68 2999 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Zara Sestan               =  -3.94      289  |   -2.77 2984 |   -1.17 2587 |  -22.83 2724 |  Charleston So.
2952  Joi Williams              =  -3.98      226  |   -3.18 2999 |   -0.80 2331 |  -25.50 2802 |  Merrimack
2953  Gianna Ericksen           =  -3.98      179  |   -2.84 2986 |   -1.14 2578 |  -39.54 2981 |  LSU New Orleans
2954  Jazlyn Johnson            =  -4.03       84  |   -1.80 2834 |   -2.24 2944 |  -50.11 3004 |  Alcorn
2955  Janai Jordan              =  -4.07      217  |   -2.23 2927 |   -1.84 2854 |  -22.50 2717 |  West Florida
2956  Alyssa Febres             =  -4.07      195  |   -1.93 2866 |   -2.13 2928 |  -25.62 2807 |  Presbyterian
2957  Dzenifera Rieksta         =  -4.07      175  |   -2.28 2937 |   -1.79 2843 |  -33.60 2941 |  Northern Ky.
2958  Chrishunti Walker         =  -4.09       88  |   -2.15 2911 |   -1.93 2878 |  -49.26 3003 |  Alcorn
2959  Mazzy O'Brien             =  -4.09      177  |   -2.90 2989 |   -1.19 2611 |  -28.70 2864 |  Chicago St.
2960  Shiriah Harris            =  -4.19      138  |   -2.31 2942 |   -1.88 2866 |  -27.41 2842 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Niah Rhodes               =  -4.20      203  |   -0.39 1834 |   -3.81 3007 |  -26.04 2823 |  Florida A&M
2962  Alivia Landy              =  -4.21      166  |   -3.27 3002 |   -0.94 2428 |  -32.31 2927 |  Wagner
2963  Rylee Sagester            =  -4.22      220  |   -1.14 2490 |   -3.08 3003 |  -25.51 2803 |  Wright St.
2964  Becca Milon               =  -4.23      172  |   -1.75 2829 |   -2.49 2974 |  -29.73 2883 |  Northwestern St.
2965  Alisha Nunley             =  -4.24      174  |   -3.07 2993 |   -1.18 2596 |  -42.48 2996 |  Southern U.
2966  Genesis Schneeberg        =  -4.30      214  |   -2.12 2904 |   -2.18 2938 |  -23.15 2734 |  Campbell
2967  Kara Bartels              =  -4.32      163  |   -3.06 2992 |   -1.26 2647 |  -38.88 2977 |  Central Mich.
2968  Jailenn Green             =  -4.32      178  |   -2.14 2908 |   -2.18 2939 |  -37.51 2970 |  Central Mich.
2969  Coumba Keita              =  -4.37      129  |   -3.46 3005 |   -0.90 2403 |  -42.00 2993 |  Bellarmine
2970  Noelle Hubert             =  -4.38      221  |   -2.41 2958 |   -1.96 2889 |  -31.23 2914 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Kayce Hyman               =  -4.41      161  |   -2.32 2948 |   -2.08 2912 |  -37.59 2972 |  Bellarmine
2972  Skye Pepp                 =  -4.42      217  |   -1.94 2869 |   -2.47 2972 |  -30.51 2899 |  Delaware St.
2973  Jayla Cornelius           =  -4.43      235  |   -2.48 2967 |   -1.95 2886 |  -41.34 2990 |  Texas Southern
2974  Maja Dilen                =  -4.44      144  |   -2.16 2912 |   -2.28 2953 |  -32.67 2931 |  Wright St.
2975  Taylor Crawford           =  -4.47       93  |   -1.64 2794 |   -2.83 2992 |  -45.78 3001 |  Mississippi Val.
2976  Kaiden Kreinhagen         =  -4.47      291  |   -2.29 2938 |   -2.18 2937 |  -23.02 2731 |  Evansville
2977  Jalyn Moore               =  -4.50      244  |   -2.10 2901 |   -2.40 2966 |  -29.05 2869 |  Niagara
2978  Destinie Gordon           =  -4.51      247  |   -1.83 2848 |   -2.67 2987 |  -34.21 2945 |  LSU New Orleans
2979  Sydnei Marshall           =  -4.56      271  |   -1.92 2861 |   -2.64 2985 |  -30.07 2893 |  Mississippi Val.
2980  Sophia Edwin              =  -4.61      274  |   -2.62 2975 |   -1.99 2893 |  -32.86 2934 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Valentina Saric           =  -4.64      203  |   -3.11 2997 |   -1.53 2771 |  -32.97 2935 |  Mount St. Mary's
2982  Bray'ana Miles            =  -4.72      320  |   -2.36 2953 |   -2.36 2963 |  -26.95 2835 |  Coppin St.
2983  Kenya Ramsey              =  -4.72       98  |   -2.62 2974 |   -2.10 2922 |  -55.36 3007 |  Morgan St.
2984  Sami Mancini              =  -4.74      193  |   -2.25 2931 |   -2.49 2976 |  -33.40 2939 |  Utah St.
2985  Courtney Swider           =  -4.75      175  |   -2.32 2945 |   -2.43 2969 |  -25.78 2815 |  Wofford
2986  Lauren Cummings           =  -4.76      189  |   -2.63 2976 |   -2.13 2926 |  -33.58 2940 |  Charleston So.
2987  Violeta Rojas             =  -4.80      182  |   -2.67 2980 |   -2.13 2927 |  -36.02 2961 |  Niagara
2988  Eva Andrews               =  -4.80      191  |   -2.26 2933 |   -2.54 2981 |  -34.03 2944 |  Mount St. Mary's
2989  Micah Cooper              =  -4.83      182  |   -0.78 2215 |   -4.05 3008 |  -38.14 2974 |  Southeastern La.
2990  Bryana Block              =  -4.87      295  |   -3.13 2998 |   -1.74 2831 |  -29.31 2874 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Sierra Patricio           =  -4.87      222  |   -2.84 2988 |   -2.02 2903 |  -30.21 2895 |  Saint Peter's
2992  Alana Powell              =  -4.88      217  |   -2.27 2935 |   -2.61 2983 |  -32.41 2928 |  Mount St. Mary's
2993  Jillian Dingler           =  -4.92      302  |   -3.26 3001 |   -1.65 2808 |  -18.11 2555 |  Central Conn. St.
2994  Sofia Ekh                 =  -4.92      284  |   -2.43 2960 |   -2.49 2975 |  -25.65 2809 |  Charleston So.
2995  Jada Morgan               =  -4.92      116  |   -2.77 2983 |   -2.16 2932 |  -46.04 3002 |  Alcorn
2996  Saray White               =  -4.96      124  |   -1.34 2621 |   -3.62 3006 |  -36.17 2962 |  CSUN
2997  Rhian Comery              =  -5.13      249  |   -1.81 2841 |   -3.32 3004 |  -36.22 2964 |  LSU New Orleans
2998  Victoria Morris           =  -5.17      314  |   -2.91 2990 |   -2.25 2947 |  -30.01 2890 |  N.C. Central
2999  Shrouq Amer               =  -5.19      265  |   -2.26 2932 |   -2.93 2999 |  -32.00 2924 |  N.C. Central
3000  Ixana Winters             =  -5.23      292  |   -2.47 2966 |   -2.75 2988 |  -29.91 2888 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Eboni Clay                =  -5.52      244  |   -3.88 3008 |   -1.65 2804 |  -35.32 2956 |  N.C. Central
3002  Mia Carter                =  -5.75      217  |   -3.37 3004 |   -2.37 2964 |  -31.42 2918 |  Chicago St.
3003  Marisa Gant               =  -5.92      227  |   -3.08 2995 |   -2.84 2993 |  -32.41 2929 |  Chicago St.
3004  Joyce Mulumba             =  -5.93      172  |   -2.98 2991 |   -2.94 3001 |  -42.08 2994 |  Mississippi Val.
3005  Chardae Rumph             =  -5.98      120  |   -3.08 2996 |   -2.90 2998 |  -54.76 3006 |  Morgan St.
3006  Grace Strickland          =  -6.07      232  |   -3.67 3007 |   -2.40 2967 |  -43.81 2998 |  Texas Southern
3007  Jisca Bila                =  -6.18      189  |   -3.31 3003 |   -2.87 2995 |  -40.36 2985 |  Niagara
3008  Lana Beslic               =  -6.45      178  |   -3.57 3006 |   -2.88 2997 |  -40.17 2983 |  Wagner
```
