# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-28. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 28 Monday, 2240 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.34      507  |   +6.32    2 |   +4.02    8 |  +50.06    2 |  LSU
   2  Jada Williams             = +10.02      500  |   +5.60    8 |   +4.43    2 |  +49.99    3 |  LSU
   3  JuJu Watkins              =  +9.26      472  |   +4.48   32 |   +4.77    1 |  +30.34  116 |  Southern California
   4  Tessa Johnson             =  +9.14      467  |   +6.63    1 |   +2.51  121 |  +34.85   69 |  South Carolina
   5  Olivia Olson              =  +9.02      378  |   +5.20   14 |   +3.82   15 |  +43.91   15 |  Michigan
   6  Aubrey Galvan             =  +9.00      475  |   +6.31    3 |   +2.69   98 |  +38.34   39 |  Vanderbilt
   7  Syla Swords               =  +8.74      387  |   +5.06   16 |   +3.68   17 |  +42.80   20 |  Michigan
   8  Breya Cunningham          =  +8.67      379  |   +6.22    4 |   +2.45  131 |  +41.42   26 |  Texas
   9  Saniyah Hall              =  +8.48      414  |   +4.56   28 |   +3.92   13 |  +32.09   95 |  Southern California
  10  Ajsa Sivka                =  +8.46      374  |   +4.86   19 |   +3.60   21 |  +41.66   25 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jenica Lewis              =  +8.34      427  |   +5.59    9 |   +2.75   88 |  +24.99  225 |  Notre Dame
  12  Jayda Clark               =  +8.33      441  |   +5.06   15 |   +3.27   39 |  +37.30   48 |  Texas
  13  Zamareya Jones            =  +8.30      418  |   +5.22   13 |   +3.07   51 |  +34.76   71 |  Louisville
  14  Te'Yala Delfosse          =  +8.27      369  |   +4.85   20 |   +3.42   27 |  +42.55   21 |  Michigan
  15  Grace Knox                =  +8.13      390  |   +4.16   45 |   +3.97   10 |  +51.86    1 |  LSU
  16  Joyce Edwards             =  +7.96      408  |   +6.12    6 |   +1.85  300 |  +35.42   63 |  South Carolina
  17  Agot Makeer               =  +7.92      407  |   +6.10    7 |   +1.82  303 |  +33.02   85 |  South Carolina
  18  Sarah Strong              =  +7.83      494  |   +4.47   33 |   +3.36   31 |  +15.46  491 |  UConn
  19  Tajianna Roberts          =  +7.83      456  |   +4.89   18 |   +2.94   57 |  +32.57   92 |  Louisville
  20  Yuting Deng               =  +7.78      375  |   +6.20    5 |   +1.57  395 |  +28.74  150 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Mikayla Blakes            =  +7.64      493  |   +4.27   42 |   +3.37   29 |  +35.39   64 |  Vanderbilt
  22  Dallas Loughridge         =  +7.62      305  |   +5.34   11 |   +2.27  173 |  +44.10   13 |  Michigan
  23  Bryanna Preston           =  +7.55      379  |   +4.72   24 |   +2.83   75 |  +35.72   59 |  Texas
  24  Kendall Dudley            =  +7.49      330  |   +4.58   27 |   +2.91   61 |  +42.98   19 |  Michigan
  25  Madison Booker            =  +7.35      493  |   +4.98   17 |   +2.37  147 |  +33.45   81 |  Texas
  26  Chloe Kitts               =  +7.32      347  |   +4.07   51 |   +3.24   43 |  +35.53   60 |  South Carolina
  27  Clara Strack              =  +7.31      339  |   +3.33  109 |   +3.98    9 |  +42.31   22 |  Kentucky
  28  Jerzy Robinson            =  +7.24      321  |   +4.35   38 |   +2.89   66 |  +35.81   57 |  South Carolina
  29  Gabby Minus               =  +7.14      345  |   +4.21   43 |   +2.93   58 |  +34.94   68 |  Tennessee
  30  Donovyn Hunter            =  +7.10      402  |   +3.60   85 |   +3.51   25 |  +21.31  308 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Hannah Hidalgo            =  +6.99      534  |   +4.75   23 |   +2.24  180 |  +21.54  302 |  Notre Dame
  32  Avery Howell              =  +6.98      357  |   +4.80   22 |   +2.18  193 |  +33.58   80 |  Washington
  33  Imari Berry               =  +6.97      380  |   +4.60   26 |   +2.37  148 |  +36.04   53 |  Louisville
  34  Jovana Popovic            =  +6.93      495  |   +4.00   56 |   +2.93   59 |  +13.59  561 |  UConn
  35  Jaloni Cambridge          =  +6.92      431  |   +5.26   12 |   +1.66  364 |  +26.16  203 |  Ohio St.
  36  Samyha Suffren            =  +6.90      393  |   +4.29   39 |   +2.61  104 |  +31.57  104 |  Virginia Tech
  37  Jadyn Wooten              =  +6.89      429  |   +4.51   31 |   +2.38  145 |  +32.75   88 |  TCU
  38  Kennedy Smith             =  +6.84      433  |   +3.77   65 |   +3.07   50 |  +28.10  158 |  Southern California
  39  Elif Istanbulluoglu       =  +6.78      327  |   +2.90  162 |   +3.88   14 |  +35.92   55 |  Louisville
  40  Laci Steele               =  +6.77      279  |   +2.39  255 |   +4.39    3 |  +33.01   86 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Gal Raviv                 =  +6.69      534  |   +3.47   93 |   +3.22   45 |  +25.21  224 |  Miami (FL)
  42  Jazzy Davidson            =  +6.67      458  |   +4.38   36 |   +2.29  171 |  +28.10  157 |  Southern California
  43  Grace Grocholski          =  +6.65      403  |   +3.67   77 |   +2.98   56 |  +29.75  127 |  Minnesota
  44  Kathy-Emma Otto           =  +6.63      263  |   +3.02  143 |   +3.62   20 |  +35.52   61 |  Michigan St.
  45  MiLaysia Fulwiley         =  +6.63      365  |   +3.37  102 |   +3.26   40 |  +47.12    6 |  LSU
  46  Tianna Thompson           =  +6.56      341  |   +4.16   46 |   +2.40  138 |  +35.46   62 |  Baylor
  47  Gretchen Dolan            =  +6.49      327  |   +4.17   44 |   +2.32  158 |  +41.76   24 |  Illinois
  48  Taissa Queiroz            =  +6.48      308  |   +3.20  125 |   +3.28   38 |  +27.52  170 |  North Carolina
  49  Riley Nelson              =  +6.47      292  |   +2.16  313 |   +4.31    4 |  +20.43  337 |  Duke
  50  Destiny Jackson           =  +6.47      266  |   +3.69   72 |   +2.78   82 |  +47.21    5 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Aaliyah Crump             =  +6.45      337  |   +3.13  135 |   +3.33   35 |  +18.14  412 |  Duke
  52  Kate Koval                =  +6.45      366  |   +4.03   55 |   +2.42  133 |  +31.81   98 |  Baylor
  53  LeeLee Bell               =  +6.44      387  |   +3.19  127 |   +3.25   41 |  +28.90  148 |  Oklahoma
  54  Addy Nyemchek             =  +6.32      396  |   +4.04   52 |   +2.28  172 |  +25.70  215 |  Indiana
  55  Berry Wallace             =  +6.32      296  |   +5.50   10 |   +0.81  865 |  +40.65   28 |  Illinois
  56  Sienna Betts              =  +6.30      355  |   +2.33  270 |   +3.97   11 |  +21.01  319 |  UCLA
  57  Sayvia Sellers            =  +6.29      352  |   +4.52   30 |   +1.77  319 |  +33.07   84 |  Washington
  58  Britt Prince              =  +6.28      336  |   +3.67   76 |   +2.61  105 |  +34.97   67 |  Nebraska
  59  Liv McGill                =  +6.23      367  |   +4.29   41 |   +1.94  265 |  +27.02  178 |  Oklahoma St.
  60  Ahnay Adams               =  +6.21      463  |   +3.61   84 |   +2.60  107 |  +26.59  188 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Zya Vann                  =  +6.21      363  |   +3.62   83 |   +2.59  108 |  +35.07   66 |  Texas
  62  Alana Obianozie           =  +6.19      336  |   +2.94  153 |   +3.24   42 |  +25.82  212 |  Louisiana Tech
  63  Kaylene Smikle            =  +6.18      411  |   +3.99   58 |   +2.20  184 |  +30.10  119 |  Tennessee
  64  Tilda Trygger             =  +6.14      307  |   +3.47   92 |   +2.67  101 |  +34.65   73 |  Washington
  65  Leila Wells               =  +6.10      426  |   +3.53   87 |   +2.58  110 |  +29.37  137 |  Virginia Tech
  66  Mackenly Randolph         =  +6.09      306  |   +4.82   21 |   +1.27  532 |  +33.76   79 |  Louisville
  67  Amarachi Kimpson          =  +6.08      471  |   +3.15  134 |   +2.93   60 |  +25.85  210 |  Miami (FL)
  68  Trinity Turner            =  +6.06      420  |   +4.46   34 |   +1.61  382 |  +29.04  144 |  Baylor
  69  Diana Collins             =  +6.05      331  |   +2.57  216 |   +3.49   26 |  +38.65   36 |  Kentucky
  70  Milou van Vliet           =  +6.03      238  |   +3.63   81 |   +2.40  139 |  +26.82  182 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Kate Harpring             =  +6.01      423  |   +3.52   89 |   +2.49  126 |  +19.94  350 |  North Carolina
  72  Anovia Sheals             =  +6.00      473  |   +3.24  120 |   +2.76   87 |  +13.32  573 |  George Mason
  73  Sahara Williams           =  +5.98      431  |   +3.18  129 |   +2.80   79 |  +27.73  164 |  Oklahoma
  74  Alayna West               =  +5.94      400  |   +3.23  121 |   +2.71   93 |  +32.59   91 |  Alabama
  75  KK Arnold                 =  +5.93      427  |   +3.25  118 |   +2.69   99 |  +14.43  530 |  UConn
  76  ZaKiyah Johnson           =  +5.92      378  |   +3.15  132 |   +2.77   86 |  +49.43    4 |  LSU
  77  Taylor Stremlow           =  +5.90      277  |   +3.99   57 |   +1.91  278 |  +28.68  152 |  Iowa
  78  Emely Rodriguez           =  +5.90      335  |   +1.71  445 |   +4.19    6 |  +19.09  375 |  Syracuse
  79  Alicia Tournebize         =  +5.87      179  |   +2.49  239 |   +3.38   28 |  +46.02    9 |  South Carolina
  80  Clara Bielefeld           =  +5.86      285  |   +2.34  267 |   +3.52   23 |  +36.34   51 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Ashlynn Shade             =  +5.85      433  |   +4.52   29 |   +1.33  502 |  +13.96  549 |  UConn
  82  Chazadi Wright            =  +5.82      421  |   +3.41   99 |   +2.41  136 |  +23.88  246 |  Iowa
  83  Jordyn Jackson            =  +5.82      244  |   +3.69   71 |   +2.13  216 |  +31.70  101 |  Maryland
  84  Asia Boone                =  +5.82      356  |   +3.25  117 |   +2.57  113 |  +37.77   45 |  Kentucky
  85  Monique Bobongie          =  +5.74      333  |   +2.85  172 |   +2.89   65 |  +31.61  103 |  Michigan St.
  86  Addi Mack                 =  +5.74      365  |   +2.96  149 |   +2.78   85 |  +23.88  245 |  Maryland
  87  Brooklyn Stewart          =  +5.72      328  |   +3.22  122 |   +2.50  124 |  +31.05  108 |  Oklahoma
  88  Jada Eads                 =  +5.69      365  |   +3.17  130 |   +2.52  117 |  +27.53  168 |  Tennessee
  89  Amiah Hargrove            =  +5.69      250  |   +1.56  512 |   +4.12    7 |  +38.47   37 |  Nebraska
  90  Kennedy Blair             =  +5.68      387  |   +3.54   86 |   +2.14  213 |  +29.29  141 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Laila Hull                =  +5.67      286  |   +3.35  106 |   +2.32  160 |  +26.90  179 |  North Carolina
  92  Allison Weidner           =  +5.67      236  |   +2.93  157 |   +2.74   91 |  +39.07   35 |  Nebraska
  93  Natalie Potts             =  +5.60      257  |   +3.77   66 |   +1.84  301 |  +37.43   47 |  Nebraska
  94  Kylee Kitts               =  +5.60      358  |   +3.87   63 |   +1.73  343 |  +26.80  183 |  Ohio St.
  95  Tara Daye                 =  +5.56      425  |   +3.75   68 |   +1.82  304 |  +26.64  185 |  Rutgers
  96  Zahirah Walton            =  +5.50      376  |   +2.80  181 |   +2.71   96 |  +20.06  346 |  West Virginia
  97  Laila Reynolds            =  +5.49      345  |   +2.17  307 |   +3.32   36 |  +43.46   17 |  LSU
  98  Jordan Lee                =  +5.48      446  |   +2.93  159 |   +2.55  114 |  +30.03  122 |  South Carolina
  99  McKenna Woliczko          =  +5.48      335  |   +4.65   25 |   +0.82  857 |  +27.38  173 |  Iowa
 100  Amari Whiting             =  +5.45      321  |   +1.80  423 |   +3.65   19 |  +26.27  200 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Toby Fournier             =  +5.43      299  |   +2.21  291 |   +3.22   46 |  +17.13  443 |  Duke
 102  Fadima Tall               =  +5.43      409  |   +3.96   61 |   +1.47  442 |  +12.31  613 |  Princeton
 103  Jacy Abii                 =  +5.41      436  |   +3.97   60 |   +1.44  451 |  +21.37  306 |  Notre Dame
 104  Natalie Kussow            =  +5.41      394  |   +4.39   35 |   +1.02  704 |  +28.50  153 |  Minnesota
 105  Ashlyn Watkins            =  +5.35      303  |   +2.55  222 |   +2.80   80 |  +32.31   93 |  South Carolina
 106  Ava Heiden                =  +5.35      316  |   +1.98  366 |   +3.36   30 |  +26.76  184 |  Iowa
 107  Maddie Webber             =  +5.31      300  |   +3.31  110 |   +2.00  250 |  +39.53   32 |  Illinois
 108  Tamar Singer              =  +5.30      507  |   +1.60  500 |   +3.70   16 |  +25.72  214 |  Butler
 109  Sophia Vital              =  +5.30      424  |   +3.00  145 |   +2.30  167 |  +19.75  353 |  Rhode Island
 110  Devin Coppinger           =  +5.29      356  |   +4.04   53 |   +1.24  557 |  +30.76  110 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Favour Nwaedozi           =  +5.26      354  |   +3.25  114 |   +2.01  247 |  +26.88  180 |  Mississippi St.
 112  Zakiya Stephenson         =  +5.23      413  |   +2.32  272 |   +2.91   63 |  +17.57  427 |  James Madison
 113  Libby Fandel              =  +5.15      459  |   +3.48   91 |   +1.68  360 |  +11.51  645 |  Kansas
 114  Lizzy Spaight             =  +5.15      164  |   +2.83  174 |   +2.32  159 |  +44.07   14 |  Texas
 115  Lena Girardi              =  +5.14      393  |   +2.85  171 |   +2.29  169 |  +18.64  397 |  Utah
 116  Solè Williams             =  +5.14      384  |   +3.70   70 |   +1.44  455 |  +18.63  398 |  Florida St.
 117  Courtney Ogden            =  +5.12      246  |   +1.46  571 |   +3.66   18 |  +40.59   29 |  Michigan
 118  Gia Cooke                 =  +5.12      409  |   +3.77   64 |   +1.35  494 |  +19.01  380 |  West Virginia
 119  Theryn Hallock            =  +5.12      277  |   +2.45  245 |   +2.67  102 |  +31.78   99 |  Michigan St.
 120  McKinna Brackens          =  +5.12      420  |   +3.65   80 |   +1.47  440 |  +24.42  234 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Uche Izoje                =  +5.10      410  |   +2.28  277 |   +2.81   77 |  +16.21  471 |  Syracuse
 122  Kate Sears                =  +5.09      382  |   +3.51   90 |   +1.58  390 |  +28.99  146 |  Virginia Tech
 123  Lanie Grant               =  +5.07      375  |   +3.98   59 |   +1.08  661 |  +29.31  138 |  TCU
 124  Talaysia Cooper           =  +5.05      385  |   +1.51  544 |   +3.54   22 |  +25.29  223 |  Ole Miss
 125  Shaila Nde                =  +5.04      427  |   +2.65  203 |   +2.39  142 |  +19.18  370 |  Kansas St.
 126  Maya Makalusky            =  +5.03      324  |   +3.02  142 |   +2.01  246 |  +27.66  166 |  Indiana
 127  Daniela Abies             =  +5.03      399  |   +3.36  105 |   +1.67  362 |  +21.45  305 |  St. John's (NY)
 128  Jade Tillman              =  +5.01      290  |   +3.27  112 |   +1.75  334 |  +28.84  149 |  Ole Miss
 129  Karlee White              =  +5.01      417  |   +3.66   78 |   +1.35  493 |   +6.23  977 |  Harvard
 130  Kailey Woolston           =  +4.99      411  |   +2.84  173 |   +2.15  208 |  +20.79  327 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jessie-May Hall           =  +4.97      304  |   +4.29   40 |   +0.68  983 |  +29.94  124 |  TCU
 132  Blanca Quinonez           =  +4.96      349  |   +1.88  400 |   +3.08   49 |  +13.68  557 |  UConn
 133  Naomi White               =  +4.95      372  |   +2.90  161 |   +2.05  233 |  +26.05  205 |  Tennessee
 134  Aaliyah Guyton            =  +4.94      304  |   +4.36   37 |   +0.58 1060 |  +37.77   46 |  Illinois
 135  Aaliyah Chavez            =  +4.94      390  |   +2.20  294 |   +2.75   89 |  +22.11  289 |  Oklahoma
 136  KK Bransford              =  +4.93      351  |   +2.46  242 |   +2.47  130 |  +18.40  405 |  UCLA
 137  Savannah Swords           =  +4.91      310  |   +3.52   88 |   +1.39  477 |  +34.79   70 |  Kentucky
 138  Claire Johnson            =  +4.90      364  |   +2.96  150 |   +1.95  263 |  +19.39  362 |  Murray St.
 139  Sara Sambolic             =  +4.90      200  |   +2.73  192 |   +2.17  197 |  +35.88   56 |  Michigan St.
 140  Mia Woolfolk              =  +4.88      386  |   +2.87  167 |   +2.00  249 |  +33.98   78 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Audi Crooks               =  +4.82      368  |   +2.94  155 |   +1.88  288 |  +24.22  237 |  Oklahoma St.
 142  Kennedy Simpson           =  +4.79      248  |   +2.63  206 |   +2.16  205 |  +29.57  132 |  Tulane
 143  Jessica Dimaro            =  +4.79      260  |   +1.78  429 |   +3.02   53 |  +30.44  113 |  Virginia Tech
 144  Lety Vasconcelos          =  +4.77      205  |   +1.55  523 |   +3.23   44 |  +45.26   10 |  Illinois
 145  Jasmine Brown-Hagger      =  +4.76      296  |   +1.98  365 |   +2.78   84 |  +39.54   31 |  Illinois
 146  Delaney Thomas            =  +4.76      294  |   +2.34  269 |   +2.42  134 |  +16.01  477 |  Duke
 147  Anna Minaeva              =  +4.75      255  |   +2.49  237 |   +2.25  177 |  +46.17    8 |  LSU
 148  Kennedie Shuler           =  +4.72      392  |   +2.76  188 |   +1.96  259 |  +10.01  722 |  Oregon St.
 149  Reese Beaty               =  +4.72      416  |   +3.08  139 |   +1.63  373 |  +23.75  249 |  Mississippi St.
 150  Aniya Trent               =  +4.68      360  |   +2.89  164 |   +1.80  311 |  +28.73  151 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Ava Watson                =  +4.66      400  |   +2.51  230 |   +2.15  212 |  +22.56  278 |  Ohio St.
 152  Clara Silva               =  +4.65      376  |   +2.63  207 |   +2.02  245 |  +29.54  133 |  TCU
 153  Diawna Carter-Hartley     =  +4.64      294  |   +2.73  190 |   +1.91  276 |  +13.14  581 |  Xavier
 154  Kymora Johnson            =  +4.64      517  |   +4.08   50 |   +0.56 1074 |  +12.38  609 |  Virginia
 155  Me'Arah O'Neal            =  +4.63      321  |   +1.92  388 |   +2.71   94 |  +38.02   42 |  Kentucky
 156  Naomi Jones               =  +4.63      310  |   +3.03  141 |   +1.59  384 |  +30.19  117 |  Alabama
 157  Gianna Corbitt            =  +4.61      344  |   +1.76  433 |   +2.86   70 |  +25.31  222 |  Miami (FL)
 158  Jess-Mine Zodia           =  +4.58      305  |   +2.20  292 |   +2.38  143 |  +26.85  181 |  Miami (FL)
 159  Gisella Maul              =  +4.57      353  |   +2.70  196 |   +1.86  294 |  +20.91  322 |  California
 160  Skye Belker               =  +4.54      402  |   +1.65  473 |   +2.89   67 |  +11.58  642 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Alex-Anne Bessette        =  +4.52      241  |   +3.25  116 |   +1.27  531 |  +23.06  266 |  Iowa St.
 162  Mia Pauldo                =  +4.52      510  |   +3.37  104 |   +1.16  609 |  +22.73  273 |  Rutgers
 163  Lola Lampley              =  +4.52      235  |   +2.09  329 |   +2.43  132 |  +46.49    7 |  LSU
 164  Sara Okeke                =  +4.52      315  |   +4.09   49 |   +0.43 1180 |  +30.16  118 |  Southern California
 165  Bri McDaniel              =  +4.51      287  |   +1.99  360 |   +2.51  122 |  +19.68  355 |  Maryland
 166  Rashunda Jones            =  +4.49      432  |   +2.61  211 |   +1.89  287 |  +23.14  263 |  Arizona St.
 167  Ashley Sofilkanich        =  +4.45      207  |   +2.05  344 |   +2.40  137 |  +43.08   18 |  Michigan
 168  Tzoana Tampakou           =  +4.45      261  |   +1.96  373 |   +2.49  127 |  +23.10  264 |  Kansas St.
 169  Aaliyah Moore             =  +4.45      283  |   +2.34  268 |   +2.11  217 |  +26.15  204 |  Tennessee
 170  Gina Garcia               =  +4.44      432  |   +3.06  140 |   +1.38  486 |  +18.17  410 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Desiree Wooten            =  +4.40      485  |   +2.51  234 |   +1.90  282 |  +12.55  606 |  NC State
 172  Kennedy Fauntleroy        =  +4.40      386  |   +2.98  147 |   +1.43  460 |  +24.02  240 |  Tennessee
 173  Brooklyn Meyer            =  +4.38      327  |   +3.66   79 |   +0.72  950 |   +6.97  918 |  South Dakota St.
 174  Judit Valero              =  +4.37      406  |   +1.02  792 |   +3.35   33 |  +26.52  191 |  Butler
 175  Mykelle Richards          =  +4.36      215  |   +1.37  617 |   +2.99   54 |  +35.33   65 |  Alabama
 176  Hannah Chicken            =  +4.35      335  |   +2.53  226 |   +1.81  305 |  +17.92  416 |  Illinois St.
 177  Cassie Gallagher          =  +4.34      427  |   +2.54  224 |   +1.80  309 |   +9.75  740 |  Marshall
 178  Madison Francis           =  +4.34      396  |   +3.62   82 |   +0.72  952 |  +23.75  250 |  Mississippi St.
 179  Madison Morson            =  +4.33      340  |   +1.00  806 |   +3.33   34 |  +23.43  257 |  Arizona St.
 180  Tori Oehrlein             =  +4.33      254  |   +3.94   62 |   +0.39 1224 |  +30.44  114 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Timea Gardiner            =  +4.33      324  |   +2.65  202 |   +1.67  361 |  +19.25  367 |  UCLA
 182  Autumn Fleary             =  +4.32      311  |   +2.37  258 |   +1.95  261 |  +14.50  527 |  Duke
 183  Nunu Agara                =  +4.32      330  |   +1.41  594 |   +2.91   64 |  +21.21  311 |  Maryland
 184  Ayla McDowell             =  +4.32      121  |   +2.12  319 |   +2.20  185 |  +44.21   12 |  South Carolina
 185  Mackenzie Nelson          =  +4.29      446  |   +0.06 1505 |   +4.23    5 |  +19.10  374 |  Clemson
 186  Isimenme Ozzy-Momodu      =  +4.28      242  |   +2.87  166 |   +1.41  468 |  +29.89  125 |  Oklahoma
 187  Shay Bollin               =  +4.28      238  |   +2.24  284 |   +2.04  237 |  +29.40  136 |  Wisconsin
 188  Ari Long                  =  +4.27      455  |   +2.52  228 |   +1.75  327 |  +14.76  515 |  Oregon
 189  Jordan Marshall           =  +4.27      367  |   +1.49  553 |   +2.78   81 |  +21.06  317 |  Louisiana Tech
 190  Chyra Evans               =  +4.26      337  |   +2.19  295 |   +2.06  229 |  +18.74  393 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Ryann Bennett             =  +4.24      249  |   +3.68   73 |   +0.55 1077 |  +27.78  162 |  Southern California
 192  Logan Nissley             =  +4.24      186  |   +3.12  136 |   +1.12  641 |  +33.14   83 |  Nebraska
 193  Kennedy Klick             =  +4.22      208  |   +3.25  115 |   +0.97  733 |  +31.99   97 |  Minnesota
 194  Hilke Feldrappe           =  +4.20      391  |   +1.48  554 |   +2.72   92 |   +9.53  753 |  Columbia
 195  Kennedy Cambridge         =  +4.20      414  |   +0.85  901 |   +3.35   32 |  +21.68  297 |  Ohio St.
 196  Taylor Feldman            =  +4.19      158  |   +2.13  317 |   +2.06  230 |  +25.54  219 |  High Point
 197  Amori Jarrett             =  +4.19      272  |   +1.99  359 |   +2.19  187 |  +22.10  290 |  Rhode Island
 198  Milan Brown               =  +4.18      409  |   +0.67 1030 |   +3.51   24 |  +20.01  347 |  Georgia
 199  Avary Cain                =  +4.18      418  |   +2.94  154 |   +1.23  560 |  +15.61  487 |  Oregon
 200  Chloe Briggs              =  +4.17      384  |   +2.02  353 |   +2.15  210 |  +11.38  651 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kristina Ouimette         =  +4.15      318  |   +3.31  111 |   +0.85  842 |  +12.57  604 |  Green Bay
 202  Leah Macy                 =  +4.15      504  |   +2.15  314 |   +2.00  251 |  +17.77  420 |  Notre Dame
 203  Brinley Cannon            =  +4.15      349  |   +2.35  265 |   +1.80  308 |  +20.88  324 |  BYU
 204  Tianna Chambers           =  +4.14      376  |   +1.63  488 |   +2.51  119 |  +29.31  139 |  Alabama
 205  Ayanna-Sarai Darrington   =  +4.12      218  |   +1.61  494 |   +2.51  120 |  +28.95  147 |  Arizona St.
 206  Qadence Samuels           =  +4.12      452  |   +2.61  209 |   +1.51  421 |  +11.86  633 |  NC State
 207  Meredith Venner           =  +4.09      292  |   +2.93  156 |   +1.16  611 |  +26.52  190 |  Pittsburgh
 208  Meredith Mayes            =  +4.08      175  |   +2.58  214 |   +1.50  424 |  +24.70  229 |  Abilene Christian
 209  Malia Samuels             =  +4.08      394  |   +1.91  391 |   +2.17  200 |  +22.43  282 |  Indiana
 210  Madison St. Rose          =  +4.07      461  |   +4.09   48 |   -0.01 1649 |  +18.72  394 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Khamil Pierre             =  +4.07      460  |   +3.46   94 |   +0.61 1034 |  +12.19  622 |  NC State
 212  Lili Krasovec             =  +4.06      358  |   +1.48  559 |   +2.58  109 |  +27.04  176 |  Butler
 213  Caliyah DeVillasee        =  +4.06      426  |   +2.64  205 |   +1.42  461 |   +9.03  784 |  Cincinnati
 214  Elsa Lemmilä              =  +4.06      336  |   +1.43  585 |   +2.63  103 |  +23.39  259 |  Ohio St.
 215  Jordan Speiser            =  +4.05      381  |   +2.44  248 |   +1.62  379 |  +23.61  251 |  Oklahoma
 216  Stailee Heard             =  +4.05      436  |   +2.96  151 |   +1.09  659 |  +20.92  321 |  Oklahoma St.
 217  Olivia Vukosa             =  +4.04      231  |   +0.75  961 |   +3.29   37 |  +15.40  496 |  UConn
 218  Fliss Henderson           =  +4.04      359  |   +2.40  252 |   +1.63  375 |   +7.94  850 |  Columbia
 219  Claire O'Connor           =  +4.03      209  |   +2.56  219 |   +1.47  436 |  +21.49  303 |  Colorado
 220  Meghan Andersen           =  +4.03      406  |   +2.70  197 |   +1.33  501 |  +15.29  500 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Bella Hines               =  +4.03      287  |   +1.96  374 |   +2.07  227 |  +32.17   94 |  TCU
 222  Brooke Moore              =  +4.03      258  |   +1.69  454 |   +2.33  157 |  +25.67  216 |  St. John's (NY)
 223  Melissa Guillet           =  +4.03      313  |   +3.40  100 |   +0.62 1024 |  +24.40  235 |  Mississippi St.
 224  Jhai Johnson              =  +4.02      269  |   +2.89  163 |   +1.12  634 |  +36.68   50 |  Vanderbilt
 225  Taliyah Henderson         =  +4.01      351  |   +1.64  480 |   +2.37  146 |  +19.95  349 |  Clemson
 226  Taryn Barbot              =  +4.01      508  |   +2.82  177 |   +1.19  583 |  +20.57  334 |  Pittsburgh
 227  Mara Braun                =  +4.00      403  |   +3.16  131 |   +0.85  841 |  +25.81  213 |  Minnesota
 228  Shawnee Nordstrom         =  +3.97      381  |   +2.51  231 |   +1.46  444 |  +11.62  639 |  LMU (CA)
 229  Alisa Williams            =  +3.97      228  |   +2.17  306 |   +1.80  312 |  +27.49  171 |  Indiana
 230  Nevaeh Foster             =  +3.97      391  |   +1.67  465 |   +2.30  164 |  +13.99  547 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Olivia Hutcherson         =  +3.95      373  |   +1.59  506 |   +2.36  149 |   +9.92  727 |  Princeton
 232  Carys Baker               =  +3.95      329  |   +1.91  390 |   +2.04  239 |  +31.37  105 |  Louisville
 233  Ace Austin                =  +3.95      529  |   +3.34  108 |   +0.61 1032 |  +25.58  218 |  Alabama
 234  Adaline Sheplee           =  +3.93      326  |   +3.15  133 |   +0.78  896 |  +22.10  291 |  Wisconsin
 235  Giselle Janowski          =  +3.93      228  |   +1.63  484 |   +2.30  165 |  +27.30  174 |  Wisconsin
 236  Fatmata Janneh            =  +3.93      342  |   +2.87  168 |   +1.06  676 |  +26.50  192 |  Tennessee
 237  Fatou Diakite             =  +3.92      338  |   +3.24  119 |   +0.68  986 |  +17.15  442 |  South Fla.
 238  Ny'Ceara Pryor            =  +3.89      469  |   +2.16  312 |   +1.74  341 |  +18.88  386 |  St. John's (NY)
 239  Sienna Harvey             =  +3.87      407  |   +1.73  439 |   +2.14  214 |  +15.77  483 |  Iowa St.
 240  Jada Richard              =  +3.87      434  |   +2.12  318 |   +1.75  333 |  +22.42  283 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Alexia Weaver             =  +3.86      387  |   +2.32  271 |   +1.54  403 |  +18.62  399 |  Louisiana Tech
 242  Evalyse Cole              =  +3.86      315  |   +1.03  788 |   +2.84   73 |   +9.44  758 |  Toledo
 243  Johnea Donahue            =  +3.86      427  |   +3.74   69 |   +0.12 1510 |   +9.73  742 |  Georgetown
 244  Laia Conesa               =  +3.86      341  |   +2.83  175 |   +1.03  700 |  +17.50  430 |  Utah
 245  Nevaeh Jackson            =  +3.85      465  |   +1.60  501 |   +2.25  176 |  +24.59  231 |  Butler
 246  Lainie Douglas            =  +3.85      364  |   +2.93  158 |   +0.92  777 |  +12.14  624 |  Missouri St.
 247  Justine Loubens           =  +3.84      123  |   +1.97  371 |   +1.86  293 |  +42.24   23 |  South Carolina
 248  Nya Smith                 =  +3.83      455  |   +1.81  420 |   +2.02  244 |  +20.08  345 |  Georgia
 249  Maddi Stewart             =  +3.83      170  |   +1.00  809 |   +2.83   76 |  +38.34   38 |  Nebraska
 250  Tanja Valancic            =  +3.82      391  |   +2.47  241 |   +1.35  492 |   +2.44 1282 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Ambrosia Cole             =  +3.80      428  |   +1.46  570 |   +2.34  155 |  +14.01  546 |  Texas Tech
 252  Brooke Quarles-Daniels    =  +3.80      139  |   +1.63  483 |   +2.17  199 |  +37.93   43 |  South Carolina
 253  Divine Tumba              =  +3.80      219  |   +1.62  491 |   +2.18  192 |  +22.56  279 |  West Virginia
 254  Adriana Díaz              =  +3.79      198  |   +3.67   74 |   +0.12 1506 |  +26.50  193 |  Ohio St.
 255  Kayla Nelms               =  +3.79      215  |   +3.45   95 |   +0.34 1272 |  +29.95  123 |  Baylor
 256  Elodie Lutbert            =  +3.79      371  |   +2.56  217 |   +1.23  565 |  +13.60  560 |  Houston
 257  Mary Moses Amaniyo        =  +3.79      297  |   +1.29  649 |   +2.49  125 |   +9.81  738 |  UTEP
 258  Rhyan Mogel               =  +3.77      317  |   +1.53  532 |   +2.25  178 |  +13.70  556 |  Portland
 259  Rylie Theuerkauf          =  +3.77      296  |   +2.06  342 |   +1.71  349 |  +27.43  172 |  Tennessee
 260  Addison Harris            =  +3.77      234  |   -0.19 1755 |   +3.96   12 |  +11.05  663 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Ashlyn Koupal             =  +3.76      235  |   +2.69  198 |   +1.08  666 |  +32.04   96 |  Nebraska
 262  Kennadi Williams          =  +3.76      231  |   +0.91  858 |   +2.85   72 |  +33.29   82 |  Nebraska
 263  Mecailin Marshall         =  +3.76      299  |   +2.34  266 |   +1.41  464 |  +15.89  482 |  Colorado
 264  Skye Owen                 =  +3.75      283  |   +2.19  297 |   +1.56  396 |  +24.45  233 |  Florida
 265  Aliyahna Morris           =  +3.75      363  |   +2.50  235 |   +1.25  554 |  +10.36  705 |  Arizona
 266  Edina Strausz             =  +3.75      337  |   +1.27  664 |   +2.48  128 |  +21.13  312 |  Tulane
 267  Ja'Mia Harris             =  +3.74      397  |   +1.99  362 |   +1.75  331 |  +13.09  584 |  Auburn
 268  Emilee Skinner            =  +3.73      244  |   +2.22  289 |   +1.51  419 |  +13.97  548 |  Duke
 269  Ariyana Cradle            =  +3.73      221  |   +1.83  415 |   +1.90  281 |  +31.25  107 |  Louisville
 270  Savannah Catalon          =  +3.72      463  |   +1.37  618 |   +2.36  152 |   +5.76 1014 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Camille Williams          =  +3.70      128  |   +2.86  170 |   +0.84  843 |  +44.29   11 |  TCU
 272  Taryn Sides               =  +3.68      491  |   +0.70 1006 |   +2.98   55 |  +15.98  480 |  Kansas St.
 273  Trinity Jones             =  +3.68      297  |   +0.94  838 |   +2.74   90 |  +20.35  339 |  Maryland
 274  Arianna Roberson          =  +3.67      261  |   +2.28  278 |   +1.39  479 |  +12.29  616 |  Duke
 275  Lola Donez                =  +3.67      353  |   +1.41  596 |   +2.26  175 |  +17.64  424 |  Fresno St.
 276  Aryss Macktoon            =  +3.66      196  |   +1.89  396 |   +1.77  320 |  +28.15  156 |  Mississippi St.
 277  Anaya Hardy               =  +3.66      409  |   +1.80  422 |   +1.85  296 |  +18.41  404 |  Notre Dame
 278  Madison O'Connor          =  +3.61      177  |   +0.51 1154 |   +3.10   48 |  +15.00  507 |  Montana St.
 279  Camdyn Nelson             =  +3.60      469  |   +2.66  201 |   +0.95  758 |   +8.71  805 |  Northwestern
 280  Julia Scott               =  +3.60      238  |   +2.12  320 |   +1.48  433 |  +23.00  268 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jill Jekot                =  +3.60      313  |   +2.07  337 |   +1.53  412 |   +4.31 1136 |  Saint Joseph's
 282  Marta Llompart            =  +3.60      440  |   +2.00  357 |   +1.59  385 |  +11.80  635 |  Houston
 283  Jamison Philip            =  +3.58      219  |   +0.75  967 |   +2.83   74 |  +13.06  586 |  Montana St.
 284  Kennedy Sanders           =  +3.58      312  |   +2.38  256 |   +1.20  580 |  +15.41  494 |  Colorado
 285  Oluchi Okananwa           =  +3.58      324  |   +2.94  152 |   +0.63 1018 |  +18.84  389 |  Maryland
 286  Moriah Murray             =  +3.58      407  |   +3.21  123 |   +0.37 1248 |  +17.03  448 |  Florida
 287  Taliah Scott              =  +3.56      418  |   +2.99  146 |   +0.56 1071 |  +25.34  221 |  Baylor
 288  Rusne Augustinaite        =  +3.55      275  |   +1.48  555 |   +2.07  225 |  +22.20  286 |  Clemson
 289  Saniyah King              =  +3.55      362  |   +0.74  971 |   +2.81   78 |   +8.67  807 |  Seton Hall
 290  Zoe Best                  =  +3.52      329  |   +1.59  502 |   +1.93  269 |   +6.00  998 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Macie Arzner              =  +3.52      264  |   +1.20  695 |   +2.32  161 |  +23.45  256 |  Pittsburgh
 292  Jaylah Lampley            =  +3.52      397  |   +2.08  335 |   +1.44  453 |  +23.88  244 |  Rutgers
 293  Madison Greene            =  +3.51      290  |   +1.38  612 |   +2.13  215 |  +31.74  100 |  Vanderbilt
 294  Rachael Okokoh            =  +3.51      221  |   +0.47 1178 |   +3.04   52 |  +30.41  115 |  Ole Miss
 295  Adeang Ring               =  +3.51      225  |   +1.66  468 |   +1.85  297 |  +16.64  460 |  Virginia
 296  Lucia Yenes               =  +3.50      304  |   +2.88  165 |   +0.62 1029 |  +12.35  612 |  San Francisco
 297  Jailyn Banks              =  +3.50      340  |   +1.21  692 |   +2.29  170 |  +20.80  326 |  Georgia
 298  Kenzie Hare               =  +3.50      412  |   +2.22  287 |   +1.27  533 |  +21.24  310 |  Indiana
 299  Trista Fayta              =  +3.49      386  |   +2.18  299 |   +1.31  515 |  +14.94  510 |  Illinois St.
 300  Gracie Merkle             =  +3.49      250  |   +2.55  223 |   +0.95  757 |  +29.29  140 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Janeya Grant              =  +3.48      369  |   +1.40  605 |   +2.08  221 |  +19.68  354 |  St. John's (NY)
 302  McKenna Johnson           =  +3.47      302  |   +2.49  238 |   +0.98  729 |  +11.66  638 |  Green Bay
 303  Cearah Parchment          =  +3.46      166  |   +2.61  210 |   +0.85  837 |  +38.25   40 |  Illinois
 304  Savannah Henderson        =  +3.46      325  |   +2.76  187 |   +0.70  967 |  +18.43  403 |  Florida St.
 305  Macie Phifer              =  +3.46      301  |   +1.16  718 |   +2.30  168 |  +21.82  294 |  Mississippi St.
 306  Marya Boiko               =  +3.45      146  |   +1.41  595 |   +2.04  234 |  +35.96   54 |  Maryland
 307  Ashley Knox               =  +3.43      160  |   +2.77  184 |   +0.66  997 |  +22.34  284 |  Auburn
 308  Martina Borrellas         =  +3.42      327  |   +2.65  204 |   +0.77  907 |  +19.01  379 |  Rhode Island
 309  Delanie Hill              =  +3.42      382  |   +2.45  244 |   +0.96  745 |  +17.45  434 |  Rhode Island
 310  Kaleo Anderson            =  +3.40      286  |   +1.02  790 |   +2.38  144 |  +26.36  196 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Saniya Jackson            =  +3.40      438  |   +1.55  520 |   +1.85  299 |  +24.19  238 |  Butler
 312  Ellie Muller              =  +3.39      286  |   +3.20  126 |   +0.19 1441 |  +17.64  423 |  Missouri
 313  Brynn McGaughy            =  +3.38      308  |   +2.44  249 |   +0.95  756 |  +29.45  135 |  Washington
 314  Khyala Ngodu              =  +3.38      324  |   +2.05  345 |   +1.34  499 |  +17.60  425 |  West Virginia
 315  Aiyana Mitchell           =  +3.38      279  |   +1.39  608 |   +2.00  252 |  +32.90   87 |  Vanderbilt
 316  Dora Toman                =  +3.38      338  |   +2.19  296 |   +1.18  594 |  +18.85  388 |  Tulsa
 317  Kiyomi McMiller           =  +3.37      283  |   +1.73  440 |   +1.64  370 |  +12.50  607 |  Florida
 318  Shannon Dowell            =  +3.37      353  |   +1.19  702 |   +2.18  191 |  +17.74  421 |  California
 319  Dakota Howard             =  +3.36      312  |   +0.95  830 |   +2.42  135 |  +22.67  276 |  Georgia
 320  Edie Clarke               =  +3.36      327  |   +0.82  916 |   +2.54  116 |  +16.68  455 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Stefanie Ingram           =  +3.36      433  |   +3.19  128 |   +0.17 1454 |  +14.15  540 |  South Fla.
 322  Brihanna Crittendon       =  +3.34      231  |   +0.76  955 |   +2.58  111 |  +30.97  109 |  Texas
 323  Reese Ross                =  +3.34      361  |   +2.45  247 |   +0.89  808 |  +27.17  175 |  Baylor
 324  Rylee Little              =  +3.34      251  |   +2.09  330 |   +1.24  556 |  +20.82  325 |  Utah
 325  Ky'She Lunan              =  +3.33      378  |   +1.41  602 |   +1.92  274 |  +14.03  545 |  NC State
 326  Lay Fantroy               =  +3.33      395  |   +1.10  749 |   +2.23  181 |  +20.58  333 |  Texas St.
 327  Meeyah Green              =  +3.32      197  |   +2.20  293 |   +1.12  637 |  +26.62  187 |  Clemson
 328  Emilee Fox                =  +3.32      338  |   +3.67   75 |   -0.36 1982 |   +5.12 1071 |  South Dakota St.
 329  Talexa Weeter             =  +3.31      184  |   +1.52  540 |   +1.79  314 |  +27.59  167 |  Oklahoma St.
 330  Filipa Barros             =  +3.31      391  |   +2.35  264 |   +0.96  748 |  +15.28  502 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nene Ndiaye               =  +3.30      411  |   +2.72  194 |   +0.59 1056 |  +20.66  329 |  Oklahoma St.
 332  Katie Fiso                =  +3.30      528  |   +4.04   54 |   -0.74 2346 |  +12.18  623 |  Oregon
 333  Sofia Ceppellotti         =  +3.29      409  |   +2.46  243 |   +0.83  849 |  +21.08  314 |  Texas St.
 334  Jocelyn Faison            =  +3.29      214  |   +1.24  678 |   +2.05  232 |  +23.89  243 |  Iowa
 335  Cali Smallwood            =  +3.27      235  |   +2.57  215 |   +0.70  962 |  +25.59  217 |  Mississippi St.
 336  Taliyah Parker            =  +3.26      243  |   +0.69 1012 |   +2.57  112 |  +22.66  277 |  Florida
 337  Mary-Anna Asare           =  +3.26      477  |   +2.71  195 |   +0.55 1083 |   +9.93  726 |  Virginia
 338  Blessing Adebanjo         =  +3.23      265  |   +0.32 1290 |   +2.91   62 |  +24.02  239 |  Georgia
 339  Nikki Kerstein            =  +3.23      194  |   +1.71  446 |   +1.52  414 |  +29.63  129 |  Wisconsin
 340  Lara Somfai               =  +3.23      342  |   +1.82  416 |   +1.41  469 |  +28.42  155 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Mekhia Chase              =  +3.22      383  |   +2.72  193 |   +0.51 1114 |  +16.53  462 |  Fresno St.
 342  Brianna McDermott         =  +3.22      262  |   +1.75  436 |   +1.47  437 |   +4.44 1125 |  Holy Cross
 343  Katie Vasecka             =  +3.19      336  |   +2.17  305 |   +1.02  705 |   +4.17 1142 |  South Dakota St.
 344  Addison Baxter            =  +3.19      349  |   +1.64  477 |   +1.55  401 |   +9.69  743 |  Miami (OH)
 345  Zennia Thomas             =  +3.19      290  |   +2.39  254 |   +0.80  877 |  +26.64  186 |  Rutgers
 346  Olivia Jones              =  +3.19      439  |   +2.56  218 |   +0.63 1021 |   +4.66 1108 |  Harvard
 347  Reniya Kelly              =  +3.19      390  |   +1.94  382 |   +1.25  549 |  +14.95  508 |  North Carolina
 348  Aneisha Scott             =  +3.18      450  |   +3.10  138 |   +0.08 1548 |  +14.40  532 |  Richmond
 349  Prasayus Notoa            =  +3.17      334  |   +1.79  426 |   +1.37  488 |  +19.27  366 |  BYU
 350  Allison Heathcock         =  +3.16      374  |   +1.48  560 |   +1.68  359 |   +4.22 1137 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Ruby Whitehorn            =  +3.15      411  |   +1.69  455 |   +1.46  445 |  +21.47  304 |  Arizona St.
 352  Emma Troxell              =  +3.14      209  |   +2.07  338 |   +1.07  668 |  +20.63  330 |  Abilene Christian
 353  Ksenija Scepanovic        =  +3.14      377  |   +1.19  706 |   +1.95  262 |   +8.16  830 |  Seton Hall
 354  Reychel Douglas           =  +3.13      185  |   +1.06  767 |   +2.08  223 |  +22.80  271 |  Rice
 355  Arisa Ihara               =  +3.12      393  |   +2.73  191 |   +0.39 1223 |  +15.45  492 |  Richmond
 356  Ehis Etute                =  +3.11      453  |   +3.34  107 |   -0.23 1874 |  +13.33  572 |  Oregon
 357  Knisha Godfrey            =  +3.11      254  |   +1.47  567 |   +1.64  372 |  +27.93  160 |  Ole Miss
 358  Chloe Sotell              =  +3.11      144  |   +1.84  410 |   +1.27  539 |  +37.13   49 |  Maryland
 359  Marley Washenitz          =  +3.10      240  |   +2.73  189 |   +0.37 1246 |   +6.96  920 |  UNLV
 360  Kassie Ingram             =  +3.10      340  |   +1.33  636 |   +1.77  323 |  +10.09  718 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Addy Brown                =  +3.10      295  |   +1.94  378 |   +1.15  613 |  +15.15  503 |  UCLA
 362  Payton Hull               =  +3.09      271  |   +1.63  487 |   +1.47  441 |  +17.85  417 |  Abilene Christian
 363  Mataya Gayle              =  +3.09      376  |   +2.80  180 |   +0.29 1317 |   +9.74  741 |  Penn
 364  Rainey Welson             =  +3.09      229  |   +1.23  683 |   +1.86  295 |  +20.09  344 |  Maryland
 365  Nevaeh Thomas             =  +3.09      378  |   +2.16  310 |   +0.92  779 |  +14.82  513 |  Illinois St.
 366  Jess Ross                 =  +3.09      291  |   +1.88  401 |   +1.21  575 |   +6.85  929 |  Massachusetts
 367  Erin Woodson              =  +3.08      215  |   +2.24  283 |   +0.83  850 |  +17.52  429 |  Abilene Christian
 368  Lourdes Da Silva Costa    =  +3.08      393  |   +1.26  667 |   +1.81  306 |  +10.84  678 |  George Mason
 369  Olivia Hamlin             =  +3.07      418  |   +2.76  185 |   +0.31 1297 |  +18.09  413 |  BYU
 370  Leah Harmon               =  +3.06      298  |   +2.27  279 |   +0.79  882 |  +27.52  169 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Madalena Amaro            =  +3.06      360  |   +0.87  880 |   +2.18  189 |  +12.22  620 |  Monmouth
 372  Nyla Brooks               =  +3.05      475  |   +2.44  250 |   +0.62 1027 |  +15.14  505 |  North Carolina
 373  Tori Schlagel             =  +3.04      329  |   +2.36  259 |   +0.68  981 |   +8.66  808 |  South Dakota
 374  Addison Deal              =  +3.04      337  |   +3.20  124 |   -0.16 1804 |  +21.25  309 |  Wisconsin
 375  Katie Collins             =  +3.04      380  |   +2.11  324 |   +0.93  772 |   +9.68  744 |  Penn
 376  Ellie Brueggemann         =  +3.03      231  |   +3.77   67 |   -0.74 2340 |  +21.31  307 |  Oklahoma St.
 377  Bralyah Miller            =  +3.03      143  |   +2.14  315 |   +0.89  814 |  +14.18  538 |  North Texas
 378  Kierra Morrow             =  +3.03      281  |   +0.63 1062 |   +2.39  141 |   +9.37  765 |  Elon
 379  Lilyana Fontcha           =  +3.03      234  |   +0.33 1284 |   +2.70   97 |  +16.46  465 |  New Mexico St.
 380  Keira Lindemans           =  +3.02      163  |   +2.36  260 |   +0.65 1000 |  +12.27  617 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jaida Civil               =  +3.02      356  |   +1.77  432 |   +1.25  551 |  +23.46  255 |  Ole Miss
 382  Kendall Puryear           =  +3.02      330  |   +1.42  591 |   +1.60  383 |  +13.46  567 |  South Fla.
 383  Leah Philpotts            =  +3.01      262  |   +0.14 1430 |   +2.87   69 |  +10.09  717 |  Stony Brook
 384  Keziah Lofton             =  +3.01      113  |   +1.02  791 |   +1.99  254 |  +43.58   16 |  Oklahoma
 385  Tjasa Turnsek             =  +2.99      350  |   +1.23  680 |   +1.76  325 |  +14.91  512 |  Iowa St.
 386  Emma Risch                =  +2.99      300  |   +1.89  398 |   +1.10  648 |  +16.03  476 |  Florida St.
 387  Jade Weathersby           =  +2.99      205  |   +1.53  531 |   +1.46  446 |  +13.16  580 |  Florida
 388  Leia Edwards              =  +2.99      233  |   +2.11  323 |   +0.88  817 |   +5.63 1026 |  Lehigh
 389  Jianna Morris             =  +2.98      456  |   +3.43   96 |   -0.45 2079 |  +12.80  594 |  Arkansas
 390  Gigi Bower                =  +2.98      165  |   +1.54  529 |   +1.44  454 |  +11.55  644 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Ines Noguero              =  +2.98      336  |   +1.79  427 |   +1.19  590 |   +5.56 1031 |  Georgia Tech
 392  Bonnie Deas               =  +2.97      218  |   +1.12  737 |   +1.85  298 |  +23.91  242 |  UCLA
 393  Grace Oliver              =  +2.96      319  |   +2.10  326 |   +0.86  830 |   +7.04  907 |  Boston College
 394  Tatum Greene              =  +2.96      348  |   +0.94  837 |   +2.03  241 |  +16.21  472 |  Florida St.
 395  Syvannah Dawson           =  +2.96      294  |   +2.04  346 |   +0.92  780 |  +20.61  332 |  St. John's (NY)
 396  Albina Syla               =  +2.95      268  |   +1.95  377 |   +1.01  710 |  +21.75  296 |  California
 397  Elisa Mevius              =  +2.95      408  |   +2.52  229 |   +0.43 1183 |   +8.91  791 |  Green Bay
 398  Khady Leye                =  +2.95      382  |   +3.39  101 |   -0.44 2071 |  +10.89  669 |  NC State
 399  Kaety L'Amoreaux          =  +2.94      468  |   +2.39  253 |   +0.55 1080 |  +13.08  585 |  Fairfield
 400  Emma Broliron             =  +2.94      175  |   +1.30  648 |   +1.65  367 |  +27.95  159 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Kelsey Joens              =  +2.94      404  |   +2.02  354 |   +0.92  778 |   +1.58 1364 |  Villanova
 402  Riley Makalusky           =  +2.94      215  |   +1.52  538 |   +1.42  463 |  +26.48  194 |  Tennessee
 403  Jordin Blackmon           =  +2.94      306  |   +1.24  677 |   +1.70  352 |  +18.93  384 |  Rice
 404  Ahrray Young              =  +2.94      278  |   +1.03  787 |   +1.91  279 |   +9.26  773 |  UC Irvine
 405  Taylor Barbot             =  +2.93      459  |   +1.98  367 |   +0.95  752 |  +19.68  356 |  Pittsburgh
 406  Maddy Skorupski           =  +2.93      433  |   +2.83  176 |   +0.10 1527 |   +8.49  819 |  Green Bay
 407  Maddyn Greenway           =  +2.93      207  |   +1.48  563 |   +1.45  447 |  +35.73   58 |  Kentucky
 408  Emily Fisher              =  +2.92      185  |   +1.04  776 |   +1.88  289 |  +30.06  121 |  Nebraska
 409  Anete Adler               =  +2.92      107  |   +1.80  424 |   +1.12  642 |  +27.04  177 |  Colorado
 410  Olivia Jones              =  +2.92      386  |   +1.86  403 |   +1.05  680 |  +29.47  134 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Kimora Fields             =  +2.90      252  |   +1.94  381 |   +0.96  744 |  +20.90  323 |  Clemson
 412  Alyssa Latham             =  +2.89      302  |   +1.93  384 |   +0.96  741 |  +24.78  228 |  Virginia Tech
 413  Jaecy Eggers              =  +2.89      351  |   +3.10  137 |   -0.21 1854 |   +9.59  748 |  Eastern Wash.
 414  Grace McCallop            =  +2.89      199  |   +0.71  989 |   +2.17  198 |  +21.61  299 |  Arkansas
 415  Amayah Garcia             =  +2.88      247  |   +1.97  370 |   +0.91  788 |  +27.74  163 |  Washington
 416  Halli Poock               =  +2.88      450  |   +4.12   47 |   -1.23 2739 |  +13.35  570 |  Murray St.
 417  Mya Babbitt               =  +2.88      301  |   +2.19  298 |   +0.69  975 |  +17.33  438 |  Iowa St.
 418  Caitlin Kramer            =  +2.88      440  |   +1.37  615 |   +1.51  422 |  +14.39  533 |  Colorado St.
 419  Rhema Collins             =  +2.87      273  |   +1.75  434 |   +1.12  640 |  +13.31  575 |  Texas Tech
 420  Lainey Spear              =  +2.87      285  |   +1.69  457 |   +1.19  587 |  +12.98  590 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Vivian Iwuchukwu          =  +2.87      387  |   +2.66  199 |   +0.21 1416 |  +15.65  485 |  Florida
 422  Maysen Hill               =  +2.87      305  |   +1.84  408 |   +1.03  699 |  +25.96  207 |  Pittsburgh
 423  Keanna Salave'a           =  +2.86      281  |   +1.17  712 |   +1.70  353 |  +16.85  450 |  Idaho
 424  Ayanna Franks             =  +2.86      359  |   +1.84  406 |   +1.02  706 |   +6.12  991 |  Massachusetts
 425  Aga Makurat               =  +2.85      408  |   +1.69  456 |   +1.17  603 |  +14.31  534 |  Florida St.
 426  Shayla Smith              =  +2.85      389  |   +1.53  534 |   +1.32  505 |   +5.51 1037 |  Temple
 427  Ady Ketterhagen           =  +2.85      113  |   +0.78  944 |   +2.07  228 |  +19.23  368 |  Green Bay
 428  Taylee Chirrick           =  +2.85      309  |   +0.37 1254 |   +2.48  129 |   +6.87  928 |  Montana St.
 429  Sa'Mya Wyatt              =  +2.84      362  |   +1.95  376 |   +0.89  807 |  +19.42  361 |  St. John's (NY)
 430  Alicia Courthiau          =  +2.84      322  |   +2.37  257 |   +0.47 1151 |  +19.13  372 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Ashanti Fox               =  +2.83      400  |   +2.03  349 |   +0.80  872 |   +6.65  944 |  Elon
 432  Vernell Atamah            =  +2.83      220  |   +1.59  503 |   +1.24  558 |  +36.23   52 |  Vanderbilt
 433  Mia Moore                 =  +2.82      426  |   +1.40  603 |   +1.42  462 |  +16.46  464 |  Clemson
 434  Pania Davis               =  +2.82      131  |   +1.90  393 |   +0.92  784 |  +34.75   72 |  Southern California
 435  Sophie Burrows            =  +2.81      305  |   +3.42   98 |   -0.60 2226 |  +19.13  373 |  North Carolina
 436  Jana Sallman              =  +2.81      241  |   +1.58  507 |   +1.23  563 |  +11.07  662 |  Grand Canyon
 437  Erica Gribble             =  +2.81      112  |   +1.92  387 |   +0.89  811 |  +29.61  131 |  Virginia
 438  Mariah Clayton            =  +2.80      281  |   +1.60  499 |   +1.20  581 |  +14.46  528 |  Southern Miss.
 439  Hope Hassmann             =  +2.80      350  |   +2.52  227 |   +0.28 1326 |  +14.68  518 |  Idaho
 440  Nuria Jurjo               =  +2.79      294  |   +1.26  669 |   +1.53  407 |  +12.04  628 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Eva Hamlil                =  +2.79      224  |   +1.41  593 |   +1.38  484 |  +16.14  474 |  New Mexico St.
 442  EJ Bender                 =  +2.79      216  |   +2.81  179 |   -0.02 1663 |   +5.59 1027 |  Villanova
 443  Danyella Mporokoso        =  +2.78      332  |   +3.26  113 |   -0.49 2120 |  +15.31  498 |  Illinois St.
 444  Brooke Carlson            =  +2.77      211  |   +1.36  619 |   +1.41  467 |  +29.02  145 |  Washington
 445  GiGi Battle               =  +2.75      197  |   +2.17  309 |   +0.59 1055 |  +26.39  195 |  Indiana
 446  Bree Robinson             =  +2.75      458  |   +0.85  896 |   +1.90  284 |  +12.41  608 |  James Madison
 447  Tateyoina Harris          =  +2.75      323  |   +1.35  627 |   +1.40  474 |   +3.04 1234 |  Coastal Carolina
 448  Raina Tomasicka           =  +2.75      323  |   +0.52 1146 |   +2.23  182 |  +13.78  553 |  New Mexico St.
 449  Kalysta Martin            =  +2.74      253  |   +1.27  657 |   +1.47  438 |   +7.20  892 |  North Texas
 450  Sara Caetano              =  +2.74      339  |   +1.67  462 |   +1.07  669 |   +4.52 1116 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Louann Battiston          =  +2.74      442  |   +0.03 1532 |   +2.71   95 |  +14.92  511 |  Rice
 452  Deniya Prawl              =  +2.74      164  |   +0.38 1248 |   +2.36  151 |  +29.84  126 |  Louisville
 453  Shania James              =  +2.73      394  |   +1.16  720 |   +1.57  392 |  +10.11  715 |  SMU
 454  Júlia Garcia Roig         =  +2.73      367  |   +0.66 1036 |   +2.08  222 |   +8.69  806 |  Drexel
 455  Mady Cartwright           =  +2.73      360  |   +1.58  508 |   +1.15  615 |  +17.80  418 |  Tulsa
 456  Lulu Twidale              =  +2.73      429  |   +2.32  273 |   +0.41 1208 |  +16.27  470 |  California
 457  Gabby White               =  +2.73      290  |   +1.93  385 |   +0.80  875 |  +18.72  395 |  North Carolina
 458  Libby Hutton              =  +2.71      369  |   +2.87  169 |   -0.15 1792 |   +8.13  832 |  Boise St.
 459  Macie Mays                =  +2.71      325  |   +1.12  736 |   +1.58  388 |  +10.88  672 |  Missouri St.
 460  Makayla Presser-Palmer    =  +2.71      323  |   +0.93  841 |   +1.78  317 |   +9.79  739 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Grace Ezebilo             =  +2.70      445  |   +1.00  805 |   +1.70  351 |   +8.56  817 |  SMU
 462  Sydney Benally            =  +2.70      370  |   +1.71  443 |   +0.99  720 |  +18.79  391 |  BYU
 463  Clare Coyle               =  +2.69      407  |   +1.00  807 |   +1.69  355 |  +10.70  689 |  Furman
 464  Kylie Torrence            =  +2.68      323  |   +0.52 1141 |   +2.16  204 |  +27.78  161 |  Alabama
 465  Jacey Boesel              =  +2.68      255  |   +1.55  519 |   +1.12  639 |  +16.14  475 |  Idaho
 466  Marie Outlay              =  +2.68      353  |   +0.49 1167 |   +2.18  190 |   +1.59 1361 |  Detroit Mercy
 467  Zoe Borter                =  +2.67      309  |   +0.92  846 |   +1.75  329 |  +10.29  707 |  UC Santa Barbara
 468  Aaliyah Roberson          =  +2.67      373  |   +3.00  144 |   -0.34 1958 |  +26.28  197 |  Alabama
 469  Ruby Perkins              =  +2.65      390  |   +0.54 1131 |   +2.10  219 |  +16.77  452 |  California
 470  Ally Sweeney              =  +2.65      482  |   +2.51  232 |   +0.14 1484 |  +13.21  578 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Breanna Williams          =  +2.65      226  |   +2.78  182 |   -0.14 1774 |  +14.29  536 |  Arizona
 472  Molly Lavin               =  +2.64      289  |   +1.13  734 |   +1.52  416 |  +10.67  690 |  Drexel
 473  Bergan Kinnebrew          =  +2.63      274  |   +1.32  639 |   +1.31  517 |   +2.67 1262 |  UNLV
 474  Lily Zeinstra             =  +2.63      466  |   +1.54  528 |   +1.09  652 |   +0.01 1505 |  FGCU
 475  Maya Foz                  =  +2.63      298  |   +1.58  509 |   +1.05  683 |   +8.85  794 |  Grand Canyon
 476  Mafalda Monteiro          =  +2.62      271  |   +0.71  996 |   +1.91  277 |   +7.01  913 |  Bowling Green
 477  Sophie Swanson            =  +2.60      395  |   +2.00  358 |   +0.60 1037 |   +9.37  764 |  Dayton
 478  Paige Kohler              =  +2.59      272  |   +0.59 1092 |   +2.00  248 |  +14.14  542 |  Fairfield
 479  Nylah Wilson              =  +2.59      222  |   +1.29  652 |   +1.30  522 |  +18.16  411 |  West Virginia
 480  Vittoria Blasigh          =  +2.58      520  |   +2.16  311 |   +0.42 1198 |  +10.14  714 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Callin Hake               =  +2.57      327  |   +1.69  453 |   +0.88  819 |  +18.61  400 |  Oklahoma St.
 482  Journey Houston           =  +2.57      244  |   +2.17  308 |   +0.40 1211 |  +20.33  340 |  Iowa
 483  Tayla Thomas              =  +2.57      236  |   +2.25  282 |   +0.32 1291 |  +26.56  189 |  Minnesota
 484  Jessica Peterson          =  +2.56      369  |   +0.70 1005 |   +1.86  292 |  +11.30  655 |  Auburn
 485  Achol Akot                =  +2.56      270  |   +1.29  653 |   +1.27  530 |  +14.70  517 |  North Carolina
 486  Ines Goryanova            =  +2.56      173  |   +2.02  351 |   +0.53 1096 |  +34.55   74 |  Baylor
 487  Daniah Trammell           =  +2.56      249  |   +1.00  808 |   +1.56  397 |  +16.68  454 |  Arkansas
 488  Addison Bjorn             =  +2.55      241  |   +2.81  178 |   -0.25 1894 |  +29.22  142 |  Texas
 489  Taylor Barnes             =  +2.55      415  |   +1.57  511 |   +0.98  722 |  +16.17  473 |  California
 490  Maggie Mendelson          =  +2.55      307  |   +0.62 1072 |   +1.93  268 |   +9.08  780 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Asha Sra                  =  +2.54      216  |   -0.07 1635 |   +2.61  106 |  +22.71  274 |  Tulane
 492  Queen Ikhiuwu             =  +2.53      223  |   +0.73  977 |   +1.80  307 |  +20.31  341 |  Rhode Island
 493  Meghan Schultz            =  +2.53      232  |   +0.60 1079 |   +1.92  273 |  +12.29  615 |  Green Bay
 494  Mary Ashley Stevenson     =  +2.52      355  |   +1.02  794 |   +1.50  423 |   +7.24  888 |  Columbia
 495  Caya Smith                =  +2.52      332  |   +1.59  505 |   +0.93  766 |  +25.97  206 |  Oklahoma
 496  Jacy Weisbrod             =  +2.52      179  |   +1.99  361 |   +0.53 1102 |  +24.87  227 |  Butler
 497  Dionna Gray               =  +2.51      222  |   -0.36 1923 |   +2.88   68 |  +14.64  520 |  Arizona
 498  Alexia Bujold             =  +2.51      430  |   +1.54  527 |   +0.97  731 |   +2.03 1320 |  UAlbany
 499  Anya McKenzie             =  +2.51      233  |   +1.44  582 |   +1.07  670 |  +12.24  619 |  New Hampshire
 500  Heather Baymon            =  +2.51      351  |   +2.13  316 |   +0.37 1242 |   +1.48 1374 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Kierra Merchant           =  +2.51      244  |   +0.64 1057 |   +1.87  291 |   +2.38 1291 |  UTSA
 502  Izzy Sullivan             =  +2.50      189  |   +1.45  574 |   +1.04  689 |   +2.92 1241 |  Nevada
 503  Maya Anderson             =  +2.49      162  |   +0.71  995 |   +1.78  315 |  +29.69  128 |  Ole Miss
 504  Kendall Bennett           =  +2.49      435  |   +1.78  428 |   +0.71  957 |   +1.04 1414 |  Binghamton
 505  Skylar Forbes             =  +2.49      367  |   +2.35  262 |   +0.14 1485 |  +15.29  499 |  West Virginia
 506  Jasia Ross                =  +2.48      224  |   +0.43 1210 |   +2.06  231 |   +9.35  766 |  Austin Peay
 507  Divine Bourrage           =  +2.48      171  |   +1.50  550 |   +0.98  724 |  +38.04   41 |  Illinois
 508  Halle Vice                =  +2.48      145  |   +0.53 1134 |   +1.95  264 |  +17.17  440 |  Marquette
 509  Alicia Newell             =  +2.48      373  |   +1.48  557 |   +1.00  714 |   +6.56  949 |  George Washington
 510  Brittani Wells            =  +2.48      397  |   +1.44  578 |   +1.03  696 |  +17.07  446 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Jaya McClure              =  +2.48      107  |   +0.72  986 |   +1.76  326 |  +17.46  433 |  Miami (OH)
 512  Aniah Smith               =  +2.47      220  |   +2.76  186 |   -0.29 1917 |   -0.37 1537 |  Jacksonville
 513  Josephine Fontana         =  +2.47      336  |   +1.54  524 |   +0.93  769 |  +16.01  478 |  Richmond
 514  Crystal Henderson         =  +2.47      473  |   +1.19  701 |   +1.28  527 |  +18.75  392 |  Texas St.
 515  Aurora Sørbye             =  +2.46      388  |   +2.92  160 |   -0.46 2097 |  +10.33  706 |  Wake Forest
 516  Saniyah Craig             =  +2.46      376  |   +1.87  402 |   +0.59 1052 |   +4.82 1099 |  Temple
 517  TaTianna Stovall          =  +2.45      279  |   +1.68  459 |   +0.77  906 |  +10.86  675 |  Chattanooga
 518  Riley Weiss               =  +2.44      439  |   +2.53  225 |   -0.09 1735 |   +6.15  986 |  Columbia
 519  Tiffany Barbosa           =  +2.44      179  |   +2.25  281 |   +0.19 1439 |  +14.57  525 |  Portland
 520  Lily Carmody              =  +2.44      454  |   +1.80  425 |   +0.64 1006 |   +7.93  851 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Blanca Thomas             =  +2.43      224  |   +1.10  746 |   +1.33  503 |  +17.97  414 |  North Carolina
 522  Jillian Huerter           =  +2.43      312  |   +2.30  276 |   +0.13 1498 |  +12.96  591 |  Fairfield
 523  Quanirah Montague         =  +2.42      246  |   +0.77  952 |   +1.66  366 |  +10.88  671 |  Auburn
 524  Destiny Thomas            =  +2.42      187  |   +2.78  183 |   -0.36 1983 |  +20.53  336 |  Murray St.
 525  Sitaya Fagan              =  +2.42      213  |   +1.62  489 |   +0.80  879 |  +26.27  199 |  Southern California
 526  Alexa Kinas               =  +2.42      419  |   +0.69 1009 |   +1.72  347 |  +17.05  447 |  Tulsa
 527  Kylie Buckley             =  +2.42      237  |   +1.26  670 |   +1.16  608 |  +10.73  687 |  St. Bonaventure
 528  Carter McCray             =  +2.41      144  |   +1.77  431 |   +0.64 1012 |  +30.07  120 |  Michigan St.
 529  Kambree Taylor            =  +2.41      284  |   +0.91  859 |   +1.50  426 |  +18.26  408 |  BYU
 530  Mailien Rolf              =  +2.40      362  |   +1.22  684 |   +1.18  596 |   +9.48  755 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Lucía Martínez López      =  +2.40      203  |   +1.06  762 |   +1.33  500 |  +13.53  563 |  Miami (OH)
 532  Jaeden Pratt              =  +2.40      275  |   +1.13  733 |   +1.27  535 |  +15.98  479 |  Illinois St.
 533  Grace Kingery             =  +2.39      437  |   +1.00  802 |   +1.39  478 |   -2.05 1689 |  Ball St.
 534  Lauren Olsen              =  +2.39      356  |   +2.63  208 |   -0.24 1878 |   +8.19  828 |  California Baptist
 535  Mya Pauldo                =  +2.38      278  |   +0.22 1365 |   +2.16  201 |  +22.50  280 |  Rutgers
 536  Isi Etute                 =  +2.38      282  |   +1.84  409 |   +0.54 1087 |  +25.88  209 |  Texas
 537  Cassidy Geddes            =  +2.38      289  |   +0.06 1502 |   +2.32  162 |   +7.99  847 |  William & Mary
 538  Jordan Hunter             =  +2.38      324  |   +1.05  775 |   +1.34  497 |   +6.98  917 |  Memphis
 539  Nadia Moore               =  +2.38      395  |   +1.39  606 |   +0.99  721 |   +8.08  839 |  Duquesne
 540  Alisha Peavy              =  +2.38      312  |   +1.29  650 |   +1.08  662 |  +17.42  435 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Kaylah Turner             =  +2.38      402  |   +2.35  261 |   +0.02 1605 |   +3.89 1165 |  Temple
 542  Lauryn Madsen             =  +2.38      293  |   +1.06  768 |   +1.32  510 |   +7.04  905 |  UC Irvine
 543  S'Mya Nichols             =  +2.37      400  |   +1.43  584 |   +0.94  762 |   +8.33  822 |  Kansas
 544  Jana El Alfy              =  +2.37      168  |   +1.01  797 |   +1.37  489 |  +15.10  506 |  UConn
 545  Eris Lester               =  +2.37      193  |   +2.31  274 |   +0.06 1576 |  +16.98  449 |  Virginia
 546  Candy Edokpaigbe          =  +2.37      425  |   +0.50 1165 |   +1.87  290 |   +8.13  833 |  San Francisco
 547  Meadow Roland             =  +2.37      249  |   +1.11  744 |   +1.26  547 |   +2.53 1275 |  UNLV
 548  Johanna Potter            =  +2.36      233  |   +0.10 1465 |   +2.26  174 |   +9.31  770 |  Stony Brook
 549  Alancia Ramsey            =  +2.36      290  |   +1.57  510 |   +0.79  891 |  +22.17  287 |  Pittsburgh
 550  Rachel Thatcher           =  +2.36      376  |   +1.61  495 |   +0.75  928 |   +8.81  798 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  McKenzie Mathurin         =  +2.33      442  |   +3.37  103 |   -1.04 2615 |  +11.60  640 |  Missouri
 552  Sintija Aukštikalnytė     =  +2.33      245  |   +2.08  333 |   +0.26 1356 |  +16.31  468 |  Virginia
 553  Amor Harris               =  +2.33      205  |   +1.19  698 |   +1.14  624 |  +10.91  668 |  George Washington
 554  Trynce Taylor             =  +2.33      256  |   +0.02 1545 |   +2.31  163 |  +16.27  469 |  James Madison
 555  Ashlinn James             =  +2.32      167  |   +1.44  583 |   +0.89  810 |  +26.28  198 |  Indiana
 556  Milena Lund               =  +2.32      223  |   +2.22  290 |   +0.10 1528 |   +8.62  813 |  UMass Lowell
 557  Saniya Burks              =  +2.32      419  |   +1.47  569 |   +0.85  835 |  +18.97  382 |  Texas St.
 558  Noa Morro                 =  +2.31      196  |   +0.16 1407 |   +2.15  209 |  +39.15   34 |  LSU
 559  Kate Novik                =  +2.28      316  |   +0.59 1090 |   +1.69  354 |  +14.43  531 |  South Fla.
 560  Julia Coleman             =  +2.28      377  |   +2.03  350 |   +0.25 1359 |  +11.71  637 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Zawadi Ogot               =  +2.28      284  |   +0.88  874 |   +1.40  472 |  +16.53  463 |  Fresno St.
 562  Riley Grohman             =  +2.28      228  |   +1.33  637 |   +0.95  753 |  +15.95  481 |  Abilene Christian
 563  Peyton Gerdes             =  +2.28      396  |   +1.04  777 |   +1.24  559 |   +9.44  759 |  High Point
 564  Tatum West                =  +2.27      316  |   +1.21  688 |   +1.06  673 |   +0.90 1424 |  Northern Colo.
 565  Lyla Coogen               =  +2.26      100  |   +0.95  826 |   +1.30  520 |  +23.35  261 |  Virginia
 566  Alexis Bordas             =  +2.25      121  |   +0.81  926 |   +1.44  452 |  +29.18  143 |  West Virginia
 567  Mackenzie Pettinelli      =  +2.25      295  |   +1.26  666 |   +0.98  723 |   +9.22  774 |  St. Bonaventure
 568  Edessa Noyan              =  +2.24      152  |   +2.23  285 |   +0.01 1617 |  +31.34  106 |  Nebraska
 569  Ciara Byars               =  +2.24      102  |   +1.19  705 |   +1.05  679 |  +40.79   27 |  Michigan
 570  Blair Baugus              =  +2.24      483  |   +0.60 1086 |   +1.64  369 |   +3.45 1207 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  LA Sneed                  =  +2.24      218  |   +2.01  356 |   +0.23 1384 |  +25.48  220 |  Oklahoma St.
 572  Ines Garcia Monje         =  +2.23      230  |   +0.77  948 |   +1.46  443 |   +8.65  810 |  Davidson
 573  Brooke Coffey             =  +2.23      133  |   +0.28 1323 |   +1.96  260 |  +37.89   44 |  Alabama
 574  Ella Johnson              =  +2.23      208  |   -0.87 2349 |   +3.10   47 |   +7.66  869 |  Montana St.
 575  Abigail Wright            =  +2.23      396  |   +1.27  660 |   +0.96  743 |   +3.87 1167 |  Harvard
 576  Thalia Shepard            =  +2.23      278  |   +0.16 1404 |   +2.07  226 |   +3.67 1186 |  Towson
 577  Jayda Brown               =  +2.23      283  |   +0.12 1450 |   +2.11  218 |  +20.98  320 |  Tulane
 578  JBionna Robinson          =  +2.23      120  |   +0.04 1523 |   +2.19  188 |  +17.49  432 |  Georgetown
 579  Anna Shreeve              =  +2.23      257  |   -0.55 2087 |   +2.78   83 |   +7.23  889 |  Utah Valley
 580  Grace Ndubueze            =  +2.23      151  |   +0.64 1056 |   +1.59  386 |  +25.90  208 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Julianna LaMendola        =  +2.23      322  |   +1.70  452 |   +0.53 1101 |   +8.91  792 |  Miami (OH)
 582  Lilli Onnela              =  +2.22      330  |   +0.85  903 |   +1.38  482 |   +2.17 1307 |  Davidson
 583  McKenna Murphy            =  +2.22      376  |   +1.83  412 |   +0.39 1221 |  +14.05  544 |  Colorado St.
 584  Samantha Voll             =  +2.22      278  |   +1.31  641 |   +0.91  792 |   +3.16 1228 |  St. Thomas (MN)
 585  Logyn Greer               =  +2.22      322  |   +1.15  724 |   +1.07  671 |  +12.83  593 |  Colorado
 586  Delaney Gibb              =  +2.22      325  |   +1.82  417 |   +0.40 1216 |  +17.13  444 |  BYU
 587  Sa'Myah Smith             =  +2.22      292  |   +1.62  490 |   +0.60 1041 |  +22.79  272 |  Oklahoma
 588  Destiny Agubata           =  +2.22      491  |   +1.83  414 |   +0.39 1222 |   +6.61  945 |  Georgetown
 589  Marisa Frost              =  +2.21      355  |   +2.50  236 |   -0.29 1918 |   +1.87 1332 |  North Dakota St.
 590  Divine Dibula             =  +2.21      252  |   +1.51  542 |   +0.70  963 |   +9.88  733 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Kyra Bruyndoncx           =  +2.21      374  |   +1.44  581 |   +0.77  910 |   +3.82 1173 |  Davidson
 592  JESSY.DIMARO              =  +2.21      100  |   +2.06  341 |   +0.15 1479 |  +39.69   30 |  Virginia Tech
 593  Eva Ruse                  =  +2.21      391  |   +2.02  355 |   +0.19 1438 |   +6.13  990 |  San Diego
 594  Maya Hernandez            =  +2.20      357  |   +1.44  577 |   +0.76  922 |   +8.58  815 |  LMU (CA)
 595  Ebele Mbagwu              =  +2.19      105  |   +1.08  757 |   +1.11  646 |  +11.78  636 |  Montana St.
 596  Cristina Parrella         =  +2.19      140  |   +0.57 1114 |   +1.62  377 |  +13.65  558 |  Princeton
 597  Charnelle Hoof            =  +2.19      283  |   +0.01 1549 |   +2.18  195 |   +2.84 1250 |  Nicholls
 598  Mallory Heyer             =  +2.19      357  |   +2.18  301 |   +0.01 1619 |  +13.32  574 |  Oregon
 599  Amandine Amorich          =  +2.19      201  |   +0.15 1417 |   +2.03  240 |   +3.65 1189 |  Loyola Maryland
 600  Brooke Walker             =  +2.19      156  |   +1.38  610 |   +0.80  874 |  +20.10  343 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Anna Liepina              =  +2.18      183  |   +1.15  726 |   +1.03  697 |  +25.85  211 |  Miami (FL)
 602  Kennedy Austin            =  +2.18      269  |   +1.45  575 |   +0.73  941 |   +9.56  750 |  UMBC
 603  MacKenzie Givens          =  +2.18      343  |   +1.52  539 |   +0.66  996 |   +6.29  971 |  Marquette
 604  Latazia Williamson        =  +2.18      291  |   +1.20  697 |   +0.98  726 |   +7.79  862 |  South Dakota
 605  Emily McElmurry           =  +2.18      315  |   +1.65  475 |   +0.53 1103 |   +9.41  760 |  Eastern Wash.
 606  Gabby Spink               =  +2.16      270  |   +0.61 1076 |   +1.55  399 |   +6.21  981 |  Saint Louis
 607  Kayla Cooper              =  +2.16      447  |   +1.99  363 |   +0.17 1456 |   +8.07  840 |  Southern Ill.
 608  Trystan James             =  +2.15      286  |   +2.55  220 |   -0.40 2032 |   +2.35 1293 |  UNLV
 609  Brooklynn Renn            =  +2.15      264  |   +1.25  673 |   +0.90  800 |  +10.64  693 |  Kansas
 610  Jasmine Bascoe            =  +2.15      503  |   +2.06  340 |   +0.09 1543 |   +0.00 1506 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Brooke Zartman            =  +2.13      173  |   -0.02 1589 |   +2.16  206 |  +17.49  431 |  Miami (OH)
 612  Olivia Anderson           =  +2.13      179  |   +0.60 1083 |   +1.53  410 |  +13.34  571 |  UC Santa Barbara
 613  Ja'Quoia Jones-Brown      =  +2.12      292  |   +1.85  405 |   +0.27 1332 |  +15.40  495 |  James Madison
 614  Olivia Johnston           =  +2.12      246  |   +0.16 1412 |   +1.96  258 |   +3.93 1161 |  Lehigh
 615  Tahys Da Silva            =  +2.12      300  |   +0.68 1024 |   +1.44  449 |  +13.04  587 |  Texas Tech
 616  Aina Cargol               =  +2.12      441  |   +0.80  930 |   +1.32  512 |   +8.02  845 |  San Francisco
 617  Aaliyah Blanchard         =  +2.12      425  |   +0.85  899 |   +1.27  541 |   +3.01 1235 |  Middle Tenn.
 618  Aniah Alexis              =  +2.10      417  |   +0.18 1393 |   +1.92  272 |  +14.46  529 |  Rice
 619  Tyreona Sibley            =  +2.10      239  |   +1.25  674 |   +0.86  833 |  +19.30  365 |  Georgia
 620  Mariam Traore             =  +2.10      167  |   +2.18  300 |   -0.08 1721 |  +21.83  293 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Chrysta Narcisse          =  +2.10      353  |   +0.01 1553 |   +2.09  220 |  +10.49  697 |  Southern Miss.
 622  Nastja Claessens          =  +2.08      480  |   +0.15 1416 |   +1.93  270 |  +13.95  550 |  Kansas St.
 623  Heidi Williams            =  +2.07      347  |   +1.06  765 |   +1.01  708 |   +7.63  870 |  UMBC
 624  Key Roseby                =  +2.07      425  |   +2.09  328 |   -0.02 1659 |  +10.83  680 |  UCF
 625  Danielle Osho             =  +2.07      346  |   +1.03  781 |   +1.04  694 |   +9.99  723 |  Auburn
 626  Martina Anyango           =  +2.07      250  |   +1.34  631 |   +0.73  942 |  +13.76  555 |  Texas Tech
 627  Harmonie Ware             =  +2.07      207  |   +0.52 1144 |   +1.55  400 |  +19.30  364 |  Georgia
 628  Baylee Lowder             =  +2.06      179  |   +1.30  647 |   +0.77  912 |   +4.22 1138 |  Coastal Carolina
 629  Caitlin Staley            =  +2.06      137  |   +1.21  687 |   +0.85  839 |  +34.08   77 |  Alabama
 630  Katie Reed                =  +2.06      197  |   +1.72  441 |   +0.34 1274 |  +19.62  357 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Hannah Linthacum          =  +2.06      277  |   +1.47  568 |   +0.59 1050 |  +10.91  667 |  Missouri St.
 632  Mya Moore                 =  +2.06      390  |   +0.92  853 |   +1.14  622 |   +2.33 1296 |  Creighton
 633  Dee Alexander             =  +2.06      263  |   +1.94  380 |   +0.12 1509 |   +8.94  789 |  Cincinnati
 634  Laura Vilcinskas          =  +2.05      142  |   +1.70  451 |   +0.35 1256 |  +32.65   89 |  TCU
 635  Taylor Henderson          =  +2.05      431  |   +1.94  379 |   +0.11 1514 |   +7.24  887 |  Purdue
 636  Haven Ford                =  +2.05      406  |   +2.97  148 |   -0.92 2528 |  +12.57  605 |  Murray St.
 637  Jaleesa Molina            =  +2.05      254  |   -0.11 1678 |   +2.16  203 |  +11.50  646 |  Syracuse
 638  Sophie Glancey            =  +2.05      369  |   +2.31  275 |   -0.27 1907 |   +2.60 1271 |  Santa Clara
 639  McKynnlie Dalan           =  +2.05      194  |   +1.32  640 |   +0.73  940 |   +9.06  782 |  Gonzaga
 640  Alana Reddy               =  +2.05      245  |   +0.15 1418 |   +1.89  286 |   +2.35 1294 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Aubrey Shaw               =  +2.04      189  |   +0.29 1314 |   +1.76  324 |   +9.38  763 |  Harvard
 642  Lauren Whittaker          =  +2.04      353  |   +0.94  832 |   +1.10  650 |   +3.99 1155 |  Gonzaga
 643  Kendall Alexander         =  +2.04      158  |   -0.64 2162 |   +2.68  100 |   -3.04 1775 |  N.C. Central
 644  Alyse Aby                 =  +2.04      236  |   -0.00 1563 |   +2.04  236 |  +10.21  710 |  Eastern Wash.
 645  Sarah Owona               =  +2.04      346  |   +0.89  865 |   +1.15  618 |   +9.40  761 |  Chattanooga
 646  Koko Akridge              =  +2.03      358  |   -0.04 1599 |   +2.07  224 |   +7.60  873 |  Sacramento St.
 647  Sarah Taub                =  +2.03      156  |   -0.27 1831 |   +2.30  166 |   +2.60 1270 |  McNeese
 648  Maggie Warpus             =  +2.02      238  |   +0.79  939 |   +1.23  561 |   +8.19  829 |  Oregon St.
 649  Amy Terrian               =  +2.01      245  |   +0.33 1286 |   +1.68  358 |  +23.01  267 |  Michigan St.
 650  Amber Tretter             =  +2.01      290  |   +1.06  763 |   +0.94  760 |   +9.84  735 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Emily McDonald            =  +2.00      223  |   +1.72  442 |   +0.29 1319 |  +31.65  102 |  Kentucky
 652  Ella Uriarte              =  +2.00      340  |   +0.92  848 |   +1.08  664 |  +13.48  565 |  Idaho
 653  Natalie Wetzel            =  +2.00      239  |   +2.08  332 |   -0.08 1723 |  +24.49  232 |  Miami (FL)
 654  Natasa Tausova            =  +2.00      258  |   +2.10  325 |   -0.11 1746 |  +10.04  720 |  San Francisco
 655  Kendall Carruthers        =  +2.00      273  |   +0.95  828 |   +1.05  685 |   +5.66 1021 |  Toledo
 656  Leah Brooks               =  +1.99      201  |   +0.80  933 |   +1.19  584 |  +30.56  112 |  Alabama
 657  Hailey Adams              =  +1.99      417  |   -0.26 1813 |   +2.24  179 |  +13.64  559 |  Rice
 658  Amiya Joyner              =  +1.98      191  |   +1.68  458 |   +0.30 1304 |  +28.46  154 |  Louisville
 659  Alexis Black              =  +1.98      109  |   +0.55 1128 |   +1.43  459 |  +20.23  342 |  Fordham
 660  JaNyla Bush               =  +1.97      294  |   +0.25 1347 |   +1.73  344 |   +8.34  820 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Tutu Clayton              =  +1.97      402  |   +1.19  708 |   +0.78  895 |  +10.44  703 |  UIC
 662  Maya Braxton-Young        =  +1.97      352  |   +0.92  851 |   +1.05  684 |   +7.79  861 |  New Hampshire
 663  Juliann Woodard           =  +1.97      461  |   +0.79  942 |   +1.18  595 |   +7.73  867 |  High Point
 664  Gina Davorija             =  +1.96      413  |   +3.42   97 |   -1.46 2849 |   +6.55  951 |  DePaul
 665  Ivana Krajina             =  +1.96      105  |   +0.33 1285 |   +1.63  374 |  +21.05  318 |  LMU (CA)
 666  Imani Lester              =  +1.96      210  |   +0.34 1273 |   +1.62  378 |  +21.82  295 |  Rutgers
 667  Laniah Wills              =  +1.96      210  |   +2.22  286 |   -0.26 1904 |  +21.60  300 |  Butler
 668  Journee Hampton           =  +1.96      297  |   +0.66 1034 |   +1.30  523 |   +2.86 1246 |  UT Arlington
 669  LaNae' Corbett            =  +1.96      269  |   -0.55 2086 |   +2.51  123 |   +8.09  837 |  Elon
 670  Alyssa Sand               =  +1.95      303  |   +0.75  963 |   +1.20  578 |   +2.43 1285 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Lilly Williams            =  +1.95      122  |   +0.99  814 |   +0.96  740 |  +29.63  130 |  Michigan St.
 672  Gabby Grantham-Medley     =  +1.95      338  |   +1.91  392 |   +0.04 1598 |   +6.13  989 |  Duquesne
 673  Nyadieng Yiech            =  +1.95      371  |   +1.63  485 |   +0.31 1292 |   +6.18  984 |  Grand Canyon
 674  Zoe Brooks                =  +1.94      337  |   +1.14  730 |   +0.80  871 |   +9.18  776 |  NC State
 675  Stella Szabo              =  +1.94      295  |   +2.12  321 |   -0.17 1813 |   +1.55 1367 |  Pacific
 676  McKayla Hosley            =  +1.94      209  |   +1.40  604 |   +0.54 1090 |   +1.72 1348 |  Longwood
 677  La'Nya Foster             =  +1.94      347  |   +2.41  251 |   -0.47 2106 |   +7.02  911 |  Georgia Tech
 678  Kinley Asp                =  +1.94      420  |   +1.50  549 |   +0.44 1175 |   +3.83 1172 |  Marquette
 679  Shelley Duchemin          =  +1.93      211  |   +0.16 1413 |   +1.78  316 |   +3.21 1226 |  Seattle U
 680  Chloe Spreen              =  +1.93      161  |   +0.65 1041 |   +1.28  528 |  +13.01  589 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Natalia Martinez          =  +1.93      450  |   +0.88  873 |   +1.05  682 |   +5.90 1005 |  San Diego St.
 682  Avery Wagner              =  +1.93      357  |   +0.40 1231 |   +1.53  408 |   +3.49 1203 |  Purdue Fort Wayne
 683  Erin Martin               =  +1.93      112  |   -0.11 1679 |   +2.04  238 |   -6.76 2095 |  Tennessee St.
 684  Natassja Kolff            =  +1.93      100  |   +0.29 1315 |   +1.64  371 |  +32.64   90 |  Rutgers
 685  Kyndal Walker             =  +1.92      218  |   +0.75  960 |   +1.17  601 |   +0.14 1494 |  Georgia Tech
 686  Allie Turner              =  +1.92      418  |   +0.70 1003 |   +1.22  566 |   +3.48 1205 |  Gonzaga
 687  Opal Bird                 =  +1.92      386  |   +0.79  943 |   +1.14  625 |   +7.16  895 |  Wake Forest
 688  Rebecca Donnelly          =  +1.92      343  |   +1.91  389 |   +0.01 1621 |   +2.13 1311 |  UC Davis
 689  BO.FROST                  =  +1.92      116  |   +0.88  872 |   +1.04  695 |  +19.07  377 |  Georgetown
 690  Caitlyn Kramer            =  +1.92      299  |   +1.04  780 |   +0.88  820 |   +2.65 1267 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Alyssa Jackson            =  +1.91      254  |   +1.17  711 |   +0.74  932 |   +9.47  756 |  San Diego St.
 692  Averie Lower              =  +1.91      190  |   +1.55  522 |   +0.36 1250 |  +23.42  258 |  Arizona St.
 693  Taylor Wilson             =  +1.90      291  |   +0.60 1081 |   +1.29  525 |   +4.90 1094 |  Army West Point
 694  Clarence Djuela           =  +1.89      106  |   +0.40 1232 |   +1.49  430 |  +19.55  358 |  Georgetown
 695  Natalya Hodge             =  +1.89      295  |   +0.40 1235 |   +1.49  429 |  +13.87  551 |  Missouri
 696  Dyani Ananiev             =  +1.89      316  |   +1.73  438 |   +0.15 1470 |   +7.92  852 |  Portland
 697  Ella Weaver               =  +1.89      337  |   +0.37 1257 |   +1.51  417 |   +5.68 1019 |  Toledo
 698  Miriley Simon             =  +1.88      275  |   +1.16  721 |   +0.73  945 |   +3.25 1223 |  North Dakota St.
 699  Kayleigh Heckel           =  +1.88      166  |   +1.41  598 |   +0.47 1145 |   +9.86  734 |  UConn
 700  Camryn Runner             =  +1.88      426  |   +1.61  496 |   +0.27 1334 |  +12.62  600 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Michaela Fairwell         =  +1.88      154  |   +1.90  394 |   -0.02 1661 |  +12.78  595 |  UC San Diego
 702  Kennedy Henry             =  +1.87      487  |   +2.47  240 |   -0.60 2223 |   -0.40 1543 |  Villanova
 703  Lea Bartelme              =  +1.87      270  |   +0.71  991 |   +1.16  610 |  +15.60  488 |  Maryland
 704  Gift Ezekiel              =  +1.86      137  |   +1.27  658 |   +0.59 1047 |  +23.07  265 |  Iowa St.
 705  Chelby Jordan             =  +1.86      393  |   +1.35  626 |   +0.50 1116 |   -5.67 2012 |  Belmont
 706  Ashley Redd               =  +1.86      235  |   -0.34 1901 |   +2.20  183 |   +3.12 1230 |  Binghamton
 707  Hannah Wickstrom          =  +1.85      483  |   +1.89  397 |   -0.03 1671 |   +7.05  903 |  Purdue
 708  Lara Alonso               =  +1.85      259  |   +0.09 1480 |   +1.77  322 |   +6.75  935 |  Oregon St.
 709  Yohana Fami               =  +1.85      207  |   -0.51 2048 |   +2.36  150 |  +20.67  328 |  St. John's (NY)
 710  Izzie Harms               =  +1.85      174  |   +0.12 1451 |   +1.73  342 |  +13.52  564 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Jalynn Bristow            =  +1.85      398  |   +0.44 1203 |   +1.41  466 |  +10.62  694 |  Texas Tech
 712  Sharni Reisinger          =  +1.84      346  |   +0.43 1208 |   +1.41  465 |   +5.58 1029 |  Davidson
 713  Erica Moon                =  +1.84      339  |   +0.60 1088 |   +1.25  555 |   +4.75 1103 |  Georgia Tech
 714  Kate Hollifield           =  +1.84      296  |   +1.30  645 |   +0.54 1092 |  +10.17  711 |  Western Caro.
 715  Zania Socka-Nguemen       =  +1.84      290  |   +0.82  921 |   +1.02  702 |  +19.85  352 |  Indiana
 716  Lilly Taulelei            =  +1.84      228  |   +0.88  879 |   +0.96  742 |  +17.30  439 |  Rice
 717  Ana Pinheiro              =  +1.84      290  |   +0.65 1046 |   +1.19  591 |  +14.70  516 |  Idaho
 718  Ja'Kahla Craft            =  +1.84      439  |   +0.71  999 |   +1.13  627 |   +4.35 1132 |  Seton Hall
 719  Amber Bullard             =  +1.84      269  |   +0.72  985 |   +1.12  643 |   +8.82  797 |  Cincinnati
 720  Florence Dallow           =  +1.84      251  |   +1.42  588 |   +0.41 1209 |  +11.29  656 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Tabitha Betson            =  +1.83      194  |   +0.86  892 |   +0.97  730 |  +27.70  165 |  Michigan St.
 722  Marley Bell               =  +1.83      193  |   +1.62  492 |   +0.22 1405 |   +2.01 1323 |  Bethune-Cookman
 723  Raegan McCowan            =  +1.83      440  |   +2.66  200 |   -0.83 2434 |   +8.54  818 |  Houston
 724  Esmeralda Enriquez        =  +1.83      414  |   +1.29  651 |   +0.54 1093 |  +10.42  704 |  Houston
 725  Amaya Stewart             =  +1.82      294  |   +1.65  474 |   +0.17 1455 |  +14.67  519 |  Rhode Island
 726  Sophia Gregory            =  +1.82      276  |   -0.17 1733 |   +1.99  256 |   -0.65 1564 |  Liberty
 727  Malia Lenz                =  +1.82      123  |   +1.06  761 |   +0.75  926 |  +16.64  459 |  Vermont
 728  Ayanna Patterson          =  +1.81      102  |   +1.31  642 |   +0.50 1117 |  +39.23   33 |  Kentucky
 729  Molly Rullo               =  +1.81      367  |   +1.36  620 |   +0.45 1159 |   +6.52  953 |  Drexel
 730  Fiona Madigan             =  +1.81      119  |   +0.60 1089 |   +1.22  570 |   +3.65 1190 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Lana McCarthy             =  +1.80      247  |   +1.27  661 |   +0.53 1097 |  +15.44  493 |  Fairfield
 732  Dionne Madjo              =  +1.80      261  |   +1.21  689 |   +0.59 1054 |   +9.89  729 |  San Diego St.
 733  Keiara Curtis             =  +1.80      224  |   +1.66  472 |   +0.14 1483 |   +1.71 1349 |  New Mexico
 734  Neleigh Gessert           =  +1.80      294  |   +1.28  655 |   +0.51 1105 |   +2.90 1242 |  Creighton
 735  Shannon Blacher           =  +1.80      304  |   +0.21 1374 |   +1.59  387 |   -2.52 1729 |  Southern Ind.
 736  Lydia Ledford             =  +1.79      264  |   +0.42 1215 |   +1.37  487 |  +10.03  721 |  Chattanooga
 737  Alyssa Berry              =  +1.79      215  |   +1.46  573 |   +0.33 1278 |   +5.96 1002 |  Purdue Fort Wayne
 738  Elli Guiney               =  +1.78      401  |   +0.23 1357 |   +1.55  398 |   +5.46 1041 |  Pepperdine
 739  Dally Moreno              =  +1.78      170  |   +0.99  811 |   +0.79  889 |   +5.04 1079 |  Howard
 740  Vanessa McManus           =  +1.78      189  |   +1.44  580 |   +0.34 1276 |  +10.88  670 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Niamya Holloway           =  +1.78      310  |   +0.03 1534 |   +1.74  337 |   +2.61 1269 |  Creighton
 742  Addison Carr              =  +1.77      161  |   +0.38 1251 |   +1.40  475 |  +22.87  269 |  Texas St.
 743  Laylah Reese              =  +1.77      289  |   +0.00 1557 |   +1.77  321 |   -0.04 1509 |  Central Ark.
 744  Kayla King                =  +1.76      180  |   +0.83  914 |   +0.93  768 |  +14.62  521 |  Houston
 745  Skylar Jones              =  +1.76      252  |   +1.99  364 |   -0.23 1863 |  +21.12  313 |  Baylor
 746  Ashlyn Rean               =  +1.76      340  |   +0.57 1113 |   +1.19  589 |  +14.55  526 |  Fresno St.
 747  Caitlyn Martin            =  +1.75      201  |   -0.16 1732 |   +1.92  275 |  +13.58  562 |  Fordham
 748  Grace Slaughter           =  +1.75      482  |   +2.51  233 |   -0.75 2366 |   +9.91  728 |  Missouri
 749  Adrianna Gonzalez         =  +1.75      392  |   +1.53  537 |   +0.22 1398 |   +4.46 1124 |  Iona
 750  Aimee Michel              =  +1.75      392  |   +1.38  613 |   +0.37 1245 |   +9.88  731 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Rhian Stokes              =  +1.75      163  |   -0.43 1974 |   +2.17  196 |   +3.66 1187 |  Saint Joseph's
 752  Dani Carnegie             =  +1.74      341  |   +1.26  668 |   +0.48 1132 |  +19.34  363 |  Iowa
 753  Dani Ceseretti            =  +1.74      372  |   +1.82  418 |   -0.07 1716 |   +1.18 1398 |  Villanova
 754  Mimi Thiero               =  +1.73      107  |   +0.62 1070 |   +1.11  644 |  +30.65  111 |  Maryland
 755  Alayna Rocco              =  +1.73      180  |   +0.53 1140 |   +1.21  576 |   +7.39  879 |  Harvard
 756  Shadasia Brackens         =  +1.72      313  |   +1.02  793 |   +0.70  966 |   +0.00 1507 |  Old Dominion
 757  Gina Nikola Pirjak        =  +1.72      297  |   +0.14 1429 |   +1.58  391 |  +17.40  436 |  Tulsa
 758  Inia Jones                =  +1.72      262  |   +2.10  327 |   -0.38 2008 |   +5.22 1062 |  Bradley
 759  Gracie Grzesk             =  +1.72      203  |   +2.04  347 |   -0.32 1938 |   +9.08  781 |  Green Bay
 760  Lilah Moore               =  +1.71      227  |   +0.03 1533 |   +1.68  357 |   +1.62 1358 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Grace Galbavy             =  +1.71      273  |   -0.84 2323 |   +2.55  115 |   +9.54  751 |  Wake Forest
 762  Alyssa Ervin              =  +1.71      403  |   +1.27  659 |   +0.44 1173 |   +9.39  762 |  Furman
 763  Manuella Alves            =  +1.71      195  |   +0.92  845 |   +0.78  897 |  +34.46   75 |  Illinois
 764  Olivia Leung              =  +1.70      424  |   +0.97  820 |   +0.74  934 |   +7.46  876 |  Dayton
 765  NYA.ROBERTSON             =  +1.70      226  |   +1.48  562 |   +0.23 1390 |  +23.77  248 |  Tennessee
 766  Teryn Gardner             =  +1.70      344  |   +2.59  212 |   -0.89 2498 |   +3.64 1193 |  Gonzaga
 767  Kylee Fox                 =  +1.70      341  |   +2.22  288 |   -0.52 2151 |   +2.82 1252 |  Santa Clara
 768  Natalia Chavez            =  +1.70      165  |   +1.51  545 |   +0.19 1435 |  +15.75  484 |  Abilene Christian
 769  Kathy Kersaint            =  +1.70      334  |   +0.44 1202 |   +1.26  545 |   +8.74  802 |  Monmouth
 770  Theresa Hagans            =  +1.70      503  |   +0.15 1421 |   +1.55  402 |   +7.12  897 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Alonya Waldon             =  +1.69      184  |   +2.02  352 |   -0.33 1944 |   +2.21 1304 |  North Florida
 772  Rieyan DeSouze            =  +1.69      253  |   +0.86  885 |   +0.83  853 |  +12.70  597 |  Texas A&M
 773  Lani Smallwood            =  +1.69      135  |   +0.44 1200 |   +1.25  553 |  +24.26  236 |  Mississippi St.
 774  Adriana Robles            =  +1.69      318  |   -0.25 1803 |   +1.93  267 |   -0.78 1574 |  UTSA
 775  Tiara Thompson            =  +1.69      248  |   -0.06 1618 |   +1.74  338 |   +9.88  732 |  UNCW
 776  Serenity Lancaster        =  +1.68      112  |   +1.44  579 |   +0.24 1379 |  +22.14  288 |  St. John's (NY)
 777  Mya Johnson               =  +1.67      119  |   +0.91  856 |   +0.75  923 |   +6.84  931 |  Bethune-Cookman
 778  Ashna Tambe               =  +1.65      101  |   +1.02  795 |   +0.64 1013 |  +14.16  539 |  Penn
 779  Evelina Otto              =  +1.65      201  |   +1.06  764 |   +0.59 1051 |  +13.85  552 |  Utah
 780  Morgan Stewart            =  +1.65      319  |   +1.64  481 |   +0.01 1614 |  +13.16  579 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Emma Briggs               =  +1.65      364  |   +0.14 1436 |   +1.51  418 |  +10.97  666 |  Furman
 782  Jasmyn Cooper-Derba       =  +1.64      466  |   +2.35  263 |   -0.71 2317 |   +6.27  973 |  Northwestern
 783  Emilija Dakic             =  +1.64      140  |   +0.73  974 |   +0.91  793 |  +21.07  316 |  Iowa St.
 784  Deb Okechukwu             =  +1.64      108  |   +0.96  822 |   +0.68  984 |  +14.30  535 |  Stony Brook
 785  Taija Sta. Maria          =  +1.64      341  |   +0.33 1288 |   +1.31  516 |   +6.37  964 |  Pepperdine
 786  Zara Russell              =  +1.63      205  |   +1.29  654 |   +0.35 1259 |  +15.31  497 |  California
 787  Lala Woods                =  +1.63      171  |   +1.31  644 |   +0.32 1287 |   +6.98  916 |  Maine
 788  Cyanne Coe                =  +1.63      233  |   -0.35 1908 |   +1.98  257 |  +10.86  674 |  Fairfield
 789  Aniss Tagayi              =  +1.62      306  |   +1.21  691 |   +0.41 1207 |   -1.57 1645 |  Ball St.
 790  Teigh Yeast               =  +1.62      401  |   +0.12 1446 |   +1.50  427 |   +2.16 1309 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Brianne Bailey            =  +1.62      144  |   +0.80  935 |   +0.82  858 |   +4.89 1095 |  Montana St.
 792  Ainaya Williams           =  +1.62      245  |   +0.13 1441 |   +1.49  431 |   +7.02  912 |  Memphis
 793  Mahli Abdouch             =  +1.62      315  |   +0.86  886 |   +0.75  925 |   +0.64 1453 |  South Dakota St.
 794  Tootie Lockett            =  +1.62      292  |   +1.12  739 |   +0.50 1119 |  +18.25  409 |  Mississippi St.
 795  Harissoum Coulibaly       =  +1.61      261  |   +0.67 1026 |   +0.94  761 |  +19.54  360 |  Tennessee
 796  Elyn Bowers               =  +1.61      364  |   +1.88  399 |   -0.27 1910 |   +7.78  864 |  Eastern Wash.
 797  Alyssa Koerkenmeier       =  +1.61      281  |   -0.33 1882 |   +1.94  266 |   +6.75  936 |  Saint Louis
 798  Jaelynn Housey            =  +1.61      336  |   +0.68 1023 |   +0.93  770 |   +2.21 1305 |  Fla. Atlantic
 799  Beautiful Waheed          =  +1.60      277  |   +0.26 1336 |   +1.34  496 |  +12.36  611 |  Arkansas
 800  Sinai Douglas             =  +1.60      229  |   +1.45  576 |   +0.15 1478 |   -1.63 1650 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Savanna Creal             =  +1.60      278  |   +1.16  719 |   +0.44 1170 |   +7.07  900 |  Vermont
 802  Trinity Moore             =  +1.60      342  |   +0.74  969 |   +0.85  834 |  +11.15  659 |  James Madison
 803  Brooke Bender             =  +1.59      140  |   +1.03  785 |   +0.56 1072 |   +6.88  927 |  Villanova
 804  Taliyah Logwood           =  +1.59      224  |   +1.23  681 |   +0.36 1251 |   +5.67 1020 |  Temple
 805  Jadyn Atchison            =  +1.59      246  |   +1.64  478 |   -0.05 1684 |   -1.13 1612 |  App State
 806  Rachel Wirts              =  +1.59      111  |   +0.40 1228 |   +1.19  592 |   +6.30  970 |  Villanova
 807  Allie Ziebell             =  +1.59      200  |   +1.53  535 |   +0.06 1573 |  +12.38  610 |  UConn
 808  Shailyn Pinkney           =  +1.58      143  |   -0.08 1639 |   +1.66  363 |   +9.56  749 |  Seton Hall
 809  Bryn Martin               =  +1.58      131  |   +0.84  906 |   +0.74  931 |  +22.70  275 |  Ohio St.
 810  Gabby Casey               =  +1.58      362  |   +1.51  541 |   +0.07 1562 |   -0.36 1535 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Somto Okafor              =  +1.58      147  |   +0.48 1173 |   +1.09  654 |   +8.93  790 |  UCLA
 812  Laura Williams            =  +1.57      222  |   -0.33 1884 |   +1.90  285 |  +19.90  351 |  Southern California
 813  Mackenzie Shivers         =  +1.57      127  |   +0.69 1014 |   +0.88  822 |  +14.61  523 |  Oregon St.
 814  Natalie Picton            =  +1.56      359  |   -0.01 1569 |   +1.57  394 |   +6.95  921 |  Sacramento St.
 815  Jenessa Cotton            =  +1.56      142  |   -0.13 1697 |   +1.69  356 |  +11.50  647 |  Sacramento St.
 816  Maya Aguilar              =  +1.56      245  |   +0.68 1019 |   +0.87  823 |   -4.14 1870 |  Mercyhurst
 817  Aubrey Beckham            =  +1.55      326  |   -0.64 2165 |   +2.19  186 |  +17.17  441 |  Georgia
 818  Bella Flemings            =  +1.55      294  |   +0.15 1424 |   +1.40  473 |   +7.04  909 |  Duke
 819  Lamiracle Lebon           =  +1.54      219  |   +0.57 1112 |   +0.98  728 |   +3.62 1195 |  Pacific
 820  Safi Kolliegbo            =  +1.54      312  |   +0.84  904 |   +0.70  968 |   +1.78 1341 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Sarah Rambus              =  +1.54      360  |   +0.99  810 |   +0.55 1084 |  +10.28  708 |  Syracuse
 822  Michelle Ugwah            =  +1.54      225  |   -0.19 1754 |   +1.72  345 |   +8.01  846 |  Eastern Ky.
 823  Aniya Hooker              =  +1.53      344  |   +1.68  461 |   -0.15 1783 |   +2.67 1263 |  Santa Clara
 824  Kendall Hendrix           =  +1.53      301  |   +0.37 1260 |   +1.16  606 |   -2.26 1704 |  Loyola Chicago
 825  Saniyah Glenn-Bello       =  +1.52      102  |   +1.71  447 |   -0.18 1829 |  +34.27   76 |  Vanderbilt
 826  Daejah Richmond           =  +1.52      337  |   +0.27 1331 |   +1.25  550 |   +7.48  874 |  Memphis
 827  Daniele Paunksnyte        =  +1.52      418  |   +1.50  547 |   +0.01 1613 |   +3.89 1163 |  Boston College
 828  Kaylinn Bethea            =  +1.51      242  |   +1.93  383 |   -0.42 2049 |   +1.14 1404 |  Saint Joseph's
 829  Breona Hurd               =  +1.51      416  |   +1.74  437 |   -0.23 1864 |   +9.34  767 |  Virginia
 830  Anala Nelson              =  +1.51      319  |   +0.38 1243 |   +1.12  633 |   +7.07  901 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Emmy Ersdala              =  +1.51      102  |   +0.45 1187 |   +1.05  681 |   +9.19  775 |  UC Davis
 832  Daniela López             =  +1.50      322  |   -0.10 1667 |   +1.61  381 |   +5.86 1008 |  ETSU
 833  Joy Egbuna                =  +1.50      112  |   +1.03  782 |   +0.47 1149 |  +21.63  298 |  Florida St.
 834  Landon Forbes             =  +1.50      220  |   +0.92  852 |   +0.58 1061 |  +10.27  709 |  Missouri St.
 835  Anne Bair                 =  +1.50      332  |   +1.53  530 |   -0.03 1669 |   +5.78 1013 |  George Washington
 836  Louis Volker              =  +1.50      444  |   +1.27  663 |   +0.23 1385 |   +6.21  980 |  DePaul
 837  London Weaver             =  +1.49      215  |   +0.26 1332 |   +1.23  562 |  +11.10  661 |  Chattanooga
 838  Praise Egharevba          =  +1.49      153  |   +0.19 1387 |   +1.30  521 |   +5.09 1072 |  UTSA
 839  Ella Wigal                =  +1.49      222  |   -1.03 2477 |   +2.52  118 |   -1.48 1638 |  Winthrop
 840  Lucile Jerome             =  +1.49      455  |   +2.17  303 |   -0.69 2302 |   +3.08 1233 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Loghan Johnson            =  +1.49      171  |   +0.55 1126 |   +0.93  767 |  +12.72  596 |  UNCW
 842  Neenah George             =  +1.49      304  |   +1.65  476 |   -0.16 1801 |   -1.56 1643 |  Northern Colo.
 843  Joanie Quinn              =  +1.49      324  |   +0.45 1193 |   +1.04  692 |   -1.71 1662 |  La Salle
 844  Delilah Soltys            =  +1.48      319  |   +0.27 1325 |   +1.20  577 |  +10.76  683 |  James Madison
 845  Hila Karsh                =  +1.48      214  |   +1.00  801 |   +0.47 1144 |   +6.25  974 |  Xavier
 846  Hannah Kohn               =  +1.47      405  |   +2.09  331 |   -0.62 2238 |  +11.89  631 |  South Fla.
 847  Vivien Nejašmić           =  +1.47      289  |   -0.57 2105 |   +2.04  235 |   +0.50 1462 |  La Salle
 848  Kailyn Fields             =  +1.47      287  |   +0.79  938 |   +0.68  982 |   -1.97 1681 |  Radford
 849  Kam Herring               =  +1.47      132  |   +1.33  635 |   +0.14 1486 |  +13.09  583 |  Marquette
 850  Lauren Jacobs             =  +1.47      208  |   +0.57 1108 |   +0.90  802 |  +22.30  285 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Ariel Little              =  +1.47      293  |   +0.68 1021 |   +0.79  885 |   +6.16  985 |  Stony Brook
 852  Khia Miller               =  +1.47      484  |   +1.09  750 |   +0.38 1239 |   +6.29  972 |  Georgetown
 853  Savannah Curry            =  +1.47      250  |   +0.61 1075 |   +0.85  836 |  +13.37  569 |  South Fla.
 854  Anyla Herbert             =  +1.47      348  |   +1.03  784 |   +0.43 1182 |   +4.01 1152 |  Iona
 855  Brooklynn Haywood         =  +1.46      311  |   +0.89  868 |   +0.58 1064 |  +10.58  695 |  Oregon
 856  Gia Vukona                =  +1.46      142  |   +0.58 1106 |   +0.89  816 |   +5.52 1032 |  Idaho St.
 857  Jelena Bulajic            =  +1.46      400  |   +1.56  518 |   -0.09 1738 |   +7.91  854 |  Purdue
 858  Desrae Kyles              =  +1.46      242  |   +0.52 1148 |   +0.94  759 |  +19.21  369 |  Ole Miss
 859  Amirah Anderson           =  +1.46      405  |   +1.97  369 |   -0.51 2138 |  +23.85  247 |  Alabama
 860  Jamisyn Stinson           =  +1.46      251  |   +2.06  343 |   -0.60 2216 |   -0.78 1576 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jyah LoVett               =  +1.46      292  |   +0.63 1063 |   +0.83  854 |   +4.42 1126 |  Toledo
 862  Elena Alvarez Castellanos =  +1.46      348  |   +0.45 1191 |   +1.01  709 |   +3.80 1174 |  Davidson
 863  Kaniya Boyd               =  +1.46      369  |   +0.36 1261 |   +1.09  655 |   +6.91  925 |  Texas A&M
 864  Kloe Froebe               =  +1.45      428  |   +1.64  482 |   -0.18 1826 |  +12.64  599 |  Colorado St.
 865  Solenne Olenga            =  +1.45      259  |   +0.66 1037 |   +0.79  880 |   +0.94 1420 |  Lamar University
 866  Ava Uhrich                =  +1.45      412  |   +1.01  799 |   +0.45 1164 |   -0.82 1584 |  Southern Utah
 867  Jasleen Green             =  +1.45      335  |   +2.59  213 |   -1.14 2679 |   +6.91  924 |  Arizona
 868  Dymonique Maxie           =  +1.44      289  |   +0.81  923 |   +0.63 1015 |   +4.49 1122 |  UC San Diego
 869  Alaina Williams           =  +1.44      246  |   +0.85  902 |   +0.60 1043 |   +8.73  803 |  UMBC
 870  Jada Kendrick             =  +1.44      231  |   -1.41 2726 |   +2.85   71 |   +2.71 1259 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Camryn Tade               =  +1.44      337  |   +1.18  710 |   +0.26 1351 |   +3.94 1159 |  Army West Point
 872  Lucia France              =  +1.44      189  |   +1.01  796 |   +0.43 1185 |   +9.03  786 |  ETSU
 873  Idara Udo                 =  +1.44      290  |   -0.14 1710 |   +1.58  389 |   -1.34 1628 |  UTSA
 874  Gabby Robinson            =  +1.43      128  |   -0.04 1608 |   +1.48  434 |   -0.11 1511 |  Cal Poly
 875  Magdalena Winter          =  +1.43      287  |   -0.32 1872 |   +1.74  335 |  +10.79  682 |  UIC
 876  Phoenix Stotijn           =  +1.43      340  |   +0.09 1485 |   +1.34  495 |  +10.11  716 |  Auburn
 877  Hayleigh Breland          =  +1.42      435  |   +1.38  609 |   +0.04 1594 |   +7.81  860 |  Southern Miss.
 878  Zoey Ward                 =  +1.42      530  |   +2.08  336 |   -0.66 2271 |   +3.85 1169 |  DePaul
 879  Caterina Piatti           =  +1.41      386  |   +1.84  407 |   -0.43 2058 |   +9.03  783 |  Virginia
 880  Kyla Abraham              =  +1.41      137  |   +0.22 1362 |   +1.19  586 |  +26.19  201 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Kamora Pruitt             =  +1.41      255  |   -0.11 1674 |   +1.53  413 |   +9.18  777 |  NC State
 882  Kamie Ellis               =  +1.41      191  |   +1.49  551 |   -0.08 1719 |   +4.55 1112 |  Ohio
 883  Sofia Munoz               =  +1.41      184  |   +1.07  760 |   +0.35 1262 |   +9.13  778 |  Georgia Tech
 884  Eva Agba                  =  +1.41      270  |   +0.45 1194 |   +0.96  739 |  +11.36  653 |  New Mexico St.
 885  Ella Bobe                 =  +1.41      173  |   +1.31  643 |   +0.10 1524 |   -2.83 1759 |  Southern Ind.
 886  Savi Mi                   =  +1.41      190  |   +1.56  516 |   -0.15 1786 |  +10.14  713 |  San Francisco
 887  Marissa Gingrich          =  +1.40      114  |   -0.02 1588 |   +1.43  458 |  +15.51  490 |  NJIT
 888  McKinley Willardson       =  +1.40      233  |   -0.77 2277 |   +2.18  194 |   +7.78  863 |  California Baptist
 889  Nicole Ogun               =  +1.40      349  |   +0.59 1097 |   +0.82  863 |   -7.15 2123 |  Utah St.
 890  Malia Ruud                =  +1.40      283  |   +0.04 1525 |   +1.36  491 |   -1.10 1607 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Stephanie Okechukwu       =  +1.40      209  |   +0.32 1294 |   +1.09  660 |  +14.12  543 |  Texas Tech
 892  Emily Eadie               =  +1.40      222  |   +0.69 1013 |   +0.71  954 |   +6.58  948 |  Princeton
 893  Chloe Dix                 =  +1.40      154  |   +0.92  844 |   +0.47 1147 |   +7.06  902 |  Columbia
 894  Kyla Bryant               =  +1.39      319  |   +0.53 1139 |   +0.86  827 |   +1.40 1380 |  Ga. Southern
 895  Kinley Lewis              =  +1.39      184  |   +0.07 1498 |   +1.32  507 |  +11.59  641 |  James Madison
 896  Mariyah Noel              =  +1.39      235  |   -1.01 2454 |   +2.40  140 |   +7.09  898 |  Kansas
 897  Karrington Asp            =  +1.39      319  |   +1.19  700 |   +0.19 1432 |   +0.34 1474 |  North Dakota St.
 898  Brooke McLeod             =  +1.38      318  |   +0.10 1469 |   +1.29  526 |   +8.10  836 |  Dayton
 899  Keslyn Secrist            =  +1.38      386  |   +2.18  302 |   -0.80 2407 |  +11.89  632 |  Murray St.
 900  Candace Kpetikou          =  +1.37      352  |   +0.99  813 |   +0.38 1226 |  +10.84  679 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Paloma Garcia Rosado      =  +1.37      248  |   -0.12 1692 |   +1.50  428 |   +4.09 1149 |  Hofstra
 902  Stella Lockhart           =  +1.37      181  |   +0.45 1192 |   +0.92  776 |   +6.80  932 |  Georgetown
 903  Julia Dalan               =  +1.37      250  |   +0.44 1204 |   +0.94  765 |  +11.19  658 |  Portland
 904  Ashley Singhateh          =  +1.37      430  |   +1.27  656 |   +0.10 1533 |   -2.13 1695 |  Indiana St.
 905  Sylvie Jackson            =  +1.37      138  |   -0.43 1976 |   +1.80  310 |   +8.25  825 |  Davidson
 906  Natalie Fox               =  +1.37      232  |   -0.16 1729 |   +1.53  409 |   +6.67  941 |  William & Mary
 907  Ava Schmidt               =  +1.37      109  |   +0.77  950 |   +0.60 1040 |  +16.40  467 |  Santa Clara
 908  Nasi Simmons              =  +1.37      188  |   +0.56 1123 |   +0.81  869 |   +7.41  878 |  Columbia
 909  GiGi Gamble               =  +1.36      380  |   +1.48  561 |   -0.11 1752 |   +8.07  841 |  Monmouth
 910  Abbey Schreacke           =  +1.36      196  |   +1.48  564 |   -0.12 1754 |  +12.25  618 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Lauren Johnson            =  +1.35      271  |   -0.08 1642 |   +1.43  456 |   +3.01 1236 |  Utah Valley
 912  Theresa Biladi            =  +1.35      328  |   +0.72  982 |   +0.63 1017 |   -3.78 1836 |  FDU
 913  J'Niya Weaver             =  +1.35      179  |   +1.25  671 |   +0.10 1523 |   -0.88 1590 |  Jacksonville
 914  Adja Kane                 =  +1.35      398  |   +0.88  870 |   +0.47 1148 |   +8.14  831 |  SMU
 915  Reganne Reardon           =  +1.35      234  |   +1.25  672 |   +0.10 1529 |   +4.17 1141 |  Army West Point
 916  AVERY.HURST               =  +1.35      350  |   +1.51  546 |   -0.15 1791 |   -5.38 1993 |  Kansas City
 917  Nicole Torresani          =  +1.35      408  |   +0.20 1381 |   +1.15  619 |   +7.27  884 |  VCU
 918  Alicia Mitchell           =  +1.35      117  |   +1.10  747 |   +0.25 1368 |  +11.58  643 |  Columbia
 919  Whitley Rogers            =  +1.35      341  |   +1.83  413 |   -0.48 2116 |   +9.84  737 |  Arkansas
 920  Aima Ofunrein             =  +1.34      267  |   +1.19  707 |   +0.16 1465 |   +2.60 1272 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Antonicia Moultrie        =  +1.34      224  |   +0.65 1044 |   +0.69  976 |   +1.26 1389 |  Ohio
 922  Reyleigh Hess             =  +1.34      279  |   +1.35  624 |   -0.01 1645 |   +8.27  823 |  California Baptist
 923  Alice Veilleux            =  +1.34      408  |   +1.54  525 |   -0.20 1842 |   -1.26 1623 |  Bradley
 924  Payton Muma               =  +1.34      218  |   +1.34  633 |   +0.00 1624 |   -7.78 2183 |  Wyoming
 925  London Caldwell           =  +1.33      170  |   +0.86  894 |   +0.48 1139 |   +4.15 1147 |  Delaware
 926  Vivian Onugha             =  +1.33      236  |   +0.23 1358 |   +1.10  647 |   +1.45 1376 |  Fla. Atlantic
 927  Oshauna Holland           =  +1.32      341  |   +2.11  322 |   -0.79 2398 |   +6.32  968 |  Wake Forest
 928  Clare Valentine           =  +1.32      280  |   -0.58 2115 |   +1.91  280 |   +2.88 1243 |  Idaho St.
 929  Anastasija Veljovic       =  +1.32      315  |   -0.84 2320 |   +2.16  207 |   +6.23  978 |  Fordham
 930  Jovi Lefotu               =  +1.32      257  |   -0.42 1965 |   +1.74  339 |   -2.22 1699 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Lynn Peters               =  +1.31      134  |   +0.72  980 |   +0.59 1053 |   +2.71 1258 |  Liberty
 932  Karina Bystry             =  +1.31      242  |   +0.45 1195 |   +0.86  828 |  +19.16  371 |  Butler
 933  Chinenye Odenigbo         =  +1.31      280  |   +0.92  843 |   +0.38 1225 |   +5.83 1009 |  Massachusetts
 934  Jada Maples               =  +1.30      114  |   +1.05  772 |   +0.25 1358 |  +18.91  385 |  Missouri
 935  Karisma Flores            =  +1.30      215  |   +0.34 1274 |   +0.96  746 |   +8.24  827 |  UC Santa Barbara
 936  Emma Schoen               =  +1.30      172  |   +1.09  752 |   +0.21 1413 |  +14.94  509 |  Richmond
 937  Shakira Gresham           =  +1.30      227  |   -0.02 1577 |   +1.32  509 |   -1.89 1672 |  Longwood
 938  Sahnya Jah                =  +1.30      213  |   +0.21 1379 |   +1.09  653 |   +5.29 1056 |  Cincinnati
 939  Tessa Grady               =  +1.30      308  |   +1.53  533 |   -0.23 1868 |   +1.87 1334 |  Coastal Carolina
 940  Xamiya Walton             =  +1.30      283  |   +1.54  526 |   -0.24 1882 |   +7.05  904 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Maggie Hutka              =  +1.29      250  |   +0.50 1161 |   +0.79  881 |   +2.88 1245 |  Idaho St.
 942  Maggie Taylor             =  +1.28      161  |   +0.70 1001 |   +0.58 1063 |   +2.60 1273 |  Drake
 943  Hillary Dawson            =  +1.28      209  |   +0.91  860 |   +0.38 1238 |  +17.78  419 |  Louisiana Tech
 944  Mia Mancini               =  +1.27      362  |   +0.45 1190 |   +0.83  856 |   +7.87  857 |  Bryant
 945  Ella Riggs                =  +1.27      228  |   +0.34 1280 |   +0.94  764 |   -8.85 2248 |  Oakland
 946  Kaliyah Sain              =  +1.27      329  |   +1.01  798 |   +0.26 1348 |   -5.60 2008 |  Maine
 947  Allison Kaminski          =  +1.27      105  |   +1.43  586 |   -0.16 1797 |   -4.43 1902 |  FDU
 948  Brooke Fatupaito          =  +1.27      112  |   -0.17 1739 |   +1.44  450 |   +5.20 1064 |  Montana St.
 949  Zyanna Walker             =  +1.27      338  |   -0.05 1612 |   +1.32  511 |  +10.85  676 |  Colorado
 950  Kate Clarke               =  +1.26      497  |   +0.75  966 |   +0.51 1106 |   +4.51 1118 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Naylee Cortes             =  +1.26      195  |   +0.12 1444 |   +1.14  626 |  +12.19  621 |  UNCW
 952  Ja'naya Meyers            =  +1.26      242  |   +1.49  552 |   -0.23 1870 |  -16.00 2658 |  Morgan St.
 953  Emma Haan                 =  +1.26      361  |   +1.98  368 |   -0.72 2326 |   +5.20 1063 |  Vermont
 954  Katie Donovan             =  +1.25      276  |   +0.08 1490 |   +1.17  599 |   +1.37 1381 |  Davidson
 955  Kobe Johnson              =  +1.25      126  |   +0.69 1016 |   +0.56 1070 |   +4.18 1139 |  UTEP
 956  Kristen McMillan          =  +1.25      282  |   -0.02 1580 |   +1.27  537 |   +1.86 1335 |  Indiana St.
 957  Mable Doumbia             =  +1.25      229  |   -0.02 1576 |   +1.26  544 |   +7.27  885 |  FIU
 958  Tyi Skinner               =  +1.25      324  |   +0.59 1095 |   +0.66  998 |  +11.23  657 |  Syracuse
 959  Jaliya Davis              =  +1.24      420  |   +1.70  449 |   -0.46 2101 |   +7.27  886 |  Kansas
 960  Lydia Chatira             =  +1.23      420  |   +1.23  679 |   -0.00 1633 |   +2.29 1299 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Regan Williams            =  +1.22      144  |   +0.53 1135 |   +0.68  979 |   +8.12  834 |  Kansas
 962  Elisha Dykstra            =  +1.21      207  |   -0.04 1603 |   +1.25  548 |   -0.92 1593 |  Lindenwood
 963  Taylor Young              =  +1.21      379  |   +1.36  622 |   -0.14 1779 |   +3.95 1158 |  Oregon St.
 964  Sophie Hawkinson          =  +1.21      273  |   +0.78  946 |   +0.43 1178 |   +0.47 1465 |  North Dakota St.
 965  Bella Toomey              =  +1.21      154  |   +0.31 1300 |   +0.90  803 |   +8.06  843 |  UNCW
 966  Saroiya Ajomale           =  +1.21      361  |   +1.51  543 |   -0.30 1928 |   +0.44 1468 |  Indiana St.
 967  Kejia Ran                 =  +1.21      254  |   +1.41  599 |   -0.20 1843 |   +5.41 1044 |  Xavier
 968  Lauryn Swann              =  +1.20      163  |   -0.07 1629 |   +1.28  529 |  +26.19  202 |  Rutgers
 969  Nile Muguira Orbe         =  +1.20      187  |   +0.36 1263 |   +0.84  845 |   +1.90 1327 |  Western Mich.
 970  Destinee Hooks            =  +1.20      367  |   +0.65 1047 |   +0.55 1078 |  +10.08  719 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Orlagh Gormley            =  +1.20      465  |   +0.98  816 |   +0.22 1395 |   -4.85 1944 |  Providence
 972  Zoli Khalil               =  +1.20      264  |   +0.69 1010 |   +0.51 1113 |   +0.91 1423 |  Towson
 973  Sina Höllerl              =  +1.20      188  |   +0.86  895 |   +0.34 1270 |  +24.65  230 |  Oklahoma
 974  Ava Leroux                =  +1.19      236  |   +1.34  630 |   -0.15 1787 |   +3.24 1224 |  Robert Morris
 975  Fanta Kone                =  +1.19      269  |   -0.51 2052 |   +1.70  350 |   +1.44 1377 |  Sam Houston
 976  Sanaa Tripp               =  +1.19      183  |   -0.35 1904 |   +1.54  404 |  +17.58  426 |  St. John's (NY)
 977  Hodaya Kabada             =  +1.19      127  |   +0.81  927 |   +0.38 1227 |   +3.26 1220 |  CSUN
 978  Stella Mavuanga           =  +1.19      186  |   +0.27 1326 |   +0.91  787 |   +6.69  940 |  Xavier
 979  Emma Blair                =  +1.18      206  |   +0.22 1368 |   +0.96  738 |   +5.20 1065 |  USC Upstate
 980  Raevin Washington         =  +1.18      276  |   +1.38  614 |   -0.20 1838 |   +6.51  954 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Ella Brow                 =  +1.18      139  |   +1.34  632 |   -0.16 1799 |  +16.68  457 |  Baylor
 982  De'Naya Rippey            =  +1.18      272  |   +1.63  486 |   -0.45 2086 |   +7.04  908 |  Duquesne
 983  Ava Andrews               =  +1.17      269  |   +0.72  987 |   +0.45 1161 |   +0.25 1483 |  Delaware
 984  Kira Reynolds             =  +1.17      192  |   +0.14 1432 |   +1.03  701 |  +14.28  537 |  Colorado
 985  Addie Biel                =  +1.16      217  |   +1.35  625 |   -0.19 1835 |   +0.10 1498 |  App State
 986  Darrionna Howard          =  +1.16      215  |   +0.86  889 |   +0.30 1303 |   -2.01 1686 |  N.C. A&T
 987  Elina Aarnisalo           =  +1.16      264  |   +1.47  565 |   -0.32 1936 |   +5.52 1033 |  UCLA
 988  Raiane Dos Santos         =  +1.16      188  |   +0.89  867 |   +0.27 1340 |   +4.93 1092 |  Stony Brook
 989  Jocelyne Grier            =  +1.16      488  |   +0.81  922 |   +0.34 1268 |   +3.31 1215 |  Boston College
 990  Myanna Hatchette          =  +1.15      382  |   +0.09 1477 |   +1.06  672 |   +4.77 1102 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Raven Preston             =  +1.15      196  |   +0.94  835 |   +0.21 1414 |   -0.17 1519 |  App State
 992  Talayah Walker            =  +1.15      429  |   +1.41  592 |   -0.26 1906 |   +2.70 1261 |  Georgia Tech
 993  Brooke Wilson             =  +1.15      267  |   -0.17 1735 |   +1.32  514 |   +4.41 1127 |  Army West Point
 994  Ashleigh Battle           =  +1.15      200  |   -0.34 1892 |   +1.48  432 |   -7.42 2143 |  Charleston So.
 995  Lizzy Gruber              =  +1.15      322  |   +1.41  600 |   -0.26 1901 |   -3.99 1858 |  Maine
 996  Jordana Codio             =  +1.14      266  |   -0.50 2038 |   +1.64  368 |  +16.68  456 |  Georgia
 997  Esther Rodellar           =  +1.14      213  |   +0.42 1219 |   +0.72  946 |   +0.69 1447 |  Sam Houston
 998  Abby Tuttle               =  +1.14      322  |   +0.90  861 |   +0.24 1377 |   -7.25 2132 |  UNI
 999  Tamia Watkins             =  +1.14      312  |   +0.24 1354 |   +0.90  797 |   +3.36 1211 |  Elon
1000  Savannah Stricker         =  +1.14      146  |   +0.13 1443 |   +1.01  707 |   +0.82 1431 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Gabriella Kelley          =  +1.14      127  |   +0.66 1040 |   +0.48 1136 |   +9.52  754 |  Penn
1002  Tish Blackwood            =  +1.14      206  |   -0.19 1753 |   +1.32  508 |   +8.06  844 |  Austin Peay
1003  Brynna Pukis              =  +1.14      242  |   -0.08 1640 |   +1.21  572 |  +12.61  601 |  Idaho
1004  Jocelyn Land              =  +1.13      227  |   +1.23  682 |   -0.09 1736 |   -2.80 1754 |  Montana
1005  Ramiyah Byrd              =  +1.13      114  |   +0.76  957 |   +0.38 1240 |  +14.61  522 |  Wake Forest
1006  Kaylea Lacey              =  +1.13      316  |   +0.83  911 |   +0.30 1302 |   +2.00 1324 |  Wichita St.
1007  Jeriyah Baines            =  +1.13      100  |   +0.64 1060 |   +0.49 1124 |   +0.68 1449 |  East Texas A&M
1008  Mariah Cross              =  +1.13      222  |   +0.90  862 |   +0.23 1389 |   +3.60 1196 |  Temple
1009  Nevaeh Caffey             =  +1.13      494  |   +1.61  493 |   -0.49 2121 |   +8.56  816 |  Missouri
1010  Summer Yancy              =  +1.12      360  |   +0.64 1058 |   +0.49 1129 |   +5.52 1035 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Mackenzie Chatfield       =  +1.12      482  |   +0.59 1099 |   +0.54 1089 |   -2.56 1732 |  Washington St.
1012  Winner Bartholomew        =  +1.12      294  |   +0.56 1118 |   +0.56 1076 |   +7.35  881 |  Georgetown
1013  Reagan Hurst              =  +1.12      253  |   +1.06  769 |   +0.06 1569 |   +6.08  995 |  Massachusetts
1014  Fiona Hastick             =  +1.11      306  |   +0.45 1188 |   +0.66  993 |   +3.30 1216 |  Army West Point
1015  Layla-J Cameron           =  +1.11      145  |   +0.86  888 |   +0.25 1366 |   +1.74 1346 |  Central Ark.
1016  Kiera Pemberton           =  +1.11      338  |   +1.00  804 |   +0.10 1520 |   +5.32 1054 |  San Diego
1017  Bri Robinson              =  +1.10      220  |   +0.11 1458 |   +1.00  715 |   +8.87  793 |  South Dakota
1018  Adama Badjie Coly         =  +1.10      206  |   +0.74  972 |   +0.36 1249 |   +6.85  930 |  FIU
1019  Gianna Smith              =  +1.10      120  |   +1.15  725 |   -0.05 1690 |  +14.58  524 |  Colorado St.
1020  Sara Mangan               =  +1.10      326  |   +1.96  372 |   -0.86 2479 |   +6.02  996 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Destiny Bynum-Johnson     =  +1.10      346  |   +0.99  812 |   +0.11 1518 |   -2.28 1706 |  Howard
1022  Grace McDonough           =  +1.10      311  |   +1.20  694 |   -0.11 1744 |  +10.82  681 |  James Madison
1023  Amaya Williams            =  +1.10      163  |   +0.25 1340 |   +0.84  844 |  +20.54  335 |  Arizona St.
1024  Emmah McAmis              =  +1.10      323  |   +1.16  722 |   -0.06 1697 |   +5.42 1043 |  ETSU
1025  Marta Moscarella          =  +1.09      183  |   +2.08  334 |   -0.98 2573 |   +7.88  856 |  Xavier
1026  Heloisa Carrera           =  +1.09      306  |   +0.88  876 |   +0.21 1409 |  +18.68  396 |  Arizona St.
1027  Gracyn Lovette            =  +1.09      377  |   +0.39 1240 |   +0.70  964 |   -1.42 1635 |  Lehigh
1028  Macy Spencer              =  +1.08      437  |   -0.29 1853 |   +1.38  485 |   +6.32  966 |  VCU
1029  Kate Amelotte             =  +1.08      221  |   -0.36 1920 |   +1.45  448 |   +0.52 1460 |  Creighton
1030  Kortney Doman             =  +1.08      407  |   +0.38 1244 |   +0.70  971 |   -0.97 1598 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Tierney Madigan           =  +1.08      315  |   +1.70  450 |   -0.62 2240 |   -3.21 1790 |  Milwaukee
1032  Mia Broom                 =  +1.08      420  |   +1.13  735 |   -0.05 1685 |   +4.51 1119 |  Columbia
1033  Meri Kanerva              =  +1.08      465  |   +0.09 1483 |   +0.99  717 |   +2.85 1247 |  Xavier
1034  Ines Bettencourt          =  +1.07      363  |   -0.06 1622 |   +1.13  628 |   +1.89 1329 |  Gonzaga
1035  Ally Hollifield           =  +1.07      319  |   +0.07 1497 |   +1.00  712 |   +7.62  872 |  Western Caro.
1036  Samirah Mamoudou          =  +1.07      215  |   +1.66  466 |   -0.59 2211 |   -4.09 1864 |  Jacksonville
1037  Giana Hoddinott           =  +1.06      205  |   +0.31 1303 |   +0.76  919 |   +6.32  967 |  Rider
1038  Aroa Mangas               =  +1.06      142  |   +0.26 1333 |   +0.80  876 |   -6.19 2058 |  South Alabama
1039  Yasmeen Schmidt           =  +1.06      199  |   +0.83  910 |   +0.23 1388 |   +8.25  826 |  Grand Canyon
1040  Tiara Bellamy             =  +1.05      271  |   +0.66 1035 |   +0.39 1220 |   +6.78  933 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Ella Trinkaus             =  +1.04      204  |   +0.15 1420 |   +0.89  805 |   +5.27 1059 |  St. Bonaventure
1042  Tessa Liggio              =  +1.04      320  |   +1.42  590 |   -0.38 2007 |   -0.17 1518 |  Bucknell
1043  Kyla Hollier              =  +1.04      114  |   +0.13 1437 |   +0.90  795 |  +14.15  541 |  Colorado St.
1044  Meredith Tippner          =  +1.04      338  |   -0.23 1789 |   +1.26  543 |   +7.00  914 |  High Point
1045  Maia Jones                =  +1.03      339  |   +2.55  221 |   -1.52 2875 |   +1.16 1400 |  Santa Clara
1046  Chelsea Bishop            =  +1.03      227  |   +1.22  686 |   -0.19 1834 |   +1.45 1375 |  UT Arlington
1047  Bailey Flavell            =  +1.02      367  |   +0.86  891 |   +0.16 1459 |   -3.90 1847 |  Hawaii
1048  Jordan Wood               =  +1.02      124  |   +0.54 1132 |   +0.49 1130 |   +8.59  814 |  Duke
1049  Rose Simpson              =  +1.02      210  |   +0.95  825 |   +0.06 1570 |   +1.32 1385 |  UNC Greensboro
1050  Ava Zediker               =  +1.02      453  |   +1.47  566 |   -0.46 2095 |   +0.10 1499 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  E'Marriha Johnson         =  +1.02      203  |   +1.68  460 |   -0.66 2277 |  +13.77  554 |  Louisiana Tech
1052  Alexis Cortez             =  +1.01      367  |   +0.93  840 |   +0.08 1547 |   +2.11 1313 |  Air Force
1053  Shay Ijiwoye              =  +1.01      510  |   +0.83  915 |   +0.19 1444 |   -4.70 1935 |  Stanford
1054  Talia Maxwell             =  +1.01      260  |   +1.66  467 |   -0.65 2263 |   +0.78 1434 |  Cal St. Fullerton
1055  Carmaya Bowman            =  +1.01      178  |   +0.10 1468 |   +0.91  786 |   -3.27 1794 |  Mercyhurst
1056  CJ Latta                  =  +1.01      225  |   +1.61  497 |   -0.60 2215 |   +5.15 1068 |  Boise St.
1057  Carleigh Wenzel           =  +1.01      197  |   +0.06 1511 |   +0.95  755 |  +23.55  254 |  Virginia Tech
1058  Kennedy Holman            =  +1.00      147  |   -0.72 2227 |   +1.72  346 |  +12.59  602 |  Oregon
1059  Maryn Archer              =  +1.00      101  |   +0.08 1491 |   +0.92  775 |  +11.82  634 |  Colorado St.
1060  Jessica Petrie            =  +1.00      188  |   +0.37 1256 |   +0.63 1023 |  +15.65  486 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jing Xuan Zheng           =  +1.00      394  |   -0.36 1922 |   +1.36  490 |  -10.22 2334 |  Tennessee St.
1062  Addison Rhodes            =  +1.00      266  |   +1.36  623 |   -0.36 1986 |  +11.01  664 |  Fairfield
1063  Pinja Paananen            =  +1.00      101  |   +0.30 1308 |   +0.70  970 |  +10.64  692 |  Sacramento St.
1064  Lyriq Mastin              =  +0.99      216  |   -0.05 1613 |   +1.04  688 |   +3.35 1212 |  Tennessee Tech
1065  Jade Jones                =  +0.99      301  |   -0.76 2262 |   +1.75  332 |   +6.91  923 |  Cincinnati
1066  Olivia Olson              =  +0.99      393  |   +0.28 1320 |   +0.71  960 |   +5.63 1023 |  Marshall
1067  Elise Horne               =  +0.99      130  |   +0.83  912 |   +0.16 1462 |   -6.08 2050 |  UTRGV
1068  Destiny Thomas            =  +0.99      253  |   +0.80  934 |   +0.19 1440 |   +5.06 1077 |  Memphis
1069  Amari Worsham             =  +0.98      108  |   -0.23 1790 |   +1.21  573 |   +0.51 1461 |  Liberty
1070  Asha Nightingale          =  +0.98      208  |   +0.15 1426 |   +0.83  851 |   +4.73 1106 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Krista Lukasevica         =  +0.98      183  |   -0.27 1830 |   +1.25  552 |   +3.36 1210 |  UTEP
1072  Allie Daniels             =  +0.98      258  |   +2.07  339 |   -1.09 2647 |  -12.21 2473 |  Wright St.
1073  Monet Dance               =  +0.98      225  |   +0.30 1305 |   +0.68  985 |   +5.40 1045 |  William & Mary
1074  Dora Kastl                =  +0.98      224  |   +1.20  696 |   -0.22 1860 |   +6.43  958 |  Yale
1075  Marta Fernandez           =  +0.98      240  |   +1.11  741 |   -0.14 1776 |   +6.20  982 |  Cincinnati
1076  Brooke Nichelson          =  +0.97      176  |   +0.50 1164 |   +0.48 1138 |   +7.92  853 |  Eastern Ky.
1077  Paulina Hernandez         =  +0.97      261  |   +0.43 1209 |   +0.54 1088 |   -2.47 1724 |  Youngstown St.
1078  Avery Sussex              =  +0.97      377  |   +0.37 1255 |   +0.60 1039 |   +0.03 1502 |  UC Davis
1079  Kayl Petersen             =  +0.97      344  |   +0.64 1051 |   +0.32 1285 |   +4.32 1135 |  Marquette
1080  Raina McGowens            =  +0.96      348  |   +0.42 1214 |   +0.54 1086 |   +8.82  796 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Chikae Desdunes           =  +0.96      194  |   +0.09 1476 |   +0.87  824 |  +18.95  383 |  Rutgers
1082  Kaylyn Buchanon           =  +0.96      109  |   +0.69 1008 |   +0.27 1343 |   +5.27 1058 |  Western Mich.
1083  Krystal Arnason           =  +0.95      254  |   +0.05 1518 |   +0.90  801 |   +2.53 1277 |  Idaho St.
1084  Laine McGurk              =  +0.95      367  |   +0.04 1524 |   +0.91  789 |   +5.36 1049 |  Drexel
1085  Paris Gilmore             =  +0.95      184  |   +0.95  829 |   -0.00 1630 |   +8.26  824 |  Marshall
1086  Jessica Ajayi             =  +0.94      135  |   +0.84  908 |   +0.11 1515 |   +7.98  848 |  San Diego
1087  Jayda McNabb              =  +0.94      391  |   +0.49 1170 |   +0.46 1158 |   +2.06 1317 |  Air Force
1088  Mary Hollensteiner        =  +0.94      214  |   -0.15 1713 |   +1.09  658 |   +3.69 1184 |  Harvard
1089  Kynnedi Davis             =  +0.94      349  |   +0.87  882 |   +0.07 1564 |   +6.40  961 |  Southern Ill.
1090  Kailyn Gilbert            =  +0.94      464  |   -0.20 1763 |   +1.14  621 |   +8.95  788 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Olivia Ostoni             =  +0.94      227  |   -0.22 1782 |   +1.16  605 |   -0.64 1562 |  La Salle
1092  Emma Leon                 =  +0.94      140  |   +0.71  994 |   +0.23 1386 |   -0.75 1571 |  Liberty
1093  Amelia Pfeiffer           =  +0.93      151  |   +0.36 1264 |   +0.58 1065 |   +6.24  975 |  Tennessee Tech
1094  Jovana Jevtovic           =  +0.93      137  |   +0.89  869 |   +0.05 1584 |  +16.61  461 |  California
1095  Abigail Casper            =  +0.93      192  |   +0.45 1186 |   +0.48 1137 |   -0.23 1526 |  Holy Cross
1096  Mia Kalich                =  +0.93      295  |   +0.50 1157 |   +0.43 1187 |   -0.53 1552 |  Youngstown St.
1097  Ja'Kyah Smith             =  +0.93      297  |   -0.24 1799 |   +1.17  602 |  +17.36  437 |  Tulane
1098  Athena Tomlinson          =  +0.93      474  |   +0.14 1433 |   +0.79  886 |   +3.28 1217 |  Boston College
1099  Eleonora Villa            =  +0.93      384  |   -0.29 1857 |   +1.22  569 |   -2.95 1768 |  Washington St.
1100  Amina Gray                =  +0.93      430  |   +0.12 1449 |   +0.81  870 |   +0.74 1440 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Amiyah Buchanan           =  +0.93      217  |   +0.66 1033 |   +0.26 1350 |   -4.48 1910 |  Southern Ind.
1102  Kennedy Harris            =  +0.92      265  |   -0.00 1564 |   +0.93  773 |  +13.27  576 |  West Virginia
1103  Madison Naro              =  +0.92      294  |   +0.26 1335 |   +0.66  994 |   +6.55  950 |  UC Santa Barbara
1104  Millie Pearson            =  +0.92      128  |   +0.62 1068 |   +0.30 1309 |   -8.77 2244 |  Morehead St.
1105  Caia Rose                 =  +0.92      214  |   -0.01 1570 |   +0.93  771 |  +18.80  390 |  Wisconsin
1106  Jazmyne Jackson           =  +0.92      348  |   +1.71  448 |   -0.79 2402 |   -0.64 1563 |  Louisiana
1107  Hadley Thul               =  +0.92      306  |   +1.53  536 |   -0.61 2234 |   -0.77 1573 |  South Dakota St.
1108  Kendall Perry             =  +0.91      119  |   -0.04 1601 |   +0.95  751 |  +12.09  627 |  Georgetown
1109  Erica Carr                =  +0.91      276  |   +0.79  940 |   +0.12 1507 |   -8.98 2253 |  Northwestern St.
1110  Courtenay Lee             =  +0.90      110  |   -0.23 1795 |   +1.14  623 |   -9.38 2277 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Greta Ramon               =  +0.90      184  |   -0.25 1810 |   +1.16  612 |   +0.60 1455 |  North Ala.
1112  Maliyah Meeks             =  +0.90      163  |   +0.77  947 |   +0.13 1494 |   -2.82 1758 |  Troy
1113  KaMyra Barber             =  +0.90      229  |   +0.31 1301 |   +0.59 1046 |   +4.52 1117 |  North Texas
1114  Jasmyn Lott               =  +0.90      341  |   +1.19  704 |   -0.29 1920 |   -1.46 1637 |  UNLV
1115  Carletta Bennett          =  +0.90      344  |   +0.84  909 |   +0.06 1574 |   -0.50 1547 |  Binghamton
1116  Ivona Djikanovic          =  +0.90      329  |   +0.96  823 |   -0.06 1699 |   +5.34 1052 |  St. Bonaventure
1117  Filippa Tilliander        =  +0.89      151  |   -0.85 2338 |   +1.75  330 |  +10.47  698 |  Oregon
1118  Kaelyn Hamilton           =  +0.89      341  |   +1.55  521 |   -0.67 2279 |   +7.30  883 |  Houston
1119  Laia Crespin Pastor       =  +0.88      348  |   +1.05  773 |   -0.17 1809 |   +5.73 1015 |  VCU
1120  Elisabeth Aegisdottir     =  +0.88      224  |   +0.66 1031 |   +0.22 1406 |   -3.17 1786 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Awa Fane                  =  +0.88      174  |   -0.59 2120 |   +1.47  439 |   +5.46 1040 |  Stony Brook
1122  Helena Danielewicz        =  +0.88      250  |   +0.88  878 |   +0.00 1628 |   +7.45  877 |  Wake Forest
1123  Princess Okafor Nweze     =  +0.88      173  |   +0.39 1239 |   +0.49 1128 |   -0.53 1553 |  CSUN
1124  Helen Holley              =  +0.87      208  |   +0.44 1205 |   +0.44 1171 |   -3.84 1841 |  Ball St.
1125  Olivia Schmitt            =  +0.87      100  |   +0.33 1283 |   +0.54 1091 |  +16.70  453 |  Syracuse
1126  Evyn Carrier              =  +0.87      190  |   +1.38  611 |   -0.51 2139 |   +9.95  725 |  UIC
1127  Kirston Verhulst          =  +0.87      378  |   +0.71  997 |   +0.16 1461 |   -0.20 1523 |  Middle Tenn.
1128  Evie Bruce                =  +0.86      150  |   +0.73  975 |   +0.13 1492 |  +10.85  677 |  Chattanooga
1129  Ava Card                  =  +0.86      236  |   +0.65 1049 |   +0.21 1410 |   +9.46  757 |  Chattanooga
1130  Bailey Tabeling           =  +0.86      288  |   +0.76  953 |   +0.09 1535 |   -0.96 1597 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Tamya Smith               =  +0.86      238  |   +1.77  430 |   -0.92 2524 |   +3.84 1171 |  Memphis
1132  Shamira Morton            =  +0.85      177  |   +0.92  849 |   -0.07 1700 |   +3.49 1202 |  Seton Hall
1133  Kaemyn Bekemeier          =  +0.85      423  |   -0.67 2191 |   +1.53  411 |   +5.63 1025 |  Missouri St.
1134  Lilli Barnes              =  +0.85      346  |   +1.08  759 |   -0.23 1861 |   -3.45 1812 |  Ball St.
1135  Ellie McDermid            =  +0.85      445  |   -0.66 2184 |   +1.51  420 |   -1.20 1619 |  Bradley
1136  Sophia Askew-Goncalves    =  +0.85      115  |   +0.71  990 |   +0.14 1487 |  -10.99 2399 |  Grambling
1137  Denza Allen               =  +0.85      287  |   +1.11  743 |   -0.26 1902 |   -6.81 2099 |  Valparaiso
1138  Piper Engelby             =  +0.85      351  |   -0.28 1839 |   +1.13  631 |   +4.84 1097 |  NJIT
1139  Cerina Rolle              =  +0.85      423  |   +0.93  842 |   -0.08 1720 |   -1.81 1669 |  FGCU
1140  Nataliyah Gray            =  +0.84      222  |   +0.14 1431 |   +0.70  961 |  +14.78  514 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Bailey Hape               =  +0.84      161  |   -0.05 1614 |   +0.90  804 |   -3.74 1828 |  Samford
1142  Taya Ellis                =  +0.84      246  |   -0.28 1843 |   +1.12  636 |  +18.53  401 |  Butler
1143  Ajong Lual                =  +0.84      100  |   -0.02 1583 |   +0.86  832 |   +9.32  768 |  Sacramento St.
1144  Kadidia Toure             =  +0.84      133  |   +1.17  714 |   -0.33 1952 |  +21.07  315 |  Wisconsin
1145  Ann Zachariah             =  +0.83      272  |   +0.85  898 |   -0.02 1652 |   +8.65  809 |  VCU
1146  Marina Radocaj            =  +0.83      175  |   -0.32 1877 |   +1.15  614 |   +1.50 1369 |  Pacific
1147  Casey Harter              =  +0.83      493  |   +2.26  280 |   -1.43 2837 |   +4.38 1129 |  Northwestern
1148  Kimmie Hicks              =  +0.83      162  |   +0.57 1116 |   +0.26 1349 |  +10.44  701 |  UNCW
1149  Aurora Almón              =  +0.83      126  |   -0.16 1728 |   +0.99  718 |  +15.59  489 |  Florida
1150  Danae Powell              =  +0.83      332  |   -1.34 2682 |   +2.16  202 |   +6.02  997 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Gerda Raulusaityte        =  +0.83      273  |   +0.40 1229 |   +0.43 1190 |   +4.98 1087 |  Arizona
1152  Makena Christian          =  +0.83      179  |   +0.86  893 |   -0.03 1668 |  +23.93  241 |  Minnesota
1153  Mya Kone                  =  +0.82      428  |   -0.71 2221 |   +1.53  406 |   +0.67 1450 |  Middle Tenn.
1154  Cail Jahnke               =  +0.82      109  |   -0.19 1750 |   +1.00  711 |  +18.32  407 |  Colorado
1155  Angelina Nice             =  +0.82      334  |   -1.21 2611 |   +2.02  243 |   -6.17 2055 |  Radford
1156  Ashleigh Connor           =  +0.81      352  |   +0.50 1156 |   +0.31 1298 |  +10.44  702 |  Iowa St.
1157  Laterria Green            =  +0.81      103  |   +0.08 1493 |   +0.74  935 |   +1.10 1410 |  Longwood
1158  Erin Condron              =  +0.81      313  |   +0.17 1399 |   +0.64 1007 |   +0.94 1421 |  UC San Diego
1159  Hilary Behrens            =  +0.81      129  |   +1.81  421 |   -1.00 2587 |   +0.64 1452 |  South Dakota St.
1160  Pien Steenbergen          =  +0.81      209  |   -0.71 2219 |   +1.52  415 |   +8.09  838 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Lexi Carlsen              =  +0.81      285  |   +1.19  703 |   -0.38 2011 |   -0.43 1544 |  Drake
1162  Evelyn McKnight           =  +0.80      290  |   +0.47 1180 |   +0.33 1277 |   -1.70 1661 |  Youngstown St.
1163  Ritorya Tamilo            =  +0.80      316  |   -0.12 1693 |   +0.92  782 |   -4.22 1880 |  Hawaii
1164  Yu Han Lin                =  +0.80      360  |   +0.80  928 |   -0.01 1641 |   +2.49 1279 |  Marquette
1165  Gabbie Grooms             =  +0.79      303  |   +0.03 1531 |   +0.76  918 |   +8.62  812 |  Chattanooga
1166  Macey Fegan               =  +0.79      333  |   +1.09  751 |   -0.31 1931 |   -6.14 2052 |  Akron
1167  Angela Williams           =  +0.79      281  |   +0.30 1307 |   +0.49 1127 |   +5.35 1051 |  UMBC
1168  Zoe Shaw                  =  +0.79      120  |   +0.56 1121 |   +0.23 1392 |  +13.23  577 |  UC Santa Barbara
1169  Deborah Davenport         =  +0.79      152  |   -1.01 2457 |   +1.80  313 |  +18.38  406 |  Arizona St.
1170  Sharnecce Currie-Jelks    =  +0.78      390  |   +1.59  504 |   -0.81 2417 |  +10.16  712 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Olivia Fleming            =  +0.78      301  |   -0.04 1606 |   +0.82  860 |   -1.08 1606 |  Lehigh
1172  Reagan Jackson            =  +0.78      237  |   -0.13 1699 |   +0.90  794 |   +5.15 1069 |  Cincinnati
1173  Brilee Price              =  +0.78      198  |   -0.45 1991 |   +1.23  564 |   +4.99 1084 |  Austin Peay
1174  Cori Allen                =  +0.77      260  |   +0.88  877 |   -0.10 1742 |   +7.04  906 |  Dayton
1175  Anna Foley                =  +0.77      244  |   +0.83  913 |   -0.06 1694 |   -0.16 1517 |  Villanova
1176  Amanda Muse               =  +0.77      118  |   +0.65 1045 |   +0.12 1503 |  +17.11  445 |  UCLA
1177  Jacklynn Hosier           =  +0.77      345  |   +1.15  727 |   -0.38 2002 |   +4.98 1085 |  Vermont
1178  Kyra Anderson             =  +0.77      300  |   +0.75  968 |   +0.02 1604 |  +16.78  451 |  Texas St.
1179  Juliana Rodger            =  +0.77      199  |   +1.41  601 |   -0.64 2253 |   -2.81 1755 |  Morehead St.
1180  Seleh Harmon              =  +0.77      307  |   +1.17  713 |   -0.40 2029 |   +4.97 1088 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Samara Morrow             =  +0.76      175  |   +1.37  616 |   -0.61 2230 |  +13.48  566 |  Abilene Christian
1182  Stella Sakalas            =  +0.76      116  |   +0.98  817 |   -0.21 1856 |  +18.87  387 |  BYU
1183  Shariah Gailes            =  +0.76      264  |   +0.87  883 |   -0.11 1747 |   -1.13 1611 |  Canisius
1184  Trinity Rowe              =  +0.76      331  |   +1.42  589 |   -0.67 2282 |   -0.37 1536 |  Western Ky.
1185  Emerie Bohanon            =  +0.76      138  |   +0.80  929 |   -0.05 1682 |   +4.54 1115 |  Central Ark.
1186  Brianna Mead              =  +0.75      277  |   +1.09  754 |   -0.33 1950 |   -3.29 1796 |  North Florida
1187  Yahmani McKayle           =  +0.75      410  |   +0.10 1467 |   +0.65  999 |   +2.14 1310 |  Massachusetts
1188  Aili Tanke                =  +0.75      383  |   +0.40 1230 |   +0.35 1258 |   -5.88 2031 |  Nevada
1189  Princess Moody            =  +0.75      417  |   -1.59 2809 |   +2.34  154 |   -4.70 1934 |  Providence
1190  Leah Keyes                =  +0.75      129  |   -0.22 1776 |   +0.97  735 |   +6.40  962 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Kearra Jones              =  +0.75      248  |   -0.40 1949 |   +1.15  617 |   -0.44 1545 |  Howard
1192  Sophia Loden              =  +0.75      297  |   +1.12  740 |   -0.37 1991 |   -4.96 1953 |  Southern Ind.
1193  Alli Robertson            =  +0.75      113  |   +0.97  819 |   -0.22 1858 |   -0.72 1569 |  Southern Ind.
1194  Crislyn Rose              =  +0.74      458  |   +1.61  498 |   -0.86 2473 |   +0.32 1477 |  Arkansas St.
1195  Jordyn DeVaughn           =  +0.73      302  |   +0.63 1066 |   +0.10 1521 |   +2.80 1254 |  Air Force
1196  Reese Zemitis             =  +0.73      351  |   +1.17  716 |   -0.44 2067 |   -1.12 1610 |  Bucknell
1197  Kennedy Umeh              =  +0.73      156  |   -0.35 1911 |   +1.08  663 |   -3.77 1835 |  Stanford
1198  Camila De Pool            =  +0.73      130  |   +0.27 1330 |   +0.46 1155 |   -2.62 1738 |  Col. of Charleston
1199  Layla Hays                =  +0.72      107  |   -0.40 1950 |   +1.12  635 |  +22.46  281 |  Iowa
1200  Kaylee Yarbrough          =  +0.72      294  |   +0.48 1174 |   +0.24 1373 |   -5.20 1975 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Amya Moody                =  +0.72      117  |   +0.61 1077 |   +0.12 1508 |   -0.39 1541 |  CSUN
1202  Kyiah Prestridge          =  +0.72      307  |   +1.11  742 |   -0.39 2018 |  +10.74  686 |  Arkansas
1203  Maddy Potts               =  +0.72      215  |   -0.12 1686 |   +0.84  846 |   -2.41 1717 |  Saint Joseph's
1204  Aolani Woldai             =  +0.72      267  |   -0.82 2308 |   +1.54  405 |   +3.56 1200 |  UTEP
1205  Zachara Perkins           =  +0.72      430  |   +0.92  850 |   -0.20 1846 |  +16.66  458 |  Rutgers
1206  Jaelynn Scott             =  +0.72      104  |   -0.03 1592 |   +0.74  930 |  +20.37  338 |  Tulsa
1207  Angelica Velez            =  +0.72      229  |   +0.37 1252 |   +0.34 1269 |   +9.88  730 |  Syracuse
1208  Rylie Hite                =  +0.72      234  |   +0.80  932 |   -0.09 1728 |   -0.11 1512 |  East Carolina
1209  Maren Westin              =  +0.71      126  |   +0.21 1378 |   +0.51 1115 |   +7.76  865 |  Green Bay
1210  Keira Scott               =  +0.71      238  |   -0.38 1934 |   +1.09  657 |  +12.30  614 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Emily Robinson            =  +0.70      493  |   +1.24  675 |   -0.54 2173 |   +9.31  769 |  Arkansas
1212  Julia Karpell             =  +0.70      202  |   +0.50 1162 |   +0.20 1426 |   +5.80 1011 |  Rider
1213  Believe Tshibangu         =  +0.70      207  |   +0.25 1345 |   +0.45 1165 |   -6.15 2053 |  Eastern Mich.
1214  Sofia Alonso              =  +0.69      383  |   +2.45  246 |   -1.75 2957 |   +5.93 1004 |  California Baptist
1215  Ilse de Vries             =  +0.69      186  |   +0.26 1337 |   +0.43 1184 |   -2.24 1701 |  Stanford
1216  Emma Zuccon               =  +0.69      220  |   +0.70 1000 |   -0.02 1651 |   -4.48 1909 |  UAlbany
1217  Olivia Moore              =  +0.69      231  |   +0.97  818 |   -0.29 1916 |  -10.75 2366 |  Northern Ariz.
1218  Angelina Hodgens          =  +0.68      112  |   -0.41 1960 |   +1.10  651 |   -6.65 2089 |  Sacred Heart
1219  Angela Carroll            =  +0.68      261  |   +0.86  890 |   -0.18 1825 |   +1.71 1350 |  Arkansas St.
1220  Tristan Rickenbacker      =  +0.68      170  |   +0.48 1176 |   +0.20 1419 |   +0.34 1473 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Vanessa Harris            =  +0.68      403  |   +0.68 1018 |   -0.01 1643 |  +11.38  652 |  Florida
1222  Felicia Jacobs            =  +0.68      208  |   -1.16 2575 |   +1.84  302 |   +3.89 1164 |  Hofstra
1223  Jaeda Murphy              =  +0.67      319  |   -0.03 1591 |   +0.70  969 |   -3.42 1806 |  Milwaukee
1224  Eva Levingston            =  +0.67      220  |   +0.84  905 |   -0.17 1811 |   -1.66 1654 |  Robert Morris
1225  Samantha Serrano          =  +0.67      214  |   -0.25 1806 |   +0.92  781 |   -0.80 1579 |  East Texas A&M
1226  Jocelyn Schiller          =  +0.67      323  |   +0.75  959 |   -0.08 1725 |   -0.35 1533 |  North Dakota St.
1227  Jayla McClinton           =  +0.67      225  |   +1.39  607 |   -0.72 2325 |   -1.24 1622 |  SIUE
1228  Carmen Morales Romero     =  +0.67      243  |   +1.15  728 |   -0.48 2114 |   +8.12  835 |  Southern Ill.
1229  Tina Njike                =  +0.66      320  |   -0.01 1571 |   +0.67  989 |   +5.22 1061 |  Penn
1230  Sumayah Sugapong          =  +0.66      374  |   +0.78  945 |   -0.12 1755 |   +6.14  987 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jania Akins               =  +0.65      138  |   -0.07 1628 |   +0.72  949 |   -2.26 1705 |  Canisius
1232  Jasmine Timmerson         =  +0.65      190  |   -0.29 1844 |   +0.94  763 |   +3.96 1157 |  Davidson
1233  Sammie Wagner             =  +0.65      293  |   +1.48  556 |   -0.83 2436 |   +2.74 1256 |  San Diego
1234  Amourie Porter            =  +0.64      329  |   +0.63 1065 |   +0.02 1610 |   +8.81  800 |  South Fla.
1235  Morgan Hawkins            =  +0.64      221  |   +0.43 1212 |   +0.22 1407 |  -12.39 2481 |  Northern Ariz.
1236  Madisyn Jordan            =  +0.64      182  |   -0.47 2013 |   +1.11  645 |   +6.69  939 |  Wake Forest
1237  PATIENCE JOHN             =  +0.64      123  |   +0.20 1382 |   +0.44 1176 |  -12.06 2466 |  UMES
1238  Doneelah Washington       =  +0.63      310  |   +0.06 1510 |   +0.57 1068 |  +19.55  359 |  Ole Miss
1239  Samira Khalil             =  +0.63      122  |   +1.89  395 |   -1.26 2756 |   +3.28 1218 |  Elon
1240  Daisia Mitchell           =  +0.63      268  |   -1.40 2717 |   +2.02  242 |   -2.22 1698 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Emilie Bessell            =  +0.62      320  |   +0.50 1163 |   +0.12 1500 |   +3.48 1206 |  Davidson
1242  Mia James                 =  +0.62      291  |   +0.31 1302 |   +0.31 1296 |   -6.50 2080 |  Col. of Charleston
1243  Larissa Hubbard           =  +0.62      143  |   -1.37 2697 |   +1.99  253 |   +5.07 1075 |  Lamar University
1244  Zoe Stewart               =  +0.62      474  |   +0.85  897 |   -0.23 1876 |   -2.00 1685 |  Howard
1245  Olivia Kulyk              =  +0.61      239  |   -0.36 1918 |   +0.98  727 |   +5.05 1078 |  Fordham
1246  Kylee Hunt                =  +0.61      392  |   -0.43 1975 |   +1.04  690 |   -7.44 2147 |  ULM
1247  Luna Ueda                 =  +0.61      398  |   -0.12 1688 |   +0.74  936 |   +3.89 1162 |  Eastern Ky.
1248  Mahliya Wilson            =  +0.61      106  |   +0.19 1385 |   +0.42 1196 |   +1.08 1412 |  Seattle U
1249  Whitney Hart              =  +0.61      260  |   +0.47 1177 |   +0.14 1482 |   +5.68 1018 |  Southern Miss.
1250  Lauren Bailey             =  +0.61      166  |   -0.82 2311 |   +1.43  457 |  +12.01  629 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Avory DeCoite             =  +0.61      122  |   +0.14 1434 |   +0.47 1143 |   -0.83 1586 |  Montana
1252  Asani Ceaser              =  +0.61      219  |   +0.64 1054 |   -0.03 1667 |   +2.05 1318 |  Harvard
1253  Elizabeth Gentry          =  +0.61      285  |   -1.32 2672 |   +1.92  271 |   +1.43 1379 |  Utah Valley
1254  Charlotte Tuhy            =  +0.60      158  |   +0.38 1247 |   +0.22 1401 |   -0.79 1578 |  Stanford
1255  Sarah Miller              =  +0.59      209  |   -0.44 1986 |   +1.04  691 |   +3.74 1179 |  UC Irvine
1256  Zuri Ransom               =  +0.59      273  |   -0.18 1740 |   +0.77  908 |   +0.28 1481 |  Western Mich.
1257  Kylie Ray                 =  +0.59      467  |   +0.91  854 |   -0.32 1940 |   +2.43 1286 |  San Diego
1258  Karolina Padilla          =  +0.59      227  |   -0.62 2149 |   +1.21  574 |   -5.41 1997 |  Denver
1259  Makayla Jackson           =  +0.59      420  |   -0.49 2029 |   +1.08  665 |   -3.37 1802 |  Detroit Mercy
1260  Yakiya Milton             =  +0.58      126  |   +0.65 1043 |   -0.07 1711 |  +13.45  568 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Marta Forsline            =  +0.58      334  |   +0.45 1189 |   +0.13 1495 |   -1.15 1614 |  UC Davis
1262  Reagan Wilson             =  +0.58      185  |   +0.79  937 |   -0.21 1855 |   +3.64 1191 |  Toledo
1263  Kaitlin Cassidy           =  +0.58      191  |   +0.30 1304 |   +0.28 1327 |   -2.30 1708 |  SIUE
1264  Hailee Swain              =  +0.58      422  |   -0.15 1721 |   +0.73  939 |   -2.31 1711 |  Stanford
1265  Mallory Miller            =  +0.57      150  |   +0.75  965 |   -0.17 1815 |  +19.95  348 |  Florida
1266  Bailey Barnhard           =  +0.57      370  |   +0.38 1242 |   +0.19 1446 |   +3.73 1180 |  San Diego St.
1267  Isaline Alexander         =  +0.57      142  |   +0.57 1109 |   -0.01 1639 |  +23.36  260 |  Michigan St.
1268  Belle Ratliff             =  +0.57      228  |   +0.07 1495 |   +0.50 1121 |   -4.37 1895 |  North Florida
1269  Mary-Kate Tshibuabua      =  +0.57      294  |   +1.09  755 |   -0.52 2149 |   +5.99  999 |  George Mason
1270  Maja Uranker              =  +0.56      125  |   +0.37 1259 |   +0.20 1427 |  +23.21  262 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Chauncey Andersen         =  +0.56      196  |   -0.35 1902 |   +0.91  791 |   +7.48  875 |  UC Santa Barbara
1272  Claudia Acin              =  +0.56      165  |   +2.03  348 |   -1.47 2855 |   -3.16 1785 |  Liberty
1273  Teagan Erickson           =  +0.56      141  |   +0.32 1292 |   +0.24 1371 |   +0.28 1480 |  Montana St.
1274  Cambree Blackham          =  +0.56      325  |   -0.57 2101 |   +1.12  632 |   -0.15 1515 |  Utah Valley
1275  Naomy Zonzon-Huyghe       =  +0.56      192  |   -1.07 2508 |   +1.63  376 |   +5.17 1067 |  UC Santa Barbara
1276  Gabby Reynolds            =  +0.55      361  |   +1.15  729 |   -0.60 2220 |   +3.89 1166 |  George Washington
1277  Breauna Ware              =  +0.55      387  |   +0.31 1299 |   +0.23 1381 |   +4.18 1140 |  Wake Forest
1278  Addisen Mastriano         =  +0.54      107  |   +0.15 1419 |   +0.39 1218 |   -5.51 2001 |  Detroit Mercy
1279  Akeelah Lafleur           =  +0.54      125  |   -0.22 1780 |   +0.76  917 |   +3.38 1208 |  Towson
1280  Jordan Barnes             =  +0.54      111  |   +0.56 1124 |   -0.02 1658 |   +4.37 1130 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Ayala Oren                =  +0.53      435  |   +0.16 1409 |   +0.37 1241 |   +4.80 1100 |  Duquesne
1282  Milana Nenadic            =  +0.53      108  |   +1.05  774 |   -0.52 2148 |   +0.72 1443 |  Seattle U
1283  KK Brodie                 =  +0.53      269  |   -0.23 1787 |   +0.76  921 |   -7.60 2165 |  Belmont
1284  Alli Zajac                =  +0.53      186  |   +1.56  513 |   -1.04 2616 |   -7.08 2117 |  Eastern Mich.
1285  Danika Galea              =  +0.53      106  |   +0.08 1489 |   +0.45 1163 |   -3.14 1783 |  Utah St.
1286  Carrington Jones          =  +0.53      320  |   +0.74  973 |   -0.21 1852 |  -14.24 2576 |  Southeast Mo. St.
1287  Emma Lizotte              =  +0.53      125  |   -0.27 1825 |   +0.79  883 |   +0.56 1457 |  Holy Cross
1288  Indiah Hutchinson         =  +0.53      107  |   +0.53 1138 |   -0.00 1632 |   -0.71 1567 |  Howard
1289  Jada Gay                  =  +0.52      237  |   -0.24 1797 |   +0.76  920 |   +7.17  894 |  Southern Miss.
1290  Natalie Ramsey            =  +0.52      124  |   +0.09 1475 |   +0.43 1192 |   +5.88 1006 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Terrayah McCoy            =  +0.52      250  |   +1.22  685 |   -0.70 2309 |   -3.80 1838 |  East Texas A&M
1292  Isabella Wesley           =  +0.52      294  |   +0.34 1279 |   +0.18 1448 |   +0.03 1503 |  Brown
1293  Grace Booth               =  +0.52      318  |   +1.03  789 |   -0.51 2134 |   +2.94 1238 |  USC Upstate
1294  Brittany Harshaw          =  +0.52      386  |   +0.98  815 |   -0.46 2098 |   +7.68  868 |  Kansas
1295  Keiara Gregory            =  +0.52      112  |   -0.67 2188 |   +1.18  593 |   +3.78 1177 |  Bethune-Cookman
1296  Nia Scott                 =  +0.52      339  |   -0.27 1821 |   +0.78  898 |   +6.94  922 |  Bryant
1297  Alden Yergey              =  +0.52      192  |   +0.80  936 |   -0.28 1914 |   +7.96  849 |  UMBC
1298  Ari Woodard               =  +0.51      311  |   +0.71  992 |   -0.20 1840 |   +1.61 1360 |  Seton Hall
1299  Janae Kent                =  +0.51      313  |   +0.57 1110 |   -0.06 1696 |   +5.06 1076 |  Texas A&M
1300  Miyah Verse               =  +0.51      372  |   +0.22 1369 |   +0.29 1310 |   +7.09  899 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Eve Alexander             =  +0.51      181  |   -0.30 1859 |   +0.81  867 |   -0.89 1591 |  FGCU
1302  Aurelie Vanderstraeten    =  +0.51      259  |   -0.29 1846 |   +0.80  878 |   -0.99 1600 |  Bowling Green
1303  Jordan Ode                =  +0.51      385  |   +1.18  709 |   -0.67 2290 |   +0.83 1430 |  Georgia Tech
1304  Erin Rodgers              =  +0.50      266  |   +0.77  951 |   -0.26 1903 |   +0.63 1454 |  Fla. Atlantic
1305  Alannah Nerocker          =  +0.50      280  |   -1.85 2953 |   +2.35  153 |   -3.72 1827 |  Bethune-Cookman
1306  Hanna Medina Kajevic      =  +0.50      201  |   -1.84 2944 |   +2.34  156 |   +3.22 1225 |  Cleveland St.
1307  Luisa Vydrova             =  +0.50      300  |   -0.39 1942 |   +0.89  809 |   +4.60 1110 |  Yale
1308  Grace Mbugua              =  +0.50      143  |   +0.22 1366 |   +0.28 1324 |  +23.55  253 |  Louisville
1309  Grace Hintz               =  +0.50      258  |   +1.35  628 |   -0.85 2454 |   +0.17 1492 |  Weber St.
1310  Lev Feiman                =  +0.50      259  |   -0.19 1752 |   +0.68  980 |   +3.59 1197 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Eleecia Carter            =  +0.50      291  |   +1.04  779 |   -0.54 2172 |   +4.96 1089 |  UAB
1312  Journee Harris            =  +0.49      102  |   +0.15 1427 |   +0.35 1260 |   -5.22 1978 |  Southeast Mo. St.
1313  Aicha Bah                 =  +0.49      290  |   +0.34 1275 |   +0.15 1473 |   -3.09 1776 |  Washington St.
1314  Mikayla Werner            =  +0.49      313  |   -1.01 2458 |   +1.50  425 |   -0.87 1589 |  St. Thomas (MN)
1315  Janessa Kelley            =  +0.49      179  |   -0.15 1724 |   +0.64 1008 |  -14.03 2566 |  Alabama A&M
1316  Marta Guilera             =  +0.49      247  |   -0.40 1951 |   +0.89  813 |   -2.82 1756 |  Winthrop
1317  Francie Morris            =  +0.49      279  |   +0.34 1278 |   +0.15 1480 |   -5.04 1959 |  Samford
1318  Gabriela Escorial Ferrero =  +0.48      186  |   +0.46 1182 |   +0.02 1608 |   +2.53 1278 |  Seattle U
1319  Alyvia McCorkle           =  +0.48      301  |   +0.72  984 |   -0.24 1885 |   +4.54 1114 |  Houston
1320  Gabby Wilke               =  +0.48      236  |   -0.34 1900 |   +0.82  862 |   -4.34 1892 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Tatum Woodson             =  +0.47      261  |   -0.56 2099 |   +1.04  693 |   -8.03 2201 |  Belmont
1322  Dominique Nesland         =  +0.47      257  |   +1.66  470 |   -1.19 2711 |   -5.14 1968 |  Montana
1323  E'Zaria Adams             =  +0.47      235  |   +1.92  386 |   -1.46 2850 |   -3.94 1852 |  IU Indy
1324  Alisha Murray             =  +0.46      206  |   -0.85 2335 |   +1.32  513 |  -13.80 2556 |  Alabama A&M
1325  Channah Gannon            =  +0.46      185  |   -0.54 2076 |   +1.00  713 |   -6.26 2061 |  Southern Ind.
1326  Anjanae Richardson        =  +0.46      316  |   +0.91  855 |   -0.45 2085 |   +2.92 1240 |  Memphis
1327  Ivy Brown                 =  +0.46      301  |   -0.00 1562 |   +0.47 1153 |  +11.43  649 |  Fresno St.
1328  Cora Horvath              =  +0.46      297  |   +0.41 1221 |   +0.05 1586 |   -1.68 1657 |  East Texas A&M
1329  Ofir Parpara              =  +0.46      121  |   +0.21 1372 |   +0.25 1364 |   -2.25 1703 |  Akron
1330  Carmen Richardson         =  +0.46      290  |   -1.20 2607 |   +1.66  365 |   +4.54 1113 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kamryn Doty               =  +0.46      311  |   -0.36 1915 |   +0.81  866 |   +2.67 1264 |  Elon
1332  Jayci Rath                =  +0.45      215  |   -0.25 1811 |   +0.71  956 |   +0.77 1435 |  St. Thomas (MN)
1333  Francesca Schiro          =  +0.45      363  |   +0.48 1175 |   -0.03 1666 |   +0.20 1488 |  Siena
1334  Mauriana Hashemian-Orr    =  +0.45      107  |   -0.34 1891 |   +0.79  888 |   +8.81  799 |  UC Santa Barbara
1335  Sophia Mindermann         =  +0.45      320  |   +0.50 1159 |   -0.05 1686 |   -1.95 1678 |  Pacific
1336  Caroline Mullins          =  +0.45      307  |   +0.92  847 |   -0.47 2109 |   -2.48 1726 |  Coastal Carolina
1337  Molly Ladwig              =  +0.44      229  |   -0.50 2040 |   +0.95  754 |   +9.60  747 |  Arizona
1338  Aubrey Hishaw             =  +0.44      219  |   -0.78 2282 |   +1.22  567 |   -7.06 2115 |  Oral Roberts
1339  Destiny Whitaker          =  +0.44      125  |   +0.60 1080 |   -0.16 1803 |   +1.91 1325 |  UIW
1340  Ashley Chea               =  +0.44      383  |   +1.71  444 |   -1.27 2762 |   +4.50 1121 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Mary Amoateng             =  +0.44      472  |   +0.24 1352 |   +0.20 1423 |   +5.37 1048 |  George Mason
1342  N'na Konate               =  +0.44      170  |   +0.19 1384 |   +0.24 1372 |   +5.78 1012 |  George Washington
1343  Madison Roman             =  +0.44      387  |   +0.24 1353 |   +0.20 1425 |   +0.07 1500 |  UAlbany
1344  Brooklyn Hall             =  +0.44      297  |   +0.50 1158 |   -0.07 1702 |   +3.76 1178 |  Marquette
1345  Caroline Dotsey           =  +0.44      311  |   +0.01 1551 |   +0.42 1193 |   +1.73 1347 |  Massachusetts
1346  Emmie Streams-Stevens     =  +0.44      258  |   +0.84  907 |   -0.40 2031 |   -8.66 2238 |  Maine
1347  Tannika Leger-Walker      =  +0.43      112  |   +0.12 1452 |   +0.32 1289 |  -11.15 2412 |  Omaha
1348  Mikaia Litza              =  +0.43      548  |   +1.67  463 |   -1.24 2744 |   +3.12 1229 |  DePaul
1349  Mikayla Johnson           =  +0.43      168  |   +0.63 1064 |   -0.20 1845 |  +10.46  699 |  UCF
1350  Anaiah Jenkins            =  +0.43      158  |   +0.22 1364 |   +0.21 1417 |   -5.81 2026 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Diann Jackson             =  +0.43      198  |   +0.56 1117 |   -0.14 1778 |   -5.69 2013 |  Buffalo
1352  Damara Allen              =  +0.42      246  |   -0.36 1921 |   +0.79  892 |   -2.58 1733 |  UTSA
1353  Jacei Denley              =  +0.42      320  |   -0.35 1905 |   +0.77  909 |   -1.03 1603 |  Lamar University
1354  Nila Giraud               =  +0.42      145  |   +0.35 1270 |   +0.07 1568 |   +5.52 1034 |  Siena
1355  Claire Fraser             =  +0.42      337  |   +1.16  717 |   -0.74 2349 |   +1.44 1378 |  Seattle U
1356  Francesca Baldassarre     =  +0.42      139  |   +0.22 1367 |   +0.20 1424 |  +22.86  270 |  Virginia Tech
1357  Addy Horsley              =  +0.42      199  |   +0.57 1111 |   -0.15 1790 |   -4.26 1883 |  Utah St.
1358  Olivia Rodrigues          =  +0.41      294  |   +0.15 1428 |   +0.27 1339 |   -4.73 1938 |  Providence
1359  Jayla Hearp               =  +0.41      308  |   +0.59 1093 |   -0.18 1822 |   +0.68 1448 |  East Carolina
1360  Kayla Greyvensteyn        =  +0.41      102  |   +1.05  770 |   -0.64 2258 |   -4.69 1931 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Maayan Cohen              =  +0.41      285  |   +0.81  924 |   -0.40 2026 |   +3.36 1209 |  Middle Tenn.
1362  Lizzie Holder             =  +0.41      234  |   +0.21 1375 |   +0.20 1421 |   -8.61 2235 |  Navy
1363  Bella Hasan               =  +0.41      208  |   +0.49 1168 |   -0.08 1724 |   -1.23 1621 |  Southern Utah
1364  Melicia Nelson            =  +0.41      206  |   -0.18 1741 |   +0.58 1059 |   -1.82 1670 |  Southern Utah
1365  Ines Zounia               =  +0.41      122  |   +0.75  964 |   -0.34 1967 |   +3.26 1221 |  Grand Canyon
1366  Lia Anderson              =  +0.41      165  |   -0.23 1788 |   +0.63 1016 |   +0.95 1419 |  Ga. Southern
1367  Khloe Ford                =  +0.41      343  |   +1.41  597 |   -1.00 2588 |   +6.97  919 |  Missouri
1368  Kaitlyn Duhon             =  +0.40      289  |   +1.10  748 |   -0.69 2304 |   +3.72 1181 |  Auburn
1369  Amit Arieli               =  +0.40      201  |   +0.82  919 |   -0.42 2047 |   -7.96 2195 |  Campbell
1370  Alexica Murphy            =  +0.40      265  |   +1.04  778 |   -0.64 2254 |   -3.52 1817 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Meghan Gentile            =  +0.40      326  |   +0.72  983 |   -0.32 1937 |   +0.80 1432 |  West Ga.
1372  Shorna Preston            =  +0.40      115  |   -1.21 2614 |   +1.61  380 |   +5.98 1001 |  FIU
1373  Maria Burliga             =  +0.40      317  |   -0.03 1594 |   +0.43 1189 |   +6.50  955 |  San Francisco
1374  Deja Evans                =  +0.39      294  |   +0.28 1321 |   +0.11 1511 |   -2.09 1690 |  Saint Joseph's
1375  Blayke Brackens           =  +0.39      180  |   -0.83 2317 |   +1.22  568 |   -1.22 1620 |  East Texas A&M
1376  Wilma Tuomi               =  +0.39      324  |   -0.39 1939 |   +0.77  905 |   +2.98 1237 |  Iona
1377  Viki Matulevicius         =  +0.39      152  |   +0.28 1319 |   +0.10 1522 |   +0.21 1487 |  Towson
1378  Mary Carden               =  +0.38      112  |   -0.10 1666 |   +0.49 1126 |   +1.35 1382 |  Cincinnati
1379  Gabby Mundy               =  +0.38      180  |   +0.47 1179 |   -0.09 1729 |   -0.67 1565 |  Wofford
1380  Caitlin Frost             =  +0.38      252  |   +0.58 1100 |   -0.20 1841 |   +2.85 1248 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Abbie Boutilier           =  +0.38      264  |   -1.77 2917 |   +2.15  211 |  -12.89 2514 |  Eastern Ill.
1382  Ava Miles                 =  +0.38      143  |   +0.73  979 |   -0.34 1970 |  +24.93  226 |  Nebraska
1383  Sam Wills                 =  +0.38      131  |   +0.38 1249 |   +0.00 1623 |   -3.66 1824 |  Harvard
1384  Anna Kunzwiler            =  +0.38      226  |   -0.10 1665 |   +0.48 1135 |   -1.56 1642 |  Bucknell
1385  Ni'Kiah Chesterfield      =  +0.38      255  |   +1.03  786 |   -0.65 2262 |   +6.11  992 |  Marshall
1386  Marisa Chapman            =  +0.38      292  |   -1.02 2468 |   +1.40  471 |   +4.17 1143 |  Yale
1387  Dakota Nap                =  +0.38      209  |   -0.40 1954 |   +0.78  900 |   +0.97 1418 |  Weber St.
1388  Aubrie Kierscht           =  +0.37      216  |   -0.48 2019 |   +0.85  838 |   +4.99 1083 |  USC Upstate
1389  Avery Waddington          =  +0.37      282  |   +0.79  941 |   -0.41 2045 |   -6.52 2082 |  Montana
1390  Shy Hawkins               =  +0.37      123  |   -0.59 2116 |   +0.95  750 |  +13.02  588 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Peyton White              =  +0.36      127  |   -0.30 1864 |   +0.67  990 |   +0.77 1436 |  Towson
1392  Savannah Scott            =  +0.36      142  |   +0.51 1151 |   -0.15 1784 |   +6.14  988 |  Auburn
1393  Jaidyn Gunter             =  +0.36      145  |   -0.60 2133 |   +0.97  737 |   +6.18  983 |  Cincinnati
1394  Jailynn Brill             =  +0.36      279  |   -0.15 1715 |   +0.51 1107 |   -2.04 1688 |  East Texas A&M
1395  Zy Thompson               =  +0.36      191  |   +0.07 1494 |   +0.29 1320 |   +1.21 1394 |  McNeese
1396  Maeva GAUFFRENET          =  +0.36      203  |   +0.39 1237 |   -0.04 1674 |   +1.11 1408 |  Idaho St.
1397  Jorey Buwalda             =  +0.35      180  |   +0.52 1142 |   -0.17 1812 |   +3.79 1175 |  Green Bay
1398  Chloe Emanga              =  +0.35      105  |   -1.04 2483 |   +1.39  480 |  +10.52  696 |  FIU
1399  Kate Wernli               =  +0.35      231  |   +0.39 1238 |   -0.04 1678 |   -3.21 1791 |  New Mexico
1400  Kenley McCarn             =  +0.35      400  |   +0.27 1327 |   +0.08 1553 |   -8.30 2218 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Josie Gilvin              =  +0.35      263  |   +0.10 1466 |   +0.25 1365 |   -1.58 1646 |  Western Ky.
1402  Emmy Stout                =  +0.35      283  |   -0.35 1906 |   +0.70  972 |   -4.66 1928 |  Liberty
1403  Anna Gooden               =  +0.35      310  |   +0.96  824 |   -0.61 2233 |   +6.47  957 |  Kansas
1404  Charish Thompson          =  +0.35      231  |   -0.83 2318 |   +1.17  598 |   +1.19 1397 |  Charlotte
1405  Kaylah Thornton           =  +0.34      205  |   -0.28 1835 |   +0.62 1028 |   -9.66 2291 |  Akron
1406  Soma Okolo                =  +0.34      133  |   +0.52 1145 |   -0.17 1816 |  +20.61  331 |  Miami (FL)
1407  Cortney Howell            =  +0.34      173  |   -0.11 1680 |   +0.46 1157 |   -3.37 1801 |  Manhattan
1408  Madison Howard            =  +0.34      226  |   +1.19  699 |   -0.85 2458 |   +5.50 1038 |  Syracuse
1409  Ava Sawi                  =  +0.34      198  |   -0.43 1972 |   +0.76  916 |   +8.62  811 |  Furman
1410  Frances Ulysse            =  +0.34      252  |   +1.05  771 |   -0.72 2324 |   -0.61 1559 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Caroline Lyles            =  +0.34      257  |   -0.45 1987 |   +0.78  899 |   -4.56 1914 |  Tarleton St.
1412  Jenna Villa               =  +0.33      372  |   +0.51 1150 |   -0.18 1817 |   +2.53 1276 |  Oregon St.
1413  Peris Smith               =  +0.33      182  |   -0.01 1575 |   +0.35 1261 |   -8.48 2228 |  Campbell
1414  Shelby Bowman             =  +0.33      212  |   +0.11 1457 |   +0.23 1393 |   -5.60 2009 |  Western Ill.
1415  Ella Ryan                 =  +0.33      144  |   -0.34 1890 |   +0.66  992 |  +18.51  402 |  Arizona St.
1416  Madison Lepley            =  +0.33      149  |   -0.60 2125 |   +0.92  783 |   -1.49 1639 |  Purdue Fort Wayne
1417  Ada Toribio               =  +0.32      419  |   +0.15 1423 |   +0.18 1450 |   +6.36  965 |  VCU
1418  Ari Mercado               =  +0.32      135  |   -0.52 2053 |   +0.84  847 |   +3.11 1231 |  William & Mary
1419  Georgia Simonsen          =  +0.32      280  |   -0.87 2347 |   +1.19  585 |   -6.69 2091 |  Radford
1420  Tyonna Bailey             =  +0.32      465  |   +0.59 1094 |   -0.27 1909 |   +1.90 1328 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Shay Shippen              =  +0.32      206  |   +0.73  978 |   -0.41 2037 |   -5.62 2010 |  Montana
1422  Jahda Denis               =  +0.32      477  |   +1.64  479 |   -1.32 2783 |   +1.59 1363 |  Saint Louis
1423  Nuria Mucongo             =  +0.31      179  |   -0.48 2020 |   +0.79  890 |  -10.94 2389 |  ULM
1424  Yanniah Boyd              =  +0.30      403  |   +0.82  917 |   -0.53 2153 |   -2.44 1720 |  Binghamton
1425  Rubi Gray                 =  +0.30      311  |   -0.87 2344 |   +1.16  604 |  +11.36  654 |  Fresno St.
1426  Zeryhia Aokuso            =  +0.30      255  |   +0.70 1004 |   -0.40 2030 |   +1.24 1391 |  Gonzaga
1427  Teagan Mallegni           =  +0.30      313  |   +0.25 1342 |   +0.04 1592 |  +15.15  504 |  Wisconsin
1428  Jaidyn Harper             =  +0.29      132  |   +0.03 1541 |   +0.27 1338 |   +5.28 1057 |  ETSU
1429  Channing Williams         =  +0.29      229  |   -0.47 2015 |   +0.77  914 |  -18.12 2751 |  Delaware St.
1430  Rezia Castillo            =  +0.29      316  |   -0.59 2123 |   +0.89  812 |   -2.66 1742 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Rayna Williams            =  +0.29      256  |   -1.46 2750 |   +1.75  328 |  -11.39 2426 |  A&M-Corpus Christi
1432  Myka Perry                =  +0.29      297  |   -0.24 1801 |   +0.53 1095 |   -3.86 1843 |  SFA
1433  Brooke Suttle             =  +0.29      368  |   +0.64 1052 |   -0.35 1981 |   +5.00 1082 |  Penn
1434  Miriam Diala              =  +0.29      128  |   +1.10  745 |   -0.82 2422 |   +1.87 1331 |  Toledo
1435  Sienna Papanastasiou-Thom =  +0.29      300  |   +1.56  515 |   -1.27 2764 |   +3.33 1214 |  Vermont
1436  Elyse MacDonough          =  +0.28      322  |   -0.22 1774 |   +0.50 1118 |   +4.16 1146 |  St. Bonaventure
1437  Julia Leach               =  +0.28      253  |   -1.11 2544 |   +1.39  476 |   +1.11 1409 |  Air Force
1438  Mia Moore                 =  +0.28      260  |   -1.06 2494 |   +1.34  498 |   -3.19 1788 |  Queens (NC)
1439  Jami Hill                 =  +0.28      243  |   +1.14  731 |   -0.86 2464 |  +15.28  501 |  Pittsburgh
1440  Amiya Moses               =  +0.28      229  |   -0.50 2037 |   +0.78  903 |   -4.18 1875 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Vienna Murray             =  +0.28      111  |   +0.51 1155 |   -0.23 1866 |  +23.58  252 |  Oklahoma
1442  JaKayla Thompson          =  +0.28      247  |   -1.62 2822 |   +1.90  283 |   -5.04 1960 |  Liberty
1443  Madison Huhn              =  +0.27      116  |   +0.64 1053 |   -0.37 1998 |  -12.59 2494 |  UTRGV
1444  Alana Rouser              =  +0.27      175  |   +0.10 1473 |   +0.17 1453 |   +0.20 1489 |  Charlotte
1445  Kayla Jones               =  +0.26      340  |   +0.25 1341 |   +0.01 1622 |   +5.08 1074 |  LMU (CA)
1446  Isabel Joao               =  +0.26      321  |   -0.93 2398 |   +1.19  588 |   +1.35 1383 |  UTEP
1447  Ariella Henigan           =  +0.26      387  |   -0.26 1819 |   +0.52 1104 |   -3.48 1813 |  Howard
1448  Sienna Dauer              =  +0.26      220  |   -0.56 2098 |   +0.82  861 |   +8.84  795 |  UNCW
1449  Aisha Dabo                =  +0.25      175  |   +0.01 1547 |   +0.24 1378 |   +4.01 1153 |  Drexel
1450  Kamille Brown             =  +0.25      269  |   +0.91  857 |   -0.66 2274 |   -1.64 1652 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Mary Carter               =  +0.25      429  |   +0.81  925 |   -0.56 2185 |   +5.03 1081 |  Wake Forest
1452  Shakara McCline           =  +0.25      257  |   -0.22 1778 |   +0.47 1150 |   +5.99 1000 |  Southern Ill.
1453  Jalayah Ingram            =  +0.25      192  |   +1.21  693 |   -0.96 2552 |   +9.62  745 |  Texas Tech
1454  Jordyn Hollawell          =  +0.24      102  |   -0.57 2107 |   +0.82  864 |   -5.18 1972 |  American
1455  Caitie Gingras            =  +0.24      152  |   -0.11 1676 |   +0.36 1254 |   +4.75 1104 |  Eastern Wash.
1456  Angel Jones               =  +0.24      313  |   -1.02 2466 |   +1.27  542 |   +1.62 1357 |  Hofstra
1457  Ramiah Augurson           =  +0.24      258  |   -1.24 2630 |   +1.48  435 |   +6.59  947 |  Southern Miss.
1458  Simone Pelish             =  +0.24      267  |   +1.01  800 |   -0.77 2381 |   -0.60 1558 |  Villanova
1459  Holland Harris            =  +0.23      148  |   -0.53 2071 |   +0.77  911 |  +12.10  626 |  Clemson
1460  Sienna Wolfe              =  +0.23      179  |   +0.69 1015 |   -0.46 2094 |   -5.14 1969 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Alexandra Eschmeyer       =  +0.23      397  |   +0.19 1386 |   +0.04 1593 |   -5.74 2019 |  Stanford
1462  Nora Ezike                =  +0.23      366  |   +0.15 1414 |   +0.08 1556 |   -6.06 2048 |  Stanford
1463  Rebecca Osei-Owusu        =  +0.23      316  |   +0.25 1346 |   -0.02 1653 |   -7.13 2120 |  FDU
1464  Isabella Casey            =  +0.23      233  |   +0.96  821 |   -0.73 2337 |   +0.70 1444 |  Bucknell
1465  NaTallia Urlacher         =  +0.23      250  |   -0.61 2138 |   +0.84  848 |   -9.60 2290 |  Saint Mary's (CA)
1466  Sydney Mobley             =  +0.22      196  |   -0.08 1637 |   +0.30 1308 |  +16.43  466 |  Ohio St.
1467  Chaney Spencer            =  +0.22      221  |   +0.06 1508 |   +0.16 1464 |  +10.87  673 |  Texas A&M
1468  Eva Wilkerson             =  +0.22      260  |   -0.57 2103 |   +0.78  894 |   -0.39 1540 |  Towson
1469  Alexis Leyva              =  +0.22      355  |   -1.05 2489 |   +1.27  538 |   -1.67 1656 |  Wichita St.
1470  Ruke Ogbevire             =  +0.21      119  |   +0.27 1329 |   -0.05 1689 |   -1.49 1640 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Timberlynn Yeast          =  +0.21      103  |   +0.66 1039 |   -0.44 2078 |   +2.31 1297 |  Robert Morris
1472  Jahzara Green             =  +0.21       99  |   -0.82 2314 |   +1.03  698 |   -4.57 1918 |  Saint Joseph's
1473  Brecken Snotherly         =  +0.21      453  |   +0.41 1223 |   -0.20 1849 |   +5.58 1030 |  High Point
1474  Isabella Miljkovic        =  +0.21      114  |   +0.37 1253 |   -0.17 1810 |   +0.77 1437 |  Western Mich.
1475  Mia Hammonds              =  +0.20      296  |   -0.93 2399 |   +1.13  629 |   -3.95 1854 |  UTSA
1476  Aniyah Ruddock            =  +0.20      285  |   +0.62 1073 |   -0.42 2051 |   +0.44 1467 |  Arkansas St.
1477  Elizabeth Archer          =  +0.20      186  |   +0.86  884 |   -0.67 2284 |   -7.39 2142 |  American
1478  Spela Brecelj             =  +0.19      309  |   +0.26 1338 |   -0.06 1698 |   +6.09  994 |  California Baptist
1479  Olivia Brown              =  +0.19      312  |   +0.59 1098 |   -0.39 2020 |  -15.00 2620 |  Wright St.
1480  Aleah Snead               =  +0.19      299  |   +0.15 1415 |   +0.04 1599 |   -1.92 1674 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Morgan Sieper             =  +0.19      320  |   -0.03 1595 |   +0.22 1402 |   -1.99 1683 |  Tennessee Tech
1482  Julia Wilson              =  +0.19      120  |   +1.30  646 |   -1.12 2665 |   +4.34 1134 |  Gonzaga
1483  J'Adore Young             =  +0.19      404  |   +0.67 1027 |   -0.49 2119 |   -6.19 2057 |  Providence
1484  Morgan Maldonado          =  +0.18      321  |   +0.82  920 |   -0.63 2251 |   +5.12 1070 |  Boise St.
1485  Mar'Cyah Willis           =  +0.18      136  |   +0.17 1395 |   +0.01 1615 |   -4.26 1884 |  Sam Houston
1486  Jada Kennedy              =  +0.18      167  |   +1.50  548 |   -1.32 2784 |   +7.15  896 |  Portland
1487  Torin Rogers              =  +0.18      299  |   -0.60 2126 |   +0.78  904 |   -5.18 1973 |  App State
1488  Jorah Eppley              =  +0.18      325  |   +0.94  834 |   -0.76 2377 |  -12.15 2472 |  Stetson
1489  Aliyah Duval              =  +0.17      182  |   +0.08 1492 |   +0.10 1532 |  -10.61 2360 |  Oral Roberts
1490  Joy Madison-Key           =  +0.17      294  |   -0.62 2147 |   +0.79  884 |  +11.45  648 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Amaya Redd                =  +0.17      231  |   -0.93 2401 |   +1.10  649 |   +1.91 1326 |  Tennessee Tech
1492  KLEIGHONNA.GRABLE         =  +0.16      132  |   -1.25 2635 |   +1.41  470 |   -6.99 2113 |  South Carolina St.
1493  Kennedy Langham           =  +0.16      229  |   -1.11 2535 |   +1.27  540 |   -0.81 1581 |  Southern Miss.
1494  Charia Smith              =  +0.16      420  |   +1.46  572 |   -1.30 2776 |   -0.95 1596 |  Bradley
1495  Kameryn Dorsey            =  +0.15      259  |   -0.33 1885 |   +0.48 1131 |   -0.79 1577 |  Binghamton
1496  Imani Daniel              =  +0.15      326  |   +0.22 1363 |   -0.07 1707 |   -1.88 1671 |  Louisiana
1497  Mari Miller               =  +0.15      102  |   -0.41 1958 |   +0.56 1073 |   +4.98 1086 |  UAB
1498  Emma Zuniga               =  +0.15      278  |   +1.12  738 |   -0.97 2559 |  -14.41 2583 |  Portland St.
1499  Paula Tirado              =  +0.15      116  |   -0.34 1897 |   +0.49 1122 |   +6.30  969 |  San Francisco
1500  Aliyah Green              =  +0.15      156  |   -0.43 1973 |   +0.57 1067 |   -8.65 2237 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Anisa Akinola             =  +0.15      273  |   -1.84 2947 |   +1.99  255 |   -1.76 1666 |  Queens (NC)
1502  Chloe Oliver              =  +0.14      304  |   +1.56  517 |   -1.41 2825 |   -0.32 1532 |  Cleveland St.
1503  Jayla Constant            =  +0.14      308  |   -0.02 1590 |   +0.16 1458 |   -3.41 1805 |  UNLV
1504  Maria Messling            =  +0.14      214  |   +0.05 1515 |   +0.08 1550 |   -4.80 1942 |  Western Ill.
1505  Ally Timm                 =  +0.14      455  |   +0.72  988 |   -0.58 2206 |   +3.25 1222 |  DePaul
1506  Taia McMechan             =  +0.13      216  |   +0.05 1520 |   +0.09 1546 |   -1.02 1601 |  Sacred Heart
1507  Olivia O'Meally           =  +0.13      138  |   -0.82 2312 |   +0.95  749 |   +2.33 1295 |  NJIT
1508  Jayden McBride            =  +0.13      201  |   +0.58 1105 |   -0.45 2090 |   -3.94 1853 |  App State
1509  Tayla Barros              =  +0.12      213  |   -0.93 2396 |   +1.05  678 |   -6.39 2071 |  Troy
1510  Syriah Daniels            =  +0.12      105  |   -0.28 1836 |   +0.40 1213 |   +9.10  779 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Whitney Stafford          =  +0.12      376  |   +0.24 1348 |   -0.12 1757 |  -14.58 2600 |  Kent St.
1512  Kya Smith                 =  +0.12      296  |   -0.15 1718 |   +0.27 1335 |   +1.64 1355 |  Army West Point
1513  Ciniya Moore              =  +0.12      287  |   +0.95  827 |   -0.83 2435 |   +4.35 1133 |  Yale
1514  My'Asia Young             =  +0.11      226  |   -0.10 1664 |   +0.21 1412 |   +6.65  943 |  Western Caro.
1515  Aspen Caldwell            =  +0.11      381  |   -0.15 1714 |   +0.26 1345 |   +0.14 1495 |  Idaho St.
1516  Lexi Sepulveda            =  +0.11      251  |   +0.64 1059 |   -0.53 2152 |   -5.26 1982 |  Southern Ind.
1517  Mya Nicholson             =  +0.11      251  |   -0.74 2242 |   +0.85  840 |   -8.36 2224 |  UNI
1518  Taelar Felton             =  +0.11      156  |   -0.09 1653 |   +0.20 1418 |  -26.16 3039 |  Southern U.
1519  Hannah Robbins            =  +0.11      264  |   -0.09 1650 |   +0.20 1430 |   -0.52 1551 |  Weber St.
1520  Bailey Timmons            =  +0.11      278  |   -0.38 1932 |   +0.48 1133 |   -1.93 1676 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Aniyah Riddell            =  +0.10      134  |   +0.51 1152 |   -0.41 2034 |   +8.07  842 |  Idaho
1522  Aliya McIver              =  +0.10      324  |   -0.47 2010 |   +0.57 1066 |   +1.56 1365 |  Rider
1523  Cherie Spencer            =  +0.10      301  |   -0.39 1947 |   +0.50 1120 |   +2.26 1302 |  North Texas
1524  Vera Söderblom            =  +0.10      209  |   -0.15 1723 |   +0.26 1357 |   +1.62 1359 |  USC Upstate
1525  Kate Holmquist            =  +0.10      125  |   -0.76 2269 |   +0.86  829 |   -5.29 1984 |  Montana
1526  Jaety Mandaquit           =  +0.10      153  |   -0.22 1773 |   +0.31 1294 |   +3.69 1183 |  Sacramento St.
1527  Oralye Kiefer             =  +0.10      292  |   -0.24 1802 |   +0.34 1271 |   -3.16 1784 |  Sacred Heart
1528  Khadee Hession            =  +0.10      296  |   -0.10 1659 |   +0.19 1433 |  +13.09  582 |  Tulane
1529  Nohealani Stores          =  +0.09      118  |   -0.87 2355 |   +0.97  736 |   +5.43 1042 |  UC Irvine
1530  Alexandra Eldredge        =  +0.09      148  |   -1.48 2758 |   +1.57  393 |   +0.37 1471 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Taylor Spencer            =  +0.09      138  |   +0.60 1085 |   -0.50 2129 |   -1.03 1602 |  Sam Houston
1532  TeSani Green              =  +0.09      125  |   +0.16 1400 |   -0.07 1712 |   -1.39 1632 |  Lamar University
1533  Olivia Downs              =  +0.09      282  |   -0.21 1769 |   +0.30 1305 |   +3.19 1227 |  South Dakota
1534  Ema Rychtecka             =  +0.09      203  |   +0.82  918 |   -0.73 2333 |   -1.59 1648 |  Delaware
1535  Kimora Jenkins            =  +0.09      105  |   +0.16 1406 |   -0.07 1710 |   -2.91 1764 |  Mercer
1536  Faith McCallop            =  +0.09      186  |   +0.04 1522 |   +0.05 1588 |   -2.15 1696 |  Central Ark.
1537  Ada Anamekwe              =  +0.09      233  |   -0.70 2212 |   +0.79  887 |   +0.54 1459 |  Mercer
1538  Kyndal Graham             =  +0.09      210  |   -0.14 1707 |   +0.23 1391 |   +2.18 1306 |  North Texas
1539  Khloe Miller              =  +0.09      194  |   -0.20 1762 |   +0.29 1315 |   -1.31 1626 |  Temple
1540  Paula Lopez               =  +0.09      469  |   -0.07 1630 |   +0.16 1463 |   -3.27 1795 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Taja Bennett              =  +0.08      145  |   +0.20 1380 |   -0.12 1758 |   +0.15 1493 |  SFA
1542  Izzy Pugh                 =  +0.08      251  |   +0.67 1028 |   -0.59 2208 |   -4.50 1912 |  Milwaukee
1543  Kobi Barnes               =  +0.08      264  |   +1.09  753 |   -1.01 2594 |   +0.74 1439 |  West Ga.
1544  Kamari Sims               =  +0.08      280  |   +0.94  833 |   -0.86 2477 |   +3.27 1219 |  George Washington
1545  Elli Porter               =  +0.08      104  |   -0.20 1760 |   +0.27 1330 |   -7.50 2150 |  Wofford
1546  Maria Konstantinidou      =  +0.07      122  |   -0.15 1716 |   +0.22 1396 |   +2.42 1287 |  San Diego St.
1547  Delaney White             =  +0.07      222  |   -0.75 2256 |   +0.83  855 |   +2.72 1257 |  UC Irvine
1548  Ava Persichetti           =  +0.07      411  |   +1.24  676 |   -1.17 2694 |   +9.84  736 |  Richmond
1549  Quinn Vice                =  +0.07      306  |   +0.21 1371 |   -0.15 1780 |   -3.85 1842 |  Drake
1550  Apostolia Zormpala        =  +0.06      120  |   +0.89  866 |   -0.83 2432 |   -3.50 1815 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jaeda Wilson              =  +0.06      245  |   -0.20 1765 |   +0.27 1342 |   +2.41 1288 |  George Washington
1552  Liz Freihofer             =  +0.06      440  |   -0.38 1936 |   +0.44 1168 |   +2.77 1255 |  Eastern Ky.
1553  Xiao Zhang                =  +0.06      183  |   +0.01 1556 |   +0.05 1579 |   +9.60  746 |  Iowa St.
1554  Katie Diao                =  +0.06      148  |   +0.39 1241 |   -0.33 1945 |   +3.66 1188 |  Yale
1555  Brianna Hill              =  +0.06      186  |   -0.64 2160 |   +0.69  974 |  -19.77 2837 |  Chicago St.
1556  Mahogany Chandler-Roberts =  +0.06      496  |   +1.56  514 |   -1.51 2871 |   +6.60  946 |  UCF
1557  Geren Hawthorne           =  +0.05      107  |   -0.34 1898 |   +0.40 1215 |   -9.49 2284 |  Jacksonville
1558  Tiana Thompson            =  +0.05      316  |   -0.21 1768 |   +0.26 1353 |   -4.19 1876 |  La Salle
1559  Avery Watkins             =  +0.05      163  |   -0.04 1604 |   +0.09 1537 |   +9.30  771 |  Pittsburgh
1560  Mari Milton               =  +0.05      423  |   -0.07 1632 |   +0.12 1505 |   -1.32 1627 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Arly Zapata               =  +0.05      177  |   -0.23 1796 |   +0.28 1323 |  -16.05 2662 |  Coppin St.
1562  Morgan Trigueiro          =  +0.05      194  |   -0.33 1886 |   +0.38 1234 |   -0.85 1587 |  Southern Utah
1563  Jim'Miyah Branton         =  +0.04      305  |   -0.47 2008 |   +0.51 1109 |   +1.26 1388 |  Austin Peay
1564  Briana Rivera             =  +0.04      341  |   +0.06 1509 |   -0.02 1662 |   -6.80 2098 |  Samford
1565  Isla Juffermans           =  +0.04      282  |   +0.23 1359 |   -0.19 1836 |   -7.59 2161 |  Col. of Charleston
1566  Anna Habra                =  +0.03      290  |   -0.87 2348 |   +0.90  798 |   -9.29 2273 |  Eastern Mich.
1567  Kayla Mount               =  +0.03      229  |   +0.85  900 |   -0.82 2424 |   +4.02 1151 |  Western Caro.
1568  Kiera Healy               =  +0.03      100  |   -0.65 2179 |   +0.68  977 |   +6.43  959 |  Eastern Ky.
1569  Colleen Besachio          =  +0.03      202  |   +0.04 1528 |   -0.01 1646 |   +1.78 1343 |  Rider
1570  Keyarah Rainey            =  +0.03      125  |   +0.76  956 |   -0.74 2341 |   +1.20 1395 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Brynn Lusby               =  +0.02      153  |   -0.13 1701 |   +0.16 1466 |   -2.66 1743 |  North Ala.
1572  Isobel Bunyan             =  +0.02      133  |   -1.00 2449 |   +1.02  703 |   -1.04 1604 |  Montana St.
1573  Cloe Vecina               =  +0.02      352  |   +0.70 1002 |   -0.68 2299 |   +3.98 1156 |  Yale
1574  Morgan Matthews           =  +0.02      274  |   -0.13 1704 |   +0.15 1468 |   +0.73 1441 |  Northeastern
1575  Danni Scully              =  +0.02      165  |   +0.90  864 |   -0.88 2488 |   -0.31 1531 |  Ohio
1576  Savannah White            =  +0.02      314  |   -0.23 1792 |   +0.25 1363 |  -12.29 2475 |  Penn St.
1577  Sophia LeGoullon          =  +0.02      123  |   -0.61 2136 |   +0.63 1020 |   +2.07 1316 |  William & Mary
1578  Maya Layton               =  +0.01      249  |   -1.37 2705 |   +1.39  481 |  -18.62 2771 |  Northern Ky.
1579  Yirsy Quéliz              =  +0.01      303  |   -0.34 1899 |   +0.36 1255 |   +0.49 1463 |  Northeastern
1580  Deborah Ogayemi           =  +0.01      276  |   -1.19 2596 |   +1.20  579 |   -1.66 1655 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Atlee Vanesko             =  +0.01      136  |   +0.59 1096 |   -0.58 2203 |  +19.07  376 |  Ohio St.
1582  Desireck Nieves           =  +0.01      352  |   -0.47 2005 |   +0.48 1141 |  -13.14 2524 |  Stetson
1583  Macie Taylor              =  +0.01      402  |   +0.61 1074 |   -0.60 2225 |   -0.52 1550 |  Cleveland St.
1584  Adora Nwude               =  +0.01      231  |   -0.28 1841 |   +0.29 1316 |   +4.39 1128 |  Wake Forest
1585  Karsyn Norman             =  +0.01      414  |   +0.58 1103 |   -0.58 2196 |   -7.10 2119 |  Ball St.
1586  Ma'Riya Vincent           =  +0.00      338  |   -0.20 1758 |   +0.20 1422 |   -0.61 1560 |  Wichita St.
1587  Laura Silva               =  +0.00      308  |   -1.07 2507 |   +1.07  667 |   -4.94 1949 |  Winthrop
1588  Jailah Pelly              =  +0.00      339  |   +0.40 1227 |   -0.40 2028 |  -10.82 2372 |  Ark.-Pine Bluff
1589  Kylie Diaz                =  -0.00      234  |   -0.33 1887 |   +0.33 1281 |   -1.11 1608 |  UMass Lowell
1590  Madilyn Dogs              =  -0.00      296  |   -1.06 2498 |   +1.06  674 |   +1.87 1333 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Aryelle Stevens           =  -0.01      215  |   +0.62 1071 |   -0.63 2245 |  -11.48 2432 |  Georgia St.
1592  Myah Hazelton             =  -0.01      166  |   -1.07 2505 |   +1.06  675 |  +11.98  630 |  Rice
1593  Celaine Ricco             =  -0.01      138  |   -0.35 1907 |   +0.34 1275 |  +11.42  650 |  Syracuse
1594  Jala Wilson               =  -0.01      244  |   -0.62 2145 |   +0.60 1036 |   +0.69 1446 |  Mercer
1595  Sofia Vitucci             =  -0.02      367  |   +1.75  435 |   -1.76 2961 |   -4.30 1888 |  Canisius
1596  Martina Boba              =  -0.02      284  |   -0.41 1957 |   +0.39 1219 |   +5.72 1017 |  Bryant
1597  Zhen Craft                =  -0.02      159  |   +0.10 1460 |   -0.12 1756 |  +21.98  292 |  Tennessee
1598  Taliah Cornish            =  -0.02      107  |   +0.11 1456 |   -0.12 1765 |   +0.99 1417 |  Charlotte
1599  Tamar Bargal              =  -0.02      136  |   -0.12 1695 |   +0.10 1519 |   -3.65 1823 |  San Jose St.
1600  Quinn Boettinger          =  -0.02      215  |   -0.12 1684 |   +0.10 1531 |   -7.84 2189 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  D'Asia Thomas-Harris      =  -0.02      276  |   -0.47 2011 |   +0.45 1160 |   +8.71  804 |  Arkansas
1602  Rosalie Esser             =  -0.02      158  |   -0.05 1611 |   +0.02 1606 |   +3.93 1160 |  San Diego
1603  Dany Diaz                 =  -0.02      247  |   -0.90 2373 |   +0.88  818 |   +5.39 1046 |  Siena
1604  Payton Dulin              =  -0.02      252  |   +1.21  690 |   -1.23 2740 |   -6.03 2043 |  Quinnipiac
1605  Dayana Mendes             =  -0.02      205  |   +0.63 1067 |   -0.65 2265 |  +17.96  415 |  Miami (FL)
1606  Mya Wardle                =  -0.03      484  |   -1.29 2658 |   +1.27  536 |   -2.62 1737 |  Bradley
1607  Tahira Muhammad           =  -0.03      198  |   +0.52 1143 |   -0.55 2176 |   -2.91 1765 |  Dartmouth
1608  Lucia Sotelo Miguez       =  -0.03      131  |   -0.81 2304 |   +0.78  901 |   +1.12 1406 |  VCU
1609  Markayla Holland          =  -0.03      437  |   -0.56 2095 |   +0.53 1100 |   -1.97 1680 |  Ga. Southern
1610  Justice Tramble           =  -0.03      234  |   +0.87  881 |   -0.90 2517 |   +1.25 1390 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Komari Booker             =  -0.03      105  |   +0.64 1055 |   -0.67 2285 |   -3.51 1816 |  NIU
1612  Anna Wypych               =  -0.03      131  |   +0.21 1373 |   -0.24 1884 |  +17.67  422 |  Michigan St.
1613  Ariadna Termis            =  -0.03      304  |   +0.26 1334 |   -0.30 1925 |   -0.55 1556 |  Georgia Tech
1614  Nevaeh Parrish            =  -0.03      160  |   -0.22 1775 |   +0.18 1447 |   +5.25 1060 |  Eastern Wash.
1615  Eva Bradshaw              =  -0.04      128  |   +0.31 1297 |   -0.35 1976 |   -6.00 2037 |  Stetson
1616  Reagan Bender             =  -0.04      127  |   +0.00 1558 |   -0.04 1677 |  +17.56  428 |  Louisville
1617  Myriam Traore             =  -0.04      238  |   -0.51 2049 |   +0.47 1142 |   -0.23 1525 |  Robert Morris
1618  Zynaye Henry              =  -0.04      105  |   -0.45 1993 |   +0.42 1199 |   -5.27 1983 |  La Salle
1619  Celeste Harper            =  -0.04      230  |   -0.10 1663 |   +0.06 1571 |   -3.74 1830 |  Manhattan
1620  Dorja Zaja                =  -0.04      132  |   -0.49 2028 |   +0.45 1162 |  +12.13  625 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Mia Galbraith             =  -0.04      263  |   +0.57 1115 |   -0.61 2232 |   -4.41 1899 |  Northern Colo.
1622  Zaviyana Madison          =  -0.04      222  |   -0.09 1652 |   +0.05 1587 |   -2.68 1746 |  UIW
1623  Lucia Navarro             =  -0.05      155  |   -0.52 2059 |   +0.48 1140 |   -7.51 2151 |  Tarleton St.
1624  Maren Schmotzer           =  -0.05      194  |   -1.14 2566 |   +1.09  656 |   -8.03 2202 |  UNI
1625  Maggie Cavanaugh          =  -0.05      435  |   -0.56 2096 |   +0.51 1110 |   +3.69 1185 |  New Hampshire
1626  Alanna Benoit             =  -0.06      160  |   -0.65 2168 |   +0.59 1045 |   -5.87 2030 |  Quinnipiac
1627  Jada Williams             =  -0.06      193  |   +0.31 1298 |   -0.37 2000 |   -7.89 2192 |  Milwaukee
1628  Justice Zimmerman         =  -0.06      128  |   -0.71 2217 |   +0.65 1005 |   +6.11  993 |  Western Caro.
1629  Emani Bennett             =  -0.06      446  |   +1.08  758 |   -1.14 2681 |   -7.33 2135 |  Kansas City
1630  Sara Schmerbach           =  -0.06      187  |   +0.49 1166 |   -0.55 2181 |   -3.00 1771 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Claudia Fiel              =  -0.06      303  |   -0.52 2058 |   +0.46 1156 |   +3.71 1182 |  Iona
1632  Lanaijha Johnson          =  -0.07      205  |   -0.51 2047 |   +0.44 1167 |   -2.99 1770 |  Sam Houston
1633  Sadie Sin                 =  -0.07      304  |   +1.17  715 |   -1.23 2738 |   +2.12 1312 |  UC San Diego
1634  Nayli Padilla             =  -0.07      292  |   +0.10 1472 |   -0.16 1805 |   +2.31 1298 |  San Diego St.
1635  Mia Bergstrom             =  -0.07      402  |   +0.35 1268 |   -0.42 2054 |   +0.80 1433 |  Saint Louis
1636  Cora Olsen                =  -0.07      227  |   -1.38 2707 |   +1.31  518 |   -8.10 2208 |  Omaha
1637  Brooke Winchester         =  -0.08      231  |   -0.20 1761 |   +0.12 1499 |   -5.44 1998 |  North Florida
1638  Johanna Flores            =  -0.08      182  |   -0.17 1737 |   +0.09 1536 |   -3.43 1807 |  Iona
1639  Amani Jenkins             =  -0.08      112  |   -0.63 2152 |   +0.55 1082 |  +19.00  381 |  Virginia Tech
1640  Klarissa Goode            =  -0.08      146  |   +0.94  836 |   -1.02 2605 |   -3.91 1848 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Carsyn Swaney             =  -0.08      170  |   -0.30 1862 |   +0.22 1399 |   -3.44 1810 |  Middle Tenn.
1642  Naya Ojukwu               =  -0.08      159  |   -0.08 1641 |   -0.00 1635 |   +9.97  724 |  California
1643  Georgi Buzzetti           =  -0.08      125  |   +0.36 1267 |   -0.44 2073 |   -6.03 2042 |  North Florida
1644  D'Myjah Bolds             =  -0.08      422  |   +1.84  411 |   -1.92 3016 |   +1.14 1405 |  Saint Louis
1645  Emma Deste                =  -0.09      135  |   -1.07 2502 |   +0.98  725 |  -11.16 2413 |  North Ala.
1646  Nicole Steiner            =  -0.09      189  |   -0.08 1646 |   -0.01 1642 |   +4.59 1111 |  UC Santa Barbara
1647  Jamila Ray                =  -0.09      170  |   -0.02 1581 |   -0.07 1709 |   -3.83 1839 |  Western Ky.
1648  Megan Hollingsworth       =  -0.09      356  |   -0.31 1866 |   +0.22 1408 |   +0.88 1428 |  Boston College
1649  Evelyn Martyn             =  -0.10      124  |   +0.36 1265 |   -0.45 2092 |   +0.32 1476 |  Pepperdine
1650  Miyah Brown               =  -0.10      373  |   +0.24 1350 |   -0.34 1964 |   +7.89  855 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Ava Gugliuzza             =  -0.10      374  |   +0.49 1172 |   -0.59 2209 |   -3.48 1814 |  SIUE
1652  Julia Corsentino          =  -0.10      243  |   +0.03 1535 |   -0.13 1769 |   -4.37 1896 |  Marist
1653  Jordan Jones              =  -0.10      146  |   -0.70 2216 |   +0.60 1038 |   +5.94 1003 |  Florida
1654  Kaelyn Carroll            =  -0.10      100  |   -0.72 2225 |   +0.62 1030 |  +21.59  301 |  Washington
1655  Karina Gordon             =  -0.11      294  |   -0.18 1744 |   +0.07 1560 |   -2.60 1735 |  FGCU
1656  Kanija Daniel             =  -0.11      296  |   +0.15 1425 |   -0.26 1897 |  +12.86  592 |  Tulane
1657  Amy Kurkowski             =  -0.11      300  |   -0.35 1910 |   +0.24 1370 |   -3.11 1780 |  North Ala.
1658  Sanai Tyler               =  -0.11      139  |   -0.82 2315 |   +0.71  955 |   +5.19 1066 |  Monmouth
1659  Lina Falk                 =  -0.12      357  |   -0.31 1869 |   +0.20 1428 |   +2.84 1249 |  Pepperdine
1660  Macie Brown               =  -0.12      106  |   -0.34 1893 |   +0.22 1400 |   -5.10 1965 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Ashlynn Brooke            =  -0.12      277  |   +0.32 1289 |   -0.44 2076 |   -5.73 2018 |  NIU
1662  Sydney Bass               =  -0.12      254  |   -0.76 2264 |   +0.64 1010 |   -4.90 1947 |  Loyola Maryland
1663  Malia Tharpe              =  -0.12      203  |   +0.39 1236 |   -0.52 2147 |   +4.80 1101 |  FIU
1664  Tanyuel Welch             =  -0.12      290  |   +1.26  665 |   -1.39 2815 |   +5.34 1053 |  Missouri
1665  Stanislava Kabernick      =  -0.12      105  |   -0.07 1633 |   -0.05 1687 |   -0.17 1520 |  Middle Tenn.
1666  Salma Khedr               =  -0.13      317  |   -0.89 2370 |   +0.76  915 |   +6.42  960 |  UIC
1667  Olivia Stephens           =  -0.13      142  |   -0.16 1730 |   +0.03 1602 |   -0.86 1588 |  Utah Valley
1668  Kiyoko Proctor            =  -0.13      378  |   -0.71 2222 |   +0.58 1062 |   -3.63 1821 |  SIUE
1669  Ariana Meriedy            =  -0.14      207  |   +0.11 1454 |   -0.25 1889 |   -1.58 1647 |  Temple
1670  Tierney Kelsey            =  -0.14      315  |   +0.86  887 |   -1.00 2582 |   +2.88 1244 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Jasmine Nivar             =  -0.14      200  |   -0.12 1682 |   -0.02 1656 |   +5.38 1047 |  Florida St.
1672  Jada Hunter               =  -0.14      312  |   -1.19 2601 |   +1.06  677 |   +9.03  785 |  Fresno St.
1673  Amy Jakpa                 =  -0.14      167  |   -0.73 2241 |   +0.60 1042 |   -5.97 2035 |  UNC Greensboro
1674  Cate Carlson              =  -0.14      300  |   -0.52 2054 |   +0.38 1233 |   -7.65 2172 |  Radford
1675  Elyse Mitchell            =  -0.14      206  |   -0.46 2001 |   +0.32 1286 |  -10.41 2349 |  CSU Bakersfield
1676  Maya Linton               =  -0.14      134  |   -0.27 1833 |   +0.13 1490 |   -4.29 1885 |  UTSA
1677  Claudia Clement Marsan    =  -0.14      123  |   +0.76  958 |   -0.90 2511 |   -3.32 1798 |  Marist
1678  Arianna Jackson           =  -0.14      330  |   -0.56 2090 |   +0.41 1206 |   +7.38  880 |  Iowa St.
1679  Tkiyah Nelson             =  -0.14      412  |   +0.49 1169 |   -0.63 2252 |   +4.89 1096 |  Southern Ill.
1680  Sarah Deng                =  -0.15      233  |   -0.87 2346 |   +0.72  951 |   +1.48 1373 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Maya Thompson             =  -0.15      163  |   +1.81  419 |   -1.96 3029 |   -5.36 1990 |  New Mexico
1682  Julianna Almeida          =  -0.15      342  |   +1.66  469 |   -1.81 2983 |   -8.18 2213 |  Navy
1683  Maya Woodson              =  -0.15      212  |   -0.86 2341 |   +0.71  959 |   -3.44 1808 |  Hampton
1684  Peyton Jones              =  -0.16      266  |   -0.42 1963 |   +0.26 1347 |   +7.74  866 |  Utah
1685  Kyndall Hunter            =  -0.16      450  |   +0.60 1082 |   -0.76 2371 |   +5.51 1036 |  Purdue
1686  Ericka Huggins            =  -0.16      158  |   +0.68 1022 |   -0.84 2441 |   -1.27 1624 |  Northern Colo.
1687  Tristen Taylor            =  -0.16      354  |   -0.03 1598 |   -0.12 1761 |   +0.25 1485 |  Temple
1688  CJ Wilson                 =  -0.16      315  |   -0.51 2044 |   +0.35 1264 |  -10.21 2333 |  South Alabama
1689  Sophie Sene               =  -0.17      186  |   -0.37 1927 |   +0.20 1420 |   +8.33  821 |  Colorado St.
1690  Jadeah Marshall           =  -0.17      126  |   -0.15 1711 |   -0.02 1660 |   -6.34 2068 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Olivia Klanac             =  -0.17      354  |   +1.85  404 |   -2.02 3040 |   -3.39 1803 |  Coastal Carolina
1692  Braxcynn Baker            =  -0.17      388  |   -0.32 1876 |   +0.15 1474 |   +4.00 1154 |  Southern Ill.
1693  Hilary Fuller             =  -0.17      130  |   -0.65 2175 |   +0.48 1134 |   +7.35  882 |  Oregon
1694  Norah Gessert             =  -0.17      239  |   +0.17 1398 |   -0.34 1959 |   -1.39 1634 |  Creighton
1695  Camri Hobbs               =  -0.17      201  |   +0.22 1370 |   -0.39 2013 |   +4.67 1107 |  Western Caro.
1696  Sara Lewis                =  -0.17      360  |   +0.34 1277 |   -0.51 2140 |   +2.71 1260 |  George Washington
1697  Allyson Ferguson          =  -0.17      182  |   -0.95 2416 |   +0.78  902 |   -2.23 1700 |  Arkansas St.
1698  Tatum Boettjer            =  -0.18      108  |   +0.05 1514 |   -0.23 1871 |   -1.91 1673 |  Western Ky.
1699  Jasmynne Gibson           =  -0.18      227  |   +0.16 1411 |   -0.34 1960 |   +9.01  787 |  UCF
1700  Jana Vesic                =  -0.18      104  |   -0.26 1812 |   +0.07 1558 |   +6.24  976 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Alexis Eberz              =  -0.18      226  |   +0.88  875 |   -1.06 2628 |   -1.79 1668 |  Villanova
1702  Hayven Smith              =  -0.18      254  |   +0.71  993 |   -0.89 2503 |   -2.82 1757 |  Western Ky.
1703  Emilia Coleman            =  -0.18      266  |   -0.85 2336 |   +0.67  988 |   -5.82 2027 |  La Salle
1704  Arynn Finley              =  -0.18      229  |   -1.36 2691 |   +1.17  600 |   +0.75 1438 |  Arizona
1705  Claire Sheppard           =  -0.19      208  |   -0.21 1767 |   +0.02 1609 |   -4.38 1897 |  South Dakota St.
1706  Bella Pucci               =  -0.19      457  |   -0.53 2070 |   +0.35 1265 |   -2.71 1749 |  Binghamton
1707  Maja Rohkohl              =  -0.19      173  |   -0.18 1747 |   -0.01 1637 |   +4.16 1144 |  Duquesne
1708  Sydney Huber              =  -0.19      318  |   +1.96  375 |   -2.15 3075 |   +9.26  772 |  Murray St.
1709  Kennedy Younkin           =  -0.19      231  |   -1.45 2743 |   +1.26  546 |  -18.06 2749 |  Northern Ky.
1710  Ave Odegard               =  -0.19      152  |   +0.16 1410 |   -0.35 1979 |  -11.21 2415 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Chloe Mann                =  -0.20      306  |   -0.36 1916 |   +0.16 1460 |   +1.27 1387 |  Grand Canyon
1712  Abby Krzewinski           =  -0.20      186  |   -1.19 2592 |   +0.99  716 |   -2.13 1694 |  North Dakota St.
1713  Diamond Watters           =  -0.20      160  |   +0.66 1038 |   -0.85 2460 |   -1.57 1644 |  Towson
1714  Jazzy Wilkerson           =  -0.20      246  |   -0.94 2403 |   +0.74  933 |   -1.51 1641 |  Idaho St.
1715  Caylee Simpson            =  -0.20      189  |   -0.86 2342 |   +0.67  991 |  -11.61 2440 |  Alabama St.
1716  Kassidy Thompson          =  -0.20      265  |   -0.60 2128 |   +0.40 1212 |   +4.16 1145 |  New Hampshire
1717  Jada Cook                 =  -0.20      203  |   +0.13 1439 |   -0.33 1951 |   -0.35 1534 |  Stony Brook
1718  Catherine Gilwee          =  -0.20      368  |   +1.67  464 |   -1.87 3003 |   +2.82 1251 |  Vermont
1719  Maya Kovacic              =  -0.21      109  |   -0.27 1827 |   +0.06 1577 |   -3.40 1804 |  St. Thomas (MN)
1720  Ava Marr                  =  -0.21      319  |   -0.06 1619 |   -0.15 1794 |  +10.46  700 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jordin Richardson         =  -0.21      166  |   -0.64 2157 |   +0.42 1194 |   -9.37 2276 |  Radford
1722  Sofia Wilson              =  -0.21      329  |   -0.08 1638 |   -0.14 1777 |   -6.94 2111 |  Mercyhurst
1723  Toni Smith                =  -0.22      113  |   +0.36 1262 |   -0.58 2205 |   -7.54 2154 |  American
1724  Mariah Sain               =  -0.22      316  |   -0.85 2334 |   +0.63 1014 |   -0.54 1554 |  Charlotte
1725  Jada Graves               =  -0.22      203  |   -1.12 2550 |   +0.90  796 |   -4.35 1893 |  Lamar University
1726  Ava Raymond               =  -0.22      293  |   -0.12 1683 |   -0.11 1745 |   -0.83 1585 |  UT Arlington
1727  Ellie Richardson          =  -0.23      259  |   +0.42 1216 |   -0.64 2259 |   +5.08 1073 |  Western Caro.
1728  Haeli Tart                =  -0.23      147  |   -0.96 2420 |   +0.73  938 |   +2.47 1280 |  Southern Ill.
1729  Rory Conboy               =  -0.23      140  |   -0.08 1647 |   -0.15 1782 |   -5.47 2000 |  SIUE
1730  Kiara Croskey             =  -0.23      297  |   -1.02 2465 |   +0.79  893 |   +1.48 1372 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Destiny Robinson          =  -0.23      177  |   -0.10 1661 |   -0.13 1771 |   -0.18 1522 |  Toledo
1732  ZaRihanna Rudolph         =  -0.23      225  |   +0.72  981 |   -0.96 2550 |   -6.78 2097 |  Jacksonville
1733  Audreonia Benson          =  -0.24      222  |   -1.28 2653 |   +1.04  687 |   -2.31 1712 |  Arkansas St.
1734  Melissa Odom              =  -0.24      172  |   -0.06 1624 |   -0.19 1830 |   +6.49  956 |  Florida St.
1735  Caitlyn Jones             =  -0.25      511  |   +0.93  839 |   -1.18 2698 |   +6.40  963 |  UCF
1736  Doyinsola Modesayor Lijir =  -0.25      263  |   +1.48  558 |   -1.73 2947 |   +1.59 1362 |  DePaul
1737  Evelyn Shane              =  -0.25      319  |   +1.33  634 |   -1.58 2898 |   -0.38 1538 |  Saint Louis
1738  Salese Blow               =  -0.25      123  |   +0.29 1312 |   -0.54 2166 |   +6.90  926 |  Texas A&M
1739  Veronaye Charlton         =  -0.25      275  |   -0.34 1894 |   +0.09 1539 |   -1.18 1615 |  Austin Peay
1740  Claudia Lazaro            =  -0.25      266  |   -0.36 1914 |   +0.11 1516 |   -8.82 2246 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Paige Engels              =  -0.26      174  |   -0.18 1745 |   -0.08 1718 |   -6.87 2102 |  Cornell
1742  Lydia Cajuste             =  -0.26      210  |   +0.16 1408 |   -0.42 2055 |   -3.45 1811 |  SFA
1743  Marya Hudgins             =  -0.26      126  |   -0.58 2110 |   +0.31 1293 |  +12.57  603 |  West Virginia
1744  Zaniah Zellous            =  -0.27      165  |   -0.46 1994 |   +0.19 1434 |   +0.89 1427 |  East Carolina
1745  Jessie Joaquim            =  -0.27      306  |   -0.68 2196 |   +0.41 1203 |   -6.70 2092 |  Akron
1746  Dani Guedet               =  -0.27      315  |   -0.13 1702 |   -0.14 1775 |   -9.54 2285 |  Valparaiso
1747  Ella Mahaffey             =  -0.27      250  |   +0.06 1513 |   -0.33 1943 |   -7.58 2158 |  Colgate
1748  Haven Joseph              =  -0.27      186  |   -0.76 2266 |   +0.49 1123 |  -13.70 2549 |  Oral Roberts
1749  Alexis Hess               =  -0.27      163  |   -0.82 2309 |   +0.55 1085 |   +3.54 1201 |  Sacramento St.
1750  Janie Bachmann            =  -0.27      339  |   -0.29 1849 |   +0.02 1611 |   -5.71 2015 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Lili Harrison             =  -0.28      139  |   -0.93 2393 |   +0.65 1001 |   -2.86 1760 |  Wichita St.
1752  Tiani Ellison             =  -0.28      191  |   -0.04 1607 |   -0.23 1873 |   -3.59 1818 |  Central Ark.
1753  Katie Fox                 =  -0.28      176  |   -0.56 2097 |   +0.29 1318 |   -4.40 1898 |  SFA
1754  Rita Gomes                =  -0.28      116  |   +0.67 1029 |   -0.94 2537 |   -7.55 2156 |  Milwaukee
1755  Taylor Rietveld           =  -0.28      137  |   +0.23 1355 |   -0.51 2136 |   -4.29 1886 |  North Texas
1756  Laila Abdurraqib          =  -0.28      248  |   +0.35 1269 |   -0.63 2247 |   -5.85 2029 |  New Mexico
1757  Sierra Carson             =  -0.28      170  |   -1.03 2472 |   +0.75  929 |   -1.37 1631 |  Dartmouth
1758  Izzy McPherson            =  -0.28      361  |   -1.21 2610 |   +0.92  774 |   +6.23  979 |  Chattanooga
1759  Emma Najjuma              =  -0.28      176  |   +0.15 1422 |   -0.43 2061 |   -2.55 1730 |  Santa Clara
1760  Audrey Annee              =  -0.28      108  |   -0.47 2007 |   +0.19 1445 |   +0.69 1445 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Alex Newson               =  -0.28      297  |   +0.29 1317 |   -0.57 2192 |  +10.72  688 |  Rhode Island
1762  Nyla McFadden             =  -0.28      214  |   -0.22 1777 |   -0.07 1705 |   +7.03  910 |  UCF
1763  Leah Crosby               =  -0.29      386  |   -0.54 2074 |   +0.25 1362 |   -8.18 2214 |  FDU
1764  Rita Nazario              =  -0.29      228  |   -0.22 1781 |   -0.07 1701 |   -5.44 1999 |  CSUN
1765  Cha Gardner               =  -0.29      203  |   -0.70 2213 |   +0.41 1204 |   -4.79 1941 |  SFA
1766  Kayanna Cox               =  -0.29      273  |   +0.46 1183 |   -0.75 2357 |   -2.40 1715 |  UIW
1767  Averi Aaron               =  -0.29      315  |   -0.50 2042 |   +0.21 1411 |   +4.82 1098 |  Purdue
1768  Casey Vyverman            =  -0.29      199  |   -1.04 2487 |   +0.75  924 |   -0.61 1561 |  Western Mich.
1769  Kiaya Davis               =  -0.29      197  |   +0.27 1324 |   -0.57 2188 |  -11.55 2435 |  Campbell
1770  Va'Nyah Otey              =  -0.30      224  |   -0.44 1985 |   +0.15 1477 |  -13.36 2536 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Stephie Salumu            =  -0.30      278  |   -1.01 2461 |   +0.71  953 |  -13.17 2526 |  Northwestern St.
1772  Cyriah Griffin            =  -0.30      246  |   -0.92 2387 |   +0.62 1026 |   +4.04 1150 |  VCU
1773  Alondra Lizama            =  -0.30      147  |   +0.58 1102 |   -0.89 2495 |  -12.50 2489 |  Northern Ariz.
1774  Danielle Cameron          =  -0.30      328  |   +0.06 1507 |   -0.37 1992 |   -3.14 1782 |  Youngstown St.
1775  Alexandra Cummins         =  -0.31      302  |   +0.29 1316 |   -0.59 2212 |   +0.17 1491 |  UC San Diego
1776  Gracie Gallegos           =  -0.31      307  |   -0.73 2233 |   +0.42 1197 |   +1.82 1339 |  UC Irvine
1777  Emma Hart                 =  -0.31      210  |   -0.74 2248 |   +0.44 1174 |  -11.74 2450 |  Denver
1778  Quinn Eubank              =  -0.31      373  |   -0.53 2065 |   +0.22 1403 |   -8.72 2241 |  Belmont
1779  Sophie Nascimento         =  -0.31      320  |   -0.39 1946 |   +0.08 1551 |   -5.55 2004 |  Sacred Heart
1780  Lanelle Wright            =  -0.31      208  |   +0.13 1442 |   -0.44 2074 |   +1.14 1403 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Angeliki Ziaka            =  -0.32      346  |   -0.75 2257 |   +0.43 1179 |   -2.40 1716 |  UC Davis
1782  Jestiny Dixon             =  -0.32      230  |   -2.04 3024 |   +1.72  348 |  -29.28 3107 |  Southern U.
1783  Rosa Smith                =  -0.32      280  |   -0.93 2400 |   +0.61 1031 |   +0.89 1426 |  UC San Diego
1784  Eanae Dagons              =  -0.32      350  |   -0.61 2137 |   +0.29 1312 |   -4.71 1936 |  Indiana St.
1785  Alayna Kraus              =  -0.32      204  |   -0.21 1770 |   -0.11 1753 |   +1.78 1342 |  San Diego St.
1786  Kat Righeimer             =  -0.32      164  |   +2.17  304 |   -2.49 3148 |   +1.49 1371 |  Northwestern
1787  Alanna Neale              =  -0.32      345  |   +0.55 1130 |   -0.87 2483 |   -0.31 1530 |  Seattle U
1788  Katelyn Field             =  -0.33      124  |   +0.11 1455 |   -0.44 2070 |   +3.59 1198 |  Oregon St.
1789  Nalyce Dudley             =  -0.33      330  |   -1.51 2778 |   +1.18  597 |   -5.38 1994 |  Sacred Heart
1790  Cheyanne Kemp             =  -0.33      196  |   -0.02 1578 |   -0.31 1934 |   -1.75 1665 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Emilia Dannebauer         =  -0.33      118  |   -0.12 1691 |   -0.21 1851 |   +1.32 1384 |  UAB
1792  Zoe Shanahan              =  -0.33      156  |   -0.10 1656 |   -0.23 1875 |   +1.83 1338 |  Pepperdine
1793  Nya Burns                 =  -0.33      299  |   -0.77 2271 |   +0.44 1172 |   +0.12 1496 |  UAB
1794  Olivia Medford            =  -0.33      229  |   -0.51 2043 |   +0.17 1452 |   -6.05 2046 |  Tarleton St.
1795  Mary Copple               =  -0.33      116  |   -1.53 2787 |   +1.20  582 |   -7.15 2124 |  Canisius
1796  Camryn Collins            =  -0.33      271  |   +0.31 1296 |   -0.65 2260 |   -0.28 1529 |  Northeastern
1797  Anja Ekstrom              =  -0.33      169  |   +1.00  803 |   -1.34 2789 |   -8.03 2203 |  McNeese
1798  Caydence Hadley           =  -0.33      355  |   +0.60 1084 |   -0.93 2534 |   +2.36 1292 |  Siena
1799  Osadebamwen Igbinedion Om =  -0.34      270  |   -0.84 2325 |   +0.51 1112 |  -10.03 2318 |  Valparaiso
1800  Angel Wilkinson           =  -0.34      224  |   -1.66 2849 |   +1.33  504 |  -13.22 2531 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Heidur Karlsdottir        =  -0.34      171  |   +0.26 1339 |   -0.59 2213 |  +10.75  685 |  Colorado St.
1802  Emily Bratton             =  -0.34      271  |   +0.07 1500 |   -0.41 2040 |   +2.27 1300 |  Marshall
1803  Kirsten Lewis-Williams    =  -0.34      373  |   -0.39 1941 |   +0.04 1590 |   +1.68 1354 |  Eastern Ky.
1804  Kali Barrett              =  -0.35      112  |   -1.24 2633 |   +0.89  806 |   +0.56 1458 |  Cincinnati
1805  Milee Smith               =  -0.35      222  |   -0.11 1677 |   -0.23 1872 |   +7.86  858 |  Dayton
1806  Josie Agnew               =  -0.35      316  |   -0.95 2418 |   +0.61 1033 |   +2.57 1274 |  California Baptist
1807  Madison Fitzgibbon        =  -0.35      293  |   +0.42 1218 |   -0.76 2374 |   -5.75 2021 |  Milwaukee
1808  Malaya Jones              =  -0.35      385  |   -1.08 2513 |   +0.73  943 |   -2.55 1731 |  Louisiana
1809  Britiya Curtis            =  -0.35      296  |   -0.65 2172 |   +0.30 1307 |   -2.76 1750 |  Nicholls
1810  Colleena Bryant           =  -0.35      186  |   +1.27  662 |   -1.62 2908 |   -6.66 2090 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Madison Eddings           =  -0.35      198  |   -0.54 2082 |   +0.19 1437 |  -15.80 2648 |  Jackson St.
1812  Jade Clack                =  -0.35      296  |   -0.00 1561 |   -0.35 1977 |  +12.65  598 |  Tulsa
1813  Alli Carlson              =  -0.36      291  |   -1.66 2848 |   +1.31  519 |   -1.69 1659 |  Western Mich.
1814  Drew Jordon               =  -0.36      167  |   -1.51 2777 |   +1.15  616 |   -6.73 2094 |  New Mexico
1815  Madison Ohm               =  -0.36      355  |   -0.06 1620 |   -0.30 1927 |   -5.40 1995 |  Marist
1816  Amelia Hobson             =  -0.36      344  |   +0.77  949 |   -1.13 2672 |   -4.64 1925 |  FGCU
1817  Yana Karamfilova          =  -0.36      193  |   -0.16 1725 |   -0.20 1850 |   -5.40 1996 |  Pacific
1818  SaBreya Monsanto          =  -0.37      160  |   -1.24 2634 |   +0.88  821 |   -1.35 1629 |  ETSU
1819  Destini Craig             =  -0.37      329  |   +0.65 1042 |   -1.02 2606 |   -5.07 1964 |  IU Indy
1820  Sydney White              =  -0.37      261  |   -0.29 1854 |   -0.08 1717 |   -1.39 1633 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Clearia Peterson          =  -0.37      188  |   -0.63 2155 |   +0.26 1346 |   +0.04 1501 |  Austin Peay
1822  Lea Vukic                 =  -0.37      268  |   -1.26 2639 |   +0.89  815 |   +3.78 1176 |  Yale
1823  Izzy Adams                =  -0.37      320  |   -0.38 1935 |   +0.01 1616 |   +5.31 1055 |  Bryant
1824  Destiny Lewis             =  -0.37      112  |   -0.46 1996 |   +0.09 1541 |  -24.77 3004 |  Grambling
1825  Otaifo Esenabhalu         =  -0.37      237  |   -0.92 2384 |   +0.55 1081 |   +1.15 1401 |  North Texas
1826  Lianna Baxter             =  -0.37      165  |   -0.70 2214 |   +0.33 1279 |   -4.02 1859 |  Oakland
1827  Shirel Nahum              =  -0.37      272  |   +0.17 1397 |   -0.54 2169 |   +2.01 1322 |  UC Irvine
1828  Haley Walker              =  -0.37      138  |   +0.29 1310 |   -0.67 2280 |   +0.92 1422 |  Fla. Atlantic
1829  Lily Graves               =  -0.38      177  |   -1.02 2467 |   +0.65 1004 |   -8.14 2211 |  Southern Ind.
1830  LaReesha Cawthorn         =  -0.38      242  |   +0.19 1389 |   -0.56 2187 |   -4.44 1903 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Justine Mouyokolo         =  -0.38      176  |   -0.23 1794 |   -0.15 1785 |   +5.73 1016 |  New Mexico St.
1832  Naia Tanuvasa             =  -0.38      229  |   -0.62 2142 |   +0.23 1380 |   -0.38 1539 |  Utah Valley
1833  Emma Pique                =  -0.38      176  |   -1.71 2881 |   +1.32  506 |  +10.66  691 |  Texas St.
1834  Jada Leonard              =  -0.39      222  |   -0.69 2204 |   +0.30 1300 |   -4.65 1927 |  Youngstown St.
1835  Ny'Keria Flowers          =  -0.39      202  |   -0.81 2305 |   +0.43 1191 |   -9.88 2302 |  Alabama St.
1836  Precious Omoshola         =  -0.39      204  |   -0.46 2002 |   +0.08 1554 |   +2.07 1315 |  Fordham
1837  Alex Pirog                =  -0.39      218  |   -0.97 2428 |   +0.59 1058 |   -5.78 2024 |  Northern Colo.
1838  Chloe Escanillas          =  -0.39      231  |   -0.04 1609 |   -0.34 1971 |   -4.57 1917 |  Marist
1839  Evangelia Paulk           =  -0.39      128  |   +0.46 1181 |   -0.85 2456 |   +8.75  801 |  Iowa St.
1840  Rachael Chilicki          =  -0.39      221  |   +0.04 1529 |   -0.43 2060 |  -19.26 2811 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Ellery Minch              =  -0.39      127  |   +0.05 1516 |   -0.45 2082 |   -5.33 1987 |  Western Ky.
1842  Chloe Gannon              =  -0.39      245  |   +0.44 1197 |   -0.84 2445 |   -7.63 2170 |  Southern Ind.
1843  Kaleigh Thompson          =  -0.40      194  |   +0.34 1276 |   -0.74 2344 |   +9.53  752 |  Louisiana Tech
1844  Sinaya Gibson             =  -0.40      100  |   -0.47 2004 |   +0.07 1565 |   -6.02 2041 |  West Florida
1845  Kya Hurt                  =  -0.40      137  |   +0.70 1007 |   -1.09 2649 |   +6.76  934 |  UCF
1846  Ongolea Afu               =  -0.40      218  |   +1.03  783 |   -1.43 2839 |   +0.02 1504 |  West Ga.
1847  Leyocha Marigney          =  -0.40      180  |   -1.09 2518 |   +0.68  978 |   -0.49 1546 |  Marshall
1848  Rayne Wright              =  -0.40      214  |   +1.14  732 |   -1.54 2878 |   +6.73  938 |  Richmond
1849  Noelle Anthon             =  -0.40      110  |   -0.55 2089 |   +0.15 1476 |   +7.21  890 |  Marquette
1850  Colleen Phiri             =  -0.41      344  |   -1.27 2646 |   +0.87  825 |   -5.12 1967 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Pahlyss Hokianga          =  -0.41      207  |   +0.43 1213 |   -0.83 2440 |   +3.49 1204 |  Portland
1852  Neso Anisiobi             =  -0.41      254  |   +0.16 1402 |   -0.58 2199 |  -17.03 2709 |  Little Rock
1853  Elizabeth Abiara          =  -0.42      172  |   +0.44 1198 |   -0.86 2468 |   +3.34 1213 |  Sacramento St.
1854  Skyla Tuthill             =  -0.42      360  |   -0.29 1845 |   -0.13 1770 |   -3.20 1789 |  Fla. Atlantic
1855  McKenna Johnson           =  -0.42      125  |   -1.33 2677 |   +0.91  790 |   -4.33 1890 |  North Dakota St.
1856  Chelsy Singleton          =  -0.42      215  |   -0.57 2108 |   +0.15 1471 |  -11.22 2416 |  A&M-Corpus Christi
1857  Aiyanna Perkins           =  -0.42      317  |   -1.04 2488 |   +0.62 1025 |   -0.40 1542 |  Massachusetts
1858  Linda Amaning             =  -0.42      173  |   -0.75 2255 |   +0.33 1282 |   -4.13 1868 |  Central Ark.
1859  Janyah Bohanon            =  -0.42      376  |   +0.40 1234 |   -0.82 2426 |  -14.44 2584 |  Eastern Ill.
1860  Delainey Miller           =  -0.43      304  |   +0.09 1478 |   -0.52 2145 |   -2.37 1713 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jenna Twedt               =  -0.43      264  |   +0.75  962 |   -1.18 2703 |  -11.09 2407 |  UNI
1862  Kamryn Corporan           =  -0.43      315  |   +0.38 1246 |   -0.81 2413 |   -5.34 1988 |  Jacksonville St.
1863  Mia Davis                 =  -0.43      321  |   +0.18 1390 |   -0.61 2237 |   -5.75 2020 |  Old Dominion
1864  Avery Mier                =  -0.43      114  |   -1.13 2558 |   +0.70  965 |   -5.11 1966 |  Central Ark.
1865  Brenna Burk               =  -0.43      282  |   -0.52 2057 |   +0.09 1540 |  -13.95 2562 |  Little Rock
1866  Logan Luebbers Palmer     =  -0.44      237  |   -0.19 1757 |   -0.25 1888 |   -8.74 2242 |  Radford
1867  Joniyah Bland-Fitzpatrick =  -0.44      346  |   +0.16 1403 |   -0.60 2221 |   -1.77 1667 |  Bowling Green
1868  Eva DeChent               =  -0.44      358  |   -0.12 1685 |   -0.32 1941 |   +2.44 1283 |  San Diego St.
1869  Ofek Talker               =  -0.44      129  |   +0.34 1282 |   -0.78 2391 |   +5.63 1022 |  DePaul
1870  Ava Locklear              =  -0.44      350  |   -1.14 2563 |   +0.69  973 |   +2.26 1301 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Kayte-Madison Bjornstad   =  -0.45      271  |   +0.10 1461 |   -0.55 2175 |   -8.22 2216 |  Samford
1872  Paris Lauro               =  -0.45      148  |   +0.69 1011 |   -1.14 2678 |   -2.44 1719 |  Weber St.
1873  Celena Grant              =  -0.45      248  |   +0.13 1438 |   -0.58 2202 |   -7.43 2144 |  Canisius
1874  Amaya Williams            =  -0.45      187  |   +0.08 1487 |   -0.53 2164 |   -2.78 1752 |  UT Arlington
1875  Kinley Paterson           =  -0.45      186  |   +0.32 1295 |   -0.77 2380 |   +1.18 1399 |  USC Upstate
1876  Hannah Coons              =  -0.45      210  |   +0.59 1091 |   -1.05 2619 |  -10.84 2378 |  Oral Roberts
1877  Morgan Borgstadt          =  -0.46      266  |   -2.19 3074 |   +1.74  340 |   -4.36 1894 |  UIW
1878  Taliah Lee                =  -0.46      226  |   -0.01 1572 |   -0.45 2083 |  -10.62 2361 |  Lipscomb
1879  Laura Hauge               =  -0.46      233  |   +0.12 1453 |   -0.58 2198 |   -3.31 1797 |  St. Thomas (MN)
1880  Joya Crawford             =  -0.46      276  |   +0.38 1245 |   -0.84 2449 |   +1.87 1330 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Avery Gordon              =  -0.46      215  |   +0.01 1555 |   -0.47 2107 |   +4.12 1148 |  Purdue
1882  Merceius Mili             =  -0.46      105  |   -0.10 1657 |   -0.37 1994 |  -16.60 2685 |  Wyoming
1883  Makayla Johnson           =  -0.47      249  |   -1.38 2711 |   +0.92  785 |   +1.28 1386 |  George Mason
1884  Stacy Chovino             =  -0.47      291  |   -0.38 1933 |   -0.09 1731 |   +5.63 1024 |  New Mexico St.
1885  Anaya Harris              =  -0.47      168  |   +0.10 1474 |   -0.56 2186 |   -2.69 1748 |  Marshall
1886  Nevaeh Scott              =  -0.47      400  |   +0.03 1537 |   -0.50 2123 |   -9.40 2278 |  ULM
1887  Skylar Durley             =  -0.47      250  |   +0.03 1539 |   -0.50 2125 |  -13.46 2540 |  Penn St.
1888  Katarina Knezevic         =  -0.47      113  |   -0.18 1746 |   -0.29 1922 |   +6.55  952 |  VCU
1889  Trinity Massenberg        =  -0.47      219  |   -0.11 1672 |   -0.36 1987 |   +1.86 1336 |  George Mason
1890  Grecia Ferrer Leal        =  -0.47      377  |   -2.22 3079 |   +1.74  336 |   +1.70 1351 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Naomi Benson              =  -0.48      136  |   -0.44 1983 |   -0.04 1672 |   +2.39 1290 |  Cincinnati
1892  Madison Hurta             =  -0.48      148  |   +0.73  976 |   -1.21 2723 |   -4.86 1946 |  Houston Christian
1893  Alaina Dadzie             =  -0.48      122  |   +0.76  954 |   -1.25 2750 |   -2.62 1736 |  Bucknell
1894  Kylie Marshall            =  -0.48      210  |   -1.14 2564 |   +0.66  995 |   +5.36 1050 |  Southern Miss.
1895  Laila Tull                =  -0.48      177  |   -0.73 2238 |   +0.25 1367 |  -17.34 2721 |  Gardner-Webb
1896  Mason Quinn               =  -0.49      301  |   +0.58 1104 |   -1.07 2633 |   +1.20 1396 |  Boise St.
1897  Karris Allen              =  -0.49      347  |   +0.52 1149 |   -1.00 2589 |  -14.09 2569 |  Southeast Mo. St.
1898  Olivia Tredrea            =  -0.49      179  |   -0.29 1848 |   -0.20 1844 |   -2.30 1707 |  North Ala.
1899  Gianna Angiolet           =  -0.49      284  |   -0.12 1694 |   -0.36 1989 |  -12.42 2484 |  UTRGV
1900  Abby Jegede               =  -0.49      281  |   -0.89 2362 |   +0.40 1217 |   -7.55 2157 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Aubree Hupp               =  -0.49      318  |   -0.01 1566 |   -0.48 2117 |   -5.53 2003 |  Canisius
1902  Aoibhe Gormley            =  -0.49      146  |   +0.02 1544 |   -0.52 2146 |   -4.19 1877 |  Boston U.
1903  Mary Gibbons              =  -0.49      311  |   -0.40 1948 |   -0.10 1740 |  -10.08 2324 |  Navy
1904  Ruth Banjoko              =  -0.50      234  |   +0.18 1394 |   -0.67 2291 |  -13.06 2521 |  Ark.-Pine Bluff
1905  Peyton Hill               =  -0.51      381  |   +0.80  931 |   -1.31 2779 |  -10.85 2379 |  Eastern Mich.
1906  Jalei Pillow              =  -0.51      322  |   +1.35  629 |   -1.85 3000 |   -5.72 2017 |  FGCU
1907  Grace Sundback            =  -0.51      176  |   -0.64 2161 |   +0.13 1493 |   +1.02 1415 |  Siena
1908  Karis Finley              =  -0.51      215  |   -0.79 2287 |   +0.27 1336 |   -3.10 1777 |  Drake
1909  Shaneka Campbell          =  -0.51      116  |   +0.61 1078 |   -1.12 2667 |   +2.44 1284 |  Richmond
1910  Unique Horton             =  -0.52      323  |   -0.31 1870 |   -0.20 1848 |   -3.90 1846 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Mia Gaines                =  -0.52      138  |   -0.89 2368 |   +0.37 1243 |   +0.84 1429 |  Southern Ill.
1912  Taryn Campbell            =  -0.52      288  |   +0.51 1153 |   -1.03 2613 |  -12.88 2512 |  Central Conn. St.
1913  Maya Chocano              =  -0.52      163  |   -0.65 2178 |   +0.13 1488 |   -2.24 1702 |  Arkansas St.
1914  Ella Wickstrom            =  -0.52      238  |   -0.36 1913 |   -0.16 1806 |   -7.88 2191 |  Buffalo
1915  Emerald Parker            =  -0.52      330  |   -0.96 2423 |   +0.44 1169 |   +7.20  891 |  Texas A&M
1916  Grace Koepke              =  -0.52      170  |   -0.72 2228 |   +0.20 1431 |  -11.56 2436 |  American
1917  Maria Sánchez Pitarch     =  -0.53      336  |   +0.02 1542 |   -0.55 2177 |   -6.38 2070 |  Canisius
1918  N'Kiyah Burge             =  -0.53      163  |   +0.04 1527 |   -0.57 2189 |   -4.69 1932 |  UIW
1919  Grace Carstensen          =  -0.53      122  |   -1.48 2760 |   +0.96  747 |   -8.02 2199 |  Fla. Atlantic
1920  Amelia Raidaveta          =  -0.53      104  |   -0.23 1786 |   -0.30 1929 |   -6.23 2059 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Anna Stromberg            =  -0.53      195  |   -0.28 1840 |   -0.25 1891 |   -9.82 2297 |  NIU
1922  Summah Hanson             =  -0.53      195  |   -1.06 2500 |   +0.53 1098 |   +1.54 1368 |  UC Irvine
1923  Kendall Barnes            =  -0.53      130  |   -0.36 1912 |   -0.18 1819 |   -6.51 2081 |  Milwaukee
1924  Jasmine Davis             =  -0.53      301  |   -0.41 1955 |   -0.13 1766 |  -13.92 2561 |  Ark.-Pine Bluff
1925  Hope Counts               =  -0.54      256  |   -0.02 1587 |   -0.51 2142 |  -10.95 2395 |  Lipscomb
1926  Brooke Murrell            =  -0.54      298  |   -0.47 2006 |   -0.07 1713 |   -9.97 2310 |  Denver
1927  Camille Wiley             =  -0.54      118  |   -0.97 2424 |   +0.43 1188 |  -24.16 2985 |  LIU
1928  Lorena Awou               =  -0.54      128  |   +0.03 1536 |   -0.57 2193 |  +19.02  378 |  Baylor
1929  Maeva Fotsa               =  -0.54      126  |   -0.33 1881 |   -0.22 1857 |   -7.63 2171 |  Robert Morris
1930  Taylor Derkack            =  -0.54      172  |   -0.10 1662 |   -0.44 2077 |   -1.70 1660 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Brynn Smith               =  -0.55      153  |   +0.13 1440 |   -0.68 2292 |   +5.48 1039 |  Portland
1932  Bolanle Yussuf            =  -0.55      109  |   -0.92 2390 |   +0.38 1236 |  +11.14  660 |  BYU
1933  Keelie O'Hollaren         =  -0.55      383  |   -0.52 2055 |   -0.03 1670 |   -0.58 1557 |  Air Force
1934  Ashley Garner             =  -0.55      277  |   -0.48 2022 |   -0.07 1714 |   -0.11 1510 |  UAB
1935  Avery Cooper              =  -0.56      124  |   +0.21 1377 |   -0.76 2376 |   -5.58 2006 |  Creighton
1936  Kate Schat                =  -0.56      228  |   +0.33 1287 |   -0.88 2494 |   -2.99 1769 |  Santa Clara
1937  Destinee Salgado          =  -0.56      142  |   +0.09 1484 |   -0.64 2257 |   -1.75 1664 |  Charlotte
1938  Tessa Towers              =  -0.56      291  |   +0.36 1266 |   -0.92 2527 |   -6.82 2101 |  Ball St.
1939  Abbey Vallance            =  -0.56      193  |   -2.34 3106 |   +1.77  318 |   -4.47 1907 |  St. Thomas (MN)
1940  Inieye Oruh               =  -0.56      180  |   -1.53 2788 |   +0.97  734 |   +0.30 1479 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Raven Sims                =  -0.56      233  |   +1.15  723 |   -1.72 2945 |  -13.42 2539 |  UT Martin
1942  Mackenzie Wright-Rawls    =  -0.56      282  |   -1.00 2446 |   +0.43 1177 |   +1.76 1344 |  NJIT
1943  Diamond Hunter            =  -0.57      114  |   -1.22 2617 |   +0.65 1003 |  -31.55 3131 |  Southern U.
1944  Jaida Mcdonald            =  -0.57      178  |   -1.16 2574 |   +0.59 1049 |  -10.51 2354 |  Old Dominion
1945  Kayla Cleaveland          =  -0.57      443  |   -1.00 2447 |   +0.43 1186 |   -2.92 1766 |  Ga. Southern
1946  Laura Molnárová           =  -0.57      121  |   +0.19 1383 |   -0.77 2379 |  -18.65 2776 |  LIU
1947  Maiesha Washington        =  -0.57      216  |   -1.79 2924 |   +1.21  571 |   +0.19 1490 |  Missouri St.
1948  Taylah Murtagh            =  -0.58      255  |   -0.80 2303 |   +0.23 1387 |   -7.38 2141 |  Manhattan
1949  Malvina Haziri            =  -0.58      237  |   -0.29 1847 |   -0.29 1919 |   -5.99 2036 |  Washington St.
1950  Aiyanna Culver            =  -0.58      119  |   +0.32 1293 |   -0.89 2504 |   -7.33 2136 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Juju Leroux               =  -0.58      322  |   -0.22 1784 |   -0.35 1980 |   -3.23 1792 |  Fla. Atlantic
1952  Aina Grane Torres         =  -0.58      196  |   -1.17 2583 |   +0.59 1044 |   -6.58 2085 |  Boston U.
1953  Indya Davis               =  -0.58      276  |   -1.17 2581 |   +0.59 1048 |  -19.58 2826 |  Central Mich.
1954  Madyson Elliott           =  -0.58      223  |   -0.01 1574 |   -0.57 2191 |  -12.34 2478 |  Kennesaw St.
1955  Crystal Hardy             =  -0.58      121  |   -1.31 2666 |   +0.72  948 |   -8.96 2250 |  N.C. A&T
1956  Shaena Brew               =  -0.58      323  |   +0.55 1127 |   -1.14 2674 |   -9.86 2301 |  Akron
1957  Erin Sellers              =  -0.59      158  |   -0.40 1953 |   -0.19 1832 |   -4.67 1930 |  Seattle U
1958  Sydnie Rodriguez          =  -0.59      306  |   -0.23 1791 |   -0.36 1988 |   -7.63 2167 |  San Jose St.
1959  NiYonna Asbelle           =  -0.59      351  |   -0.53 2061 |   -0.07 1703 |  -13.62 2545 |  UNC Asheville
1960  Breaunna Ward             =  -0.60      156  |   -1.33 2676 |   +0.73  944 |   -1.19 1618 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Liv Collins               =  -0.60      124  |   -0.41 1959 |   -0.19 1837 |  -17.04 2710 |  Portland St.
1962  Mallory McQuietor         =  -0.61      286  |   +0.41 1225 |   -1.01 2601 |   -9.84 2299 |  Denver
1963  Sophie Lentfer            =  -0.61      236  |   -0.87 2354 |   +0.27 1341 |   -3.32 1799 |  UC Davis
1964  SAMIAH.PUCKETT            =  -0.61      100  |   -0.43 1979 |   -0.18 1823 |  -10.67 2364 |  South Carolina St.
1965  Nina Horvath              =  -0.61      156  |   -1.02 2470 |   +0.41 1205 |   -4.63 1923 |  East Texas A&M
1966  Kyraha Parnell            =  -0.61      138  |   -0.05 1616 |   -0.56 2182 |   +4.36 1131 |  Furman
1967  Grace Foster              =  -0.61      261  |   +0.10 1471 |   -0.71 2314 |   +1.85 1337 |  Boise St.
1968  Ashlynn Chlarson          =  -0.61      166  |   -0.48 2024 |   -0.13 1767 |   +1.22 1393 |  Grand Canyon
1969  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.30 1861 |   -0.31 1933 |   +7.83  859 |  Idaho
1970  MG Talle                  =  -0.61      332  |   -0.39 1940 |   -0.23 1865 |   +4.49 1123 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Kyra Perkins              =  -0.62      290  |   +0.62 1069 |   -1.24 2747 |   -2.65 1740 |  Ga. Southern
1972  Harisa Mehmedovic         =  -0.62       99  |   -1.00 2448 |   +0.38 1237 |  -16.16 2667 |  UC Riverside
1973  Brianna Byars             =  -0.62      540  |   +0.25 1344 |   -0.88 2487 |   +1.75 1345 |  Georgetown
1974  A'Maya Holton             =  -0.62      252  |   -0.24 1798 |   -0.39 2016 |   -6.55 2084 |  UIW
1975  Rachel Kaus               =  -0.63      296  |   -0.23 1793 |   -0.39 2022 |   -6.47 2075 |  Cornell
1976  Chloe Vasquez             =  -0.63      409  |   -0.73 2235 |   +0.10 1530 |   +0.47 1464 |  Iona
1977  Jade Rucker               =  -0.63      237  |   -1.75 2911 |   +1.12  638 |   +0.25 1484 |  Austin Peay
1978  Carla Viegas              =  -0.63      403  |   +0.23 1360 |   -0.86 2466 |   +1.69 1353 |  Duquesne
1979  Stephany Goncalves        =  -0.63      221  |   -0.68 2193 |   +0.04 1591 |   -6.49 2078 |  Tarleton St.
1980  Zanai Barnett-Gay         =  -0.64      333  |   -0.16 1731 |   -0.47 2110 |   -5.95 2033 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Katka Sediva              =  -0.64      147  |   -0.69 2206 |   +0.05 1580 |   +2.08 1314 |  Purdue
1982  Kennedy Hall              =  -0.64      146  |   +0.01 1552 |   -0.65 2266 |   -3.93 1850 |  Hampton
1983  Nia Chima                 =  -0.64      286  |   -0.68 2200 |   +0.04 1597 |   -0.72 1568 |  UMass Lowell
1984  Jordan Thomas             =  -0.64      182  |   -0.05 1617 |   -0.59 2210 |  +10.98  665 |  Georgia
1985  Sidney Quinn              =  -0.64      104  |   -0.48 2021 |   -0.16 1808 |  -10.95 2392 |  Navy
1986  Fatima Ibrahim            =  -0.65      143  |   +0.21 1376 |   -0.86 2471 |   +4.90 1093 |  Dayton
1987  Jada Mills                =  -0.65      156  |   -0.91 2377 |   +0.26 1352 |  -16.58 2681 |  Saint Peter's
1988  Gwendlyn McGrew           =  -0.65      309  |   +0.55 1125 |   -1.21 2719 |   -3.44 1809 |  UIW
1989  Yves Cox                  =  -0.65      152  |   -0.25 1804 |   -0.41 2036 |   -9.06 2259 |  N.C. A&T
1990  Aina Perez Mesquida       =  -0.65      245  |   -0.99 2436 |   +0.33 1280 |   +0.31 1478 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  MADDIE.LEACH              =  -0.66      198  |   -0.13 1700 |   -0.53 2155 |   +6.74  937 |  James Madison
1992  Madison Williams          =  -0.66      193  |   +0.43 1211 |   -1.09 2643 |   -4.69 1933 |  UIW
1993  Lola Bond                 =  -0.66      104  |   +0.07 1501 |   -0.72 2329 |   -4.23 1881 |  Western Ky.
1994  Marley Long               =  -0.67      183  |   -0.31 1871 |   -0.35 1978 |   -1.12 1609 |  William & Mary
1995  Cate MacDonald            =  -0.67      368  |   +0.34 1281 |   -1.01 2592 |   -5.63 2011 |  Dartmouth
1996  Preslee Hartsock          =  -0.67      292  |   -0.14 1706 |   -0.53 2159 |  -11.04 2402 |  Oral Roberts
1997  Denver Carlton            =  -0.67      210  |   -0.58 2111 |   -0.09 1732 |   +0.66 1451 |  William & Mary
1998  Grace O'Gara              =  -0.67      422  |   +0.56 1120 |   -1.23 2737 |   -0.12 1513 |  West Ga.
1999  Hayden Hearst             =  -0.68      126  |   +0.29 1313 |   -0.96 2555 |  +10.75  684 |  Texas St.
2000  Liv Yergensen             =  -0.68      221  |   -1.49 2763 |   +0.81  868 |   -4.07 1862 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Fernanda Ovalle           =  -0.68      347  |   -0.26 1816 |   -0.42 2057 |  -10.60 2359 |  Eastern Mich.
2002  MELONEY.THAMES            =  -0.68      324  |   -0.27 1829 |   -0.41 2046 |   +3.63 1194 |  Southern Miss.
2003  Amaya Harris              =  -0.68      354  |   -0.52 2060 |   -0.16 1802 |  -15.61 2644 |  N.C. Central
2004  Delaney Arredondo         =  -0.69      165  |   -0.96 2422 |   +0.27 1329 |   -7.48 2149 |  Nevada
2005  MD Ntambue                =  -0.69      409  |   -1.41 2728 |   +0.72  947 |   -8.43 2227 |  Loyola Chicago
2006  Jelena Savic              =  -0.69      214  |   -0.92 2386 |   +0.23 1383 |   +3.08 1232 |  Sacramento St.
2007  Kenleigh Woods            =  -0.69      310  |   -0.66 2180 |   -0.04 1673 |   -0.76 1572 |  Eastern Ky.
2008  Cristina Jones            =  -0.69      390  |   +0.53 1136 |   -1.23 2734 |   -0.52 1549 |  Seattle U
2009  Carolina Williams         =  -0.69      293  |   -1.16 2572 |   +0.46 1154 |   +3.86 1168 |  New Hampshire
2010  Saniya Jackson            =  -0.70      340  |   +1.43  587 |   -2.13 3068 |   -8.05 2206 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Silvia Gonzalez           =  -0.71      333  |   -0.07 1631 |   -0.63 2250 |   -0.90 1592 |  Cleveland St.
2012  Chloe Chard Peloquin      =  -0.71      142  |   -0.62 2148 |   -0.08 1726 |  -19.83 2840 |  UT Martin
2013  Emilie Brzoňová           =  -0.71      154  |   -0.46 1997 |   -0.25 1890 |   +1.11 1407 |  Virginia
2014  Brooklyn Taylor           =  -0.71       99  |   -0.47 2016 |   -0.24 1877 |  -20.40 2856 |  Norfolk St.
2015  Anja Djukic               =  -0.71      265  |   -0.70 2211 |   -0.01 1647 |   -5.58 2005 |  Coastal Carolina
2016  Hailey Chiles             =  -0.72      112  |   -0.91 2376 |   +0.19 1436 |   -6.90 2105 |  Ga. Southern
2017  Ryiah Wilson              =  -0.72      199  |   -1.57 2802 |   +0.86  831 |   -8.00 2197 |  Winthrop
2018  Yaiza Paredes Diaz        =  -0.72      152  |   -1.10 2531 |   +0.38 1228 |   +3.58 1199 |  Southern Ill.
2019  Brooklin Dailey           =  -0.72      347  |   -0.68 2199 |   -0.04 1676 |   -3.26 1793 |  Drake
2020  Micaela Carter            =  -0.72      422  |   +0.49 1171 |   -1.21 2721 |   -8.50 2230 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Kam'Ren Rhodes            =  -0.72      144  |   +0.23 1361 |   -0.95 2542 |  -11.00 2400 |  Akron
2022  Mylea Monahan             =  -0.72      377  |   -1.00 2444 |   +0.27 1333 |   -3.69 1826 |  Drake
2023  Anika Hyland              =  -0.73      158  |   -1.11 2538 |   +0.38 1235 |   -8.01 2198 |  SFA
2024  Miya Giles-Jones          =  -0.73      215  |   -0.71 2220 |   -0.02 1654 |  -13.71 2551 |  Florida A&M
2025  Maeve McErlane            =  -0.74      111  |   -0.99 2439 |   +0.26 1355 |   +5.81 1010 |  Colorado
2026  Milagros Morell           =  -0.74      243  |   +0.07 1499 |   -0.80 2410 |  -10.89 2385 |  Oakland
2027  Amaya Lacy                =  -0.74      103  |   -0.80 2296 |   +0.06 1572 |   -5.37 1991 |  Wichita St.
2028  Aniya Hubbard             =  -0.74      364  |   -0.12 1687 |   -0.62 2241 |   -7.23 2130 |  Troy
2029  Keandra Koorits           =  -0.74      201  |   +0.06 1503 |   -0.81 2411 |   +0.58 1456 |  Pepperdine
2030  Layla Gold                =  -0.75      258  |   -0.78 2283 |   +0.03 1601 |  -12.78 2508 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Idaysia Mercer            =  -0.75      226  |   -0.49 2034 |   -0.25 1892 |   -6.28 2063 |  Longwood
2032  Jocelyn Tate              =  -0.75      222  |   -1.04 2482 |   +0.29 1313 |  -29.74 3113 |  Southern U.
2033  Mirembe Twehamye Montanan =  -0.75      303  |   +0.74  970 |   -1.49 2866 |  -14.36 2580 |  Utah St.
2034  Audrey Shindelar          =  -0.75      263  |   +0.52 1147 |   -1.27 2758 |   -5.17 1971 |  South Dakota St.
2035  Mya Zaccagnini            =  -0.75      203  |   +0.65 1048 |   -1.40 2818 |   -5.05 1961 |  Iona
2036  Mahaila Harrison          =  -0.75      360  |   -0.08 1644 |   -0.67 2287 |   -7.60 2164 |  Nevada
2037  Callie Levin              =  -0.75      348  |   +0.90  863 |   -1.65 2918 |  -10.80 2369 |  UNI
2038  Da'Brya Clark             =  -0.75      235  |   -0.73 2237 |   -0.02 1664 |   -2.47 1725 |  Charlotte
2039  Ava Thomas                =  -0.76      244  |   +0.11 1459 |   -0.86 2474 |   -7.28 2134 |  Quinnipiac
2040  Gabriella Morales         =  -0.76      120  |   -0.35 1909 |   -0.41 2035 |  -10.35 2348 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Denver Anderson           =  -0.77      271  |   -0.59 2121 |   -0.17 1814 |   -5.02 1956 |  Southern Utah
2042  Maxine Sutisna            =  -0.77      126  |   -0.07 1634 |   -0.70 2305 |   -4.72 1937 |  Cal St. Fullerton
2043  Faith Carson              =  -0.77      100  |   -0.73 2231 |   -0.04 1679 |   -6.53 2083 |  UT Arlington
2044  Leyla Minor               =  -0.77      253  |   -0.59 2118 |   -0.19 1833 |   -4.56 1916 |  UNC Greensboro
2045  Antil Snoddy              =  -0.78      198  |   +0.06 1506 |   -0.84 2444 |   +1.56 1366 |  Missouri St.
2046  Braylee Winfrey           =  -0.78      301  |   +0.05 1519 |   -0.83 2431 |   -6.13 2051 |  SFA
2047  Xai Whitfield             =  -0.78      325  |   -0.25 1808 |   -0.53 2154 |   -2.95 1767 |  Middle Tenn.
2048  Tiarna Chambers-Desmond   =  -0.78      159  |   -0.73 2236 |   -0.05 1688 |   -5.34 1989 |  UNC Greensboro
2049  Elizaveta Filchagina      =  -0.78      120  |   -0.33 1883 |   -0.45 2089 |   -9.33 2274 |  Washington St.
2050  Amiyah Reynolds           =  -0.78      226  |   -0.89 2366 |   +0.11 1517 |   -4.86 1945 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Mallory Heise             =  -0.78      105  |   -1.94 2983 |   +1.16  607 |   -4.65 1926 |  St. Bonaventure
2052  Sania Richardson          =  -0.78      348  |   -0.66 2185 |   -0.12 1762 |   +3.64 1192 |  Auburn
2053  Jordyn Dyer               =  -0.79      298  |   -0.39 1943 |   -0.40 2025 |   -4.47 1908 |  Pacific
2054  Cristina Sánchez Cerqueir =  -0.79      261  |   -1.93 2978 |   +1.14  620 |   -9.92 2306 |  San Jose St.
2055  Karma Wynn                =  -0.79      236  |   -0.42 1967 |   -0.36 1990 |  -12.40 2483 |  Northwestern St.
2056  Denika Lightbourne        =  -0.79      342  |   -0.02 1582 |   -0.77 2382 |   -5.29 1985 |  FGCU
2057  Chanel Ndi                =  -0.79      150  |   -0.45 1990 |   -0.34 1965 |  -11.52 2433 |  Col. of Charleston
2058  Madison Austin            =  -0.79      146  |   +0.19 1388 |   -0.98 2566 |   +2.46 1281 |  Illinois St.
2059  Maddie Fitzpatrick        =  -0.79      414  |   -0.68 2197 |   -0.11 1749 |   -8.93 2249 |  Maine
2060  Parris Parham             =  -0.79      365  |   -0.80 2302 |   +0.01 1618 |   -0.15 1514 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Amiyah Donaldson          =  -0.80      161  |   -1.78 2922 |   +0.99  719 |   -3.98 1857 |  Hampton
2062  Kendall Lacoste           =  -0.80      176  |   -1.16 2576 |   +0.36 1252 |   -9.44 2281 |  West Florida
2063  Mearah Whitehead          =  -0.80      343  |   +0.35 1271 |   -1.15 2684 |   -9.09 2263 |  Wofford
2064  Jenna Hopp                =  -0.80      197  |   -0.29 1852 |   -0.51 2137 |   -0.67 1566 |  South Dakota
2065  Jorynn Ross               =  -0.80      141  |   -0.42 1969 |   -0.38 2006 |   +2.66 1266 |  Houston
2066  Sa'lah Hemingway          =  -0.81      281  |   +0.03 1530 |   -0.84 2446 |   -5.30 1986 |  Howard
2067  Kenaya Klintman           =  -0.81      353  |   -0.51 2046 |   -0.30 1930 |  -12.82 2510 |  Georgia St.
2068  Drew Alexander            =  -0.81      113  |   -0.15 1717 |   -0.66 2278 |  -12.74 2505 |  N.C. A&T
2069  Niylia Wilkins            =  -0.82      216  |   -0.14 1708 |   -0.68 2296 |  -18.74 2787 |  Norfolk St.
2070  Ineivi Plata              =  -0.82      209  |   -0.28 1842 |   -0.54 2167 |  -17.69 2732 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Camille Nesmith           =  -0.82      162  |   -1.11 2543 |   +0.29 1314 |   +4.73 1105 |  SMU
2072  Kennedi Alexander         =  -0.83      293  |   +0.07 1496 |   -0.90 2509 |   -5.02 1958 |  Lamar University
2073  Dylan Philip              =  -0.83      149  |   -0.89 2363 |   +0.06 1575 |   -7.55 2155 |  Montana St.
2074  Shakirah Edwards          =  -0.83      302  |   -1.10 2529 |   +0.27 1337 |   -8.06 2207 |  Troy
2075  Lori Zlatoper             =  -0.83      102  |   -1.17 2582 |   +0.34 1273 |  -16.77 2692 |  A&M-Corpus Christi
2076  Alex Brown                =  -0.84      160  |   -1.07 2510 |   +0.23 1382 |   -2.11 1693 |  Stony Brook
2077  ReRe Jennings             =  -0.84      104  |   -0.06 1623 |   -0.78 2394 |   -7.43 2145 |  Ohio
2078  Sophia Pearl              =  -0.85      365  |   +0.17 1396 |   -1.02 2602 |   +5.58 1028 |  Furman
2079  Autumn McCall             =  -0.85      224  |   -0.85 2328 |   -0.00 1629 |   -5.16 1970 |  St. Thomas (MN)
2080  Ari Turla                 =  -0.85      104  |   +0.10 1464 |   -0.95 2548 |  -11.12 2409 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Eunicia Salgado           =  -0.85      358  |   -0.15 1719 |   -0.70 2311 |   +1.15 1402 |  Boston College
2082  Inés Sotelo Míguez        =  -0.85      465  |   -0.54 2077 |   -0.31 1935 |   -7.23 2129 |  Stanford
2083  Mariyah Brown             =  -0.86      120  |   -0.04 1605 |   -0.82 2423 |  -17.03 2708 |  Jacksonville
2084  Valencia Fontenelle-Posso =  -0.86      252  |   -0.63 2154 |   -0.23 1869 |  -13.56 2542 |  McNeese
2085  Christina Liggio          =  -0.86      168  |   -1.12 2551 |   +0.26 1354 |   -8.28 2217 |  Navy
2086  Somah Kamara              =  -0.87      385  |   -0.45 1992 |   -0.42 2048 |  -13.38 2538 |  Tennessee St.
2087  Aidan Langley             =  -0.87      244  |   -0.78 2286 |   -0.09 1730 |   -7.37 2140 |  Loyola Maryland
2088  Esther Kursite            =  -0.87      228  |   -0.92 2389 |   +0.05 1581 |  -14.53 2591 |  South Alabama
2089  Kourtney Grossman         =  -0.87      283  |   -0.80 2297 |   -0.07 1715 |   +4.62 1109 |  Eastern Wash.
2090  Mya Hamilton              =  -0.87      193  |   -0.30 1858 |   -0.58 2201 |   -7.58 2160 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Mame Kane                 =  -0.88      162  |   -1.10 2527 |   +0.22 1404 |  -28.24 3091 |  Texas Southern
2092  Monajah Ford              =  -0.88      433  |   -1.75 2909 |   +0.87  826 |   -6.91 2107 |  South Carolina St.
2093  Gabby Scott               =  -0.88      125  |   +0.41 1222 |   -1.30 2774 |   -4.45 1904 |  UMBC
2094  Finley van Bree           =  -0.88      168  |   -0.86 2339 |   -0.03 1665 |   +0.45 1466 |  Western Caro.
2095  Magda Freire              =  -0.89      227  |   +0.01 1550 |   -0.90 2512 |  -10.51 2352 |  Dartmouth
2096  Jarahle Daniels           =  -0.89      319  |   -1.65 2844 |   +0.77  913 |   -4.23 1882 |  Bethune-Cookman
2097  Anaya Karriem             =  -0.89      184  |   -0.76 2265 |   -0.12 1764 |   -9.55 2286 |  N.C. A&T
2098  Sa'Mahn Johnson           =  -0.89      295  |   -0.10 1660 |   -0.79 2399 |   -8.74 2243 |  NIU
2099  Cristina Osazuwa          =  -0.89      174  |   -0.65 2177 |   -0.24 1879 |   +4.96 1090 |  Kansas St.
2100  Abigail Holtman           =  -0.89      320  |   -0.84 2322 |   -0.06 1693 |   -0.81 1580 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Johlana Tatum             =  -0.90      167  |   -1.32 2673 |   +0.42 1195 |  -20.16 2850 |  Grambling
2102  Rania Curry               =  -0.90      161  |   -0.53 2063 |   -0.37 1999 |   -9.78 2296 |  N.C. A&T
2103  April Edwards             =  -0.90      222  |   -0.57 2104 |   -0.33 1949 |   -4.43 1901 |  Howard
2104  Daria Shishkina           =  -0.90      379  |   -0.75 2258 |   -0.15 1788 |   -4.18 1874 |  UAlbany
2105  Mia Gestosani             =  -0.91      361  |   -1.42 2731 |   +0.51 1108 |   +1.79 1340 |  NJIT
2106  Leah West                 =  -0.91      102  |   +0.58 1107 |   -1.49 2865 |  -16.89 2698 |  Belmont
2107  Nuria Ausaverri           =  -0.92      114  |   -0.32 1880 |   -0.59 2214 |   -0.27 1527 |  Boston College
2108  Emilie Beggs              =  -0.92       99  |   +0.43 1206 |   -1.35 2795 |   +0.41 1470 |  San Francisco
2109  Ava Markowski             =  -0.92      283  |   -0.05 1615 |   -0.86 2480 |  -11.80 2454 |  Omaha
2110  Grace O'Sullivan          =  -0.92      318  |   +0.38 1250 |   -1.29 2772 |   +1.63 1356 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Emma Bryant               =  -0.92      118  |   -2.05 3025 |   +1.13  630 |   -4.58 1919 |  Idaho St.
2112  Trinity Vance             =  -0.92      271  |   +0.43 1207 |   -1.35 2801 |   -6.19 2056 |  Old Dominion
2113  Nikola Zdenkova           =  -0.92      129  |   -0.18 1748 |   -0.74 2343 |  -16.96 2703 |  Saint Peter's
2114  Alexis Riggs              =  -0.92      140  |   -0.70 2210 |   -0.23 1862 |   -4.46 1906 |  VCU
2115  Gianna Nichols            =  -0.93      360  |   +0.10 1462 |   -1.03 2612 |  -14.68 2608 |  Le Moyne
2116  Zoe Richardson            =  -0.93      148  |   -1.66 2847 |   +0.73  937 |   -3.64 1822 |  USC Upstate
2117  Carla Ramirez             =  -0.93      374  |   -1.34 2684 |   +0.42 1202 |  -10.01 2315 |  New Haven
2118  Lilah Turnbull            =  -0.93      226  |   -1.90 2968 |   +0.97  732 |  -21.41 2888 |  Central Mich.
2119  KP Parr                   =  -0.93       99  |   -0.40 1952 |   -0.53 2160 |  -31.31 3129 |  Northwestern St.
2120  Trinity Jones             =  -0.94      147  |   -0.04 1610 |   -0.89 2500 |   -2.89 1763 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Gracyn Gilliard           =  -0.94      190  |   -0.85 2329 |   -0.09 1733 |  -13.20 2527 |  Stanford
2122  Samari Bankhead           =  -0.94      279  |   +1.66  471 |   -2.60 3163 |   -2.47 1723 |  Seton Hall
2123  Mackenzie Blackford       =  -0.94      316  |   -0.56 2093 |   -0.38 2009 |   -3.78 1837 |  Robert Morris
2124  Fantasia James            =  -0.94      217  |   -1.21 2616 |   +0.27 1331 |   -3.01 1773 |  FIU
2125  Peyton Hoblock            =  -0.95      203  |   -1.19 2594 |   +0.24 1375 |   -6.62 2087 |  Dartmouth
2126  Elizabeth Lavoie          =  -0.95      206  |   -0.58 2112 |   -0.37 1993 |   -0.81 1582 |  New Hampshire
2127  Olivia DiFranco           =  -0.95      100  |   -2.33 3098 |   +1.38  483 |   -5.80 2025 |  St. Bonaventure
2128  Mya Moore                 =  -0.95      165  |   -0.95 2414 |   +0.00 1627 |   -3.62 1820 |  Xavier
2129  Lilly Thomas              =  -0.95      299  |   +1.36  621 |   -2.31 3124 |   -8.83 2247 |  Quinnipiac
2130  Nora Arozena              =  -0.96      129  |   -0.96 2421 |   +0.00 1625 |   -3.90 1845 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Natalia Hall-Rosa         =  -0.97      111  |   +0.25 1343 |   -1.22 2726 |   -2.89 1762 |  Boston College
2132  Petra Bozan               =  -0.97      351  |   +0.04 1521 |   -1.01 2599 |  -14.52 2589 |  Penn St.
2133  Sira Diarra               =  -0.97      104  |   -1.01 2455 |   +0.04 1596 |   -6.02 2040 |  Robert Morris
2134  Jayleen Jones             =  -0.97      304  |   +0.09 1482 |   -1.05 2625 |  -19.27 2812 |  Coppin St.
2135  Danielle Bennett          =  -0.97      158  |   -0.53 2069 |   -0.43 2065 |   -4.17 1873 |  Nicholls
2136  Carol Silva               =  -0.97      323  |   +0.08 1488 |   -1.05 2622 |   -2.63 1739 |  Bowling Green
2137  Maria Serrano             =  -0.97      225  |   -1.37 2700 |   +0.41 1210 |  -22.38 2928 |  Evansville
2138  Taylor Smith              =  -0.97      324  |   -0.13 1705 |   -0.84 2442 |   -2.00 1684 |  Gonzaga
2139  Ella Corry                =  -0.98      319  |   +0.14 1435 |   -1.11 2661 |   -9.05 2257 |  Buffalo
2140  Emaya Lewis               =  -0.98      106  |   -0.01 1567 |   -0.97 2562 |  -19.59 2827 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Madison Bob               =  -0.98      255  |   -0.04 1600 |   -0.94 2538 |   +0.35 1472 |  George Mason
2142  Jaidyn Elam               =  -0.98      122  |   -0.97 2427 |   -0.01 1648 |   -4.56 1915 |  Arkansas St.
2143  Taylor Ross               =  -0.98      207  |   +0.28 1318 |   -1.27 2759 |   -7.51 2153 |  UTSA
2144  Peyton Bradley            =  -0.98      303  |   +0.50 1160 |   -1.49 2864 |   -0.78 1575 |  UAB
2145  LAKIARA ALEXANDER         =  -0.99      327  |   -0.03 1593 |   -0.96 2551 |  -13.68 2547 |  Tennessee St.
2146  Maleyni Tolliver          =  -0.99      214  |   -0.53 2066 |   -0.45 2091 |  -11.69 2445 |  San Jose St.
2147  Genevive Wedemeyer        =  -0.99      261  |   -0.62 2146 |   -0.37 1996 |   +2.81 1253 |  Bryant
2148  Victoria Rivera           =  -0.99      212  |   -1.41 2724 |   +0.42 1201 |  -10.95 2393 |  Pacific
2149  Brooklyn Vaughn           =  -0.99      365  |   +0.12 1448 |   -1.11 2663 |   -8.34 2222 |  Loyola Chicago
2150  Kennedy Lee               =  -0.99      214  |   -1.26 2641 |   +0.27 1344 |   -0.52 1548 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Justine Henry             =  -1.00      409  |   -0.09 1654 |   -0.90 2519 |   -6.47 2076 |  Marist
2152  Angelina Pelayo           =  -1.00      170  |   -0.66 2187 |   -0.33 1955 |  -11.24 2418 |  Wofford
2153  Jovana Spasovski          =  -1.00      179  |   -0.95 2410 |   -0.05 1692 |   -9.24 2268 |  Tarleton St.
2154  Hildur Gunnsteinsdóttir   =  -1.00      258  |   -0.42 1970 |   -0.58 2204 |   -6.90 2104 |  Boston U.
2155  Mya Jones                 =  -1.01      231  |   +0.05 1517 |   -1.06 2627 |   -1.60 1649 |  West Ga.
2156  Christa Ramos             =  -1.01      101  |   -0.75 2254 |   -0.26 1895 |  -17.76 2736 |  Central Conn. St.
2157  Talasia Thomas            =  -1.01      186  |   -0.90 2371 |   -0.11 1750 |  -10.45 2351 |  Kansas City
2158  Gentry Baldwin            =  -1.01      417  |   -0.00 1565 |   -1.01 2596 |  -12.67 2500 |  Oral Roberts
2159  Ali'a Matavao             =  -1.02      128  |   -1.84 2942 |   +0.82  859 |   -3.67 1825 |  LMU (CA)
2160  Asianae Nicholson         =  -1.02      207  |   -1.10 2526 |   +0.08 1552 |  -23.54 2960 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Dagny Slomack             =  -1.02      192  |   -0.31 1868 |   -0.71 2318 |   +2.64 1268 |  UMBC
2162  Dylan Swindle             =  -1.02      325  |   +0.30 1309 |   -1.32 2782 |   -4.42 1900 |  Cal St. Fullerton
2163  Taryn Bond                =  -1.02      172  |   -1.15 2570 |   +0.13 1489 |  -11.15 2411 |  Hawaii
2164  Maria Anais Rodriguez     =  -1.02      274  |   -1.23 2628 |   +0.21 1415 |   -2.88 1761 |  Xavier
2165  Karissa Antoine           =  -1.02      273  |   -0.49 2033 |   -0.53 2158 |   +0.44 1469 |  Siena
2166  T'yana Todd               =  -1.03      298  |   +0.28 1322 |   -1.31 2778 |   +0.72 1442 |  Grand Canyon
2167  Cam Ward                  =  -1.03      279  |   +0.53 1137 |   -1.56 2885 |   -7.58 2159 |  Jacksonville St.
2168  Makenzie Luehring         =  -1.03      336  |   -0.17 1734 |   -0.86 2472 |  -12.13 2471 |  Oakland
2169  Reese Downey              =  -1.03      419  |   -2.07 3034 |   +1.04  686 |   -9.17 2266 |  FDU
2170  Jakyra Jackson            =  -1.04      308  |   -0.01 1573 |   -1.02 2608 |  -14.12 2572 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Ema Karim                 =  -1.04      269  |   -0.18 1742 |   -0.86 2478 |   -0.15 1516 |  Hofstra
2172  Kennedy Herrig            =  -1.04      137  |   -0.09 1651 |   -0.95 2547 |  -12.88 2513 |  Western Ill.
2173  Makayla Roberson          =  -1.04      310  |   +0.06 1512 |   -1.10 2654 |   -9.29 2272 |  Samford
2174  Nevaeh Wingate            =  -1.04      211  |   -2.31 3097 |   +1.27  534 |  -12.05 2465 |  NIU
2175  Kaylani Polk              =  -1.04      195  |   -0.25 1809 |   -0.79 2403 |  -15.97 2657 |  UC Riverside
2176  Jade Crook                =  -1.05      239  |   -0.32 1874 |   -0.73 2330 |   +6.65  942 |  Colorado
2177  Tatiana Collazo           =  -1.05      186  |   -1.68 2859 |   +0.63 1019 |   -4.78 1939 |  UTEP
2178  Kayla Washington          =  -1.05      142  |   +0.44 1199 |   -1.49 2867 |  -12.32 2477 |  Longwood
2179  Tess Wiczek               =  -1.05      277  |   +0.68 1017 |   -1.73 2952 |  -11.45 2429 |  Lipscomb
2180  Eve Blagrove              =  -1.05      237  |   -0.30 1860 |   -0.75 2363 |  -10.87 2380 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Khloe Lemon               =  -1.05      280  |   -0.65 2171 |   -0.40 2033 |   +2.66 1265 |  High Point
2182  Ta'Niyah Davis            =  -1.05      152  |   +0.06 1504 |   -1.12 2666 |   -7.17 2126 |  Arkansas St.
2183  Jazlyn Powell             =  -1.06      147  |   -0.69 2203 |   -0.37 1995 |  -12.11 2468 |  Lindenwood
2184  Rylee Bess                =  -1.07      351  |   -1.69 2872 |   +0.63 1022 |   +2.93 1239 |  High Point
2185  Kateri Poole              =  -1.07      217  |   -0.73 2232 |   -0.34 1966 |   +7.17  893 |  Arkansas
2186  Tegan Young               =  -1.07      180  |   -0.85 2331 |   -0.22 1859 |   -7.78 2182 |  UC Davis
2187  Aaryn Battle              =  -1.07      279  |   -1.71 2884 |   +0.64 1009 |   -6.41 2074 |  Hampton
2188  Zoey Rixter               =  -1.07      231  |   -1.32 2670 |   +0.24 1369 |   -6.08 2049 |  Hampton
2189  Akilah Shelton            =  -1.07      301  |   -1.61 2813 |   +0.54 1094 |   -6.30 2064 |  Bethune-Cookman
2190  Joi Williams              =  -1.08      381  |   -0.17 1736 |   -0.91 2520 |   -6.48 2077 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Ella Kreuzer              =  -1.08      254  |   -0.18 1749 |   -0.89 2502 |   -5.95 2032 |  Bucknell
2192  Karis Thomas              =  -1.08      296  |   -0.36 1924 |   -0.71 2322 |   -2.66 1745 |  Purdue Fort Wayne
2193  Lisa Thompson             =  -1.08      212  |   -0.29 1851 |   -0.79 2401 |  -16.51 2678 |  Utah St.
2194  Sanyiah Littlejohn        =  -1.08      141  |   -0.25 1805 |   -0.83 2439 |  -11.31 2422 |  Delaware
2195  Ava Renninger             =  -1.08      125  |   +0.68 1020 |   -1.76 2960 |   -5.71 2014 |  Towson
2196  Anna McCarn               =  -1.08      193  |   -1.46 2751 |   +0.38 1231 |  -12.37 2480 |  Lindenwood
2197  Olivia Flynn              =  -1.09      253  |   +0.02 1546 |   -1.11 2660 |   -6.92 2109 |  IU Indy
2198  Olivia McGhee             =  -1.09      200  |   -0.82 2307 |   -0.27 1912 |   +3.84 1170 |  Virginia
2199  Erica King                =  -1.09      285  |   -0.65 2176 |   -0.44 2068 |   -6.00 2038 |  Youngstown St.
2200  Nika Lokica               =  -1.09      399  |   +0.60 1087 |   -1.69 2935 |   -2.30 1709 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Shyla Montgomery          =  -1.09      433  |   -1.13 2556 |   +0.04 1600 |   -4.16 1872 |  UAlbany
2202  Kailey Starks             =  -1.09      297  |   -0.16 1727 |   -0.94 2535 |   -3.97 1855 |  Western Mich.
2203  Helena Keane              =  -1.09      142  |   -1.09 2520 |   -0.01 1640 |   -0.20 1524 |  Yale
2204  Cire Worley               =  -1.10      418  |   -0.75 2251 |   -0.35 1973 |  -18.13 2752 |  Norfolk St.
2205  Ophir Weintraub           =  -1.10      198  |   -1.90 2969 |   +0.80  873 |  -15.82 2649 |  FDU
2206  Aminata Sowe              =  -1.10      346  |   -0.60 2131 |   -0.50 2124 |   -4.45 1905 |  Louisiana
2207  Jesstynie Scott           =  -1.11      308  |   -0.87 2345 |   -0.24 1880 |   -7.35 2138 |  Longwood
2208  Justus Fitzgerald         =  -1.11      125  |   -1.11 2545 |   +0.01 1620 |   -9.28 2271 |  Hampton
2209  Brooklyn Fely             =  -1.11      336  |   -0.11 1671 |   -1.00 2581 |   -5.72 2016 |  Southern Utah
2210  Molly Mescall             =  -1.11      181  |   -2.01 3012 |   +0.90  799 |   -7.69 2175 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Aniya Palmer              =  -1.11      165  |   -1.78 2921 |   +0.67  987 |  -16.42 2675 |  Alabama A&M
2212  Erica Hall                =  -1.11      296  |   +0.54 1133 |   -1.65 2915 |   -9.97 2311 |  Mercyhurst
2213  Alena Fusetti             =  -1.11      240  |   -0.56 2092 |   -0.56 2183 |   -8.31 2219 |  Mercyhurst
2214  Savanna Jones             =  -1.12      193  |   -0.64 2164 |   -0.47 2108 |   +0.90 1425 |  Seton Hall
2215  Ashari Cassell            =  -1.12      224  |   -0.66 2183 |   -0.46 2096 |   -6.81 2100 |  Cal St. Fullerton
2216  Shanaii Gamble            =  -1.12      320  |   -0.84 2321 |   -0.28 1915 |  -20.47 2859 |  Coppin St.
2217  Lexi Carnegie             =  -1.12      195  |   -0.22 1779 |   -0.90 2515 |   +2.02 1321 |  Monmouth
2218  Taliah Martin             =  -1.12      132  |   -0.38 1937 |   -0.74 2347 |  -13.20 2528 |  Troy
2219  Jasmine Mckay             =  -1.13      280  |   -0.79 2289 |   -0.34 1957 |  -12.98 2515 |  New Haven
2220  Kiarra McElrath           =  -1.13      315  |   -1.73 2897 |   +0.61 1035 |   -5.21 1976 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Arionna Patterson         =  -1.13      212  |   -0.18 1743 |   -0.95 2543 |   -9.15 2265 |  Louisiana
2222  Maddie Heiss              =  -1.13      349  |   -0.17 1738 |   -0.96 2549 |  -10.17 2332 |  Wofford
2223  Addison Godby             =  -1.13      261  |   -1.96 2989 |   +0.83  852 |  -15.63 2645 |  Stetson
2224  Mya Skoff                 =  -1.13      402  |   +0.12 1447 |   -1.25 2753 |   -9.57 2288 |  Omaha
2225  Elise McClain             =  -1.13      107  |   -1.18 2591 |   +0.05 1578 |  -23.60 2963 |  Norfolk St.
2226  Gloria Tony               =  -1.13      251  |   -0.80 2295 |   -0.34 1963 |   -5.85 2028 |  UNC Greensboro
2227  Faith Acker               =  -1.14      174  |   -0.24 1800 |   -0.89 2505 |   -8.58 2234 |  SFA
2228  Rebecca Moors             =  -1.14      274  |   -0.21 1771 |   -0.93 2533 |   -8.62 2236 |  Hawaii
2229  Kendall Scott             =  -1.14      148  |   -0.29 1856 |   -0.84 2451 |  -15.49 2640 |  Delaware
2230  Jana Falsdottir           =  -1.14      310  |   -0.72 2230 |   -0.41 2042 |   -5.19 1974 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Lucy Aherne               =  -1.14      162  |   -0.47 2014 |   -0.67 2281 |  -15.20 2625 |  Saint Mary's (CA)
2232  Jayda Queeley             =  -1.14      109  |   -0.71 2218 |   -0.43 2064 |   -2.46 1721 |  San Francisco
2233  Giselle Eke               =  -1.14      135  |   -0.44 1981 |   -0.70 2312 |  -13.14 2523 |  West Florida
2234  Jordan Meulemans          =  -1.15      350  |   -0.12 1696 |   -1.02 2607 |   -4.22 1879 |  Marquette
2235  Makiah Asidanya           =  -1.15      133  |   -1.14 2565 |   -0.01 1638 |   -4.06 1861 |  UC Irvine
2236  Skyler Walker             =  -1.15      210  |   -1.00 2452 |   -0.15 1781 |  -19.72 2835 |  Stonehill
2237  Madison Hall              =  -1.15      104  |   +0.03 1540 |   -1.18 2702 |   -7.66 2173 |  Vermont
2238  Savannah McGowan          =  -1.15      151  |   -0.43 1978 |   -0.72 2328 |   -9.22 2267 |  St. Thomas (MN)
2239  Kirstine Munk             =  -1.16      229  |   -1.23 2626 |   +0.07 1567 |  -18.48 2763 |  Portland St.
2240  Nadia Bernard             =  -1.16      174  |   -0.77 2272 |   -0.39 2017 |   -8.50 2229 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Deena Holmes              =  -1.16      110  |   -0.43 1977 |   -0.73 2335 |  -24.85 3008 |  Southeastern La.
2242  Kaylen Reed               =  -1.16      358  |   -0.02 1584 |   -1.14 2676 |   -8.52 2232 |  Western Ill.
2243  Kira-May Filemu           =  -1.16      251  |   -0.63 2151 |   -0.53 2161 |   -7.21 2128 |  CSUN
2244  Sydney-James Desroches    =  -1.16      282  |   -1.25 2637 |   +0.09 1542 |   -0.55 1555 |  ETSU
2245  Audia Young               =  -1.16      114  |   +0.01 1548 |   -1.18 2701 |   -8.96 2252 |  Charlotte
2246  Meja Jägerskog            =  -1.16      143  |   +0.46 1184 |   -1.62 2910 |   -1.18 1616 |  Vermont
2247  Chrishawn Coleman         =  -1.17      355  |   -0.49 2032 |   -0.68 2293 |   -9.95 2308 |  Kansas City
2248  Ugne Sirtautaite          =  -1.17      253  |   -0.83 2319 |   -0.34 1962 |   -2.69 1747 |  Fordham
2249  Ni'Rah Clark              =  -1.17      168  |   -0.74 2246 |   -0.43 2059 |  -11.09 2406 |  Eastern Mich.
2250  Faith Walker              =  -1.17      200  |   -0.19 1751 |   -0.99 2575 |   -9.01 2255 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Hannah Griffin            =  -1.17      377  |   -0.42 1964 |   -0.75 2367 |   -6.78 2096 |  Holy Cross
2252  Bria Watkins              =  -1.18      323  |   -0.68 2192 |   -0.50 2126 |   +1.24 1392 |  Drexel
2253  Lara Langermann           =  -1.18      451  |   -0.61 2139 |   -0.57 2190 |   -4.30 1889 |  UAlbany
2254  Amber Scalia              =  -1.18      238  |   -0.70 2215 |   -0.48 2112 |   +2.17 1308 |  Miami (OH)
2255  Tatum Brown               =  -1.18      223  |   +0.02 1543 |   -1.21 2718 |   -9.15 2264 |  Jacksonville
2256  Kaila Francis             =  -1.19      139  |   -1.54 2789 |   +0.35 1257 |  -11.91 2458 |  Colgate
2257  Maya Robinson             =  -1.19      112  |   -0.92 2388 |   -0.27 1908 |  -13.00 2517 |  Winthrop
2258  Amina Traore              =  -1.19      336  |   -0.54 2080 |   -0.65 2261 |   -1.14 1613 |  Marquette
2259  Keshia Vitalicio          =  -1.19      113  |   -0.48 2023 |   -0.71 2315 |   -7.20 2127 |  Lehigh
2260  Rose Azmoudeh             =  -1.19      298  |   -0.20 1766 |   -0.99 2574 |   -7.51 2152 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Nevaeh Lucious            =  -1.19      233  |   -1.24 2631 |   +0.05 1589 |   -0.74 1570 |  Missouri St.
2262  JoJo Nworie               =  -1.20      232  |   -0.80 2300 |   -0.39 2021 |  -10.29 2340 |  Pacific
2263  Karsen Marshall           =  -1.20      220  |   -1.37 2699 |   +0.17 1451 |   -3.87 1844 |  Indiana St.
2264  Clara Koulibaly           =  -1.20      146  |   -0.69 2207 |   -0.51 2131 |   -5.77 2022 |  Wichita St.
2265  Samaria Taylor            =  -1.20      116  |   -1.06 2499 |   -0.14 1773 |  -28.97 3103 |  Morehead St.
2266  Kaylyn Lelie              =  -1.20      156  |   -1.15 2569 |   -0.05 1681 |  -23.62 2965 |  Bellarmine
2267  Lauren Gerken             =  -1.20      404  |   -0.03 1597 |   -1.17 2690 |   -1.93 1675 |  Bowling Green
2268  Chloe Parker              =  -1.20      173  |   -0.79 2292 |   -0.41 2038 |   -4.21 1878 |  Air Force
2269  Vanessa Sepulveda         =  -1.20      210  |   -0.74 2244 |   -0.46 2104 |  -10.10 2326 |  Old Dominion
2270  Enjulina Gonzalez         =  -1.20      355  |   +0.35 1272 |   -1.55 2884 |  -15.54 2641 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Na-kyah Williams          =  -1.21      254  |   -1.43 2738 |   +0.22 1397 |  -14.20 2575 |  Central Conn. St.
2272  Asia Patin                =  -1.21      147  |   -1.85 2949 |   +0.64 1011 |   -7.13 2122 |  Coastal Carolina
2273  Kristian Hieskill         =  -1.21      142  |   -0.52 2056 |   -0.69 2303 |  -13.06 2520 |  Tarleton St.
2274  Breah Franks              =  -1.21      130  |   -0.88 2359 |   -0.33 1948 |  -11.26 2419 |  Queens (NC)
2275  Norah Moo                 =  -1.21      289  |   -0.49 2030 |   -0.72 2327 |   -6.32 2067 |  UNLV
2276  Camiah Muldrow            =  -1.21      128  |   +0.46 1185 |   -1.67 2929 |  -10.95 2391 |  App State
2277  Alyssa Bartlett           =  -1.22      182  |   -1.46 2745 |   +0.24 1374 |   -3.83 1840 |  South Dakota
2278  Dahni Suggs               =  -1.22      153  |   -1.59 2810 |   +0.37 1244 |  -20.34 2854 |  Norfolk St.
2279  Hannah Moss               =  -1.22      201  |   -0.20 1759 |   -1.02 2609 |   +1.01 1416 |  Western Caro.
2280  Maddie Vejsicky           =  -1.23      288  |   -0.08 1636 |   -1.15 2688 |  -12.40 2482 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Paris Santacaterina       =  -1.23      173  |   -1.79 2926 |   +0.56 1075 |   -9.09 2262 |  Central Ark.
2282  Aikaterini Sotiria Yfanto =  -1.23      108  |   -1.05 2493 |   -0.18 1818 |  -24.75 3003 |  Georgia St.
2283  Zahra King                =  -1.24      344  |   -1.36 2688 |   +0.12 1504 |   +2.39 1289 |  SMU
2284  Keira Hudson              =  -1.24      236  |   -1.52 2783 |   +0.29 1322 |   -2.10 1691 |  USC Upstate
2285  Emory Klatt               =  -1.24      282  |   +0.32 1291 |   -1.56 2888 |  -16.71 2689 |  Kent St.
2286  Monica Williams           =  -1.25      231  |   -1.90 2967 |   +0.65 1002 |   -5.96 2034 |  Ohio
2287  Micah O'Dell              =  -1.25      370  |   -1.40 2722 |   +0.16 1467 |   -2.51 1728 |  Mercer
2288  Kodee Williams-Sefo       =  -1.25      162  |   -1.17 2579 |   -0.08 1722 |   -2.02 1687 |  Xavier
2289  Alanah Pooler             =  -1.25      249  |   -1.12 2553 |   -0.12 1763 |  -13.23 2532 |  Alabama St.
2290  Elle Blatchford           =  -1.25      251  |   -0.06 1621 |   -1.19 2712 |   -8.36 2225 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Sravya Janapati           =  -1.25      154  |   -0.37 1926 |   -0.89 2497 |   -7.34 2137 |  Brown
2292  Nevaeh Williams           =  -1.25      190  |   -1.43 2740 |   +0.18 1449 |  -20.89 2872 |  Central Mich.
2293  Yonta Vaughn              =  -1.26      310  |   -0.37 1929 |   -0.89 2499 |  -27.96 3084 |  Morgan St.
2294  Madison Davis             =  -1.27      307  |   -0.12 1681 |   -1.15 2687 |   -7.75 2180 |  Western Ill.
2295  Janna Vogelaar            =  -1.27      332  |   -0.42 1968 |   -0.84 2447 |   -9.08 2261 |  Col. of Charleston
2296  Kayla Lee                 =  -1.27      146  |   -0.49 2027 |   -0.78 2388 |  -10.67 2363 |  Bethune-Cookman
2297  Meghan Murray             =  -1.27      259  |   +0.94  831 |   -2.21 3097 |   -2.77 1751 |  Robert Morris
2298  Jamiria Jones             =  -1.27      341  |   -1.16 2573 |   -0.11 1748 |   -4.79 1940 |  Ga. Southern
2299  Kelian Cedano             =  -1.27      253  |   -0.37 1931 |   -0.90 2510 |   -3.18 1787 |  Hofstra
2300  Sydne Tolbert             =  -1.27      383  |   -0.09 1649 |   -1.19 2708 |   -1.63 1651 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Nykira Arrington          =  -1.27      160  |   -1.12 2546 |   -0.16 1795 |  -10.81 2371 |  Queens (NC)
2302  Rylie Whitehair           =  -1.27      151  |   +0.03 1538 |   -1.30 2777 |  -18.26 2756 |  UTRGV
2303  Elauni Bennett            =  -1.28      326  |   -0.27 1826 |   -1.01 2597 |  -10.53 2355 |  Kansas City
2304  Tabi Clark                =  -1.28      167  |   -1.64 2836 |   +0.37 1247 |   -5.22 1977 |  Utah Valley
2305  Alena Cofield             =  -1.28      160  |   -0.20 1764 |   -1.07 2636 |   -4.61 1922 |  Rider
2306  Zaniyah Williams          =  -1.28      128  |   -0.47 2009 |   -0.81 2412 |   -2.30 1710 |  Auburn
2307  Elizabeth Johnson         =  -1.28      204  |   -1.53 2786 |   +0.25 1361 |  -14.60 2601 |  CSU Bakersfield
2308  Diana Szakolczi           =  -1.28      262  |   -0.53 2064 |   -0.75 2365 |  -19.79 2838 |  Southeastern La.
2309  Molly O'Riordan           =  -1.28      317  |   -0.87 2350 |   -0.41 2041 |   +1.08 1411 |  Dayton
2310  Reagan Sipla              =  -1.28      341  |   -0.65 2173 |   -0.63 2249 |   -7.75 2178 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Anna Hamilton             =  -1.28      317  |   -0.68 2201 |   -0.60 2219 |  -20.90 2873 |  Northern Ky.
2312  Erica Finney              =  -1.28      224  |   +1.06  766 |   -2.34 3129 |   -1.94 1677 |  LMU (CA)
2313  Zamyra Goode              =  -1.28      130  |   -0.44 1980 |   -0.85 2452 |   -6.59 2086 |  North Ala.
2314  Grace Nelson              =  -1.29      206  |   -0.94 2407 |   -0.35 1974 |   +2.04 1319 |  Illinois St.
2315  Ar'Jayla Elder            =  -1.29      127  |   -1.28 2651 |   -0.01 1650 |  -12.67 2501 |  Old Dominion
2316  Torri James               =  -1.29      266  |   +0.12 1445 |   -1.42 2827 |   -4.66 1929 |  Western Ky.
2317  Jasmine Jordan            =  -1.30      129  |   -0.46 2000 |   -0.83 2437 |   -8.04 2205 |  Arkansas St.
2318  Alex Covill               =  -1.30      267  |   -0.50 2041 |   -0.79 2406 |   -7.67 2174 |  Washington St.
2319  Tuana Coskun              =  -1.30      331  |   -1.03 2474 |   -0.27 1911 |   -2.46 1722 |  East Carolina
2320  Asa Wolfram               =  -1.30      177  |   -0.76 2261 |   -0.54 2171 |   -4.08 1863 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Presly Samz               =  -1.30      188  |   -1.33 2679 |   +0.03 1603 |  -14.46 2585 |  Lipscomb
2322  Amani Williams            =  -1.30      128  |   -1.18 2587 |   -0.12 1759 |  -16.19 2669 |  ULM
2323  Ify Nwaobi                =  -1.30      271  |   -1.12 2552 |   -0.18 1821 |   -8.04 2204 |  Liberty
2324  Sophie Elzina René        =  -1.31      104  |   -0.54 2078 |   -0.77 2378 |  -13.89 2559 |  Binghamton
2325  Audrey Shields            =  -1.31      153  |   -0.53 2072 |   -0.77 2383 |  -10.02 2316 |  Providence
2326  Kitali Youmans            =  -1.31      154  |   -1.05 2491 |   -0.26 1900 |  -18.20 2754 |  Chicago St.
2327  Maraja Pass               =  -1.32      190  |   -0.14 1709 |   -1.17 2696 |  -11.70 2447 |  N.C. A&T
2328  Chania Price              =  -1.32      289  |   -0.86 2340 |   -0.46 2100 |   -0.93 1594 |  North Texas
2329  Rylie Beers               =  -1.32      141  |   -1.28 2655 |   -0.04 1675 |  -15.27 2630 |  Belmont
2330  Mariah Knight             =  -1.32      212  |   -0.54 2084 |   -0.78 2387 |  -17.67 2731 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Desi Taylor               =  -1.32      224  |   -0.89 2367 |   -0.43 2066 |  -19.69 2833 |  UMES
2332  Michaela Hodge            =  -1.33      106  |   -0.57 2102 |   -0.76 2373 |   -7.60 2163 |  Hofstra
2333  Kamrah Banks              =  -1.33      133  |   -1.51 2780 |   +0.19 1443 |  -21.15 2880 |  Penn St.
2334  Autumn Simon              =  -1.33      133  |   -1.71 2887 |   +0.38 1229 |  -25.37 3017 |  Delaware St.
2335  Norah Clark               =  -1.33      331  |   -0.90 2374 |   -0.43 2063 |  -15.14 2623 |  Wyoming
2336  Fabiana Poindujour        =  -1.33      300  |   -0.92 2381 |   -0.42 2050 |  -10.13 2329 |  LIU
2337  Madison Ruff              =  -1.35      314  |   -1.40 2716 |   +0.05 1582 |   -7.83 2188 |  Winthrop
2338  Savannah Robinson-Holmes  =  -1.35      184  |   -1.64 2839 |   +0.30 1306 |   -6.04 2044 |  UNC Greensboro
2339  Amany Lopez               =  -1.35      167  |   -2.10 3040 |   +0.75  927 |  -15.22 2627 |  UNC Asheville
2340  Tyja Beans                =  -1.36      168  |   -0.08 1645 |   -1.27 2761 |  -13.88 2558 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Kailah Correa             =  -1.36      143  |   -1.49 2765 |   +0.13 1491 |   -1.64 1653 |  Monmouth
2342  Mani Piljevic             =  -1.36      293  |   -0.02 1585 |   -1.34 2792 |   -4.64 1924 |  Fla. Atlantic
2343  Monica Marsh              =  -1.37      104  |   -0.48 2025 |   -0.88 2493 |  -12.65 2497 |  Arkansas St.
2344  Angela Mirkovic           =  -1.37      103  |   -0.02 1586 |   -1.35 2794 |  -21.83 2904 |  UT Martin
2345  Alejandra Rioja           =  -1.37      202  |   +0.40 1233 |   -1.77 2962 |  -19.65 2830 |  Niagara
2346  Josefine Enander          =  -1.37      258  |   -0.93 2397 |   -0.44 2075 |   -6.92 2108 |  McNeese
2347  Klea Kaci                 =  -1.37      167  |   -0.95 2417 |   -0.42 2052 |   -4.61 1921 |  Wichita St.
2348  Madison Watts             =  -1.38      293  |   -0.60 2129 |   -0.77 2385 |  -17.73 2734 |  Northern Ariz.
2349  Tiauna King               =  -1.38      264  |   -0.53 2062 |   -0.85 2455 |   -7.90 2193 |  Troy
2350  Kennedy Moore             =  -1.38      156  |   -0.42 1961 |   -0.96 2554 |  -14.66 2605 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Mylee Guinn               =  -1.38      145  |   -1.50 2773 |   +0.12 1501 |   +7.00  915 |  Rice
2352  Jasmine Perry             =  -1.38      272  |   +0.24 1351 |   -1.62 2909 |  -10.87 2381 |  Loyola Chicago
2353  Tasha Chudy               =  -1.38      184  |   +0.45 1196 |   -1.83 2988 |  -16.77 2694 |  Lafayette
2354  Zia-Daye Anderson         =  -1.38      365  |   +0.41 1224 |   -1.79 2974 |   +0.12 1497 |  Boise St.
2355  Mayla Ham                 =  -1.39      112  |   -0.53 2068 |   -0.85 2461 |   -7.79 2184 |  Bethune-Cookman
2356  Violet McNece             =  -1.39      338  |   -1.13 2559 |   -0.26 1896 |  -10.06 2322 |  Lindenwood
2357  Siena Guttadauro          =  -1.39      215  |   +0.65 1050 |   -2.04 3047 |   -6.50 2079 |  Weber St.
2358  Saoirse Smart             =  -1.39      138  |   -0.71 2223 |   -0.68 2298 |  -19.10 2801 |  Presbyterian
2359  Tracey Bershers           =  -1.39      254  |   +0.09 1481 |   -1.48 2862 |  -14.01 2564 |  Kennesaw St.
2360  Katie Duncan              =  -1.40      227  |   +0.16 1401 |   -1.56 2886 |   -9.44 2280 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Laura Martinez            =  -1.40      272  |   +0.24 1349 |   -1.64 2914 |  -12.66 2498 |  McNeese
2362  Milly Sharp               =  -1.40      169  |   -0.75 2250 |   -0.65 2264 |   -0.95 1595 |  Boise St.
2363  Megan Rullo               =  -1.40      126  |   -0.78 2281 |   -0.62 2242 |   -2.65 1741 |  Drexel
2364  Lexi Castator             =  -1.40      267  |   -0.45 1989 |   -0.95 2545 |   -1.28 1625 |  USC Upstate
2365  Angela Le Faou            =  -1.40      250  |   -0.66 2181 |   -0.75 2356 |  -11.82 2455 |  Loyola Chicago
2366  Clarke Jackson            =  -1.41      275  |   -0.74 2243 |   -0.67 2283 |   -7.05 2114 |  Cornell
2367  Megan Campbell            =  -1.41      194  |   +1.33  638 |   -2.74 3179 |  -16.94 2702 |  Wright St.
2368  Zyriah Price              =  -1.41      158  |   -0.56 2094 |   -0.85 2457 |  -10.82 2373 |  Hawaii
2369  Maia Rhay                 =  -1.41      148  |   -0.77 2275 |   -0.64 2255 |  -11.37 2425 |  Utah Tech
2370  Constanza Aravena         =  -1.41      203  |   -1.28 2649 |   -0.14 1772 |  -12.55 2492 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Kendall Eddy              =  -1.42      370  |   -0.67 2189 |   -0.74 2348 |   -6.93 2110 |  Holy Cross
2372  Keke Butler               =  -1.42      237  |   -1.06 2496 |   -0.36 1984 |   -7.09 2118 |  Fla. Atlantic
2373  Lauren Wright             =  -1.42      196  |   -1.03 2478 |   -0.38 2010 |  -10.98 2398 |  American
2374  Meg Lucas                 =  -1.42      371  |   -0.54 2079 |   -0.88 2491 |  -10.05 2321 |  Buffalo
2375  Ellie Taylor              =  -1.42      190  |   -0.30 1863 |   -1.12 2669 |  -14.53 2590 |  Utah Tech
2376  Riley Stack               =  -1.43      355  |   +1.08  756 |   -2.51 3150 |   -8.11 2209 |  Old Dominion
2377  Noelia Mourino            =  -1.43      167  |   -1.19 2595 |   -0.24 1881 |   -1.98 1682 |  San Francisco
2378  Alanna Tatum              =  -1.43      147  |   -1.27 2644 |   -0.16 1798 |   -6.04 2045 |  ETSU
2379  Giselle Grant             =  -1.43      168  |   -1.96 2988 |   +0.53 1099 |   -5.77 2023 |  Iona
2380  Kimora Smith              =  -1.43      129  |   -1.11 2537 |   -0.32 1942 |  -15.90 2654 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Cici Hernandez            =  -1.43      336  |   -0.09 1655 |   -1.34 2791 |   -7.69 2176 |  Mercyhurst
2382  Hana Abdel Aal            =  -1.43      226  |   -0.60 2132 |   -0.83 2433 |  -22.61 2937 |  Bellarmine
2383  Carys Roy                 =  -1.43      209  |   -0.85 2332 |   -0.58 2207 |  -16.66 2687 |  Saint Peter's
2384  Kaiya Rain Tucker         =  -1.44      391  |   -0.93 2395 |   -0.51 2132 |   +0.25 1486 |  Siena
2385  Camryn O'Neil             =  -1.44      249  |   -1.08 2514 |   -0.36 1985 |  -18.71 2781 |  Jackson St.
2386  Jessica Borders           =  -1.44      102  |   -0.65 2170 |   -0.80 2408 |  -21.21 2881 |  UTRGV
2387  Jordanna Schrecker        =  -1.45      269  |   -1.89 2963 |   +0.44 1166 |   -9.26 2269 |  Sacred Heart
2388  Shelcie LeBlanc           =  -1.45      208  |   -0.77 2273 |   -0.68 2297 |   -4.50 1911 |  Nicholls
2389  Mya Alston                =  -1.45      212  |   -0.45 1988 |   -1.01 2593 |   -9.27 2270 |  Quinnipiac
2390  Lana Korićanac            =  -1.45      165  |   -1.11 2536 |   -0.35 1972 |  -16.58 2682 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Lexi Primus               =  -1.45      305  |   -0.39 1944 |   -1.06 2631 |  -13.35 2535 |  Lipscomb
2392  Carly Sweazie             =  -1.46      136  |   -0.58 2109 |   -0.88 2490 |   -6.31 2066 |  NJIT
2393  Jalyn Brown               =  -1.46      273  |   -0.11 1668 |   -1.35 2797 |   -4.11 1866 |  UT Arlington
2394  Liz Murphy                =  -1.46      140  |   -0.46 1998 |   -1.00 2583 |   -7.87 2190 |  UT Arlington
2395  Kali Fortson              =  -1.46      115  |   -2.76 3172 |   +1.30  524 |  -12.54 2491 |  Bradley
2396  Kiyah Lewis               =  -1.46      168  |   -0.16 1726 |   -1.31 2780 |   -7.47 2148 |  Ga. Southern
2397  Ally Pape                 =  -1.47      166  |   -1.42 2733 |   -0.04 1680 |  -10.83 2376 |  Cornell
2398  Voldie Basana             =  -1.47      156  |   -1.46 2747 |   -0.01 1644 |  -12.22 2474 |  Providence
2399  Paula Pique               =  -1.47      431  |   -0.87 2351 |   -0.60 2217 |   -2.38 1714 |  Cleveland St.
2400  Isis Johnson-Musah        =  -1.47      220  |   -1.14 2562 |   -0.34 1956 |   -5.53 2002 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Anna Bassett              =  -1.47      225  |   -1.30 2659 |   -0.18 1824 |   -6.30 2065 |  UC Davis
2402  Aysia Hinton              =  -1.47      361  |   -0.50 2039 |   -0.97 2561 |  -18.48 2764 |  N.C. Central
2403  Elise Hill                =  -1.47      208  |   -1.95 2985 |   +0.47 1146 |   -1.95 1679 |  SMU
2404  Brenna Rucker             =  -1.48      370  |   -1.56 2798 |   +0.09 1545 |  -10.35 2347 |  Lindenwood
2405  Takeira Ramey             =  -1.48      187  |   -1.63 2826 |   +0.15 1469 |  -11.95 2460 |  Loyola Maryland
2406  Molly Driscoll            =  -1.48      293  |   -0.73 2234 |   -0.75 2359 |  -11.11 2408 |  American
2407  Isa Grant                 =  -1.48      143  |   +0.41 1226 |   -1.89 3008 |  -14.80 2613 |  Navy
2408  Tali Fa'i                 =  -1.48      132  |   -1.37 2695 |   -0.11 1751 |   -2.78 1753 |  Sacramento St.
2409  Anna Becker               =  -1.48      376  |   -0.95 2413 |   -0.53 2162 |   -4.99 1954 |  Drake
2410  Claudia Crespo Sanchez    =  -1.49      161  |   -1.11 2534 |   -0.38 2005 |  -25.43 3019 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Sarah Baker               =  -1.49      223  |   -1.14 2567 |   -0.34 1969 |   -7.59 2162 |  Youngstown St.
2412  Lexi Blue                 =  -1.49      304  |   -0.61 2141 |   -0.87 2486 |   +1.05 1413 |  Northwestern
2413  Anilys Rolon              =  -1.49      258  |   -1.10 2530 |   -0.39 2015 |   -9.96 2309 |  Col. of Charleston
2414  Summer Faleafa            =  -1.49      305  |   -1.42 2734 |   -0.07 1704 |  -11.66 2443 |  ULM
2415  Cherish Haywood           =  -1.49      272  |   -1.40 2720 |   -0.09 1737 |  -10.09 2325 |  Radford
2416  Courtney Smith            =  -1.50      210  |   -0.41 1956 |   -1.09 2648 |  -18.74 2784 |  Morehead St.
2417  Shiloh Kalenga            =  -1.50      287  |   +0.16 1405 |   -1.66 2924 |  -11.99 2462 |  Kansas City
2418  Aubrey Cook               =  -1.50      113  |   -1.70 2873 |   +0.20 1429 |  -19.35 2816 |  Utah Tech
2419  Gia Powell                =  -1.50      312  |   -1.24 2632 |   -0.26 1899 |   -5.37 1992 |  Brown
2420  Ebbony Wilson             =  -1.50      141  |   +0.23 1356 |   -1.73 2948 |   -3.97 1856 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Frances Anyakudo          =  -1.50      118  |   -0.92 2391 |   -0.58 2200 |  -36.53 3178 |  Alcorn
2422  Tianna Knighton           =  -1.50      134  |   -0.03 1596 |   -1.47 2854 |  -24.77 3005 |  Northern Ariz.
2423  Macy Wike                 =  -1.50      131  |   +0.30 1306 |   -1.80 2977 |   -4.94 1951 |  USC Upstate
2424  Allison Schwertner        =  -1.50      274  |   -0.79 2293 |   -0.71 2316 |   -7.99 2196 |  Boston U.
2425  Kaylin Jackson            =  -1.50      205  |   -1.83 2937 |   +0.33 1284 |   -0.98 1599 |  SMU
2426  Kamryn Grant              =  -1.51      258  |   -1.06 2495 |   -0.45 2084 |  -16.93 2701 |  Florida A&M
2427  Eszter Turi               =  -1.51      134  |   -0.64 2166 |   -0.86 2476 |  -26.48 3054 |  Saint Peter's
2428  Olivia Young              =  -1.51      407  |   -1.38 2710 |   -0.12 1760 |   -4.06 1860 |  Brown
2429  Payton Montgomery         =  -1.51      108  |   -0.65 2174 |   -0.86 2470 |  -10.87 2382 |  Pacific
2430  Katie Criswell            =  -1.51      218  |   -0.75 2259 |   -0.76 2369 |  -12.98 2516 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Madison Ayers             =  -1.51      279  |   -0.50 2035 |   -1.02 2603 |  -16.60 2684 |  Southeast Mo. St.
2432  Mia Nicastro              =  -1.52      331  |   -0.33 1888 |   -1.18 2705 |   -9.00 2254 |  Western Ill.
2433  Kendall Mosley            =  -1.52      116  |   -1.39 2713 |   -0.13 1768 |   -7.63 2168 |  North Texas
2434  Senoj Jones               =  -1.52      342  |   -1.26 2643 |   -0.25 1893 |  -17.85 2741 |  Little Rock
2435  Mildred Dibua             =  -1.52      310  |   -1.19 2600 |   -0.33 1946 |   -2.50 1727 |  East Carolina
2436  Talia Kemp                =  -1.53      315  |   -0.98 2431 |   -0.55 2174 |  -19.34 2815 |  Little Rock
2437  Shaine Parker             =  -1.53      216  |   -1.96 2991 |   +0.43 1181 |  -20.47 2860 |  Southeastern La.
2438  Karson Martin             =  -1.53      417  |   -0.37 1930 |   -1.16 2689 |   -4.30 1887 |  Tennessee Tech
2439  Jessica Woods             =  -1.53      410  |   -0.59 2122 |   -0.94 2536 |  -15.84 2651 |  Campbell
2440  Lucy Hood                 =  -1.53      152  |   -0.42 1966 |   -1.11 2662 |   -3.11 1779 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Sophi Hutchison           =  -1.54      142  |   -1.67 2852 |   +0.13 1497 |  -10.28 2339 |  La Salle
2442  Emma Kirby                =  -1.54      301  |   -2.05 3026 |   +0.51 1111 |   -6.89 2103 |  Sacred Heart
2443  Skyla Mastronardi         =  -1.54      154  |   -0.79 2291 |   -0.75 2361 |   -3.74 1829 |  William & Mary
2444  Maci Rhoades              =  -1.54      172  |   -0.93 2392 |   -0.62 2239 |  -15.31 2633 |  Valparaiso
2445  Comari Mitchell           =  -1.54      175  |   -2.13 3050 |   +0.59 1057 |   -2.66 1744 |  Hofstra
2446  Emma Heaney               =  -1.55      135  |   -1.54 2791 |   -0.00 1631 |  -12.48 2487 |  Lafayette
2447  Tea Cleante               =  -1.55      192  |   -1.93 2979 |   +0.38 1232 |   +5.04 1080 |  Kansas St.
2448  Monet Witherspoon         =  -1.55      100  |   -1.11 2542 |   -0.44 2072 |  -11.26 2420 |  Brown
2449  Sophie Buzzard            =  -1.55      298  |   -0.34 1896 |   -1.21 2724 |   -1.19 1617 |  Seattle U
2450  Riley Milausnic           =  -1.55      116  |   -1.65 2845 |   +0.10 1526 |  -18.39 2758 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Avery Knapp               =  -1.55      145  |   -1.07 2504 |   -0.48 2118 |  -22.07 2916 |  Cal Poly
2452  Zhen Verburgt             =  -1.55      282  |   -1.10 2524 |   -0.46 2093 |  -10.02 2317 |  Ball St.
2453  Mathis Dritz              =  -1.55      104  |   -0.90 2372 |   -0.66 2269 |   -9.99 2312 |  Columbia
2454  Maddie Moody              =  -1.56      248  |   +0.00 1559 |   -1.56 2887 |   -2.60 1734 |  Marshall
2455  Hailey Jackson            =  -1.56      364  |   -0.02 1579 |   -1.54 2880 |   -0.81 1583 |  UAB
2456  Elle Snyder               =  -1.56      303  |   -1.91 2971 |   +0.34 1267 |   -9.06 2260 |  Quinnipiac
2457  Abby Duchscherer          =  -1.56      120  |   -0.46 1995 |   -1.10 2657 |  -19.10 2803 |  North Dakota
2458  Rachel Griffin            =  -1.56      177  |   -1.94 2984 |   +0.38 1230 |  -17.04 2711 |  Alabama St.
2459  Viktoria Ranisavljevic    =  -1.57      275  |   -1.04 2486 |   -0.53 2163 |   -3.02 1774 |  UAB
2460  Mydrea Moore              =  -1.58      287  |   -1.40 2718 |   -0.18 1820 |  -14.57 2598 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Kasey Bretones            =  -1.58      327  |   -0.22 1783 |   -1.35 2800 |   -7.43 2146 |  Marist
2462  Makayla Minshall          =  -1.58      241  |   -0.76 2267 |   -0.82 2420 |  -12.47 2486 |  Queens (NC)
2463  Stephanie Utomi           =  -1.58      327  |   -1.48 2756 |   -0.10 1741 |   -7.06 2116 |  Detroit Mercy
2464  Ava Black                 =  -1.58      338  |   -0.94 2404 |   -0.64 2256 |  -15.28 2631 |  Penn St.
2465  Marckalia Celestine       =  -1.58      181  |   -1.65 2843 |   +0.07 1566 |   -3.75 1831 |  North Ala.
2466  Alahnna Simpson           =  -1.59      259  |   -0.87 2352 |   -0.71 2321 |  -18.56 2768 |  Eastern Ill.
2467  Evelini Smith             =  -1.59      176  |   +0.56 1119 |   -2.15 3078 |   -4.10 1865 |  Oregon St.
2468  Halle Dolliver            =  -1.59      361  |   -0.42 1962 |   -1.18 2700 |  -12.11 2469 |  Omaha
2469  Amber Furch               =  -1.60      186  |   -0.73 2240 |   -0.87 2481 |  -18.63 2772 |  Long Beach St.
2470  Raimi McCrary             =  -1.60      119  |   -0.36 1917 |   -1.24 2748 |   -0.02 1508 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Sophie Alexander          =  -1.61      131  |   -1.85 2948 |   +0.24 1376 |   -7.63 2166 |  Bowling Green
2472  Emily VanTimmeren         =  -1.61      219  |   -1.21 2615 |   -0.39 2023 |   -7.13 2121 |  Western Mich.
2473  Haya Abdel Aal            =  -1.61      122  |   -1.43 2736 |   -0.19 1831 |  -28.63 3101 |  Bellarmine
2474  Addison Klosterbuer       =  -1.61      174  |   -0.99 2437 |   -0.62 2243 |  -14.89 2617 |  North Dakota
2475  Madison Carlton           =  -1.62      227  |   -0.23 1785 |   -1.39 2816 |   -0.18 1521 |  Houston
2476  Lena Walz                 =  -1.62      322  |   -1.46 2752 |   -0.15 1789 |   -8.52 2231 |  Mercyhurst
2477  Promise Njoku             =  -1.62      189  |   -1.62 2820 |   -0.00 1636 |   -4.12 1867 |  UNCW
2478  Hailee Brennen            =  -1.62      100  |   -0.70 2209 |   -0.92 2532 |  -12.64 2496 |  IU Indy
2479  Jasmine Matthews          =  -1.62      250  |   +0.18 1391 |   -1.80 2981 |   -5.60 2007 |  Nicholls
2480  Ralee Bare                =  -1.63      100  |   -1.71 2886 |   +0.09 1544 |  -21.42 2889 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Grace Lesko               =  -1.63      110  |   -1.70 2878 |   +0.08 1557 |  -11.84 2456 |  Coastal Carolina
2482  Audrey Chen               =  -1.63      211  |   -0.54 2083 |   -1.09 2645 |  -10.54 2356 |  Cornell
2483  Avril Smith               =  -1.63      305  |   -0.01 1568 |   -1.62 2912 |  -12.36 2479 |  Omaha
2484  Emily Monson              =  -1.64      309  |   -0.26 1817 |   -1.38 2814 |   -8.03 2200 |  Jacksonville St.
2485  Carla Baguda              =  -1.64      140  |   -1.21 2612 |   -0.44 2069 |  -16.58 2680 |  Samford
2486  Jayla Williams            =  -1.64      162  |   -1.87 2959 |   +0.23 1394 |   -9.33 2275 |  Creighton
2487  Devyn Quigley             =  -1.65      389  |   +0.58 1101 |   -2.23 3105 |  -16.87 2696 |  Penn St.
2488  Evelyn Freeman            =  -1.65      175  |   -0.36 1919 |   -1.28 2769 |  -10.77 2368 |  Tennessee Tech
2489  Kimora Berry              =  -1.65      174  |   -0.95 2412 |   -0.70 2307 |  -17.77 2737 |  Niagara
2490  Kamryn McLaurin           =  -1.65      241  |   -1.70 2875 |   +0.05 1585 |  -18.89 2792 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Payton Rechlicz           =  -1.65      379  |   -0.65 2169 |   -1.00 2591 |   -7.93 2194 |  Milwaukee
2492  Taniya Lawson             =  -1.65      240  |   -1.59 2806 |   -0.07 1706 |  -32.43 3143 |  Southern U.
2493  Keileen Thompson-Edwards  =  -1.66      132  |   -2.00 3010 |   +0.35 1266 |  -31.25 3128 |  N.C. Central
2494  Teriyah McFadden          =  -1.66      314  |   -1.96 2992 |   +0.30 1301 |  -14.62 2603 |  LIU
2495  Amerie Flowers            =  -1.66      245  |   -0.47 2012 |   -1.19 2709 |  -10.00 2314 |  Indiana St.
2496  London Harvey             =  -1.66      212  |   -1.48 2755 |   -0.18 1828 |  -10.07 2323 |  Longwood
2497  Elana Weisman             =  -1.66      331  |   -1.09 2519 |   -0.57 2195 |   -6.06 2047 |  Bucknell
2498  Rhianna Battles           =  -1.66      188  |   -1.47 2753 |   -0.20 1839 |  -18.42 2760 |  Jackson St.
2499  Carrington Davis          =  -1.66      118  |   -1.25 2638 |   -0.41 2039 |  -11.72 2448 |  UC Davis
2500  Olivia Owens              =  -1.66      314  |   -0.79 2288 |   -0.88 2489 |   -1.69 1658 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Carley Hamilton           =  -1.66      153  |   -0.31 1867 |   -1.36 2802 |  -18.85 2791 |  McNeese
2502  Jolie Bonderer            =  -1.66      210  |   -1.83 2940 |   +0.17 1457 |  -20.25 2851 |  Southeast Mo. St.
2503  Ryann Jennings            =  -1.67      308  |   -0.12 1690 |   -1.54 2881 |   -7.27 2133 |  Lehigh
2504  Mikaylah Manley           =  -1.67      139  |   -0.60 2127 |   -1.07 2634 |  -11.62 2441 |  Louisiana
2505  Kendal Brueggen           =  -1.67      233  |   -0.31 1865 |   -1.36 2807 |   -2.10 1692 |  Missouri St.
2506  Paulina Reichenauer       =  -1.67      117  |   -1.06 2497 |   -0.61 2235 |  -15.44 2637 |  Queens (NC)
2507  Elise Jaeger              =  -1.67      324  |   -0.27 1822 |   -1.41 2821 |  -12.80 2509 |  UNI
2508  Inés Monteagudo           =  -1.67      167  |   +0.10 1463 |   -1.78 2965 |  -12.00 2463 |  Boston U.
2509  Roge'Ne' Hillard          =  -1.68      137  |   -1.61 2814 |   -0.07 1708 |  -18.77 2788 |  ULM
2510  Avary Brewer              =  -1.68      133  |   -1.18 2585 |   -0.50 2128 |  -16.51 2677 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Juliana Aragon            =  -1.68      344  |   +0.56 1122 |   -2.24 3109 |   -5.24 1979 |  Cal St. Fullerton
2512  Rosalie Mercille          =  -1.68      397  |   +0.09 1479 |   -1.77 2963 |  -10.25 2338 |  Loyola Chicago
2513  Mya Cotto                 =  -1.69      336  |   -1.70 2874 |   +0.01 1612 |  -18.94 2793 |  Little Rock
2514  Keiryn McGuff             =  -1.69      137  |   -0.79 2290 |   -0.90 2516 |   -4.14 1871 |  San Francisco
2515  Mylee Stiefel             =  -1.69      166  |   -1.14 2560 |   -0.56 2184 |  -14.93 2618 |  Western Ill.
2516  Laryn Scott               =  -1.70      264  |   -0.85 2337 |   -0.84 2448 |   -5.24 1980 |  Nicholls
2517  Destiny Macharia          =  -1.70      129  |   -0.53 2067 |   -1.17 2692 |   +5.87 1007 |  Butler
2518  Bailey Breen              =  -1.70      133  |   -1.30 2662 |   -0.40 2027 |  -21.33 2887 |  Maine
2519  Mackenzie Mori            =  -1.70      104  |   -1.22 2621 |   -0.48 2115 |  -21.80 2902 |  Maine
2520  Kaylee Ward               =  -1.71      198  |   -0.28 1838 |   -1.43 2830 |  -16.52 2679 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Zeynep Ozel               =  -1.71      380  |   -0.65 2167 |   -1.06 2629 |   -7.25 2131 |  Dartmouth
2522  Taler Thornton            =  -1.71      285  |   -1.41 2725 |   -0.30 1926 |  -18.43 2762 |  Jackson St.
2523  Anya George               =  -1.71      309  |   -1.79 2929 |   +0.08 1549 |  -21.53 2893 |  Coppin St.
2524  Isabella Ragone           =  -1.71      158  |   +0.01 1554 |   -1.72 2946 |   +4.51 1120 |  Notre Dame
2525  Madison Butcher           =  -1.72      153  |   -1.49 2762 |   -0.23 1867 |  -21.02 2877 |  Cal Poly
2526  Brenae Jones-Grant        =  -1.72      261  |   -1.67 2857 |   -0.05 1683 |   -9.90 2303 |  Queens (NC)
2527  Elliott Jessup            =  -1.72      185  |   -1.30 2661 |   -0.42 2053 |  -15.24 2628 |  Alabama St.
2528  ADENA.WEBSTER             =  -1.72      517  |   -1.18 2589 |   -0.54 2170 |   -9.71 2294 |  South Carolina St.
2529  Irene Asensio Mañosa      =  -1.72      175  |   -0.88 2360 |   -0.84 2450 |   -9.82 2298 |  Ohio
2530  Nia Coleman               =  -1.72      391  |   -0.37 1925 |   -1.36 2803 |   -9.85 2300 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Jasmine Fearne            =  -1.73      199  |   -0.07 1627 |   -1.66 2923 |  -17.87 2742 |  Wright St.
2532  Alia Cordone              =  -1.73      116  |   -1.84 2943 |   +0.11 1513 |   -4.83 1943 |  New Hampshire
2533  Kimora Hughes             =  -1.73      227  |   -2.04 3023 |   +0.31 1299 |  -10.14 2330 |  Troy
2534  Kendall Sneed             =  -1.73      301  |   -1.12 2548 |   -0.61 2231 |   -3.76 1833 |  East Carolina
2535  Jermesha Frierson         =  -1.73      361  |   -1.43 2735 |   -0.31 1932 |   -3.76 1832 |  Arkansas St.
2536  Maria Mejia               =  -1.73      153  |   -0.98 2435 |   -0.75 2360 |  -19.69 2834 |  UC Riverside
2537  Hayden Kaut               =  -1.73      125  |   +0.08 1486 |   -1.82 2985 |  -14.02 2565 |  Montana
2538  Danijela Kujovic          =  -1.73      200  |   -0.68 2195 |   -1.05 2626 |  -18.70 2780 |  Long Beach St.
2539  Allison Clarke            =  -1.74      350  |   +0.10 1470 |   -1.83 2992 |   +0.34 1475 |  LMU (CA)
2540  Eva Love                  =  -1.74      181  |   -1.46 2748 |   -0.28 1913 |   -4.94 1950 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Nal'La Bennett            =  -1.74      323  |   -2.02 3016 |   +0.28 1325 |   -9.06 2258 |  Longwood
2542  Jaida Redwine             =  -1.74      351  |   -2.10 3041 |   +0.36 1253 |  -16.04 2660 |  South Alabama
2543  Page Greenburg            =  -1.74      175  |   -0.77 2276 |   -0.97 2560 |   -8.11 2210 |  Robert Morris
2544  Dylan Mogel               =  -1.74      108  |   -0.78 2280 |   -0.97 2558 |   -6.24 2060 |  Seattle U
2545  Sidni Middleton           =  -1.75      298  |   -0.68 2194 |   -1.07 2635 |  -16.06 2663 |  UT Martin
2546  Yasmyn Palmer             =  -1.75      308  |   -0.39 1945 |   -1.36 2804 |  -15.89 2653 |  Ark.-Pine Bluff
2547  Maddison Krug             =  -1.76      144  |   -1.08 2516 |   -0.67 2289 |  -17.75 2735 |  Lafayette
2548  Teyahna Bond              =  -1.76      193  |   -0.62 2144 |   -1.14 2680 |  -14.47 2586 |  Hawaii
2549  Averie Harding            =  -1.76      180  |   -0.34 1889 |   -1.42 2829 |   -3.61 1819 |  New Hampshire
2550  Adlee Blacklock           =  -1.77      381  |   -0.77 2270 |   -1.00 2590 |  -10.15 2331 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Caroline Thiel            =  -1.77      109  |   -1.22 2620 |   -0.55 2179 |  -10.92 2387 |  Charlotte
2552  Liv Blomkvist             =  -1.77      220  |   -1.07 2501 |   -0.71 2313 |  -17.13 2714 |  Wyoming
2553  Nicole Melious            =  -1.78      404  |   +0.71  998 |   -2.48 3144 |   -0.27 1528 |  Siena
2554  Azalia Hoover             =  -1.78      114  |   -0.57 2106 |   -1.20 2717 |  -29.37 3109 |  Grambling
2555  Nalah Smith               =  -1.78      206  |   -1.68 2861 |   -0.10 1739 |  -10.05 2320 |  Brown
2556  Ari Mason                 =  -1.78      194  |   -1.03 2475 |   -0.75 2350 |  -19.97 2847 |  LSU New Orleans
2557  Kyra Webb                 =  -1.78      194  |   -1.97 2993 |   +0.19 1442 |  -10.24 2336 |  Hawaii
2558  Charlotte Adams-Lopez     =  -1.78      355  |   -0.55 2085 |   -1.24 2742 |   -5.26 1981 |  Brown
2559  Karen Nimo                =  -1.78      369  |   -1.28 2654 |   -0.50 2127 |  -21.06 2879 |  Coppin St.
2560  Rayne Durant              =  -1.79      311  |   -0.81 2306 |   -0.97 2563 |   -7.71 2177 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Mimi Moon                 =  -1.79      119  |   -0.91 2378 |   -0.87 2485 |  -11.12 2410 |  Cal St. Fullerton
2562  Olivia Smith              =  -1.79      376  |   -1.32 2675 |   -0.46 2102 |   -8.96 2251 |  IU Indy
2563  Teresa Kiewiet            =  -1.79      170  |   -1.63 2825 |   -0.16 1800 |  -15.17 2624 |  Lafayette
2564  Ella Averill              =  -1.79      187  |   -1.27 2645 |   -0.52 2143 |   -5.05 1962 |  Fordham
2565  Jana Nogues               =  -1.79      413  |   -0.95 2419 |   -0.83 2438 |  -11.80 2451 |  Valparaiso
2566  Gracie Kelsey             =  -1.79      250  |   +0.55 1129 |   -2.34 3127 |   -9.59 2289 |  New Mexico
2567  Laura Di Stefano          =  -1.79      161  |   -1.90 2970 |   +0.11 1512 |   +7.62  871 |  Tulsa
2568  Ebba Zalamans             =  -1.80      231  |   -0.22 1772 |   -1.58 2896 |  -13.38 2537 |  West Florida
2569  Erika Mace                =  -1.80      392  |   -0.88 2361 |   -0.92 2526 |   -9.99 2313 |  San Jose St.
2570  Sophia Rampulla           =  -1.80      125  |   -0.72 2226 |   -1.09 2641 |  -15.83 2650 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Mikayla Parks             =  -1.81      292  |   -0.27 1824 |   -1.54 2882 |   +4.94 1091 |  Kansas St.
2572  Anyra Wilson              =  -1.81      367  |   -1.10 2528 |   -0.71 2319 |   -4.91 1948 |  Nicholls
2573  Olivia Shaughnessy        =  -1.81      181  |   -2.52 3138 |   +0.71  958 |  -10.30 2342 |  Loyola Maryland
2574  Shariah Baynes            =  -1.81      269  |   -1.30 2660 |   -0.51 2141 |   -2.17 1697 |  UMBC
2575  Lea Nadolny               =  -1.82      346  |   -2.14 3056 |   +0.33 1283 |  -13.92 2560 |  ULM
2576  Teaira Kelley             =  -1.82      367  |   -0.74 2245 |   -1.08 2637 |  -13.78 2554 |  New Haven
2577  Tyler Edwards             =  -1.82      226  |   -0.93 2394 |   -0.90 2507 |  -10.51 2353 |  Loyola Maryland
2578  Olivia Grgicevich Lassey  =  -1.83      302  |   -0.62 2150 |   -1.20 2716 |   -9.69 2292 |  Manhattan
2579  Samiya Jones              =  -1.83      169  |   -1.07 2509 |   -0.76 2370 |  -14.04 2567 |  Belmont
2580  Tyla Heard                =  -1.83      353  |   -1.13 2555 |   -0.70 2310 |  -11.06 2403 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Dakota Alston             =  -1.83      157  |   -2.18 3068 |   +0.35 1263 |  -26.81 3061 |  Morgan St.
2582  Tia Bryant                =  -1.83      151  |   -1.26 2640 |   -0.58 2197 |  -29.03 3104 |  Gardner-Webb
2583  Zoe Guice                 =  -1.83      240  |   -0.58 2114 |   -1.25 2754 |  -18.42 2761 |  Eastern Mich.
2584  Acacia Hayes              =  -1.84      219  |   -1.52 2781 |   -0.32 1939 |  -22.46 2931 |  Utah St.
2585  Hannah Wallace            =  -1.84      177  |   -1.86 2958 |   +0.02 1607 |  -10.29 2341 |  Sam Houston
2586  Alyssa Bowen              =  -1.84      143  |   -0.62 2143 |   -1.23 2735 |  -19.55 2825 |  Utah Tech
2587  Emmanuelle Kaldjob        =  -1.84      185  |   -0.95 2411 |   -0.90 2508 |  -24.43 2992 |  Chicago St.
2588  Jadyn Fife                =  -1.84      204  |   -0.44 1982 |   -1.40 2819 |   -9.49 2283 |  East Texas A&M
2589  Alli Harness              =  -1.85      132  |   -1.67 2851 |   -0.18 1827 |  -11.23 2417 |  Western Mich.
2590  Ashantay Noble            =  -1.85      235  |   -1.83 2941 |   -0.02 1657 |  -13.60 2544 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Asiah Baxter              =  -1.87      230  |   -0.92 2382 |   -0.95 2540 |   -8.17 2212 |  Ohio
2592  Kayden Clark              =  -1.87      250  |   -0.77 2278 |   -1.10 2651 |  -17.36 2722 |  Le Moyne
2593  Leila Nunez               =  -1.87      372  |   -1.33 2681 |   -0.54 2165 |  -13.21 2529 |  LIU
2594  Ana Conde                 =  -1.87      197  |   -1.10 2523 |   -0.78 2386 |  -15.96 2656 |  Denver
2595  Reneyia Pickering         =  -1.87      250  |   -0.11 1675 |   -1.76 2959 |  -13.57 2543 |  Lafayette
2596  Paris Bass                =  -1.88      140  |   -2.34 3109 |   +0.47 1152 |  -22.23 2923 |  Chicago St.
2597  Achol Agok                =  -1.88      322  |   -2.43 3125 |   +0.55 1079 |   -3.34 1800 |  UMass Lowell
2598  Hailey Smith              =  -1.88      282  |   -1.35 2687 |   -0.53 2156 |  -12.75 2507 |  IU Indy
2599  Maggie Hartwig            =  -1.88      122  |   -0.54 2075 |   -1.35 2793 |  -15.07 2622 |  South Dakota St.
2600  Millie Perry              =  -1.89      164  |   -0.10 1658 |   -1.79 2971 |   -6.40 2073 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Maddie Rice               =  -1.89      303  |   -0.04 1602 |   -1.85 2998 |   -1.71 1663 |  UMass Lowell
2602  Jada Bates                =  -1.89      257  |   -0.75 2252 |   -1.14 2682 |  -11.70 2446 |  N.C. A&T
2603  MORGAN.COCHRAN            =  -1.90      184  |   -2.17 3067 |   +0.28 1328 |  -14.96 2619 |  South Carolina St.
2604  Shaila Forman             =  -1.90      298  |   -0.64 2159 |   -1.26 2757 |   -9.41 2279 |  Lamar University
2605  Jarius Powers             =  -1.90      264  |   -1.52 2784 |   -0.38 2003 |  -11.53 2434 |  Lindenwood
2606  Feryal Defne Atli         =  -1.90      264  |   +0.66 1032 |   -2.57 3157 |  -10.89 2383 |  App State
2607  Kyaija Stewart            =  -1.91      174  |   -1.28 2650 |   -0.63 2246 |  -18.99 2798 |  Presbyterian
2608  Paige Lofing              =  -1.91      240  |   -0.06 1626 |   -1.85 2995 |  -12.69 2502 |  Montana
2609  Lexi Salazar              =  -1.92      221  |   -0.27 1828 |   -1.65 2917 |  -11.44 2428 |  American
2610  Mason Borcherding         =  -1.92      179  |   -0.46 2003 |   -1.45 2845 |   -3.13 1781 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Janette Aarnio            =  -1.92      428  |   +0.42 1217 |   -2.33 3126 |  -16.18 2668 |  UTRGV
2612  Kennedy Horton            =  -1.92      177  |   -0.72 2224 |   -1.20 2713 |  -21.96 2909 |  UT Martin
2613  Amijah Price              =  -1.92      300  |   -0.48 2017 |   -1.45 2843 |   -7.82 2187 |  Louisiana
2614  Lily Deng Lual            =  -1.92      108  |   -1.63 2827 |   -0.29 1924 |  -33.55 3154 |  Niagara
2615  Valerie Norwood           =  -1.93      135  |   -2.00 3011 |   +0.08 1555 |  -14.27 2579 |  New Mexico
2616  Sara Barhoum              =  -1.93      268  |   -0.83 2316 |   -1.10 2655 |  -20.63 2864 |  Portland St.
2617  Danyelle London           =  -1.93      131  |   -1.37 2704 |   -0.55 2180 |   -1.37 1630 |  UIC
2618  Ashley Childers           =  -1.93      204  |   -0.68 2202 |   -1.25 2751 |  -10.94 2390 |  Cornell
2619  Kiera Neal                =  -1.94      172  |   -1.13 2557 |   -0.81 2414 |  -11.41 2427 |  Bethune-Cookman
2620  Cece McNair               =  -1.94      182  |   -0.59 2119 |   -1.35 2796 |  -12.69 2503 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Audrey Bhesania           =  -1.95      212  |   -1.34 2685 |   -0.60 2224 |  -16.10 2664 |  Saint Mary's (CA)
2622  Yolanda Floyd             =  -1.95      269  |   -0.54 2073 |   -1.41 2823 |  -17.32 2720 |  Presbyterian
2623  Susan Fahnbulleh          =  -1.95      254  |   -1.20 2605 |   -0.75 2358 |  -21.97 2910 |  Southeastern La.
2624  Madison Johnson           =  -1.95      250  |   -2.10 3042 |   +0.15 1472 |  -18.54 2766 |  CSU Bakersfield
2625  Tyana Walker              =  -1.95      340  |   -0.75 2249 |   -1.20 2714 |   +1.50 1370 |  Elon
2626  Ciona Wells               =  -1.95      199  |   -1.74 2905 |   -0.21 1853 |  -15.40 2635 |  North Dakota
2627  Victoria Baker            =  -1.96      412  |   -0.29 1855 |   -1.66 2927 |  -11.99 2461 |  Denver
2628  Kelsey Langston           =  -1.96      248  |   -2.27 3092 |   +0.31 1295 |  -12.03 2464 |  Cornell
2629  Morane Dossou             =  -1.96      281  |   +0.04 1526 |   -2.00 3035 |   -6.26 2062 |  UT Arlington
2630  Lauren Walker             =  -1.96      157  |   -0.98 2432 |   -0.98 2571 |  -16.88 2697 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Cece Bonner               =  -1.97      313  |   -0.13 1703 |   -1.84 2993 |  -13.97 2563 |  Oakland
2632  Kiara Williams            =  -1.97      257  |   -1.11 2539 |   -0.86 2469 |   -9.71 2293 |  La Salle
2633  Dalayja Hurt-Floyd        =  -1.97      186  |   -1.97 2996 |   +0.00 1626 |  -36.51 3177 |  Southern U.
2634  Ana Oliveira Dias         =  -1.97      274  |   -0.85 2330 |   -1.12 2668 |  -15.60 2643 |  Georgia St.
2635  Miracle Akpotayobo        =  -1.97      111  |   -1.18 2588 |   -0.79 2404 |  -27.54 3077 |  Alabama A&M
2636  Amiyah Ferguson           =  -1.97      275  |   -2.02 3018 |   +0.05 1583 |   -6.90 2106 |  Bethune-Cookman
2637  Cameron McNamara          =  -1.97      297  |   -1.32 2671 |   -0.66 2270 |   +1.69 1352 |  Bryant
2638  Hana Predojevic           =  -1.97      372  |   +0.27 1328 |   -2.24 3110 |  -17.52 2725 |  Campbell
2639  Chloe Donnell             =  -1.97      242  |   -0.98 2433 |   -0.99 2578 |  -22.12 2917 |  Northwestern St.
2640  Ayianna Johnson           =  -1.97      172  |   -0.89 2369 |   -1.08 2640 |   +2.22 1303 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Draya Wacker              =  -1.98      111  |   -0.34 1895 |   -1.63 2913 |  -11.56 2437 |  Weber St.
2642  Alma Rashelbach           =  -1.98      141  |   -2.38 3114 |   +0.40 1214 |  -27.57 3079 |  Northern Ky.
2643  Adriana Blazquez          =  -1.99      336  |   -0.78 2284 |   -1.21 2722 |   -6.72 2093 |  SIUE
2644  Matilde Motta             =  -1.99      201  |   -1.66 2846 |   -0.33 1953 |  -15.37 2634 |  McNeese
2645  Dianna Blake              =  -1.99      230  |   -1.75 2914 |   -0.24 1883 |  -26.26 3042 |  N.C. Central
2646  Kyara Champagne           =  -2.00      211  |   -0.27 1823 |   -1.73 2950 |  -26.45 3049 |  Chicago St.
2647  Ne'vaeh Buntley           =  -2.00      280  |   -0.64 2158 |   -1.37 2809 |  -19.52 2824 |  Jackson St.
2648  Ava Stoller               =  -2.01      444  |   -1.40 2723 |   -0.60 2222 |  -17.00 2706 |  Eastern Ill.
2649  Saniah Tyler              =  -2.01      225  |   -1.92 2976 |   -0.09 1734 |  -14.41 2582 |  Lindenwood
2650  Laia Monclova             =  -2.01      412  |   -1.27 2647 |   -0.74 2342 |  -12.47 2485 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Finley Kennedy            =  -2.01      358  |   -1.33 2680 |   -0.68 2300 |  -11.35 2424 |  West Florida
2652  Ava Lamonica              =  -2.01      412  |   -1.63 2829 |   -0.38 2004 |  -10.96 2396 |  Buffalo
2653  Hannah Richardson         =  -2.01      154  |   -0.32 1875 |   -1.70 2936 |  -19.20 2805 |  Lipscomb
2654  Ryan Oldaker              =  -2.02      251  |   -1.68 2860 |   -0.34 1961 |   -9.93 2307 |  Marist
2655  Jayden Terry              =  -2.02      332  |   +0.44 1201 |   -2.46 3142 |  -18.67 2778 |  Wright St.
2656  Jade Hamilton-Gill        =  -2.02      197  |   -0.94 2402 |   -1.09 2642 |  -26.82 3062 |  Chicago St.
2657  Charlese McClendon        =  -2.02      226  |   -1.49 2767 |   -0.53 2157 |  -15.96 2655 |  Alabama St.
2658  Breasia Coit              =  -2.03      114  |   -0.88 2356 |   -1.15 2686 |  -24.17 2987 |  Florida A&M
2659  Anna Lassan               =  -2.03      147  |   -1.04 2484 |   -0.99 2577 |  -14.24 2577 |  Detroit Mercy
2660  Malohni Warren            =  -2.03      189  |   -1.00 2453 |   -1.02 2610 |  -17.23 2717 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  McKayla Miller            =  -2.03      361  |   -0.94 2406 |   -1.09 2646 |  -14.18 2574 |  Lipscomb
2662  Deborah Orianegbena       =  -2.03      338  |   -0.13 1698 |   -1.90 3014 |  -16.98 2704 |  South Alabama
2663  Ava Miller                =  -2.03      120  |   -2.60 3149 |   +0.57 1069 |   -8.35 2223 |  South Dakota
2664  Kayla Lorenz              =  -2.03      273  |   -0.91 2375 |   -1.13 2671 |  -11.80 2452 |  San Jose St.
2665  Arlisha Boston            =  -2.04      125  |   -1.62 2823 |   -0.41 2044 |  -13.63 2546 |  Hampton
2666  Rissi Smith               =  -2.04      116  |   -0.25 1807 |   -1.79 2970 |  -25.54 3023 |  Stonehill
2667  Kailani Lindsey           =  -2.04      233  |   -0.76 2260 |   -1.28 2768 |   -3.77 1834 |  Eastern Ky.
2668  Kelyn Johnson             =  -2.04      162  |   -0.94 2405 |   -1.10 2656 |  -23.26 2954 |  Evansville
2669  Aeris Macon               =  -2.04      215  |   -1.00 2451 |   -1.04 2617 |  -23.35 2956 |  Grambling
2670  Kayla Stidham             =  -2.05      141  |   -1.36 2693 |   -0.69 2301 |   -6.97 2112 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Lilly Amor                =  -2.05      329  |   +0.88  871 |   -2.93 3193 |   -2.43 1718 |  San Diego
2672  Maddie Kiper              =  -2.07      118  |   -2.20 3075 |   +0.13 1496 |  -24.51 2994 |  Kent St.
2673  Konstantina Mantziori     =  -2.07      292  |   -1.02 2462 |   -1.05 2624 |  -11.95 2459 |  Lindenwood
2674  NyAsia McKelvey           =  -2.07      280  |   -2.17 3065 |   +0.09 1534 |  -16.86 2695 |  Central Conn. St.
2675  Kaliya Perry              =  -2.07      292  |   -1.22 2619 |   -0.85 2459 |  -21.05 2878 |  UMES
2676  Kamryn Kitchen            =  -2.08      346  |   -0.32 1879 |   -1.75 2956 |   -6.36 2069 |  Coastal Carolina
2677  Meioshe Mason             =  -2.08      215  |   -1.07 2506 |   -1.01 2600 |  -19.38 2818 |  Eastern Ill.
2678  Amaya Robinson            =  -2.08      184  |   +0.68 1025 |   -2.76 3181 |   -7.82 2186 |  Duquesne
2679  Dasia Hyams               =  -2.08      380  |   -0.75 2253 |   -1.33 2787 |  -16.14 2665 |  Houston Christian
2680  Atreonia Garner           =  -2.09      128  |   -1.70 2877 |   -0.39 2012 |  -25.77 3031 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Ysabella Von Seipler      =  -2.10      182  |   -0.89 2365 |   -1.21 2720 |  -23.06 2948 |  Cal Poly
2682  Abby Eller                =  -2.10      120  |   -1.76 2915 |   -0.34 1968 |  -21.23 2883 |  Wofford
2683  Olivia Johnson            =  -2.11      150  |   -2.40 3118 |   +0.29 1311 |  -18.73 2783 |  UNC Asheville
2684  Graecyn Parahi            =  -2.12      247  |   -1.40 2721 |   -0.71 2320 |  -17.78 2739 |  UC Riverside
2685  Kailee Beaudion-Foliaki   =  -2.12      216  |   -0.44 1984 |   -1.68 2932 |   -6.01 2039 |  Northeastern
2686  Haylie Adamski            =  -2.13      310  |   -1.35 2686 |   -0.78 2393 |  -14.65 2604 |  Lafayette
2687  Frode Flos van der Schans =  -2.13      146  |   -2.03 3022 |   -0.10 1743 |  -10.13 2328 |  FIU
2688  Anna Rodgers              =  -2.13      263  |   -1.98 2998 |   -0.15 1793 |  -23.57 2961 |  Bellarmine
2689  Mya Crawford              =  -2.13      315  |   -1.10 2532 |   -1.03 2611 |   -9.45 2282 |  Drake
2690  Laniah Davis              =  -2.13      162  |   -1.21 2613 |   -0.92 2530 |  -14.61 2602 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  ALEX.CROUSE               =  -2.13      239  |   -1.05 2492 |   -1.08 2639 |  -10.82 2374 |  SFA
2692  Brooke Paquette           =  -2.13      369  |   -1.45 2744 |   -0.68 2295 |  -20.93 2874 |  Stonehill
2693  Maya Zilbershlag          =  -2.14      164  |   -1.18 2584 |   -0.96 2553 |   -4.33 1891 |  Purdue
2694  Maddy Rendall             =  -2.14      133  |   -0.08 1643 |   -2.06 3051 |  -14.11 2571 |  West Florida
2695  Tylissa Henderson         =  -2.14      268  |   -0.66 2186 |   -1.48 2861 |  -22.99 2947 |  Grambling
2696  Selina Gutierrez          =  -2.15      108  |   -0.50 2036 |   -1.66 2922 |  -26.89 3065 |  Jackson St.
2697  Stella Allison            =  -2.15      341  |   -2.22 3080 |   +0.07 1563 |  -18.01 2747 |  Northwestern St.
2698  Kristina Rakotobe         =  -2.15      210  |   -1.38 2706 |   -0.77 2384 |   -8.56 2233 |  UNC Greensboro
2699  Joi Johnson               =  -2.15      167  |   -1.50 2769 |   -0.66 2268 |  -22.49 2933 |  Jackson St.
2700  Madisyn Moore-Nicholson   =  -2.15      171  |   -1.37 2703 |   -0.78 2390 |  -14.58 2599 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Hannah Smith              =  -2.16      341  |   -0.11 1670 |   -2.05 3048 |  -11.46 2431 |  Troy
2702  Falon Bedke               =  -2.16      123  |   -2.58 3146 |   +0.42 1200 |   -4.96 1952 |  Chattanooga
2703  Riley Stoker              =  -2.17      133  |   -0.19 1756 |   -1.98 3031 |  -13.82 2557 |  App State
2704  Erin Edmonds              =  -2.17      327  |   -1.41 2727 |   -0.76 2372 |   +0.27 1482 |  New Hampshire
2705  Payton Dunbar             =  -2.17      243  |   -0.15 1722 |   -2.02 3039 |  -10.97 2397 |  Providence
2706  Simran Williams           =  -2.17      170  |   -1.29 2656 |   -0.88 2492 |  -32.27 3142 |  Morgan St.
2707  Niveya Henley             =  -2.17      233  |   -0.11 1673 |   -2.06 3053 |  -17.89 2743 |  Saint Mary's (CA)
2708  Riley Talbert             =  -2.18      352  |   -0.51 2050 |   -1.66 2928 |  -15.85 2652 |  Kennesaw St.
2709  Katie Ledden              =  -2.18      100  |   -1.73 2894 |   -0.45 2081 |  -19.45 2821 |  Sacred Heart
2710  Ashanti Dias              =  -2.18      229  |   -0.88 2357 |   -1.30 2775 |  -19.41 2819 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Olivia Vick               =  -2.18      176  |   +0.41 1220 |   -2.60 3162 |  -21.33 2886 |  Merrimack
2712  Jawelle Daquin            =  -2.19      161  |   -2.03 3021 |   -0.16 1807 |  -28.62 3100 |  Central Mich.
2713  Genesis Harris            =  -2.19      231  |   -2.26 3091 |   +0.07 1559 |  -20.64 2865 |  Tennessee St.
2714  Sara Menendez             =  -2.19      117  |   -0.76 2268 |   -1.43 2831 |  -25.14 3013 |  Gardner-Webb
2715  Noa Lopez Tallon          =  -2.19      261  |   -1.38 2708 |   -0.81 2418 |   -8.79 2245 |  UAlbany
2716  Missy Nuku                =  -2.20      262  |   -2.69 3160 |   +0.49 1125 |  -10.41 2350 |  Sacred Heart
2717  Nicole Willardson         =  -2.20      236  |   -1.03 2479 |   -1.17 2695 |   -7.35 2139 |  Weber St.
2718  Kyra Taylor               =  -2.21      151  |   -1.67 2850 |   -0.54 2168 |  -14.77 2612 |  Winthrop
2719  Makylah Moore             =  -2.21      300  |   -0.32 1873 |   -1.89 3009 |  -20.43 2857 |  UMES
2720  Jayda Maves               =  -2.21      262  |   -1.75 2908 |   -0.46 2103 |  -14.66 2606 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kate McGinnis             =  -2.21      195  |   -0.35 1903 |   -1.86 3001 |  -14.39 2581 |  Belmont
2722  Mariah Reed-Jones         =  -2.21      238  |   -1.34 2683 |   -0.87 2484 |  -24.64 3000 |  Mississippi Val.
2723  Dalanna Carter            =  -2.22      403  |   -0.92 2385 |   -1.30 2773 |   -8.40 2226 |  Old Dominion
2724  Emmanuelle Broude         =  -2.22      167  |   -1.49 2766 |   -0.73 2331 |  -17.22 2716 |  Wofford
2725  Maddy Tauro               =  -2.23      106  |   -1.86 2955 |   -0.37 1997 |  -34.64 3168 |  Cal Poly
2726  Evelyn Tounkara           =  -2.24      357  |   -0.78 2285 |   -1.45 2847 |  -15.44 2636 |  Saint Mary's (CA)
2727  Tahjae Hawes              =  -2.24      204  |   -0.29 1850 |   -1.95 3023 |  -13.09 2522 |  Bethune-Cookman
2728  Maya Summerville          =  -2.24      142  |   -1.51 2775 |   -0.73 2334 |  -10.91 2386 |  Northeastern
2729  LeAire Nicks              =  -2.24      194  |   -1.76 2916 |   -0.48 2111 |  -23.90 2981 |  Norfolk St.
2730  Laura Vera Ramirez        =  -2.24      352  |   -1.26 2642 |   -0.98 2565 |  -11.73 2449 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Chasity Wilson            =  -2.24      195  |   -1.39 2714 |   -0.86 2462 |  -25.51 3022 |  UMES
2732  Azjah Reeves              =  -2.24      251  |   -1.00 2445 |   -1.25 2749 |  -19.10 2802 |  Presbyterian
2733  Iriona Gravley            =  -2.25      171  |   -1.02 2469 |   -1.22 2731 |  -22.01 2911 |  FDU
2734  Kylie Morris              =  -2.25      175  |   -1.02 2471 |   -1.22 2730 |  -18.28 2757 |  LIU
2735  Carley Voce               =  -2.25      116  |   -1.41 2729 |   -0.84 2443 |  -25.38 3018 |  Lafayette
2736  Nyodie Guerard            =  -2.26      364  |   -2.36 3111 |   +0.10 1525 |  -21.53 2892 |  Mount St. Mary's
2737  Erin Maguire              =  -2.27      243  |   -0.32 1878 |   -1.95 3024 |  -19.46 2823 |  UTRGV
2738  Sumayah McIntosh          =  -2.27      146  |   -2.34 3108 |   +0.07 1561 |  -24.35 2989 |  Alabama A&M
2739  Ndeye Sokhna Konteye      =  -2.28      121  |   -1.64 2838 |   -0.63 2248 |  -19.06 2799 |  Bethune-Cookman
2740  Fleur Gamal               =  -2.28      205  |   -1.62 2819 |   -0.66 2276 |  -15.05 2621 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Na'Kayjah Holman          =  -2.28      120  |   -0.80 2301 |   -1.48 2858 |  -22.21 2921 |  UT Martin
2742  Kimora Fagan              =  -2.28      131  |   -0.73 2239 |   -1.55 2883 |  -16.33 2672 |  Kansas City
2743  Carla Subirats            =  -2.28      254  |   -2.60 3148 |   +0.32 1290 |   -8.20 2215 |  UMass Lowell
2744  Zoe Mesuch                =  -2.28      433  |   +0.29 1311 |   -2.57 3158 |  -10.81 2370 |  Navy
2745  Kyera Thornsbury          =  -2.28      310  |   -0.26 1814 |   -2.03 3045 |   -9.56 2287 |  Jacksonville St.
2746  Aaliyah Smith             =  -2.28      342  |   +0.00 1560 |   -2.28 3120 |  -17.26 2719 |  Northern Ariz.
2747  Sini Luukkonen            =  -2.29      367  |   -0.49 2026 |   -1.80 2978 |  -18.10 2750 |  Kent St.
2748  Maliyah Lofton            =  -2.29      261  |   -1.78 2918 |   -0.52 2144 |   -5.02 1957 |  Mercer
2749  Paris Locke               =  -2.30      268  |   -1.48 2757 |   -0.82 2425 |  -11.46 2430 |  N.C. A&T
2750  Ana Milanovic             =  -2.31      166  |   -1.61 2816 |   -0.70 2306 |   -8.34 2221 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  India McMahon             =  -2.31      127  |   -1.08 2512 |   -1.23 2736 |  -18.63 2775 |  Northwestern St.
2752  Leah Bullard              =  -2.31      210  |   -1.65 2841 |   -0.66 2275 |  -18.99 2797 |  Northern Ariz.
2753  Carlotta Cocuzza          =  -2.31      183  |   -1.22 2618 |   -1.09 2650 |  -11.80 2453 |  CSUN
2754  Dresha Moore              =  -2.31      314  |   -1.46 2746 |   -0.86 2463 |  -16.91 2700 |  CSU Bakersfield
2755  Heidi Smith               =  -2.32      348  |   -1.71 2882 |   -0.61 2228 |  -16.40 2674 |  Morehead St.
2756  Karly Fischer             =  -2.32      243  |   -2.08 3036 |   -0.24 1886 |  -11.57 2438 |  Marist
2757  Claire Gregwer            =  -2.32      437  |   -0.76 2263 |   -1.57 2892 |   -3.92 1849 |  Purdue Fort Wayne
2758  Jesslynn Jalomo           =  -2.33      191  |   -1.08 2511 |   -1.25 2752 |  -16.58 2683 |  UTRGV
2759  Shayla Cordis             =  -2.33      156  |   -0.99 2440 |   -1.34 2788 |  -23.61 2964 |  Northern Ariz.
2760  McKenna Hoyt              =  -2.33      103  |   -1.20 2608 |   -1.13 2673 |  -21.58 2894 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jayci Allen               =  -2.33      359  |   -0.97 2425 |   -1.37 2808 |   -7.63 2169 |  Indiana St.
2762  Nevaeh Dickman            =  -2.34      468  |   -1.25 2636 |   -1.09 2644 |  -17.25 2718 |  Eastern Ill.
2763  Sydney Postell            =  -2.34      162  |   -1.55 2794 |   -0.78 2395 |  -22.44 2930 |  Le Moyne
2764  Molly Joyce               =  -2.34      348  |   -1.36 2692 |   -0.98 2567 |   -1.46 1636 |  South Dakota
2765  Anna Campanelli           =  -2.34      255  |   -1.45 2742 |   -0.89 2501 |  -21.64 2896 |  Kent St.
2766  Wesleigh Fergsuon         =  -2.34      172  |   -0.51 2051 |   -1.83 2990 |  -22.51 2934 |  Mount St. Mary's
2767  Chelsea Dike              =  -2.34      112  |   -1.60 2812 |   -0.74 2345 |  -15.48 2639 |  East Carolina
2768  Taylor Barner             =  -2.35      246  |   -1.11 2541 |   -1.24 2741 |  -11.34 2423 |  Providence
2769  Natalia Williams          =  -2.35      204  |   -0.15 1720 |   -2.20 3094 |  -12.32 2476 |  Indiana St.
2770  Mariah Hardy              =  -2.35      206  |   -1.69 2871 |   -0.66 2272 |  -11.26 2421 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Charlotte Abraham         =  -2.35      403  |   -1.43 2739 |   -0.92 2529 |   -7.80 2185 |  Washington St.
2772  Jizelle James             =  -2.35      226  |   -2.50 3135 |   +0.15 1475 |  -20.10 2848 |  Norfolk St.
2773  Peyton Olufson            =  -2.35      116  |   -0.77 2279 |   -1.58 2895 |  -10.33 2344 |  Saint Louis
2774  Jessica Wangolo           =  -2.36      161  |   -1.14 2561 |   -1.23 2732 |  -22.06 2915 |  Le Moyne
2775  Avari Berry               =  -2.37      428  |   -0.68 2198 |   -1.69 2934 |  -10.82 2375 |  McNeese
2776  Hannah Fields             =  -2.37      323  |   -1.63 2831 |   -0.73 2338 |  -17.50 2723 |  Houston Christian
2777  Kylani Rookstool          =  -2.37      433  |   -0.11 1669 |   -2.26 3116 |  -16.14 2666 |  Utah St.
2778  Liz Udeze                 =  -2.37      151  |   -0.12 1689 |   -2.25 3113 |  -16.90 2699 |  Hawaii
2779  Angie Smith               =  -2.37      267  |   -2.49 3133 |   +0.12 1502 |  -16.37 2673 |  Oakland
2780  Laura Frances Willis      =  -2.37      250  |   -1.58 2805 |   -0.79 2405 |  -18.98 2795 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Savannah Davis            =  -2.38      378  |   -0.15 1712 |   -2.23 3106 |   -6.40 2072 |  Tennessee Tech
2782  Jameela James             =  -2.38      147  |   -1.28 2652 |   -1.10 2653 |  -11.68 2444 |  Saint Louis
2783  Summer Henderson          =  -2.38      104  |   -1.91 2974 |   -0.47 2105 |  -21.68 2898 |  Winthrop
2784  Simone Pugh-Greaves       =  -2.39      100  |   -2.33 3099 |   -0.06 1695 |  -24.58 2997 |  New Haven
2785  Lily Esparza              =  -2.39      142  |   -1.22 2622 |   -1.17 2691 |  -21.62 2895 |  Denver
2786  Olivia Poulivaati         =  -2.39      296  |   -0.89 2364 |   -1.50 2870 |  -13.22 2530 |  Nevada
2787  Cadence Dykstra           =  -2.39      277  |   -2.34 3107 |   -0.05 1691 |  -14.54 2595 |  Lindenwood
2788  Dylan Tse                 =  -2.40      119  |   -2.15 3058 |   -0.24 1887 |  -23.24 2952 |  UC Riverside
2789  Maria Kealy               =  -2.40      249  |   -0.27 1832 |   -2.13 3067 |  -11.91 2457 |  Quinnipiac
2790  Kayla Solomon             =  -2.40      352  |   -1.95 2986 |   -0.45 2087 |   -5.01 1955 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Myla Benton               =  -2.41      175  |   -1.15 2568 |   -1.26 2755 |  -10.25 2337 |  Temple
2792  Alexa Hocevar             =  -2.41      370  |   -1.19 2598 |   -1.22 2727 |   -4.59 1920 |  Cleveland St.
2793  Meegan Fahy               =  -2.41      337  |   -0.97 2429 |   -1.43 2840 |   -4.52 1913 |  Purdue Fort Wayne
2794  Laia Izquierdo Altimira   =  -2.41      224  |   -1.84 2946 |   -0.57 2194 |  -10.95 2394 |  Manhattan
2795  Ryan Davis                =  -2.41      214  |   -1.31 2668 |   -1.10 2658 |  -14.82 2614 |  Queens (NC)
2796  Imani Warren              =  -2.42      286  |   -1.74 2903 |   -0.68 2294 |   -4.13 1869 |  UTEP
2797  Jailyn Williams           =  -2.42      379  |   -1.97 2995 |   -0.45 2088 |   -6.63 2088 |  Ga. Southern
2798  Mecca Alexander           =  -2.42      135  |   -1.37 2701 |   -1.05 2621 |  -26.01 3032 |  Cal Poly
2799  Zoie Lofton               =  -2.42      103  |   -1.57 2799 |   -0.86 2465 |  -31.22 3126 |  Stetson
2800  Amarah Streiff            =  -2.43      257  |   -1.03 2473 |   -1.40 2820 |  -13.15 2525 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Mia Jordan                =  -2.43      202  |   -2.00 3009 |   -0.43 2062 |  -10.93 2388 |  Fla. Atlantic
2802  Savannah Stoker           =  -2.43      323  |   +0.64 1061 |   -3.07 3202 |  -14.84 2615 |  Utah Tech
2803  Chazlyn Dettor            =  -2.44      240  |   -0.82 2313 |   -1.61 2906 |  -18.72 2782 |  UTRGV
2804  Sol Depetris              =  -2.44      199  |   -0.48 2018 |   -1.96 3028 |  -11.09 2405 |  Bowling Green
2805  Jaida Cameron             =  -2.44      186  |   -1.11 2533 |   -1.33 2785 |  -23.62 2966 |  UMES
2806  Sophia Priestley          =  -2.44      155  |   -1.61 2817 |   -0.82 2429 |  -31.82 3137 |  Wagner
2807  Amanda Ajobiewe           =  -2.44      310  |   -1.20 2604 |   -1.24 2746 |   -1.07 1605 |  Georgetown
2808  Pearson McVay             =  -2.44      124  |   -2.15 3059 |   -0.29 1921 |  -27.94 3083 |  Little Rock
2809  Julia Hall                =  -2.45      315  |   -1.09 2521 |   -1.35 2799 |  -10.55 2358 |  IU Indy
2810  Claudia Marina Gonzalez   =  -2.45      241  |   -1.32 2669 |   -1.14 2675 |  -22.79 2943 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Ana Zesati                =  -2.45      200  |   -0.98 2430 |   -1.48 2859 |  -14.57 2597 |  Manhattan
2812  Hedda Hakanson            =  -2.46      135  |   -1.52 2782 |   -0.95 2539 |  -11.07 2404 |  UMass Lowell
2813  Kensley Feltner           =  -2.47      413  |   -0.60 2130 |   -1.86 3002 |  -18.17 2753 |  Morehead St.
2814  Ane Valle                 =  -2.47      332  |   -2.45 3129 |   -0.02 1655 |  -10.11 2327 |  FDU
2815  Aaliyah Gayles            =  -2.47      322  |   -0.59 2117 |   -1.88 3007 |  -19.44 2820 |  Utah St.
2816  Kaitlyn Adams             =  -2.47      277  |   -1.75 2907 |   -0.73 2332 |  -33.40 3151 |  Texas Southern
2817  Avery Simmons             =  -2.48      132  |   -0.88 2358 |   -1.60 2901 |  -17.90 2745 |  Loyola Maryland
2818  Kamora Morgan             =  -2.48      273  |   -1.02 2463 |   -1.46 2853 |  -21.47 2890 |  Morehead St.
2819  Gemma Wichmann            =  -2.49      208  |   -1.74 2899 |   -0.75 2355 |  -14.70 2610 |  Loyola Chicago
2820  Bojana Radnjic            =  -2.49      261  |   -2.23 3085 |   -0.26 1905 |   -6.17 2054 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Kylah Silver              =  -2.49      252  |   -2.53 3141 |   +0.04 1595 |  -10.04 2319 |  Providence
2822  Aaliyah Grant             =  -2.51      255  |   -1.85 2951 |   -0.66 2273 |  -26.30 3044 |  N.C. Central
2823  Tyra Robinson             =  -2.52      173  |   -1.85 2950 |   -0.67 2288 |  -13.01 2518 |  SIUE
2824  Venla Ulander             =  -2.53      249  |   -2.02 3017 |   -0.51 2135 |  -10.84 2377 |  North Ala.
2825  Taylor Swanson            =  -2.53      221  |   -2.63 3153 |   +0.09 1538 |  -20.27 2852 |  UC Riverside
2826  London Harris             =  -2.53      167  |   -1.48 2759 |   -1.05 2623 |  -17.62 2730 |  North Dakota
2827  MADDIE.PENNEY             =  -2.53      307  |   -1.50 2770 |   -1.03 2614 |  -18.59 2770 |  UT Martin
2828  Teniesha Clarke           =  -2.54      219  |   -1.05 2490 |   -1.49 2863 |  -15.30 2632 |  Akron
2829  Celina Vilcinskas         =  -2.54      220  |   -2.19 3072 |   -0.35 1975 |  -27.40 3074 |  Charleston So.
2830  Summer Davis              =  -2.54      315  |   -1.80 2932 |   -0.75 2352 |  -23.65 2967 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Kamryn Wilson             =  -2.54      316  |   -0.95 2409 |   -1.60 2903 |   -7.76 2181 |  Lamar University
2832  Jordyn Coleman            =  -2.55      119  |   -1.37 2698 |   -1.18 2699 |  -20.56 2862 |  Delaware
2833  Kailee Bransford          =  -2.55      169  |   -1.69 2865 |   -0.86 2475 |  -19.29 2813 |  Akron
2834  Kalise Hill               =  -2.55      278  |   -0.61 2135 |   -1.95 3025 |  -22.79 2942 |  UMES
2835  Natiah Nelson             =  -2.56      248  |   -1.65 2842 |   -0.91 2521 |   -7.17 2125 |  Toledo
2836  CC Quigley                =  -2.56      123  |   -2.16 3063 |   -0.40 2024 |  -21.66 2897 |  Lipscomb
2837  Remy Hearn                =  -2.56      195  |   -1.71 2883 |   -0.85 2453 |  -26.71 3059 |  Houston Christian
2838  Avery Kelley              =  -2.56      353  |   -0.85 2333 |   -1.71 2940 |  -19.89 2842 |  Evansville
2839  Tanavia Turpin            =  -2.56      322  |   -2.23 3083 |   -0.33 1954 |  -13.71 2550 |  New Haven
2840  Anise Geiger              =  -2.57      188  |   -0.08 1648 |   -2.48 3145 |  -34.22 3163 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Kyla Hayes                =  -2.57      269  |   -0.27 1834 |   -2.30 3122 |   -3.11 1778 |  St. Bonaventure
2842  Amaris Timmons            =  -2.57      123  |   -1.58 2803 |   -1.00 2580 |  -14.14 2573 |  Purdue Fort Wayne
2843  Olivia Hilliard           =  -2.57      212  |   -1.22 2623 |   -1.35 2798 |   -7.75 2179 |  East Carolina
2844  Nandinkhusel Nyamjav      =  -2.58      351  |   +0.37 1258 |   -2.95 3194 |  -18.67 2779 |  Tennessee St.
2845  Arissa Jenkins            =  -2.58      100  |   -1.29 2657 |   -1.29 2770 |  -23.80 2973 |  Kennesaw St.
2846  Janavia Gage              =  -2.58      154  |   -2.08 3035 |   -0.51 2133 |  -12.71 2504 |  Charlotte
2847  Kailani Merrell           =  -2.58      147  |   -1.97 2997 |   -0.61 2229 |   -8.72 2240 |  George Mason
2848  Lina Fimbo                =  -2.58      318  |   -1.19 2599 |   -1.39 2817 |  -19.60 2828 |  UTRGV
2849  Kayten Donley             =  -2.59      450  |   -0.38 1938 |   -2.20 3096 |  -14.57 2596 |  Oral Roberts
2850  Ophelia Powell            =  -2.59      118  |   -0.98 2434 |   -1.61 2905 |  -24.81 3007 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Sydney Piekny             =  -2.60      231  |   -0.79 2294 |   -1.80 2980 |  -17.11 2712 |  North Dakota
2852  Kate Donovan              =  -2.60      229  |   -1.62 2821 |   -0.98 2564 |   -5.07 1963 |  NJIT
2853  Teagan Colvin             =  -2.60      377  |   -1.19 2593 |   -1.41 2824 |  -20.69 2867 |  Portland St.
2854  Kellyn Hunter             =  -2.60      185  |   -1.42 2730 |   -1.19 2707 |  -25.32 3016 |  Bellarmine
2855  Delora Pricop             =  -2.61      117  |   -0.67 2190 |   -1.93 3020 |  -34.69 3169 |  Northwestern St.
2856  Sumer Lee                 =  -2.62      254  |   -1.79 2928 |   -0.82 2428 |  -18.77 2789 |  Cal Poly
2857  Arene Iyekekpolor         =  -2.62      160  |   -1.00 2443 |   -1.62 2911 |  -37.04 3183 |  Alcorn
2858  Mireia Mustaros           =  -2.62      340  |   -1.61 2815 |   -1.01 2598 |  -22.82 2944 |  Evansville
2859  Taylor Johnson            =  -2.62      149  |   -1.67 2855 |   -0.95 2544 |  -28.03 3086 |  Central Mich.
2860  Candela Garcia-Escribano  =  -2.62      398  |   -2.62 3152 |   -0.00 1634 |  -17.77 2738 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Yasmine Djibril           =  -2.62      317  |   -2.07 3033 |   -0.55 2178 |  -11.00 2401 |  Canisius
2862  Deniya Thornton           =  -2.63      248  |   -2.37 3112 |   -0.26 1898 |  -35.42 3172 |  Southern U.
2863  Marley Jeffers            =  -2.64      236  |   -2.89 3177 |   +0.25 1360 |  -26.88 3064 |  UMES
2864  Tyra Taylor               =  -2.64      282  |   -1.23 2625 |   -1.41 2822 |  -18.39 2759 |  Ark.-Pine Bluff
2865  Layke Fields              =  -2.64      170  |   -2.92 3179 |   +0.29 1321 |  -13.05 2519 |  Mercyhurst
2866  Peyton Dincher            =  -2.64      133  |   -1.64 2832 |   -1.01 2595 |  -27.56 3078 |  Le Moyne
2867  Sidney Smith              =  -2.66      179  |   -0.51 2045 |   -2.15 3079 |  -11.58 2439 |  Elon
2868  Tre'Miyah Berry           =  -2.66      174  |   -1.49 2761 |   -1.18 2697 |  -21.47 2891 |  UNC Asheville
2869  Tove Caesar               =  -2.66      313  |   -0.61 2140 |   -2.05 3049 |  -17.79 2740 |  Houston Christian
2870  Jolie Mantz               =  -2.66      238  |   -2.33 3104 |   -0.33 1947 |  -19.66 2831 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Avery Blue                =  -2.67      145  |   -2.05 3028 |   -0.61 2236 |  -36.73 3182 |  Wagner
2872  Kyori Lloyd               =  -2.67      131  |   -1.92 2977 |   -0.75 2354 |  -25.54 3024 |  UC Riverside
2873  Madeline Gibbs            =  -2.67      185  |   -1.49 2764 |   -1.18 2704 |   -3.93 1851 |  Eastern Wash.
2874  Anistan Leu               =  -2.67      217  |   -2.18 3070 |   -0.49 2122 |  -18.74 2785 |  Omaha
2875  Kyleigh Brown             =  -2.69      393  |   -0.26 1820 |   -2.42 3138 |  -20.37 2855 |  Portland St.
2876  Alexis Davis              =  -2.69      278  |   -1.71 2879 |   -0.98 2570 |  -21.86 2906 |  Norfolk St.
2877  Savannah Rowland          =  -2.69      171  |   -1.94 2981 |   -0.75 2353 |  -33.32 3150 |  Bellarmine
2878  Maryan Eniafe             =  -2.69       99  |   -1.72 2891 |   -0.97 2557 |  -22.04 2912 |  Colgate
2879  Julia Webster             =  -2.69      283  |   -1.74 2898 |   -0.95 2546 |  -23.90 2982 |  Stonehill
2880  Grace Okih                =  -2.69      177  |   -1.00 2442 |   -1.70 2937 |  -26.45 3050 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Safiyah Sugapong          =  -2.70      105  |   -1.99 3004 |   -0.70 2308 |  -25.70 3030 |  Denver
2882  Alexa Washington          =  -2.70      283  |   -1.80 2931 |   -0.90 2513 |  -10.23 2335 |  North Florida
2883  Kenedie Haruna            =  -2.70      243  |   -1.12 2547 |   -1.58 2897 |  -19.91 2844 |  Niagara
2884  Maya Anderson             =  -2.70      261  |   -1.80 2934 |   -0.90 2514 |  -12.13 2470 |  Detroit Mercy
2885  Yasmeen Brightwell        =  -2.70      139  |   -0.97 2426 |   -1.73 2951 |  -26.44 3047 |  Presbyterian
2886  Lihi Azouri               =  -2.70      211  |   -0.42 1971 |   -2.28 3118 |  -19.23 2806 |  Saint Mary's (CA)
2887  Isys Dunphy               =  -2.71      139  |   -1.57 2800 |   -1.14 2677 |  -24.80 3006 |  Central Conn. St.
2888  Taziya Harris             =  -2.71      194  |   -1.40 2719 |   -1.31 2781 |  -26.28 3043 |  Alabama A&M
2889  Shun'teria Anumele        =  -2.71      144  |   -1.79 2927 |   -0.92 2531 |  -29.31 3108 |  Alabama A&M
2890  Ava Sollenne              =  -2.71      185  |   -0.69 2205 |   -2.03 3044 |  -14.06 2568 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Dylande Innocent          =  -2.72      145  |   -0.80 2299 |   -1.91 3015 |  -25.08 3011 |  Presbyterian
2892  Cristen Carter            =  -2.72      246  |   -1.91 2972 |   -0.81 2415 |  -22.06 2914 |  Penn St.
2893  Kara Bartels              =  -2.72      235  |   -2.33 3100 |   -0.39 2019 |  -26.21 3041 |  Central Mich.
2894  London Gamble             =  -2.73      251  |   -1.94 2980 |   -0.79 2396 |  -19.62 2829 |  UC Riverside
2895  Aaliyah Broadus           =  -2.73      175  |   -1.69 2868 |   -1.04 2618 |  -10.66 2362 |  Wichita St.
2896  Leah Middleton            =  -2.75      442  |   -1.04 2480 |   -1.71 2943 |  -10.33 2343 |  NIU
2897  Raven LeXander            =  -2.75      183  |   -2.02 3015 |   -0.74 2339 |  -22.05 2913 |  Stetson
2898  Bella Edwards             =  -2.76      115  |   -1.01 2456 |   -1.75 2954 |  -20.44 2858 |  Kansas City
2899  Shaniyah McCarthy         =  -2.76      152  |   -0.58 2113 |   -2.18 3087 |  -27.33 3072 |  Florida A&M
2900  Liana Salamone            =  -2.77      343  |   -1.68 2858 |   -1.10 2652 |  -16.99 2705 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Mercy Lasu                =  -2.78      145  |   -1.67 2853 |   -1.11 2659 |  -34.00 3160 |  Morgan St.
2902  Anaja Hall                =  -2.78      118  |   -2.06 3029 |   -0.71 2323 |  -47.31 3216 |  Southern U.
2903  Jahzara Leamon            =  -2.78      157  |   -1.79 2925 |   -0.99 2576 |  -34.51 3166 |  Morgan St.
2904  Kaelyn Flowers            =  -2.78      360  |   -0.69 2208 |   -2.08 3057 |  -15.67 2646 |  Kennesaw St.
2905  Zala Srot                 =  -2.78      239  |   -1.54 2790 |   -1.24 2743 |   -9.02 2256 |  Fordham
2906  Naima Diawara             =  -2.79      309  |   -1.19 2597 |   -1.59 2900 |   -9.92 2305 |  Detroit Mercy
2907  Breayah Jefferson         =  -2.79      163  |   -1.36 2690 |   -1.43 2833 |  -30.03 3116 |  Morehead St.
2908  Neta Mayshar              =  -2.79      138  |   -1.50 2774 |   -1.28 2767 |  -10.77 2367 |  Vermont
2909  Krystal Haddock           =  -2.79      227  |   -1.96 2990 |   -0.83 2430 |  -22.31 2926 |  Presbyterian
2910  Sydney Pettis             =  -2.80      120  |   -1.75 2912 |   -1.05 2620 |  -41.94 3206 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Tocarra Johnson           =  -2.82      146  |   -1.99 3005 |   -0.82 2427 |  -16.70 2688 |  Winthrop
2912  Aaliyah Baldwin           =  -2.82      350  |   -2.07 3032 |   -0.75 2362 |  -18.00 2746 |  Georgia St.
2913  Mya Mayberry              =  -2.82      133  |   -1.31 2665 |   -1.52 2873 |  -21.23 2882 |  North Florida
2914  Jadaya Branch             =  -2.83      367  |   -1.15 2571 |   -1.67 2930 |  -23.83 2978 |  LSU New Orleans
2915  Lila Posthuma             =  -2.83      275  |   -0.60 2134 |   -2.22 3103 |   -9.75 2295 |  Bradley
2916  Alexiz Graise             =  -2.83      114  |   -2.05 3027 |   -0.78 2392 |  -35.05 3170 |  Morgan St.
2917  Corynne Hauser            =  -2.83      156  |   -0.99 2438 |   -1.84 2994 |  -18.63 2774 |  Kent St.
2918  Dariasia Pitts            =  -2.83      231  |   -2.36 3110 |   -0.48 2113 |  -19.95 2845 |  UNC Asheville
2919  Jasmine Felton            =  -2.83      459  |   -0.84 2326 |   -1.99 3033 |  -16.77 2693 |  Campbell
2920  Kambili Nelson            =  -2.84      168  |   -1.51 2776 |   -1.33 2786 |  -27.92 3082 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Ebony Taylor-Smith        =  -2.84      269  |   -0.59 2124 |   -2.24 3112 |  -19.91 2843 |  Long Beach St.
2922  Lillian Merow             =  -2.85      145  |   -0.63 2153 |   -2.22 3099 |  -30.60 3120 |  Southeastern La.
2923  Riley Rismiller           =  -2.86      258  |   -1.07 2503 |   -1.79 2972 |  -22.17 2919 |  Kent St.
2924  Aloni Oliver              =  -2.86      159  |   -0.63 2156 |   -2.22 3102 |  -24.62 2999 |  CSU Bakersfield
2925  Carlota Rey Martinez      =  -2.86      156  |   -1.92 2975 |   -0.95 2541 |  -15.21 2626 |  Bradley
2926  Anja Bukvic               =  -2.88      171  |   -1.03 2476 |   -1.85 2996 |  -10.54 2357 |  Northeastern
2927  Haley Poser               =  -2.88      285  |   -1.10 2525 |   -1.79 2969 |  -16.23 2670 |  Lafayette
2928  Peyton Wohlford           =  -2.89      179  |   -1.36 2694 |   -1.52 2874 |  -22.25 2924 |  Wyoming
2929  Lily Ba                   =  -2.89      108  |   -1.74 2906 |   -1.15 2685 |  -21.30 2885 |  Wichita St.
2930  Kayla Lindsey             =  -2.90      283  |   -2.13 3054 |   -0.76 2375 |  -15.47 2638 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Amber Howard              =  -2.90      255  |   -1.31 2667 |   -1.59 2899 |  -23.18 2950 |  Coppin St.
2932  Hailey Buckman            =  -2.90      376  |   -0.84 2324 |   -2.06 3054 |  -20.54 2861 |  Southeast Mo. St.
2933  Grace Lanier              =  -2.90      425  |   -1.01 2460 |   -1.89 3010 |  -16.75 2690 |  Georgia St.
2934  Ella Pelletier            =  -2.91      378  |   -1.20 2602 |   -1.71 2942 |  -21.96 2908 |  Stonehill
2935  Mireia Jurado             =  -2.91      234  |   -1.20 2606 |   -1.71 2941 |  -14.67 2607 |  Loyola Chicago
2936  Aretha Linger             =  -2.91      275  |   -1.37 2702 |   -1.54 2877 |  -20.81 2869 |  Presbyterian
2937  Londyn Walker             =  -2.91      276  |   -2.49 3132 |   -0.42 2056 |  -17.15 2715 |  Alabama St.
2938  Ebere Egbirika            =  -2.92      191  |   -1.70 2876 |   -1.22 2728 |  -25.69 3029 |  Saint Peter's
2939  Oliwia Pelka              =  -2.93      302  |   -1.04 2485 |   -1.89 3012 |  -15.75 2647 |  Eastern Mich.
2940  Dallas Pierce             =  -2.94      106  |   -1.94 2982 |   -1.00 2584 |  -33.41 3152 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jayla Koser               =  -2.94      316  |   -2.16 3064 |   -0.78 2389 |  -24.52 2995 |  Mount St. Mary's
2942  Emilie Sorensen           =  -2.95      383  |   -1.98 3001 |   -0.97 2556 |  -11.16 2414 |  NIU
2943  Dekyra Mitchell           =  -2.95      189  |   -1.16 2577 |   -1.79 2973 |  -39.92 3201 |  Alcorn
2944  Gianna Ericksen           =  -2.95      253  |   -1.71 2888 |   -1.24 2745 |  -29.74 3112 |  LSU New Orleans
2945  Keanna Coburn             =  -2.96      176  |   -1.68 2863 |   -1.27 2760 |  -28.57 3097 |  Mississippi Val.
2946  Da'Naya Ross              =  -2.96      389  |   -0.06 1625 |   -2.90 3191 |  -24.37 2990 |  Grambling
2947  Caroline Eaglin           =  -2.96      225  |   -2.06 3030 |   -0.90 2506 |  -26.46 3052 |  Northern Ky.
2948  Raegan Starks             =  -2.96      318  |   -1.42 2732 |   -1.54 2879 |  -18.58 2769 |  Tennessee St.
2949  Kendal Moxey              =  -2.96      311  |   -0.56 2091 |   -2.41 3135 |  -19.75 2836 |  Le Moyne
2950  Morgan Boyd               =  -2.97      166  |   -0.26 1815 |   -2.71 3176 |  -21.95 2907 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Erin Henry                =  -2.97      314  |   -2.16 3062 |   -0.81 2419 |  -16.28 2671 |  ULM
2952  Nyah Hardy                =  -2.97      167  |   -1.98 2999 |   -0.99 2579 |  -24.59 2998 |  Eastern Ill.
2953  Mikayla Taborn            =  -2.98      188  |   -2.23 3084 |   -0.75 2351 |  -22.37 2927 |  Campbell
2954  Alexis Swillis            =  -2.98      340  |   -1.47 2754 |   -1.51 2872 |  -13.30 2533 |  Nevada
2955  Alecia Doyle              =  -2.99      268  |   -2.12 3046 |   -0.87 2482 |  -12.53 2490 |  NIU
2956  Ashley Buragas            =  -2.99      310  |   -2.01 3013 |   -0.98 2568 |  -18.95 2794 |  Le Moyne
2957  Armanda Sindalawa         =  -2.99      280  |   -2.09 3039 |   -0.90 2518 |   -8.32 2220 |  UTEP
2958  Braelynn Barnett          =  -3.01      140  |   -1.79 2930 |   -1.21 2725 |  -12.75 2506 |  San Diego
2959  Indiya Bowen              =  -3.01      369  |   -1.18 2586 |   -1.83 2989 |  -17.53 2726 |  Ark.-Pine Bluff
2960  Lily Espelet              =  -3.01      310  |   -0.87 2353 |   -2.13 3069 |  -18.98 2796 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Giselle Dogan             =  -3.01      142  |   -1.20 2603 |   -1.81 2984 |  -19.35 2817 |  SIUE
2962  Ruzgar Christina Boyle    =  -3.01      136  |   -2.15 3061 |   -0.86 2467 |  -18.53 2765 |  Manhattan
2963  Dru Carlton               =  -3.01      348  |   +0.18 1392 |   -3.19 3206 |  -26.46 3053 |  Morgan St.
2964  Nikki Stanic              =  -3.01      227  |   -1.17 2578 |   -1.85 2997 |  -17.58 2728 |  Houston Christian
2965  Julieta Ceja              =  -3.01      449  |   -3.16 3199 |   +0.14 1481 |  -17.53 2727 |  South Alabama
2966  Mariah Jones              =  -3.02      183  |   -1.13 2554 |   -1.90 3013 |  -31.75 3135 |  Delaware St.
2967  Tyler Jones               =  -3.03      246  |   -1.46 2749 |   -1.56 2890 |  -25.56 3027 |  UT Martin
2968  Kendall Dykstra           =  -3.03      235  |   -0.82 2310 |   -2.21 3098 |  -19.31 2814 |  Utah Tech
2969  Camryn Golston            =  -3.04      360  |   -0.55 2088 |   -2.48 3147 |  -19.45 2822 |  South Alabama
2970  Allia von Schlegell       =  -3.04      410  |   -0.95 2415 |   -2.09 3058 |  -13.31 2534 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Regan Juenemann           =  -3.04      104  |   -1.90 2966 |   -1.15 2683 |  -30.20 3117 |  Omaha
2972  Olivia Smith              =  -3.04      422  |   -0.80 2298 |   -2.24 3111 |  -18.56 2767 |  UT Martin
2973  Selenay Tanik             =  -3.05      354  |   -0.86 2343 |   -2.18 3088 |  -23.24 2953 |  Charleston So.
2974  Kayla Hopson              =  -3.05      298  |   -1.31 2664 |   -1.74 2953 |  -12.84 2511 |  Quinnipiac
2975  Noemi Arvai               =  -3.05      297  |   -1.63 2830 |   -1.42 2828 |  -22.43 2929 |  Long Beach St.
2976  Solene Jackson            =  -3.08      177  |   -2.02 3019 |   -1.06 2630 |  -16.61 2686 |  Jacksonville St.
2977  Sara Basaran              =  -3.08      325  |   -1.30 2663 |   -1.78 2966 |  -24.89 3009 |  Northern Ky.
2978  Lakresha Edwards          =  -3.09      376  |   -2.18 3071 |   -0.91 2522 |   -3.00 1772 |  Fordham
2979  Kristen Kelly             =  -3.10      383  |   -1.50 2768 |   -1.60 2904 |  -22.20 2920 |  Merrimack
2980  Sophia Georgiades         =  -3.10      349  |   -1.68 2862 |   -1.42 2826 |  -10.35 2346 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Kailey Kalet              =  -3.10      213  |   -1.00 2450 |   -2.10 3062 |  -14.25 2578 |  Loyola Maryland
2982  Yazmin Edwards            =  -3.11      174  |   -2.72 3166 |   -0.39 2014 |  -13.49 2541 |  UMass Lowell
2983  Jamaria Freeman           =  -3.11      323  |   -2.30 3094 |   -0.81 2416 |  -17.73 2733 |  UNC Asheville
2984  Simone Lewis              =  -3.11      161  |   -2.46 3130 |   -0.65 2267 |  -18.74 2786 |  Holy Cross
2985  Kayla Martin              =  -3.12      273  |   -2.74 3168 |   -0.37 2001 |  -22.76 2941 |  Gardner-Webb
2986  Abby Price                =  -3.12      249  |   -1.69 2870 |   -1.43 2836 |  -19.88 2841 |  Maine
2987  Molly Masingale           =  -3.12      287  |   -1.75 2910 |   -1.37 2812 |  -14.10 2570 |  Wofford
2988  Keelie Kronberger         =  -3.13      289  |   -0.99 2441 |   -2.14 3070 |  -17.50 2724 |  Oral Roberts
2989  Nisaa Muhammad            =  -3.14      214  |   -2.68 3159 |   -0.46 2099 |  -10.89 2384 |  UT Arlington
2990  Megan Sias                =  -3.15      304  |   -1.04 2481 |   -2.11 3064 |  -26.64 3057 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Elena Bertrand            =  -3.15      206  |   -2.42 3121 |   -0.73 2336 |  -18.20 2755 |  Lipscomb
2992  Aunyai' Deere             =  -3.16      304  |   -1.23 2627 |   -1.93 3018 |  -23.77 2972 |  Chicago St.
2993  Merit Innocent            =  -3.16      348  |   -1.08 2515 |   -2.08 3056 |  -26.87 3063 |  Morgan St.
2994  Eli Clark                 =  -3.16      367  |   -1.71 2880 |   -1.45 2844 |  -18.63 2773 |  Le Moyne
2995  Eryn McKinzie             =  -3.16      289  |   -1.69 2867 |   -1.47 2857 |  -24.20 2988 |  Southeastern La.
2996  Yar Manyiel               =  -3.17      179  |   -2.66 3157 |   -0.50 2130 |  -24.15 2984 |  Southeast Mo. St.
2997  Lanae Riley               =  -3.17      330  |   -0.64 2163 |   -2.52 3151 |  -22.23 2922 |  Morehead St.
2998  Kayla Sullivan            =  -3.17      152  |   -1.55 2796 |   -1.62 2907 |  -23.74 2971 |  Kennesaw St.
2999  Amaya Shaw                =  -3.18      253  |   -1.37 2696 |   -1.81 2982 |  -21.29 2884 |  UNC Asheville
3000  Madison Bush-Lewis        =  -3.19      348  |   -3.50 3214 |   +0.32 1288 |  -10.71 2365 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Sydney Thomas             =  -3.19      100  |   -0.92 2383 |   -2.27 3117 |  -43.78 3214 |  Prairie View
3002  Stella Sgro               =  -3.20      151  |   -2.13 3053 |   -1.07 2632 |  -38.34 3194 |  Wagner
3003  Kaylynn Janes             =  -3.20      191  |   -3.00 3186 |   -0.20 1847 |  -19.82 2839 |  UNI
3004  Daniella Matus            =  -3.20      165  |   -1.17 2580 |   -2.03 3046 |  -17.90 2744 |  Delaware
3005  Aliza Murray              =  -3.20      156  |   -2.42 3120 |   -0.79 2400 |  -30.30 3119 |  UMES
3006  Paula Acin                =  -3.21      168  |   -3.05 3190 |   -0.16 1796 |  -11.62 2442 |  FIU
3007  Breana Delaney            =  -3.21      304  |   -2.02 3020 |   -1.19 2710 |  -24.43 2991 |  Stonehill
3008  Maya McCorkle             =  -3.22      371  |   -2.40 3116 |   -0.82 2421 |  -26.90 3067 |  Delaware St.
3009  Natalie Barnes            =  -3.23      246  |   -1.63 2828 |   -1.60 2902 |  -16.76 2691 |  Samford
3010  Ella Wedin                =  -3.23      204  |   -1.78 2920 |   -1.45 2846 |  -22.49 2932 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Nicora Patrick            =  -3.23      164  |   -1.81 2935 |   -1.43 2832 |  -23.88 2980 |  Central Conn. St.
3012  Shania Nichols            =  -3.26      182  |   -1.43 2737 |   -1.83 2987 |  -18.65 2777 |  Kennesaw St.
3013  Talia Harris              =  -3.27      342  |   -1.09 2522 |   -2.18 3085 |  -22.15 2918 |  Kent St.
3014  Jailynn Clayton           =  -3.28      288  |   -2.61 3150 |   -0.67 2286 |  -23.81 2974 |  UMES
3015  Olivia Alvarez            =  -3.28      421  |   -2.00 3008 |   -1.28 2765 |  -13.79 2555 |  Maine
3016  JADORE.HAYES.HAYES        =  -3.28      319  |   -1.08 2517 |   -2.20 3095 |  -14.73 2611 |  South Carolina St.
3017  Iva Medugorac             =  -3.29      367  |   -1.81 2936 |   -1.48 2860 |  -24.05 2983 |  Charleston So.
3018  Aliyah Collins            =  -3.30      361  |   -1.02 2464 |   -2.28 3121 |  -21.83 2905 |  Southeastern La.
3019  Kate Allard               =  -3.30      376  |   -0.54 2081 |   -2.76 3183 |   -9.91 2304 |  Boston U.
3020  Phoena Dadson             =  -3.30      137  |   -1.83 2939 |   -1.47 2856 |  -32.09 3139 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Lena Most                 =  -3.31      135  |   -0.91 2379 |   -2.39 3133 |  -28.33 3092 |  Cal Poly
3022  Naiya Carney              =  -3.31      248  |   -3.23 3202 |   -0.08 1727 |  -22.94 2946 |  A&M-Corpus Christi
3023  Zaria Hurston             =  -3.32      246  |   -2.20 3077 |   -1.11 2664 |  -38.96 3198 |  Southern U.
3024  Molly Corcoran            =  -3.33      114  |   -0.84 2327 |   -2.48 3146 |  -25.27 3014 |  Colgate
3025  Laila Hankerson           =  -3.33      241  |   -2.13 3049 |   -1.20 2715 |  -16.46 2676 |  Colgate
3026  Kenadi Banks              =  -3.33      138  |   -1.39 2715 |   -1.95 3022 |  -42.88 3208 |  N.C. Central
3027  Janiya Murphy             =  -3.34      181  |   -1.90 2965 |   -1.45 2841 |  -34.14 3161 |  Prairie View
3028  Joy Osigwe                =  -3.35      135  |   -1.18 2590 |   -2.17 3083 |  -20.97 2875 |  Fordham
3029  Clara Glad                =  -3.36      442  |   -1.99 3002 |   -1.37 2810 |  -19.25 2809 |  Eastern Ill.
3030  Karmen McDuffie           =  -3.38      105  |   -1.71 2885 |   -1.66 2926 |  -40.83 3204 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Laynee Torres-Kahapea     =  -3.38      345  |   -1.36 2689 |   -2.02 3041 |  -21.80 2901 |  Portland St.
3032  Praise Matthews           =  -3.39      147  |   -2.39 3115 |   -1.00 2586 |  -28.55 3094 |  Le Moyne
3033  Lenora Nkangwen           =  -3.39      196  |   -2.59 3147 |   -0.80 2409 |  -30.70 3121 |  Mount St. Mary's
3034  Kendal Robinson           =  -3.40      200  |   -1.50 2772 |   -1.89 3011 |  -10.34 2345 |  Wichita St.
3035  Bailey Burns              =  -3.40      190  |   -2.41 3119 |   -0.98 2572 |  -43.61 3213 |  Texas Southern
3036  Hillary Offing            =  -3.40      181  |   -1.58 2804 |   -1.82 2986 |  -19.96 2846 |  Valparaiso
3037  Katie Leonard             =  -3.42      259  |   -1.61 2818 |   -1.80 2979 |  -14.54 2593 |  Cornell
3038  Natalie Huff              =  -3.42      315  |   -1.28 2648 |   -2.14 3074 |  -23.21 2951 |  Southeastern La.
3039  Kennedy Coles             =  -3.42      188  |   -1.85 2954 |   -1.57 2893 |  -28.39 3093 |  Niagara
3040  Emma Dasovich             =  -3.44      268  |   -1.64 2834 |   -1.80 2975 |  -24.16 2986 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Corniya Clay              =  -3.44      253  |   -1.73 2896 |   -1.71 2939 |  -14.84 2616 |  Canisius
3042  Chloe Sisco               =  -3.45      214  |   -2.43 3124 |   -1.02 2604 |  -27.57 3080 |  Chicago St.
3043  Nyaluak Dak               =  -3.46      194  |   -1.23 2624 |   -2.23 3107 |  -22.60 2936 |  Omaha
3044  Ahmani Klabunde           =  -3.49      271  |   -0.77 2274 |   -2.72 3177 |  -14.53 2592 |  Queens (NC)
3045  Olivia Austin             =  -3.49      303  |   -3.08 3191 |   -0.41 2043 |  -12.66 2499 |  Dartmouth
3046  Sophie Chard Peloquin     =  -3.50      123  |   -0.92 2380 |   -2.59 3160 |  -32.89 3147 |  UT Martin
3047  Annika Corcoran           =  -3.51      193  |   -2.75 3170 |   -0.75 2364 |  -13.74 2553 |  Cleveland St.
3048  Mimi Lazarevic            =  -3.51      143  |   -0.46 1999 |   -3.04 3201 |  -28.61 3099 |  UT Martin
3049  Nina Višnjevac            =  -3.51      212  |   -0.37 1928 |   -3.14 3204 |  -19.26 2810 |  American
3050  Nahia Esnaola             =  -3.52      193  |   -1.64 2835 |   -1.88 3005 |  -36.53 3179 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Ava Smith                 =  -3.53      303  |   -1.73 2893 |   -1.80 2976 |  -17.59 2729 |  Utah Tech
3052  Zoe Newland               =  -3.54      320  |   -1.89 2961 |   -1.65 2919 |  -22.25 2925 |  Southeast Mo. St.
3053  Maren McKenna             =  -3.54      119  |   -2.17 3066 |   -1.37 2811 |  -21.81 2903 |  Utah Valley
3054  Jade Brown                =  -3.55      245  |   -3.25 3206 |   -0.29 1923 |  -19.67 2832 |  Omaha
3055  Taylor Donaldson          =  -3.55      309  |   -1.38 2709 |   -2.17 3081 |  -20.61 2863 |  Wyoming
3056  Marianah Achol            =  -3.57      266  |   -1.91 2973 |   -1.65 2921 |  -37.53 3188 |  Texas Southern
3057  Rylan Buschell            =  -3.57      257  |   -2.97 3185 |   -0.60 2218 |  -28.55 3095 |  Central Mich.
3058  Cassidy Gladney           =  -3.57      281  |   -1.59 2807 |   -1.98 3032 |  -22.93 2945 |  Jackson St.
3059  Asia Keels                =  -3.58      365  |   -2.13 3052 |   -1.45 2842 |  -23.52 2958 |  Norfolk St.
3060  Izabella Asp              =  -3.58      174  |   -0.95 2408 |   -2.63 3168 |  -14.69 2609 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Ella Meabon               =  -3.59      307  |   -2.40 3117 |   -1.18 2706 |  -14.48 2588 |  Colgate
3062  Amy Pateman               =  -3.59      124  |   -1.74 2901 |   -1.85 2999 |  -30.87 3123 |  UC Riverside
3063  Danaeja Romero- Ah Sam    =  -3.60      286  |   -1.32 2674 |   -2.28 3119 |  -24.56 2996 |  Georgia St.
3064  Cadence Johnson           =  -3.60      159  |   -2.43 3126 |   -1.17 2693 |  -21.73 2899 |  UAlbany
3065  Payton Miller             =  -3.62      357  |   -2.11 3045 |   -1.50 2869 |  -19.12 2804 |  Northwestern St.
3066  Kristen Johnson           =  -3.62      236  |   -1.55 2797 |   -2.07 3055 |  -22.69 2939 |  Florida A&M
3067  Triniti Ralston           =  -3.62      285  |   -2.33 3105 |   -1.29 2771 |  -26.61 3055 |  Bellarmine
3068  Janae Tyler               =  -3.63      177  |   -1.53 2785 |   -2.10 3060 |  -27.96 3085 |  Kent St.
3069  Dezuray McGill            =  -3.63      225  |   -2.25 3088 |   -1.37 2813 |  -16.05 2661 |  North Florida
3070  Katarina Veljovic         =  -3.63      274  |   -1.96 2987 |   -1.67 2931 |  -26.70 3058 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Vanessa Wimberly          =  -3.64      294  |   -1.98 3000 |   -1.66 2925 |  -23.82 2975 |  Alabama A&M
3072  Michaela Bogans           =  -3.64      327  |   -3.20 3201 |   -0.45 2080 |  -34.35 3165 |  Texas Southern
3073  Dessirae Ulmer            =  -3.65      158  |   -1.99 3006 |   -1.65 2920 |  -29.90 3114 |  Cal Poly
3074  Caitlin Lord              =  -3.65      107  |   -2.19 3073 |   -1.46 2852 |  -37.09 3186 |  A&M-Corpus Christi
3075  DeAvion Wilson            =  -3.65      343  |   -1.73 2895 |   -1.92 3017 |  -33.50 3153 |  Texas Southern
3076  Kailyn Berry              =  -3.66      279  |   -1.64 2833 |   -2.02 3042 |  -22.64 2938 |  Long Beach St.
3077  Sidney Skrobot            =  -3.67      147  |   -3.15 3198 |   -0.52 2150 |  -26.18 3040 |  Western Ill.
3078  Faye Williams             =  -3.69      253  |   -2.61 3151 |   -1.08 2638 |  -26.13 3037 |  Southeast Mo. St.
3079  Ixana Winters             =  -3.69      390  |   -1.64 2837 |   -2.05 3050 |  -25.55 3026 |  Mississippi Val.
3080  Janessa Williams          =  -3.70      342  |   -1.74 2900 |   -1.96 3027 |  -17.12 2713 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Sierra Chambers           =  -3.72      385  |   -1.84 2945 |   -1.88 3006 |  -12.07 2467 |  Nevada
3082  Sana'a Garrett            =  -3.72      305  |   -1.50 2771 |   -2.22 3101 |  -24.64 3001 |  Norfolk St.
3083  Sophia Zufelt             =  -3.73      287  |   -1.55 2792 |   -2.18 3089 |  -18.80 2790 |  Utah Tech
3084  Asia Wilson               =  -3.74      325  |   -1.23 2629 |   -2.51 3149 |  -14.47 2587 |  Buffalo
3085  Jaida Helm                =  -3.74      281  |   -1.20 2609 |   -2.54 3153 |  -30.26 3118 |  Delaware St.
3086  Alana Shields             =  -3.75      199  |   -1.69 2869 |   -2.06 3052 |  -37.70 3192 |  Prairie View
3087  Demya Porter              =  -3.75      219  |   -2.26 3089 |   -1.49 2868 |  -37.60 3191 |  Southern U.
3088  Briana Young              =  -3.75      198  |   -2.23 3082 |   -1.53 2876 |  -19.07 2800 |  Buffalo
3089  Lauren Nelson             =  -3.75      222  |   -1.74 2902 |   -2.01 3038 |  -42.58 3207 |  Alcorn
3090  Reese Roggenburk          =  -3.77      262  |   -2.65 3155 |   -1.12 2670 |  -26.42 3046 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Mackenzie Joseph          =  -3.77      169  |   -2.09 3038 |   -1.68 2933 |  -34.22 3164 |  LSU New Orleans
3092  TRINITY.BUTLER            =  -3.78      272  |   -2.22 3081 |   -1.56 2889 |  -16.04 2659 |  South Carolina St.
3093  Laura Ring                =  -3.79      258  |   -1.67 2856 |   -2.11 3065 |  -13.72 2552 |  Manhattan
3094  Sophia Ross               =  -3.79      146  |   -2.57 3143 |   -1.22 2729 |  -27.83 3081 |  UNC Asheville
3095  Princess Anderson         =  -3.80      346  |   -2.15 3057 |   -1.65 2916 |  -27.51 3076 |  Grambling
3096  Persais Williams          =  -3.80      235  |   -2.43 3127 |   -1.36 2806 |  -25.08 3012 |  Florida A&M
3097  Gaia Castelli             =  -3.81      261  |   -1.67 2854 |   -2.14 3073 |  -27.47 3075 |  Northern Ky.
3098  Maja Dilen                =  -3.85      240  |   -1.59 2808 |   -2.26 3115 |  -24.67 3002 |  Wright St.
3099  Nihoa Dunn                =  -3.85      314  |   -0.66 2182 |   -3.19 3205 |  -23.82 2977 |  Portland St.
3100  Annarose Tyre             =  -3.87      440  |   -1.11 2540 |   -2.76 3182 |  -12.62 2495 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Kiyla Fowler              =  -3.87      224  |   -1.51 2779 |   -2.36 3131 |  -28.60 3098 |  Mount St. Mary's
3102  Sarah Hurley              =  -3.87      251  |   -1.68 2864 |   -2.19 3090 |  -13.69 2548 |  Cleveland St.
3103  Noelle Hubert             =  -3.88      364  |   -2.45 3128 |   -1.43 2838 |  -25.61 3028 |  Northern Ky.
3104  Kati Ollilainen           =  -3.88      346  |   -3.13 3195 |   -0.76 2368 |  -19.23 2807 |  Wyoming
3105  Lucia Chico Fernandez     =  -3.91      128  |   -1.73 2892 |   -2.19 3092 |  -36.45 3175 |  Long Beach St.
3106  Lamaria Estridge          =  -3.92      245  |   -1.33 2678 |   -2.59 3161 |  -23.73 2970 |  Saint Peter's
3107  Jade Campbell             =  -3.93      146  |   -1.99 3003 |   -1.94 3021 |  -38.77 3197 |  Niagara
3108  Aaliyah Youngblood        =  -3.95      390  |   -0.28 1837 |   -3.67 3219 |   -8.70 2239 |  Indiana St.
3109  Favour Anyaele            =  -3.95      282  |   -3.33 3208 |   -0.62 2244 |  -22.73 2940 |  Stetson
3110  Bray'ana Miles            =  -3.96      495  |   -2.53 3139 |   -1.43 2834 |  -23.53 2959 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Mia Smith                 =  -3.99      175  |   -1.89 2962 |   -2.10 3061 |  -28.06 3087 |  Lipscomb
3112  Dejah Morris              =  -4.03      219  |   -1.88 2960 |   -2.15 3077 |  -37.58 3189 |  Texas Southern
3113  Blessing Teamer           =  -4.03      179  |   -2.25 3087 |   -1.78 2967 |  -34.63 3167 |  Little Rock
3114  Marina Artero             =  -4.04      436  |   -2.70 3163 |   -1.34 2790 |  -23.66 2968 |  Evansville
3115  Tacko Sy                  =  -4.04      144  |   -1.86 2957 |   -2.18 3086 |  -40.55 3202 |  Bellarmine
3116  Leigha Acoff              =  -4.05      211  |   -1.65 2840 |   -2.40 3134 |  -33.23 3148 |  Bellarmine
3117  Terren Coffil             =  -4.05      387  |   -1.01 2459 |   -3.04 3200 |  -20.70 2868 |  South Alabama
3118  Jordan Jackson            =  -4.06      384  |   -0.56 2100 |   -3.50 3216 |  -18.01 2748 |  Houston Christian
3119  Madison Holden            =  -4.08      350  |   -0.74 2247 |   -3.34 3213 |  -26.03 3033 |  Grambling
3120  Payton Futch              =  -4.09      204  |   -2.14 3055 |   -1.95 3026 |  -26.64 3056 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Samari Taylor             =  -4.09      372  |   -1.85 2952 |   -2.24 3108 |  -27.02 3068 |  Coppin St.
3122  Mazzy O'Brien             =  -4.10      213  |   -2.82 3174 |   -1.28 2766 |  -29.10 3106 |  Chicago St.
3123  Addison Melton            =  -4.13      365  |   -1.39 2712 |   -2.75 3180 |  -20.69 2866 |  Tennessee St.
3124  Violeta Rojas             =  -4.14      279  |   -2.31 3096 |   -1.83 2991 |  -27.12 3070 |  Niagara
3125  Jamie Kent                =  -4.14      374  |   -1.69 2866 |   -2.45 3141 |  -23.33 2955 |  Merrimack
3126  Tajenae Gooden            =  -4.14      350  |   -0.49 2031 |   -3.65 3218 |  -31.16 3125 |  LSU New Orleans
3127  Makayla Legette           =  -4.15      361  |   -2.72 3165 |   -1.43 2835 |  -26.07 3034 |  Gardner-Webb
3128  Rosie Akot                =  -4.15      164  |   -3.23 3203 |   -0.92 2525 |  -31.66 3133 |  Long Beach St.
3129  Leekaya Burke Perryman    =  -4.16      137  |   -1.63 2824 |   -2.53 3152 |  -35.35 3171 |  Omaha
3130  Micah Cooper              =  -4.16      240  |   -1.12 2549 |   -3.04 3199 |  -32.71 3146 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  LaNicia Parker            =  -4.17      326  |   -1.80 2933 |   -2.37 3132 |  -20.97 2876 |  UNC Asheville
3132  Keona McGee               =  -4.19      383  |   -1.57 2801 |   -2.62 3167 |  -25.44 3020 |  Chicago St.
3133  Alana Powell              =  -4.20      398  |   -2.64 3154 |   -1.56 2891 |  -23.82 2976 |  Mount St. Mary's
3134  Mariam Alowonle           =  -4.22      159  |   -2.08 3037 |   -2.14 3071 |  -43.38 3212 |  Grambling
3135  Becca Milon               =  -4.26      289  |   -2.07 3031 |   -2.19 3093 |  -23.39 2957 |  Northwestern St.
3136  Jaela Smith               =  -4.26      233  |   -2.33 3102 |   -1.93 3019 |  -42.91 3209 |  Alcorn
3137  Sylia Vigka               =  -4.27      105  |   -2.12 3047 |   -2.15 3076 |  -50.18 3220 |  Wagner
3138  Taryn Thompson            =  -4.28      241  |   -2.57 3144 |   -1.70 2938 |  -31.81 3136 |  Gardner-Webb
3139  Gabrielle Edo             =  -4.28      241  |   -2.83 3175 |   -1.46 2848 |  -33.96 3159 |  LSU New Orleans
3140  Layla Mapp                =  -4.29      125  |   -1.72 2890 |   -2.56 3156 |  -46.10 3215 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Coumba Keita              =  -4.30      224  |   -3.69 3218 |   -0.61 2227 |  -31.63 3132 |  Bellarmine
3142  Jazlyn Johnson            =  -4.36      127  |   -1.74 2904 |   -2.61 3165 |  -49.86 3219 |  Alcorn
3143  Sille-Liis Mölder         =  -4.36      253  |   -2.22 3078 |   -2.14 3072 |  -23.73 2969 |  A&M-Corpus Christi
3144  Nseije Ortiz              =  -4.36      276  |   -3.09 3192 |   -1.27 2763 |  -20.88 2871 |  CSU Bakersfield
3145  Johari Hall               =  -4.39      156  |   -1.59 2811 |   -2.80 3186 |  -31.52 3130 |  Lafayette
3146  Zara Sestan               =  -4.41      403  |   -3.62 3216 |   -0.79 2397 |  -26.37 3045 |  Charleston So.
3147  Abigail Shoff             =  -4.42      332  |   -2.20 3076 |   -2.22 3100 |  -20.29 2853 |  Saint Mary's (CA)
3148  Janai Jordan              =  -4.42      345  |   -2.54 3142 |   -1.87 3004 |  -15.54 2642 |  West Florida
3149  Jada Landers              =  -4.42      208  |   -2.84 3176 |   -1.57 2894 |  -38.76 3196 |  Texas Southern
3150  CHASE.THOMAS              =  -4.42      534  |   -2.33 3103 |   -2.09 3059 |  -12.59 2493 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Rhian Comery              =  -4.42      401  |   -0.26 1818 |   -4.16 3224 |  -27.11 3069 |  LSU New Orleans
3152  Dacarra Ward              =  -4.45      278  |   -2.11 3044 |   -2.34 3128 |  -25.29 3015 |  Southeast Mo. St.
3153  Chrishunti Walker         =  -4.46      139  |   -2.70 3164 |   -1.75 2955 |  -52.31 3223 |  Alcorn
3154  Avani Tella               =  -4.46      247  |   -3.55 3215 |   -0.91 2523 |  -12.50 2488 |  Mercer
3155  Jah'Nae Stevens           =  -4.47      145  |   -1.83 2938 |   -2.64 3170 |  -32.52 3144 |  Central Conn. St.
3156  Olivia Borsutzki          =  -4.51      294  |   -2.78 3173 |   -1.73 2949 |  -28.11 3090 |  Merrimack
3157  Dzenifera Rieksta         =  -4.52      244  |   -2.11 3043 |   -2.41 3136 |  -31.74 3134 |  Northern Ky.
3158  Valentina Vrcan           =  -4.55      323  |   -2.01 3014 |   -2.54 3154 |  -20.81 2870 |  Central Conn. St.
3159  Courtney Swider           =  -4.58      179  |   -2.13 3051 |   -2.45 3140 |  -25.50 3021 |  Wofford
3160  Agatha Agba               =  -4.59      191  |   -2.42 3122 |   -2.17 3082 |  -39.65 3199 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Talia Zurinskas           =  -4.64      118  |   -1.86 2956 |   -2.79 3184 |  -36.61 3180 |  Lafayette
3162  Eboni Clay                =  -4.65      444  |   -3.66 3217 |   -0.98 2569 |  -27.34 3073 |  N.C. Central
3163  Niah Rhodes               =  -4.65      317  |   -0.72 2229 |   -3.93 3221 |  -23.11 2949 |  Florida A&M
3164  Genesis Schneeberg        =  -4.66      303  |   -2.30 3095 |   -2.36 3130 |  -23.59 2962 |  Campbell
3165  Asha Walker               =  -4.66      172  |   -2.53 3140 |   -2.12 3066 |  -31.85 3138 |  A&M-Corpus Christi
3166  Alaina Nettles            =  -4.66      133  |   -1.78 2919 |   -2.88 3187 |  -43.22 3210 |  Charleston So.
3167  Amanda Baumgarte          =  -4.66      326  |   -2.70 3161 |   -1.97 3030 |  -14.54 2594 |  Manhattan
3168  Zainab Olalekan           =  -4.67      192  |   -1.78 2923 |   -2.88 3188 |  -19.23 2808 |  UTEP
3169  Valentina Saric           =  -4.67      340  |   -3.44 3211 |   -1.23 2733 |  -26.10 3035 |  Mount St. Mary's
3170  Taylor Crawford           =  -4.67      150  |   -1.72 2889 |   -2.95 3196 |  -37.60 3190 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Sophie Locatelli          =  -4.67      415  |   -2.96 3183 |   -1.72 2944 |  -20.16 2849 |  Stetson
3172  Alisha Nunley             =  -4.69      226  |   -3.33 3209 |   -1.36 2805 |  -43.29 3211 |  Southern U.
3173  Jayden Scott              =  -4.70      398  |   -1.44 2741 |   -3.26 3210 |  -22.59 2935 |  Evansville
3174  Mahogany Cottingham       =  -4.74      280  |   -3.85 3221 |   -0.89 2496 |  -32.60 3145 |  Delaware St.
3175  Chloe Crawford            =  -4.76      206  |   -2.15 3060 |   -2.60 3164 |  -36.46 3176 |  N.C. Central
3176  Delaney Cooper            =  -4.76      205  |   -2.57 3145 |   -2.19 3091 |  -33.30 3149 |  Coppin St.
3177  Amira Ofunniyin           =  -4.76      228  |   -2.75 3169 |   -2.01 3037 |  -32.15 3140 |  Gardner-Webb
3178  Kayce Hyman               =  -4.76      293  |   -2.75 3171 |   -2.01 3036 |  -29.73 3111 |  Bellarmine
3179  Jordan Brooks             =  -4.77      247  |   -2.33 3101 |   -2.44 3139 |  -30.78 3122 |  Gardner-Webb
3180  Diamond Fields            =  -4.77      188  |   -2.66 3158 |   -2.11 3063 |  -15.26 2629 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Bryana Block              =  -4.78      441  |   -3.32 3207 |   -1.46 2851 |  -28.10 3089 |  Mississippi Val.
3182  Kaylie Carr               =  -4.81      261  |   -2.49 3131 |   -2.32 3125 |  -35.92 3173 |  Prairie View
3183  Jayla Cornelius           =  -4.81      322  |   -2.18 3069 |   -2.63 3169 |  -37.38 3187 |  Texas Southern
3184  Rylee Sagester            =  -4.86      336  |   -1.55 2793 |   -3.31 3212 |  -24.50 2993 |  Wright St.
3185  Emerson Thompson          =  -4.91      295  |   -2.65 3156 |   -2.26 3114 |  -23.87 2979 |  Campbell
3186  Jailenn Green             =  -4.91      231  |   -2.26 3090 |   -2.65 3174 |  -33.69 3156 |  Central Mich.
3187  Destinie Gordon           =  -4.92      407  |   -2.50 3134 |   -2.42 3137 |  -27.21 3071 |  LSU New Orleans
3188  Shiriah Harris            =  -4.93      253  |   -3.15 3197 |   -1.78 2968 |  -31.25 3127 |  Gardner-Webb
3189  Mihjae Hayes              =  -4.95      470  |   -1.75 2913 |   -3.20 3207 |  -28.56 3096 |  Morgan St.
3190  Ja'la Douglas             =  -5.01      340  |   -2.37 3113 |   -2.64 3171 |  -30.95 3124 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Saray White               =  -5.02      171  |   -2.23 3086 |   -2.79 3185 |  -24.99 3010 |  CSUN
3192  Jacque Giron              =  -5.02      213  |   -3.25 3204 |   -1.77 2964 |  -40.66 3203 |  Prairie View
3193  Sierra Patricio           =  -5.11      287  |   -2.95 3182 |   -2.16 3080 |  -26.76 3060 |  Saint Peter's
3194  Jada Johnson              =  -5.11      121  |   -1.55 2795 |   -3.56 3217 |  -51.12 3222 |  Wagner
3195  Gabby Sweeney             =  -5.12      205  |   -3.09 3193 |   -2.02 3043 |  -17.00 2707 |  Rider
3196  Telynn Lee-Rose           =  -5.15      380  |   -2.92 3178 |   -2.23 3104 |  -29.07 3105 |  Mississippi Val.
3197  Iva Cholakoska            =  -5.15      240  |   -2.51 3137 |   -2.65 3172 |  -34.15 3162 |  Charleston So.
3198  Skye Pepp                 =  -5.17      383  |   -3.17 3200 |   -2.00 3034 |  -29.99 3115 |  Delaware St.
3199  Joi Williams              =  -5.17      339  |   -3.41 3210 |   -1.76 2958 |  -26.13 3036 |  Merrimack
3200  Sophia Edwin              =  -5.19      462  |   -3.02 3188 |   -2.17 3084 |  -26.46 3051 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Sydnei Marshall           =  -5.24      400  |   -1.89 2964 |   -3.35 3214 |  -29.48 3110 |  Mississippi Val.
3202  Grace Strickland          =  -5.43      286  |   -2.95 3181 |   -2.48 3143 |  -39.70 3200 |  Texas Southern
3203  Sofia Ekh                 =  -5.44      387  |   -3.14 3196 |   -2.30 3123 |  -28.06 3088 |  Charleston So.
3204  Eva Andrews               =  -5.53      328  |   -2.29 3093 |   -3.24 3209 |  -28.64 3102 |  Mount St. Mary's
3205  Victoria Morris           =  -5.55      544  |   -2.93 3180 |   -2.62 3166 |  -26.45 3048 |  N.C. Central
3206  Alyssa Febres             =  -5.58      277  |   -2.50 3136 |   -3.08 3203 |  -26.89 3066 |  Presbyterian
3207  Alivia Landy              =  -5.59      279  |   -4.59 3222 |   -1.00 2585 |  -37.75 3193 |  Wagner
3208  Jalyn Moore               =  -5.61      366  |   -2.70 3162 |   -2.91 3192 |  -26.13 3038 |  Niagara
3209  Lauren Cummings           =  -5.73      240  |   -2.43 3123 |   -3.30 3211 |  -36.70 3181 |  Charleston So.
3210  Fatime Seck               =  -5.82      111  |   -1.97 2994 |   -3.86 3220 |  -62.95 3224 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Joyce Mulumba             =  -5.90      270  |   -3.01 3187 |   -2.89 3189 |  -37.06 3184 |  Mississippi Val.
3212  Jada Morgan               =  -5.95      213  |   -2.97 3184 |   -2.99 3197 |  -49.06 3217 |  Alcorn
3213  Mia Carter                =  -6.08      266  |   -3.09 3194 |   -2.99 3198 |  -32.23 3141 |  Chicago St.
3214  Skylah Kemp               =  -6.11      282  |   -2.12 3048 |   -3.99 3222 |  -36.36 3174 |  Delaware St.
3215  Sami Mancini              =  -6.12      242  |   -2.00 3007 |   -4.13 3223 |  -33.72 3157 |  Utah St.
3216  Kenya Ramsey              =  -6.16      169  |   -3.48 3213 |   -2.68 3175 |  -49.67 3218 |  Morgan St.
3217  Jisca Bila                =  -6.18      222  |   -2.73 3167 |   -3.45 3215 |  -38.59 3195 |  Niagara
3218  Chardae Rumph             =  -6.20      275  |   -3.25 3205 |   -2.95 3195 |  -37.08 3185 |  Morgan St.
3219  Kaiden Kreinhagen         =  -6.26      473  |   -3.05 3189 |   -3.21 3208 |  -25.55 3025 |  Evansville
3220  Jillian Dingler           =  -6.27      442  |   -3.72 3220 |   -2.55 3155 |  -21.76 2900 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Shrouq Amer               =  -6.34      374  |   -3.45 3212 |   -2.89 3190 |  -33.85 3158 |  N.C. Central
3222  Janna Dauer               =  -6.42      166  |   -3.70 3219 |   -2.72 3178 |  -50.77 3221 |  Wagner
3223  Lana Beslic               =  -7.27      292  |   -4.62 3223 |   -2.65 3173 |  -41.45 3205 |  Wagner
3224  Marisa Gant               =  -7.28      322  |   -4.70 3224 |   -2.58 3159 |  -33.58 3155 |  Chicago St.
```
