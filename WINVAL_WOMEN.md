# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-27. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 27 Sunday, 2218 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.30      507  |   +6.31    2 |   +3.99    7 |  +50.07    2 |  LSU
   2  Jada Williams             =  +9.98      500  |   +5.58    9 |   +4.40    2 |  +50.00    3 |  LSU
   3  JuJu Watkins              =  +9.19      472  |   +4.46   32 |   +4.74    1 |  +30.34  114 |  Southern California
   4  Olivia Olson              =  +9.00      378  |   +5.19   14 |   +3.81   13 |  +43.91   15 |  Michigan
   5  Aubrey Galvan             =  +8.86      447  |   +6.11    5 |   +2.76   85 |  +37.29   44 |  Vanderbilt
   6  Ajsa Sivka                =  +8.82      348  |   +5.13   15 |   +3.69   16 |  +42.26   22 |  Kentucky
   7  Tessa Johnson             =  +8.81      443  |   +6.33    1 |   +2.48  120 |  +32.31   88 |  South Carolina
   8  Syla Swords               =  +8.71      387  |   +5.04   17 |   +3.67   17 |  +42.80   20 |  Michigan
   9  Saniyah Hall              =  +8.43      414  |   +4.55   28 |   +3.88   11 |  +32.10   90 |  Southern California
  10  Jayda Clark               =  +8.42      407  |   +5.06   16 |   +3.37   28 |  +38.39   37 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.35      356  |   +6.23    3 |   +2.12  208 |  +41.53   25 |  Texas
  12  Zamareya Jones            =  +8.26      418  |   +5.20   13 |   +3.06   48 |  +34.76   62 |  Louisville
  13  Te'Yala Delfosse          =  +8.25      369  |   +4.84   20 |   +3.41   26 |  +42.56   21 |  Michigan
  14  Grace Knox                =  +8.10      390  |   +4.15   46 |   +3.95    9 |  +51.87    1 |  LSU
  15  Jenica Lewis              =  +7.97      405  |   +5.68    8 |   +2.30  160 |  +24.75  218 |  Notre Dame
  16  Joyce Edwards             =  +7.87      386  |   +5.89    7 |   +1.98  251 |  +33.13   78 |  South Carolina
  17  Tajianna Roberts          =  +7.81      456  |   +4.88   19 |   +2.92   60 |  +32.57   86 |  Louisville
  18  Sarah Strong              =  +7.77      494  |   +4.44   34 |   +3.33   32 |  +15.47  487 |  UConn
  19  Yuting Deng               =  +7.75      375  |   +6.21    4 |   +1.55  397 |  +28.75  144 |  Oklahoma St.
  20  Madison Booker            =  +7.66      461  |   +4.96   18 |   +2.71   95 |  +34.63   67 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallas Loughridge         =  +7.59      305  |   +5.33   11 |   +2.26  165 |  +44.11   12 |  Michigan
  22  Mikayla Blakes            =  +7.58      465  |   +4.33   38 |   +3.25   38 |  +34.30   71 |  Vanderbilt
  23  Agot Makeer               =  +7.51      386  |   +5.91    6 |   +1.60  382 |  +30.14  117 |  South Carolina
  24  Kendall Dudley            =  +7.48      330  |   +4.57   27 |   +2.91   61 |  +42.99   19 |  Michigan
  25  Jerzy Robinson            =  +7.22      307  |   +4.25   42 |   +2.97   56 |  +34.55   68 |  South Carolina
  26  Chloe Kitts               =  +7.15      325  |   +3.78   63 |   +3.37   27 |  +32.82   81 |  South Carolina
  27  Gabby Minus               =  +7.14      345  |   +4.21   43 |   +2.93   59 |  +34.95   61 |  Tennessee
  28  Bryanna Preston           =  +7.13      356  |   +4.78   23 |   +2.35  144 |  +35.49   56 |  Texas
  29  Donovyn Hunter            =  +7.05      402  |   +3.55   84 |   +3.50   25 |  +21.31  306 |  UCLA
  30  Clara Strack              =  +7.02      310  |   +3.46   88 |   +3.56   22 |  +41.85   23 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Avery Howell              =  +6.97      357  |   +4.78   24 |   +2.20  181 |  +33.59   75 |  Washington
  32  Imari Berry               =  +6.96      380  |   +4.60   26 |   +2.36  141 |  +36.04   49 |  Louisville
  33  Jaloni Cambridge          =  +6.92      431  |   +5.25   12 |   +1.67  362 |  +26.16  196 |  Ohio St.
  34  Gal Raviv                 =  +6.91      501  |   +3.66   79 |   +3.25   37 |  +24.38  228 |  Miami (FL)
  35  Jadyn Wooten              =  +6.91      429  |   +4.51   29 |   +2.40  129 |  +32.75   82 |  TCU
  36  Hannah Hidalgo            =  +6.88      490  |   +4.79   22 |   +2.10  215 |  +22.08  288 |  Notre Dame
  37  Jovana Popovic            =  +6.87      495  |   +3.97   58 |   +2.90   62 |  +13.59  564 |  UConn
  38  Kennedy Smith             =  +6.79      433  |   +3.76   67 |   +3.03   51 |  +28.10  152 |  Southern California
  39  Laci Steele               =  +6.78      279  |   +2.39  253 |   +4.39    3 |  +33.01   80 |  Wisconsin
  40  Elif Istanbulluoglu       =  +6.75      327  |   +2.88  157 |   +3.87   12 |  +35.92   51 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Samyha Suffren            =  +6.66      375  |   +4.00   54 |   +2.66  102 |  +30.57  108 |  Virginia Tech
  42  Grace Grocholski          =  +6.65      403  |   +3.67   75 |   +2.98   55 |  +29.76  125 |  Minnesota
  43  Jazzy Davidson            =  +6.62      458  |   +4.37   36 |   +2.25  169 |  +28.11  150 |  Southern California
  44  Kathy-Emma Otto           =  +6.62      263  |   +3.02  137 |   +3.60   21 |  +35.52   55 |  Michigan St.
  45  MiLaysia Fulwiley         =  +6.59      365  |   +3.36  101 |   +3.23   41 |  +47.13    6 |  LSU
  46  Tianna Thompson           =  +6.55      341  |   +4.16   44 |   +2.40  131 |  +35.47   57 |  Baylor
  47  Gretchen Dolan            =  +6.49      327  |   +4.15   45 |   +2.34  148 |  +41.76   24 |  Illinois
  48  Riley Nelson              =  +6.47      273  |   +2.37  257 |   +4.11    6 |  +20.24  337 |  Duke
  49  Destiny Jackson           =  +6.46      266  |   +3.67   77 |   +2.79   80 |  +47.22    5 |  Illinois
  50  Kate Koval                =  +6.44      366  |   +4.02   51 |   +2.42  128 |  +31.81   94 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  LeeLee Bell               =  +6.41      387  |   +3.18  121 |   +3.23   40 |  +28.90  142 |  Oklahoma
  52  Berry Wallace             =  +6.32      296  |   +5.52   10 |   +0.80  876 |  +40.66   27 |  Illinois
  53  Addy Nyemchek             =  +6.30      396  |   +4.03   49 |   +2.27  164 |  +25.70  205 |  Indiana
  54  Sayvia Sellers            =  +6.28      352  |   +4.49   31 |   +1.79  308 |  +33.07   79 |  Washington
  55  Britt Prince              =  +6.28      335  |   +3.67   76 |   +2.61  105 |  +34.98   60 |  Nebraska
  56  Sienna Betts              =  +6.26      355  |   +2.30  277 |   +3.96    8 |  +21.01  318 |  UCLA
  57  Liv McGill                =  +6.22      367  |   +4.29   41 |   +1.93  265 |  +27.02  175 |  Oklahoma St.
  58  Alana Obianozie           =  +6.17      336  |   +2.93  152 |   +3.24   39 |  +25.82  202 |  Louisiana Tech
  59  Kaylene Smikle            =  +6.17      411  |   +3.99   56 |   +2.18  185 |  +30.11  118 |  Tennessee
  60  Tilda Trygger             =  +6.13      307  |   +3.46   89 |   +2.67  101 |  +34.65   66 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Diana Collins             =  +6.13      312  |   +2.50  232 |   +3.63   19 |  +38.58   34 |  Kentucky
  62  Mackenly Randolph         =  +6.07      306  |   +4.81   21 |   +1.26  545 |  +33.77   73 |  Louisville
  63  Trinity Turner            =  +6.05      420  |   +4.45   33 |   +1.60  381 |  +29.05  139 |  Baylor
  64  Milou van Vliet           =  +6.00      238  |   +3.62   82 |   +2.38  136 |  +26.83  176 |  Fairfield
  65  Anovia Sheals             =  +5.97      473  |   +3.22  113 |   +2.75   87 |  +13.33  575 |  George Mason
  66  Sahara Williams           =  +5.96      431  |   +3.17  123 |   +2.79   79 |  +27.74  160 |  Oklahoma
  67  Alayna West               =  +5.92      400  |   +3.23  112 |   +2.70   96 |  +32.60   85 |  Alabama
  68  KK Arnold                 =  +5.92      427  |   +3.22  114 |   +2.70   97 |  +14.43  528 |  UConn
  69  Amarachi Kimpson          =  +5.89      445  |   +3.10  131 |   +2.79   81 |  +24.50  224 |  Miami (FL)
  70  Clara Bielefeld           =  +5.89      285  |   +2.34  265 |   +3.54   23 |  +36.34   47 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  ZaKiyah Johnson           =  +5.88      378  |   +3.13  127 |   +2.75   89 |  +49.43    4 |  LSU
  72  Taylor Stremlow           =  +5.88      277  |   +3.99   55 |   +1.88  283 |  +28.69  145 |  Iowa
  73  Zya Vann                  =  +5.87      335  |   +3.42   94 |   +2.45  126 |  +35.05   59 |  Texas
  74  Aaliyah Crump             =  +5.82      309  |   +2.82  168 |   +3.00   52 |  +16.47  458 |  Duke
  75  Ashlynn Shade             =  +5.80      433  |   +4.49   30 |   +1.31  516 |  +13.96  550 |  UConn
  76  Chazadi Wright            =  +5.79      421  |   +3.41   95 |   +2.38  137 |  +23.88  241 |  Iowa
  77  Jordyn Jackson            =  +5.79      244  |   +3.69   72 |   +2.10  211 |  +31.70   97 |  Maryland
  78  Jacy Abii                 =  +5.78      405  |   +3.44   92 |   +2.34  146 |  +22.62  272 |  Notre Dame
  79  Leila Wells               =  +5.78      397  |   +3.00  139 |   +2.77   83 |  +28.35  149 |  Virginia Tech
  80  Monique Bobongie          =  +5.73      333  |   +2.86  162 |   +2.88   66 |  +31.62   98 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Brooklyn Stewart          =  +5.71      328  |   +3.21  115 |   +2.49  118 |  +31.05  103 |  Oklahoma
  82  Addi Mack                 =  +5.70      365  |   +2.95  147 |   +2.75   88 |  +23.88  240 |  Maryland
  83  Amiah Hargrove            =  +5.69      250  |   +1.56  507 |   +4.12    5 |  +38.47   35 |  Nebraska
  84  Jada Eads                 =  +5.67      365  |   +3.17  122 |   +2.49  117 |  +27.53  166 |  Tennessee
  85  Allison Weidner           =  +5.66      236  |   +2.93  153 |   +2.74   90 |  +39.08   33 |  Nebraska
  86  Kennedy Blair             =  +5.66      387  |   +3.54   85 |   +2.11  209 |  +29.30  136 |  Michigan St.
  87  Taissa Queiroz            =  +5.64      289  |   +2.42  245 |   +3.22   43 |  +24.74  219 |  North Carolina
  88  Kylee Kitts               =  +5.62      358  |   +3.87   61 |   +1.75  328 |  +26.80  177 |  Ohio St.
  89  Alicia Tournebize         =  +5.60      166  |   +2.34  272 |   +3.27   36 |  +44.30   10 |  South Carolina
  90  Natalie Potts             =  +5.60      257  |   +3.77   64 |   +1.84  297 |  +37.44   43 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tara Daye                 =  +5.56      425  |   +3.75   68 |   +1.81  299 |  +26.65  180 |  Rutgers
  92  Uche Izoje                =  +5.52      376  |   +2.71  190 |   +2.81   76 |  +20.21  339 |  Syracuse
  93  Kate Harpring             =  +5.50      399  |   +3.25  108 |   +2.25  170 |  +18.02  413 |  North Carolina
  94  Ahnay Adams               =  +5.48      433  |   +3.14  126 |   +2.34  147 |  +24.41  227 |  Miami (FL)
  95  Laila Reynolds            =  +5.47      345  |   +2.17  308 |   +3.30   34 |  +43.47   17 |  LSU
  96  Zahirah Walton            =  +5.47      376  |   +2.79  175 |   +2.68  100 |  +20.06  342 |  West Virginia
  97  McKenna Woliczko          =  +5.46      335  |   +4.65   25 |   +0.81  870 |  +27.38  170 |  Iowa
  98  Emely Rodriguez           =  +5.45      313  |   +1.71  448 |   +3.74   14 |  +20.81  324 |  Syracuse
  99  Amari Whiting             =  +5.43      321  |   +1.80  420 |   +3.63   20 |  +26.27  192 |  Iowa
 100  Fadima Tall               =  +5.42      409  |   +3.96   59 |   +1.46  440 |  +12.31  613 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Natalie Kussow            =  +5.41      394  |   +4.39   35 |   +1.02  706 |  +28.50  146 |  Minnesota
 102  Asia Boone                =  +5.40      330  |   +3.11  130 |   +2.29  161 |  +36.66   46 |  Kentucky
 103  Sophia Vital              =  +5.34      424  |   +3.03  136 |   +2.31  153 |  +19.75  348 |  Rhode Island
 104  Ava Heiden                =  +5.32      316  |   +1.98  365 |   +3.33   33 |  +26.77  178 |  Iowa
 105  Maddie Webber             =  +5.31      300  |   +3.29  104 |   +2.02  243 |  +39.53   31 |  Illinois
 106  Tamar Singer              =  +5.30      507  |   +1.60  495 |   +3.70   15 |  +25.72  204 |  Butler
 107  Devin Coppinger           =  +5.28      356  |   +4.02   52 |   +1.26  551 |  +30.77  106 |  Washington
 108  Jordan Lee                =  +5.24      427  |   +2.84  164 |   +2.40  130 |  +27.55  164 |  South Carolina
 109  Zakiya Stephenson         =  +5.23      413  |   +2.34  269 |   +2.89   63 |  +17.58  424 |  James Madison
 110  Favour Nwaedozi           =  +5.21      341  |   +3.40   96 |   +1.81  300 |  +26.30  188 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ashlyn Watkins            =  +5.18      288  |   +2.35  262 |   +2.83   74 |  +30.37  113 |  South Carolina
 112  Toby Fournier             =  +5.18      271  |   +2.24  287 |   +2.94   58 |  +16.21  466 |  Duke
 113  Libby Fandel              =  +5.15      459  |   +3.48   87 |   +1.68  359 |  +11.51  646 |  Kansas
 114  McKinna Brackens          =  +5.14      420  |   +3.65   80 |   +1.48  431 |  +24.43  226 |  Arizona St.
 115  Lena Girardi              =  +5.14      393  |   +2.85  163 |   +2.29  162 |  +18.65  394 |  Utah
 116  Laila Hull                =  +5.12      264  |   +2.81  170 |   +2.30  156 |  +24.74  220 |  North Carolina
 117  Courtney Ogden            =  +5.11      246  |   +1.45  570 |   +3.66   18 |  +40.59   28 |  Michigan
 118  Solè Williams             =  +5.11      384  |   +3.69   73 |   +1.42  460 |  +18.64  395 |  Florida St.
 119  Theryn Hallock            =  +5.10      277  |   +2.46  239 |   +2.64  103 |  +31.79   95 |  Michigan St.
 120  Gia Cooke                 =  +5.09      409  |   +3.76   65 |   +1.33  502 |  +19.01  374 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Daniela Abies             =  +5.08      399  |   +3.39   97 |   +1.69  356 |  +21.45  301 |  St. John's (NY)
 122  Talaysia Cooper           =  +5.06      385  |   +1.52  535 |   +3.54   24 |  +25.30  213 |  Ole Miss
 123  Shaila Nde                =  +5.04      427  |   +2.65  197 |   +2.39  134 |  +19.18  365 |  Kansas St.
 124  Lanie Grant               =  +5.03      375  |   +3.98   57 |   +1.05  682 |  +29.32  133 |  TCU
 125  Maya Makalusky            =  +5.02      324  |   +3.02  138 |   +2.00  247 |  +27.66  162 |  Indiana
 126  Lizzy Spaight             =  +5.01      164  |   +2.83  166 |   +2.18  187 |  +44.07   13 |  Texas
 127  Jade Tillman              =  +5.01      290  |   +3.27  106 |   +1.74  333 |  +28.84  143 |  Ole Miss
 128  Jessica Dimaro            =  +4.99      260  |   +2.04  348 |   +2.95   57 |  +30.45  110 |  Virginia Tech
 129  Kailey Woolston           =  +4.98      411  |   +2.83  165 |   +2.15  203 |  +20.79  325 |  BYU
 130  Jessie-May Hall           =  +4.98      304  |   +4.29   40 |   +0.68  979 |  +29.95  122 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Guyton            =  +4.94      304  |   +4.36   37 |   +0.59 1055 |  +37.77   42 |  Illinois
 132  Aaliyah Chavez            =  +4.93      390  |   +2.21  294 |   +2.72   93 |  +22.11  284 |  Oklahoma
 133  Blanca Quinonez           =  +4.92      349  |   +1.87  402 |   +3.05   49 |  +13.69  559 |  UConn
 134  Naomi White               =  +4.92      372  |   +2.90  155 |   +2.02  241 |  +26.05  200 |  Tennessee
 135  Claire Johnson            =  +4.90      363  |   +2.96  145 |   +1.94  259 |  +19.39  358 |  Murray St.
 136  KK Bransford              =  +4.90      351  |   +2.44  243 |   +2.46  125 |  +18.41  403 |  UCLA
 137  Sara Sambolic             =  +4.90      200  |   +2.73  187 |   +2.17  191 |  +35.89   52 |  Michigan St.
 138  Me'Arah O'Neal            =  +4.87      294  |   +2.12  323 |   +2.76   86 |  +38.44   36 |  Kentucky
 139  Karlee White              =  +4.85      385  |   +3.68   74 |   +1.17  604 |   +8.32  817 |  Harvard
 140  Audi Crooks               =  +4.80      368  |   +2.94  149 |   +1.86  291 |  +24.22  229 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taliyah Henderson         =  +4.80      334  |   +1.98  366 |   +2.82   75 |  +21.26  307 |  Clemson
 142  Kate Sears                =  +4.79      352  |   +3.09  133 |   +1.70  351 |  +27.97  154 |  Virginia Tech
 143  Kennedy Simpson           =  +4.79      248  |   +2.64  200 |   +2.15  202 |  +29.58  129 |  Tulane
 144  Lety Vasconcelos          =  +4.78      205  |   +1.56  515 |   +3.22   42 |  +45.27    9 |  Illinois
 145  Jasmine Brown-Hagger      =  +4.76      296  |   +1.96  371 |   +2.80   78 |  +39.54   30 |  Illinois
 146  Anna Minaeva              =  +4.74      255  |   +2.49  233 |   +2.25  172 |  +46.18    8 |  LSU
 147  Madison Francis           =  +4.72      373  |   +3.82   62 |   +0.89  804 |  +23.68  246 |  Mississippi St.
 148  Kennedie Shuler           =  +4.69      392  |   +2.76  181 |   +1.94  260 |  +10.02  719 |  Oregon St.
 149  Ava Watson                =  +4.67      400  |   +2.51  227 |   +2.17  193 |  +22.57  273 |  Ohio St.
 150  Clara Silva               =  +4.66      376  |   +2.63  202 |   +2.03  240 |  +29.54  130 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Diawna Carter-Hartley     =  +4.65      294  |   +2.73  185 |   +1.91  274 |  +13.14  584 |  Xavier
 152  Mia Woolfolk              =  +4.64      359  |   +2.42  247 |   +2.22  178 |  +32.36   87 |  Vanderbilt
 153  Naomi Jones               =  +4.63      310  |   +3.04  135 |   +1.59  384 |  +30.20  115 |  Alabama
 154  Gisella Maul              =  +4.59      353  |   +2.71  189 |   +1.88  287 |  +20.91  321 |  California
 155  Savannah Swords           =  +4.57      291  |   +3.21  116 |   +1.36  490 |  +33.67   74 |  Kentucky
 156  Skye Belker               =  +4.53      402  |   +1.65  473 |   +2.88   65 |  +11.58  642 |  Princeton
 157  Lola Lampley              =  +4.53      235  |   +2.10  331 |   +2.44  127 |  +46.50    7 |  LSU
 158  Alex-Anne Bessette        =  +4.52      241  |   +3.25  110 |   +1.27  534 |  +23.07  262 |  Iowa St.
 159  Mia Pauldo                =  +4.52      510  |   +3.36  100 |   +1.15  614 |  +22.73  268 |  Rutgers
 160  Sara Okeke                =  +4.50      315  |   +4.09   48 |   +0.41 1203 |  +30.17  116 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Rashunda Jones            =  +4.50      432  |   +2.60  208 |   +1.89  280 |  +23.15  258 |  Arizona St.
 162  Bri McDaniel              =  +4.47      287  |   +2.00  362 |   +2.47  123 |  +19.68  350 |  Maryland
 163  Aniya Trent               =  +4.45      344  |   +2.59  209 |   +1.86  293 |  +27.54  165 |  Virginia Tech
 164  Tzoana Tampakou           =  +4.45      260  |   +1.96  370 |   +2.48  121 |  +23.11  260 |  Kansas St.
 165  Ashley Sofilkanich        =  +4.44      206  |   +2.05  345 |   +2.40  132 |  +43.09   18 |  Michigan
 166  Gina Garcia               =  +4.44      432  |   +3.06  134 |   +1.37  482 |  +18.17  408 |  Kansas St.
 167  Gianna Corbitt            =  +4.43      325  |   +1.83  412 |   +2.60  107 |  +24.02  234 |  Miami (FL)
 168  Aaliyah Moore             =  +4.43      283  |   +2.34  268 |   +2.08  218 |  +26.15  197 |  Tennessee
 169  Autumn Fleary             =  +4.39      281  |   +2.47  235 |   +1.92  269 |  +14.44  527 |  Duke
 170  Desiree Wooten            =  +4.39      485  |   +2.50  231 |   +1.89  281 |  +12.55  607 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Reese Beaty               =  +4.38      397  |   +2.92  154 |   +1.47  438 |  +22.49  276 |  Mississippi St.
 172  Kennedy Fauntleroy        =  +4.38      386  |   +2.98  142 |   +1.40  469 |  +24.02  233 |  Tennessee
 173  Judit Valero              =  +4.37      406  |   +1.02  780 |   +3.35   30 |  +26.52  183 |  Butler
 174  Brooklyn Meyer            =  +4.37      327  |   +3.65   81 |   +0.72  953 |   +6.97  916 |  South Dakota St.
 175  Mykelle Richards          =  +4.36      215  |   +1.37  613 |   +2.99   53 |  +35.34   58 |  Alabama
 176  Jess-Mine Zodia           =  +4.35      281  |   +2.09  334 |   +2.26  166 |  +24.93  216 |  Miami (FL)
 177  Hannah Chicken            =  +4.34      335  |   +2.53  219 |   +1.80  303 |  +17.92  414 |  Illinois St.
 178  Tori Oehrlein             =  +4.33      254  |   +3.94   60 |   +0.39 1221 |  +30.44  111 |  Minnesota
 179  Madison Morson            =  +4.32      340  |   +0.99  802 |   +3.34   31 |  +23.43  253 |  Arizona St.
 180  Cassie Gallagher          =  +4.32      427  |   +2.53  220 |   +1.79  310 |   +9.76  735 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Timea Gardiner            =  +4.31      324  |   +2.64  201 |   +1.67  360 |  +19.25  362 |  UCLA
 182  Ayla McDowell             =  +4.30      115  |   +2.16  314 |   +2.14  205 |  +44.07   14 |  South Carolina
 183  Shay Bollin               =  +4.30      238  |   +2.25  283 |   +2.05  233 |  +29.41  132 |  Wisconsin
 184  Nunu Agara                =  +4.29      330  |   +1.40  600 |   +2.89   64 |  +21.21  310 |  Maryland
 185  Meredith Venner           =  +4.28      262  |   +2.76  183 |   +1.52  409 |  +31.33  101 |  Pittsburgh
 186  Isimenme Ozzy-Momodu      =  +4.26      242  |   +2.86  160 |   +1.40  468 |  +29.90  123 |  Oklahoma
 187  Jordan Marshall           =  +4.25      367  |   +1.48  549 |   +2.77   84 |  +21.06  316 |  Louisiana Tech
 188  Kymora Johnson            =  +4.25      489  |   +4.03   50 |   +0.23 1380 |  +10.21  706 |  Virginia
 189  Chyra Evans               =  +4.25      337  |   +2.19  297 |   +2.06  229 |  +18.74  388 |  Utah
 190  Ryann Bennett             =  +4.24      249  |   +3.70   70 |   +0.54 1092 |  +27.78  158 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Ari Long                  =  +4.24      455  |   +2.50  230 |   +1.74  335 |  +14.76  512 |  Oregon
 192  Logan Nissley             =  +4.24      186  |   +3.12  128 |   +1.12  640 |  +33.15   77 |  Nebraska
 193  Madison St. Rose          =  +4.22      424  |   +4.31   39 |   -0.09 1726 |  +19.46  356 |  Notre Dame
 194  Kennedy Klick             =  +4.22      208  |   +3.25  109 |   +0.97  736 |  +31.99   92 |  Minnesota
 195  Delaney Thomas            =  +4.21      265  |   +2.13  318 |   +2.08  219 |  +14.36  532 |  Duke
 196  Kennedy Cambridge         =  +4.21      414  |   +0.85  899 |   +3.36   29 |  +21.69  293 |  Ohio St.
 197  Amori Jarrett             =  +4.21      272  |   +2.01  359 |   +2.20  180 |  +22.11  285 |  Rhode Island
 198  Taylor Feldman            =  +4.20      158  |   +2.13  320 |   +2.07  224 |  +25.54  208 |  High Point
 199  Avary Cain                =  +4.19      418  |   +2.96  146 |   +1.23  562 |  +15.61  482 |  Oregon
 200  Hilke Feldrappe           =  +4.17      391  |   +1.44  575 |   +2.73   91 |   +9.53  750 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Chloe Briggs              =  +4.17      384  |   +2.02  357 |   +2.15  201 |  +11.39  652 |  California Baptist
 202  Brihanna Crittendon       =  +4.17      218  |   +0.96  817 |   +3.21   45 |  +34.70   64 |  Texas
 203  Taryn Barbot              =  +4.16      460  |   +2.81  171 |   +1.35  491 |  +24.09  231 |  Pittsburgh
 204  Brinley Cannon            =  +4.15      349  |   +2.35  263 |   +1.80  304 |  +20.88  322 |  BYU
 205  Kristina Ouimette         =  +4.13      318  |   +3.29  105 |   +0.84  850 |  +12.57  605 |  Green Bay
 206  Ayanna-Sarai Darrington   =  +4.13      218  |   +1.61  489 |   +2.52  113 |  +28.96  141 |  Arizona St.
 207  Melissa Guillet           =  +4.13      301  |   +3.56   83 |   +0.56 1079 |  +23.93  236 |  Mississippi St.
 208  Tianna Chambers           =  +4.12      375  |   +1.62  486 |   +2.50  115 |  +29.31  134 |  Alabama
 209  Qadence Samuels           =  +4.11      452  |   +2.61  207 |   +1.50  424 |  +11.86  632 |  NC State
 210  Brooke Moore              =  +4.11      258  |   +1.74  438 |   +2.37  139 |  +25.67  206 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Meredith Mayes            =  +4.08      175  |   +2.58  211 |   +1.50  420 |  +24.70  221 |  Abilene Christian
 212  Lili Krasovec             =  +4.06      358  |   +1.48  555 |   +2.59  109 |  +27.05  173 |  Butler
 213  Malia Samuels             =  +4.06      394  |   +1.90  391 |   +2.17  192 |  +22.43  278 |  Indiana
 214  Caliyah DeVillasee        =  +4.06      426  |   +2.64  198 |   +1.41  462 |   +9.03  778 |  Cincinnati
 215  Stailee Heard             =  +4.06      436  |   +2.98  143 |   +1.08  663 |  +20.93  320 |  Oklahoma St.
 216  Elsa Lemmilä              =  +4.06      336  |   +1.42  587 |   +2.64  104 |  +23.39  255 |  Ohio St.
 217  Khamil Pierre             =  +4.05      460  |   +3.45   90 |   +0.60 1046 |  +12.19  619 |  NC State
 218  Jordan Speiser            =  +4.05      381  |   +2.42  246 |   +1.63  374 |  +23.62  247 |  Oklahoma
 219  Mackenzie Nelson          =  +4.05      413  |   -0.16 1715 |   +4.21    4 |  +18.24  407 |  Clemson
 220  Bella Hines               =  +4.03      287  |   +1.96  373 |   +2.07  221 |  +32.17   89 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Claire O'Connor           =  +4.03      209  |   +2.56  216 |   +1.47  435 |  +21.49  299 |  Colorado
 222  Olivia Vukosa             =  +4.02      231  |   +0.74  969 |   +3.27   35 |  +15.40  492 |  UConn
 223  Meghan Andersen           =  +4.01      406  |   +2.69  191 |   +1.32  506 |  +15.29  496 |  Fairfield
 224  Fliss Henderson           =  +4.01      359  |   +2.38  255 |   +1.63  373 |   +7.94  846 |  Columbia
 225  Mara Braun                =  +4.00      403  |   +3.16  124 |   +0.84  846 |  +25.81  203 |  Minnesota
 226  Shawnee Nordstrom         =  +3.97      381  |   +2.51  225 |   +1.46  441 |  +11.62  639 |  LMU (CA)
 227  Nevaeh Foster             =  +3.97      391  |   +1.67  462 |   +2.30  159 |  +13.99  549 |  UIC
 228  Alisa Williams            =  +3.96      228  |   +2.17  312 |   +1.79  309 |  +27.49  168 |  Indiana
 229  Olivia Hutcherson         =  +3.95      373  |   +1.59  499 |   +2.36  140 |   +9.92  723 |  Princeton
 230  Adaline Sheplee           =  +3.95      326  |   +3.15  125 |   +0.80  882 |  +22.10  286 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ny'Ceara Pryor            =  +3.95      469  |   +2.19  300 |   +1.76  323 |  +18.88  380 |  St. John's (NY)
 232  Giselle Janowski          =  +3.94      228  |   +1.63  481 |   +2.31  154 |  +27.30  171 |  Wisconsin
 233  Carys Baker               =  +3.94      329  |   +1.91  386 |   +2.03  239 |  +31.38   99 |  Louisville
 234  Jhai Johnson              =  +3.94      245  |   +2.62  206 |   +1.32  503 |  +35.76   54 |  Vanderbilt
 235  Fatmata Janneh            =  +3.92      342  |   +2.87  159 |   +1.06  674 |  +26.51  184 |  Tennessee
 236  Ace Austin                =  +3.92      529  |   +3.33  102 |   +0.59 1053 |  +25.59  207 |  Alabama
 237  Fatou Diakite             =  +3.91      338  |   +3.23  111 |   +0.68  985 |  +17.16  442 |  South Fla.
 238  Jada Richard              =  +3.88      434  |   +2.13  321 |   +1.75  325 |  +22.43  279 |  Ole Miss
 239  Alexia Weaver             =  +3.86      387  |   +2.32  274 |   +1.54  401 |  +18.62  396 |  Louisiana Tech
 240  Sienna Harvey             =  +3.86      407  |   +1.73  439 |   +2.13  206 |  +15.77  478 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Johnea Donahue            =  +3.86      427  |   +3.74   69 |   +0.12 1501 |   +9.73  737 |  Georgetown
 242  Evalyse Cole              =  +3.86      314  |   +1.02  778 |   +2.83   71 |   +9.44  755 |  Toledo
 243  Laia Conesa               =  +3.85      341  |   +2.83  167 |   +1.03  695 |  +17.50  427 |  Utah
 244  Julia Scott               =  +3.85      220  |   +2.38  256 |   +1.47  434 |  +23.48  251 |  Clemson
 245  Lainie Douglas            =  +3.85      364  |   +2.94  150 |   +0.91  790 |  +12.14  621 |  Missouri St.
 246  Nevaeh Jackson            =  +3.85      465  |   +1.60  496 |   +2.25  171 |  +24.60  223 |  Butler
 247  Maddi Stewart             =  +3.82      170  |   +1.00  792 |   +2.83   72 |  +38.35   38 |  Nebraska
 248  Tanja Valancic            =  +3.82      391  |   +2.47  237 |   +1.35  492 |   +2.44 1287 |  Washington St.
 249  Milan Brown               =  +3.81      377  |   +0.60 1081 |   +3.22   44 |  +18.66  392 |  Georgia
 250  Adriana Díaz              =  +3.80      198  |   +3.69   71 |   +0.11 1507 |  +26.50  185 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Ambrosia Cole             =  +3.79      428  |   +1.46  566 |   +2.33  150 |  +14.01  548 |  Texas Tech
 252  Kayla Nelms               =  +3.79      215  |   +3.45   91 |   +0.34 1263 |  +29.96  121 |  Baylor
 253  Divine Tumba              =  +3.78      219  |   +1.61  491 |   +2.17  189 |  +22.56  274 |  West Virginia
 254  Mary Moses Amaniyo        =  +3.78      297  |   +1.29  649 |   +2.49  119 |   +9.81  732 |  UTEP
 255  Elodie Lutbert            =  +3.78      371  |   +2.56  213 |   +1.22  572 |  +13.60  563 |  Houston
 256  Rhyan Mogel               =  +3.78      317  |   +1.52  534 |   +2.25  168 |  +13.70  558 |  Portland
 257  Skye Owen                 =  +3.77      283  |   +2.19  298 |   +1.58  389 |  +24.46  225 |  Florida
 258  Rylie Theuerkauf          =  +3.76      296  |   +2.06  344 |   +1.71  346 |  +27.43  169 |  Tennessee
 259  Addison Harris            =  +3.76      234  |   -0.19 1752 |   +3.95   10 |  +11.06  662 |  Montana St.
 260  Ashlyn Koupal             =  +3.76      235  |   +2.69  192 |   +1.07  664 |  +32.05   91 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kennadi Williams          =  +3.76      231  |   +0.91  844 |   +2.85   68 |  +33.30   76 |  Nebraska
 262  Mecailin Marshall         =  +3.75      299  |   +2.33  273 |   +1.41  463 |  +15.90  477 |  Colorado
 263  Adeang Ring               =  +3.74      212  |   +1.82  416 |   +1.93  264 |  +16.38  462 |  Virginia
 264  Ariyana Cradle            =  +3.74      221  |   +1.83  410 |   +1.90  277 |  +31.25  102 |  Louisville
 265  Aliyahna Morris           =  +3.73      363  |   +2.50  228 |   +1.23  563 |  +10.37  702 |  Arizona
 266  Edina Strausz             =  +3.72      337  |   +1.26  670 |   +2.47  124 |  +21.13  311 |  Tulane
 267  Savannah Catalon          =  +3.72      463  |   +1.37  612 |   +2.35  145 |   +5.77 1013 |  Seton Hall
 268  Camille Williams          =  +3.71      128  |   +2.86  161 |   +0.85  837 |  +44.29   11 |  TCU
 269  Taryn Sides               =  +3.68      491  |   +0.69 1007 |   +2.98   54 |  +15.98  475 |  Kansas St.
 270  Trinity Jones             =  +3.66      297  |   +0.93  831 |   +2.73   92 |  +20.36  334 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Emilee Skinner            =  +3.64      219  |   +2.28  279 |   +1.37  484 |  +13.24  579 |  Duke
 272  Lola Donez                =  +3.62      323  |   +1.30  645 |   +2.32  152 |  +18.70  390 |  Fresno St.
 273  Madison O'Connor          =  +3.61      177  |   +0.51 1148 |   +3.10   47 |  +15.00  503 |  Montana St.
 274  Camdyn Nelson             =  +3.60      469  |   +2.65  196 |   +0.94  760 |   +8.71  799 |  Northwestern
 275  Marta Llompart            =  +3.59      440  |   +2.00  360 |   +1.59  388 |  +11.80  634 |  Houston
 276  Jamison Philip            =  +3.57      219  |   +0.75  966 |   +2.83   73 |  +13.06  589 |  Montana St.
 277  Moriah Murray             =  +3.57      407  |   +3.20  119 |   +0.37 1240 |  +17.03  449 |  Florida
 278  Justine Loubens           =  +3.57      108  |   +1.79  425 |   +1.78  314 |  +40.44   29 |  South Carolina
 279  Jill Jekot                =  +3.57      313  |   +2.06  343 |   +1.50  419 |   +4.31 1136 |  Saint Joseph's
 280  Nya Smith                 =  +3.56      422  |   +1.78  427 |   +1.78  313 |  +18.81  384 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Kennedy Sanders           =  +3.56      312  |   +2.37  259 |   +1.19  588 |  +15.42  490 |  Colorado
 282  Oluchi Okananwa           =  +3.56      324  |   +2.94  151 |   +0.62 1034 |  +18.84  383 |  Maryland
 283  Taliah Scott              =  +3.55      418  |   +2.99  141 |   +0.56 1082 |  +25.34  211 |  Baylor
 284  Brooke Quarles-Daniels    =  +3.55      123  |   +1.48  559 |   +2.07  223 |  +35.83   53 |  South Carolina
 285  Saniyah King              =  +3.54      362  |   +0.74  974 |   +2.80   77 |   +8.67  800 |  Seton Hall
 286  Rachael Okokoh            =  +3.53      220  |   +0.48 1168 |   +3.05   50 |  +30.42  112 |  Ole Miss
 287  Jaylah Lampley            =  +3.52      397  |   +2.08  337 |   +1.44  448 |  +23.88  239 |  Rutgers
 288  Zoe Best                  =  +3.52      328  |   +1.59  497 |   +1.92  267 |   +6.00  997 |  Charlotte
 289  Lucia Yenes               =  +3.50      304  |   +2.88  156 |   +0.61 1036 |  +12.35  612 |  San Francisco
 290  Arianna Roberson          =  +3.50      240  |   +2.22  289 |   +1.27  535 |  +11.35  655 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Gracie Merkle             =  +3.49      250  |   +2.55  217 |   +0.95  756 |  +29.30  135 |  Minnesota
 292  Janeya Grant              =  +3.49      369  |   +1.41  599 |   +2.08  220 |  +19.69  349 |  St. John's (NY)
 293  Trista Fayta              =  +3.49      386  |   +2.18  302 |   +1.30  521 |  +14.94  505 |  Illinois St.
 294  Sophie Burrows            =  +3.48      285  |   +3.53   86 |   -0.05 1677 |  +19.82  347 |  North Carolina
 295  Kenzie Hare               =  +3.48      412  |   +2.21  293 |   +1.27  540 |  +21.24  309 |  Indiana
 296  Martina Borrellas         =  +3.46      327  |   +2.68  193 |   +0.79  895 |  +19.01  373 |  Rhode Island
 297  McKenna Johnson           =  +3.46      302  |   +2.49  234 |   +0.97  735 |  +11.66  638 |  Green Bay
 298  Cearah Parchment          =  +3.46      166  |   +2.62  205 |   +0.85  843 |  +38.25   39 |  Illinois
 299  Marya Boiko               =  +3.46      146  |   +1.41  596 |   +2.05  232 |  +35.97   50 |  Maryland
 300  Taylor Barbot             =  +3.45      414  |   +2.39  251 |   +1.06  673 |  +23.88  242 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Delanie Hill              =  +3.44      382  |   +2.47  236 |   +0.97  733 |  +17.46  431 |  Rhode Island
 302  Savannah Henderson        =  +3.44      325  |   +2.76  182 |   +0.69  976 |  +18.43  402 |  Florida St.
 303  Saniya Jackson            =  +3.40      438  |   +1.55  516 |   +1.85  294 |  +24.19  230 |  Butler
 304  Ja'Mia Harris             =  +3.40      365  |   +1.68  459 |   +1.73  339 |  +11.42  651 |  Auburn
 305  Rusne Augustinaite        =  +3.40      264  |   +1.30  644 |   +2.10  213 |  +21.63  295 |  Clemson
 306  Ellie Muller              =  +3.39      286  |   +3.20  118 |   +0.19 1428 |  +17.64  421 |  Missouri
 307  Shannon Dowell            =  +3.39      353  |   +1.20  693 |   +2.19  183 |  +17.74  419 |  California
 308  Madison Greene            =  +3.38      275  |   +1.30  647 |   +2.08  216 |  +30.89  105 |  Vanderbilt
 309  Aiyana Mitchell           =  +3.38      260  |   +1.49  547 |   +1.88  284 |  +31.84   93 |  Vanderbilt
 310  Dora Toman                =  +3.38      338  |   +2.20  296 |   +1.18  597 |  +18.85  382 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Brynn McGaughy            =  +3.38      308  |   +2.41  248 |   +0.97  740 |  +29.45  131 |  Washington
 312  Anaya Hardy               =  +3.37      370  |   +1.72  445 |   +1.65  366 |  +18.49  401 |  Notre Dame
 313  Khyala Ngodu              =  +3.37      324  |   +2.05  347 |   +1.32  508 |  +17.60  422 |  West Virginia
 314  Stefanie Ingram           =  +3.36      433  |   +3.19  120 |   +0.17 1445 |  +14.15  541 |  South Fla.
 315  Kiyomi McMiller           =  +3.36      283  |   +1.73  440 |   +1.63  375 |  +12.50  608 |  Florida
 316  Rylee Little              =  +3.34      251  |   +2.10  332 |   +1.24  559 |  +20.82  323 |  Utah
 317  Reese Ross                =  +3.33      361  |   +2.44  242 |   +0.89  814 |  +27.18  172 |  Baylor
 318  Ky'She Lunan              =  +3.33      378  |   +1.41  598 |   +1.92  268 |  +14.03  547 |  NC State
 319  Lay Fantroy               =  +3.32      395  |   +1.09  739 |   +2.23  175 |  +20.58  330 |  Texas St.
 320  Emilee Fox                =  +3.31      338  |   +3.67   78 |   -0.36 1972 |   +5.12 1070 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Cali Smallwood            =  +3.31      213  |   +2.64  199 |   +0.67  990 |  +25.30  212 |  Mississippi St.
 322  Talexa Weeter             =  +3.31      184  |   +1.50  541 |   +1.80  305 |  +27.59  163 |  Oklahoma St.
 323  Sofia Ceppellotti         =  +3.30      409  |   +2.46  238 |   +0.83  857 |  +21.09  313 |  Texas St.
 324  Filipa Barros             =  +3.29      391  |   +2.34  267 |   +0.95  752 |  +15.28  497 |  Utah
 325  Olivia Jones              =  +3.29      407  |   +2.44  244 |   +0.86  833 |   +7.00  913 |  Harvard
 326  Nene Ndiaye               =  +3.28      411  |   +2.72  188 |   +0.57 1077 |  +20.66  327 |  Oklahoma St.
 327  Jocelyn Faison            =  +3.27      213  |   +1.24  677 |   +2.04  236 |  +23.89  238 |  Iowa
 328  Taliyah Parker            =  +3.26      243  |   +0.69 1017 |   +2.58  110 |  +22.67  271 |  Florida
 329  Katie Fiso                =  +3.25      528  |   +4.02   53 |   -0.76 2357 |  +12.18  620 |  Oregon
 330  Kimora Fields             =  +3.25      230  |   +2.17  310 |   +1.08  659 |  +21.40  303 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nikki Kerstein            =  +3.24      194  |   +1.71  447 |   +1.53  405 |  +29.64  127 |  Wisconsin
 332  Brianna McDermott         =  +3.24      262  |   +1.76  433 |   +1.48  432 |   +4.44 1123 |  Holy Cross
 333  Lara Somfai               =  +3.23      342  |   +1.81  417 |   +1.42  461 |  +28.42  148 |  TCU
 334  Jailyn Banks              =  +3.21      307  |   +1.15  719 |   +2.06  227 |  +19.25  361 |  Georgia
 335  Aneisha Scott             =  +3.19      450  |   +3.11  129 |   +0.08 1541 |  +14.40  530 |  Richmond
 336  Zennia Thomas             =  +3.19      290  |   +2.39  250 |   +0.80  886 |  +26.64  181 |  Rutgers
 337  Addison Baxter            =  +3.19      349  |   +1.64  476 |   +1.55  398 |   +9.69  739 |  Miami (OH)
 338  Katie Vasecka             =  +3.19      335  |   +2.17  311 |   +1.02  701 |   +4.17 1142 |  South Dakota St.
 339  Reniya Kelly              =  +3.18      368  |   +1.90  389 |   +1.28  531 |  +13.78  555 |  North Carolina
 340  Leah Macy                 =  +3.18      461  |   +1.82  414 |   +1.36  487 |  +16.92  450 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Prasayus Notoa            =  +3.17      334  |   +1.80  423 |   +1.37  481 |  +19.27  360 |  BYU
 342  Aryss Macktoon            =  +3.17      182  |   +1.38  604 |   +1.78  312 |  +26.20  193 |  Mississippi St.
 343  Ruby Whitehorn            =  +3.16      411  |   +1.69  456 |   +1.48  433 |  +21.48  300 |  Arizona St.
 344  Dakota Howard             =  +3.16      287  |   +0.87  876 |   +2.29  163 |  +21.31  304 |  Georgia
 345  Meeyah Green              =  +3.15      184  |   +2.21  295 |   +0.95  754 |  +26.15  198 |  Clemson
 346  Allison Heathcock         =  +3.15      374  |   +1.48  557 |   +1.67  361 |   +4.22 1137 |  Creighton
 347  Emma Troxell              =  +3.14      209  |   +2.07  339 |   +1.07  666 |  +20.63  328 |  Abilene Christian
 348  Arisa Ihara               =  +3.13      393  |   +2.74  184 |   +0.39 1218 |  +15.46  488 |  Richmond
 349  Reychel Douglas           =  +3.13      185  |   +1.06  759 |   +2.07  222 |  +22.81  266 |  Rice
 350  Ksenija Scepanovic        =  +3.13      377  |   +1.18  705 |   +1.95  257 |   +8.17  825 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Mekhia Chase              =  +3.12      354  |   +2.56  214 |   +0.56 1081 |  +17.29  439 |  Fresno St.
 352  Chloe Sotell              =  +3.12      144  |   +1.84  408 |   +1.28  530 |  +37.14   45 |  Maryland
 353  Knisha Godfrey            =  +3.11      254  |   +1.48  554 |   +1.64  371 |  +27.94  156 |  Ole Miss
 354  Jess Ross                 =  +3.11      291  |   +1.89  394 |   +1.21  577 |   +6.85  927 |  Massachusetts
 355  Marley Washenitz          =  +3.10      240  |   +2.73  186 |   +0.36 1243 |   +6.96  918 |  UNLV
 356  Kaleo Anderson            =  +3.09      270  |   +1.04  772 |   +2.06  230 |  +25.11  214 |  Virginia Tech
 357  Kassie Ingram             =  +3.09      340  |   +1.32  636 |   +1.77  316 |  +10.09  715 |  Marshall
 358  Payton Hull               =  +3.09      271  |   +1.63  484 |   +1.46  439 |  +17.86  415 |  Abilene Christian
 359  Rainey Welson             =  +3.08      229  |   +1.22  684 |   +1.86  292 |  +20.09  341 |  Maryland
 360  Erin Woodson              =  +3.08      215  |   +2.25  286 |   +0.83  855 |  +17.52  426 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Olivia Hamlin             =  +3.08      417  |   +2.77  178 |   +0.31 1288 |  +18.09  410 |  BYU
 362  Gabby White               =  +3.08      290  |   +2.30  276 |   +0.78  903 |  +18.73  389 |  North Carolina
 363  Madalena Amaro            =  +3.08      360  |   +0.89  859 |   +2.19  184 |  +12.22  617 |  Monmouth
 364  Addy Brown                =  +3.07      295  |   +1.92  385 |   +1.15  615 |  +15.15  499 |  UCLA
 365  Ehis Etute                =  +3.07      453  |   +3.32  103 |   -0.25 1887 |  +13.33  574 |  Oregon
 366  Nevaeh Thomas             =  +3.07      378  |   +2.16  313 |   +0.91  787 |  +14.83  508 |  Illinois St.
 367  Leah Harmon               =  +3.06      298  |   +2.27  280 |   +0.79  890 |  +27.52  167 |  Minnesota
 368  Maysen Hill               =  +3.06      295  |   +1.99  364 |   +1.06  670 |  +28.10  151 |  Pittsburgh
 369  Addison Deal              =  +3.05      337  |   +3.21  117 |   -0.16 1797 |  +21.25  308 |  Wisconsin
 370  Mataya Gayle              =  +3.05      376  |   +2.79  174 |   +0.26 1340 |   +9.74  736 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Lourdes Da Silva Costa    =  +3.04      393  |   +1.25  675 |   +1.80  306 |  +10.84  676 |  George Mason
 372  Tori Schlagel             =  +3.04      329  |   +2.37  258 |   +0.68  984 |   +8.66  801 |  South Dakota
 373  Bralyah Miller            =  +3.04      143  |   +2.14  317 |   +0.89  805 |  +14.19  539 |  North Texas
 374  Jaida Civil               =  +3.03      356  |   +1.77  430 |   +1.26  550 |  +23.47  252 |  Ole Miss
 375  Lilyana Fontcha           =  +3.03      234  |   +0.33 1280 |   +2.69   98 |  +16.46  459 |  New Mexico St.
 376  Anya McKenzie             =  +3.02      219  |   +1.56  511 |   +1.46  442 |  +14.12  545 |  New Hampshire
 377  Kierra Morrow             =  +3.02      281  |   +0.63 1058 |   +2.39  135 |   +9.37  762 |  Elon
 378  Ellie Brueggemann         =  +3.02      231  |   +3.76   66 |   -0.74 2335 |  +21.31  305 |  Oklahoma St.
 379  Kendall Puryear           =  +3.02      330  |   +1.43  581 |   +1.59  383 |  +13.47  570 |  South Fla.
 380  Vernell Atamah            =  +3.01      212  |   +1.70  450 |   +1.31  519 |  +36.25   48 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Syvannah Dawson           =  +3.00      294  |   +2.06  342 |   +0.94  758 |  +20.61  329 |  St. John's (NY)
 382  Keira Lindemans           =  +3.00      163  |   +2.36  260 |   +0.65 1007 |  +12.27  615 |  Oregon St.
 383  Katie Collins             =  +3.00      380  |   +2.10  329 |   +0.90  796 |   +9.69  740 |  Penn
 384  Tjasa Turnsek             =  +2.99      350  |   +1.23  678 |   +1.76  320 |  +14.91  507 |  Iowa St.
 385  Gigi Bower                =  +2.99      165  |   +1.55  520 |   +1.44  445 |  +11.55  645 |  Ohio
 386  Keziah Lofton             =  +2.99      113  |   +1.02  781 |   +1.97  252 |  +43.59   16 |  Oklahoma
 387  Bonnie Deas               =  +2.97      218  |   +1.09  740 |   +1.88  285 |  +23.92  237 |  UCLA
 388  Albina Syla               =  +2.97      268  |   +1.96  372 |   +1.02  709 |  +21.76  292 |  California
 389  Emma Risch                =  +2.97      300  |   +1.89  396 |   +1.09  657 |  +16.03  471 |  Florida St.
 390  Jade Weathersby           =  +2.97      205  |   +1.53  530 |   +1.45  443 |  +13.16  583 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Ines Noguero              =  +2.97      336  |   +1.79  424 |   +1.18  598 |   +5.56 1031 |  Georgia Tech
 392  Grace McCallop            =  +2.96      199  |   +0.83  915 |   +2.13  207 |  +21.61  296 |  Arkansas
 393  Leia Edwards              =  +2.96      233  |   +2.10  330 |   +0.86  829 |   +5.63 1025 |  Lehigh
 394  Leah Philpotts            =  +2.96      262  |   +0.11 1453 |   +2.84   70 |  +10.09  714 |  Stony Brook
 395  Elisa Mevius              =  +2.95      408  |   +2.51  224 |   +0.43 1179 |   +8.91  785 |  Green Bay
 396  Grace Oliver              =  +2.94      319  |   +2.10  328 |   +0.84  848 |   +7.04  905 |  Boston College
 397  Emma Broliron             =  +2.94      175  |   +1.29  648 |   +1.65  367 |  +27.95  155 |  Michigan St.
 398  Khady Leye                =  +2.94      382  |   +3.39   98 |   -0.45 2073 |  +10.89  668 |  NC State
 399  Jordin Blackmon           =  +2.93      306  |   +1.24  676 |   +1.70  352 |  +18.93  378 |  Rice
 400  Ahrray Young              =  +2.93      278  |   +1.03  775 |   +1.91  276 |   +9.26  767 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Kelsey Joens              =  +2.93      404  |   +2.01  358 |   +0.92  782 |   +1.58 1360 |  Villanova
 402  Riley Makalusky           =  +2.93      215  |   +1.53  532 |   +1.40  466 |  +26.48  186 |  Tennessee
 403  Emily Fisher              =  +2.92      185  |   +1.04  770 |   +1.88  286 |  +30.06  120 |  Nebraska
 404  Tatum Greene              =  +2.92      348  |   +0.91  842 |   +2.00  246 |  +16.21  467 |  Florida St.
 405  Alyssa Latham             =  +2.91      281  |   +1.84  407 |   +1.07  665 |  +24.07  232 |  Virginia Tech
 406  Anete Adler               =  +2.91      107  |   +1.80  421 |   +1.12  643 |  +27.04  174 |  Colorado
 407  Maddy Skorupski           =  +2.91      433  |   +2.82  169 |   +0.10 1526 |   +8.49  812 |  Green Bay
 408  Kaety L'Amoreaux          =  +2.91      468  |   +2.38  254 |   +0.53 1103 |  +13.08  588 |  Fairfield
 409  Júlia Garcia Roig         =  +2.90      341  |   +0.84  910 |   +2.06  228 |   +8.06  840 |  Drexel
 410  Jaecy Eggers              =  +2.89      351  |   +3.09  132 |   -0.20 1841 |   +9.59  745 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Achol Akot                =  +2.89      270  |   +1.54  521 |   +1.35  493 |  +14.70  514 |  North Carolina
 412  Ayanna Franks             =  +2.89      359  |   +1.86  403 |   +1.03  696 |   +6.12  990 |  Massachusetts
 413  Amayah Garcia             =  +2.89      247  |   +1.95  377 |   +0.94  763 |  +27.74  159 |  Washington
 414  Caitlin Kramer            =  +2.88      440  |   +1.38  608 |   +1.50  421 |  +14.39  531 |  Colorado St.
 415  Macie Arzner              =  +2.88      231  |   +1.18  706 |   +1.70  349 |  +26.12  199 |  Pittsburgh
 416  Isi Etute                 =  +2.88      268  |   +1.86  405 |   +1.02  697 |  +28.09  153 |  Texas
 417  Mya Babbitt               =  +2.88      301  |   +2.18  301 |   +0.69  973 |  +17.33  436 |  Iowa St.
 418  Lainey Spear              =  +2.88      285  |   +1.68  457 |   +1.20  585 |  +12.98  592 |  Portland
 419  Halli Poock               =  +2.88      450  |   +4.11   47 |   -1.24 2731 |  +13.35  572 |  Murray St.
 420  Keanna Salave'a           =  +2.87      281  |   +1.17  708 |   +1.69  354 |  +16.85  451 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Vivian Iwuchukwu          =  +2.87      387  |   +2.66  195 |   +0.21 1399 |  +15.65  480 |  Florida
 422  Alicia Courthiau          =  +2.86      321  |   +2.39  252 |   +0.47 1153 |  +19.13  368 |  Wisconsin
 423  Rhema Collins             =  +2.86      273  |   +1.74  436 |   +1.12  644 |  +13.31  577 |  Texas Tech
 424  Ady Ketterhagen           =  +2.85      113  |   +0.79  944 |   +2.06  226 |  +19.23  363 |  Green Bay
 425  Shayla Smith              =  +2.85      389  |   +1.53  529 |   +1.32  507 |   +5.51 1037 |  Temple
 426  Pania Davis               =  +2.84      131  |   +1.93  382 |   +0.91  789 |  +34.76   63 |  Southern California
 427  Taylee Chirrick           =  +2.84      309  |   +0.37 1250 |   +2.47  122 |   +6.87  926 |  Montana St.
 428  Sa'Mya Wyatt              =  +2.84      362  |   +1.95  378 |   +0.89  803 |  +19.42  357 |  St. John's (NY)
 429  Blessing Adebanjo         =  +2.84      231  |   +0.23 1350 |   +2.61  106 |  +22.09  287 |  Georgia
 430  Ashanti Fox               =  +2.83      400  |   +2.03  352 |   +0.80  881 |   +6.65  942 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Aga Makurat               =  +2.83      408  |   +1.67  461 |   +1.16  607 |  +14.32  533 |  Florida St.
 432  Jana Sallman              =  +2.82      241  |   +1.58  501 |   +1.23  560 |  +11.07  661 |  Grand Canyon
 433  Mariah Clayton            =  +2.81      281  |   +1.64  479 |   +1.17  603 |  +14.47  525 |  Southern Miss.
 434  Hope Hassmann             =  +2.80      349  |   +2.52  221 |   +0.28 1323 |  +14.68  515 |  Idaho
 435  Nuria Jurjo               =  +2.79      294  |   +1.26  666 |   +1.53  407 |  +12.04  625 |  Miami (OH)
 436  Tateyoina Harris          =  +2.79      323  |   +1.39  603 |   +1.39  470 |   +3.04 1235 |  Coastal Carolina
 437  Eva Hamlil                =  +2.79      224  |   +1.41  591 |   +1.37  480 |  +16.14  469 |  New Mexico St.
 438  Macie Phifer              =  +2.79      284  |   +1.06  761 |   +1.73  337 |  +19.17  366 |  Mississippi St.
 439  Edie Clarke               =  +2.78      301  |   +0.56 1115 |   +2.22  176 |  +14.49  524 |  Clemson
 440  Brooke Carlson            =  +2.77      211  |   +1.34  626 |   +1.43  456 |  +29.03  140 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Danyella Mporokoso        =  +2.76      332  |   +3.26  107 |   -0.50 2114 |  +15.31  494 |  Illinois St.
 442  Ashley Knox               =  +2.76      144  |   +2.62  204 |   +0.14 1475 |  +18.65  393 |  Auburn
 443  Lulu Twidale              =  +2.76      429  |   +2.34  270 |   +0.42 1188 |  +16.27  464 |  California
 444  EJ Bender                 =  +2.76      216  |   +2.79  173 |   -0.03 1656 |   +5.59 1026 |  Villanova
 445  Addison Bjorn             =  +2.76      226  |   +2.80  172 |   -0.04 1676 |  +30.93  104 |  Texas
 446  GiGi Battle               =  +2.76      197  |   +2.17  306 |   +0.58 1058 |  +26.39  187 |  Indiana
 447  Molly Lavin               =  +2.75      262  |   +1.33  633 |   +1.43  459 |  +10.18  708 |  Drexel
 448  Raina Tomasicka           =  +2.75      323  |   +0.52 1136 |   +2.22  177 |  +13.78  554 |  New Mexico St.
 449  Kalysta Martin            =  +2.74      253  |   +1.28  659 |   +1.47  436 |   +7.20  890 |  North Texas
 450  Bree Robinson             =  +2.74      458  |   +0.87  883 |   +1.87  289 |  +12.41  609 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Louann Battiston          =  +2.74      442  |   +0.03 1532 |   +2.71   94 |  +14.92  506 |  Rice
 452  Deniya Prawl              =  +2.74      164  |   +0.38 1243 |   +2.36  142 |  +29.84  124 |  Louisville
 453  Erica Gribble             =  +2.73      101  |   +1.90  392 |   +0.83  854 |  +29.29  137 |  Virginia
 454  Mady Cartwright           =  +2.72      360  |   +1.58  502 |   +1.14  625 |  +17.80  416 |  Tulsa
 455  Macie Mays                =  +2.72      325  |   +1.14  726 |   +1.59  386 |  +10.88  670 |  Missouri St.
 456  Shania James              =  +2.72      394  |   +1.14  722 |   +1.57  393 |  +10.11  713 |  SMU
 457  Libby Hutton              =  +2.71      369  |   +2.87  158 |   -0.16 1796 |   +8.14  827 |  Boise St.
 458  Mia Moore                 =  +2.71      393  |   +1.32  634 |   +1.39  475 |  +15.53  485 |  Clemson
 459  Sydney Benally            =  +2.71      370  |   +1.72  443 |   +0.99  722 |  +18.79  386 |  BYU
 460  Clare Coyle               =  +2.70      407  |   +1.01  787 |   +1.69  355 |  +10.70  686 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Mary-Anna Asare           =  +2.69      452  |   +2.34  271 |   +0.35 1254 |   +7.45  874 |  Virginia
 462  Kylie Torrence            =  +2.68      323  |   +0.53 1131 |   +2.16  199 |  +27.78  157 |  Alabama
 463  Makayla Presser-Palmer    =  +2.68      323  |   +0.92  839 |   +1.76  319 |   +9.79  734 |  Arizona
 464  Jacey Boesel              =  +2.68      255  |   +1.56  514 |   +1.12  639 |  +16.14  470 |  Idaho
 465  Zoe Borter                =  +2.68      309  |   +0.91  843 |   +1.76  318 |  +10.29  704 |  UC Santa Barbara
 466  Marie Outlay              =  +2.67      353  |   +0.49 1162 |   +2.18  186 |   +1.59 1357 |  Detroit Mercy
 467  Grace Ezebilo             =  +2.67      445  |   +0.98  805 |   +1.69  353 |   +8.56  810 |  SMU
 468  Ruby Perkins              =  +2.67      390  |   +0.57 1109 |   +2.11  210 |  +16.78  454 |  California
 469  Ally Sweeney              =  +2.66      482  |   +2.52  223 |   +0.14 1474 |  +13.21  581 |  Richmond
 470  Breanna Williams          =  +2.66      226  |   +2.77  177 |   -0.11 1749 |  +14.29  535 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Aaliyah Roberson          =  +2.65      373  |   +3.00  140 |   -0.35 1966 |  +26.29  189 |  Alabama
 472  Maddyn Greenway           =  +2.64      193  |   +1.34  628 |   +1.30  523 |  +34.69   65 |  Kentucky
 473  Maya Foz                  =  +2.63      298  |   +1.58  503 |   +1.05  679 |   +8.85  789 |  Grand Canyon
 474  Tiara Thompson            =  +2.63      222  |   +0.30 1307 |   +2.33  149 |  +17.29  438 |  UNCW
 475  Lily Zeinstra             =  +2.63      466  |   +1.54  522 |   +1.09  655 |   +0.01 1505 |  FGCU
 476  Bergan Kinnebrew          =  +2.63      274  |   +1.32  635 |   +1.30  522 |   +2.67 1267 |  UNLV
 477  Sophie Swanson            =  +2.60      395  |   +2.00  361 |   +0.60 1045 |   +9.37  761 |  Dayton
 478  Taylor Barnes             =  +2.58      415  |   +1.58  504 |   +1.00  716 |  +16.17  468 |  California
 479  Callin Hake               =  +2.58      327  |   +1.70  449 |   +0.88  822 |  +18.62  397 |  Oklahoma St.
 480  Zawadi Ogot               =  +2.58      265  |   +1.14  723 |   +1.44  451 |  +18.06  412 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Nylah Wilson              =  +2.57      222  |   +1.28  653 |   +1.29  527 |  +18.16  409 |  West Virginia
 482  Sara Caetano              =  +2.57      302  |   +1.74  437 |   +0.83  858 |   +5.11 1071 |  Bowling Green
 483  Paige Kohler              =  +2.57      272  |   +0.58 1094 |   +1.99  250 |  +14.15  543 |  Fairfield
 484  Vittoria Blasigh          =  +2.57      520  |   +2.16  315 |   +0.41 1204 |  +10.14  712 |  UCF
 485  Tayla Thomas              =  +2.56      236  |   +2.25  284 |   +0.31 1287 |  +26.57  182 |  Minnesota
 486  Mafalda Monteiro          =  +2.56      255  |   +0.74  976 |   +1.82  298 |   +7.45  873 |  Bowling Green
 487  Queen Ikhiuwu             =  +2.56      223  |   +0.75  965 |   +1.81  301 |  +20.31  336 |  Rhode Island
 488  Ines Goryanova            =  +2.56      173  |   +2.02  354 |   +0.53 1100 |  +34.55   69 |  Baylor
 489  Maggie Mendelson          =  +2.55      307  |   +0.62 1065 |   +1.93  261 |   +9.08  775 |  Pepperdine
 490  Journey Houston           =  +2.55      244  |   +2.17  309 |   +0.38 1226 |  +20.33  335 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Daniah Trammell           =  +2.53      236  |   +0.89  860 |   +1.64  368 |  +16.22  465 |  Arkansas
 492  Nyla Brooks               =  +2.53      449  |   +2.22  291 |   +0.31 1290 |  +13.09  587 |  North Carolina
 493  Dionna Gray               =  +2.52      222  |   -0.35 1908 |   +2.88   67 |  +14.64  517 |  Arizona
 494  Caya Smith                =  +2.52      332  |   +1.58  500 |   +0.94  764 |  +25.97  201 |  Oklahoma
 495  Meghan Schultz            =  +2.52      232  |   +0.60 1077 |   +1.92  272 |  +12.29  614 |  Green Bay
 496  Jacy Weisbrod             =  +2.52      179  |   +1.99  363 |   +0.53 1104 |  +24.87  217 |  Butler
 497  Asha Sra                  =  +2.52      216  |   -0.08 1633 |   +2.60  108 |  +22.72  269 |  Tulane
 498  Mary Ashley Stevenson     =  +2.51      355  |   +1.01  783 |   +1.50  422 |   +7.24  886 |  Columbia
 499  Kierra Merchant           =  +2.51      244  |   +0.64 1052 |   +1.87  290 |   +2.38 1296 |  UTSA
 500  Heather Baymon            =  +2.50      351  |   +2.13  319 |   +0.37 1239 |   +1.48 1371 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Izzy Sullivan             =  +2.50      189  |   +1.45  569 |   +1.04  687 |   +2.92 1243 |  Nevada
 502  Kendall Bennett           =  +2.49      435  |   +1.78  426 |   +0.71  962 |   +1.04 1408 |  Binghamton
 503  Divine Bourrage           =  +2.48      171  |   +1.50  544 |   +0.99  728 |  +38.04   40 |  Illinois
 504  Jasia Ross                =  +2.48      224  |   +0.43 1206 |   +2.05  231 |   +9.35  763 |  Austin Peay
 505  Maya Anderson             =  +2.48      162  |   +0.71  996 |   +1.77  317 |  +29.70  126 |  Ole Miss
 506  Halle Vice                =  +2.48      145  |   +0.53 1129 |   +1.95  256 |  +17.17  441 |  Marquette
 507  Josephine Fontana         =  +2.48      336  |   +1.55  518 |   +0.93  769 |  +16.01  473 |  Richmond
 508  Alicia Newell             =  +2.48      373  |   +1.48  550 |   +0.99  719 |   +6.56  947 |  George Washington
 509  Jaya McClure              =  +2.48      107  |   +0.72  984 |   +1.75  326 |  +17.47  430 |  Miami (OH)
 510  Brittani Wells            =  +2.47      397  |   +1.44  574 |   +1.03  693 |  +17.07  446 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Alexia Bujold             =  +2.47      430  |   +1.53  528 |   +0.95  755 |   +2.03 1320 |  UAlbany
 512  Crystal Henderson         =  +2.47      473  |   +1.19  701 |   +1.28  532 |  +18.75  387 |  Texas St.
 513  Skylar Forbes             =  +2.46      367  |   +2.34  266 |   +0.12 1496 |  +15.29  495 |  West Virginia
 514  Aurora Sørbye             =  +2.46      388  |   +2.95  148 |   -0.48 2102 |  +10.33  703 |  Wake Forest
 515  Aniah Smith               =  +2.46      220  |   +2.76  180 |   -0.30 1924 |   -0.37 1538 |  Jacksonville
 516  Saniyah Craig             =  +2.45      375  |   +1.87  401 |   +0.58 1061 |   +4.82 1099 |  Temple
 517  TaTianna Stovall          =  +2.45      279  |   +1.68  458 |   +0.77  916 |  +10.86  673 |  Chattanooga
 518  Tiffany Barbosa           =  +2.44      179  |   +2.26  282 |   +0.19 1430 |  +14.57  523 |  Portland
 519  Lily Carmody              =  +2.44      454  |   +1.80  422 |   +0.64 1011 |   +7.93  847 |  Northwestern
 520  Sitaya Fagan              =  +2.43      213  |   +1.63  482 |   +0.80  884 |  +26.27  191 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Riley Weiss               =  +2.43      438  |   +2.51  226 |   -0.08 1709 |   +6.15  986 |  Columbia
 522  Destiny Thomas            =  +2.42      187  |   +2.78  176 |   -0.36 1975 |  +20.53  332 |  Murray St.
 523  Alexa Kinas               =  +2.41      419  |   +0.69 1009 |   +1.72  342 |  +17.05  447 |  Tulsa
 524  Kylie Buckley             =  +2.41      237  |   +1.25  671 |   +1.16  610 |  +10.73  684 |  St. Bonaventure
 525  Carter McCray             =  +2.41      144  |   +1.77  429 |   +0.64 1017 |  +30.08  119 |  Michigan St.
 526  Kambree Taylor            =  +2.41      284  |   +0.91  845 |   +1.50  423 |  +18.26  406 |  BYU
 527  Jillian Huerter           =  +2.40      312  |   +2.29  278 |   +0.11 1504 |  +12.96  593 |  Fairfield
 528  Lucía Martínez López      =  +2.40      203  |   +1.06  755 |   +1.33  498 |  +13.54  566 |  Miami (OH)
 529  Mailien Rolf              =  +2.39      362  |   +1.22  685 |   +1.18  599 |   +9.48  752 |  SMU
 530  Lauren Olsen              =  +2.39      356  |   +2.63  203 |   -0.24 1877 |   +8.19  823 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Grace Kingery             =  +2.39      437  |   +1.00  791 |   +1.39  473 |   -2.05 1690 |  Ball St.
 532  Jaeden Pratt              =  +2.39      274  |   +1.13  728 |   +1.26  547 |  +15.99  474 |  Illinois St.
 533  Nadia Moore               =  +2.39      395  |   +1.39  602 |   +0.99  721 |   +8.08  835 |  Duquesne
 534  Mya Pauldo                =  +2.38      278  |   +0.22 1362 |   +2.16  194 |  +22.50  275 |  Rutgers
 535  Blanca Thomas             =  +2.38      208  |   +0.94  824 |   +1.45  444 |  +17.04  448 |  North Carolina
 536  Jordan Hunter             =  +2.38      324  |   +1.05  767 |   +1.33  500 |   +6.98  915 |  Memphis
 537  Alisha Peavy              =  +2.38      312  |   +1.30  646 |   +1.08  661 |  +17.42  432 |  Tulsa
 538  Lauryn Madsen             =  +2.37      293  |   +1.06  760 |   +1.31  513 |   +7.04  903 |  UC Irvine
 539  Milena Lund               =  +2.37      223  |   +2.25  285 |   +0.12 1493 |   +8.62  806 |  UMass Lowell
 540  S'Mya Nichols             =  +2.37      400  |   +1.43  580 |   +0.94  762 |   +8.33  816 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Kaylah Turner             =  +2.37      402  |   +2.35  261 |   +0.02 1599 |   +3.89 1166 |  Temple
 542  Candy Edokpaigbe          =  +2.37      424  |   +0.50 1155 |   +1.87  288 |   +8.13  828 |  San Francisco
 543  Meadow Roland             =  +2.36      249  |   +1.10  737 |   +1.26  552 |   +2.53 1280 |  UNLV
 544  Jianna Morris             =  +2.36      417  |   +2.76  179 |   -0.41 2025 |  +11.51  647 |  Arkansas
 545  Trynce Taylor             =  +2.34      256  |   +0.04 1527 |   +2.31  155 |  +16.28  463 |  James Madison
 546  Cassidy Geddes            =  +2.34      289  |   +0.04 1524 |   +2.30  157 |   +7.99  843 |  William & Mary
 547  Jana El Alfy              =  +2.34      168  |   +0.99  797 |   +1.35  494 |  +15.10  501 |  UConn
 548  McKenzie Mathurin         =  +2.33      442  |   +3.37   99 |   -1.04 2608 |  +11.60  640 |  Missouri
 549  Amor Harris               =  +2.33      205  |   +1.19  697 |   +1.13  632 |  +10.91  666 |  George Washington
 550  Rachel Thatcher           =  +2.32      376  |   +1.60  494 |   +0.72  954 |   +8.82  793 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Ashlinn James             =  +2.32      166  |   +1.43  578 |   +0.89  813 |  +26.28  190 |  Indiana
 552  Danielle Osho             =  +2.32      324  |   +1.20  692 |   +1.12  641 |   +9.81  733 |  Auburn
 553  Noa Morro                 =  +2.32      196  |   +0.16 1407 |   +2.16  198 |  +39.16   32 |  LSU
 554  Saniya Burks              =  +2.32      419  |   +1.47  563 |   +0.85  838 |  +18.97  376 |  Texas St.
 555  Jessica Peterson          =  +2.30      337  |   +0.46 1179 |   +1.84  295 |   +9.64  741 |  Auburn
 556  Johanna Potter            =  +2.29      233  |   +0.06 1499 |   +2.23  174 |   +9.31  765 |  Stony Brook
 557  Kate Novik                =  +2.29      316  |   +0.59 1084 |   +1.70  350 |  +14.43  529 |  South Fla.
 558  Julia Coleman             =  +2.28      377  |   +2.03  353 |   +0.25 1357 |  +11.72  637 |  UIC
 559  Riley Grohman             =  +2.28      228  |   +1.33  631 |   +0.95  753 |  +15.95  476 |  Abilene Christian
 560  Peyton Gerdes             =  +2.28      396  |   +1.05  765 |   +1.23  564 |   +9.44  756 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Tatum West                =  +2.28      316  |   +1.22  683 |   +1.06  675 |   +0.90 1420 |  Northern Colo.
 562  LA Sneed                  =  +2.28      218  |   +2.02  356 |   +0.26 1346 |  +25.48  209 |  Oklahoma St.
 563  Marley Bell               =  +2.27      182  |   +1.76  434 |   +0.51 1112 |   +6.50  953 |  Bethune-Cookman
 564  Brooke Coffey             =  +2.25      133  |   +0.28 1316 |   +1.97  253 |  +37.89   41 |  Alabama
 565  Mackenzie Pettinelli      =  +2.25      295  |   +1.26  665 |   +0.98  730 |   +9.22  768 |  St. Bonaventure
 566  Alexis Bordas             =  +2.25      121  |   +0.81  931 |   +1.44  449 |  +29.19  138 |  West Virginia
 567  Edessa Noyan              =  +2.24      152  |   +2.23  288 |   +0.01 1610 |  +31.34  100 |  Nebraska
 568  Blair Baugus              =  +2.24      483  |   +0.60 1075 |   +1.64  369 |   +3.45 1206 |  Middle Tenn.
 569  Ciara Byars               =  +2.24      102  |   +1.19  704 |   +1.05  680 |  +40.79   26 |  Michigan
 570  McKenna Murphy            =  +2.24      376  |   +1.84  406 |   +0.39 1216 |  +14.05  546 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Tyreona Sibley            =  +2.23      229  |   +1.22  687 |   +1.02  704 |  +19.64  351 |  Georgia
 572  Thalia Shepard            =  +2.23      278  |   +0.16 1403 |   +2.07  225 |   +3.68 1185 |  Towson
 573  Delaney Gibb              =  +2.23      325  |   +1.83  411 |   +0.40 1210 |  +17.13  443 |  BYU
 574  Anna Shreeve              =  +2.23      257  |   -0.55 2083 |   +2.78   82 |   +7.23  887 |  Utah Valley
 575  Ella Johnson              =  +2.23      208  |   -0.87 2343 |   +3.10   46 |   +7.66  865 |  Montana St.
 576  JBionna Robinson          =  +2.23      120  |   +0.04 1528 |   +2.19  182 |  +17.49  429 |  Georgetown
 577  Julianna LaMendola        =  +2.22      322  |   +1.70  454 |   +0.53 1102 |   +8.91  786 |  Miami (OH)
 578  Anna Liepina              =  +2.22      173  |   +1.16  716 |   +1.06  671 |  +25.39  210 |  Miami (FL)
 579  Samantha Voll             =  +2.22      278  |   +1.32  637 |   +0.91  793 |   +3.16 1229 |  St. Thomas (MN)
 580  Divine Dibula             =  +2.22      252  |   +1.52  536 |   +0.70  966 |   +9.88  727 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Sintija Aukštikalnytė     =  +2.22      225  |   +2.19  299 |   +0.03 1593 |  +14.78  511 |  Virginia
 582  Sa'Myah Smith             =  +2.21      292  |   +1.61  490 |   +0.60 1044 |  +22.80  267 |  Oklahoma
 583  Marisa Frost              =  +2.21      355  |   +2.50  229 |   -0.29 1919 |   +1.87 1331 |  North Dakota St.
 584  Eva Ruse                  =  +2.21      391  |   +2.02  355 |   +0.19 1429 |   +6.13  989 |  San Diego
 585  Jayda Brown               =  +2.21      283  |   +0.11 1456 |   +2.10  212 |  +20.99  319 |  Tulane
 586  Logyn Greer               =  +2.21      321  |   +1.14  721 |   +1.06  672 |  +12.83  595 |  Colorado
 587  Destiny Agubata           =  +2.20      491  |   +1.82  413 |   +0.38 1222 |   +6.61  943 |  Georgetown
 588  Maya Hernandez            =  +2.20      356  |   +1.45  573 |   +0.75  924 |   +8.58  807 |  LMU (CA)
 589  Ebele Mbagwu              =  +2.19      105  |   +1.08  746 |   +1.11  648 |  +11.78  635 |  Montana St.
 590  Ines Garcia Monje         =  +2.19      230  |   +0.75  956 |   +1.44  452 |   +8.65  803 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Cristina Parrella         =  +2.19      140  |   +0.57 1107 |   +1.62  376 |  +13.65  560 |  Princeton
 592  Kennedy Austin            =  +2.19      269  |   +1.45  572 |   +0.74  937 |   +9.56  747 |  UMBC
 593  Brooke Walker             =  +2.18      156  |   +1.38  607 |   +0.80  877 |  +20.11  340 |  Colorado
 594  MacKenzie Givens          =  +2.18      343  |   +1.53  531 |   +0.66 1000 |   +6.29  970 |  Marquette
 595  Charnelle Hoof            =  +2.18      283  |   +0.01 1548 |   +2.17  190 |   +2.84 1253 |  Nicholls
 596  Emily McElmurry           =  +2.18      315  |   +1.64  475 |   +0.53 1099 |   +9.41  758 |  Eastern Wash.
 597  Latazia Williamson        =  +2.18      291  |   +1.20  695 |   +0.98  731 |   +7.79  858 |  South Dakota
 598  Emily McDonald            =  +2.17      206  |   +1.76  431 |   +0.41 1205 |  +31.72   96 |  Kentucky
 599  Kyra Bruyndoncx           =  +2.17      374  |   +1.42  584 |   +0.75  930 |   +3.82 1172 |  Davidson
 600  Lilli Onnela              =  +2.16      330  |   +0.82  922 |   +1.34  497 |   +2.17 1308 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Amandine Amorich          =  +2.16      201  |   +0.13 1433 |   +2.03  238 |   +3.65 1188 |  Loyola Maryland
 602  Gabby Spink               =  +2.16      270  |   +0.61 1070 |   +1.55  395 |   +6.21  981 |  Saint Louis
 603  Ja'Quoia Jones-Brown      =  +2.15      292  |   +1.87  400 |   +0.28 1320 |  +15.40  491 |  James Madison
 604  Trystan James             =  +2.15      286  |   +2.56  215 |   -0.41 2028 |   +2.35 1298 |  UNLV
 605  Brooklynn Renn            =  +2.15      264  |   +1.25  674 |   +0.90  798 |  +10.64  689 |  Kansas
 606  Kayla Cooper              =  +2.15      447  |   +1.98  368 |   +0.16 1452 |   +8.07  836 |  Southern Ill.
 607  Olivia Anderson           =  +2.13      179  |   +0.59 1087 |   +1.54  400 |  +13.34  573 |  UC Santa Barbara
 608  Mallory Heyer             =  +2.13      357  |   +2.15  316 |   -0.02 1645 |  +13.32  576 |  Oregon
 609  Brooke Zartman            =  +2.13      173  |   -0.02 1581 |   +2.16  200 |  +17.49  428 |  Miami (OH)
 610  Aina Cargol               =  +2.12      441  |   +0.80  932 |   +1.32  512 |   +8.02  841 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Aaliyah Blanchard         =  +2.12      425  |   +0.86  894 |   +1.26  546 |   +3.01 1236 |  Middle Tenn.
 612  Tahys Da Silva            =  +2.11      300  |   +0.68 1020 |   +1.43  457 |  +13.04  590 |  Texas Tech
 613  Jasmine Bascoe            =  +2.11      503  |   +2.04  349 |   +0.07 1551 |   +0.00 1506 |  Villanova
 614  Alancia Ramsey            =  +2.10      290  |   +1.47  562 |   +0.63 1018 |  +22.17  282 |  Pittsburgh
 615  Mariam Traore             =  +2.10      167  |   +2.18  303 |   -0.08 1710 |  +21.83  290 |  BYU
 616  Kendall Alexander         =  +2.10      158  |   -0.59 2110 |   +2.69   99 |   -3.04 1776 |  N.C. Central
 617  Aniah Alexis              =  +2.10      417  |   +0.18 1392 |   +1.92  271 |  +14.46  526 |  Rice
 618  Olivia Johnston           =  +2.10      246  |   +0.15 1415 |   +1.95  255 |   +3.93 1162 |  Lehigh
 619  Nastja Claessens          =  +2.08      480  |   +0.15 1414 |   +1.93  266 |  +13.96  551 |  Kansas St.
 620  Olivia Jones              =  +2.08      362  |   +1.28  656 |   +0.80  880 |  +26.67  179 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Heidi Williams            =  +2.07      347  |   +1.05  763 |   +1.02  705 |   +7.63  866 |  UMBC
 622  Chrysta Narcisse          =  +2.06      353  |   -0.03 1592 |   +2.10  214 |  +10.49  694 |  Southern Miss.
 623  Baylee Lowder             =  +2.06      179  |   +1.29  651 |   +0.77  913 |   +4.22 1138 |  Coastal Carolina
 624  Key Roseby                =  +2.06      424  |   +2.09  333 |   -0.03 1657 |  +10.84  678 |  UCF
 625  Caitlin Staley            =  +2.06      137  |   +1.22  686 |   +0.84  845 |  +34.08   72 |  Alabama
 626  Laura Vilcinskas          =  +2.06      142  |   +1.70  453 |   +0.36 1249 |  +32.65   83 |  TCU
 627  Hannah Linthacum          =  +2.06      277  |   +1.48  553 |   +0.58 1066 |  +10.91  665 |  Missouri St.
 628  Alana Reddy               =  +2.06      245  |   +0.16 1410 |   +1.90  279 |   +2.35 1299 |  Lehigh
 629  Katie Reed                =  +2.05      197  |   +1.72  444 |   +0.34 1267 |  +19.62  352 |  Murray St.
 630  Sophie Glancey            =  +2.05      369  |   +2.31  275 |   -0.25 1891 |   +2.60 1276 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Martina Anyango           =  +2.05      250  |   +1.34  624 |   +0.71  960 |  +13.76  557 |  Texas Tech
 632  Dee Alexander             =  +2.05      263  |   +1.94  380 |   +0.11 1502 |   +8.94  783 |  Cincinnati
 633  Mya Moore                 =  +2.05      390  |   +0.91  840 |   +1.14  629 |   +2.33 1300 |  Creighton
 634  McKynnlie Dalan           =  +2.05      194  |   +1.32  638 |   +0.73  943 |   +9.06  777 |  Gonzaga
 635  Koko Akridge              =  +2.05      358  |   -0.04 1593 |   +2.08  217 |   +7.60  869 |  Sacramento St.
 636  Haven Ford                =  +2.05      406  |   +2.97  144 |   -0.92 2517 |  +12.57  606 |  Murray St.
 637  Taylor Henderson          =  +2.04      431  |   +1.94  381 |   +0.10 1513 |   +7.24  885 |  Purdue
 638  Alyse Aby                 =  +2.04      236  |   -0.00 1553 |   +2.04  234 |  +10.21  707 |  Eastern Wash.
 639  Lauren Whittaker          =  +2.04      353  |   +0.93  827 |   +1.11  646 |   +3.99 1155 |  Gonzaga
 640  Sarah Owona               =  +2.03      346  |   +0.89  861 |   +1.14  621 |   +9.40  759 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Sarah Taub                =  +2.02      156  |   -0.28 1831 |   +2.30  158 |   +2.60 1275 |  McNeese
 642  Amber Tretter             =  +2.00      290  |   +1.06  754 |   +0.94  761 |   +9.84  730 |  Miami (OH)
 643  Ella Uriarte              =  +2.00      340  |   +0.92  833 |   +1.08  662 |  +13.48  568 |  Idaho
 644  Amy Terrian               =  +2.00      245  |   +0.33 1281 |   +1.67  363 |  +23.01  263 |  Michigan St.
 645  Maggie Warpus             =  +2.00      238  |   +0.79  943 |   +1.21  579 |   +8.19  824 |  Oregon St.
 646  Leah Brooks               =  +2.00      201  |   +0.80  934 |   +1.20  584 |  +30.56  109 |  Alabama
 647  Natasa Tausova            =  +2.00      258  |   +2.11  325 |   -0.11 1745 |  +10.04  717 |  San Francisco
 648  Amiya Joyner              =  +1.99      191  |   +1.70  455 |   +0.30 1300 |  +28.46  147 |  Louisville
 649  Kendall Carruthers        =  +1.99      273  |   +0.95  819 |   +1.04  688 |   +5.66 1020 |  Toledo
 650  Hailey Adams              =  +1.99      417  |   -0.26 1805 |   +2.24  173 |  +13.64  562 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Alexis Black              =  +1.98      109  |   +0.55 1121 |   +1.43  458 |  +20.23  338 |  Fordham
 652  JaNyla Bush               =  +1.97      294  |   +0.26 1341 |   +1.72  343 |   +8.34  814 |  Missouri St.
 653  Tutu Clayton              =  +1.97      402  |   +1.19  699 |   +0.78  898 |  +10.44  699 |  UIC
 654  Laniah Wills              =  +1.96      210  |   +2.22  290 |   -0.26 1899 |  +21.60  297 |  Butler
 655  Ivana Krajina             =  +1.96      105  |   +0.33 1282 |   +1.63  372 |  +21.05  317 |  LMU (CA)
 656  Imani Lester              =  +1.96      210  |   +0.34 1275 |   +1.61  377 |  +21.82  291 |  Rutgers
 657  Gabby Grantham-Medley     =  +1.96      338  |   +1.91  387 |   +0.04 1578 |   +6.13  988 |  Duquesne
 658  Alyssa Sand               =  +1.95      302  |   +0.75  964 |   +1.21  582 |   +2.43 1290 |  St. Thomas (MN)
 659  Nyadieng Yiech            =  +1.95      371  |   +1.63  480 |   +0.32 1281 |   +6.18  984 |  Grand Canyon
 660  Gina Davorija             =  +1.95      413  |   +3.42   93 |   -1.46 2841 |   +6.55  949 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  McKayla Hosley            =  +1.95      209  |   +1.41  594 |   +0.54 1091 |   +1.72 1344 |  Longwood
 662  Lilly Williams            =  +1.95      122  |   +0.99  800 |   +0.96  748 |  +29.64  128 |  Michigan St.
 663  LaNae' Corbett            =  +1.94      269  |   -0.56 2090 |   +2.50  116 |   +8.09  833 |  Elon
 664  Quanirah Montague         =  +1.94      237  |   +0.55 1117 |   +1.39  476 |   +9.09  774 |  Auburn
 665  Stella Szabo              =  +1.94      295  |   +2.12  322 |   -0.18 1822 |   +1.55 1364 |  Pacific
 666  Averie Lower              =  +1.94      190  |   +1.56  509 |   +0.38 1228 |  +23.43  254 |  Arizona St.
 667  Kinley Asp                =  +1.94      420  |   +1.50  542 |   +0.43 1175 |   +3.84 1171 |  Marquette
 668  Juliann Woodard           =  +1.94      461  |   +0.78  945 |   +1.16  612 |   +7.73  863 |  High Point
 669  Avery Wagner              =  +1.93      357  |   +0.40 1226 |   +1.53  408 |   +3.49 1202 |  Purdue Fort Wayne
 670  Natalia Martinez          =  +1.93      450  |   +0.87  879 |   +1.06  677 |   +5.90 1004 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Allie Turner              =  +1.93      418  |   +0.69 1008 |   +1.23  561 |   +3.48 1204 |  Gonzaga
 672  Natassja Kolff            =  +1.93      100  |   +0.29 1314 |   +1.64  370 |  +32.64   84 |  Rutgers
 673  Opal Bird                 =  +1.92      386  |   +0.82  923 |   +1.10  650 |   +7.16  893 |  Wake Forest
 674  Chloe Spreen              =  +1.92      161  |   +0.65 1042 |   +1.27  538 |  +13.02  591 |  Illinois St.
 675  Maya Braxton-Young        =  +1.92      331  |   +0.88  869 |   +1.05  685 |   +7.91  851 |  New Hampshire
 676  Shelley Duchemin          =  +1.92      211  |   +0.12 1440 |   +1.80  307 |   +3.21 1226 |  Seattle U
 677  Rebecca Donnelly          =  +1.92      342  |   +1.91  388 |   +0.01 1607 |   +2.13 1312 |  UC Davis
 678  BO.FROST                  =  +1.92      116  |   +0.88  872 |   +1.04  690 |  +19.07  371 |  Georgetown
 679  Erin Martin               =  +1.92      112  |   -0.10 1655 |   +2.02  242 |   -6.76 2091 |  Tennessee St.
 680  La'Nya Foster             =  +1.91      347  |   +2.40  249 |   -0.49 2108 |   +7.02  909 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Natalya Hodge             =  +1.91      295  |   +0.42 1210 |   +1.49  429 |  +13.87  552 |  Missouri
 682  Zoe Brooks                =  +1.91      337  |   +1.14  725 |   +0.77  910 |   +9.18  771 |  NC State
 683  Tyi Skinner               =  +1.91      304  |   +0.89  856 |   +1.02  707 |  +14.82  509 |  Syracuse
 684  Alyssa Jackson            =  +1.91      254  |   +1.17  709 |   +0.74  936 |   +9.47  753 |  San Diego St.
 685  Kyndal Walker             =  +1.90      218  |   +0.75  960 |   +1.15  613 |   +0.14 1493 |  Georgia Tech
 686  Caitlyn Kramer            =  +1.90      299  |   +1.05  764 |   +0.85  841 |   +2.65 1272 |  Brown
 687  Bella Flemings            =  +1.90      274  |   +0.35 1271 |   +1.55  394 |   +7.16  892 |  Duke
 688  Kayleigh Heckel           =  +1.90      166  |   +1.42  590 |   +0.48 1138 |   +9.86  729 |  UConn
 689  Abigail Wright            =  +1.89      373  |   +0.89  863 |   +1.00  712 |   +4.66 1108 |  Harvard
 690  Clarence Djuela           =  +1.89      106  |   +0.40 1232 |   +1.50  427 |  +19.56  353 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Camryn Runner             =  +1.89      426  |   +1.62  487 |   +0.27 1330 |  +12.62  601 |  Colorado St.
 692  Yohana Fami               =  +1.89      207  |   -0.49 2027 |   +2.38  138 |  +20.67  326 |  St. John's (NY)
 693  Dyani Ananiev             =  +1.89      316  |   +1.73  441 |   +0.16 1453 |   +7.92  848 |  Portland
 694  Miriley Simon             =  +1.88      275  |   +1.16  715 |   +0.72  948 |   +3.25 1223 |  North Dakota St.
 695  Ella Weaver               =  +1.88      337  |   +0.37 1252 |   +1.51  416 |   +5.68 1018 |  Toledo
 696  Aubrey Shaw               =  +1.88      185  |   +0.20 1383 |   +1.68  357 |   +8.91  787 |  Harvard
 697  Taylor Wilson             =  +1.88      291  |   +0.60 1079 |   +1.28  529 |   +4.90 1093 |  Army West Point
 698  Michaela Fairwell         =  +1.87      154  |   +1.90  393 |   -0.02 1648 |  +12.78  596 |  UC San Diego
 699  Gift Ezekiel              =  +1.87      137  |   +1.28  657 |   +0.59 1050 |  +23.08  261 |  Iowa St.
 700  Natalie Wetzel            =  +1.87      230  |   +1.88  398 |   -0.01 1638 |  +23.19  257 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Ashley Redd               =  +1.86      234  |   -0.34 1899 |   +2.20  179 |   +3.12 1231 |  Binghamton
 702  Amaya Stewart             =  +1.85      294  |   +1.66  466 |   +0.18 1433 |  +14.67  516 |  Rhode Island
 703  Lea Bartelme              =  +1.85      270  |   +0.71  995 |   +1.14  628 |  +15.60  483 |  Maryland
 704  Hannah Wickstrom          =  +1.85      483  |   +1.89  395 |   -0.04 1668 |   +7.05  901 |  Purdue
 705  Izzie Harms               =  +1.85      173  |   +0.12 1443 |   +1.73  340 |  +13.52  567 |  Boise St.
 706  Lara Alonso               =  +1.85      259  |   +0.09 1478 |   +1.76  324 |   +6.75  933 |  Oregon St.
 707  Kennedy Henry             =  +1.84      487  |   +2.46  240 |   -0.61 2222 |   -0.40 1544 |  Villanova
 708  Ja'Kahla Craft            =  +1.84      438  |   +0.72  994 |   +1.12  636 |   +4.35 1130 |  Seton Hall
 709  Sharni Reisinger          =  +1.84      346  |   +0.43 1202 |   +1.41  464 |   +5.58 1028 |  Davidson
 710  Ana Pinheiro              =  +1.84      290  |   +0.65 1041 |   +1.18  596 |  +14.70  513 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Whitley Rogers            =  +1.84      311  |   +1.96  375 |   -0.12 1753 |  +10.39  701 |  Arkansas
 712  Lilly Taulelei            =  +1.84      228  |   +0.88  874 |   +0.96  747 |  +17.30  437 |  Rice
 713  Florence Dallow           =  +1.84      251  |   +1.42  583 |   +0.41 1199 |  +11.29  656 |  Portland
 714  Amber Bullard             =  +1.83      269  |   +0.72  988 |   +1.11  645 |   +8.82  792 |  Cincinnati
 715  Tabitha Betson            =  +1.83      194  |   +0.86  891 |   +0.97  738 |  +27.70  161 |  Michigan St.
 716  Zania Socka-Nguemen       =  +1.83      290  |   +0.81  930 |   +1.02  698 |  +19.85  346 |  Indiana
 717  Chelby Jordan             =  +1.83      393  |   +1.35  617 |   +0.48 1141 |   -5.67 2014 |  Belmont
 718  Kate Hollifield           =  +1.83      296  |   +1.30  641 |   +0.53 1105 |  +10.18  709 |  Western Caro.
 719  Raegan McCowan            =  +1.83      440  |   +2.66  194 |   -0.83 2428 |   +8.54  811 |  Houston
 720  Jalynn Bristow            =  +1.82      398  |   +0.44 1198 |   +1.39  474 |  +10.62  690 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Esmeralda Enriquez        =  +1.82      414  |   +1.29  650 |   +0.53 1098 |  +10.42  700 |  Houston
 722  Sophia Gregory            =  +1.82      276  |   -0.17 1726 |   +1.99  249 |   -0.65 1565 |  Liberty
 723  Fiona Madigan             =  +1.81      119  |   +0.60 1080 |   +1.21  576 |   +3.65 1189 |  NIU
 724  Erica Moon                =  +1.81      339  |   +0.58 1095 |   +1.23  566 |   +4.75 1103 |  Georgia Tech
 725  Alyssa Berry              =  +1.80      215  |   +1.46  564 |   +0.34 1265 |   +5.96 1001 |  Purdue Fort Wayne
 726  Neleigh Gessert           =  +1.80      294  |   +1.29  652 |   +0.51 1110 |   +2.90 1244 |  Creighton
 727  Dionne Madjo              =  +1.80      261  |   +1.22  682 |   +0.57 1069 |   +9.89  725 |  San Diego St.
 728  Shannon Blacher           =  +1.80      304  |   +0.21 1371 |   +1.59  387 |   -2.52 1729 |  Southern Ind.
 729  Keiara Curtis             =  +1.79      224  |   +1.66  469 |   +0.14 1481 |   +1.71 1345 |  New Mexico
 730  Grace Ndubueze            =  +1.79      128  |   +0.06 1498 |   +1.73  338 |  +23.11  259 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Lana McCarthy             =  +1.79      247  |   +1.27  662 |   +0.52 1107 |  +15.44  489 |  Fairfield
 732  Lydia Ledford             =  +1.79      264  |   +0.41 1218 |   +1.37  483 |  +10.03  718 |  Chattanooga
 733  Sarah Rambus              =  +1.79      321  |   +1.00  794 |   +0.79  889 |  +14.21  538 |  Syracuse
 734  Elli Guiney               =  +1.78      401  |   +0.23 1353 |   +1.55  396 |   +5.46 1040 |  Pepperdine
 735  Dally Moreno              =  +1.78      170  |   +0.99  798 |   +0.79  893 |   +5.04 1079 |  Howard
 736  Laylah Reese              =  +1.78      289  |   +0.02 1543 |   +1.76  321 |   -0.04 1509 |  Central Ark.
 737  Niamya Holloway           =  +1.77      310  |   +0.03 1537 |   +1.74  332 |   +2.61 1274 |  Creighton
 738  Addison Carr              =  +1.77      161  |   +0.37 1249 |   +1.39  471 |  +22.88  265 |  Texas St.
 739  Grace Slaughter           =  +1.77      482  |   +2.52  222 |   -0.76 2352 |   +9.91  724 |  Missouri
 740  Kayla King                =  +1.76      180  |   +0.83  918 |   +0.93  768 |  +14.62  518 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Grace Galbavy             =  +1.76      273  |   -0.80 2288 |   +2.56  112 |   +9.54  748 |  Wake Forest
 742  Caitlyn Martin            =  +1.76      201  |   -0.16 1712 |   +1.92  273 |  +13.58  565 |  Fordham
 743  Dani Carnegie             =  +1.76      341  |   +1.26  667 |   +0.50 1121 |  +19.34  359 |  Iowa
 744  Skylar Jones              =  +1.76      252  |   +1.98  367 |   -0.23 1863 |  +21.13  312 |  Baylor
 745  Adrianna Gonzalez         =  +1.75      392  |   +1.53  525 |   +0.21 1394 |   +4.46 1122 |  Iona
 746  Vanessa McManus           =  +1.75      189  |   +1.42  588 |   +0.33 1279 |  +10.89  669 |  Monmouth
 747  Aimee Michel              =  +1.75      392  |   +1.38  609 |   +0.36 1244 |   +9.88  726 |  New Mexico St.
 748  Dani Ceseretti            =  +1.73      372  |   +1.81  418 |   -0.08 1722 |   +1.18 1393 |  Villanova
 749  Mimi Thiero               =  +1.73      107  |   +0.62 1064 |   +1.11  647 |  +30.66  107 |  Maryland
 750  Rhian Stokes              =  +1.73      163  |   -0.44 1983 |   +2.16  196 |   +3.66 1186 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Inia Jones                =  +1.72      262  |   +2.10  326 |   -0.38 2000 |   +5.22 1061 |  Bradley
 752  Gina Nikola Pirjak        =  +1.72      297  |   +0.15 1417 |   +1.57  392 |  +17.40  433 |  Tulsa
 753  Alyssa Ervin              =  +1.72      403  |   +1.28  654 |   +0.44 1171 |   +9.39  760 |  Furman
 754  Lilah Moore               =  +1.72      227  |   +0.04 1522 |   +1.68  358 |   +1.62 1354 |  Northern Colo.
 755  Serenity Lancaster        =  +1.72      112  |   +1.46  565 |   +0.25 1350 |  +22.15  283 |  St. John's (NY)
 756  Kathy Kersaint            =  +1.71      334  |   +0.45 1184 |   +1.26  544 |   +8.74  797 |  Monmouth
 757  Gracie Grzesk             =  +1.71      203  |   +2.04  350 |   -0.32 1943 |   +9.08  776 |  Green Bay
 758  Teryn Gardner             =  +1.70      344  |   +2.58  210 |   -0.88 2479 |   +3.64 1191 |  Gonzaga
 759  Olivia Leung              =  +1.70      424  |   +0.97  810 |   +0.74  939 |   +7.46  872 |  Dayton
 760  Manuella Alves            =  +1.70      195  |   +0.90  850 |   +0.80  883 |  +34.46   70 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Alonya Waldon             =  +1.70      184  |   +2.05  346 |   -0.34 1960 |   +2.21 1305 |  North Florida
 762  Natalia Chavez            =  +1.70      165  |   +1.51  539 |   +0.19 1426 |  +15.75  479 |  Abilene Christian
 763  Kylee Fox                 =  +1.70      341  |   +2.22  292 |   -0.52 2139 |   +2.82 1255 |  Santa Clara
 764  NYA.ROBERTSON             =  +1.69      226  |   +1.47  561 |   +0.22 1386 |  +23.77  244 |  Tennessee
 765  Rieyan DeSouze            =  +1.69      253  |   +0.86  889 |   +0.83  859 |  +12.71  598 |  Texas A&M
 766  Theresa Hagans            =  +1.69      503  |   +0.14 1428 |   +1.55  399 |   +7.12  896 |  SMU
 767  Adriana Robles            =  +1.69      318  |   -0.24 1790 |   +1.93  262 |   -0.78 1575 |  UTSA
 768  Tootie Lockett            =  +1.68      273  |   +1.07  751 |   +0.60 1042 |  +17.20  440 |  Mississippi St.
 769  Ashna Tambe               =  +1.67      101  |   +1.02  777 |   +0.64 1012 |  +14.16  540 |  Penn
 770  Emma Briggs               =  +1.67      363  |   +0.15 1418 |   +1.52  411 |  +10.97  664 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Evelina Otto              =  +1.66      201  |   +1.07  753 |   +0.59 1047 |  +13.85  553 |  Utah
 772  Harmonie Ware             =  +1.66      195  |   +0.40 1228 |   +1.26  549 |  +18.06  411 |  Georgia
 773  Jordana Codio             =  +1.65      252  |   -0.26 1814 |   +1.91  275 |  +17.75  418 |  Georgia
 774  Mya Johnson               =  +1.65      106  |   +0.87  882 |   +0.78  908 |  +11.57  644 |  Bethune-Cookman
 775  Emilija Dakic             =  +1.65      140  |   +0.74  975 |   +0.91  791 |  +21.07  315 |  Iowa St.
 776  Zara Russell              =  +1.64      205  |   +1.30  643 |   +0.34 1261 |  +15.32  493 |  California
 777  Lala Woods                =  +1.64      171  |   +1.31  639 |   +0.33 1276 |   +6.98  914 |  Maine
 778  Jasmyn Cooper-Derba       =  +1.64      466  |   +2.35  264 |   -0.71 2299 |   +6.27  972 |  Northwestern
 779  Taija Sta. Maria          =  +1.63      341  |   +0.33 1284 |   +1.31  518 |   +6.37  963 |  Pepperdine
 780  Ainaya Williams           =  +1.63      245  |   +0.14 1431 |   +1.50  426 |   +7.02  910 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Morgan Stewart            =  +1.63      319  |   +1.61  492 |   +0.02 1603 |  +13.16  582 |  Florida St.
 782  Teigh Yeast               =  +1.62      401  |   +0.13 1436 |   +1.50  425 |   +2.17 1310 |  Robert Morris
 783  Deb Okechukwu             =  +1.62      108  |   +0.95  818 |   +0.67  991 |  +14.31  534 |  Stony Brook
 784  Elyn Bowers               =  +1.62      364  |   +1.88  399 |   -0.26 1896 |   +7.78  860 |  Eastern Wash.
 785  Aniss Tagayi              =  +1.62      306  |   +1.21  689 |   +0.41 1200 |   -1.57 1645 |  Ball St.
 786  Brianne Bailey            =  +1.62      144  |   +0.80  936 |   +0.82  867 |   +4.89 1094 |  Montana St.
 787  Maya Aguilar              =  +1.61      245  |   +0.72  983 |   +0.89  811 |   -4.14 1871 |  Mercyhurst
 788  Alyssa Koerkenmeier       =  +1.61      281  |   -0.33 1887 |   +1.94  258 |   +6.75  934 |  Saint Louis
 789  Mahli Abdouch             =  +1.61      315  |   +0.86  892 |   +0.75  925 |   +0.64 1450 |  South Dakota St.
 790  Journee Hampton           =  +1.61      297  |   +0.32 1295 |   +1.29  526 |   +2.86 1249 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Harissoum Coulibaly       =  +1.60      261  |   +0.67 1026 |   +0.93  767 |  +19.54  355 |  Tennessee
 792  Jadyn Atchison            =  +1.60      246  |   +1.65  472 |   -0.05 1686 |   -1.13 1610 |  App State
 793  Bryn Martin               =  +1.59      131  |   +0.85  895 |   +0.74  935 |  +22.70  270 |  Ohio St.
 794  Rachel Wirts              =  +1.59      111  |   +0.41 1225 |   +1.19  592 |   +6.30  969 |  Villanova
 795  Jaelynn Housey            =  +1.59      336  |   +0.67 1027 |   +0.92  774 |   +2.21 1306 |  Fla. Atlantic
 796  Cyanne Coe                =  +1.59      233  |   -0.37 1924 |   +1.96  254 |  +10.87  672 |  Fairfield
 797  Brooke Bender             =  +1.59      140  |   +1.03  774 |   +0.56 1083 |   +6.89  925 |  Villanova
 798  Taliyah Logwood           =  +1.59      224  |   +1.23  680 |   +0.36 1250 |   +5.67 1019 |  Temple
 799  Allie Ziebell             =  +1.59      200  |   +1.53  526 |   +0.06 1565 |  +12.38  611 |  UConn
 800  Shailyn Pinkney           =  +1.58      143  |   -0.08 1631 |   +1.66  365 |   +9.56  746 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Safi Kolliegbo            =  +1.58      312  |   +0.87  884 |   +0.72  955 |   +1.79 1338 |  Delaware
 802  Trinity Moore             =  +1.58      342  |   +0.75  962 |   +0.83  856 |  +11.15  658 |  James Madison
 803  Sinai Douglas             =  +1.58      229  |   +1.44  577 |   +0.15 1472 |   -1.63 1650 |  FGCU
 804  Natalie Picton            =  +1.58      359  |   -0.01 1562 |   +1.59  385 |   +6.95  919 |  Sacramento St.
 805  Aubrey Beckham            =  +1.57      306  |   -0.68 2190 |   +2.25  167 |  +16.79  452 |  Georgia
 806  Jenessa Cotton            =  +1.57      142  |   -0.13 1683 |   +1.70  348 |  +11.50  648 |  Sacramento St.
 807  Mackenzie Shivers         =  +1.57      127  |   +0.69 1015 |   +0.88  820 |  +14.61  520 |  Oregon St.
 808  Phoenix Stotijn           =  +1.57      309  |   +0.05 1515 |   +1.52  410 |   +8.94  782 |  Auburn
 809  Gabby Casey               =  +1.56      362  |   +1.50  543 |   +0.05 1570 |   -0.36 1536 |  Saint Joseph's
 810  Laura Williams            =  +1.55      222  |   -0.33 1891 |   +1.89  282 |  +19.90  344 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Somto Okafor              =  +1.54      147  |   +0.49 1163 |   +1.05  678 |   +8.93  784 |  UCLA
 812  Lamiracle Lebon           =  +1.54      219  |   +0.57 1103 |   +0.97  739 |   +3.62 1193 |  Pacific
 813  Bella Toomey              =  +1.54      122  |   +0.03 1538 |   +1.51  414 |  +19.11  369 |  UNCW
 814  Lani Smallwood            =  +1.54      123  |   +0.52 1140 |   +1.02  703 |  +23.01  264 |  Mississippi St.
 815  Michelle Ugwah            =  +1.54      225  |   -0.19 1750 |   +1.72  341 |   +8.01  842 |  Eastern Ky.
 816  Daejah Richmond           =  +1.53      337  |   +0.28 1319 |   +1.25  555 |   +7.48  870 |  Memphis
 817  Aniya Hooker              =  +1.53      344  |   +1.67  464 |   -0.14 1768 |   +2.67 1268 |  Santa Clara
 818  Kendall Hendrix           =  +1.53      301  |   +0.37 1257 |   +1.16  605 |   -2.26 1704 |  Loyola Chicago
 819  Anyla Herbert             =  +1.52      348  |   +1.06  756 |   +0.45 1159 |   +4.01 1153 |  Iona
 820  Kaylinn Bethea            =  +1.50      242  |   +1.93  383 |   -0.42 2048 |   +1.14 1399 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Emmy Ersdala              =  +1.50      102  |   +0.45 1185 |   +1.05  681 |   +9.19  770 |  UC Davis
 822  Landon Forbes             =  +1.50      220  |   +0.92  837 |   +0.58 1059 |  +10.27  705 |  Missouri St.
 823  Anala Nelson              =  +1.50      319  |   +0.38 1245 |   +1.12  635 |   +7.07  899 |  ETSU
 824  Neenah George             =  +1.50      304  |   +1.66  470 |   -0.16 1799 |   -1.56 1643 |  Northern Colo.
 825  Anne Bair                 =  +1.49      332  |   +1.53  527 |   -0.04 1662 |   +5.78 1012 |  George Washington
 826  Praise Egharevba          =  +1.49      153  |   +0.19 1387 |   +1.30  520 |   +5.09 1072 |  UTSA
 827  Louis Volker              =  +1.49      444  |   +1.27  661 |   +0.22 1388 |   +6.21  980 |  DePaul
 828  Lucile Jerome             =  +1.49      455  |   +2.18  304 |   -0.69 2283 |   +3.08 1234 |  Xavier
 829  Alayna Rocco              =  +1.49      174  |   +0.46 1177 |   +1.03  694 |   +7.40  877 |  Harvard
 830  London Weaver             =  +1.49      215  |   +0.26 1331 |   +1.23  565 |  +11.10  660 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Daniela López             =  +1.49      322  |   -0.12 1672 |   +1.61  380 |   +5.86 1007 |  ETSU
 832  Kam Herring               =  +1.49      132  |   +1.35  622 |   +0.14 1477 |  +13.09  586 |  Marquette
 833  Joy Egbuna                =  +1.48      112  |   +1.01  784 |   +0.47 1147 |  +21.63  294 |  Florida St.
 834  Mary Hollensteiner        =  +1.48      196  |   +0.21 1370 |   +1.27  537 |   +8.11  831 |  Harvard
 835  Hila Karsh                =  +1.48      214  |   +1.00  789 |   +0.47 1143 |   +6.25  975 |  Xavier
 836  Kailyn Fields             =  +1.48      287  |   +0.80  937 |   +0.68  982 |   -1.97 1682 |  Radford
 837  Daniele Paunksnyte        =  +1.48      417  |   +1.48  558 |   -0.00 1625 |   +3.89 1164 |  Boston College
 838  Ella Wigal                =  +1.48      222  |   -1.03 2471 |   +2.51  114 |   -1.48 1637 |  Winthrop
 839  Hannah Kohn               =  +1.47      405  |   +2.09  335 |   -0.62 2226 |  +11.89  629 |  South Fla.
 840  Khia Miller               =  +1.47      484  |   +1.09  741 |   +0.38 1227 |   +6.29  971 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Lauren Jacobs             =  +1.47      208  |   +0.58 1098 |   +0.89  808 |  +22.30  280 |  Ole Miss
 842  Delilah Soltys            =  +1.47      319  |   +0.27 1325 |   +1.19  587 |  +10.76  681 |  James Madison
 843  Solenne Olenga            =  +1.47      259  |   +0.66 1038 |   +0.81  873 |   +0.94 1414 |  Lamar University
 844  Desrae Kyles              =  +1.47      241  |   +0.52 1135 |   +0.94  759 |  +19.21  364 |  Ole Miss
 845  Savannah Curry            =  +1.46      250  |   +0.61 1069 |   +0.85  836 |  +13.37  571 |  South Fla.
 846  Jamisyn Stinson           =  +1.46      251  |   +2.07  338 |   -0.61 2218 |   -0.78 1577 |  North Florida
 847  Gia Vukona                =  +1.46      142  |   +0.57 1102 |   +0.89  812 |   +5.53 1032 |  Idaho St.
 848  Kloe Froebe               =  +1.46      428  |   +1.65  474 |   -0.19 1827 |  +12.64  600 |  Colorado St.
 849  Kaniya Boyd               =  +1.46      369  |   +0.37 1256 |   +1.09  652 |   +6.91  923 |  Texas A&M
 850  Joanie Quinn              =  +1.46      324  |   +0.44 1194 |   +1.01  710 |   -1.71 1662 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Ava Uhrich                =  +1.46      412  |   +1.01  786 |   +0.45 1162 |   -0.82 1584 |  Southern Utah
 852  Jelena Bulajic            =  +1.45      400  |   +1.55  517 |   -0.10 1732 |   +7.91  850 |  Purdue
 853  Jyah LoVett               =  +1.45      292  |   +0.63 1059 |   +0.82  860 |   +4.42 1124 |  Toledo
 854  Amirah Anderson           =  +1.45      405  |   +1.97  369 |   -0.52 2136 |  +23.85  243 |  Alabama
 855  Vivien Nejašmić           =  +1.45      289  |   -0.59 2108 |   +2.03  237 |   +0.50 1459 |  La Salle
 856  Dymonique Maxie           =  +1.44      289  |   +0.81  929 |   +0.63 1025 |   +4.49 1120 |  UC San Diego
 857  Jada Kendrick             =  +1.44      231  |   -1.41 2720 |   +2.85   69 |   +2.71 1263 |  Howard
 858  Alaina Williams           =  +1.44      246  |   +0.84  905 |   +0.59 1048 |   +8.74  798 |  UMBC
 859  Idara Udo                 =  +1.44      290  |   -0.14 1699 |   +1.58  391 |   -1.35 1625 |  UTSA
 860  Ashlyn Rean               =  +1.43      318  |   +0.42 1213 |   +1.02  708 |  +14.57  522 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Brooklynn Haywood         =  +1.43      311  |   +0.87  881 |   +0.56 1084 |  +10.58  691 |  Oregon
 862  Camryn Tade               =  +1.43      337  |   +1.18  707 |   +0.25 1355 |   +3.94 1160 |  Army West Point
 863  Magdalena Winter          =  +1.43      287  |   -0.31 1869 |   +1.74  330 |  +10.79  680 |  UIC
 864  Jasleen Green             =  +1.43      335  |   +2.57  212 |   -1.14 2670 |   +6.91  922 |  Arizona
 865  Lucia France              =  +1.42      189  |   +1.00  793 |   +0.43 1185 |   +9.03  779 |  ETSU
 866  Elena Alvarez Castellanos =  +1.42      348  |   +0.43 1199 |   +0.99  729 |   +3.80 1174 |  Davidson
 867  Ariel Little              =  +1.42      293  |   +0.65 1047 |   +0.77  912 |   +6.16  985 |  Stony Brook
 868  Kamie Ellis               =  +1.42      191  |   +1.50  545 |   -0.08 1712 |   +4.55 1112 |  Ohio
 869  Sofia Munoz               =  +1.42      184  |   +1.08  748 |   +0.34 1264 |   +9.13  773 |  Georgia Tech
 870  Nicole Ogun               =  +1.41      349  |   +0.59 1083 |   +0.82  864 |   -7.15 2118 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Kyla Abraham              =  +1.41      137  |   +0.22 1358 |   +1.19  591 |  +26.19  194 |  Baylor
 872  Savi Mi                   =  +1.41      190  |   +1.56  512 |   -0.15 1780 |  +10.14  711 |  San Francisco
 873  Eva Agba                  =  +1.41      270  |   +0.45 1188 |   +0.96  749 |  +11.36  654 |  New Mexico St.
 874  Ella Bobe                 =  +1.41      173  |   +1.31  640 |   +0.10 1524 |   -2.83 1759 |  Southern Ind.
 875  Kamora Pruitt             =  +1.41      255  |   -0.11 1660 |   +1.51  413 |   +9.18  772 |  NC State
 876  Malia Ruud                =  +1.41      283  |   +0.04 1519 |   +1.36  486 |   -1.10 1605 |  Washington St.
 877  McKinley Willardson       =  +1.40      233  |   -0.77 2266 |   +2.18  188 |   +7.78  859 |  California Baptist
 878  Zoey Ward                 =  +1.40      530  |   +2.06  341 |   -0.66 2260 |   +3.85 1168 |  DePaul
 879  Shadasia Brackens         =  +1.40      284  |   +0.93  830 |   +0.47 1148 |   -2.52 1728 |  Old Dominion
 880  Emily Eadie               =  +1.40      222  |   +0.69 1014 |   +0.71  961 |   +6.58  946 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Stephanie Okechukwu       =  +1.40      209  |   +0.31 1298 |   +1.09  658 |  +14.12  544 |  Texas Tech
 882  Hayleigh Breland          =  +1.39      435  |   +1.35  619 |   +0.04 1582 |   +7.81  857 |  Southern Miss.
 883  Mariyah Noel              =  +1.39      234  |   -1.01 2445 |   +2.40  133 |   +7.09  897 |  Kansas
 884  Kinley Lewis              =  +1.39      184  |   +0.08 1487 |   +1.31  515 |  +11.59  641 |  James Madison
 885  Brooke McLeod             =  +1.38      318  |   +0.10 1466 |   +1.29  528 |   +8.10  832 |  Dayton
 886  Karrington Asp            =  +1.38      319  |   +1.19  698 |   +0.19 1418 |   +0.34 1473 |  North Dakota St.
 887  Stella Lockhart           =  +1.38      181  |   +0.46 1181 |   +0.92  771 |   +6.80  929 |  Georgetown
 888  Nicole Torresani          =  +1.38      408  |   +0.22 1365 |   +1.16  606 |   +7.27  882 |  VCU
 889  Keslyn Secrist            =  +1.38      386  |   +2.17  305 |   -0.80 2395 |  +11.89  630 |  Murray St.
 890  Chloe Dix                 =  +1.38      154  |   +0.91  848 |   +0.47 1151 |   +7.06  900 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Julia Dalan               =  +1.38      250  |   +0.43 1203 |   +0.94  757 |  +11.19  657 |  Portland
 892  Ava Schmidt               =  +1.37      109  |   +0.75  957 |   +0.62 1030 |  +16.40  461 |  Santa Clara
 893  Paloma Garcia Rosado      =  +1.37      248  |   -0.12 1677 |   +1.49  428 |   +4.09 1150 |  Hofstra
 894  Ashley Singhateh          =  +1.37      430  |   +1.28  658 |   +0.09 1530 |   -2.14 1696 |  Indiana St.
 895  GiGi Gamble               =  +1.37      380  |   +1.48  551 |   -0.12 1750 |   +8.07  837 |  Monmouth
 896  Abbey Schreacke           =  +1.36      196  |   +1.48  556 |   -0.11 1747 |  +12.25  616 |  Missouri
 897  Candace Kpetikou          =  +1.36      352  |   +0.99  803 |   +0.38 1232 |  +10.84  677 |  UCF
 898  Nasi Simmons              =  +1.36      188  |   +0.52 1134 |   +0.84  851 |   +7.41  876 |  Columbia
 899  J'Niya Weaver             =  +1.36      179  |   +1.26  668 |   +0.10 1520 |   -0.88 1589 |  Jacksonville
 900  Payton Muma               =  +1.36      218  |   +1.33  629 |   +0.02 1596 |   -7.78 2172 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Natalie Fox               =  +1.36      232  |   -0.17 1729 |   +1.53  406 |   +6.67  939 |  William & Mary
 902  AVERY.HURST               =  +1.36      350  |   +1.51  538 |   -0.15 1786 |   -5.38 1994 |  Kansas City
 903  Lauren Johnson            =  +1.36      271  |   -0.08 1628 |   +1.43  455 |   +3.01 1237 |  Utah Valley
 904  Theresa Biladi            =  +1.36      328  |   +0.72  987 |   +0.63 1019 |   -3.78 1837 |  FDU
 905  Aima Ofunrein             =  +1.35      267  |   +1.20  691 |   +0.15 1466 |   +2.60 1277 |  Brown
 906  Eris Lester               =  +1.35      173  |   +1.88  397 |   -0.53 2145 |  +10.90  667 |  Virginia
 907  London Caldwell           =  +1.35      170  |   +0.88  868 |   +0.47 1149 |   +4.15 1147 |  Delaware
 908  Tessa Grady               =  +1.35      308  |   +1.57  505 |   -0.23 1864 |   +1.87 1332 |  Coastal Carolina
 909  Sylvie Jackson            =  +1.35      138  |   -0.44 1986 |   +1.79  311 |   +8.25  820 |  Davidson
 910  Adja Kane                 =  +1.34      398  |   +0.87  880 |   +0.47 1145 |   +8.14  826 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Reyleigh Hess             =  +1.34      279  |   +1.36  615 |   -0.01 1640 |   +8.27  818 |  California Baptist
 912  Reganne Reardon           =  +1.34      234  |   +1.25  672 |   +0.09 1535 |   +4.17 1141 |  Army West Point
 913  Antonicia Moultrie        =  +1.34      224  |   +0.66 1040 |   +0.69  977 |   +1.26 1385 |  Ohio
 914  Alice Veilleux            =  +1.34      408  |   +1.54  523 |   -0.20 1835 |   -1.26 1620 |  Bradley
 915  Alicia Mitchell           =  +1.33      117  |   +1.07  749 |   +0.26 1341 |  +11.58  643 |  Columbia
 916  Chinenye Odenigbo         =  +1.33      280  |   +0.94  825 |   +0.39 1215 |   +5.83 1008 |  Massachusetts
 917  Vivian Onugha             =  +1.33      236  |   +0.22 1360 |   +1.10  649 |   +1.45 1372 |  Fla. Atlantic
 918  Clare Valentine           =  +1.32      280  |   -0.61 2131 |   +1.93  263 |   +2.88 1245 |  Idaho St.
 919  Shakira Gresham           =  +1.32      227  |   -0.01 1560 |   +1.33  501 |   -1.89 1673 |  Longwood
 920  Caterina Piatti           =  +1.32      369  |   +1.74  435 |   -0.43 2050 |   +7.15  894 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Anastasija Veljovic       =  +1.32      314  |   -0.84 2323 |   +2.16  197 |   +6.23  978 |  Fordham
 922  Emma Schoen               =  +1.31      172  |   +1.10  736 |   +0.21 1396 |  +14.94  504 |  Richmond
 923  Karisma Flores            =  +1.31      215  |   +0.33 1286 |   +0.99  727 |   +8.25  822 |  UC Santa Barbara
 924  Jordan Wood               =  +1.31      117  |   +0.66 1032 |   +0.65 1006 |   +9.87  728 |  Duke
 925  Lynn Peters               =  +1.31      134  |   +0.72  986 |   +0.59 1052 |   +2.71 1262 |  Liberty
 926  Jovi Lefotu               =  +1.31      257  |   -0.43 1978 |   +1.73  336 |   -2.22 1700 |  Hawaii
 927  Ja'naya Meyers            =  +1.31      226  |   +2.10  327 |   -0.80 2391 |  -16.14 2660 |  Morgan St.
 928  Karina Bystry             =  +1.31      242  |   +0.44 1193 |   +0.86  828 |  +19.16  367 |  Butler
 929  Marissa Gingrich          =  +1.30      114  |   -0.04 1601 |   +1.34  495 |  +15.51  486 |  NJIT
 930  Maggie Hutka              =  +1.30      250  |   +0.49 1160 |   +0.81  875 |   +2.88 1248 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Sahnya Jah                =  +1.30      213  |   +0.20 1378 |   +1.09  653 |   +5.29 1055 |  Cincinnati
 932  Jada Maples               =  +1.30      114  |   +1.04  769 |   +0.25 1353 |  +18.91  379 |  Missouri
 933  Xamiya Walton             =  +1.29      283  |   +1.54  524 |   -0.24 1879 |   +7.05  902 |  Northwestern
 934  Oshauna Holland           =  +1.29      341  |   +2.11  324 |   -0.82 2410 |   +6.32  967 |  Wake Forest
 935  Lydia Chatira             =  +1.28      398  |   +1.28  655 |   +0.01 1613 |   +3.82 1173 |  Harvard
 936  Maggie Taylor             =  +1.28      161  |   +0.70 1000 |   +0.58 1065 |   +2.60 1278 |  Drake
 937  Allison Kaminski          =  +1.28      105  |   +1.44  576 |   -0.16 1790 |   -4.44 1905 |  FDU
 938  Hillary Dawson            =  +1.28      209  |   +0.91  847 |   +0.37 1241 |  +17.78  417 |  Louisiana Tech
 939  Ella Riggs                =  +1.27      228  |   +0.34 1277 |   +0.93  766 |   -8.85 2237 |  Oakland
 940  Brooke Fatupaito          =  +1.27      112  |   -0.17 1731 |   +1.44  447 |   +5.20 1063 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Kaliyah Sain              =  +1.27      328  |   +1.00  790 |   +0.26 1335 |   -5.60 2009 |  Maine
 942  Loghan Johnson            =  +1.26      171  |   +0.52 1132 |   +0.74  932 |  +12.72  597 |  UNCW
 943  Zyanna Walker             =  +1.26      338  |   -0.05 1607 |   +1.32  511 |  +10.85  674 |  Colorado
 944  Mia Mancini               =  +1.26      362  |   +0.44 1197 |   +0.82  868 |   +7.87  854 |  Bryant
 945  Mable Doumbia             =  +1.26      229  |   -0.02 1571 |   +1.27  536 |   +7.27  883 |  FIU
 946  Jaleesa Molina            =  +1.25      232  |   -0.33 1882 |   +1.58  390 |  +11.73  636 |  Syracuse
 947  Kristen McMillan          =  +1.25      282  |   -0.02 1574 |   +1.27  541 |   +1.86 1333 |  Indiana St.
 948  Kobe Johnson              =  +1.25      126  |   +0.68 1018 |   +0.56 1078 |   +4.18 1139 |  UTEP
 949  Kate Clarke               =  +1.25      497  |   +0.75  963 |   +0.50 1120 |   +4.51 1117 |  DePaul
 950  Breona Hurd               =  +1.25      393  |   +1.42  589 |   -0.17 1809 |   +7.04  907 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jaliya Davis              =  +1.24      420  |   +1.70  451 |   -0.46 2089 |   +7.27  884 |  Kansas
 952  Regan Williams            =  +1.22      144  |   +0.53 1126 |   +0.68  980 |   +8.12  829 |  Kansas
 953  Elisha Dykstra            =  +1.21      207  |   -0.04 1598 |   +1.25  554 |   -0.92 1592 |  Lindenwood
 954  Katie Donovan             =  +1.21      276  |   +0.06 1500 |   +1.15  616 |   +1.37 1377 |  Davidson
 955  Nile Muguira Orbe         =  +1.21      187  |   +0.36 1262 |   +0.85  840 |   +1.90 1326 |  Western Mich.
 956  Sophie Hawkinson          =  +1.21      273  |   +0.78  946 |   +0.43 1178 |   +0.47 1462 |  North Dakota St.
 957  Kejia Ran                 =  +1.21      254  |   +1.41  597 |   -0.20 1837 |   +5.41 1043 |  Xavier
 958  Saroiya Ajomale           =  +1.21      361  |   +1.51  537 |   -0.30 1928 |   +0.44 1466 |  Indiana St.
 959  Fanta Kone                =  +1.21      269  |   -0.51 2039 |   +1.71  345 |   +1.44 1373 |  Sam Houston
 960  Lauryn Swann              =  +1.20      163  |   -0.07 1624 |   +1.28  533 |  +26.19  195 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Zoli Khalil               =  +1.20      264  |   +0.69 1010 |   +0.51 1114 |   +0.91 1419 |  Towson
 962  Ashleigh Battle           =  +1.20      200  |   -0.28 1844 |   +1.49  430 |   -7.42 2136 |  Charleston So.
 963  Orlagh Gormley            =  +1.20      465  |   +0.98  804 |   +0.22 1390 |   -4.85 1945 |  Providence
 964  Ava Andrews               =  +1.19      269  |   +0.74  973 |   +0.46 1157 |   +0.25 1481 |  Delaware
 965  Sanaa Tripp               =  +1.19      183  |   -0.34 1901 |   +1.54  402 |  +17.58  423 |  St. John's (NY)
 966  Ava Leroux                =  +1.19      236  |   +1.34  623 |   -0.15 1783 |   +3.24 1224 |  Robert Morris
 967  Hodaya Kabada             =  +1.19      127  |   +0.80  933 |   +0.39 1217 |   +3.26 1220 |  CSUN
 968  Myanna Hatchette          =  +1.19      382  |   +0.11 1455 |   +1.08  660 |   +4.77 1102 |  Siena
 969  Raevin Washington         =  +1.19      276  |   +1.38  610 |   -0.19 1829 |   +6.51  952 |  Duquesne
 970  Destinee Hooks            =  +1.19      367  |   +0.65 1045 |   +0.54 1094 |  +10.08  716 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Emma Blair                =  +1.19      206  |   +0.22 1361 |   +0.96  746 |   +5.20 1064 |  USC Upstate
 972  Sina Höllerl              =  +1.18      188  |   +0.85  901 |   +0.34 1268 |  +24.65  222 |  Oklahoma
 973  Stella Mavuanga           =  +1.18      186  |   +0.27 1326 |   +0.91  784 |   +6.69  938 |  Xavier
 974  Taylor Young              =  +1.18      379  |   +1.35  616 |   -0.17 1807 |   +3.95 1158 |  Oregon St.
 975  De'Naya Rippey            =  +1.18      272  |   +1.63  483 |   -0.45 2076 |   +7.04  906 |  Duquesne
 976  Ella Brow                 =  +1.18      139  |   +1.34  627 |   -0.16 1795 |  +16.68  455 |  Baylor
 977  Emily Robinson            =  +1.17      464  |   +1.45  571 |   -0.28 1915 |   +9.43  757 |  Arkansas
 978  Darrionna Howard          =  +1.17      215  |   +0.86  890 |   +0.30 1294 |   -2.01 1687 |  N.C. A&T
 979  Kira Reynolds             =  +1.16      192  |   +0.14 1432 |   +1.02  699 |  +14.29  537 |  Colorado
 980  Addie Biel                =  +1.16      217  |   +1.36  614 |   -0.20 1840 |   +0.10 1497 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jocelyne Grier            =  +1.15      488  |   +0.82  921 |   +0.33 1274 |   +3.31 1215 |  Boston College
 982  Kyiah Prestridge          =  +1.15      281  |   +1.57  506 |   -0.41 2037 |  +11.46  649 |  Arkansas
 983  Lizzy Gruber              =  +1.15      322  |   +1.41  592 |   -0.26 1895 |   -3.99 1859 |  Maine
 984  Carleigh Wenzel           =  +1.15      197  |   +0.25 1346 |   +0.90  795 |  +23.56  250 |  Virginia Tech
 985  Brooke Wilson             =  +1.15      267  |   -0.17 1724 |   +1.31  514 |   +4.41 1125 |  Army West Point
 986  Gabriella Kelley          =  +1.14      127  |   +0.66 1031 |   +0.48 1140 |   +9.52  751 |  Penn
 987  Kaylea Lacey              =  +1.14      316  |   +0.84  906 |   +0.30 1299 |   +2.00 1323 |  Wichita St.
 988  Brynna Pukis              =  +1.14      241  |   -0.07 1626 |   +1.21  578 |  +12.61  602 |  Idaho
 989  Abby Tuttle               =  +1.13      322  |   +0.90  851 |   +0.23 1370 |   -7.25 2126 |  UNI
 990  Jocelyn Land              =  +1.13      227  |   +1.23  679 |   -0.10 1733 |   -2.80 1754 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Reagan Hurst              =  +1.13      253  |   +1.06  758 |   +0.07 1552 |   +6.08  994 |  Massachusetts
 992  Savannah Stricker         =  +1.13      146  |   +0.13 1437 |   +1.01  711 |   +0.82 1427 |  New Mexico
 993  Talayah Walker            =  +1.13      429  |   +1.41  593 |   -0.28 1908 |   +2.70 1265 |  Georgia Tech
 994  Tish Blackwood            =  +1.13      206  |   -0.19 1749 |   +1.32  509 |   +8.06  839 |  Austin Peay
 995  Raven Preston             =  +1.13      196  |   +0.93  828 |   +0.20 1412 |   -0.17 1518 |  App State
 996  Raiane Dos Santos         =  +1.13      188  |   +0.88  873 |   +0.25 1349 |   +4.93 1091 |  Stony Brook
 997  Nevaeh Caffey             =  +1.13      494  |   +1.62  488 |   -0.49 2111 |   +8.56  809 |  Missouri
 998  Tamia Watkins             =  +1.13      312  |   +0.24 1349 |   +0.89  810 |   +3.36 1211 |  Elon
 999  Mackenzie Chatfield       =  +1.13      482  |   +0.59 1085 |   +0.54 1096 |   -2.56 1732 |  Washington St.
1000  Jeriyah Baines            =  +1.13      100  |   +0.64 1055 |   +0.49 1129 |   +0.68 1446 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Mariah Cross              =  +1.13      222  |   +0.90  852 |   +0.23 1381 |   +3.60 1195 |  Temple
1002  Esther Rodellar           =  +1.12      213  |   +0.42 1215 |   +0.71  964 |   +0.69 1444 |  Sam Houston
1003  Ramiyah Byrd              =  +1.12      114  |   +0.76  954 |   +0.37 1242 |  +14.62  519 |  Wake Forest
1004  Angelica Velez            =  +1.12      206  |   +0.72  990 |   +0.40 1208 |  +14.29  536 |  Syracuse
1005  Elina Aarnisalo           =  +1.12      264  |   +1.48  552 |   -0.36 1977 |   +5.52 1033 |  UCLA
1006  Amaya Williams            =  +1.11      163  |   +0.26 1336 |   +0.86  834 |  +20.55  331 |  Arizona St.
1007  Winner Bartholomew        =  +1.11      294  |   +0.56 1116 |   +0.56 1085 |   +7.35  879 |  Georgetown
1008  Heloisa Carrera           =  +1.11      306  |   +0.88  870 |   +0.23 1372 |  +18.69  391 |  Arizona St.
1009  Avery Watkins             =  +1.11      133  |   +0.26 1332 |   +0.85  842 |  +19.00  375 |  Pittsburgh
1010  Gianna Smith              =  +1.11      120  |   +1.16  713 |   -0.06 1693 |  +14.58  521 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kiera Pemberton           =  +1.11      338  |   +1.01  788 |   +0.10 1519 |   +5.32 1053 |  San Diego
1012  Bri Robinson              =  +1.10      220  |   +0.11 1459 |   +0.99  718 |   +8.87  788 |  South Dakota
1013  Macy Spencer              =  +1.10      436  |   -0.28 1836 |   +1.38  477 |   +6.32  965 |  VCU
1014  Layla-J Cameron           =  +1.10      145  |   +0.87  887 |   +0.24 1369 |   +1.74 1342 |  Central Ark.
1015  Gabby Robinson            =  +1.10      103  |   +0.32 1290 |   +0.78  899 |   +0.93 1417 |  Cal Poly
1016  Adama Badjie Coly         =  +1.10      206  |   +0.73  980 |   +0.37 1238 |   +6.85  928 |  FIU
1017  Destiny Bynum-Johnson     =  +1.10      346  |   +0.99  796 |   +0.11 1510 |   -2.29 1706 |  Howard
1018  Camila De Pool            =  +1.10      115  |   +0.18 1389 |   +0.91  788 |   +2.82 1254 |  Col. of Charleston
1019  Emmah McAmis              =  +1.09      323  |   +1.16  717 |   -0.06 1697 |   +5.42 1042 |  ETSU
1020  Sara Mangan               =  +1.09      326  |   +1.95  379 |   -0.85 2454 |   +6.02  995 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Summer Yancy              =  +1.09      360  |   +0.62 1063 |   +0.47 1150 |   +5.52 1035 |  George Mason
1022  Marta Moscarella          =  +1.09      183  |   +2.08  336 |   -0.99 2563 |   +7.88  853 |  Xavier
1023  Fiona Hastick             =  +1.09      306  |   +0.45 1189 |   +0.64 1010 |   +3.30 1216 |  Army West Point
1024  Giana Hoddinott           =  +1.09      205  |   +0.32 1289 |   +0.76  919 |   +6.32  966 |  Rider
1025  Kortney Doman             =  +1.08      407  |   +0.39 1238 |   +0.70  970 |   -0.97 1597 |  Southern Utah
1026  Kyla Bryant               =  +1.08      294  |   +0.55 1123 |   +0.54 1097 |   +2.77 1259 |  Ga. Southern
1027  Kate Amelotte             =  +1.08      221  |   -0.36 1922 |   +1.44  446 |   +0.52 1457 |  Creighton
1028  Meri Kanerva              =  +1.08      464  |   +0.09 1480 |   +0.99  724 |   +2.85 1250 |  Xavier
1029  Tierney Madigan           =  +1.08      315  |   +1.70  452 |   -0.62 2228 |   -3.21 1793 |  Milwaukee
1030  Ines Bettencourt          =  +1.08      363  |   -0.06 1614 |   +1.14  627 |   +1.89 1328 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Grace McDonough           =  +1.07      311  |   +1.21  690 |   -0.13 1765 |  +10.82  679 |  James Madison
1032  Yasmeen Schmidt           =  +1.06      199  |   +0.84  914 |   +0.23 1379 |   +8.25  821 |  Grand Canyon
1033  Ally Hollifield           =  +1.06      319  |   +0.07 1495 |   +0.99  720 |   +7.62  868 |  Western Caro.
1034  Samirah Mamoudou          =  +1.06      215  |   +1.67  463 |   -0.61 2212 |   -4.09 1866 |  Jacksonville
1035  Ivy Brown                 =  +1.06      277  |   +0.39 1236 |   +0.67  994 |  +13.64  561 |  Fresno St.
1036  Tiara Bellamy             =  +1.06      271  |   +0.66 1036 |   +0.40 1211 |   +6.78  930 |  UMBC
1037  Tessa Liggio              =  +1.05      320  |   +1.42  585 |   -0.37 1984 |   -0.17 1517 |  Bucknell
1038  Molly Rullo               =  +1.05      344  |   +0.90  854 |   +0.16 1460 |   +4.17 1144 |  Drexel
1039  Mia Broom                 =  +1.05      420  |   +1.09  743 |   -0.04 1671 |   +4.51 1118 |  Columbia
1040  Emma Haan                 =  +1.05      340  |   +1.95  376 |   -0.91 2504 |   +2.94 1240 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Ella Trinkaus             =  +1.05      204  |   +0.15 1416 |   +0.89  802 |   +5.27 1058 |  St. Bonaventure
1042  Yakiya Milton             =  +1.04      118  |   +0.65 1048 |   +0.40 1212 |  +15.20  498 |  Clemson
1043  Kyla Hollier              =  +1.04      114  |   +0.14 1424 |   +0.90  799 |  +14.15  542 |  Colorado St.
1044  Lyriq Mastin              =  +1.04      216  |   -0.00 1555 |   +1.04  689 |   +3.35 1212 |  Tennessee Tech
1045  Leah Keyes                =  +1.04      104  |   -0.17 1728 |   +1.21  581 |  +16.02  472 |  UNCW
1046  Maia Jones                =  +1.03      339  |   +2.54  218 |   -1.52 2865 |   +1.16 1395 |  Santa Clara
1047  Carmaya Bowman            =  +1.02      178  |   +0.11 1460 |   +0.92  781 |   -3.27 1797 |  Mercyhurst
1048  Gracyn Lovette            =  +1.02      377  |   +0.37 1255 |   +0.66 1001 |   -1.42 1632 |  Lehigh
1049  Rose Simpson              =  +1.02      210  |   +0.97  807 |   +0.05 1573 |   +1.32 1381 |  UNC Greensboro
1050  Shay Ijiwoye              =  +1.02      484  |   +0.88  865 |   +0.14 1476 |   -5.63 2013 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Bailey Flavell            =  +1.02      367  |   +0.85  896 |   +0.16 1451 |   -3.90 1849 |  Hawaii
1052  E'Marriha Johnson         =  +1.02      203  |   +1.67  460 |   -0.66 2256 |  +13.77  556 |  Louisiana Tech
1053  Laine McGurk              =  +1.02      342  |   +0.03 1540 |   +0.99  725 |   +4.33 1134 |  Drexel
1054  Talia Maxwell             =  +1.01      260  |   +1.66  467 |   -0.65 2251 |   +0.78 1431 |  Cal St. Fullerton
1055  Naylee Cortes             =  +1.01      195  |   +0.12 1448 |   +0.90  801 |  +12.19  618 |  UNCW
1056  CJ Latta                  =  +1.01      225  |   +1.61  493 |   -0.60 2203 |   +5.15 1067 |  Boise St.
1057  Ava Zediker               =  +1.01      453  |   +1.47  560 |   -0.46 2088 |   +0.10 1498 |  Creighton
1058  Alexis Cortez             =  +1.01      367  |   +0.93  829 |   +0.08 1544 |   +2.11 1314 |  Air Force
1059  Malia Lenz                =  +1.00      104  |   +0.83  917 |   +0.17 1448 |  +11.89  631 |  Vermont
1060  Maryn Archer              =  +1.00      101  |   +0.08 1489 |   +0.92  770 |  +11.83  633 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Elise Horne               =  +0.99      130  |   +0.84  911 |   +0.16 1458 |   -6.08 2049 |  UTRGV
1062  Chelsea Bishop            =  +0.99      209  |   +1.02  779 |   -0.03 1658 |   +1.58 1361 |  UT Arlington
1063  Pinja Paananen            =  +0.99      101  |   +0.30 1306 |   +0.69  972 |  +10.65  688 |  Sacramento St.
1064  Amari Worsham             =  +0.99      108  |   -0.23 1781 |   +1.22  575 |   +0.51 1458 |  Liberty
1065  Jade Jones                =  +0.99      301  |   -0.76 2255 |   +1.74  329 |   +6.92  921 |  Cincinnati
1066  Jessica Petrie            =  +0.98      188  |   +0.36 1265 |   +0.63 1026 |  +15.65  481 |  Indiana
1067  Destiny Thomas            =  +0.98      253  |   +0.80  935 |   +0.18 1434 |   +5.06 1077 |  Memphis
1068  Jing Xuan Zheng           =  +0.98      394  |   -0.38 1938 |   +1.37  485 |  -10.22 2326 |  Tennessee St.
1069  Allie Daniels             =  +0.98      258  |   +2.07  340 |   -1.09 2636 |  -12.21 2467 |  Wright St.
1070  Addison Rhodes            =  +0.98      266  |   +1.35  620 |   -0.37 1991 |  +11.01  663 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Olivia Olson              =  +0.98      393  |   +0.28 1322 |   +0.70  965 |   +5.63 1022 |  Marshall
1072  Kayl Petersen             =  +0.98      344  |   +0.65 1043 |   +0.33 1278 |   +4.32 1135 |  Marquette
1073  Krista Lukasevica         =  +0.98      183  |   -0.27 1822 |   +1.25  556 |   +3.36 1210 |  UTEP
1074  Marta Fernandez           =  +0.97      240  |   +1.11  733 |   -0.14 1775 |   +6.20  982 |  Cincinnati
1075  Paulina Hernandez         =  +0.97      260  |   +0.43 1207 |   +0.55 1088 |   -2.47 1723 |  Youngstown St.
1076  Kaylyn Buchanon           =  +0.97      109  |   +0.69 1012 |   +0.28 1316 |   +5.28 1057 |  Western Mich.
1077  Brooke Nichelson          =  +0.97      176  |   +0.50 1159 |   +0.48 1142 |   +7.92  849 |  Eastern Ky.
1078  Avery Sussex              =  +0.97      377  |   +0.36 1260 |   +0.61 1039 |   +0.03 1502 |  UC Davis
1079  Dora Kastl                =  +0.97      224  |   +1.20  696 |   -0.23 1861 |   +6.43  958 |  Yale
1080  Raina McGowens            =  +0.97      348  |   +0.42 1211 |   +0.55 1087 |   +8.82  791 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Amelia Pfeiffer           =  +0.96      151  |   +0.39 1237 |   +0.57 1068 |   +6.25  976 |  Tennessee Tech
1082  Chikae Desdunes           =  +0.96      194  |   +0.09 1473 |   +0.87  827 |  +18.95  377 |  Rutgers
1083  Amina Gray                =  +0.96      430  |   +0.16 1408 |   +0.80  878 |   +0.74 1437 |  Arkansas St.
1084  Alannah Nerocker          =  +0.96      259  |   -1.60 2804 |   +2.56  111 |   +0.43 1468 |  Bethune-Cookman
1085  Kennedy Holman            =  +0.96      147  |   -0.74 2239 |   +1.70  347 |  +12.60  603 |  Oregon
1086  Asani Ceaser              =  +0.95      217  |   +0.85  902 |   +0.10 1512 |   +3.16 1228 |  Harvard
1087  Savanna Creal             =  +0.95      261  |   +0.94  821 |   +0.01 1609 |   +3.85 1169 |  Vermont
1088  Jazmyne Jackson           =  +0.95      348  |   +1.72  442 |   -0.77 2365 |   -0.64 1564 |  Louisiana
1089  Paris Gilmore             =  +0.95      184  |   +0.96  815 |   -0.01 1632 |   +8.26  819 |  Marshall
1090  Abigail Casper            =  +0.95      192  |   +0.46 1174 |   +0.49 1134 |   -0.23 1525 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Monet Dance               =  +0.95      225  |   +0.28 1317 |   +0.67  993 |   +5.40 1044 |  William & Mary
1092  Krystal Arnason           =  +0.95      254  |   +0.03 1533 |   +0.92  780 |   +2.53 1282 |  Idaho St.
1093  Jovana Jevtovic           =  +0.95      137  |   +0.90  849 |   +0.04 1581 |  +16.61  457 |  California
1094  Athena Tomlinson          =  +0.95      474  |   +0.17 1397 |   +0.78  905 |   +3.28 1217 |  Boston College
1095  Jessica Ajayi             =  +0.94      135  |   +0.84  909 |   +0.10 1514 |   +7.98  844 |  San Diego
1096  Asha Nightingale          =  +0.94      208  |   +0.12 1442 |   +0.82  866 |   +4.73 1106 |  Davidson
1097  Kynnedi Davis             =  +0.94      349  |   +0.87  875 |   +0.07 1556 |   +6.40  961 |  Southern Ill.
1098  Jayda McNabb              =  +0.94      391  |   +0.49 1165 |   +0.45 1161 |   +2.06 1318 |  Air Force
1099  Emma Leon                 =  +0.94      140  |   +0.71  997 |   +0.23 1374 |   -0.75 1572 |  Liberty
1100  Kailyn Gilbert            =  +0.94      464  |   -0.20 1759 |   +1.14  626 |   +8.95  781 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Madison Naro              =  +0.93      294  |   +0.26 1340 |   +0.68  986 |   +6.56  948 |  UC Santa Barbara
1102  Meredith Tippner          =  +0.93      338  |   -0.26 1816 |   +1.19  586 |   +7.00  911 |  High Point
1103  Mia Kalich                =  +0.93      295  |   +0.50 1156 |   +0.43 1180 |   -0.53 1553 |  Youngstown St.
1104  Eleonora Villa            =  +0.93      384  |   -0.29 1854 |   +1.22  573 |   -2.95 1769 |  Washington St.
1105  Amiyah Buchanan           =  +0.92      217  |   +0.66 1033 |   +0.26 1344 |   -4.48 1914 |  Southern Ind.
1106  Keira Scott               =  +0.92      223  |   -0.27 1827 |   +1.19  589 |  +15.09  502 |  Syracuse
1107  Olivia Ostoni             =  +0.92      227  |   -0.22 1772 |   +1.14  623 |   -0.64 1563 |  La Salle
1108  Kennedy Harris            =  +0.91      265  |   -0.01 1561 |   +0.92  778 |  +13.27  578 |  West Virginia
1109  Kendall Perry             =  +0.91      119  |   -0.04 1595 |   +0.95  751 |  +12.09  624 |  Georgetown
1110  Hadley Thul               =  +0.91      306  |   +1.52  533 |   -0.61 2215 |   -0.77 1574 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Erica Carr                =  +0.91      276  |   +0.79  941 |   +0.12 1497 |   -8.98 2242 |  Northwestern St.
1112  Ja'Kyah Smith             =  +0.91      297  |   -0.25 1800 |   +1.16  609 |  +17.37  434 |  Tulane
1113  Caia Rose                 =  +0.91      214  |   -0.01 1566 |   +0.92  777 |  +18.80  385 |  Wisconsin
1114  KaMyra Barber             =  +0.91      229  |   +0.31 1299 |   +0.59 1051 |   +4.52 1116 |  North Texas
1115  Millie Pearson            =  +0.90      128  |   +0.62 1061 |   +0.28 1317 |   -8.78 2233 |  Morehead St.
1116  Maliyah Meeks             =  +0.90      163  |   +0.77  949 |   +0.14 1483 |   -2.82 1758 |  Troy
1117  Laia Crespin Pastor       =  +0.90      348  |   +1.07  752 |   -0.17 1808 |   +5.73 1014 |  VCU
1118  Courtenay Lee             =  +0.90      110  |   -0.24 1787 |   +1.14  631 |   -9.38 2272 |  Southeast Mo. St.
1119  Carletta Bennett          =  +0.90      344  |   +0.84  913 |   +0.06 1561 |   -0.50 1548 |  Binghamton
1120  Ivona Djikanovic          =  +0.89      329  |   +0.96  814 |   -0.06 1702 |   +5.34 1051 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Jasmyn Lott               =  +0.89      341  |   +1.19  703 |   -0.29 1922 |   -1.46 1634 |  UNLV
1122  Aurelie Vanderstraeten    =  +0.89      236  |   +0.28 1318 |   +0.61 1040 |   +0.22 1485 |  Bowling Green
1123  Filippa Tilliander        =  +0.89      151  |   -0.85 2332 |   +1.74  331 |  +10.47  695 |  Oregon
1124  Elisabeth Aegisdottir     =  +0.89      224  |   +0.67 1029 |   +0.22 1389 |   -3.17 1788 |  Liberty
1125  Princess Okafor Nweze     =  +0.88      173  |   +0.38 1240 |   +0.50 1118 |   -0.53 1554 |  CSUN
1126  Kaelyn Hamilton           =  +0.88      341  |   +1.55  519 |   -0.67 2265 |   +7.30  881 |  Houston
1127  Helena Danielewicz        =  +0.88      250  |   +0.89  858 |   -0.01 1639 |   +7.45  875 |  Wake Forest
1128  Greta Ramon               =  +0.88      184  |   -0.28 1837 |   +1.16  611 |   +0.60 1452 |  North Ala.
1129  Kadidia Toure             =  +0.88      133  |   +1.19  702 |   -0.31 1934 |  +21.07  314 |  Wisconsin
1130  Helen Holley              =  +0.87      208  |   +0.43 1200 |   +0.44 1174 |   -3.84 1843 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Evyn Carrier              =  +0.87      190  |   +1.38  606 |   -0.51 2134 |   +9.95  721 |  UIC
1132  Piper Engelby             =  +0.86      330  |   -0.36 1917 |   +1.22  569 |   +6.25  974 |  NJIT
1133  Tamya Smith               =  +0.86      238  |   +1.78  428 |   -0.92 2510 |   +3.84 1170 |  Memphis
1134  Evie Bruce                =  +0.86      150  |   +0.73  978 |   +0.13 1491 |  +10.85  675 |  Chattanooga
1135  Shamira Morton            =  +0.86      177  |   +0.93  832 |   -0.07 1706 |   +3.49 1201 |  Seton Hall
1136  Ava Card                  =  +0.85      236  |   +0.64 1051 |   +0.21 1398 |   +9.46  754 |  Chattanooga
1137  Sophia Askew-Goncalves    =  +0.85      115  |   +0.72  993 |   +0.14 1479 |  -10.99 2389 |  Grambling
1138  Kirston Verhulst          =  +0.85      377  |   +0.70 1003 |   +0.15 1465 |   -0.20 1522 |  Middle Tenn.
1139  Lilli Barnes              =  +0.85      346  |   +1.08  747 |   -0.23 1862 |   -3.45 1816 |  Ball St.
1140  Bailey Tabeling           =  +0.85      288  |   +0.76  951 |   +0.09 1540 |   -0.96 1596 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Ellie McDermid            =  +0.85      445  |   -0.66 2176 |   +1.51  417 |   -1.20 1616 |  Bradley
1142  Denza Allen               =  +0.85      287  |   +1.11  734 |   -0.26 1902 |   -6.81 2095 |  Valparaiso
1143  Kaemyn Bekemeier          =  +0.85      423  |   -0.66 2179 |   +1.51  415 |   +5.63 1024 |  Missouri St.
1144  Nataliyah Gray            =  +0.84      222  |   +0.14 1426 |   +0.70  967 |  +14.78  510 |  Tulane
1145  Beautiful Waheed          =  +0.84      249  |   -0.40 1961 |   +1.25  558 |   +9.72  738 |  Arkansas
1146  Cerina Rolle              =  +0.84      423  |   +0.92  834 |   -0.08 1721 |   -1.81 1670 |  FGCU
1147  Ajong Lual                =  +0.84      100  |   -0.02 1576 |   +0.86  831 |   +9.32  764 |  Sacramento St.
1148  Laterria Green            =  +0.84      103  |   +0.09 1481 |   +0.75  928 |   +1.10 1404 |  Longwood
1149  Taya Ellis                =  +0.83      246  |   -0.29 1848 |   +1.12  637 |  +18.53  399 |  Butler
1150  Marina Radocaj            =  +0.83      175  |   -0.32 1876 |   +1.15  617 |   +1.50 1366 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Aurora Almón              =  +0.83      126  |   -0.16 1716 |   +0.99  723 |  +15.60  484 |  Florida
1152  Danae Powell              =  +0.83      332  |   -1.33 2673 |   +2.16  195 |   +6.02  996 |  LMU (CA)
1153  Makena Christian          =  +0.83      179  |   +0.86  893 |   -0.03 1655 |  +23.93  235 |  Minnesota
1154  Casey Harter              =  +0.83      493  |   +2.26  281 |   -1.44 2823 |   +4.38 1127 |  Northwestern
1155  Bailey Hape               =  +0.82      161  |   -0.06 1610 |   +0.88  819 |   -3.74 1830 |  Samford
1156  Cail Jahnke               =  +0.82      109  |   -0.18 1736 |   +1.00  714 |  +18.32  405 |  Colorado
1157  Mya Kone                  =  +0.82      428  |   -0.71 2216 |   +1.53  403 |   +0.67 1447 |  Middle Tenn.
1158  Angelina Nice             =  +0.81      334  |   -1.19 2593 |   +2.01  244 |   -6.17 2055 |  Radford
1159  Hilary Behrens            =  +0.81      129  |   +1.82  415 |   -1.01 2579 |   +0.64 1449 |  South Dakota St.
1160  Ashleigh Connor           =  +0.81      352  |   +0.50 1153 |   +0.31 1291 |  +10.44  698 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Pien Steenbergen          =  +0.81      209  |   -0.71 2214 |   +1.52  412 |   +8.09  834 |  Texas A&M
1162  Yu Han Lin                =  +0.81      360  |   +0.81  928 |   -0.01 1630 |   +2.49 1284 |  Marquette
1163  Gerda Raulusaityte        =  +0.81      273  |   +0.39 1233 |   +0.41 1202 |   +4.98 1086 |  Arizona
1164  Erin Condron              =  +0.81      313  |   +0.17 1398 |   +0.64 1015 |   +0.94 1415 |  UC San Diego
1165  Lexi Carlsen              =  +0.80      285  |   +1.19  700 |   -0.39 2003 |   -0.43 1545 |  Drake
1166  Awa Fane                  =  +0.80      173  |   -0.63 2147 |   +1.43  454 |   +5.46 1039 |  Stony Brook
1167  Ann Zachariah             =  +0.80      272  |   +0.83  919 |   -0.03 1652 |   +8.66  802 |  VCU
1168  Evelyn McKnight           =  +0.80      290  |   +0.46 1175 |   +0.33 1270 |   -1.70 1661 |  Youngstown St.
1169  Zoe Shaw                  =  +0.80      120  |   +0.54 1124 |   +0.26 1347 |  +13.23  580 |  UC Santa Barbara
1170  Ritorya Tamilo            =  +0.79      316  |   -0.13 1682 |   +0.92  772 |   -4.22 1882 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Deborah Davenport         =  +0.79      152  |   -1.02 2456 |   +1.81  302 |  +18.38  404 |  Arizona St.
1172  Crislyn Rose              =  +0.79      458  |   +1.64  477 |   -0.85 2451 |   +0.32 1476 |  Arkansas St.
1173  Angela Williams           =  +0.79      281  |   +0.30 1304 |   +0.49 1133 |   +5.35 1050 |  UMBC
1174  Gabbie Grooms             =  +0.79      303  |   +0.03 1535 |   +0.76  922 |   +8.62  805 |  Chattanooga
1175  Macey Fegan               =  +0.78      333  |   +1.10  738 |   -0.31 1936 |   -6.14 2052 |  Akron
1176  Stella Sakalas            =  +0.78      116  |   +0.99  801 |   -0.21 1848 |  +18.87  381 |  BYU
1177  Shariah Gailes            =  +0.78      264  |   +0.88  871 |   -0.10 1734 |   -1.13 1609 |  Canisius
1178  Cori Allen                =  +0.78      260  |   +0.88  867 |   -0.10 1737 |   +7.04  904 |  Dayton
1179  Yahmani McKayle           =  +0.78      410  |   +0.12 1446 |   +0.66  999 |   +2.14 1311 |  Massachusetts
1180  Sharnecce Currie-Jelks    =  +0.77      390  |   +1.59  498 |   -0.81 2408 |  +10.16  710 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Reagan Jackson            =  +0.77      237  |   -0.13 1680 |   +0.90  797 |   +5.15 1068 |  Cincinnati
1182  Juliana Rodger            =  +0.77      199  |   +1.41  595 |   -0.63 2237 |   -2.81 1755 |  Morehead St.
1183  Brilee Price              =  +0.77      198  |   -0.45 1995 |   +1.22  568 |   +4.99 1084 |  Austin Peay
1184  Anna Foley                =  +0.77      244  |   +0.83  916 |   -0.06 1696 |   -0.16 1516 |  Villanova
1185  Amanda Muse               =  +0.77      118  |   +0.63 1057 |   +0.14 1480 |  +17.11  445 |  UCLA
1186  Kyra Anderson             =  +0.77      300  |   +0.74  968 |   +0.02 1597 |  +16.78  453 |  Texas St.
1187  Seleh Harmon              =  +0.77      307  |   +1.17  710 |   -0.40 2021 |   +4.97 1087 |  Pepperdine
1188  Emerie Bohanon            =  +0.76      138  |   +0.81  927 |   -0.05 1680 |   +4.54 1115 |  Central Ark.
1189  Samara Morrow             =  +0.76      175  |   +1.37  611 |   -0.61 2217 |  +13.48  569 |  Abilene Christian
1190  Rylie Hite                =  +0.76      234  |   +0.84  908 |   -0.08 1719 |   -0.11 1511 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Brianna Mead              =  +0.76      277  |   +1.09  742 |   -0.33 1950 |   -3.29 1799 |  North Florida
1192  Aili Tanke                =  +0.75      383  |   +0.40 1227 |   +0.35 1255 |   -5.88 2031 |  Nevada
1193  Alli Robertson            =  +0.75      113  |   +0.97  809 |   -0.22 1853 |   -0.72 1570 |  Southern Ind.
1194  Kearra Jones              =  +0.75      248  |   -0.39 1952 |   +1.15  620 |   -0.44 1546 |  Howard
1195  Sophia Loden              =  +0.75      297  |   +1.12  732 |   -0.37 1985 |   -4.96 1954 |  Southern Ind.
1196  Trinity Rowe              =  +0.74      331  |   +1.42  582 |   -0.68 2275 |   -0.37 1537 |  Western Ky.
1197  Princess Moody            =  +0.74      417  |   -1.59 2797 |   +2.33  151 |   -4.70 1938 |  Providence
1198  Lia Anderson              =  +0.74      146  |   +0.17 1395 |   +0.57 1073 |   +5.37 1047 |  Ga. Southern
1199  Reese Zemitis             =  +0.74      351  |   +1.16  714 |   -0.42 2045 |   -1.12 1608 |  Bucknell
1200  Layla Hays                =  +0.73      107  |   -0.40 1955 |   +1.13  634 |  +22.46  277 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Maddy Potts               =  +0.73      215  |   -0.11 1662 |   +0.84  849 |   -2.41 1716 |  Saint Joseph's
1202  Jordyn DeVaughn           =  +0.73      302  |   +0.63 1060 |   +0.10 1525 |   +2.80 1257 |  Air Force
1203  Amya Moody                =  +0.72      117  |   +0.59 1091 |   +0.13 1485 |   -0.39 1542 |  CSUN
1204  Tristan Rickenbacker      =  +0.72      170  |   +0.51 1145 |   +0.21 1403 |   +0.34 1472 |  East Carolina
1205  Olivia Fleming            =  +0.72      301  |   -0.06 1613 |   +0.78  901 |   -1.08 1604 |  Lehigh
1206  Aolani Woldai             =  +0.71      267  |   -0.82 2302 |   +1.53  404 |   +3.56 1199 |  UTEP
1207  Zachara Perkins           =  +0.71      429  |   +0.92  836 |   -0.20 1844 |  +16.67  456 |  Rutgers
1208  Jaelynn Scott             =  +0.71      104  |   -0.03 1590 |   +0.74  931 |  +20.37  333 |  Tulsa
1209  Kaylee Yarbrough          =  +0.71      294  |   +0.48 1171 |   +0.23 1371 |   -5.20 1975 |  Samford
1210  Julia Karpell             =  +0.71      202  |   +0.51 1150 |   +0.20 1408 |   +5.80 1010 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Maren Westin              =  +0.71      126  |   +0.20 1381 |   +0.50 1116 |   +7.76  861 |  Green Bay
1212  Believe Tshibangu         =  +0.70      207  |   +0.25 1345 |   +0.45 1164 |   -6.15 2053 |  Eastern Mich.
1213  Angela Carroll            =  +0.69      261  |   +0.87  878 |   -0.18 1821 |   +1.71 1346 |  Arkansas St.
1214  Sofia Alonso              =  +0.69      383  |   +2.45  241 |   -1.76 2953 |   +5.93 1003 |  California Baptist
1215  Olivia Moore              =  +0.68      231  |   +0.97  808 |   -0.29 1918 |  -10.75 2357 |  Northern Ariz.
1216  Angelina Hodgens          =  +0.68      112  |   -0.42 1974 |   +1.10  651 |   -6.65 2084 |  Sacred Heart
1217  Felicia Jacobs            =  +0.67      208  |   -1.16 2565 |   +1.84  296 |   +3.89 1165 |  Hofstra
1218  Samantha Serrano          =  +0.67      214  |   -0.25 1796 |   +0.92  773 |   -0.80 1580 |  East Texas A&M
1219  Eva Levingston            =  +0.67      220  |   +0.85  904 |   -0.17 1814 |   -1.66 1654 |  Robert Morris
1220  Jaeda Murphy              =  +0.67      319  |   -0.02 1582 |   +0.70  969 |   -3.42 1810 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jocelyn Schiller          =  +0.67      323  |   +0.75  955 |   -0.09 1727 |   -0.35 1534 |  North Dakota St.
1222  Carmen Morales Romero     =  +0.67      243  |   +1.15  718 |   -0.48 2103 |   +8.12  830 |  Southern Ill.
1223  Jayla McClinton           =  +0.67      225  |   +1.38  605 |   -0.72 2304 |   -1.24 1619 |  SIUE
1224  Vanessa Harris            =  +0.67      403  |   +0.67 1024 |   -0.01 1633 |  +11.38  653 |  Florida
1225  Emma Zuccon               =  +0.66      220  |   +0.70 1001 |   -0.04 1669 |   -4.48 1913 |  UAlbany
1226  Kennedy Umeh              =  +0.66      144  |   -0.18 1734 |   +0.83  853 |   -5.61 2011 |  Stanford
1227  Soma Okolo                =  +0.66      125  |   +0.85  898 |   -0.19 1832 |  +21.42  302 |  Miami (FL)
1228  Sammie Wagner             =  +0.65      293  |   +1.48  548 |   -0.83 2426 |   +2.74 1260 |  San Diego
1229  Amourie Porter            =  +0.65      328  |   +0.63 1056 |   +0.02 1602 |   +8.81  795 |  South Fla.
1230  Francesca Baldassarre     =  +0.65      128  |   +0.22 1359 |   +0.43 1182 |  +23.76  245 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jania Akins               =  +0.65      138  |   -0.08 1630 |   +0.72  950 |   -2.26 1705 |  Canisius
1232  Daisia Mitchell           =  +0.65      268  |   -1.39 2709 |   +2.04  235 |   -2.22 1699 |  App State
1233  Sumayah Sugapong          =  +0.65      374  |   +0.76  953 |   -0.11 1748 |   +6.14  987 |  Arizona
1234  PATIENCE JOHN             =  +0.64      123  |   +0.20 1380 |   +0.44 1170 |  -12.07 2460 |  UMES
1235  Doneelah Washington       =  +0.64      310  |   +0.07 1493 |   +0.57 1070 |  +19.55  354 |  Ole Miss
1236  Morgan Hawkins            =  +0.64      221  |   +0.42 1212 |   +0.22 1387 |  -12.39 2474 |  Northern Ariz.
1237  Samira Khalil             =  +0.63      122  |   +1.90  390 |   -1.27 2748 |   +3.28 1218 |  Elon
1238  Larissa Hubbard           =  +0.62      143  |   -1.37 2692 |   +1.99  248 |   +5.07 1075 |  Lamar University
1239  Tina Njike                =  +0.62      320  |   -0.02 1579 |   +0.64 1009 |   +5.22 1060 |  Penn
1240  Mahliya Wilson            =  +0.62      106  |   +0.20 1379 |   +0.41 1201 |   +1.08 1406 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Zoe Stewart               =  +0.61      474  |   +0.85  897 |   -0.24 1873 |   -2.00 1686 |  Howard
1242  Jasmine Timmerson         =  +0.61      190  |   -0.30 1864 |   +0.92  779 |   +3.96 1157 |  Davidson
1243  Lauren Bailey             =  +0.61      166  |   -0.83 2309 |   +1.44  450 |  +12.01  626 |  Furman
1244  Madisyn Jordan            =  +0.61      182  |   -0.46 1997 |   +1.07  667 |   +6.69  937 |  Wake Forest
1245  Kimmie Hicks              =  +0.61      162  |   +0.54 1125 |   +0.08 1547 |  +10.45  697 |  UNCW
1246  Avory DeCoite             =  +0.61      122  |   +0.14 1427 |   +0.47 1152 |   -0.83 1585 |  Montana
1247  Ilse de Vries             =  +0.61      178  |   +0.37 1254 |   +0.24 1364 |   -3.33 1803 |  Stanford
1248  Elizabeth Gentry          =  +0.61      285  |   -1.31 2661 |   +1.92  270 |   +1.43 1375 |  Utah Valley
1249  Luna Ueda                 =  +0.61      398  |   -0.12 1678 |   +0.73  944 |   +3.89 1163 |  Eastern Ky.
1250  Zuri Ransom               =  +0.61      273  |   -0.18 1733 |   +0.78  900 |   +0.28 1480 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Charlotte Tuhy            =  +0.60      134  |   +0.47 1172 |   +0.13 1487 |   -3.12 1782 |  Stanford
1252  Whitney Hart              =  +0.60      260  |   +0.47 1173 |   +0.13 1486 |   +5.68 1017 |  Southern Miss.
1253  Olivia Kulyk              =  +0.60      239  |   -0.38 1932 |   +0.97  734 |   +5.05 1078 |  Fordham
1254  Belle Ratliff             =  +0.59      228  |   +0.10 1469 |   +0.50 1119 |   -4.37 1897 |  North Florida
1255  Sarah Miller              =  +0.59      209  |   -0.44 1989 |   +1.04  692 |   +3.74 1180 |  UC Irvine
1256  Kylie Ray                 =  +0.59      467  |   +0.91  841 |   -0.32 1942 |   +2.43 1291 |  San Diego
1257  Madison Howard            =  +0.59      210  |   +1.40  601 |   -0.81 2405 |   +8.41  813 |  Syracuse
1258  Kylee Hunt                =  +0.59      355  |   -0.60 2126 |   +1.19  590 |   -6.65 2083 |  ULM
1259  Karolina Padilla          =  +0.59      227  |   -0.62 2143 |   +1.21  580 |   -5.41 1998 |  Denver
1260  Marta Forsline            =  +0.58      334  |   +0.44 1195 |   +0.14 1478 |   -1.15 1612 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Shy Hawkins               =  +0.58      112  |   -0.78 2269 |   +1.36  488 |  +17.12  444 |  Syracuse
1262  Kaitlin Cassidy           =  +0.58      191  |   +0.30 1302 |   +0.27 1324 |   -2.30 1708 |  SIUE
1263  Reagan Wilson             =  +0.58      185  |   +0.79  940 |   -0.22 1854 |   +3.64 1190 |  Toledo
1264  Mallory Miller            =  +0.58      150  |   +0.74  971 |   -0.17 1802 |  +19.95  343 |  Florida
1265  Emilie Bessell            =  +0.58      320  |   +0.48 1167 |   +0.09 1531 |   +3.48 1205 |  Davidson
1266  Makayla Jackson           =  +0.57      420  |   -0.49 2030 |   +1.07  669 |   -3.37 1806 |  Detroit Mercy
1267  Mary-Kate Tshibuabua      =  +0.57      294  |   +1.09  745 |   -0.51 2133 |   +5.99  998 |  George Mason
1268  Claudia Acin              =  +0.57      165  |   +2.03  351 |   -1.46 2840 |   -3.16 1787 |  Liberty
1269  Bailey Barnhard           =  +0.57      370  |   +0.38 1244 |   +0.19 1425 |   +3.74 1181 |  San Diego St.
1270  Chauncey Andersen         =  +0.57      196  |   -0.35 1903 |   +0.91  785 |   +7.48  871 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Cambree Blackham          =  +0.56      325  |   -0.56 2092 |   +1.12  642 |   -0.15 1514 |  Utah Valley
1272  Teagan Erickson           =  +0.56      141  |   +0.32 1292 |   +0.24 1366 |   +0.28 1479 |  Montana St.
1273  Emma Lizotte              =  +0.56      125  |   -0.25 1801 |   +0.81  872 |   +0.56 1454 |  Holy Cross
1274  Isaline Alexander         =  +0.56      142  |   +0.57 1104 |   -0.01 1641 |  +23.37  256 |  Michigan St.
1275  Naomy Zonzon-Huyghe       =  +0.55      192  |   -1.06 2489 |   +1.61  378 |   +5.17 1066 |  UC Santa Barbara
1276  Akeelah Lafleur           =  +0.55      125  |   -0.22 1767 |   +0.77  918 |   +3.38 1208 |  Towson
1277  Gabby Reynolds            =  +0.54      361  |   +1.15  720 |   -0.60 2206 |   +3.89 1167 |  George Washington
1278  Ayala Oren                =  +0.54      435  |   +0.16 1402 |   +0.37 1236 |   +4.80 1100 |  Duquesne
1279  Isabella Wesley           =  +0.54      294  |   +0.35 1269 |   +0.19 1431 |   +0.03 1503 |  Brown
1280  Jacklynn Hosier           =  +0.54      327  |   +1.26  669 |   -0.72 2308 |   +2.69 1266 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Olivia O'Meally           =  +0.53      123  |   -0.69 2199 |   +1.23  567 |   +6.49  956 |  NJIT
1282  Francesca Schiro          =  +0.53      363  |   +0.52 1141 |   +0.02 1604 |   +0.20 1487 |  Siena
1283  Jordan Barnes             =  +0.53      111  |   +0.55 1120 |   -0.02 1647 |   +4.38 1128 |  Rider
1284  Carrington Jones          =  +0.53      320  |   +0.74  972 |   -0.21 1850 |  -14.24 2566 |  Southeast Mo. St.
1285  Milana Nenadic            =  +0.53      108  |   +1.05  766 |   -0.52 2138 |   +0.72 1440 |  Seattle U
1286  Addisen Mastriano         =  +0.53      107  |   +0.15 1419 |   +0.38 1223 |   -5.51 2002 |  Detroit Mercy
1287  Indiah Hutchinson         =  +0.53      107  |   +0.53 1130 |   -0.00 1627 |   -0.71 1568 |  Howard
1288  Danika Galea              =  +0.52      106  |   +0.08 1484 |   +0.45 1166 |   -3.14 1785 |  Utah St.
1289  Alli Zajac                =  +0.52      186  |   +1.56  510 |   -1.04 2606 |   -7.08 2112 |  Eastern Mich.
1290  Terrayah McCoy            =  +0.52      250  |   +1.23  681 |   -0.70 2294 |   -3.81 1839 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Natalie Ramsey            =  +0.52      124  |   +0.09 1472 |   +0.43 1186 |   +5.88 1005 |  South Dakota
1292  Ari Woodard               =  +0.52      311  |   +0.72  989 |   -0.20 1838 |   +1.61 1356 |  Seton Hall
1293  Luisa Vydrova             =  +0.52      300  |   -0.37 1929 |   +0.89  806 |   +4.60 1110 |  Yale
1294  Grace Booth               =  +0.52      318  |   +1.03  776 |   -0.51 2125 |   +2.95 1239 |  USC Upstate
1295  Brittany Harshaw          =  +0.52      386  |   +0.98  806 |   -0.46 2090 |   +7.68  864 |  Kansas
1296  Hanna Medina Kajevic      =  +0.52      201  |   -1.84 2935 |   +2.35  143 |   +3.22 1225 |  Cleveland St.
1297  Alden Yergey              =  +0.51      192  |   +0.79  942 |   -0.28 1909 |   +7.97  845 |  UMBC
1298  Janae Kent                =  +0.51      313  |   +0.58 1101 |   -0.06 1698 |   +5.06 1076 |  Texas A&M
1299  KK Brodie                 =  +0.51      269  |   -0.23 1779 |   +0.74  933 |   -7.60 2155 |  Belmont
1300  Miyah Verse               =  +0.51      372  |   +0.21 1367 |   +0.30 1303 |   +7.09  898 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Eve Alexander             =  +0.50      181  |   -0.31 1866 |   +0.81  871 |   -0.89 1590 |  FGCU
1302  Nia Scott                 =  +0.50      339  |   -0.27 1824 |   +0.78  909 |   +6.94  920 |  Bryant
1303  Grace Hintz               =  +0.50      258  |   +1.35  618 |   -0.85 2452 |   +0.17 1491 |  Weber St.
1304  Lev Feiman                =  +0.50      259  |   -0.18 1743 |   +0.68  981 |   +3.59 1196 |  UC San Diego
1305  Aicha Bah                 =  +0.49      290  |   +0.35 1272 |   +0.15 1470 |   -3.09 1777 |  Washington St.
1306  Eleecia Carter            =  +0.49      291  |   +1.04  773 |   -0.54 2159 |   +4.96 1088 |  UAB
1307  Mikayla Werner            =  +0.49      313  |   -1.01 2450 |   +1.50  418 |   -0.87 1588 |  St. Thomas (MN)
1308  Carmen Richardson         =  +0.49      290  |   -1.17 2572 |   +1.66  364 |   +4.54 1113 |  ETSU
1309  Grace Mbugua              =  +0.49      143  |   +0.22 1364 |   +0.27 1327 |  +23.56  249 |  Louisville
1310  Jada Gay                  =  +0.49      237  |   -0.25 1795 |   +0.74  938 |   +7.17  891 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Journee Harris            =  +0.49      102  |   +0.14 1420 |   +0.35 1258 |   -5.22 1978 |  Southeast Mo. St.
1312  Breauna Ware              =  +0.49      387  |   +0.32 1293 |   +0.17 1442 |   +4.18 1140 |  Wake Forest
1313  Marta Guilera             =  +0.49      247  |   -0.39 1951 |   +0.88  821 |   -2.82 1756 |  Winthrop
1314  Caroline Mullins          =  +0.48      307  |   +0.96  812 |   -0.48 2097 |   -2.48 1725 |  Coastal Carolina
1315  Maja Uranker              =  +0.48      112  |   +0.42 1209 |   +0.06 1560 |  +22.29  281 |  Miami (FL)
1316  Erin Rodgers              =  +0.48      266  |   +0.74  970 |   -0.26 1900 |   +0.63 1451 |  Fla. Atlantic
1317  Gabriela Escorial Ferrero =  +0.48      186  |   +0.44 1192 |   +0.03 1589 |   +2.53 1283 |  Seattle U
1318  Gabby Wilke               =  +0.48      236  |   -0.34 1900 |   +0.82  865 |   -4.34 1894 |  Loyola Chicago
1319  Francie Morris            =  +0.47      279  |   +0.34 1278 |   +0.14 1482 |   -5.04 1960 |  Samford
1320  Alyvia McCorkle           =  +0.47      301  |   +0.72  992 |   -0.25 1885 |   +4.54 1114 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Jordan Ode                =  +0.47      385  |   +1.17  711 |   -0.70 2291 |   +0.83 1426 |  Georgia Tech
1322  Tahira Muhammad           =  +0.47      183  |   +0.53 1127 |   -0.07 1704 |   +0.79 1430 |  Dartmouth
1323  Dominique Nesland         =  +0.47      257  |   +1.66  468 |   -1.20 2704 |   -5.14 1968 |  Montana
1324  Janessa Kelley            =  +0.47      179  |   -0.16 1709 |   +0.62 1032 |  -14.03 2555 |  Alabama A&M
1325  Anjanae Richardson        =  +0.47      316  |   +0.92  835 |   -0.46 2078 |   +2.92 1242 |  Memphis
1326  E'Zaria Adams             =  +0.46      235  |   +1.92  384 |   -1.46 2838 |   -3.94 1854 |  IU Indy
1327  Ofir Parpara              =  +0.46      121  |   +0.21 1369 |   +0.25 1352 |   -2.25 1703 |  Akron
1328  Molly Ladwig              =  +0.46      229  |   -0.51 2040 |   +0.97  742 |   +9.60  744 |  Arizona
1329  Cora Horvath              =  +0.46      297  |   +0.41 1220 |   +0.05 1576 |   -1.68 1657 |  East Texas A&M
1330  Channah Gannon            =  +0.46      185  |   -0.54 2077 |   +1.00  717 |   -6.26 2060 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Jayci Rath                =  +0.46      215  |   -0.26 1810 |   +0.72  952 |   +0.77 1432 |  St. Thomas (MN)
1332  Mauriana Hashemian-Orr    =  +0.45      107  |   -0.34 1896 |   +0.80  887 |   +8.81  794 |  UC Santa Barbara
1333  Brooklyn Hall             =  +0.45      297  |   +0.52 1144 |   -0.07 1703 |   +3.76 1179 |  Marquette
1334  Sophia Mindermann         =  +0.45      320  |   +0.50 1151 |   -0.06 1692 |   -1.95 1679 |  Pacific
1335  Diann Jackson             =  +0.45      198  |   +0.57 1106 |   -0.12 1756 |   -5.69 2015 |  Buffalo
1336  Kamryn Doty               =  +0.45      311  |   -0.36 1911 |   +0.80  879 |   +2.67 1269 |  Elon
1337  Tatum Woodson             =  +0.44      261  |   -0.56 2094 |   +1.00  713 |   -8.03 2189 |  Belmont
1338  Jayla Hearp               =  +0.44      308  |   +0.61 1071 |   -0.17 1805 |   +0.68 1445 |  East Carolina
1339  Aubrey Hishaw             =  +0.44      219  |   -0.78 2271 |   +1.22  574 |   -7.06 2109 |  Oral Roberts
1340  Destiny Whitaker          =  +0.44      125  |   +0.60 1076 |   -0.16 1800 |   +1.91 1324 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Alisha Murray             =  +0.44      206  |   -0.86 2334 |   +1.30  525 |  -13.80 2546 |  Alabama A&M
1342  Jacei Denley              =  +0.44      320  |   -0.35 1905 |   +0.79  892 |   -1.03 1601 |  Lamar University
1343  Savannah Scott            =  +0.44      141  |   +0.57 1108 |   -0.13 1761 |   +6.76  931 |  Auburn
1344  N'na Konate               =  +0.44      170  |   +0.20 1385 |   +0.24 1365 |   +5.78 1011 |  George Washington
1345  Ashley Chea               =  +0.43      383  |   +1.71  446 |   -1.28 2752 |   +4.50 1119 |  Princeton
1346  Emmie Streams-Stevens     =  +0.43      258  |   +0.84  907 |   -0.41 2026 |   -8.67 2227 |  Maine
1347  Tannika Leger-Walker      =  +0.43      112  |   +0.12 1450 |   +0.32 1285 |  -11.15 2403 |  Omaha
1348  Nila Giraud               =  +0.43      145  |   +0.36 1263 |   +0.07 1548 |   +5.52 1034 |  Siena
1349  Caroline Dotsey           =  +0.43      311  |   +0.01 1545 |   +0.42 1191 |   +1.73 1343 |  Massachusetts
1350  Gabby Mundy               =  +0.43      180  |   +0.51 1147 |   -0.08 1714 |   -0.67 1566 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Olivia Rodrigues          =  +0.43      294  |   +0.16 1411 |   +0.27 1326 |   -4.73 1941 |  Providence
1352  Anaiah Jenkins            =  +0.42      158  |   +0.22 1357 |   +0.20 1409 |   -5.81 2026 |  Radford
1353  Keiara Gregory            =  +0.42      112  |   -0.71 2219 |   +1.14  630 |   +3.78 1178 |  Bethune-Cookman
1354  Damara Allen              =  +0.42      246  |   -0.36 1919 |   +0.78  897 |   -2.58 1733 |  UTSA
1355  Hailee Swain              =  +0.42      396  |   +0.21 1376 |   +0.22 1391 |   -3.60 1823 |  Stanford
1356  Maayan Cohen              =  +0.41      285  |   +0.82  926 |   -0.40 2020 |   +3.36 1209 |  Middle Tenn.
1357  Khloe Ford                =  +0.41      343  |   +1.42  586 |   -1.01 2581 |   +6.97  917 |  Missouri
1358  Ines Zounia               =  +0.41      122  |   +0.75  959 |   -0.34 1952 |   +3.26 1221 |  Grand Canyon
1359  Bella Hasan               =  +0.41      208  |   +0.49 1161 |   -0.08 1720 |   -1.23 1618 |  Southern Utah
1360  Mikayla Johnson           =  +0.41      168  |   +0.61 1073 |   -0.20 1833 |  +10.46  696 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Madison Roman             =  +0.41      387  |   +0.23 1355 |   +0.18 1436 |   +0.07 1499 |  UAlbany
1362  Addy Horsley              =  +0.41      199  |   +0.57 1110 |   -0.16 1789 |   -4.26 1884 |  Utah St.
1363  Melicia Nelson            =  +0.41      206  |   -0.17 1732 |   +0.58 1060 |   -1.82 1671 |  Southern Utah
1364  Alexica Murphy            =  +0.41      265  |   +1.05  762 |   -0.65 2248 |   -3.53 1821 |  South Carolina St.
1365  Claire Fraser             =  +0.41      337  |   +1.13  727 |   -0.73 2317 |   +1.44 1374 |  Seattle U
1366  Mikaia Litza              =  +0.40      548  |   +1.66  471 |   -1.25 2744 |   +3.13 1230 |  DePaul
1367  Mary Amoateng             =  +0.40      472  |   +0.22 1363 |   +0.18 1435 |   +5.37 1048 |  George Mason
1368  Shorna Preston            =  +0.40      115  |   -1.21 2599 |   +1.61  379 |   +5.98 1000 |  FIU
1369  Maria Burliga             =  +0.40      317  |   -0.03 1588 |   +0.42 1187 |   +6.50  954 |  San Francisco
1370  Alexandra Eschmeyer       =  +0.40      381  |   +0.06 1502 |   +0.33 1269 |   -6.11 2050 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Wilma Tuomi               =  +0.39      324  |   -0.38 1931 |   +0.77  915 |   +2.98 1238 |  Iona
1372  Amit Arieli               =  +0.39      201  |   +0.82  925 |   -0.43 2051 |   -7.96 2183 |  Campbell
1373  Zy Thompson               =  +0.39      191  |   +0.12 1449 |   +0.28 1321 |   +1.21 1389 |  McNeese
1374  Viki Matulevicius         =  +0.39      152  |   +0.29 1311 |   +0.11 1511 |   +0.21 1486 |  Towson
1375  Blayke Brackens           =  +0.39      180  |   -0.83 2314 |   +1.22  571 |   -1.22 1617 |  East Texas A&M
1376  Marisa Chapman            =  +0.39      292  |   -1.01 2451 |   +1.40  465 |   +4.17 1143 |  Yale
1377  Anna Kunzwiler            =  +0.39      226  |   -0.10 1656 |   +0.49 1125 |   -1.56 1642 |  Bucknell
1378  Cate MacDonald            =  +0.39      334  |   +0.75  961 |   -0.36 1978 |   -1.78 1668 |  Dartmouth
1379  Ava Raymond               =  +0.39      253  |   +0.37 1248 |   +0.01 1606 |   +0.94 1416 |  UT Arlington
1380  Mary Carden               =  +0.39      112  |   -0.10 1653 |   +0.49 1131 |   +1.35 1378 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Mia Moore                 =  +0.38      260  |   -0.96 2416 |   +1.34  496 |   -3.19 1791 |  Queens (NC)
1382  Chloe Emanga              =  +0.38      105  |   -1.05 2485 |   +1.43  453 |  +10.52  692 |  FIU
1383  Ava Miles                 =  +0.38      143  |   +0.73  982 |   -0.35 1963 |  +24.93  215 |  Nebraska
1384  Abbie Boutilier           =  +0.38      264  |   -1.77 2907 |   +2.15  204 |  -12.89 2506 |  Eastern Ill.
1385  Dakota Nap                =  +0.38      209  |   -0.40 1957 |   +0.78  902 |   +0.97 1413 |  Weber St.
1386  Ni'Kiah Chesterfield      =  +0.38      255  |   +1.02  782 |   -0.64 2244 |   +6.11  991 |  Marshall
1387  Deja Evans                =  +0.37      294  |   +0.27 1323 |   +0.10 1523 |   -2.09 1691 |  Saint Joseph's
1388  Peyton White              =  +0.37      127  |   -0.30 1857 |   +0.67  988 |   +0.77 1433 |  Towson
1389  Avery Waddington          =  +0.37      282  |   +0.79  939 |   -0.42 2039 |   -6.53 2077 |  Montana
1390  Kayla Greyvensteyn        =  +0.37      102  |   +1.04  771 |   -0.67 2263 |   -4.69 1935 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Lizzie Holder             =  +0.37      234  |   +0.18 1390 |   +0.19 1423 |   -8.61 2224 |  Navy
1392  Aubrie Kierscht           =  +0.37      216  |   -0.48 2022 |   +0.85  835 |   +4.99 1083 |  USC Upstate
1393  Meghan Gentile            =  +0.37      326  |   +0.69 1011 |   -0.33 1947 |   +0.80 1428 |  West Ga.
1394  Jailynn Brill             =  +0.36      279  |   -0.15 1703 |   +0.51 1111 |   -2.04 1689 |  East Texas A&M
1395  Jaidyn Gunter             =  +0.36      145  |   -0.61 2129 |   +0.96  745 |   +6.18  983 |  Cincinnati
1396  Ava Sawi                  =  +0.36      198  |   -0.41 1969 |   +0.77  914 |   +8.62  804 |  Furman
1397  Kate Wernli               =  +0.35      231  |   +0.39 1234 |   -0.04 1670 |   -3.21 1794 |  New Mexico
1398  Maeva GAUFFRENET          =  +0.35      203  |   +0.41 1221 |   -0.05 1688 |   +1.11 1402 |  Idaho St.
1399  Emmy Stout                =  +0.35      283  |   -0.34 1902 |   +0.70  968 |   -4.66 1932 |  Liberty
1400  Kaylah Thornton           =  +0.35      205  |   -0.27 1826 |   +0.62 1033 |   -9.66 2284 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Caitlin Frost             =  +0.34      252  |   +0.56 1111 |   -0.22 1856 |   +2.85 1251 |  Stony Brook
1402  Anna Gooden               =  +0.34      309  |   +0.96  816 |   -0.61 2221 |   +6.47  957 |  Kansas
1403  Frances Ulysse            =  +0.34      252  |   +1.07  750 |   -0.73 2320 |   -0.61 1560 |  Delaware
1404  Jorey Buwalda             =  +0.34      180  |   +0.52 1143 |   -0.17 1813 |   +3.79 1175 |  Green Bay
1405  Cortney Howell            =  +0.34      173  |   -0.11 1663 |   +0.46 1158 |   -3.37 1805 |  Manhattan
1406  Charish Thompson          =  +0.34      231  |   -0.83 2312 |   +1.17  602 |   +1.19 1392 |  Charlotte
1407  Ella Ryan                 =  +0.34      144  |   -0.34 1892 |   +0.68  987 |  +18.51  400 |  Arizona St.
1408  Shelby Bowman             =  +0.33      212  |   +0.11 1457 |   +0.22 1382 |   -5.60 2010 |  Western Ill.
1409  Ada Toribio               =  +0.33      419  |   +0.16 1412 |   +0.18 1441 |   +6.36  964 |  VCU
1410  Peris Smith               =  +0.33      182  |   -0.02 1569 |   +0.34 1260 |   -8.48 2216 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Kenley McCarn             =  +0.33      400  |   +0.27 1328 |   +0.06 1563 |   -8.30 2206 |  Belmont
1412  Madison Lepley            =  +0.32      149  |   -0.59 2112 |   +0.91  783 |   -1.49 1638 |  Purdue Fort Wayne
1413  Caroline Lyles            =  +0.32      257  |   -0.45 1996 |   +0.78  906 |   -4.56 1918 |  Tarleton St.
1414  Shay Shippen              =  +0.32      206  |   +0.73  979 |   -0.41 2031 |   -5.62 2012 |  Montana
1415  Georgia Simonsen          =  +0.32      280  |   -0.86 2336 |   +1.18  600 |   -6.69 2086 |  Radford
1416  Tyonna Bailey             =  +0.32      465  |   +0.59 1089 |   -0.27 1906 |   +1.90 1327 |  Saint Louis
1417  Kaitlyn Duhon             =  +0.32      289  |   +1.13  730 |   -0.81 2407 |   +3.72 1182 |  Auburn
1418  Jahda Denis               =  +0.31      477  |   +1.64  478 |   -1.32 2774 |   +1.59 1359 |  Saint Louis
1419  Mia James                 =  +0.31      265  |   -0.01 1564 |   +0.32 1280 |   -4.43 1904 |  Col. of Charleston
1420  Ari Mercado               =  +0.31      135  |   -0.52 2056 |   +0.83  852 |   +3.11 1232 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Josie Gilvin              =  +0.31      263  |   +0.09 1470 |   +0.21 1393 |   -1.58 1646 |  Western Ky.
1422  Jenna Villa               =  +0.31      372  |   +0.51 1149 |   -0.20 1839 |   +2.53 1281 |  Oregon St.
1423  Yanniah Boyd              =  +0.30      403  |   +0.83  920 |   -0.52 2142 |   -2.44 1719 |  Binghamton
1424  Zeryhia Aokuso            =  +0.30      255  |   +0.69 1006 |   -0.40 2014 |   +1.24 1387 |  Gonzaga
1425  Myka Perry                =  +0.30      297  |   -0.24 1791 |   +0.54 1093 |   -3.86 1845 |  SFA
1426  Teagan Mallegni           =  +0.30      313  |   +0.25 1344 |   +0.04 1580 |  +15.15  500 |  Wisconsin
1427  Madison Eddings           =  +0.29      170  |   -0.28 1830 |   +0.57 1075 |  -10.41 2342 |  Jackson St.
1428  Rezia Castillo            =  +0.29      316  |   -0.60 2118 |   +0.89  815 |   -2.66 1741 |  East Texas A&M
1429  Vienna Murray             =  +0.29      111  |   +0.50 1158 |   -0.21 1846 |  +23.59  248 |  Oklahoma
1430  Channing Williams         =  +0.29      229  |   -0.48 2020 |   +0.77  917 |  -18.12 2749 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Miriam Diala              =  +0.29      128  |   +1.10  735 |   -0.82 2411 |   +1.87 1330 |  Toledo
1432  Elyse MacDonough          =  +0.28      322  |   -0.22 1768 |   +0.50 1117 |   +4.16 1146 |  St. Bonaventure
1433  Brooke Suttle             =  +0.28      368  |   +0.65 1050 |   -0.36 1982 |   +5.00 1082 |  Penn
1434  Markayla Holland          =  +0.28      418  |   -0.36 1913 |   +0.64 1016 |   -0.29 1530 |  Ga. Southern
1435  Julia Leach               =  +0.28      253  |   -1.11 2536 |   +1.39  472 |   +1.11 1403 |  Air Force
1436  Rayna Williams            =  +0.28      256  |   -1.47 2747 |   +1.75  327 |  -11.39 2418 |  A&M-Corpus Christi
1437  JaKayla Thompson          =  +0.28      247  |   -1.62 2811 |   +1.90  278 |   -5.04 1961 |  Liberty
1438  Madison Huhn              =  +0.28      116  |   +0.65 1049 |   -0.37 1990 |  -12.59 2487 |  UTRGV
1439  Alana Rouser              =  +0.27      175  |   +0.10 1468 |   +0.17 1447 |   +0.20 1488 |  Charlotte
1440  Mary Carter               =  +0.26      429  |   +0.84  912 |   -0.57 2185 |   +5.03 1081 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Kayla Jones               =  +0.26      340  |   +0.26 1338 |   +0.00 1620 |   +5.08 1074 |  LMU (CA)
1442  Jaidyn Harper             =  +0.26      132  |   -0.01 1565 |   +0.27 1332 |   +5.28 1056 |  ETSU
1443  Isabel Joao               =  +0.26      321  |   -0.93 2389 |   +1.19  594 |   +1.35 1379 |  UTEP
1444  Ariella Henigan           =  +0.26      387  |   -0.27 1817 |   +0.52 1108 |   -3.48 1817 |  Howard
1445  Amiya Moses               =  +0.25      229  |   -0.50 2035 |   +0.75  926 |   -4.19 1876 |  La Salle
1446  Anisa Akinola             =  +0.25      273  |   -1.76 2903 |   +2.00  245 |   -1.76 1666 |  Queens (NC)
1447  Rebecca Osei-Owusu        =  +0.24      316  |   +0.26 1333 |   -0.02 1646 |   -7.13 2115 |  FDU
1448  Shakara McCline           =  +0.24      257  |   -0.22 1771 |   +0.46 1155 |   +5.99  999 |  Southern Ill.
1449  Caitie Gingras            =  +0.24      152  |   -0.12 1671 |   +0.36 1251 |   +4.75 1104 |  Eastern Wash.
1450  Jalayah Ingram            =  +0.24      192  |   +1.21  688 |   -0.97 2551 |   +9.62  742 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Angel Jones               =  +0.24      313  |   -1.02 2463 |   +1.26  543 |   +1.62 1353 |  Hofstra
1452  Jada Hunter               =  +0.24      291  |   -1.08 2504 |   +1.32  510 |  +10.49  693 |  Fresno St.
1453  Nuria Mucongo             =  +0.24      160  |   -0.73 2229 |   +0.97  744 |  -10.95 2384 |  ULM
1454  Jordyn Hollawell          =  +0.24      102  |   -0.57 2104 |   +0.81  869 |   -5.18 1972 |  American
1455  Aniyah Ruddock            =  +0.24      285  |   +0.66 1035 |   -0.42 2042 |   +0.44 1465 |  Arkansas St.
1456  Kamille Brown             =  +0.23      269  |   +0.91  846 |   -0.67 2270 |   -1.64 1652 |  Western Ky.
1457  Eva Wilkerson             =  +0.23      260  |   -0.56 2091 |   +0.79  888 |   -0.39 1541 |  Towson
1458  Sienna Wolfe              =  +0.23      179  |   +0.69 1016 |   -0.45 2077 |   -5.15 1969 |  Wofford
1459  Isabella Casey            =  +0.23      233  |   +0.96  811 |   -0.73 2326 |   +0.70 1441 |  Bucknell
1460  Sydney Mobley             =  +0.23      196  |   -0.08 1636 |   +0.31 1289 |  +16.44  460 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Holland Harris            =  +0.22      148  |   -0.53 2063 |   +0.75  927 |  +12.10  623 |  Clemson
1462  Simone Pelish             =  +0.22      267  |   +0.99  799 |   -0.77 2366 |   -0.60 1559 |  Villanova
1463  Alexis Leyva              =  +0.22      355  |   -1.04 2475 |   +1.26  548 |   -1.67 1656 |  Wichita St.
1464  Whitney Stafford          =  +0.22      342  |   +0.45 1186 |   -0.23 1867 |  -11.93 2452 |  Kent St.
1465  Morgan Sieper             =  +0.22      320  |   +0.00 1550 |   +0.21 1395 |   -1.99 1684 |  Tennessee Tech
1466  Isabella Miljkovic        =  +0.22      114  |   +0.37 1247 |   -0.16 1791 |   +0.77 1434 |  Western Mich.
1467  Chaney Spencer            =  +0.22      221  |   +0.06 1501 |   +0.16 1461 |  +10.87  671 |  Texas A&M
1468  Ramiah Augurson           =  +0.21      258  |   -1.25 2630 |   +1.47  437 |   +6.59  945 |  Southern Miss.
1469  NaTallia Urlacher         =  +0.21      250  |   -0.64 2154 |   +0.86  832 |   -9.60 2283 |  Saint Mary's (CA)
1470  Timberlynn Yeast          =  +0.21      103  |   +0.66 1039 |   -0.44 2067 |   +2.31 1301 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Kassidy Thompson          =  +0.21      245  |   -0.57 2102 |   +0.78  904 |   +4.86 1096 |  New Hampshire
1472  Olivia Brown              =  +0.20      312  |   +0.59 1082 |   -0.39 2009 |  -15.00 2611 |  Wright St.
1473  Ruke Ogbevire             =  +0.20      119  |   +0.27 1327 |   -0.07 1705 |   -1.49 1639 |  Sam Houston
1474  Mia Hammonds              =  +0.20      296  |   -0.93 2388 |   +1.13  633 |   -3.95 1856 |  UTSA
1475  Jahzara Green             =  +0.19       99  |   -0.83 2310 |   +1.02  700 |   -4.57 1922 |  Saint Joseph's
1476  Spela Brecelj             =  +0.19      309  |   +0.26 1337 |   -0.06 1701 |   +6.09  993 |  California Baptist
1477  Sania Richardson          =  +0.19      326  |   -0.39 1943 |   +0.57 1067 |   +4.84 1097 |  Auburn
1478  J'Adore Young             =  +0.19      404  |   +0.68 1022 |   -0.49 2110 |   -6.19 2057 |  Providence
1479  Julia Wilson              =  +0.19      120  |   +1.30  642 |   -1.12 2654 |   +4.34 1133 |  Gonzaga
1480  Brecken Snotherly         =  +0.18      453  |   +0.41 1224 |   -0.22 1858 |   +5.58 1029 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Maggie Cavanaugh          =  +0.18      408  |   -0.51 2050 |   +0.69  971 |   +3.94 1159 |  New Hampshire
1482  Morgan Maldonado          =  +0.18      321  |   +0.82  924 |   -0.64 2241 |   +5.12 1069 |  Boise St.
1483  Jada Kennedy              =  +0.18      167  |   +1.50  546 |   -1.32 2772 |   +7.15  895 |  Portland
1484  Aliyah Duval              =  +0.17      182  |   +0.08 1485 |   +0.09 1533 |  -10.61 2352 |  Oral Roberts
1485  Aleah Snead               =  +0.17      299  |   +0.14 1422 |   +0.03 1594 |   -1.92 1675 |  Saint Joseph's
1486  Aroa Mangas               =  +0.17      123  |   -0.32 1873 |   +0.49 1135 |   -9.03 2247 |  South Alabama
1487  Amaya Redd                =  +0.17      231  |   -0.92 2376 |   +1.09  654 |   +1.91 1325 |  Tennessee Tech
1488  Imani Daniel              =  +0.17      326  |   +0.23 1352 |   -0.06 1699 |   -1.88 1672 |  Louisiana
1489  Isla Juffermans           =  +0.16      257  |   -0.03 1587 |   +0.19 1421 |   -4.45 1908 |  Col. of Charleston
1490  Joy Madison-Key           =  +0.16      294  |   -0.62 2144 |   +0.79  894 |  +11.45  650 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Mar'Cyah Willis           =  +0.16      136  |   +0.16 1404 |   -0.00 1623 |   -4.26 1885 |  Sam Houston
1492  Jorah Eppley              =  +0.16      325  |   +0.94  820 |   -0.78 2376 |  -12.16 2466 |  Stetson
1493  Chloe Oliver              =  +0.16      304  |   +1.56  513 |   -1.40 2809 |   -0.32 1533 |  Cleveland St.
1494  Rubi Gray                 =  +0.16      283  |   -0.98 2427 |   +1.14  624 |  +11.91  628 |  Fresno St.
1495  Taia McMechan             =  +0.16      216  |   +0.06 1497 |   +0.10 1527 |   -1.02 1599 |  Sacred Heart
1496  Kameryn Dorsey            =  +0.16      259  |   -0.33 1885 |   +0.49 1132 |   -0.79 1578 |  Binghamton
1497  Elizabeth Archer          =  +0.16      186  |   +0.85  903 |   -0.69 2285 |   -7.39 2135 |  American
1498  Torin Rogers              =  +0.15      299  |   -0.59 2114 |   +0.75  929 |   -5.18 1973 |  App State
1499  Emma Zuniga               =  +0.15      278  |   +1.12  731 |   -0.97 2552 |  -14.41 2574 |  Portland St.
1500  Mari Miller               =  +0.15      102  |   -0.41 1966 |   +0.56 1080 |   +4.98 1085 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Charia Smith              =  +0.15      420  |   +1.46  568 |   -1.31 2768 |   -0.95 1595 |  Bradley
1502  Paula Tirado              =  +0.15      116  |   -0.34 1898 |   +0.49 1127 |   +6.30  968 |  San Francisco
1503  Aliyah Green              =  +0.15      156  |   -0.43 1979 |   +0.57 1071 |   -8.65 2226 |  North Dakota
1504  KLEIGHONNA.GRABLE         =  +0.14      132  |   -1.26 2634 |   +1.40  467 |   -7.00 2106 |  South Carolina St.
1505  Maria Messling            =  +0.14      214  |   +0.06 1507 |   +0.08 1542 |   -4.80 1944 |  Western Ill.
1506  Jayla Constant            =  +0.13      308  |   -0.03 1584 |   +0.16 1456 |   -3.41 1809 |  UNLV
1507  Ciniya Moore              =  +0.13      287  |   +0.96  813 |   -0.83 2427 |   +4.35 1131 |  Yale
1508  Amani Jenkins             =  +0.13      107  |   -0.53 2071 |   +0.66  996 |  +19.89  345 |  Virginia Tech
1509  Mackenzie Wright-Rawls    =  +0.13      258  |   -0.76 2257 |   +0.89  817 |   +5.21 1062 |  NJIT
1510  Aliya McIver              =  +0.13      324  |   -0.46 1998 |   +0.58 1062 |   +1.56 1362 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Ada Anamekwe              =  +0.12      233  |   -0.70 2203 |   +0.82  862 |   +0.54 1456 |  Mercer
1512  Oralye Kiefer             =  +0.12      292  |   -0.23 1776 |   +0.34 1259 |   -3.16 1786 |  Sacred Heart
1513  Kimora Jenkins            =  +0.12      105  |   +0.17 1394 |   -0.05 1681 |   -2.91 1767 |  Mercer
1514  Aspen Caldwell            =  +0.12      381  |   -0.17 1727 |   +0.29 1312 |   +0.14 1494 |  Idaho St.
1515  Ema Rychtecka             =  +0.12      203  |   +0.85  900 |   -0.73 2325 |   -1.59 1648 |  Delaware
1516  Kennedy Langham           =  +0.11      229  |   -1.13 2552 |   +1.25  557 |   -0.81 1582 |  Southern Miss.
1517  Bailey Timmons            =  +0.11      278  |   -0.37 1927 |   +0.49 1130 |   -1.93 1677 |  Louisiana
1518  Hannah Robbins            =  +0.11      264  |   -0.08 1635 |   +0.19 1417 |   -0.52 1552 |  Weber St.
1519  Lexi Sepulveda            =  +0.11      251  |   +0.64 1054 |   -0.53 2143 |   -5.27 1982 |  Southern Ind.
1520  Mya Nicholson             =  +0.11      251  |   -0.74 2236 |   +0.84  844 |   -8.36 2212 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Ally Timm                 =  +0.11      455  |   +0.70 1002 |   -0.59 2198 |   +3.25 1222 |  DePaul
1522  Kya Smith                 =  +0.11      296  |   -0.15 1708 |   +0.26 1342 |   +1.64 1351 |  Army West Point
1523  Aniyah Riddell            =  +0.10      134  |   +0.51 1146 |   -0.41 2027 |   +8.07  838 |  Idaho
1524  Cherie Spencer            =  +0.10      301  |   -0.39 1948 |   +0.50 1123 |   +2.26 1304 |  North Texas
1525  My'Asia Young             =  +0.10      226  |   -0.11 1658 |   +0.21 1405 |   +6.65  941 |  Western Caro.
1526  Jayden McBride            =  +0.10      201  |   +0.58 1097 |   -0.48 2100 |   -3.94 1855 |  App State
1527  Tayla Barros              =  +0.10      213  |   -0.94 2395 |   +1.04  691 |   -6.40 2067 |  Troy
1528  Vera Söderblom            =  +0.10      209  |   -0.15 1707 |   +0.25 1358 |   +1.62 1355 |  USC Upstate
1529  Kate Holmquist            =  +0.10      125  |   -0.76 2260 |   +0.86  830 |   -5.29 1984 |  Montana
1530  Nohealani Stores          =  +0.09      118  |   -0.87 2346 |   +0.97  741 |   +5.43 1041 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Elli Porter               =  +0.09      104  |   -0.16 1711 |   +0.25 1356 |   -7.50 2142 |  Wofford
1532  Olivia Downs              =  +0.09      281  |   -0.21 1761 |   +0.30 1298 |   +3.19 1227 |  South Dakota
1533  Faith McCallop            =  +0.09      186  |   +0.06 1505 |   +0.03 1590 |   -2.15 1697 |  Central Ark.
1534  Kyndal Graham             =  +0.09      210  |   -0.14 1697 |   +0.23 1375 |   +2.18 1307 |  North Texas
1535  Jaety Mandaquit           =  +0.09      153  |   -0.22 1769 |   +0.30 1293 |   +3.69 1184 |  Sacramento St.
1536  Ava Persichetti           =  +0.08      411  |   +1.25  673 |   -1.16 2681 |   +9.84  731 |  Richmond
1537  Taelar Felton             =  +0.08      156  |   -0.10 1654 |   +0.19 1427 |  -26.16 3031 |  Southern U.
1538  TeSani Green              =  +0.08      125  |   +0.17 1400 |   -0.08 1718 |   -1.39 1629 |  Lamar University
1539  Taylor Spencer            =  +0.08      138  |   +0.59 1090 |   -0.51 2121 |   -1.03 1600 |  Sam Houston
1540  Taja Bennett              =  +0.08      145  |   +0.21 1377 |   -0.12 1758 |   +0.15 1492 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Khloe Miller              =  +0.08      194  |   -0.20 1758 |   +0.29 1314 |   -1.31 1623 |  Temple
1542  Izzy Pugh                 =  +0.08      251  |   +0.67 1028 |   -0.59 2195 |   -4.50 1916 |  Milwaukee
1543  Jami Hill                 =  +0.08      209  |   +0.89  862 |   -0.81 2402 |  +18.60  398 |  Pittsburgh
1544  Paula Lopez               =  +0.08      469  |   -0.07 1623 |   +0.15 1467 |   -3.27 1798 |  Detroit Mercy
1545  Kamari Sims               =  +0.08      280  |   +0.94  822 |   -0.86 2463 |   +3.27 1219 |  George Washington
1546  Maria Konstantinidou      =  +0.07      122  |   -0.16 1710 |   +0.23 1378 |   +2.42 1292 |  San Diego St.
1547  Delaney White             =  +0.07      222  |   -0.75 2249 |   +0.82  861 |   +2.72 1261 |  UC Irvine
1548  Khadee Hession            =  +0.07      296  |   -0.11 1661 |   +0.18 1439 |  +13.09  585 |  Tulane
1549  Katie Diao                =  +0.07      148  |   +0.39 1235 |   -0.33 1945 |   +3.66 1187 |  Yale
1550  Xiao Zhang                =  +0.07      183  |   +0.01 1547 |   +0.06 1567 |   +9.61  743 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Quinn Vice                =  +0.07      306  |   +0.21 1366 |   -0.15 1778 |   -3.85 1844 |  Drake
1552  Apostolia Zormpala        =  +0.06      120  |   +0.89  857 |   -0.83 2425 |   -3.50 1819 |  UTEP
1553  Jaeda Wilson              =  +0.06      245  |   -0.20 1760 |   +0.26 1334 |   +2.41 1293 |  George Washington
1554  Brianna Hill              =  +0.06      186  |   -0.63 2150 |   +0.69  974 |  -19.77 2831 |  Chicago St.
1555  Liz Freihofer             =  +0.05      440  |   -0.38 1939 |   +0.44 1172 |   +2.77 1258 |  Eastern Ky.
1556  Mari Milton               =  +0.05      423  |   -0.07 1621 |   +0.12 1494 |   -1.32 1624 |  Wichita St.
1557  Morgan Trigueiro          =  +0.05      194  |   -0.33 1886 |   +0.38 1229 |   -0.85 1586 |  Southern Utah
1558  Mahogany Chandler-Roberts =  +0.05      496  |   +1.56  508 |   -1.52 2864 |   +6.60  944 |  UCF
1559  Keyarah Rainey            =  +0.05      125  |   +0.77  947 |   -0.73 2315 |   +1.20 1390 |  Towson
1560  Kayla Mount               =  +0.04      229  |   +0.87  886 |   -0.82 2417 |   +4.02 1152 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Arly Zapata               =  +0.04      177  |   -0.24 1785 |   +0.28 1318 |  -16.06 2654 |  Coppin St.
1562  Jim'Miyah Branton         =  +0.04      305  |   -0.47 2010 |   +0.51 1113 |   +1.26 1384 |  Austin Peay
1563  Geren Hawthorne           =  +0.04      107  |   -0.35 1906 |   +0.39 1219 |   -9.49 2277 |  Jacksonville
1564  Kylie Diaz                =  +0.04      234  |   -0.31 1867 |   +0.35 1257 |   -1.11 1606 |  UMass Lowell
1565  Sam Wills                 =  +0.04      115  |   +0.06 1503 |   -0.02 1650 |   -2.79 1753 |  Harvard
1566  Tiana Thompson            =  +0.03      316  |   -0.21 1762 |   +0.24 1362 |   -4.19 1877 |  La Salle
1567  Morgan Matthews           =  +0.03      274  |   -0.13 1681 |   +0.16 1454 |   +0.73 1438 |  Northeastern
1568  Colleen Besachio          =  +0.03      202  |   +0.04 1523 |   -0.01 1635 |   +1.78 1340 |  Rider
1569  Macie Taylor              =  +0.03      402  |   +0.62 1066 |   -0.59 2196 |   -0.52 1551 |  Cleveland St.
1570  Kiera Healy               =  +0.03      100  |   -0.65 2170 |   +0.68  978 |   +6.43  959 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Adora Nwude               =  +0.03      231  |   -0.23 1784 |   +0.26 1338 |   +4.39 1126 |  Wake Forest
1572  Briana Rivera             =  +0.03      341  |   +0.06 1509 |   -0.03 1653 |   -6.80 2094 |  Samford
1573  Cloe Vecina               =  +0.03      352  |   +0.71  998 |   -0.68 2277 |   +3.98 1156 |  Yale
1574  Kobi Barnes               =  +0.03      264  |   +1.04  768 |   -1.02 2594 |   +0.74 1436 |  West Ga.
1575  Brynn Lusby               =  +0.02      152  |   -0.13 1686 |   +0.15 1462 |   -2.66 1742 |  North Ala.
1576  Yirsy Quéliz              =  +0.02      302  |   -0.34 1893 |   +0.36 1247 |   +0.49 1460 |  Northeastern
1577  Anna Habra                =  +0.02      290  |   -0.88 2347 |   +0.90  800 |   -9.30 2267 |  Eastern Mich.
1578  Danni Scully              =  +0.02      165  |   +0.89  855 |   -0.88 2475 |   -0.31 1532 |  Ohio
1579  Isobel Bunyan             =  +0.02      133  |   -1.00 2441 |   +1.02  702 |   -1.04 1602 |  Montana St.
1580  Atlee Vanesko             =  +0.02      136  |   +0.59 1086 |   -0.57 2183 |  +19.07  370 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Savannah White            =  +0.02      314  |   -0.23 1775 |   +0.24 1361 |  -12.29 2469 |  Penn St.
1582  Jala Wilson               =  +0.01      244  |   -0.61 2137 |   +0.63 1027 |   +0.69 1443 |  Mercer
1583  Desireck Nieves           =  +0.01      352  |   -0.47 2011 |   +0.48 1137 |  -13.14 2515 |  Stetson
1584  Ma'Riya Vincent           =  +0.01      338  |   -0.19 1751 |   +0.20 1410 |   -0.61 1561 |  Wichita St.
1585  Sophia LeGoullon          =  +0.01      123  |   -0.62 2140 |   +0.63 1028 |   +2.07 1317 |  William & Mary
1586  Sofia Vitucci             =  +0.01      367  |   +1.76  432 |   -1.76 2950 |   -4.30 1889 |  Canisius
1587  Deborah Ogayemi           =  +0.01      276  |   -1.18 2578 |   +1.19  593 |   -1.67 1655 |  Sam Houston
1588  Maya Layton               =  -0.00      249  |   -1.38 2701 |   +1.38  478 |  -18.62 2769 |  Northern Ky.
1589  Karsyn Norman             =  -0.00      414  |   +0.58 1100 |   -0.58 2192 |   -7.10 2114 |  Ball St.
1590  Eva Bradshaw              =  -0.01      128  |   +0.31 1297 |   -0.32 1941 |   -6.00 2037 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Lucia Sotelo Miguez       =  -0.01      131  |   -0.79 2278 |   +0.78  907 |   +1.12 1401 |  VCU
1592  Laura Silva               =  -0.01      308  |   -1.08 2509 |   +1.07  668 |   -4.94 1950 |  Winthrop
1593  Myah Hazelton             =  -0.01      166  |   -1.07 2497 |   +1.06  676 |  +11.98  627 |  Rice
1594  Taliah Cornish            =  -0.02      107  |   +0.11 1458 |   -0.12 1759 |   +0.99 1412 |  Charlotte
1595  Aryelle Stevens           =  -0.02      215  |   +0.62 1067 |   -0.63 2235 |  -11.48 2424 |  Georgia St.
1596  Zhen Craft                =  -0.02      159  |   +0.10 1462 |   -0.12 1757 |  +21.98  289 |  Tennessee
1597  Celeste Harper            =  -0.02      230  |   -0.08 1634 |   +0.06 1559 |   -3.74 1832 |  Manhattan
1598  Tamar Bargal              =  -0.02      136  |   -0.12 1675 |   +0.10 1516 |   -3.65 1827 |  San Jose St.
1599  Martina Boba              =  -0.02      284  |   -0.41 1967 |   +0.39 1214 |   +5.72 1016 |  Bryant
1600  Rosalie Esser             =  -0.02      158  |   -0.04 1600 |   +0.02 1598 |   +3.93 1161 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Jailah Pelly              =  -0.02      339  |   +0.41 1219 |   -0.44 2059 |  -10.82 2362 |  Ark.-Pine Bluff
1602  Mya Wardle                =  -0.02      484  |   -1.29 2650 |   +1.27  539 |   -2.62 1740 |  Bradley
1603  Justice Tramble           =  -0.02      234  |   +0.87  877 |   -0.90 2493 |   +1.25 1386 |  Northeastern
1604  Nevaeh Parrish            =  -0.03      160  |   -0.23 1778 |   +0.20 1411 |   +5.25 1059 |  Eastern Wash.
1605  Dany Diaz                 =  -0.03      247  |   -0.90 2363 |   +0.87  824 |   +5.39 1045 |  Siena
1606  Komari Booker             =  -0.03      105  |   +0.64 1053 |   -0.67 2264 |   -3.51 1820 |  NIU
1607  Anna Wypych               =  -0.03      131  |   +0.21 1372 |   -0.24 1878 |  +17.68  420 |  Michigan St.
1608  Myriam Traore             =  -0.03      238  |   -0.51 2043 |   +0.47 1146 |   -0.23 1524 |  Robert Morris
1609  Sienna Dauer              =  -0.04      220  |   -0.55 2087 |   +0.52 1109 |   +8.84  790 |  UNCW
1610  Reagan Bender             =  -0.04      127  |   +0.00 1551 |   -0.04 1673 |  +17.56  425 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Dayana Mendes             =  -0.04      196  |   +0.48 1170 |   -0.52 2137 |  +17.35  435 |  Miami (FL)
1612  Dorja Zaja                =  -0.04      132  |   -0.48 2025 |   +0.44 1168 |  +12.13  622 |  Wisconsin
1613  Mia Galbraith             =  -0.04      263  |   +0.57 1105 |   -0.61 2220 |   -4.41 1901 |  Northern Colo.
1614  Zynaye Henry              =  -0.04      105  |   -0.45 1992 |   +0.41 1206 |   -5.27 1983 |  La Salle
1615  Quinn Boettinger          =  -0.04      215  |   -0.14 1696 |   +0.10 1528 |   -7.84 2177 |  Navy
1616  Aisha Dabo                =  -0.04      160  |   -0.26 1808 |   +0.22 1392 |   +1.41 1376 |  Drexel
1617  Zaviyana Madison          =  -0.04      222  |   -0.09 1643 |   +0.05 1577 |   -2.68 1745 |  UIW
1618  Ariadna Termis            =  -0.05      304  |   +0.26 1342 |   -0.30 1926 |   -0.55 1557 |  Georgia Tech
1619  Lucia Navarro             =  -0.05      155  |   -0.53 2061 |   +0.47 1144 |   -7.51 2143 |  Tarleton St.
1620  Maren Schmotzer           =  -0.05      194  |   -1.14 2560 |   +1.09  656 |   -8.03 2190 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Payton Dulin              =  -0.05      252  |   +1.20  694 |   -1.25 2743 |   -6.04 2042 |  Quinnipiac
1622  Claudia Fiel              =  -0.06      303  |   -0.51 2048 |   +0.46 1156 |   +3.71 1183 |  Iona
1623  Emani Bennett             =  -0.06      446  |   +1.09  744 |   -1.14 2671 |   -7.33 2129 |  Kansas City
1624  Jada Williams             =  -0.06      193  |   +0.31 1296 |   -0.37 1993 |   -7.90 2180 |  Milwaukee
1625  Sara Schmerbach           =  -0.06      187  |   +0.50 1152 |   -0.56 2176 |   -3.00 1772 |  Santa Clara
1626  Nayli Padilla             =  -0.07      292  |   +0.09 1474 |   -0.16 1793 |   +2.31 1302 |  San Diego St.
1627  Justice Zimmerman         =  -0.07      128  |   -0.72 2224 |   +0.65 1002 |   +6.11  992 |  Western Caro.
1628  Mia Bergstrom             =  -0.07      402  |   +0.35 1267 |   -0.42 2043 |   +0.80 1429 |  Saint Louis
1629  Sadie Sin                 =  -0.07      304  |   +1.17  712 |   -1.24 2727 |   +2.12 1313 |  UC San Diego
1630  Cora Olsen                =  -0.07      227  |   -1.38 2697 |   +1.31  517 |   -8.10 2196 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Karina Gordon             =  -0.07      294  |   -0.17 1730 |   +0.10 1522 |   -2.60 1736 |  FGCU
1632  Georgi Buzzetti           =  -0.08      125  |   +0.37 1253 |   -0.44 2066 |   -6.03 2041 |  North Florida
1633  Carsyn Swaney             =  -0.08      170  |   -0.30 1863 |   +0.23 1377 |   -3.44 1814 |  Middle Tenn.
1634  Megan Hollingsworth       =  -0.08      356  |   -0.28 1842 |   +0.20 1407 |   +0.88 1424 |  Boston College
1635  Klarissa Goode            =  -0.08      146  |   +0.94  826 |   -1.02 2597 |   -3.91 1850 |  Binghamton
1636  Naya Ojukwu               =  -0.08      159  |   -0.09 1644 |   +0.01 1614 |   +9.97  720 |  California
1637  D'Myjah Bolds             =  -0.09      422  |   +1.84  409 |   -1.92 3004 |   +1.14 1400 |  Saint Louis
1638  Madilyn Dogs              =  -0.09      272  |   -1.05 2482 |   +0.96  750 |   +3.39 1207 |  NJIT
1639  Nicole Steiner            =  -0.09      189  |   -0.08 1637 |   -0.00 1626 |   +4.59 1111 |  UC Santa Barbara
1640  Brooke Winchester         =  -0.09      231  |   -0.21 1764 |   +0.12 1499 |   -5.44 1999 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Lanaijha Johnson          =  -0.09      205  |   -0.51 2049 |   +0.42 1189 |   -2.99 1771 |  Sam Houston
1642  Julia Corsentino          =  -0.09      243  |   +0.04 1521 |   -0.13 1766 |   -4.37 1898 |  Marist
1643  Miyah Brown               =  -0.10      373  |   +0.24 1347 |   -0.34 1956 |   +7.89  852 |  UIC
1644  Evelyn Martyn             =  -0.10      124  |   +0.36 1264 |   -0.46 2080 |   +0.32 1475 |  Pepperdine
1645  Alanna Benoit             =  -0.10      159  |   -0.67 2182 |   +0.57 1076 |   -5.87 2030 |  Quinnipiac
1646  Jamila Ray                =  -0.10      170  |   -0.02 1578 |   -0.08 1713 |   -3.83 1840 |  Western Ky.
1647  Emma Deste                =  -0.10      135  |   -1.08 2503 |   +0.98  732 |  -11.16 2404 |  North Ala.
1648  Macie Brown               =  -0.10      106  |   -0.33 1889 |   +0.23 1376 |   -5.10 1965 |  Utah St.
1649  Kaelyn Carroll            =  -0.10      100  |   -0.71 2211 |   +0.60 1043 |  +21.59  298 |  Washington
1650  Ava Gugliuzza             =  -0.11      374  |   +0.48 1169 |   -0.59 2193 |   -3.48 1818 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Sanai Tyler               =  -0.11      139  |   -0.82 2301 |   +0.71  959 |   +5.19 1065 |  Monmouth
1652  Jordan Jones              =  -0.11      145  |   -0.70 2209 |   +0.59 1049 |   +5.94 1002 |  Florida
1653  Amy Kurkowski             =  -0.11      300  |   -0.36 1920 |   +0.25 1354 |   -3.11 1781 |  North Ala.
1654  Johanna Flores            =  -0.11      182  |   -0.18 1745 |   +0.07 1553 |   -3.43 1811 |  Iona
1655  Malia Tharpe              =  -0.12      203  |   +0.39 1239 |   -0.50 2117 |   +4.80 1101 |  FIU
1656  Lina Falk                 =  -0.12      357  |   -0.31 1868 |   +0.20 1416 |   +2.84 1252 |  Pepperdine
1657  Kanija Daniel             =  -0.12      296  |   +0.14 1423 |   -0.26 1898 |  +12.86  594 |  Tulane
1658  Ashlynn Brooke            =  -0.12      277  |   +0.32 1288 |   -0.44 2065 |   -5.73 2020 |  NIU
1659  Maya Woodson              =  -0.12      212  |   -0.85 2330 |   +0.73  945 |   -3.44 1812 |  Hampton
1660  Tierney Kelsey            =  -0.12      315  |   +0.88  866 |   -1.00 2577 |   +2.88 1247 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Stanislava Kabernick      =  -0.13      105  |   -0.08 1629 |   -0.05 1679 |   -0.17 1519 |  Middle Tenn.
1662  Salma Khedr               =  -0.13      317  |   -0.89 2359 |   +0.76  920 |   +6.42  960 |  UIC
1663  Tanyuel Welch             =  -0.13      290  |   +1.26  663 |   -1.39 2807 |   +5.34 1052 |  Missouri
1664  Olivia Stephens           =  -0.13      142  |   -0.16 1717 |   +0.03 1592 |   -0.86 1587 |  Utah Valley
1665  Kiyoko Proctor            =  -0.13      378  |   -0.72 2223 |   +0.58 1057 |   -3.63 1825 |  SIUE
1666  Ariana Meriedy            =  -0.14      207  |   +0.11 1451 |   -0.25 1886 |   -1.58 1647 |  Temple
1667  Claudia Clement Marsan    =  -0.14      123  |   +0.76  950 |   -0.90 2500 |   -3.32 1801 |  Marist
1668  Sydney Bass               =  -0.14      254  |   -0.78 2272 |   +0.64 1013 |   -4.90 1947 |  Loyola Maryland
1669  Elyse Mitchell            =  -0.14      206  |   -0.46 2001 |   +0.32 1282 |  -10.41 2341 |  CSU Bakersfield
1670  Maya Linton               =  -0.14      134  |   -0.27 1823 |   +0.13 1490 |   -4.29 1886 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Brenna Burk               =  -0.14      268  |   -0.50 2038 |   +0.36 1248 |  -11.40 2419 |  Little Rock
1672  Amy Jakpa                 =  -0.14      166  |   -0.72 2225 |   +0.58 1064 |   -5.97 2035 |  UNC Greensboro
1673  Arianna Jackson           =  -0.14      330  |   -0.56 2088 |   +0.41 1198 |   +7.38  878 |  Iowa St.
1674  Ericka Huggins            =  -0.15      158  |   +0.68 1019 |   -0.83 2431 |   -1.27 1621 |  Northern Colo.
1675  Sarah Deng                =  -0.15      233  |   -0.87 2340 |   +0.72  956 |   +1.48 1370 |  LMU (CA)
1676  Maya Thompson             =  -0.15      163  |   +1.81  419 |   -1.96 3016 |   -5.36 1991 |  New Mexico
1677  Peyton Jones              =  -0.15      266  |   -0.42 1972 |   +0.26 1337 |   +7.74  862 |  Utah
1678  Tkiyah Nelson             =  -0.15      412  |   +0.49 1164 |   -0.64 2243 |   +4.89 1095 |  Southern Ill.
1679  Allyson Ferguson          =  -0.15      182  |   -0.93 2386 |   +0.77  911 |   -2.23 1701 |  Arkansas St.
1680  Cate Carlson              =  -0.16      300  |   -0.51 2045 |   +0.35 1253 |   -7.65 2161 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  CJ Wilson                 =  -0.16      314  |   -0.38 1937 |   +0.22 1384 |  -10.22 2325 |  South Alabama
1682  Olivia Klanac             =  -0.16      354  |   +1.86  404 |   -2.02 3029 |   -3.39 1807 |  Coastal Carolina
1683  Kyndall Hunter            =  -0.16      450  |   +0.60 1078 |   -0.76 2356 |   +5.51 1036 |  Purdue
1684  Braxcynn Baker            =  -0.17      388  |   -0.31 1871 |   +0.15 1469 |   +4.01 1154 |  Southern Ill.
1685  Tristen Taylor            =  -0.17      354  |   -0.04 1594 |   -0.13 1762 |   +0.25 1483 |  Temple
1686  Jasmine Nivar             =  -0.17      200  |   -0.13 1693 |   -0.03 1659 |   +5.38 1046 |  Florida St.
1687  Jordan Thomas             =  -0.17      174  |   +0.04 1526 |   -0.21 1847 |  +12.40  610 |  Georgia
1688  Hilary Fuller             =  -0.17      130  |   -0.65 2167 |   +0.48 1136 |   +7.35  880 |  Oregon
1689  Norah Gessert             =  -0.17      239  |   +0.17 1399 |   -0.34 1955 |   -1.39 1631 |  Creighton
1690  Sara Lewis                =  -0.17      360  |   +0.34 1276 |   -0.52 2135 |   +2.71 1264 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Sophie Sene               =  -0.18      186  |   -0.37 1928 |   +0.20 1413 |   +8.33  815 |  Colorado St.
1692  Tatum Boettjer            =  -0.18      108  |   +0.05 1511 |   -0.23 1868 |   -1.91 1674 |  Western Ky.
1693  Jana Vesic                =  -0.18      104  |   -0.25 1799 |   +0.07 1554 |   +6.24  977 |  New Mexico St.
1694  Camri Hobbs               =  -0.18      201  |   +0.21 1368 |   -0.40 2012 |   +4.67 1107 |  Western Caro.
1695  Jasmynne Gibson           =  -0.18      227  |   +0.15 1413 |   -0.33 1951 |   +9.01  780 |  UCF
1696  Bella Pucci               =  -0.19      457  |   -0.53 2070 |   +0.35 1256 |   -2.71 1748 |  Binghamton
1697  Jadeah Marshall           =  -0.19      126  |   -0.15 1702 |   -0.04 1667 |   -6.34 2064 |  Buffalo
1698  Sofia Wilson              =  -0.19      328  |   -0.06 1611 |   -0.13 1764 |   -6.94 2105 |  Mercyhurst
1699  Claire Sheppard           =  -0.19      208  |   -0.20 1757 |   +0.01 1605 |   -4.38 1899 |  South Dakota St.
1700  Julianna Almeida          =  -0.19      342  |   +1.63  485 |   -1.82 2972 |   -8.18 2201 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Maja Rohkohl              =  -0.19      173  |   -0.19 1747 |   -0.00 1629 |   +4.16 1145 |  Duquesne
1702  Diamond Watters           =  -0.19      160  |   +0.66 1037 |   -0.85 2447 |   -1.57 1644 |  Towson
1703  Sydney Huber              =  -0.19      318  |   +1.96  374 |   -2.15 3062 |   +9.26  766 |  Murray St.
1704  Abby Krzewinski           =  -0.20      186  |   -1.19 2588 |   +0.99  726 |   -2.13 1695 |  North Dakota St.
1705  Arynn Finley              =  -0.20      229  |   -1.38 2696 |   +1.18  601 |   +0.75 1435 |  Arizona
1706  Chloe Mann                =  -0.20      306  |   -0.36 1915 |   +0.16 1455 |   +1.27 1383 |  Grand Canyon
1707  Alexis Eberz              =  -0.20      226  |   +0.86  888 |   -1.06 2621 |   -1.79 1669 |  Villanova
1708  Ave Odegard               =  -0.20      152  |   +0.14 1425 |   -0.34 1958 |  -11.21 2406 |  Saint Mary's (CA)
1709  Jada Graves               =  -0.20      203  |   -1.13 2544 |   +0.92  775 |   -4.35 1895 |  Lamar University
1710  Kennedy Younkin           =  -0.20      231  |   -1.46 2737 |   +1.25  553 |  -18.06 2748 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jazzy Wilkerson           =  -0.21      246  |   -0.94 2399 |   +0.74  934 |   -1.51 1640 |  Idaho St.
1712  Hayven Smith              =  -0.21      254  |   +0.71  999 |   -0.91 2509 |   -2.82 1757 |  Western Ky.
1713  Toni Smith                =  -0.21      113  |   +0.36 1259 |   -0.58 2188 |   -7.54 2146 |  American
1714  Maya Kovacic              =  -0.21      109  |   -0.27 1820 |   +0.06 1568 |   -3.40 1808 |  St. Thomas (MN)
1715  Emilia Coleman            =  -0.22      266  |   -0.86 2338 |   +0.64 1008 |   -5.82 2027 |  La Salle
1716  Jordin Richardson         =  -0.22      166  |   -0.64 2151 |   +0.42 1190 |   -9.37 2271 |  Radford
1717  Audreonia Benson          =  -0.22      222  |   -1.26 2635 |   +1.04  686 |   -2.31 1710 |  Arkansas St.
1718  Caylee Simpson            =  -0.22      189  |   -0.88 2351 |   +0.66  998 |  -11.61 2432 |  Alabama St.
1719  Abby Jegede               =  -0.22      258  |   -1.09 2515 |   +0.87  826 |   -4.21 1879 |  Col. of Charleston
1720  Ellie Richardson          =  -0.23      259  |   +0.40 1230 |   -0.63 2232 |   +5.08 1073 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Mariah Sain               =  -0.23      316  |   -0.85 2329 |   +0.62 1029 |   -0.54 1555 |  Charlotte
1722  Haeli Tart                =  -0.23      147  |   -0.96 2418 |   +0.74  941 |   +2.47 1285 |  Southern Ill.
1723  Rory Conboy               =  -0.23      140  |   -0.09 1638 |   -0.15 1777 |   -5.47 2001 |  SIUE
1724  Kiara Croskey             =  -0.24      297  |   -1.02 2459 |   +0.78  896 |   +1.48 1369 |  Austin Peay
1725  Destiny Robinson          =  -0.24      177  |   -0.10 1651 |   -0.14 1771 |   -0.18 1521 |  Toledo
1726  Alex Newson               =  -0.24      297  |   +0.31 1300 |   -0.55 2167 |  +10.72  685 |  Rhode Island
1727  ZaRihanna Rudolph         =  -0.24      225  |   +0.73  981 |   -0.97 2549 |   -6.79 2093 |  Jacksonville
1728  Claudia Lazaro            =  -0.25      266  |   -0.35 1907 |   +0.11 1508 |   -8.82 2235 |  New Haven
1729  Melissa Odom              =  -0.25      172  |   -0.05 1604 |   -0.20 1836 |   +6.50  955 |  Florida St.
1730  Evelyn Shane              =  -0.25      319  |   +1.33  630 |   -1.58 2891 |   -0.38 1539 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Veronaye Charlton         =  -0.25      275  |   -0.34 1897 |   +0.09 1536 |   -1.18 1613 |  Austin Peay
1732  Salese Blow               =  -0.25      123  |   +0.29 1310 |   -0.54 2157 |   +6.90  924 |  Texas A&M
1733  Marya Hudgins             =  -0.26      126  |   -0.57 2103 |   +0.32 1283 |  +12.57  604 |  West Virginia
1734  Zaniah Zellous            =  -0.26      165  |   -0.45 1994 |   +0.19 1420 |   +0.89 1423 |  East Carolina
1735  Paige Engels              =  -0.26      174  |   -0.18 1737 |   -0.08 1716 |   -6.87 2098 |  Cornell
1736  Janie Bachmann            =  -0.26      339  |   -0.28 1840 |   +0.02 1600 |   -5.71 2017 |  Holy Cross
1737  Nora Ezike                =  -0.26      352  |   +0.21 1374 |   -0.47 2092 |   -7.76 2170 |  Stanford
1738  Amiyah Reynolds           =  -0.26      192  |   -0.36 1921 |   +0.10 1518 |   -3.83 1842 |  UT Arlington
1739  Caitlyn Jones             =  -0.26      511  |   +0.92  838 |   -1.18 2695 |   +6.40  962 |  UCF
1740  Lydia Cajuste             =  -0.26      210  |   +0.16 1409 |   -0.42 2044 |   -3.45 1815 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Alexis Hess               =  -0.26      163  |   -0.82 2300 |   +0.55 1086 |   +3.54 1200 |  Sacramento St.
1742  Jada Cook                 =  -0.27      203  |   +0.10 1467 |   -0.36 1981 |   -0.35 1535 |  Stony Brook
1743  Tiani Ellison             =  -0.27      191  |   -0.03 1586 |   -0.24 1875 |   -3.59 1822 |  Central Ark.
1744  Jessie Joaquim            =  -0.27      306  |   -0.68 2183 |   +0.41 1207 |   -6.70 2087 |  Akron
1745  Haven Joseph              =  -0.27      186  |   -0.76 2258 |   +0.49 1126 |  -13.70 2539 |  Oral Roberts
1746  Dani Guedet               =  -0.27      315  |   -0.13 1690 |   -0.14 1774 |   -9.54 2278 |  Valparaiso
1747  Ella Mahaffey             =  -0.27      250  |   +0.05 1510 |   -0.33 1946 |   -7.58 2149 |  Colgate
1748  Elizabeth Lavoie          =  -0.27      193  |   -0.12 1670 |   -0.16 1787 |   +1.00 1411 |  New Hampshire
1749  Leah Crosby               =  -0.27      386  |   -0.52 2058 |   +0.25 1351 |   -8.19 2202 |  FDU
1750  Katie Fox                 =  -0.28      176  |   -0.56 2095 |   +0.29 1308 |   -4.40 1900 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Audrey Annee              =  -0.28      108  |   -0.47 2006 |   +0.19 1422 |   +0.69 1442 |  Army West Point
1752  Sophie Nascimento         =  -0.28      320  |   -0.37 1926 |   +0.09 1532 |   -5.55 2005 |  Sacred Heart
1753  Lili Harrison             =  -0.28      139  |   -0.93 2385 |   +0.65 1003 |   -2.86 1763 |  Wichita St.
1754  Rita Gomes                =  -0.28      116  |   +0.67 1030 |   -0.94 2526 |   -7.55 2148 |  Milwaukee
1755  Alexandra Eldredge        =  -0.28      148  |   -1.63 2821 |   +1.36  489 |   +0.37 1470 |  Dartmouth
1756  Kiaya Davis               =  -0.28      197  |   +0.28 1320 |   -0.56 2173 |  -11.55 2427 |  Campbell
1757  Taylor Rietveld           =  -0.28      137  |   +0.23 1351 |   -0.51 2128 |   -4.29 1887 |  North Texas
1758  Laila Abdurraqib          =  -0.28      248  |   +0.35 1268 |   -0.63 2234 |   -5.85 2029 |  New Mexico
1759  Doyinsola Modesayor Lijir =  -0.28      263  |   +1.46  567 |   -1.74 2943 |   +1.59 1358 |  DePaul
1760  Caydence Hadley           =  -0.28      355  |   +0.62 1062 |   -0.91 2503 |   +2.36 1297 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Casey Vyverman            =  -0.28      199  |   -1.04 2478 |   +0.76  923 |   -0.61 1562 |  Western Mich.
1762  Rita Nazario              =  -0.29      228  |   -0.23 1783 |   -0.06 1689 |   -5.44 2000 |  CSUN
1763  Cha Gardner               =  -0.29      203  |   -0.70 2207 |   +0.42 1192 |   -4.79 1943 |  SFA
1764  Emma Najjuma              =  -0.29      176  |   +0.14 1430 |   -0.42 2047 |   -2.55 1730 |  Santa Clara
1765  Nyla McFadden             =  -0.29      213  |   -0.21 1765 |   -0.08 1711 |   +7.03  908 |  UCF
1766  Izzy McPherson            =  -0.29      361  |   -1.21 2604 |   +0.92  776 |   +6.23  979 |  Chattanooga
1767  Kayanna Cox               =  -0.29      273  |   +0.46 1178 |   -0.75 2345 |   -2.40 1714 |  UIW
1768  Cyriah Griffin            =  -0.29      246  |   -0.93 2382 |   +0.63 1020 |   +4.04 1151 |  VCU
1769  Averi Aaron               =  -0.30      315  |   -0.51 2041 |   +0.21 1400 |   +4.82 1098 |  Purdue
1770  Stephie Salumu            =  -0.30      278  |   -1.01 2444 |   +0.71  963 |  -13.17 2517 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Jaida Mcdonald            =  -0.30      165  |   -1.01 2453 |   +0.72  957 |  -11.29 2413 |  Old Dominion
1772  Lanelle Wright            =  -0.30      208  |   +0.13 1434 |   -0.43 2058 |   +1.14 1398 |  Grand Canyon
1773  Alondra Lizama            =  -0.30      147  |   +0.58 1093 |   -0.89 2484 |  -12.50 2482 |  Northern Ariz.
1774  Danielle Cameron          =  -0.30      328  |   +0.06 1506 |   -0.36 1979 |   -3.14 1784 |  Youngstown St.
1775  Angeliki Ziaka            =  -0.31      346  |   -0.75 2251 |   +0.44 1167 |   -2.40 1715 |  UC Davis
1776  Gracie Gallegos           =  -0.31      307  |   -0.72 2227 |   +0.41 1197 |   +1.82 1337 |  UC Irvine
1777  Emma Hart                 =  -0.31      210  |   -0.75 2244 |   +0.43 1177 |  -11.74 2441 |  Denver
1778  Alexandra Cummins         =  -0.31      302  |   +0.29 1312 |   -0.60 2202 |   +0.17 1490 |  UC San Diego
1779  Jestiny Dixon             =  -0.31      230  |   -2.03 3010 |   +1.72  344 |  -29.29 3094 |  Southern U.
1780  Nalyce Dudley             =  -0.31      330  |   -1.50 2760 |   +1.19  595 |   -5.38 1995 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Katelyn Field             =  -0.32      124  |   +0.11 1454 |   -0.43 2054 |   +3.59 1197 |  Oregon St.
1782  Eanae Dagons              =  -0.32      350  |   -0.61 2133 |   +0.29 1306 |   -4.71 1939 |  Indiana St.
1783  Mary Copple               =  -0.32      116  |   -1.52 2771 |   +1.20  583 |   -7.15 2119 |  Canisius
1784  Quinn Eubank              =  -0.32      373  |   -0.53 2068 |   +0.21 1401 |   -8.72 2230 |  Belmont
1785  Rosa Smith                =  -0.32      280  |   -0.93 2393 |   +0.61 1038 |   +0.89 1422 |  UC San Diego
1786  Alayna Kraus              =  -0.33      204  |   -0.21 1763 |   -0.12 1751 |   +1.78 1339 |  San Diego St.
1787  Camryn Collins            =  -0.33      271  |   +0.32 1294 |   -0.64 2242 |   -0.28 1529 |  Northeastern
1788  Kat Righeimer             =  -0.33      164  |   +2.17  307 |   -2.50 3131 |   +1.49 1368 |  Northwestern
1789  Angel Wilkinson           =  -0.33      224  |   -1.66 2837 |   +1.33  499 |  -13.22 2521 |  Grambling
1790  Neso Anisiobi             =  -0.33      227  |   -0.05 1603 |   -0.28 1912 |  -13.62 2534 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Heidur Karlsdottir        =  -0.33      171  |   +0.27 1329 |   -0.59 2201 |  +10.75  683 |  Colorado St.
1792  Olivia Medford            =  -0.33      229  |   -0.50 2036 |   +0.17 1446 |   -6.05 2046 |  Tarleton St.
1793  Cheyanne Kemp             =  -0.33      196  |   -0.02 1567 |   -0.32 1937 |   -1.75 1665 |  Central Ark.
1794  Zoe Shanahan              =  -0.33      156  |   -0.10 1648 |   -0.24 1871 |   +1.83 1336 |  Pepperdine
1795  Anja Ekstrom              =  -0.33      169  |   +1.01  785 |   -1.34 2782 |   -8.04 2191 |  McNeese
1796  Osadebamwen Igbinedion Om =  -0.34      270  |   -0.84 2324 |   +0.51 1115 |  -10.03 2309 |  Valparaiso
1797  Emilia Dannebauer         =  -0.34      118  |   -0.13 1688 |   -0.21 1845 |   +1.32 1380 |  UAB
1798  Ava Locklear              =  -0.34      328  |   -1.12 2543 |   +0.79  891 |   +3.78 1177 |  NJIT
1799  Alanna Neale              =  -0.34      345  |   +0.52 1139 |   -0.86 2455 |   -0.31 1531 |  Seattle U
1800  Alli Carlson              =  -0.34      291  |   -1.66 2838 |   +1.32  504 |   -1.69 1659 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Magda Freire              =  -0.34      206  |   +0.29 1315 |   -0.63 2233 |   -6.73 2090 |  Dartmouth
1802  Kayla Cleaveland          =  -0.34      413  |   -0.79 2276 |   +0.44 1169 |   -0.79 1579 |  Ga. Southern
1803  Malaya Jones              =  -0.34      385  |   -1.08 2506 |   +0.73  942 |   -2.55 1731 |  Louisiana
1804  Madison Fitzgibbon        =  -0.35      293  |   +0.42 1214 |   -0.76 2360 |   -5.75 2021 |  Milwaukee
1805  Kali Barrett              =  -0.35      112  |   -1.24 2623 |   +0.89  807 |   +0.56 1455 |  Cincinnati
1806  Milee Smith               =  -0.35      222  |   -0.11 1664 |   -0.23 1869 |   +7.86  855 |  Dayton
1807  Josie Agnew               =  -0.35      316  |   -0.95 2409 |   +0.61 1041 |   +2.57 1279 |  California Baptist
1808  Nya Burns                 =  -0.35      299  |   -0.77 2267 |   +0.43 1183 |   +0.12 1495 |  UAB
1809  Kirsten Lewis-Williams    =  -0.35      373  |   -0.39 1950 |   +0.04 1584 |   +1.68 1350 |  Eastern Ky.
1810  Va'Nyah Otey              =  -0.35      224  |   -0.46 2004 |   +0.11 1505 |  -13.36 2526 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Madison Ohm               =  -0.36      355  |   -0.05 1605 |   -0.31 1930 |   -5.40 1996 |  Marist
1812  Yana Karamfilova          =  -0.36      193  |   -0.15 1706 |   -0.21 1849 |   -5.40 1997 |  Pacific
1813  Emily Bratton             =  -0.36      271  |   +0.06 1504 |   -0.42 2041 |   +2.28 1303 |  Marshall
1814  Jade Clack                =  -0.36      296  |   -0.00 1554 |   -0.36 1976 |  +12.65  599 |  Tulsa
1815  Drew Jordon               =  -0.36      166  |   -1.51 2766 |   +1.15  619 |   -6.73 2089 |  New Mexico
1816  Colleen Phiri             =  -0.36      344  |   -1.25 2628 |   +0.89  816 |   -5.12 1967 |  Holy Cross
1817  Amelia Hobson             =  -0.36      344  |   +0.77  948 |   -1.14 2665 |   -4.64 1929 |  FGCU
1818  Colleena Bryant           =  -0.37      186  |   +1.26  664 |   -1.63 2904 |   -6.66 2085 |  Detroit Mercy
1819  Haley Walker              =  -0.37      138  |   +0.29 1308 |   -0.66 2257 |   +0.92 1418 |  Fla. Atlantic
1820  Sydney White              =  -0.37      261  |   -0.29 1849 |   -0.08 1717 |   -1.39 1630 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Clearia Peterson          =  -0.37      188  |   -0.63 2149 |   +0.26 1336 |   +0.04 1500 |  Austin Peay
1822  Britiya Curtis            =  -0.37      296  |   -0.66 2178 |   +0.29 1305 |   -2.76 1749 |  Nicholls
1823  Otaifo Esenabhalu         =  -0.37      237  |   -0.92 2370 |   +0.55 1089 |   +1.15 1396 |  North Texas
1824  Destini Craig             =  -0.37      329  |   +0.65 1044 |   -1.02 2599 |   -5.07 1964 |  IU Indy
1825  LaReesha Cawthorn         =  -0.37      242  |   +0.20 1384 |   -0.57 2182 |   -4.44 1906 |  Tennessee Tech
1826  Lea Vukic                 =  -0.37      268  |   -1.26 2631 |   +0.88  818 |   +3.79 1176 |  Yale
1827  Shirel Nahum              =  -0.37      272  |   +0.17 1396 |   -0.54 2160 |   +2.01 1322 |  UC Irvine
1828  SaBreya Monsanto          =  -0.37      160  |   -1.25 2627 |   +0.87  823 |   -1.35 1626 |  ETSU
1829  Lianna Baxter             =  -0.37      165  |   -0.70 2208 |   +0.33 1272 |   -4.02 1860 |  Oakland
1830  Destiny Lewis             =  -0.37      112  |   -0.46 2003 |   +0.09 1537 |  -24.77 2995 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Lily Graves               =  -0.38      177  |   -1.02 2462 |   +0.65 1005 |   -8.14 2198 |  Southern Ind.
1832  Ebbony Wilson             =  -0.38      109  |   +0.12 1441 |   -0.50 2116 |   +9.21  769 |  UNCW
1833  Chloe Escanillas          =  -0.38      231  |   -0.04 1599 |   -0.34 1953 |   -4.57 1921 |  Marist
1834  Justine Mouyokolo         =  -0.38      176  |   -0.23 1782 |   -0.15 1784 |   +5.73 1015 |  New Mexico St.
1835  Naia Tanuvasa             =  -0.38      229  |   -0.61 2134 |   +0.23 1373 |   -0.38 1540 |  Utah Valley
1836  Precious Omoshola         =  -0.38      204  |   -0.46 2005 |   +0.08 1543 |   +2.07 1316 |  Fordham
1837  Izzy Adams                =  -0.38      320  |   -0.39 1946 |   +0.00 1615 |   +5.31 1054 |  Bryant
1838  Noelle Anthon             =  -0.39      110  |   -0.54 2076 |   +0.15 1463 |   +7.21  888 |  Marquette
1839  Alex Pirog                =  -0.39      218  |   -0.97 2420 |   +0.58 1063 |   -5.78 2024 |  Northern Colo.
1840  Jada Leonard              =  -0.39      222  |   -0.69 2201 |   +0.30 1295 |   -4.65 1931 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kaleigh Thompson          =  -0.39      194  |   +0.34 1274 |   -0.74 2330 |   +9.53  749 |  Louisiana Tech
1842  Emma Pique                =  -0.39      176  |   -1.71 2875 |   +1.32  505 |  +10.67  687 |  Texas St.
1843  Evangelia Paulk           =  -0.39      128  |   +0.46 1180 |   -0.85 2448 |   +8.75  796 |  Iowa St.
1844  Chloe Gannon              =  -0.39      245  |   +0.44 1190 |   -0.84 2435 |   -7.64 2159 |  Southern Ind.
1845  Ny'Keria Flowers          =  -0.40      202  |   -0.81 2298 |   +0.42 1193 |   -9.88 2294 |  Alabama St.
1846  Kya Hurt                  =  -0.40      137  |   +0.69 1013 |   -1.09 2639 |   +6.76  932 |  UCF
1847  Elizabeth Abiara          =  -0.40      172  |   +0.44 1191 |   -0.84 2437 |   +3.34 1213 |  Sacramento St.
1848  Leyocha Marigney          =  -0.40      180  |   -1.08 2505 |   +0.68  983 |   -0.49 1547 |  Marshall
1849  Joniyah Bland-Fitzpatrick =  -0.40      306  |   +0.33 1283 |   -0.73 2316 |   -1.47 1635 |  Bowling Green
1850  Rachael Chilicki          =  -0.40      220  |   +0.03 1534 |   -0.43 2057 |  -19.27 2806 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Rayne Wright              =  -0.40      213  |   +1.13  729 |   -1.53 2868 |   +6.73  936 |  Richmond
1852  Ellery Minch              =  -0.41      127  |   +0.05 1513 |   -0.46 2086 |   -5.33 1987 |  Western Ky.
1853  Pahlyss Hokianga          =  -0.41      207  |   +0.42 1208 |   -0.83 2432 |   +3.49 1203 |  Portland
1854  Linda Amaning             =  -0.42      173  |   -0.74 2240 |   +0.33 1275 |   -4.13 1869 |  Central Ark.
1855  Aiyanna Perkins           =  -0.42      317  |   -1.04 2476 |   +0.62 1031 |   -0.40 1543 |  Massachusetts
1856  Catherine Gilwee          =  -0.42      347  |   +1.51  540 |   -1.93 3005 |   +0.45 1463 |  Vermont
1857  McKenna Johnson           =  -0.42      125  |   -1.33 2671 |   +0.91  792 |   -4.33 1891 |  North Dakota St.
1858  Celena Grant              =  -0.43      248  |   +0.14 1421 |   -0.57 2178 |   -7.43 2138 |  Canisius
1859  Kamryn Corporan           =  -0.43      314  |   +0.38 1241 |   -0.81 2403 |   -5.34 1989 |  Jacksonville St.
1860  Delainey Miller           =  -0.43      304  |   +0.07 1490 |   -0.50 2115 |   -2.37 1712 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Janyah Bohanon            =  -0.43      376  |   +0.40 1231 |   -0.82 2420 |  -14.44 2575 |  Eastern Ill.
1862  Jenna Twedt               =  -0.43      264  |   +0.75  958 |   -1.18 2697 |  -11.09 2398 |  UNI
1863  Sienna Papanastasiou-Thom =  -0.43      279  |   +0.87  885 |   -1.30 2764 |   -0.00 1507 |  Vermont
1864  Avery Mier                =  -0.44      114  |   -1.12 2541 |   +0.69  975 |   -5.11 1966 |  Central Ark.
1865  Katarina Knezevic         =  -0.44      113  |   -0.17 1720 |   -0.27 1905 |   +6.55  950 |  VCU
1866  Chelsy Singleton          =  -0.44      215  |   -0.59 2107 |   +0.15 1471 |  -11.22 2407 |  A&M-Corpus Christi
1867  Paris Lauro               =  -0.45      148  |   +0.70 1005 |   -1.14 2668 |   -2.44 1718 |  Weber St.
1868  Eva DeChent               =  -0.45      358  |   -0.13 1691 |   -0.31 1935 |   +2.44 1288 |  San Diego St.
1869  Ongolea Afu               =  -0.45      218  |   +1.00  795 |   -1.44 2828 |   +0.02 1504 |  West Ga.
1870  Logan Luebbers Palmer     =  -0.45      237  |   -0.19 1753 |   -0.25 1892 |   -8.74 2231 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Grace Sundback            =  -0.45      176  |   -0.61 2128 |   +0.16 1457 |   +1.02 1409 |  Siena
1872  Aoibhe Gormley            =  -0.45      146  |   +0.05 1512 |   -0.50 2118 |   -4.19 1878 |  Boston U.
1873  Kylie Marshall            =  -0.45      210  |   -1.12 2539 |   +0.67  995 |   +5.36 1049 |  Southern Miss.
1874  Skyla Tuthill             =  -0.45      360  |   -0.30 1862 |   -0.15 1782 |   -3.20 1792 |  Fla. Atlantic
1875  Kayte-Madison Bjornstad   =  -0.45      271  |   +0.09 1471 |   -0.55 2165 |   -8.22 2204 |  Samford
1876  Morgan Borgstadt          =  -0.46      266  |   -2.19 3057 |   +1.74  334 |   -4.36 1896 |  UIW
1877  Kinley Paterson           =  -0.46      186  |   +0.32 1291 |   -0.78 2369 |   +1.18 1394 |  USC Upstate
1878  Hannah Coons              =  -0.46      210  |   +0.59 1088 |   -1.05 2612 |  -10.84 2368 |  Oral Roberts
1879  Ofek Talker               =  -0.46      129  |   +0.33 1285 |   -0.79 2382 |   +5.64 1021 |  DePaul
1880  Laura Hauge               =  -0.46      233  |   +0.11 1452 |   -0.57 2187 |   -3.31 1800 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Joya Crawford             =  -0.46      276  |   +0.38 1242 |   -0.85 2440 |   +1.87 1329 |  Cincinnati
1882  Avery Gordon              =  -0.47      215  |   +0.01 1549 |   -0.47 2094 |   +4.12 1148 |  Purdue
1883  Stacy Chovino             =  -0.47      291  |   -0.38 1934 |   -0.09 1730 |   +5.63 1023 |  New Mexico St.
1884  Skylar Durley             =  -0.47      250  |   +0.03 1539 |   -0.50 2113 |  -13.46 2529 |  Penn St.
1885  Taliah Lee                =  -0.47      226  |   -0.02 1568 |   -0.46 2079 |  -10.62 2353 |  Lipscomb
1886  Merceius Mili             =  -0.47      105  |   -0.10 1647 |   -0.38 1997 |  -16.61 2685 |  Wyoming
1887  Grecia Ferrer Leal        =  -0.48      377  |   -2.24 3065 |   +1.76  322 |   +1.70 1347 |  FIU
1888  Alaina Dadzie             =  -0.48      122  |   +0.76  952 |   -1.24 2733 |   -2.62 1739 |  Bucknell
1889  Madison Hurta             =  -0.48      148  |   +0.73  977 |   -1.21 2714 |   -4.86 1946 |  Houston Christian
1890  Aubree Hupp               =  -0.48      318  |   -0.00 1557 |   -0.48 2099 |   -5.53 2004 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Emilie Brzoňová           =  -0.48      144  |   -0.32 1879 |   -0.16 1794 |   +0.04 1501 |  Virginia
1892  Trinity Massenberg        =  -0.48      219  |   -0.11 1666 |   -0.37 1986 |   +1.86 1334 |  George Mason
1893  Karris Allen              =  -0.48      347  |   +0.52 1138 |   -1.00 2578 |  -14.09 2558 |  Southeast Mo. St.
1894  Naomi Benson              =  -0.48      136  |   -0.44 1991 |   -0.04 1663 |   +2.39 1295 |  Cincinnati
1895  Mason Quinn               =  -0.49      301  |   +0.58 1092 |   -1.07 2625 |   +1.20 1391 |  Boise St.
1896  Anaya Harris              =  -0.49      168  |   +0.08 1486 |   -0.57 2177 |   -2.69 1747 |  Marshall
1897  Gianna Angiolet           =  -0.49      284  |   -0.12 1673 |   -0.37 1988 |  -12.42 2477 |  UTRGV
1898  Unique Horton             =  -0.49      312  |   -0.38 1942 |   -0.10 1738 |   -2.86 1762 |  Ga. Southern
1899  Makayla Johnson           =  -0.49      249  |   -1.40 2713 |   +0.91  786 |   +1.28 1382 |  George Mason
1900  Aina Grane Torres         =  -0.50      196  |   -1.13 2548 |   +0.63 1024 |   -6.58 2081 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Maria Sánchez Pitarch     =  -0.50      336  |   +0.04 1529 |   -0.54 2151 |   -6.38 2066 |  Canisius
1902  Inés Sotelo Míguez        =  -0.50      439  |   -0.26 1815 |   -0.24 1872 |   -7.84 2178 |  Stanford
1903  Olivia Tredrea            =  -0.50      179  |   -0.30 1858 |   -0.20 1842 |   -2.30 1707 |  North Ala.
1904  Mia Gaines                =  -0.51      138  |   -0.88 2350 |   +0.37 1235 |   +0.84 1425 |  Southern Ill.
1905  Shaneka Campbell          =  -0.51      116  |   +0.61 1068 |   -1.12 2658 |   +2.44 1289 |  Richmond
1906  Peyton Hill               =  -0.51      381  |   +0.80  938 |   -1.30 2767 |  -10.85 2369 |  Eastern Mich.
1907  Maya Chocano              =  -0.51      163  |   -0.65 2155 |   +0.13 1489 |   -2.24 1702 |  Arkansas St.
1908  Karis Finley              =  -0.52      215  |   -0.79 2275 |   +0.27 1329 |   -3.10 1778 |  Drake
1909  Ruth Banjoko              =  -0.52      234  |   +0.18 1393 |   -0.70 2290 |  -13.07 2514 |  Ark.-Pine Bluff
1910  Jalei Pillow              =  -0.52      321  |   +1.34  625 |   -1.86 2989 |   -5.72 2019 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Emerald Parker            =  -0.53      330  |   -0.96 2417 |   +0.44 1173 |   +7.20  889 |  Texas A&M
1912  Amelia Raidaveta          =  -0.53      104  |   -0.23 1773 |   -0.30 1927 |   -6.23 2058 |  Nevada
1913  N'Kiyah Burge             =  -0.53      163  |   +0.04 1520 |   -0.57 2180 |   -4.69 1936 |  UIW
1914  Camille Wiley             =  -0.53      118  |   -0.96 2413 |   +0.43 1181 |  -24.16 2977 |  LIU
1915  Gracyn Gilliard           =  -0.53      162  |   -0.30 1861 |   -0.23 1866 |  -16.08 2656 |  Stanford
1916  Summah Hanson             =  -0.53      195  |   -1.06 2491 |   +0.53 1101 |   +1.54 1365 |  UC Irvine
1917  Anna Stromberg            =  -0.53      195  |   -0.28 1841 |   -0.25 1889 |   -9.82 2290 |  NIU
1918  Mary Gibbons              =  -0.53      311  |   -0.42 1976 |   -0.11 1743 |  -10.08 2315 |  Navy
1919  Kendall Barnes            =  -0.53      130  |   -0.36 1912 |   -0.18 1820 |   -6.51 2076 |  Milwaukee
1920  Taylor Derkack            =  -0.54      172  |   -0.09 1642 |   -0.45 2072 |   -1.70 1660 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Ella Wickstrom            =  -0.54      238  |   -0.37 1923 |   -0.17 1815 |   -7.88 2179 |  Buffalo
1922  Brooke Murrell            =  -0.54      298  |   -0.47 2007 |   -0.07 1707 |   -9.97 2301 |  Denver
1923  Jasmine Davis             =  -0.54      301  |   -0.40 1960 |   -0.14 1772 |  -13.93 2551 |  Ark.-Pine Bluff
1924  Lorena Awou               =  -0.54      128  |   +0.03 1536 |   -0.57 2184 |  +19.03  372 |  Baylor
1925  Maeva Fotsa               =  -0.54      126  |   -0.33 1883 |   -0.22 1855 |   -7.64 2160 |  Robert Morris
1926  Bolanle Yussuf            =  -0.55      109  |   -0.92 2377 |   +0.38 1230 |  +11.14  659 |  BYU
1927  Brynn Smith               =  -0.55      153  |   +0.13 1435 |   -0.67 2271 |   +5.48 1038 |  Portland
1928  Taryn Campbell            =  -0.55      288  |   +0.50 1154 |   -1.05 2611 |  -12.88 2504 |  Central Conn. St.
1929  Hope Counts               =  -0.55      256  |   -0.03 1585 |   -0.52 2141 |  -10.95 2383 |  Lipscomb
1930  Grace Koepke              =  -0.55      170  |   -0.73 2231 |   +0.18 1440 |  -11.56 2428 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Olivia McGhee             =  -0.55      189  |   -0.47 2015 |   -0.08 1715 |   +4.10 1149 |  Virginia
1932  Kate Schat                =  -0.56      228  |   +0.33 1287 |   -0.88 2482 |   -2.99 1770 |  Santa Clara
1933  Nevaeh Scott              =  -0.56      361  |   -0.28 1835 |   -0.28 1911 |   -8.98 2243 |  ULM
1934  Grace Carstensen          =  -0.56      122  |   -1.49 2756 |   +0.93  765 |   -8.02 2187 |  Fla. Atlantic
1935  Avery Cooper              =  -0.56      124  |   +0.21 1373 |   -0.77 2361 |   -5.58 2007 |  Creighton
1936  Keelie O'Hollaren         =  -0.56      383  |   -0.52 2054 |   -0.04 1664 |   -0.58 1558 |  Air Force
1937  Abbey Vallance            =  -0.56      193  |   -2.34 3089 |   +1.78  315 |   -4.47 1911 |  St. Thomas (MN)
1938  Tessa Towers              =  -0.56      291  |   +0.36 1266 |   -0.92 2513 |   -6.82 2097 |  Ball St.
1939  Laura Molnárová           =  -0.56      121  |   +0.20 1382 |   -0.76 2358 |  -18.65 2774 |  LIU
1940  Inieye Oruh               =  -0.56      180  |   -1.53 2775 |   +0.97  743 |   +0.30 1478 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Maiesha Washington        =  -0.57      216  |   -1.79 2916 |   +1.22  570 |   +0.19 1489 |  Missouri St.
1942  Destinee Salgado          =  -0.57      142  |   +0.09 1482 |   -0.65 2252 |   -1.75 1664 |  Charlotte
1943  Ashley Garner             =  -0.57      277  |   -0.48 2023 |   -0.08 1724 |   -0.11 1510 |  UAB
1944  Diamond Hunter            =  -0.57      114  |   -1.21 2603 |   +0.64 1014 |  -31.55 3121 |  Southern U.
1945  Malvina Haziri            =  -0.57      237  |   -0.28 1843 |   -0.29 1920 |   -5.99 2036 |  Washington St.
1946  Akilah Shelton            =  -0.58      281  |   -1.47 2742 |   +0.89  809 |   -2.61 1738 |  Bethune-Cookman
1947  Crystal Hardy             =  -0.58      121  |   -1.31 2656 |   +0.73  946 |   -8.96 2239 |  N.C. A&T
1948  Promise Njoku             =  -0.58      154  |   -1.63 2813 |   +1.05  683 |   +5.56 1030 |  UNCW
1949  NiYonna Asbelle           =  -0.59      351  |   -0.53 2062 |   -0.06 1695 |  -13.62 2535 |  UNC Asheville
1950  Erin Sellers              =  -0.59      158  |   -0.40 1959 |   -0.19 1828 |   -4.67 1934 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Shaena Brew               =  -0.59      323  |   +0.55 1118 |   -1.14 2669 |   -9.87 2293 |  Akron
1952  Sydnie Rodriguez          =  -0.59      306  |   -0.23 1777 |   -0.36 1983 |   -7.63 2156 |  San Jose St.
1953  Indya Davis               =  -0.59      276  |   -1.18 2579 |   +0.59 1054 |  -19.58 2821 |  Central Mich.
1954  Zaniyah Williams          =  -0.59      107  |   -0.38 1936 |   -0.21 1852 |   -1.97 1681 |  Auburn
1955  Raven Sims                =  -0.60      233  |   +1.14  724 |   -1.73 2939 |  -13.42 2528 |  UT Martin
1956  Kyraha Parnell            =  -0.60      138  |   -0.05 1602 |   -0.55 2166 |   +4.36 1129 |  Furman
1957  Taylah Murtagh            =  -0.60      255  |   -0.82 2308 |   +0.22 1385 |   -7.38 2134 |  Manhattan
1958  Liv Collins               =  -0.60      124  |   -0.41 1963 |   -0.19 1831 |  -17.04 2708 |  Portland St.
1959  SAMIAH.PUCKETT            =  -0.60      100  |   -0.43 1982 |   -0.17 1806 |  -10.67 2355 |  South Carolina St.
1960  Ashlynn Chlarson          =  -0.60      166  |   -0.48 2018 |   -0.12 1760 |   +1.22 1388 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Mallory McQuietor         =  -0.61      286  |   +0.41 1222 |   -1.02 2591 |   -9.84 2292 |  Denver
1962  Juju Leroux               =  -0.61      322  |   -0.24 1788 |   -0.37 1987 |   -3.23 1795 |  Fla. Atlantic
1963  Chloe Vasquez             =  -0.61      409  |   -0.71 2217 |   +0.10 1515 |   +0.47 1461 |  Iona
1964  Grace Foster              =  -0.61      261  |   +0.10 1463 |   -0.71 2297 |   +1.85 1335 |  Boise St.
1965  Nina Horvath              =  -0.61      156  |   -1.03 2466 |   +0.41 1196 |   -4.63 1927 |  East Texas A&M
1966  Sophie Lentfer            =  -0.61      236  |   -0.88 2352 |   +0.27 1331 |   -3.32 1802 |  UC Davis
1967  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.30 1859 |   -0.31 1933 |   +7.83  856 |  Idaho
1968  MG Talle                  =  -0.61      332  |   -0.39 1944 |   -0.23 1860 |   +4.49 1121 |  Dayton
1969  Rachel Kaus               =  -0.61      295  |   -0.23 1780 |   -0.39 2002 |   -6.47 2071 |  Cornell
1970  Breaunna Ward             =  -0.62      156  |   -1.34 2678 |   +0.72  949 |   -1.19 1615 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Zanai Barnett-Gay         =  -0.62      333  |   -0.16 1718 |   -0.46 2082 |   -5.96 2033 |  Navy
1972  Amaya Williams            =  -0.62      187  |   -0.06 1616 |   -0.56 2175 |   -2.78 1751 |  UT Arlington
1973  Harisa Mehmedovic         =  -0.63       99  |   -1.00 2438 |   +0.37 1237 |  -16.16 2664 |  UC Riverside
1974  A'Maya Holton             =  -0.63      252  |   -0.24 1786 |   -0.39 2006 |   -6.55 2080 |  UIW
1975  Brianna Byars             =  -0.63      540  |   +0.25 1343 |   -0.88 2481 |   +1.75 1341 |  Georgetown
1976  Jade Rucker               =  -0.63      237  |   -1.75 2900 |   +1.12  638 |   +0.25 1482 |  Austin Peay
1977  Stephany Goncalves        =  -0.63      221  |   -0.68 2184 |   +0.04 1579 |   -6.49 2074 |  Tarleton St.
1978  Carla Viegas              =  -0.63      403  |   +0.22 1356 |   -0.86 2457 |   +1.69 1349 |  Duquesne
1979  Aiyanna Culver            =  -0.64      119  |   +0.31 1301 |   -0.95 2528 |   -7.42 2137 |  ULM
1980  Katka Sediva              =  -0.64      147  |   -0.69 2200 |   +0.05 1572 |   +2.08 1315 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Nia Chima                 =  -0.64      286  |   -0.68 2191 |   +0.04 1586 |   -0.72 1569 |  UMass Lowell
1982  Kennedy Hall              =  -0.65      146  |   -0.00 1556 |   -0.65 2246 |   -3.93 1852 |  Hampton
1983  Lola Bond                 =  -0.65      104  |   +0.07 1494 |   -0.72 2300 |   -4.23 1883 |  Western Ky.
1984  Aina Perez Mesquida       =  -0.65      245  |   -0.98 2428 |   +0.33 1271 |   +0.31 1477 |  Rider
1985  Jada Mills                =  -0.65      156  |   -0.91 2368 |   +0.26 1345 |  -16.58 2681 |  Saint Peter's
1986  Gwendlyn McGrew           =  -0.65      309  |   +0.55 1119 |   -1.21 2708 |   -3.44 1813 |  UIW
1987  MADDIE.LEACH              =  -0.66      198  |   -0.13 1684 |   -0.53 2144 |   +6.74  935 |  James Madison
1988  Yves Cox                  =  -0.66      152  |   -0.24 1792 |   -0.41 2034 |   -9.06 2251 |  N.C. A&T
1989  Fatima Ibrahim            =  -0.66      143  |   +0.21 1375 |   -0.86 2459 |   +4.90 1092 |  Dayton
1990  Madison Williams          =  -0.66      193  |   +0.43 1205 |   -1.09 2633 |   -4.69 1937 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sidney Quinn              =  -0.66      104  |   -0.50 2033 |   -0.16 1801 |  -10.95 2380 |  Navy
1992  Preslee Hartsock          =  -0.67      292  |   -0.14 1694 |   -0.53 2148 |  -11.04 2393 |  Oral Roberts
1993  Hayden Hearst             =  -0.68      126  |   +0.29 1309 |   -0.97 2546 |  +10.75  682 |  Texas St.
1994  Liv Yergensen             =  -0.68      221  |   -1.49 2754 |   +0.81  874 |   -4.07 1863 |  Pacific
1995  Jelena Savic              =  -0.68      213  |   -0.92 2373 |   +0.24 1368 |   +3.08 1233 |  Sacramento St.
1996  Fernanda Ovalle           =  -0.69      347  |   -0.26 1812 |   -0.42 2046 |  -10.61 2351 |  Eastern Mich.
1997  Delaney Arredondo         =  -0.69      165  |   -0.96 2415 |   +0.27 1325 |   -7.49 2141 |  Nevada
1998  MD Ntambue                =  -0.69      409  |   -1.41 2723 |   +0.73  947 |   -8.43 2214 |  Loyola Chicago
1999  Denver Carlton            =  -0.69      210  |   -0.59 2116 |   -0.10 1731 |   +0.66 1448 |  William & Mary
2000  Mia Gestosani             =  -0.69      337  |   -1.41 2722 |   +0.72  951 |   +3.60 1194 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Silvia Gonzalez           =  -0.69      333  |   -0.07 1619 |   -0.63 2231 |   -0.90 1591 |  Cleveland St.
2002  Marley Long               =  -0.69      183  |   -0.33 1888 |   -0.36 1980 |   -1.12 1607 |  William & Mary
2003  Amaya Harris              =  -0.69      354  |   -0.53 2060 |   -0.17 1804 |  -15.61 2639 |  N.C. Central
2004  Anja Djukic               =  -0.69      265  |   -0.68 2186 |   -0.02 1644 |   -5.58 2006 |  Coastal Carolina
2005  Kenleigh Woods            =  -0.70      310  |   -0.66 2175 |   -0.04 1665 |   -0.76 1573 |  Eastern Ky.
2006  Sierra Carson             =  -0.70      170  |   -1.19 2590 |   +0.49 1128 |   -1.37 1628 |  Dartmouth
2007  Cristina Jones            =  -0.70      390  |   +0.52 1137 |   -1.22 2722 |   -0.52 1550 |  Seattle U
2008  Ava Marr                  =  -0.70      295  |   +0.04 1525 |   -0.74 2338 |   +9.95  722 |  Fresno St.
2009  Idaysia Mercer            =  -0.70      226  |   -0.47 2009 |   -0.23 1870 |   -6.28 2061 |  Longwood
2010  Saniya Jackson            =  -0.71      340  |   +1.43  579 |   -2.14 3057 |   -8.05 2194 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Grace O'Gara              =  -0.72      422  |   +0.52 1133 |   -1.24 2739 |   -0.12 1512 |  West Ga.
2012  Ryiah Wilson              =  -0.72      199  |   -1.57 2789 |   +0.85  839 |   -8.00 2185 |  Winthrop
2013  Kam'Ren Rhodes            =  -0.72      144  |   +0.23 1354 |   -0.95 2532 |  -11.00 2391 |  Akron
2014  Brooklin Dailey           =  -0.72      347  |   -0.68 2193 |   -0.04 1672 |   -3.26 1796 |  Drake
2015  Mylea Monahan             =  -0.73      377  |   -1.00 2435 |   +0.27 1328 |   -3.69 1829 |  Drake
2016  MELONEY.THAMES            =  -0.73      324  |   -0.32 1880 |   -0.40 2022 |   +3.63 1192 |  Southern Miss.
2017  Micaela Carter            =  -0.73      422  |   +0.48 1166 |   -1.21 2712 |   -8.50 2218 |  Kansas City
2018  Mya Zaccagnini            =  -0.73      203  |   +0.66 1034 |   -1.39 2804 |   -5.05 1962 |  Iona
2019  Chloe Chard Peloquin      =  -0.73      142  |   -0.63 2148 |   -0.10 1736 |  -19.84 2834 |  UT Martin
2020  Anika Hyland              =  -0.73      158  |   -1.11 2531 |   +0.37 1234 |   -8.01 2186 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  D'Asia Thomas-Harris      =  -0.73      257  |   -0.91 2367 |   +0.17 1444 |   +6.27  973 |  Arkansas
2022  Maeve McErlane            =  -0.74      111  |   -1.00 2434 |   +0.26 1343 |   +5.81 1009 |  Colorado
2023  Milagros Morell           =  -0.74      243  |   +0.07 1492 |   -0.81 2399 |  -10.90 2374 |  Oakland
2024  Yaiza Paredes Diaz        =  -0.74      152  |   -1.11 2537 |   +0.37 1233 |   +3.58 1198 |  Southern Ill.
2025  Amaya Lacy                =  -0.74      103  |   -0.80 2289 |   +0.06 1562 |   -5.37 1992 |  Wichita St.
2026  Mirembe Twehamye Montanan =  -0.74      303  |   +0.75  967 |   -1.49 2853 |  -14.37 2570 |  Utah St.
2027  Keandra Koorits           =  -0.74      201  |   +0.06 1496 |   -0.81 2400 |   +0.58 1453 |  Pepperdine
2028  Aniya Hubbard             =  -0.74      364  |   -0.12 1674 |   -0.62 2229 |   -7.24 2124 |  Troy
2029  Miya Giles-Jones          =  -0.74      215  |   -0.71 2213 |   -0.03 1661 |  -13.71 2541 |  Florida A&M
2030  Layla Gold                =  -0.75      258  |   -0.78 2273 |   +0.03 1591 |  -12.78 2500 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jocelyn Tate              =  -0.75      222  |   -1.04 2473 |   +0.29 1311 |  -29.75 3102 |  Southern U.
2032  Mahaila Harrison          =  -0.75      360  |   -0.08 1632 |   -0.67 2269 |   -7.60 2154 |  Nevada
2033  Audrey Shindelar          =  -0.75      263  |   +0.52 1142 |   -1.27 2749 |   -5.17 1971 |  South Dakota St.
2034  Callie Levin              =  -0.76      348  |   +0.90  853 |   -1.65 2912 |  -10.81 2359 |  UNI
2035  Leyla Minor               =  -0.76      253  |   -0.57 2099 |   -0.19 1830 |   -4.56 1920 |  UNC Greensboro
2036  Da'Brya Clark             =  -0.76      235  |   -0.73 2230 |   -0.03 1660 |   -2.47 1724 |  Charlotte
2037  Denver Anderson           =  -0.76      271  |   -0.59 2111 |   -0.17 1817 |   -5.02 1957 |  Southern Utah
2038  Gabriella Morales         =  -0.77      120  |   -0.36 1910 |   -0.41 2030 |  -10.35 2340 |  Jacksonville St.
2039  Karma Wynn                =  -0.77      236  |   -0.41 1970 |   -0.35 1967 |  -12.41 2476 |  Northwestern St.
2040  Antil Snoddy              =  -0.77      198  |   +0.08 1488 |   -0.84 2438 |   +1.56 1363 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Tiarna Chambers-Desmond   =  -0.77      159  |   -0.71 2218 |   -0.06 1690 |   -5.34 1990 |  UNC Greensboro
2042  Maxine Sutisna            =  -0.77      126  |   -0.07 1625 |   -0.70 2288 |   -4.72 1940 |  Cal St. Fullerton
2043  Cire Worley               =  -0.77      390  |   -0.66 2180 |   -0.11 1739 |  -16.13 2659 |  Norfolk St.
2044  Chanel Ndi                =  -0.77      133  |   -0.42 1973 |   -0.36 1970 |   -9.08 2253 |  Col. of Charleston
2045  Braylee Winfrey           =  -0.78      301  |   +0.05 1514 |   -0.83 2421 |   -6.13 2051 |  SFA
2046  Elizaveta Filchagina      =  -0.78      120  |   -0.33 1884 |   -0.45 2075 |   -9.33 2268 |  Washington St.
2047  Ava Thomas                =  -0.78      244  |   +0.09 1476 |   -0.87 2472 |   -7.28 2128 |  Quinnipiac
2048  Amiyah Donaldson          =  -0.78      161  |   -1.79 2915 |   +1.00  715 |   -3.98 1858 |  Hampton
2049  Laila Tull                =  -0.78      177  |   -0.82 2304 |   +0.03 1588 |  -17.34 2720 |  Gardner-Webb
2050  Xai Whitfield             =  -0.78      325  |   -0.25 1802 |   -0.53 2147 |   -2.95 1768 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Cristina Sánchez Cerqueir =  -0.79      261  |   -1.93 2968 |   +1.14  622 |   -9.92 2298 |  San Jose St.
2052  Mallory Heise             =  -0.79      105  |   -1.95 2974 |   +1.16  608 |   -4.65 1930 |  St. Bonaventure
2053  Jordyn Dyer               =  -0.79      298  |   -0.39 1945 |   -0.40 2017 |   -4.47 1912 |  Pacific
2054  Denika Lightbourne        =  -0.79      342  |   -0.02 1577 |   -0.77 2367 |   -5.29 1985 |  FGCU
2055  Mearah Whitehead          =  -0.79      343  |   +0.36 1258 |   -1.16 2679 |   -9.09 2255 |  Wofford
2056  Maddie Fitzpatrick        =  -0.80      414  |   -0.69 2195 |   -0.11 1746 |   -8.93 2238 |  Maine
2057  Ineivi Plata              =  -0.80      209  |   -0.26 1811 |   -0.54 2153 |  -17.69 2730 |  Saint Peter's
2058  Mia Davis                 =  -0.80      300  |   +0.36 1261 |   -1.16 2680 |   -8.15 2199 |  Old Dominion
2059  Jenna Hopp                =  -0.80      197  |   -0.29 1850 |   -0.51 2130 |   -0.67 1567 |  South Dakota
2060  Madison Austin            =  -0.81      146  |   +0.18 1388 |   -0.99 2567 |   +2.46 1286 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Jorynn Ross               =  -0.81      141  |   -0.42 1977 |   -0.38 2001 |   +2.66 1271 |  Houston
2062  Sa'lah Hemingway          =  -0.81      281  |   +0.03 1531 |   -0.84 2436 |   -5.30 1986 |  Howard
2063  Kenaya Klintman           =  -0.81      353  |   -0.51 2044 |   -0.30 1925 |  -12.82 2502 |  Georgia St.
2064  Camille Nesmith           =  -0.81      162  |   -1.11 2526 |   +0.29 1304 |   +4.73 1105 |  SMU
2065  Shakirah Edwards          =  -0.82      302  |   -1.10 2518 |   +0.28 1319 |   -8.06 2195 |  Troy
2066  Drew Alexander            =  -0.82      113  |   -0.15 1705 |   -0.67 2267 |  -12.74 2497 |  N.C. A&T
2067  Zeynep Ozel               =  -0.83      350  |   -0.25 1797 |   -0.58 2189 |   -3.88 1847 |  Dartmouth
2068  Parris Parham             =  -0.83      365  |   -0.84 2321 |   +0.00 1618 |   -0.15 1513 |  West Ga.
2069  Tyja Beans                =  -0.83      149  |   +0.12 1447 |   -0.95 2530 |   -9.21 2259 |  Col. of Charleston
2070  Eunicia Salgado           =  -0.83      358  |   -0.12 1676 |   -0.71 2298 |   +1.15 1397 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Dylan Philip              =  -0.84      149  |   -0.89 2358 |   +0.06 1569 |   -7.55 2147 |  Montana St.
2072  Kennedi Alexander         =  -0.84      293  |   +0.07 1491 |   -0.91 2506 |   -5.02 1959 |  Lamar University
2073  Sophia Pearl              =  -0.84      365  |   +0.16 1401 |   -1.01 2580 |   +5.58 1027 |  Furman
2074  Valencia Fontenelle-Posso =  -0.84      252  |   -0.60 2120 |   -0.24 1882 |  -13.56 2531 |  McNeese
2075  Janna Vogelaar            =  -0.84      310  |   -0.28 1829 |   -0.57 2179 |   -6.04 2044 |  Col. of Charleston
2076  Lori Zlatoper             =  -0.85      102  |   -1.18 2581 |   +0.34 1266 |  -16.77 2691 |  A&M-Corpus Christi
2077  Autumn McCall             =  -0.85      224  |   -0.85 2328 |   -0.00 1628 |   -5.16 1970 |  St. Thomas (MN)
2078  ReRe Jennings             =  -0.85      104  |   -0.07 1620 |   -0.79 2380 |   -7.43 2139 |  Ohio
2079  Finley van Bree           =  -0.86      168  |   -0.83 2318 |   -0.03 1651 |   +0.45 1464 |  Western Caro.
2080  Carla Ramirez             =  -0.86      374  |   -1.31 2652 |   +0.45 1165 |  -10.02 2306 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Kourtney Grossman         =  -0.86      283  |   -0.80 2290 |   -0.06 1694 |   +4.62 1109 |  Eastern Wash.
2082  Christina Liggio          =  -0.86      168  |   -1.13 2546 |   +0.26 1339 |   -8.28 2205 |  Navy
2083  Somah Kamara              =  -0.87      385  |   -0.48 2016 |   -0.39 2008 |  -13.39 2527 |  Tennessee St.
2084  Ari Turla                 =  -0.87      104  |   +0.09 1475 |   -0.96 2543 |  -11.12 2400 |  FGCU
2085  Faith Carson              =  -0.87      100  |   -0.83 2320 |   -0.04 1666 |   -6.53 2078 |  UT Arlington
2086  Abigail Holtman           =  -0.88      320  |   -0.83 2311 |   -0.05 1678 |   -0.81 1581 |  Mercer
2087  Skyler Walker             =  -0.88      191  |   -1.13 2550 |   +0.25 1359 |  -20.12 2842 |  Stonehill
2088  Aidan Langley             =  -0.88      244  |   -0.80 2286 |   -0.08 1723 |   -7.37 2133 |  Loyola Maryland
2089  Anaya Karriem             =  -0.88      184  |   -0.76 2261 |   -0.12 1755 |   -9.55 2279 |  N.C. A&T
2090  Monajah Ford              =  -0.89      433  |   -1.75 2901 |   +0.87  825 |   -6.91 2101 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Carol Silva               =  -0.89      298  |   -0.35 1909 |   -0.53 2150 |   -2.32 1711 |  Bowling Green
2092  Sa'Mahn Johnson           =  -0.89      295  |   -0.10 1650 |   -0.79 2385 |   -8.74 2232 |  NIU
2093  Kyra Perkins              =  -0.89      268  |   +0.34 1279 |   -1.23 2724 |   -1.52 1641 |  Ga. Southern
2094  Alex Brown                =  -0.89      160  |   -1.10 2523 |   +0.21 1397 |   -2.11 1694 |  Stony Brook
2095  Johlana Tatum             =  -0.89      166  |   -1.32 2666 |   +0.43 1184 |  -20.16 2845 |  Grambling
2096  Gabby Scott               =  -0.89      125  |   +0.40 1229 |   -1.29 2761 |   -4.45 1907 |  UMBC
2097  Nikola Zdenkova           =  -0.89      129  |   -0.16 1719 |   -0.73 2318 |  -16.97 2703 |  Saint Peter's
2098  Trinity Vance             =  -0.89      271  |   +0.26 1330 |   -1.16 2678 |   -6.19 2056 |  Old Dominion
2099  Cristina Osazuwa          =  -0.89      174  |   -0.66 2171 |   -0.24 1874 |   +4.96 1089 |  Kansas St.
2100  Jamiria Jones             =  -0.89      314  |   -1.08 2511 |   +0.19 1424 |   -1.93 1676 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Rania Curry               =  -0.90      161  |   -0.53 2064 |   -0.37 1994 |   -9.78 2289 |  N.C. A&T
2102  Mame Kane                 =  -0.90      162  |   -1.10 2524 |   +0.20 1406 |  -28.24 3080 |  Texas Southern
2103  Carolina Williams         =  -0.90      268  |   -1.19 2591 |   +0.29 1307 |   +2.88 1246 |  New Hampshire
2104  Amani Williams            =  -0.90      118  |   -1.03 2470 |   +0.13 1492 |  -14.14 2562 |  ULM
2105  April Edwards             =  -0.90      222  |   -0.57 2101 |   -0.33 1949 |   -4.43 1903 |  Howard
2106  Mya Hamilton              =  -0.90      193  |   -0.30 1855 |   -0.61 2213 |   -7.58 2151 |  Winthrop
2107  Mariyah Brown             =  -0.90      120  |   -0.07 1622 |   -0.83 2429 |  -17.04 2707 |  Jacksonville
2108  Nuria Ausaverri           =  -0.91      114  |   -0.32 1878 |   -0.59 2194 |   -0.27 1527 |  Boston College
2109  Daria Shishkina           =  -0.91      379  |   -0.75 2248 |   -0.16 1792 |   -4.18 1875 |  UAlbany
2110  Emilie Beggs              =  -0.92       99  |   +0.43 1201 |   -1.35 2785 |   +0.41 1469 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Gianna Nichols            =  -0.92      360  |   +0.10 1461 |   -1.02 2596 |  -14.69 2598 |  Le Moyne
2112  Leah West                 =  -0.92      102  |   +0.58 1099 |   -1.49 2856 |  -16.89 2698 |  Belmont
2113  Ava Markowski             =  -0.92      283  |   -0.05 1606 |   -0.87 2465 |  -11.80 2445 |  Omaha
2114  Esther Kursite            =  -0.92      217  |   -0.90 2362 |   -0.02 1649 |  -14.50 2580 |  South Alabama
2115  Zoe Richardson            =  -0.92      148  |   -1.66 2836 |   +0.74  940 |   -3.64 1826 |  USC Upstate
2116  Emma Bryant               =  -0.92      118  |   -2.07 3021 |   +1.15  618 |   -4.58 1923 |  Idaho St.
2117  Grace O'Sullivan          =  -0.92      318  |   +0.37 1246 |   -1.30 2762 |   +1.63 1352 |  Princeton
2118  Lilah Turnbull            =  -0.93      226  |   -1.90 2954 |   +0.97  737 |  -21.41 2883 |  Central Mich.
2119  Trinity Jones             =  -0.93      147  |   -0.04 1596 |   -0.89 2487 |   -2.89 1766 |  Cornell
2120  Samari Bankhead           =  -0.93      279  |   +1.66  465 |   -2.60 3148 |   -2.47 1722 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Mackenzie Blackford       =  -0.94      316  |   -0.55 2084 |   -0.39 2004 |   -3.78 1838 |  Robert Morris
2122  Mya Moore                 =  -0.95      165  |   -0.95 2404 |   +0.00 1621 |   -3.62 1824 |  Xavier
2123  Jaidyn Elam               =  -0.95      122  |   -0.95 2407 |   +0.00 1622 |   -4.56 1919 |  Arkansas St.
2124  Olivia DiFranco           =  -0.95      100  |   -2.33 3085 |   +1.38  479 |   -5.80 2025 |  St. Bonaventure
2125  Celaine Ricco             =  -0.95      127  |   -1.01 2449 |   +0.06 1564 |   +8.57  808 |  Syracuse
2126  Alexis Riggs              =  -0.95      140  |   -0.70 2204 |   -0.25 1888 |   -4.46 1910 |  VCU
2127  KP Parr                   =  -0.95       99  |   -0.40 1954 |   -0.56 2170 |  -31.32 3118 |  Northwestern St.
2128  Natalia Hall-Rosa         =  -0.96      111  |   +0.26 1335 |   -1.22 2718 |   -2.89 1765 |  Boston College
2129  Nora Arozena              =  -0.96      129  |   -0.96 2411 |   -0.01 1631 |   -3.90 1848 |  Boston College
2130  Lilly Thomas              =  -0.96      299  |   +1.35  621 |   -2.31 3108 |   -8.83 2236 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Camryn O'Neil             =  -0.96      225  |   -0.68 2189 |   -0.28 1917 |  -15.24 2622 |  Jackson St.
2132  Sira Diarra               =  -0.96      104  |   -1.01 2446 |   +0.04 1585 |   -6.02 2040 |  Robert Morris
2133  Jayleen Jones             =  -0.97      304  |   +0.09 1477 |   -1.06 2617 |  -19.27 2807 |  Coppin St.
2134  Fantasia James            =  -0.97      217  |   -1.23 2618 |   +0.27 1333 |   -3.02 1774 |  FIU
2135  Petra Bozan               =  -0.97      351  |   +0.04 1516 |   -1.01 2587 |  -14.52 2581 |  Penn St.
2136  Taylor Smith              =  -0.97      324  |   -0.14 1700 |   -0.82 2418 |   -2.00 1685 |  Gonzaga
2137  Angelina Pelayo           =  -0.97      170  |   -0.65 2158 |   -0.32 1944 |  -11.24 2409 |  Wofford
2138  Danielle Bennett          =  -0.98      158  |   -0.54 2074 |   -0.44 2062 |   -4.17 1874 |  Nicholls
2139  Maria Serrano             =  -0.98      225  |   -1.38 2698 |   +0.40 1209 |  -22.38 2920 |  Evansville
2140  Taylor Ross               =  -0.99      207  |   +0.29 1313 |   -1.27 2750 |   -7.51 2145 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Victoria Rivera           =  -0.99      212  |   -1.40 2716 |   +0.42 1195 |  -10.95 2381 |  Pacific
2142  Maleyni Tolliver          =  -0.99      214  |   -0.53 2067 |   -0.46 2081 |  -11.69 2436 |  San Jose St.
2143  Peyton Bradley            =  -0.99      303  |   +0.50 1157 |   -1.49 2851 |   -0.78 1576 |  UAB
2144  Christa Ramos             =  -0.99      101  |   -0.74 2241 |   -0.24 1881 |  -17.76 2735 |  Central Conn. St.
2145  Ella Corry                =  -0.99      319  |   +0.13 1438 |   -1.12 2653 |   -9.05 2248 |  Buffalo
2146  Jovana Spasovski          =  -0.99      179  |   -0.93 2392 |   -0.06 1691 |   -9.24 2261 |  Tarleton St.
2147  Karissa Antoine           =  -0.99      273  |   -0.48 2019 |   -0.51 2129 |   +0.44 1467 |  Siena
2148  Carly Sweazie             =  -0.99      119  |   -0.54 2078 |   -0.45 2074 |   -2.85 1761 |  NJIT
2149  Kennedy Lee               =  -0.99      214  |   -1.27 2637 |   +0.28 1322 |   -0.52 1549 |  San Diego St.
2150  Brooklyn Vaughn           =  -1.00      365  |   +0.12 1445 |   -1.11 2652 |   -8.34 2210 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Khloe Lemon               =  -1.00      280  |   -0.62 2139 |   -0.38 1998 |   +2.67 1270 |  High Point
2152  Genevive Wedemeyer        =  -1.00      261  |   -0.62 2142 |   -0.37 1996 |   +2.82 1256 |  Bryant
2153  Justine Henry             =  -1.00      409  |   -0.09 1640 |   -0.91 2508 |   -6.47 2072 |  Marist
2154  Jalyn Brown               =  -1.00      253  |   +0.72  985 |   -1.73 2935 |   -2.60 1734 |  UT Arlington
2155  Talasia Thomas            =  -1.01      186  |   -0.89 2355 |   -0.12 1754 |  -10.45 2344 |  Kansas City
2156  Madison Bob               =  -1.01      255  |   -0.06 1609 |   -0.95 2533 |   +0.35 1471 |  George Mason
2157  Madyson Elliott           =  -1.01      191  |   -0.18 1740 |   -0.83 2424 |  -11.53 2426 |  Kennesaw St.
2158  LAKIARA ALEXANDER         =  -1.01      327  |   -0.04 1597 |   -0.97 2553 |  -13.68 2537 |  Tennessee St.
2159  Reese Downey              =  -1.01      419  |   -2.06 3016 |   +1.05  684 |   -9.17 2258 |  FDU
2160  Ali'a Matavao             =  -1.02      128  |   -1.84 2933 |   +0.82  863 |   -3.67 1828 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Taryn Bond                =  -1.02      172  |   -1.17 2570 |   +0.15 1468 |  -11.15 2402 |  Hawaii
2162  Gentry Baldwin            =  -1.02      417  |   -0.01 1559 |   -1.01 2588 |  -12.67 2492 |  Oral Roberts
2163  Dylan Swindle             =  -1.02      325  |   +0.30 1303 |   -1.32 2771 |   -4.42 1902 |  Cal St. Fullerton
2164  T'yana Todd               =  -1.02      298  |   +0.28 1321 |   -1.30 2763 |   +0.72 1439 |  Grand Canyon
2165  Maria Anais Rodriguez     =  -1.02      274  |   -1.23 2615 |   +0.21 1402 |   -2.88 1764 |  Xavier
2166  Dagny Slomack             =  -1.02      192  |   -0.32 1874 |   -0.70 2293 |   +2.64 1273 |  UMBC
2167  Peyton Hoblock            =  -1.02      187  |   -1.03 2465 |   +0.00 1616 |   -5.33 1988 |  Dartmouth
2168  Ta'Niyah Davis            =  -1.02      152  |   +0.10 1465 |   -1.12 2660 |   -7.17 2121 |  Arkansas St.
2169  Cam Ward                  =  -1.03      279  |   +0.53 1128 |   -1.56 2877 |   -7.58 2150 |  Jacksonville St.
2170  Makenzie Luehring         =  -1.03      336  |   -0.17 1722 |   -0.86 2461 |  -12.13 2465 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Asianae Nicholson         =  -1.04      207  |   -1.10 2525 |   +0.06 1558 |  -23.55 2952 |  Alabama A&M
2172  Kennedy Herrig            =  -1.04      137  |   -0.09 1639 |   -0.96 2536 |  -12.88 2505 |  Western Ill.
2173  Mya Jones                 =  -1.05      231  |   +0.02 1544 |   -1.06 2620 |   -1.60 1649 |  West Ga.
2174  Ema Karim                 =  -1.05      269  |   -0.18 1739 |   -0.86 2464 |   -0.15 1515 |  Hofstra
2175  Ava Renninger             =  -1.05      125  |   +0.70 1004 |   -1.74 2945 |   -5.71 2016 |  Towson
2176  Kaylani Polk              =  -1.05      195  |   -0.25 1798 |   -0.80 2392 |  -15.98 2649 |  UC Riverside
2177  Hildur Gunnsteinsdóttir   =  -1.05      258  |   -0.44 1990 |   -0.60 2208 |   -6.90 2100 |  Boston U.
2178  Tatiana Collazo           =  -1.05      186  |   -1.68 2850 |   +0.63 1023 |   -4.78 1942 |  UTEP
2179  Nevaeh Wingate            =  -1.05      211  |   -2.32 3083 |   +1.27  542 |  -12.05 2459 |  NIU
2180  Jade Crook                =  -1.05      239  |   -0.32 1881 |   -0.73 2314 |   +6.66  940 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Kayla Washington          =  -1.05      142  |   +0.44 1196 |   -1.49 2857 |  -12.33 2471 |  Longwood
2182  Eve Blagrove              =  -1.05      237  |   -0.30 1860 |   -0.75 2350 |  -10.87 2370 |  San Jose St.
2183  Tegan Young               =  -1.06      180  |   -0.86 2337 |   -0.20 1834 |   -7.78 2171 |  UC Davis
2184  Aaryn Battle              =  -1.06      279  |   -1.72 2877 |   +0.66  997 |   -6.42 2070 |  Hampton
2185  Jazlyn Powell             =  -1.06      147  |   -0.69 2197 |   -0.37 1989 |  -12.11 2462 |  Lindenwood
2186  Makayla Roberson          =  -1.06      310  |   +0.04 1517 |   -1.10 2645 |   -9.29 2266 |  Samford
2187  Zoey Rixter               =  -1.06      231  |   -1.32 2663 |   +0.26 1348 |   -6.08 2048 |  Hampton
2188  Tess Wiczek               =  -1.06      277  |   +0.68 1021 |   -1.74 2942 |  -11.45 2421 |  Lipscomb
2189  Joi Williams              =  -1.06      381  |   -0.17 1723 |   -0.89 2489 |   -6.48 2073 |  App State
2190  Helena Keane              =  -1.06      142  |   -1.07 2496 |   +0.00 1617 |   -0.20 1523 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Lisa Thompson             =  -1.07      212  |   -0.28 1839 |   -0.79 2381 |  -16.52 2676 |  Utah St.
2192  Ella Kreuzer              =  -1.07      254  |   -0.18 1742 |   -0.89 2485 |   -5.95 2032 |  Bucknell
2193  Karis Thomas              =  -1.07      296  |   -0.36 1916 |   -0.71 2296 |   -2.66 1744 |  Purdue Fort Wayne
2194  Anilys Rolon              =  -1.07      245  |   -0.83 2315 |   -0.24 1880 |   -7.07 2111 |  Col. of Charleston
2195  Aminata Sowe              =  -1.08      346  |   -0.59 2117 |   -0.48 2101 |   -4.46 1909 |  Louisiana
2196  Jasmine Mckay             =  -1.08      280  |   -0.77 2262 |   -0.31 1932 |  -12.98 2508 |  New Haven
2197  Justus Fitzgerald         =  -1.08      125  |   -1.10 2521 |   +0.02 1601 |   -9.28 2264 |  Hampton
2198  Anna McCarn               =  -1.08      193  |   -1.46 2740 |   +0.38 1225 |  -12.37 2473 |  Lindenwood
2199  Jakyra Jackson            =  -1.08      308  |   -0.02 1570 |   -1.07 2623 |  -14.12 2561 |  Ark.-Pine Bluff
2200  Erica Hall                =  -1.08      296  |   +0.56 1114 |   -1.64 2907 |   -9.97 2302 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Kiarra McElrath           =  -1.09      314  |   -1.72 2880 |   +0.63 1021 |   -5.21 1976 |  Hampton
2202  Kailey Starks             =  -1.09      297  |   -0.16 1714 |   -0.93 2522 |   -3.97 1857 |  Western Mich.
2203  Jesstynie Scott           =  -1.09      308  |   -0.86 2335 |   -0.23 1865 |   -7.35 2131 |  Longwood
2204  Erica King                =  -1.09      285  |   -0.66 2177 |   -0.43 2052 |   -6.00 2038 |  Youngstown St.
2205  Olivia Flynn              =  -1.09      253  |   +0.02 1542 |   -1.11 2651 |   -6.92 2103 |  IU Indy
2206  Kiyah Lewis               =  -1.09      150  |   -0.12 1669 |   -0.97 2554 |   -4.10 1867 |  Ga. Southern
2207  Rylee Bess                =  -1.09      351  |   -1.70 2868 |   +0.61 1037 |   +2.93 1241 |  High Point
2208  Maddie Heiss              =  -1.09      349  |   -0.15 1701 |   -0.94 2525 |  -10.17 2322 |  Wofford
2209  Vanessa Sepulveda         =  -1.09      186  |   -0.94 2397 |   -0.15 1781 |  -12.91 2507 |  Old Dominion
2210  Sanyiah Littlejohn        =  -1.09      141  |   -0.25 1794 |   -0.85 2444 |  -11.31 2414 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Lexi Carnegie             =  -1.10      195  |   -0.20 1755 |   -0.90 2491 |   +2.02 1321 |  Monmouth
2212  Nika Lokica               =  -1.10      399  |   +0.60 1074 |   -1.70 2928 |   -2.30 1709 |  Purdue Fort Wayne
2213  Alena Fusetti             =  -1.10      240  |   -0.55 2082 |   -0.55 2168 |   -8.31 2207 |  Mercyhurst
2214  Molly Mescall             =  -1.10      181  |   -2.01 3000 |   +0.91  794 |   -7.69 2163 |  Canisius
2215  Ophir Weintraub           =  -1.10      198  |   -1.90 2956 |   +0.80  885 |  -15.82 2642 |  FDU
2216  Brooklyn Fely             =  -1.10      335  |   -0.11 1657 |   -1.00 2572 |   -5.72 2018 |  Southern Utah
2217  Niylia Wilkins            =  -1.10      216  |   -0.31 1872 |   -0.79 2383 |  -18.75 2785 |  Norfolk St.
2218  Aniya Palmer              =  -1.11      165  |   -1.78 2911 |   +0.67  989 |  -16.42 2672 |  Alabama A&M
2219  Kendall Lacoste           =  -1.11      156  |   -0.83 2319 |   -0.27 1907 |  -12.69 2493 |  West Florida
2220  Addison Godby             =  -1.11      260  |   -1.96 2982 |   +0.84  847 |  -15.63 2640 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Ashari Cassell            =  -1.12      224  |   -0.66 2173 |   -0.46 2085 |   -6.81 2096 |  Cal St. Fullerton
2222  Shanaii Gamble            =  -1.12      320  |   -0.84 2322 |   -0.28 1913 |  -20.47 2854 |  Coppin St.
2223  Savanna Jones             =  -1.12      193  |   -0.65 2159 |   -0.47 2095 |   +0.90 1421 |  Seton Hall
2224  Gloria Tony               =  -1.13      251  |   -0.78 2270 |   -0.35 1965 |   -5.85 2028 |  UNC Greensboro
2225  Arionna Patterson         =  -1.13      212  |   -0.18 1741 |   -0.95 2527 |   -9.15 2257 |  Louisiana
2226  Shyla Montgomery          =  -1.13      433  |   -1.14 2556 |   +0.01 1612 |   -4.16 1873 |  UAlbany
2227  Mya Skoff                 =  -1.13      402  |   +0.12 1444 |   -1.25 2741 |   -9.57 2281 |  Omaha
2228  Jordan Meulemans          =  -1.13      350  |   -0.11 1665 |   -1.02 2593 |   -4.22 1881 |  Marquette
2229  Jana Falsdottir           =  -1.14      310  |   -0.72 2226 |   -0.41 2036 |   -5.19 1974 |  Cal St. Fullerton
2230  Faith Acker               =  -1.14      174  |   -0.24 1789 |   -0.90 2492 |   -8.58 2222 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Jayda Queeley             =  -1.14      109  |   -0.71 2212 |   -0.43 2056 |   -2.46 1720 |  San Francisco
2232  Taliah Martin             =  -1.14      132  |   -0.39 1947 |   -0.75 2347 |  -13.20 2518 |  Troy
2233  Lucy Aherne               =  -1.14      162  |   -0.48 2026 |   -0.66 2255 |  -15.20 2619 |  Saint Mary's (CA)
2234  Kendall Scott             =  -1.14      148  |   -0.28 1833 |   -0.86 2460 |  -15.49 2634 |  Delaware
2235  Rebecca Moors             =  -1.14      274  |   -0.21 1766 |   -0.93 2521 |   -8.62 2225 |  Hawaii
2236  Nadia Bernard             =  -1.15      174  |   -0.79 2281 |   -0.36 1973 |   -8.50 2217 |  CSUN
2237  Sydney-James Desroches    =  -1.15      282  |   -1.25 2625 |   +0.10 1529 |   -0.55 1556 |  ETSU
2238  Makiah Asidanya           =  -1.15      133  |   -1.14 2558 |   -0.01 1636 |   -4.06 1862 |  UC Irvine
2239  Deena Holmes              =  -1.15      110  |   -0.42 1975 |   -0.73 2322 |  -24.85 2999 |  Southeastern La.
2240  Kira-May Filemu           =  -1.15      251  |   -0.64 2153 |   -0.51 2131 |   -7.21 2123 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Savannah McGowan          =  -1.15      151  |   -0.43 1981 |   -0.72 2309 |   -9.22 2260 |  St. Thomas (MN)
2242  Hannah Griffin            =  -1.16      377  |   -0.41 1962 |   -0.75 2346 |   -6.78 2092 |  Holy Cross
2243  Kirstine Munk             =  -1.16      229  |   -1.22 2609 |   +0.07 1557 |  -18.48 2759 |  Portland St.
2244  Kaylen Reed               =  -1.16      358  |   -0.02 1575 |   -1.14 2667 |   -8.52 2220 |  Western Ill.
2245  Breah Franks              =  -1.16      130  |   -0.81 2295 |   -0.35 1969 |  -11.26 2410 |  Queens (NC)
2246  Ni'Rah Clark              =  -1.17      168  |   -0.73 2234 |   -0.43 2053 |  -11.09 2397 |  Eastern Mich.
2247  Talia Kemp                =  -1.17      289  |   -0.81 2293 |   -0.36 1974 |  -16.21 2666 |  Little Rock
2248  Audia Young               =  -1.17      114  |   +0.01 1546 |   -1.18 2696 |   -8.97 2241 |  Charlotte
2249  Faith Walker              =  -1.17      200  |   -0.18 1744 |   -0.99 2562 |   -9.01 2245 |  Ball St.
2250  Kaila Francis             =  -1.17      139  |   -1.53 2773 |   +0.36 1252 |  -11.92 2450 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Mayla Ham                 =  -1.17      102  |   -0.29 1851 |   -0.88 2483 |   -4.34 1893 |  Bethune-Cookman
2252  Lauren Gerken             =  -1.18      370  |   -0.18 1738 |   -1.00 2573 |   -1.76 1667 |  Bowling Green
2253  Chrishawn Coleman         =  -1.18      355  |   -0.49 2031 |   -0.68 2279 |   -9.95 2300 |  Kansas City
2254  Asia Patin                =  -1.18      147  |   -1.81 2926 |   +0.63 1022 |   -7.13 2117 |  Coastal Carolina
2255  Amina Traore              =  -1.18      336  |   -0.54 2073 |   -0.64 2245 |   -1.14 1611 |  Marquette
2256  Amber Scalia              =  -1.18      238  |   -0.71 2210 |   -0.48 2098 |   +2.17 1309 |  Miami (OH)
2257  Lara Langermann           =  -1.18      451  |   -0.61 2130 |   -0.58 2190 |   -4.31 1890 |  UAlbany
2258  Roge'Ne' Hillard          =  -1.19      132  |   -1.34 2676 |   +0.15 1464 |  -16.15 2663 |  ULM
2259  Nevaeh Lucious            =  -1.19      233  |   -1.23 2614 |   +0.04 1583 |   -0.74 1571 |  Missouri St.
2260  Rose Azmoudeh             =  -1.19      298  |   -0.20 1756 |   -0.98 2559 |   -7.51 2144 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Ugne Sirtautaite          =  -1.19      253  |   -0.84 2326 |   -0.34 1957 |   -2.69 1746 |  Fordham
2262  Tatum Brown               =  -1.19      223  |   +0.03 1530 |   -1.22 2723 |   -9.15 2256 |  Jacksonville
2263  Clara Koulibaly           =  -1.19      146  |   -0.68 2194 |   -0.51 2124 |   -5.77 2022 |  Wichita St.
2264  JoJo Nworie               =  -1.20      232  |   -0.80 2285 |   -0.40 2016 |  -10.29 2332 |  Pacific
2265  Emory Klatt               =  -1.20      254  |   +0.19 1386 |   -1.39 2805 |  -14.12 2560 |  Kent St.
2266  Kristian Hieskill         =  -1.20      142  |   -0.51 2046 |   -0.69 2282 |  -13.06 2513 |  Tarleton St.
2267  Karsen Marshall           =  -1.20      220  |   -1.37 2694 |   +0.17 1443 |   -3.87 1846 |  Indiana St.
2268  Chloe Parker              =  -1.20      173  |   -0.79 2283 |   -0.41 2029 |   -4.21 1880 |  Air Force
2269  Kaylyn Lelie              =  -1.20      156  |   -1.16 2564 |   -0.04 1675 |  -23.62 2957 |  Bellarmine
2270  Micah O'Dell              =  -1.21      370  |   -1.39 2707 |   +0.18 1437 |   -2.51 1727 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Enjulina Gonzalez         =  -1.21      355  |   +0.35 1273 |   -1.55 2875 |  -15.54 2636 |  Penn St.
2272  Maya Robinson             =  -1.21      112  |   -0.92 2378 |   -0.28 1916 |  -13.00 2510 |  Winthrop
2273  Ayianna Johnson           =  -1.21      161  |   -0.40 1953 |   -0.82 2409 |   +4.34 1132 |  Arkansas
2274  Alyssa Bartlett           =  -1.22      182  |   -1.46 2736 |   +0.24 1363 |   -3.83 1841 |  South Dakota
2275  Norah Moo                 =  -1.22      289  |   -0.49 2028 |   -0.73 2311 |   -6.32 2063 |  UNLV
2276  Camiah Muldrow            =  -1.22      128  |   +0.46 1176 |   -1.68 2922 |  -10.95 2379 |  App State
2277  Hannah Moss               =  -1.23      201  |   -0.19 1754 |   -1.03 2604 |   +1.01 1410 |  Western Caro.
2278  Maddie Vejsicky           =  -1.23      288  |   -0.07 1627 |   -1.15 2677 |  -12.41 2475 |  Valparaiso
2279  Elle Blatchford           =  -1.23      251  |   -0.02 1572 |   -1.21 2709 |   -8.36 2213 |  North Florida
2280  Keshia Vitalicio          =  -1.23      113  |   -0.49 2029 |   -0.74 2331 |   -7.20 2122 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Paris Santacaterina       =  -1.23      173  |   -1.78 2909 |   +0.54 1090 |   -9.09 2254 |  Central Ark.
2282  Samaria Taylor            =  -1.23      116  |   -1.06 2492 |   -0.17 1810 |  -28.98 3090 |  Morehead St.
2283  Aikaterini Sotiria Yfanto =  -1.23      108  |   -1.06 2490 |   -0.17 1816 |  -24.76 2994 |  Georgia St.
2284  Jaida Redwine             =  -1.23      319  |   -1.85 2940 |   +0.61 1035 |  -14.39 2571 |  South Alabama
2285  Keira Hudson              =  -1.24      236  |   -1.52 2770 |   +0.29 1310 |   -2.10 1692 |  USC Upstate
2286  Tracey Bershers           =  -1.24      225  |   +0.04 1518 |   -1.28 2758 |  -11.92 2451 |  Kennesaw St.
2287  Monica Williams           =  -1.25      231  |   -1.89 2952 |   +0.65 1004 |   -5.96 2034 |  Ohio
2288  Zamyra Goode              =  -1.25      130  |   -0.43 1980 |   -0.82 2416 |   -6.59 2082 |  North Ala.
2289  Kodee Williams-Sefo       =  -1.25      162  |   -1.17 2569 |   -0.08 1725 |   -2.02 1688 |  Xavier
2290  Jarahle Daniels           =  -1.25      299  |   -1.92 2964 |   +0.67  992 |   -2.60 1737 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Alena Cofield             =  -1.25      159  |   -0.18 1746 |   -1.07 2622 |   -4.61 1926 |  Rider
2292  Nykira Arrington          =  -1.25      160  |   -1.09 2512 |   -0.17 1803 |  -10.81 2361 |  Queens (NC)
2293  Sravya Janapati           =  -1.26      154  |   -0.36 1918 |   -0.89 2490 |   -7.34 2130 |  Brown
2294  Dahni Suggs               =  -1.26      137  |   -1.43 2727 |   +0.17 1449 |  -19.36 2814 |  Norfolk St.
2295  Jasmine Jordan            =  -1.26      129  |   -0.44 1988 |   -0.82 2413 |   -8.05 2193 |  Arkansas St.
2296  Zahra King                =  -1.26      344  |   -1.37 2693 |   +0.11 1506 |   +2.39 1294 |  SMU
2297  Na-kyah Williams          =  -1.26      254  |   -1.45 2735 |   +0.19 1419 |  -14.20 2565 |  Central Conn. St.
2298  Alanah Pooler             =  -1.26      249  |   -1.13 2547 |   -0.14 1773 |  -13.23 2522 |  Alabama St.
2299  Giselle Eke               =  -1.27      126  |   -0.18 1735 |   -1.09 2635 |  -15.52 2635 |  West Florida
2300  Madison Davis             =  -1.27      307  |   -0.12 1667 |   -1.15 2675 |   -7.75 2168 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Meghan Murray             =  -1.27      259  |   +0.94  823 |   -2.21 3082 |   -2.77 1750 |  Robert Morris
2302  Nevaeh Williams           =  -1.27      190  |   -1.45 2733 |   +0.18 1438 |  -20.89 2867 |  Central Mich.
2303  Isabella Ragone           =  -1.27      140  |   +0.14 1429 |   -1.41 2812 |   +6.53  951 |  Notre Dame
2304  Diana Szakolczi           =  -1.27      262  |   -0.52 2051 |   -0.75 2351 |  -19.79 2832 |  Southeastern La.
2305  Elauni Bennett            =  -1.27      326  |   -0.26 1806 |   -1.02 2592 |  -10.54 2347 |  Kansas City
2306  Tuana Coskun              =  -1.28      331  |   -1.02 2458 |   -0.26 1894 |   -2.46 1721 |  East Carolina
2307  Tabi Clark                =  -1.28      166  |   -1.64 2825 |   +0.36 1246 |   -5.22 1977 |  Utah Valley
2308  Kelian Cedano             =  -1.28      253  |   -0.38 1935 |   -0.90 2497 |   -3.18 1789 |  Hofstra
2309  Rylie Whitehair           =  -1.28      151  |   +0.03 1541 |   -1.31 2769 |  -18.27 2753 |  UTRGV
2310  Elizabeth Johnson         =  -1.28      204  |   -1.53 2772 |   +0.24 1360 |  -14.61 2591 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Molly O'Riordan           =  -1.28      317  |   -0.87 2344 |   -0.41 2032 |   +1.08 1405 |  Dayton
2312  Erica Finney              =  -1.28      224  |   +1.06  757 |   -2.35 3114 |   -1.94 1678 |  LMU (CA)
2313  Ar'Jayla Elder            =  -1.29      105  |   -0.65 2166 |   -0.63 2238 |  -18.50 2761 |  Old Dominion
2314  Reagan Sipla              =  -1.29      341  |   -0.65 2165 |   -0.64 2239 |   -7.75 2166 |  IU Indy
2315  Yonta Vaughn              =  -1.29      282  |   -0.25 1804 |   -1.04 2607 |  -29.25 3093 |  Morgan St.
2316  Anna Hamilton             =  -1.29      317  |   -0.69 2198 |   -0.61 2211 |  -20.90 2868 |  Northern Ky.
2317  Alex Covill               =  -1.30      267  |   -0.50 2037 |   -0.80 2390 |   -7.67 2162 |  Washington St.
2318  Asa Wolfram               =  -1.30      177  |   -0.76 2256 |   -0.54 2155 |   -4.08 1865 |  Idaho St.
2319  Torri James               =  -1.30      266  |   +0.12 1439 |   -1.42 2818 |   -4.66 1933 |  Western Ky.
2320  Autumn Simon              =  -1.30      133  |   -1.69 2853 |   +0.39 1220 |  -25.38 3009 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Ify Nwaobi                =  -1.30      271  |   -1.13 2545 |   -0.17 1818 |   -8.04 2192 |  Liberty
2322  Grace Nelson              =  -1.30      206  |   -0.94 2400 |   -0.36 1971 |   +2.04 1319 |  Illinois St.
2323  Presly Samz               =  -1.31      188  |   -1.33 2674 |   +0.02 1595 |  -14.46 2576 |  Lipscomb
2324  Sophie Elzina René        =  -1.31      104  |   -0.54 2081 |   -0.77 2362 |  -13.89 2550 |  Binghamton
2325  Maraja Pass               =  -1.31      190  |   -0.14 1698 |   -1.17 2692 |  -11.71 2438 |  N.C. A&T
2326  Norah Clark               =  -1.32      331  |   -0.90 2364 |   -0.41 2035 |  -15.14 2617 |  Wyoming
2327  Chania Price              =  -1.32      289  |   -0.85 2331 |   -0.46 2087 |   -0.93 1593 |  North Texas
2328  Kitali Youmans            =  -1.32      154  |   -1.05 2487 |   -0.26 1901 |  -18.20 2751 |  Chicago St.
2329  Audrey Shields            =  -1.32      153  |   -0.54 2072 |   -0.78 2379 |  -10.02 2307 |  Providence
2330  Mariah Knight             =  -1.32      212  |   -0.54 2080 |   -0.78 2373 |  -17.67 2729 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Riley Stack               =  -1.32      326  |   +1.27  660 |   -2.60 3147 |  -10.18 2323 |  Old Dominion
2332  Sydne Tolbert             =  -1.33      382  |   -0.13 1687 |   -1.19 2702 |   -1.63 1651 |  West Ga.
2333  Rylie Beers               =  -1.33      141  |   -1.28 2647 |   -0.04 1674 |  -15.28 2625 |  Belmont
2334  Kamrah Banks              =  -1.33      133  |   -1.51 2767 |   +0.19 1432 |  -21.16 2875 |  Penn St.
2335  Michaela Hodge            =  -1.33      106  |   -0.57 2098 |   -0.76 2355 |   -7.60 2153 |  Hofstra
2336  Liz Murphy                =  -1.33      131  |   -0.48 2017 |   -0.85 2449 |   -7.24 2125 |  UT Arlington
2337  Desi Taylor               =  -1.34      224  |   -0.90 2360 |   -0.44 2064 |  -19.69 2826 |  UMES
2338  Fabiana Poindujour        =  -1.34      300  |   -0.92 2371 |   -0.42 2040 |  -10.14 2319 |  LIU
2339  Amany Lopez               =  -1.34      166  |   -2.09 3029 |   +0.76  921 |  -15.22 2621 |  UNC Asheville
2340  Savannah Robinson-Holmes  =  -1.34      184  |   -1.64 2826 |   +0.30 1301 |   -6.04 2043 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Kailah Correa             =  -1.34      143  |   -1.48 2750 |   +0.13 1484 |   -1.64 1653 |  Monmouth
2342  Madison Ruff              =  -1.35      314  |   -1.40 2712 |   +0.05 1574 |   -7.83 2176 |  Winthrop
2343  Alejandra Rioja           =  -1.35      202  |   +0.42 1217 |   -1.77 2954 |  -19.65 2824 |  Niagara
2344  Tiauna King               =  -1.36      264  |   -0.51 2047 |   -0.85 2445 |   -7.90 2181 |  Troy
2345  Monica Marsh              =  -1.37      104  |   -0.50 2032 |   -0.88 2478 |  -12.66 2489 |  Arkansas St.
2346  Tasha Chudy               =  -1.37      184  |   +0.45 1183 |   -1.83 2975 |  -16.77 2693 |  Lafayette
2347  Klea Kaci                 =  -1.37      167  |   -0.96 2412 |   -0.42 2038 |   -4.61 1925 |  Wichita St.
2348  Josefine Enander          =  -1.37      258  |   -0.94 2394 |   -0.44 2061 |   -6.92 2102 |  McNeese
2349  Kennedy Moore             =  -1.38      156  |   -0.41 1968 |   -0.97 2547 |  -14.66 2595 |  Montana
2350  Saoirse Smart             =  -1.38      138  |   -0.70 2206 |   -0.68 2273 |  -19.10 2796 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Mani Piljevic             =  -1.38      293  |   -0.02 1580 |   -1.36 2790 |   -4.64 1928 |  Fla. Atlantic
2352  Madison Watts             =  -1.38      293  |   -0.60 2127 |   -0.78 2370 |  -17.74 2733 |  Northern Ariz.
2353  Mylee Guinn               =  -1.38      145  |   -1.50 2762 |   +0.12 1495 |   +7.00  912 |  Rice
2354  Zia-Daye Anderson         =  -1.38      365  |   +0.42 1216 |   -1.80 2963 |   +0.12 1496 |  Boise St.
2355  Jasmine Perry             =  -1.38      272  |   +0.24 1348 |   -1.62 2901 |  -10.88 2371 |  Loyola Chicago
2356  Kendall Eddy              =  -1.39      370  |   -0.66 2174 |   -0.73 2321 |   -6.93 2104 |  Holy Cross
2357  Angela Mirkovic           =  -1.39      103  |   -0.03 1591 |   -1.36 2792 |  -21.83 2899 |  UT Martin
2358  Violet McNece             =  -1.39      338  |   -1.13 2553 |   -0.26 1893 |  -10.06 2313 |  Lindenwood
2359  Laura Martinez            =  -1.39      272  |   +0.26 1339 |   -1.65 2910 |  -12.66 2490 |  McNeese
2360  Siena Guttadauro          =  -1.39      215  |   +0.65 1046 |   -2.04 3034 |   -6.50 2075 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Carys Roy                 =  -1.39      209  |   -0.82 2305 |   -0.57 2181 |  -16.66 2687 |  Saint Peter's
2362  Katie Duncan              =  -1.40      227  |   +0.16 1406 |   -1.56 2878 |   -9.44 2274 |  New Mexico
2363  Clarke Jackson            =  -1.40      275  |   -0.74 2235 |   -0.66 2261 |   -7.05 2108 |  Cornell
2364  Milly Sharp               =  -1.40      169  |   -0.74 2243 |   -0.65 2254 |   -0.95 1594 |  Boise St.
2365  Lexi Castator             =  -1.40      267  |   -0.44 1985 |   -0.96 2542 |   -1.28 1622 |  USC Upstate
2366  Giselle Grant             =  -1.40      168  |   -1.94 2972 |   +0.54 1095 |   -5.77 2023 |  Iona
2367  Angela Le Faou            =  -1.40      250  |   -0.66 2172 |   -0.75 2343 |  -11.82 2446 |  Loyola Chicago
2368  Megan Campbell            =  -1.40      194  |   +1.33  632 |   -2.74 3164 |  -16.94 2702 |  Wright St.
2369  Kaiya Rain Tucker         =  -1.41      391  |   -0.92 2374 |   -0.49 2106 |   +0.25 1484 |  Siena
2370  Maia Rhay                 =  -1.41      148  |   -0.80 2287 |   -0.61 2223 |  -11.37 2417 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Zyriah Price              =  -1.41      158  |   -0.57 2097 |   -0.85 2442 |  -10.82 2363 |  Hawaii
2372  Constanza Aravena         =  -1.41      203  |   -1.28 2640 |   -0.14 1770 |  -12.55 2485 |  Valparaiso
2373  Ellie Taylor              =  -1.42      190  |   -0.31 1870 |   -1.11 2650 |  -14.53 2582 |  Utah Tech
2374  Kayla Lee                 =  -1.42      133  |   -0.40 1956 |   -1.02 2598 |   -9.29 2265 |  Bethune-Cookman
2375  Noelia Mourino            =  -1.43      167  |   -1.19 2584 |   -0.24 1876 |   -1.98 1683 |  San Francisco
2376  Jordanna Schrecker        =  -1.43      269  |   -1.88 2949 |   +0.45 1160 |   -9.26 2262 |  Sacred Heart
2377  Hana Abdel Aal            =  -1.43      226  |   -0.60 2121 |   -0.83 2422 |  -22.61 2930 |  Bellarmine
2378  Cici Hernandez            =  -1.43      336  |   -0.09 1645 |   -1.34 2779 |   -7.69 2164 |  Mercyhurst
2379  Alanna Tatum              =  -1.43      147  |   -1.27 2638 |   -0.16 1798 |   -6.04 2045 |  ETSU
2380  Aysia Hinton              =  -1.43      361  |   -0.47 2013 |   -0.96 2544 |  -18.49 2760 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Keke Butler               =  -1.44      237  |   -1.07 2495 |   -0.37 1995 |   -7.10 2113 |  Fla. Atlantic
2382  Kimora Smith              =  -1.44      129  |   -1.12 2540 |   -0.32 1940 |  -15.90 2646 |  South Carolina St.
2383  Jessica Borders           =  -1.45      102  |   -0.65 2163 |   -0.80 2389 |  -21.21 2876 |  UTRGV
2384  Shelcie LeBlanc           =  -1.45      208  |   -0.77 2263 |   -0.68 2276 |   -4.50 1915 |  Nicholls
2385  Meg Lucas                 =  -1.45      371  |   -0.56 2089 |   -0.90 2494 |  -10.05 2312 |  Buffalo
2386  Lana Korićanac            =  -1.46      165  |   -1.11 2533 |   -0.35 1964 |  -16.58 2682 |  Eastern Ill.
2387  Kali Fortson              =  -1.46      115  |   -2.75 3156 |   +1.30  524 |  -12.55 2484 |  Bradley
2388  Lauren Wright             =  -1.46      196  |   -1.06 2488 |   -0.40 2024 |  -10.98 2388 |  American
2389  Paula Pique               =  -1.46      431  |   -0.87 2341 |   -0.59 2200 |   -2.39 1713 |  Cleveland St.
2390  Mya Alston                =  -1.46      212  |   -0.45 1993 |   -1.01 2586 |   -9.27 2263 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Takeira Ramey             =  -1.46      187  |   -1.62 2809 |   +0.16 1459 |  -11.95 2454 |  Loyola Maryland
2392  Tali Fa'i                 =  -1.47      132  |   -1.37 2690 |   -0.10 1735 |   -2.78 1752 |  Sacramento St.
2393  Lexi Primus               =  -1.47      305  |   -0.39 1949 |   -1.08 2631 |  -13.35 2525 |  Lipscomb
2394  Brenna Rucker             =  -1.47      370  |   -1.56 2783 |   +0.09 1539 |  -10.35 2339 |  Lindenwood
2395  Elise Hill                =  -1.48      208  |   -1.96 2980 |   +0.48 1139 |   -1.95 1680 |  SMU
2396  Ally Pape                 =  -1.48      166  |   -1.43 2725 |   -0.05 1683 |  -10.83 2366 |  Cornell
2397  Voldie Basana             =  -1.48      156  |   -1.46 2739 |   -0.02 1643 |  -12.22 2468 |  Providence
2398  Isa Grant                 =  -1.48      143  |   +0.41 1223 |   -1.89 2995 |  -14.81 2603 |  Navy
2399  Isis Johnson-Musah        =  -1.48      220  |   -1.14 2557 |   -0.34 1962 |   -5.53 2003 |  Charlotte
2400  Anna Bassett              =  -1.48      225  |   -1.31 2659 |   -0.17 1812 |   -6.30 2062 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Anna Becker               =  -1.49      376  |   -0.95 2406 |   -0.54 2152 |   -4.99 1955 |  Drake
2402  Lexi Blue                 =  -1.49      304  |   -0.61 2136 |   -0.87 2473 |   +1.05 1407 |  Northwestern
2403  Mildred Dibua             =  -1.49      310  |   -1.17 2571 |   -0.32 1939 |   -2.50 1726 |  East Carolina
2404  Claudia Crespo Sanchez    =  -1.49      161  |   -1.10 2522 |   -0.39 2007 |  -25.43 3011 |  Merrimack
2405  Kaylin Jackson            =  -1.49      205  |   -1.82 2928 |   +0.33 1277 |   -0.98 1598 |  SMU
2406  Sarah Baker               =  -1.49      223  |   -1.15 2562 |   -0.34 1959 |   -7.59 2152 |  Youngstown St.
2407  Gia Powell                =  -1.50      312  |   -1.24 2622 |   -0.26 1897 |   -5.37 1993 |  Brown
2408  Shiloh Kalenga            =  -1.50      287  |   +0.16 1405 |   -1.66 2915 |  -11.99 2456 |  Kansas City
2409  Aubrey Cook               =  -1.50      113  |   -1.70 2863 |   +0.20 1414 |  -19.35 2812 |  Utah Tech
2410  Tianna Knighton           =  -1.50      134  |   -0.03 1589 |   -1.47 2844 |  -24.78 2996 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Cherish Haywood           =  -1.50      272  |   -1.39 2708 |   -0.11 1744 |  -10.09 2316 |  Radford
2412  Katie Criswell            =  -1.50      218  |   -0.76 2252 |   -0.75 2341 |  -12.98 2509 |  Belmont
2413  Averie Harding            =  -1.50      173  |   -0.17 1721 |   -1.34 2780 |   -2.85 1760 |  New Hampshire
2414  Macy Wike                 =  -1.50      131  |   +0.30 1305 |   -1.80 2964 |   -4.94 1952 |  USC Upstate
2415  Courtney Smith            =  -1.50      210  |   -0.41 1964 |   -1.10 2640 |  -18.74 2782 |  Morehead St.
2416  Frances Anyakudo          =  -1.50      118  |   -0.93 2380 |   -0.58 2191 |  -36.54 3162 |  Alcorn
2417  Olivia Young              =  -1.50      407  |   -1.37 2691 |   -0.14 1769 |   -4.06 1861 |  Brown
2418  Karson Martin             =  -1.51      417  |   -0.34 1894 |   -1.17 2687 |   -4.30 1888 |  Tennessee Tech
2419  Payton Montgomery         =  -1.51      108  |   -0.65 2161 |   -0.86 2458 |  -10.88 2372 |  Pacific
2420  Emma Kirby                =  -1.51      301  |   -2.04 3011 |   +0.53 1106 |   -6.89 2099 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Shaine Parker             =  -1.51      216  |   -1.95 2975 |   +0.43 1176 |  -20.47 2855 |  Southeastern La.
2422  Mia Nicastro              =  -1.52      331  |   -0.33 1890 |   -1.18 2698 |   -9.00 2244 |  Western Ill.
2423  Madison Ayers             =  -1.52      279  |   -0.50 2034 |   -1.02 2595 |  -16.60 2684 |  Southeast Mo. St.
2424  Eszter Turi               =  -1.52      134  |   -0.65 2164 |   -0.87 2468 |  -26.48 3045 |  Saint Peter's
2425  Kendall Mosley            =  -1.52      116  |   -1.39 2704 |   -0.13 1767 |   -7.63 2157 |  North Texas
2426  Molly Driscoll            =  -1.52      293  |   -0.74 2242 |   -0.78 2368 |  -11.12 2399 |  American
2427  Tia Bryant                =  -1.52      137  |   -0.92 2375 |   -0.60 2205 |  -24.02 2973 |  Gardner-Webb
2428  Lucy Hood                 =  -1.53      152  |   -0.41 1965 |   -1.12 2655 |   -3.11 1780 |  ETSU
2429  Kamryn Grant              =  -1.53      258  |   -1.07 2501 |   -0.46 2083 |  -16.93 2701 |  Florida A&M
2430  Emma Heaney               =  -1.54      135  |   -1.54 2776 |   -0.00 1624 |  -12.48 2480 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jessica Woods             =  -1.54      410  |   -0.58 2106 |   -0.96 2541 |  -15.84 2644 |  Campbell
2432  Comari Mitchell           =  -1.54      175  |   -2.13 3040 |   +0.59 1056 |   -2.66 1743 |  Hofstra
2433  Allison Schwertner        =  -1.54      274  |   -0.82 2303 |   -0.73 2312 |   -7.99 2184 |  Boston U.
2434  Maci Rhoades              =  -1.55      172  |   -0.93 2384 |   -0.62 2227 |  -15.32 2628 |  Valparaiso
2435  Makayla Minshall          =  -1.55      241  |   -0.71 2215 |   -0.84 2434 |  -12.47 2479 |  Queens (NC)
2436  Riley Milausnic           =  -1.55      116  |   -1.65 2834 |   +0.10 1517 |  -18.39 2756 |  UNC Asheville
2437  Tea Cleante               =  -1.55      192  |   -1.93 2969 |   +0.38 1224 |   +5.04 1080 |  Kansas St.
2438  Monet Witherspoon         =  -1.55      100  |   -1.11 2532 |   -0.44 2068 |  -11.26 2411 |  Brown
2439  Mathis Dritz              =  -1.55      104  |   -0.90 2366 |   -0.65 2249 |   -9.99 2303 |  Columbia
2440  Zhen Verburgt             =  -1.56      282  |   -1.10 2520 |   -0.46 2084 |  -10.02 2308 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Hailey Jackson            =  -1.56      364  |   -0.02 1573 |   -1.54 2871 |   -0.81 1583 |  UAB
2442  Sophi Hutchison           =  -1.56      142  |   -1.67 2842 |   +0.11 1509 |  -10.28 2331 |  La Salle
2443  Abby Duchscherer          =  -1.56      120  |   -0.46 2000 |   -1.11 2648 |  -19.11 2798 |  North Dakota
2444  Sophie Buzzard            =  -1.56      298  |   -0.38 1933 |   -1.19 2699 |   -1.19 1614 |  Seattle U
2445  Maddie Moody              =  -1.57      248  |   -0.00 1558 |   -1.57 2880 |   -2.60 1735 |  Marshall
2446  Rachel Griffin            =  -1.57      177  |   -1.95 2976 |   +0.38 1231 |  -17.04 2709 |  Alabama St.
2447  Skyla Mastronardi         =  -1.58      154  |   -0.81 2294 |   -0.77 2363 |   -3.74 1831 |  William & Mary
2448  Mya Cotto                 =  -1.58      312  |   -1.55 2779 |   -0.03 1654 |  -16.57 2679 |  Little Rock
2449  Mydrea Moore              =  -1.58      287  |   -1.39 2711 |   -0.18 1825 |  -14.58 2589 |  CSU Bakersfield
2450  Ava Black                 =  -1.58      338  |   -0.93 2391 |   -0.65 2247 |  -15.28 2626 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Viktoria Ranisavljevic    =  -1.58      275  |   -1.05 2483 |   -0.53 2149 |   -3.02 1775 |  UAB
2452  Lena Walz                 =  -1.58      321  |   -1.44 2729 |   -0.14 1776 |   -8.52 2219 |  Mercyhurst
2453  Kasey Bretones            =  -1.58      327  |   -0.22 1770 |   -1.37 2795 |   -7.43 2140 |  Marist
2454  Stephanie Utomi           =  -1.59      327  |   -1.48 2749 |   -0.11 1741 |   -7.06 2110 |  Detroit Mercy
2455  Elle Snyder               =  -1.59      303  |   -1.92 2965 |   +0.33 1273 |   -9.07 2252 |  Quinnipiac
2456  Alahnna Simpson           =  -1.59      259  |   -0.87 2345 |   -0.72 2301 |  -18.57 2766 |  Eastern Ill.
2457  Grace Lesko               =  -1.59      110  |   -1.67 2840 |   +0.07 1550 |  -11.85 2447 |  Coastal Carolina
2458  Halle Dolliver            =  -1.59      361  |   -0.42 1971 |   -1.18 2694 |  -12.12 2463 |  Omaha
2459  Amber Furch               =  -1.60      186  |   -0.73 2232 |   -0.87 2467 |  -18.63 2770 |  Long Beach St.
2460  Raimi McCrary             =  -1.60      119  |   -0.36 1914 |   -1.24 2738 |   -0.02 1508 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Evelini Smith             =  -1.60      176  |   +0.56 1112 |   -2.16 3065 |   -4.10 1868 |  Oregon St.
2462  Emily VanTimmeren         =  -1.60      219  |   -1.21 2606 |   -0.39 2010 |   -7.13 2116 |  Western Mich.
2463  Kimora Berry              =  -1.61      173  |   -0.93 2381 |   -0.69 2281 |  -17.77 2736 |  Niagara
2464  Addison Klosterbuer       =  -1.61      174  |   -0.99 2430 |   -0.63 2230 |  -14.89 2608 |  North Dakota
2465  Marckalia Celestine       =  -1.62      181  |   -1.67 2843 |   +0.05 1571 |   -3.75 1833 |  North Ala.
2466  Audrey Chen               =  -1.62      211  |   -0.54 2079 |   -1.08 2627 |  -10.54 2348 |  Cornell
2467  Madison Carlton           =  -1.62      227  |   -0.23 1774 |   -1.39 2806 |   -0.18 1520 |  Houston
2468  Haya Abdel Aal            =  -1.62      122  |   -1.44 2728 |   -0.18 1824 |  -28.63 3088 |  Bellarmine
2469  Hailee Brennen            =  -1.62      100  |   -0.70 2202 |   -0.93 2520 |  -12.64 2488 |  IU Indy
2470  Amiyah Ferguson           =  -1.62      253  |   -1.76 2902 |   +0.13 1488 |   -3.18 1790 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jasmine Matthews          =  -1.63      250  |   +0.18 1391 |   -1.81 2969 |   -5.60 2008 |  Nicholls
2472  Keileen Thompson-Edwards  =  -1.63      132  |   -1.97 2984 |   +0.34 1262 |  -31.26 3117 |  N.C. Central
2473  Avril Smith               =  -1.63      305  |   -0.01 1563 |   -1.62 2903 |  -12.37 2472 |  Omaha
2474  Emily Monson              =  -1.63      309  |   -0.26 1807 |   -1.38 2802 |   -8.03 2188 |  Jacksonville St.
2475  Brenae Jones-Grant        =  -1.64      261  |   -1.58 2793 |   -0.05 1687 |   -9.90 2295 |  Queens (NC)
2476  Jayla Williams            =  -1.65      162  |   -1.87 2947 |   +0.22 1383 |   -9.33 2269 |  Creighton
2477  Elana Weisman             =  -1.65      331  |   -1.09 2513 |   -0.56 2174 |   -6.06 2047 |  Bucknell
2478  Kamryn McLaurin           =  -1.65      241  |   -1.70 2864 |   +0.05 1575 |  -18.90 2788 |  UTRGV
2479  Jolie Bonderer            =  -1.65      210  |   -1.82 2927 |   +0.17 1450 |  -20.25 2846 |  Southeast Mo. St.
2480  Devyn Quigley             =  -1.65      389  |   +0.58 1096 |   -2.23 3088 |  -16.87 2695 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Evelyn Freeman            =  -1.65      175  |   -0.37 1925 |   -1.28 2755 |  -10.77 2358 |  Tennessee Tech
2482  Teriyah McFadden          =  -1.65      314  |   -1.96 2981 |   +0.30 1296 |  -14.62 2593 |  LIU
2483  London Harvey             =  -1.65      212  |   -1.47 2745 |   -0.18 1823 |  -10.07 2314 |  Longwood
2484  Carla Baguda              =  -1.65      140  |   -1.21 2600 |   -0.45 2071 |  -16.58 2680 |  Samford
2485  Payton Rechlicz           =  -1.65      379  |   -0.65 2160 |   -1.01 2584 |   -7.93 2182 |  Milwaukee
2486  Mecca Alexander           =  -1.65      124  |   -0.99 2433 |   -0.66 2259 |  -23.26 2945 |  Cal Poly
2487  Carley Hamilton           =  -1.66      153  |   -0.29 1853 |   -1.36 2793 |  -18.85 2787 |  McNeese
2488  Ralee Bare                =  -1.66      100  |   -1.72 2876 |   +0.06 1566 |  -21.42 2884 |  Radford
2489  Carrington Davis          =  -1.66      118  |   -1.25 2626 |   -0.41 2033 |  -11.72 2439 |  UC Davis
2490  Amerie Flowers            =  -1.66      245  |   -0.47 2014 |   -1.19 2700 |  -10.00 2305 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Taniya Lawson             =  -1.66      240  |   -1.59 2801 |   -0.07 1708 |  -32.43 3129 |  Southern U.
2492  Olivia Owens              =  -1.67      314  |   -0.79 2279 |   -0.88 2477 |   -1.69 1658 |  San Diego
2493  Kendal Brueggen           =  -1.67      233  |   -0.30 1865 |   -1.36 2794 |   -2.10 1693 |  Missouri St.
2494  Paulina Reichenauer       =  -1.68      117  |   -1.06 2494 |   -0.61 2224 |  -15.45 2632 |  Queens (NC)
2495  Elise Jaeger              =  -1.68      324  |   -0.27 1818 |   -1.41 2814 |  -12.80 2501 |  UNI
2496  Mikaylah Manley           =  -1.68      139  |   -0.60 2125 |   -1.08 2628 |  -11.62 2433 |  Louisiana
2497  Juliana Aragon            =  -1.68      344  |   +0.56 1113 |   -2.24 3094 |   -5.24 1979 |  Cal St. Fullerton
2498  Rosalie Mercille          =  -1.68      396  |   +0.09 1479 |   -1.77 2955 |  -10.25 2330 |  Loyola Chicago
2499  Keiryn McGuff             =  -1.69      137  |   -0.79 2280 |   -0.90 2499 |   -4.14 1872 |  San Francisco
2500  Avary Brewer              =  -1.69      133  |   -1.19 2585 |   -0.51 2123 |  -16.51 2675 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Mylee Stiefel             =  -1.69      166  |   -1.13 2555 |   -0.56 2172 |  -14.93 2609 |  Western Ill.
2502  Jermesha Frierson         =  -1.70      361  |   -1.39 2706 |   -0.31 1931 |   -3.76 1834 |  Arkansas St.
2503  Destiny Macharia          =  -1.70      129  |   -0.53 2066 |   -1.17 2686 |   +5.87 1006 |  Butler
2504  LeAire Nicks              =  -1.70      178  |   -1.57 2788 |   -0.13 1763 |  -20.68 2861 |  Norfolk St.
2505  Kaylee Ward               =  -1.71      198  |   -0.28 1832 |   -1.43 2819 |  -16.53 2677 |  Oral Roberts
2506  Laryn Scott               =  -1.71      264  |   -0.86 2339 |   -0.85 2439 |   -5.24 1980 |  Nicholls
2507  Bailey Breen              =  -1.71      133  |   -1.31 2655 |   -0.40 2019 |  -21.34 2882 |  Maine
2508  Kendall Sneed             =  -1.71      301  |   -1.11 2528 |   -0.61 2210 |   -3.76 1835 |  East Carolina
2509  Mackenzie Mori            =  -1.71      104  |   -1.23 2616 |   -0.49 2104 |  -21.80 2897 |  Maine
2510  Anya George               =  -1.72      309  |   -1.80 2921 |   +0.08 1546 |  -21.53 2889 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Ryann Jennings            =  -1.72      308  |   -0.14 1695 |   -1.58 2890 |   -7.27 2127 |  Lehigh
2512  Nal'La Bennett            =  -1.72      323  |   -2.01 3001 |   +0.29 1309 |   -9.06 2250 |  Longwood
2513  Jasmine Fearne            =  -1.72      199  |   -0.06 1615 |   -1.66 2913 |  -17.87 2741 |  Wright St.
2514  Elliott Jessup            =  -1.72      185  |   -1.30 2651 |   -0.42 2049 |  -15.25 2623 |  Alabama St.
2515  Pearson McVay             =  -1.73      114  |   -1.72 2878 |   -0.01 1637 |  -22.20 2911 |  Little Rock
2516  ADENA.WEBSTER             =  -1.73      517  |   -1.18 2583 |   -0.55 2162 |   -9.71 2287 |  South Carolina St.
2517  Allison Clarke            =  -1.73      350  |   +0.10 1464 |   -1.83 2978 |   +0.34 1474 |  LMU (CA)
2518  Danijela Kujovic          =  -1.73      200  |   -0.68 2187 |   -1.06 2618 |  -18.70 2778 |  Long Beach St.
2519  Irene Asensio Mañosa      =  -1.74      175  |   -0.89 2354 |   -0.85 2446 |   -9.83 2291 |  Ohio
2520  Maria Mejia               =  -1.74      153  |   -0.99 2429 |   -0.75 2348 |  -19.70 2827 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Hayden Kaut               =  -1.74      125  |   +0.09 1483 |   -1.82 2974 |  -14.03 2554 |  Montana
2522  Eva Love                  =  -1.74      181  |   -1.46 2738 |   -0.28 1910 |   -4.94 1951 |  Air Force
2523  Jizelle James             =  -1.74      189  |   -2.18 3054 |   +0.45 1163 |  -15.99 2650 |  Norfolk St.
2524  Kimora Hughes             =  -1.74      227  |   -2.04 3013 |   +0.30 1297 |  -10.14 2320 |  Troy
2525  Page Greenburg            =  -1.74      175  |   -0.77 2265 |   -0.97 2550 |   -8.11 2197 |  Robert Morris
2526  Maddison Krug             =  -1.74      144  |   -1.07 2502 |   -0.67 2266 |  -17.76 2734 |  Lafayette
2527  Maddie Kiper              =  -1.75      113  |   -2.24 3067 |   +0.49 1124 |  -22.42 2922 |  Kent St.
2528  Nicole Melious            =  -1.75      404  |   +0.72  991 |   -2.47 3128 |   -0.27 1528 |  Siena
2529  Dylan Mogel               =  -1.75      108  |   -0.80 2284 |   -0.96 2539 |   -6.24 2059 |  Seattle U
2530  Teyahna Bond              =  -1.75      193  |   -0.62 2141 |   -1.13 2663 |  -14.47 2577 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Inés Monteagudo           =  -1.76      166  |   +0.06 1508 |   -1.81 2970 |  -12.00 2457 |  Boston U.
2532  Teaira Kelley             =  -1.76      367  |   -0.71 2220 |   -1.05 2610 |  -13.78 2544 |  New Haven
2533  Charlotte Adams-Lopez     =  -1.76      355  |   -0.52 2055 |   -1.24 2734 |   -5.26 1981 |  Brown
2534  Sophie Alexander          =  -1.77      109  |   -1.71 2873 |   -0.05 1682 |   -9.05 2249 |  Bowling Green
2535  Yasmyn Palmer             =  -1.77      308  |   -0.40 1958 |   -1.37 2796 |  -15.89 2645 |  Ark.-Pine Bluff
2536  Sidni Middleton           =  -1.77      298  |   -0.68 2192 |   -1.09 2632 |  -16.06 2655 |  UT Martin
2537  Liv Blomkvist             =  -1.77      220  |   -1.06 2493 |   -0.71 2295 |  -17.13 2712 |  Wyoming
2538  Adlee Blacklock           =  -1.77      381  |   -0.76 2259 |   -1.01 2583 |  -10.15 2321 |  San Jose St.
2539  Simran Williams           =  -1.77      162  |   -1.04 2479 |   -0.73 2313 |  -31.47 3119 |  Morgan St.
2540  Azalia Hoover             =  -1.77      114  |   -0.57 2100 |   -1.20 2706 |  -29.37 3096 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ari Mason                 =  -1.78      194  |   -1.04 2477 |   -0.74 2327 |  -19.97 2841 |  LSU New Orleans
2542  Caroline Thiel            =  -1.78      109  |   -1.22 2607 |   -0.56 2171 |  -10.92 2376 |  Charlotte
2543  Tahjae Hawes              =  -1.78      184  |   -0.06 1608 |   -1.73 2937 |   -8.44 2215 |  Bethune-Cookman
2544  Karen Nimo                =  -1.78      369  |   -1.28 2645 |   -0.50 2119 |  -21.07 2872 |  Coppin St.
2545  Nalah Smith               =  -1.79      206  |   -1.68 2847 |   -0.11 1742 |  -10.05 2311 |  Brown
2546  Kyra Webb                 =  -1.79      194  |   -1.98 2987 |   +0.20 1415 |  -10.24 2328 |  Hawaii
2547  Mimi Moon                 =  -1.79      119  |   -0.91 2369 |   -0.88 2474 |  -11.13 2401 |  Cal St. Fullerton
2548  Teresa Kiewiet            =  -1.79      170  |   -1.63 2815 |   -0.16 1788 |  -15.17 2618 |  Lafayette
2549  Taler Thornton            =  -1.79      255  |   -1.67 2844 |   -0.12 1752 |  -16.44 2673 |  Jackson St.
2550  Rayne Durant              =  -1.79      311  |   -0.81 2297 |   -0.98 2555 |   -7.71 2165 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jana Nogues               =  -1.79      413  |   -0.95 2410 |   -0.84 2433 |  -11.80 2442 |  Valparaiso
2552  Ella Averill              =  -1.79      187  |   -1.28 2641 |   -0.51 2132 |   -5.05 1963 |  Fordham
2553  Gracie Kelsey             =  -1.79      250  |   +0.55 1122 |   -2.34 3113 |   -9.59 2282 |  New Mexico
2554  Olivia Smith              =  -1.79      376  |   -1.33 2669 |   -0.47 2093 |   -8.96 2240 |  IU Indy
2555  Laura Di Stefano          =  -1.80      161  |   -1.91 2960 |   +0.12 1500 |   +7.62  867 |  Tulsa
2556  Kateri Poole              =  -1.80      193  |   -1.07 2498 |   -0.73 2319 |   +3.32 1214 |  Arkansas
2557  Erika Mace                =  -1.80      392  |   -0.88 2349 |   -0.92 2514 |   -9.99 2304 |  San Jose St.
2558  Olivia Grgicevich Lassey  =  -1.80      302  |   -0.60 2122 |   -1.20 2703 |   -9.69 2285 |  Manhattan
2559  Sophia Rampulla           =  -1.80      125  |   -0.72 2221 |   -1.09 2634 |  -15.83 2643 |  Milwaukee
2560  Mikayla Parks             =  -1.81      292  |   -0.27 1819 |   -1.55 2873 |   +4.94 1090 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Shariah Baynes            =  -1.82      269  |   -1.31 2657 |   -0.51 2122 |   -2.17 1698 |  UMBC
2562  Bria Watkins              =  -1.82      299  |   -1.13 2554 |   -0.69 2284 |   -1.47 1636 |  Drexel
2563  Anyra Wilson              =  -1.82      367  |   -1.11 2530 |   -0.72 2305 |   -4.91 1948 |  Nicholls
2564  Olivia Shaughnessy        =  -1.83      181  |   -2.54 3129 |   +0.71  958 |  -10.30 2334 |  Loyola Maryland
2565  Acacia Hayes              =  -1.83      219  |   -1.51 2764 |   -0.32 1938 |  -22.46 2925 |  Utah St.
2566  Senoj Jones               =  -1.83      314  |   -1.65 2830 |   -0.18 1819 |  -16.11 2658 |  Little Rock
2567  Joi Johnson               =  -1.83      150  |   -0.98 2422 |   -0.85 2453 |  -19.72 2829 |  Jackson St.
2568  Ebba Zalamans             =  -1.83      218  |   -0.38 1940 |   -1.45 2831 |  -15.11 2615 |  West Florida
2569  Samiya Jones              =  -1.84      169  |   -1.07 2500 |   -0.76 2359 |  -14.04 2556 |  Belmont
2570  Achol Agok                =  -1.84      322  |   -2.41 3106 |   +0.57 1072 |   -3.34 1804 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Tyla Heard                =  -1.84      353  |   -1.12 2542 |   -0.72 2302 |  -11.06 2394 |  Akron
2572  Jadyn Fife                =  -1.84      204  |   -0.44 1984 |   -1.40 2810 |   -9.49 2276 |  East Texas A&M
2573  Alyssa Bowen              =  -1.84      143  |   -0.60 2124 |   -1.24 2732 |  -19.55 2820 |  Utah Tech
2574  Emmanuelle Kaldjob        =  -1.85      185  |   -0.95 2402 |   -0.90 2495 |  -24.43 2984 |  Chicago St.
2575  Zoe Guice                 =  -1.85      240  |   -0.59 2115 |   -1.25 2742 |  -18.42 2758 |  Eastern Mich.
2576  Tyler Edwards             =  -1.85      226  |   -0.95 2403 |   -0.90 2498 |  -10.51 2346 |  Loyola Maryland
2577  Alli Harness              =  -1.85      132  |   -1.67 2839 |   -0.19 1826 |  -11.23 2408 |  Western Mich.
2578  Reneyia Pickering         =  -1.86      250  |   -0.10 1649 |   -1.76 2952 |  -13.57 2532 |  Lafayette
2579  Atreonia Garner           =  -1.86      110  |   -1.63 2816 |   -0.22 1859 |  -22.12 2909 |  Little Rock
2580  Leila Nunez               =  -1.86      372  |   -1.32 2668 |   -0.54 2154 |  -13.21 2519 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Hannah Wallace            =  -1.86      177  |   -1.86 2945 |   +0.00 1619 |  -10.29 2333 |  Sam Houston
2582  Maddie Rice               =  -1.86      303  |   -0.02 1583 |   -1.83 2979 |   -1.71 1663 |  UMass Lowell
2583  Kayden Clark              =  -1.87      250  |   -0.77 2264 |   -1.10 2643 |  -17.36 2721 |  Le Moyne
2584  Deborah Orianegbena       =  -1.87      318  |   -0.06 1617 |   -1.81 2967 |  -16.01 2651 |  South Alabama
2585  Ana Conde                 =  -1.87      197  |   -1.10 2517 |   -0.78 2372 |  -15.96 2648 |  Denver
2586  Paris Bass                =  -1.88      140  |   -2.34 3093 |   +0.47 1154 |  -22.23 2915 |  Chicago St.
2587  Maggie Hartwig            =  -1.88      122  |   -0.53 2065 |   -1.35 2786 |  -15.07 2613 |  South Dakota St.
2588  Millie Perry              =  -1.88      164  |   -0.09 1646 |   -1.79 2959 |   -6.40 2069 |  Rider
2589  Hailey Smith              =  -1.88      281  |   -1.35 2680 |   -0.53 2146 |  -12.75 2499 |  IU Indy
2590  MORGAN.COCHRAN            =  -1.88      184  |   -2.16 3047 |   +0.28 1315 |  -14.96 2610 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Shaila Forman             =  -1.88      298  |   -0.64 2152 |   -1.24 2736 |   -9.41 2273 |  Lamar University
2592  Asiah Baxter              =  -1.88      230  |   -0.93 2383 |   -0.96 2540 |   -8.17 2200 |  Ohio
2593  Kyaija Stewart            =  -1.89      173  |   -1.26 2632 |   -0.63 2236 |  -18.99 2793 |  Presbyterian
2594  Avery Knapp               =  -1.89      125  |   -0.73 2228 |   -1.16 2682 |  -25.08 3003 |  Cal Poly
2595  Feryal Defne Atli         =  -1.90      264  |   +0.67 1025 |   -2.57 3142 |  -10.89 2373 |  App State
2596  Nia Coleman               =  -1.90      354  |   -0.52 2059 |   -1.37 2799 |  -11.90 2448 |  West Florida
2597  Jada Bates                =  -1.90      257  |   -0.75 2250 |   -1.15 2674 |  -11.70 2437 |  N.C. A&T
2598  Jarius Powers             =  -1.90      264  |   -1.52 2769 |   -0.38 1999 |  -11.53 2425 |  Lindenwood
2599  Rhianna Battles           =  -1.90      172  |   -1.36 2683 |   -0.55 2163 |  -17.82 2740 |  Jackson St.
2600  Tyana Walker              =  -1.91      340  |   -0.74 2238 |   -1.17 2684 |   +1.50 1367 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Amijah Price              =  -1.91      300  |   -0.47 2012 |   -1.44 2824 |   -7.83 2175 |  Louisiana
2602  Ashantay Noble            =  -1.91      235  |   -1.86 2943 |   -0.05 1684 |  -13.60 2533 |  Queens (NC)
2603  Janette Aarnio            =  -1.91      428  |   +0.43 1204 |   -2.34 3111 |  -16.19 2665 |  UTRGV
2604  Paige Lofing              =  -1.91      240  |   -0.06 1612 |   -1.85 2985 |  -12.69 2494 |  Montana
2605  Ashley Childers           =  -1.91      204  |   -0.68 2185 |   -1.24 2729 |  -10.94 2378 |  Cornell
2606  Lea Nadolny               =  -1.92      304  |   -2.28 3077 |   +0.36 1245 |  -14.00 2553 |  ULM
2607  Mason Borcherding         =  -1.92      179  |   -0.46 2002 |   -1.46 2836 |   -3.13 1783 |  Boise St.
2608  Susan Fahnbulleh          =  -1.92      254  |   -1.17 2574 |   -0.75 2344 |  -21.97 2903 |  Southeastern La.
2609  Rissi Smith               =  -1.92      116  |   -0.17 1725 |   -1.76 2951 |  -25.54 3015 |  Stonehill
2610  Valerie Norwood           =  -1.93      135  |   -2.01 2999 |   +0.08 1545 |  -14.27 2569 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Sara Barhoum              =  -1.93      268  |   -0.82 2306 |   -1.11 2649 |  -20.63 2859 |  Portland St.
2612  Danyelle London           =  -1.93      131  |   -1.37 2695 |   -0.55 2169 |   -1.37 1627 |  UIC
2613  Kennedy Horton            =  -1.93      177  |   -0.72 2222 |   -1.21 2711 |  -21.97 2902 |  UT Martin
2614  Lily Deng Lual            =  -1.93      108  |   -1.63 2818 |   -0.30 1923 |  -33.55 3141 |  Niagara
2615  Yolanda Floyd             =  -1.94      269  |   -0.52 2057 |   -1.41 2815 |  -17.32 2719 |  Presbyterian
2616  Kayla Stidham             =  -1.94      139  |   -1.13 2549 |   -0.81 2404 |   -6.55 2079 |  Bowling Green
2617  Cece McNair               =  -1.94      182  |   -0.59 2109 |   -1.35 2787 |  -12.69 2495 |  Milwaukee
2618  Madison Johnson           =  -1.95      250  |   -2.10 3030 |   +0.14 1473 |  -18.54 2763 |  CSU Bakersfield
2619  Ciona Wells               =  -1.95      199  |   -1.74 2890 |   -0.21 1851 |  -15.40 2630 |  North Dakota
2620  Audrey Bhesania           =  -1.96      212  |   -1.36 2689 |   -0.59 2197 |  -16.10 2657 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Kelsey Langston           =  -1.96      248  |   -2.27 3075 |   +0.32 1284 |  -12.03 2458 |  Cornell
2622  Ne'vaeh Buntley           =  -1.96      247  |   -0.65 2156 |   -1.31 2770 |  -17.21 2714 |  Jackson St.
2623  Victoria Baker            =  -1.96      412  |   -0.29 1852 |   -1.67 2918 |  -11.99 2455 |  Denver
2624  Lexi Salazar              =  -1.96      221  |   -0.29 1847 |   -1.67 2919 |  -11.44 2420 |  American
2625  Lauren Walker             =  -1.97      157  |   -0.98 2425 |   -0.98 2560 |  -16.88 2696 |  UNI
2626  Ana Oliveira Dias         =  -1.97      274  |   -0.84 2325 |   -1.12 2659 |  -15.60 2638 |  Georgia St.
2627  Cece Bonner               =  -1.97      313  |   -0.13 1685 |   -1.84 2981 |  -13.97 2552 |  Oakland
2628  Cameron McNamara          =  -1.97      297  |   -1.32 2664 |   -0.65 2253 |   +1.69 1348 |  Bryant
2629  Summer Faleafa            =  -1.97      271  |   -1.70 2867 |   -0.27 1904 |  -12.67 2491 |  ULM
2630  Dianna Blake              =  -1.97      230  |   -1.69 2862 |   -0.28 1914 |  -26.26 3034 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Chloe Donnell             =  -1.98      242  |   -0.98 2424 |   -0.99 2571 |  -22.12 2910 |  Northwestern St.
2632  Draya Wacker              =  -1.98      111  |   -0.34 1895 |   -1.64 2906 |  -11.56 2429 |  Weber St.
2633  Hana Predojevic           =  -1.98      372  |   +0.27 1324 |   -2.26 3098 |  -17.52 2724 |  Campbell
2634  Miracle Akpotayobo        =  -1.98      111  |   -1.18 2582 |   -0.80 2397 |  -27.54 3068 |  Alabama A&M
2635  Kiara Williams            =  -1.98      257  |   -1.11 2529 |   -0.88 2480 |   -9.71 2286 |  La Salle
2636  Alma Rashelbach           =  -1.99      141  |   -2.38 3101 |   +0.39 1213 |  -27.57 3070 |  Northern Ky.
2637  Matilde Motta             =  -1.99      201  |   -1.65 2829 |   -0.34 1954 |  -15.38 2629 |  McNeese
2638  Dalayja Hurt-Floyd        =  -1.99      186  |   -1.98 2988 |   -0.01 1634 |  -36.51 3161 |  Southern U.
2639  Adriana Blazquez          =  -1.99      336  |   -0.79 2277 |   -1.20 2707 |   -6.73 2088 |  SIUE
2640  Kyara Champagne           =  -2.00      211  |   -0.26 1813 |   -1.73 2940 |  -26.45 3041 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Saniah Tyler              =  -2.01      225  |   -1.92 2966 |   -0.09 1729 |  -14.41 2573 |  Lindenwood
2642  Erin Edmonds              =  -2.01      297  |   -1.31 2662 |   -0.70 2287 |   -0.24 1526 |  New Hampshire
2643  Jayden Terry              =  -2.01      332  |   +0.45 1187 |   -2.46 3127 |  -18.67 2776 |  Wright St.
2644  Ava Stoller               =  -2.01      444  |   -1.41 2717 |   -0.61 2209 |  -17.00 2705 |  Eastern Ill.
2645  Laia Monclova             =  -2.01      412  |   -1.27 2639 |   -0.74 2333 |  -12.47 2478 |  Denver
2646  Arlisha Boston            =  -2.02      125  |   -1.62 2808 |   -0.40 2018 |  -13.63 2536 |  Hampton
2647  Jade Hamilton-Gill        =  -2.02      197  |   -0.93 2390 |   -1.09 2637 |  -26.83 3050 |  Chicago St.
2648  Malohni Warren            =  -2.03      189  |   -1.00 2436 |   -1.03 2603 |  -17.24 2716 |  CSU Bakersfield
2649  Anna Lassan               =  -2.03      147  |   -1.04 2474 |   -0.99 2566 |  -14.24 2567 |  Detroit Mercy
2650  Hannah Richardson         =  -2.03      154  |   -0.32 1875 |   -1.71 2932 |  -19.20 2800 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Ava Miller                =  -2.03      120  |   -2.60 3137 |   +0.57 1074 |   -8.35 2211 |  South Dakota
2652  Kayla Lorenz              =  -2.03      273  |   -0.90 2365 |   -1.13 2661 |  -11.80 2443 |  San Jose St.
2653  Ryan Oldaker              =  -2.04      251  |   -1.69 2854 |   -0.35 1968 |   -9.93 2299 |  Marist
2654  Kamryn Kitchen            =  -2.04      346  |   -0.29 1845 |   -1.75 2948 |   -6.36 2065 |  Coastal Carolina
2655  Aeris Macon               =  -2.04      215  |   -1.00 2443 |   -1.04 2605 |  -23.35 2948 |  Grambling
2656  Breasia Coit              =  -2.04      114  |   -0.90 2361 |   -1.14 2672 |  -24.18 2979 |  Florida A&M
2657  Kelyn Johnson             =  -2.04      162  |   -0.94 2396 |   -1.10 2644 |  -23.27 2946 |  Evansville
2658  Kailani Lindsey           =  -2.04      233  |   -0.76 2254 |   -1.29 2759 |   -3.77 1836 |  Eastern Ky.
2659  NyAsia McKelvey           =  -2.05      280  |   -2.16 3045 |   +0.11 1503 |  -16.86 2694 |  Central Conn. St.
2660  Ava Lamonica              =  -2.05      412  |   -1.64 2828 |   -0.40 2023 |  -10.96 2386 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Charlese McClendon        =  -2.05      226  |   -1.51 2763 |   -0.54 2156 |  -15.96 2647 |  Alabama St.
2662  McKayla Miller            =  -2.05      361  |   -0.94 2398 |   -1.11 2647 |  -14.18 2564 |  Lipscomb
2663  Lilly Amor                =  -2.05      328  |   +0.88  864 |   -2.93 3179 |   -2.43 1717 |  San Diego
2664  Konstantina Mantziori     =  -2.07      292  |   -1.01 2452 |   -1.05 2616 |  -11.95 2453 |  Lindenwood
2665  Amaya Robinson            =  -2.07      184  |   +0.67 1023 |   -2.75 3165 |   -7.82 2174 |  Duquesne
2666  Meioshe Mason             =  -2.08      215  |   -1.07 2499 |   -1.01 2589 |  -19.39 2815 |  Eastern Ill.
2667  Dasia Hyams               =  -2.09      380  |   -0.75 2247 |   -1.34 2778 |  -16.14 2661 |  Houston Christian
2668  Abby Eller                =  -2.10      120  |   -1.77 2906 |   -0.33 1948 |  -21.24 2878 |  Wofford
2669  Olivia Johnson            =  -2.10      150  |   -2.40 3105 |   +0.30 1302 |  -18.73 2781 |  UNC Asheville
2670  Olivia Vick               =  -2.11      176  |   +0.45 1182 |   -2.56 3139 |  -21.34 2881 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kaliya Perry              =  -2.11      292  |   -1.24 2624 |   -0.87 2469 |  -21.05 2871 |  UMES
2672  Haylie Adamski            =  -2.11      310  |   -1.33 2672 |   -0.78 2371 |  -14.66 2594 |  Lafayette
2673  Graecyn Parahi            =  -2.12      247  |   -1.40 2715 |   -0.72 2303 |  -17.78 2738 |  UC Riverside
2674  Kailee Beaudion-Foliaki   =  -2.12      216  |   -0.44 1987 |   -1.68 2921 |   -6.01 2039 |  Northeastern
2675  ALEX.CROUSE               =  -2.13      239  |   -1.05 2486 |   -1.08 2629 |  -10.82 2364 |  SFA
2676  Anna Rodgers              =  -2.13      263  |   -1.98 2986 |   -0.15 1779 |  -23.57 2954 |  Bellarmine
2677  Mya Crawford              =  -2.13      315  |   -1.11 2527 |   -1.03 2602 |   -9.45 2275 |  Drake
2678  Laniah Davis              =  -2.13      162  |   -1.21 2605 |   -0.92 2519 |  -14.61 2592 |  NIU
2679  Kristina Rakotobe         =  -2.14      210  |   -1.36 2682 |   -0.78 2375 |   -8.56 2221 |  UNC Greensboro
2680  Stella Allison            =  -2.14      341  |   -2.21 3060 |   +0.07 1549 |  -18.01 2746 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Megan Rullo               =  -2.14      100  |   -1.45 2732 |   -0.69 2286 |  -10.99 2390 |  Drexel
2682  Tylissa Henderson         =  -2.14      268  |   -0.66 2181 |   -1.48 2848 |  -23.00 2939 |  Grambling
2683  Maya Zilbershlag          =  -2.14      164  |   -1.18 2575 |   -0.96 2545 |   -4.33 1892 |  Purdue
2684  Morane Dossou             =  -2.15      250  |   -0.28 1834 |   -1.87 2990 |   -7.02 2107 |  UT Arlington
2685  Frode Flos van der Schans =  -2.15      146  |   -2.05 3014 |   -0.11 1740 |  -10.13 2318 |  FIU
2686  Riley Stoker              =  -2.16      133  |   -0.19 1748 |   -1.97 3018 |  -13.82 2547 |  App State
2687  Hannah Smith              =  -2.16      341  |   -0.12 1668 |   -2.05 3037 |  -11.46 2423 |  Troy
2688  Madisyn Moore-Nicholson   =  -2.17      171  |   -1.38 2702 |   -0.78 2378 |  -14.58 2590 |  American
2689  Niveya Henley             =  -2.17      233  |   -0.11 1659 |   -2.06 3040 |  -17.89 2742 |  Saint Mary's (CA)
2690  Falon Bedke               =  -2.17      123  |   -2.58 3134 |   +0.42 1194 |   -4.96 1953 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Katie Ledden              =  -2.17      100  |   -1.72 2884 |   -0.45 2070 |  -19.45 2818 |  Sacred Heart
2692  Riley Rismiller           =  -2.18      241  |   -0.48 2024 |   -1.69 2924 |  -19.03 2794 |  Kent St.
2693  Riley Talbert             =  -2.18      317  |   -0.53 2069 |   -1.64 2908 |  -14.83 2605 |  Kennesaw St.
2694  Missy Nuku                =  -2.18      262  |   -2.67 3147 |   +0.50 1122 |  -10.41 2343 |  Sacred Heart
2695  Payton Dunbar             =  -2.18      243  |   -0.16 1713 |   -2.02 3030 |  -10.97 2387 |  Providence
2696  Ashanti Dias              =  -2.18      229  |   -0.88 2348 |   -1.30 2765 |  -19.41 2816 |  Long Beach St.
2697  Madison Butcher           =  -2.18      137  |   -1.59 2798 |   -0.59 2199 |  -24.20 2980 |  Cal Poly
2698  Maddy Rendall             =  -2.18      128  |   -0.13 1692 |   -2.05 3039 |  -15.58 2637 |  West Florida
2699  Meja Jägerskog            =  -2.19      126  |   -0.29 1846 |   -1.90 2999 |   -8.60 2223 |  Vermont
2700  Jawelle Daquin            =  -2.19      161  |   -2.02 3007 |   -0.17 1811 |  -28.63 3087 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Laura Vera Ramirez        =  -2.19      352  |   -1.24 2621 |   -0.96 2535 |  -11.73 2440 |  New Haven
2702  Ysabella Von Seipler      =  -2.19      169  |   -0.93 2379 |   -1.27 2747 |  -24.13 2975 |  Cal Poly
2703  Mariah Reed-Jones         =  -2.19      238  |   -1.33 2670 |   -0.87 2466 |  -24.64 2991 |  Mississippi Val.
2704  Nicole Willardson         =  -2.20      236  |   -1.03 2469 |   -1.17 2689 |   -7.35 2132 |  Weber St.
2705  Kate McGinnis             =  -2.21      195  |   -0.35 1904 |   -1.86 2987 |  -14.40 2572 |  Belmont
2706  Noa Lopez Tallon          =  -2.21      261  |   -1.39 2705 |   -0.82 2414 |   -8.80 2234 |  UAlbany
2707  Brooke Paquette           =  -2.21      336  |   -1.41 2719 |   -0.80 2394 |  -22.38 2921 |  Stonehill
2708  Jayda Maves               =  -2.21      262  |   -1.75 2896 |   -0.47 2091 |  -14.66 2596 |  North Dakota
2709  Makylah Moore             =  -2.21      300  |   -0.32 1877 |   -1.89 2997 |  -20.43 2852 |  UMES
2710  Emmanuelle Broude         =  -2.22      166  |   -1.48 2753 |   -0.73 2324 |  -17.22 2715 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Alia Cordone              =  -2.22      101  |   -2.00 2997 |   -0.22 1857 |  -10.20 2324 |  New Hampshire
2712  Genesis Harris            =  -2.22      231  |   -2.26 3072 |   +0.04 1587 |  -20.65 2860 |  Tennessee St.
2713  Dakota Alston             =  -2.22      135  |   -1.83 2932 |   -0.40 2015 |  -31.04 3113 |  Morgan St.
2714  Kyra Taylor               =  -2.23      151  |   -1.68 2849 |   -0.55 2164 |  -14.77 2602 |  Winthrop
2715  Maya Summerville          =  -2.23      142  |   -1.50 2761 |   -0.73 2310 |  -10.91 2375 |  Northeastern
2716  Kiera Neal                =  -2.24      160  |   -1.24 2620 |   -1.00 2575 |  -10.50 2345 |  Bethune-Cookman
2717  Iriona Gravley            =  -2.24      171  |   -1.02 2457 |   -1.22 2720 |  -22.01 2904 |  FDU
2718  Carley Voce               =  -2.24      116  |   -1.41 2718 |   -0.83 2430 |  -25.39 3010 |  Lafayette
2719  Azjah Reeves              =  -2.24      251  |   -1.00 2442 |   -1.24 2735 |  -19.10 2797 |  Presbyterian
2720  Kylie Morris              =  -2.25      175  |   -1.02 2461 |   -1.22 2719 |  -18.29 2754 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Erin Maguire              =  -2.25      243  |   -0.30 1856 |   -1.95 3011 |  -19.46 2819 |  UTRGV
2722  Chasity Wilson            =  -2.25      195  |   -1.39 2710 |   -0.86 2456 |  -25.51 3014 |  UMES
2723  Evelyn Tounkara           =  -2.25      357  |   -0.81 2296 |   -1.44 2827 |  -15.44 2631 |  Saint Mary's (CA)
2724  Fleur Gamal               =  -2.25      205  |   -1.60 2803 |   -0.65 2250 |  -15.05 2612 |  Colgate
2725  Maliyah Lofton            =  -2.26      261  |   -1.77 2905 |   -0.49 2109 |   -5.02 1958 |  Mercer
2726  Finley Kennedy            =  -2.26      321  |   -1.26 2633 |   -1.01 2582 |  -13.88 2549 |  West Florida
2727  Nyodie Guerard            =  -2.27      363  |   -2.37 3098 |   +0.10 1521 |  -21.53 2888 |  Mount St. Mary's
2728  Sumayah McIntosh          =  -2.27      146  |   -2.34 3092 |   +0.07 1555 |  -24.36 2982 |  Alabama A&M
2729  Dalanna Carter            =  -2.28      362  |   -0.65 2157 |   -1.63 2905 |  -11.35 2416 |  Old Dominion
2730  Kyera Thornsbury          =  -2.28      310  |   -0.25 1803 |   -2.03 3033 |   -9.56 2280 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Kimora Fagan              =  -2.28      131  |   -0.73 2233 |   -1.55 2874 |  -16.33 2669 |  Kansas City
2732  Carla Subirats            =  -2.28      254  |   -2.60 3136 |   +0.31 1286 |   -8.21 2203 |  UMass Lowell
2733  Aaliyah Smith             =  -2.28      342  |   -0.00 1552 |   -2.28 3104 |  -17.26 2718 |  Northern Ariz.
2734  Na'Kayjah Holman          =  -2.29      120  |   -0.81 2292 |   -1.48 2850 |  -22.21 2913 |  UT Martin
2735  Carlotta Cocuzza          =  -2.30      183  |   -1.23 2612 |   -1.07 2626 |  -11.80 2444 |  CSUN
2736  India McMahon             =  -2.30      127  |   -1.08 2508 |   -1.22 2716 |  -18.64 2773 |  Northwestern St.
2737  Alexis Davis              =  -2.30      262  |   -1.38 2699 |   -0.92 2518 |  -19.71 2828 |  Norfolk St.
2738  Ana Milanovic             =  -2.31      166  |   -1.61 2805 |   -0.70 2289 |   -8.34 2209 |  LMU (CA)
2739  Paris Locke               =  -2.31      268  |   -1.48 2748 |   -0.83 2423 |  -11.46 2422 |  N.C. A&T
2740  Leah Bullard              =  -2.32      210  |   -1.65 2832 |   -0.66 2262 |  -18.99 2792 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Dresha Moore              =  -2.32      314  |   -1.45 2734 |   -0.86 2462 |  -16.91 2700 |  CSU Bakersfield
2742  Claire Gregwer            =  -2.32      437  |   -0.75 2245 |   -1.57 2882 |   -3.93 1851 |  Purdue Fort Wayne
2743  Karly Fischer             =  -2.32      243  |   -2.07 3022 |   -0.25 1884 |  -11.58 2430 |  Marist
2744  Zoe Mesuch                =  -2.32      433  |   +0.26 1334 |   -2.58 3143 |  -10.81 2360 |  Navy
2745  Kayla Lindsey             =  -2.33      262  |   -1.78 2913 |   -0.54 2158 |  -13.88 2548 |  ULM
2746  Chelsea Dike              =  -2.33      112  |   -1.59 2800 |   -0.74 2332 |  -15.48 2633 |  East Carolina
2747  Mariah Hardy              =  -2.33      206  |   -1.69 2861 |   -0.64 2240 |  -11.27 2412 |  Bucknell
2748  Shayla Cordis             =  -2.33      156  |   -1.00 2440 |   -1.33 2776 |  -23.61 2956 |  Northern Ariz.
2749  Heidi Smith               =  -2.33      348  |   -1.72 2882 |   -0.61 2219 |  -16.40 2671 |  Morehead St.
2750  Jesslynn Jalomo           =  -2.33      191  |   -1.08 2507 |   -1.25 2745 |  -16.58 2683 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Jayci Allen               =  -2.33      359  |   -0.97 2419 |   -1.37 2797 |   -7.63 2158 |  Indiana St.
2752  Sydney Postell            =  -2.34      162  |   -1.55 2782 |   -0.78 2377 |  -22.44 2924 |  Le Moyne
2753  Molly Joyce               =  -2.34      348  |   -1.36 2685 |   -0.98 2557 |   -1.46 1633 |  South Dakota
2754  Nevaeh Dickman            =  -2.34      468  |   -1.25 2629 |   -1.09 2638 |  -17.25 2717 |  Eastern Ill.
2755  McKenna Hoyt              =  -2.34      103  |   -1.21 2601 |   -1.14 2664 |  -21.58 2890 |  Longwood
2756  Sumer Lee                 =  -2.35      231  |   -1.41 2721 |   -0.93 2524 |  -18.55 2764 |  Cal Poly
2757  Taylor Barner             =  -2.35      246  |   -1.11 2534 |   -1.24 2728 |  -11.34 2415 |  Providence
2758  Charlotte Abraham         =  -2.35      403  |   -1.43 2726 |   -0.92 2515 |   -7.80 2173 |  Washington St.
2759  Natalia Williams          =  -2.35      204  |   -0.15 1704 |   -2.20 3079 |  -12.32 2470 |  Indiana St.
2760  Avari Berry               =  -2.35      428  |   -0.65 2168 |   -1.70 2926 |  -10.83 2365 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Wesleigh Fergsuon         =  -2.35      172  |   -0.52 2053 |   -1.83 2977 |  -22.51 2927 |  Mount St. Mary's
2762  Peyton Olufson            =  -2.35      116  |   -0.77 2268 |   -1.58 2888 |  -10.34 2336 |  Saint Louis
2763  Kylani Rookstool          =  -2.36      433  |   -0.10 1652 |   -2.26 3100 |  -16.15 2662 |  Utah St.
2764  Jessica Wangolo           =  -2.36      161  |   -1.14 2559 |   -1.22 2717 |  -22.06 2908 |  Le Moyne
2765  Savannah Davis            =  -2.37      378  |   -0.13 1679 |   -2.24 3092 |   -6.40 2068 |  Tennessee Tech
2766  Hannah Fields             =  -2.37      323  |   -1.63 2817 |   -0.74 2329 |  -17.50 2722 |  Houston Christian
2767  Kayla Solomon             =  -2.37      352  |   -1.93 2970 |   -0.44 2063 |   -5.01 1956 |  UMass Lowell
2768  Angie Smith               =  -2.37      267  |   -2.49 3124 |   +0.12 1498 |  -16.37 2670 |  Oakland
2769  Liz Udeze                 =  -2.37      151  |   -0.13 1689 |   -2.24 3093 |  -16.90 2699 |  Hawaii
2770  Jameela James             =  -2.38      147  |   -1.28 2646 |   -1.10 2641 |  -11.68 2435 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Ryan Davis                =  -2.39      214  |   -1.28 2648 |   -1.10 2642 |  -14.82 2604 |  Queens (NC)
2772  Maria Kealy               =  -2.39      249  |   -0.27 1821 |   -2.12 3051 |  -11.92 2449 |  Quinnipiac
2773  Lily Esparza              =  -2.39      142  |   -1.22 2608 |   -1.17 2685 |  -21.62 2891 |  Denver
2774  Olivia Poulivaati         =  -2.39      296  |   -0.89 2356 |   -1.50 2860 |  -13.22 2520 |  Nevada
2775  Cadence Dykstra           =  -2.39      277  |   -2.34 3091 |   -0.05 1685 |  -14.55 2586 |  Lindenwood
2776  Summer Henderson          =  -2.40      104  |   -1.91 2957 |   -0.49 2107 |  -21.69 2893 |  Winthrop
2777  Laura Frances Willis      =  -2.40      250  |   -1.60 2802 |   -0.80 2396 |  -18.98 2790 |  A&M-Corpus Christi
2778  Dylan Tse                 =  -2.40      119  |   -2.15 3044 |   -0.25 1883 |  -23.24 2943 |  UC Riverside
2779  Simone Pugh-Greaves       =  -2.40      100  |   -2.33 3086 |   -0.06 1700 |  -24.58 2988 |  New Haven
2780  Sara Menendez             =  -2.41      117  |   -0.83 2316 |   -1.58 2885 |  -25.14 3005 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Meegan Fahy               =  -2.41      337  |   -0.97 2421 |   -1.44 2825 |   -4.52 1917 |  Purdue Fort Wayne
2782  Laia Izquierdo Altimira   =  -2.41      224  |   -1.84 2934 |   -0.57 2186 |  -10.95 2382 |  Manhattan
2783  Myla Benton               =  -2.41      175  |   -1.15 2561 |   -1.27 2746 |  -10.25 2329 |  Temple
2784  Jailyn Williams           =  -2.42      351  |   -1.73 2886 |   -0.68 2280 |   -4.93 1949 |  Ga. Southern
2785  Zoie Lofton               =  -2.42      103  |   -1.57 2786 |   -0.85 2443 |  -31.22 3116 |  Stetson
2786  Alexa Hocevar             =  -2.42      370  |   -1.19 2595 |   -1.22 2721 |   -4.59 1924 |  Cleveland St.
2787  Imani Warren              =  -2.42      286  |   -1.74 2891 |   -0.68 2274 |   -4.13 1870 |  UTEP
2788  Sophia Priestley          =  -2.43      155  |   -1.61 2806 |   -0.82 2412 |  -31.82 3126 |  Wagner
2789  Amarah Streiff            =  -2.43      257  |   -1.03 2467 |   -1.41 2811 |  -13.15 2516 |  Colgate
2790  Chazlyn Dettor            =  -2.43      240  |   -0.82 2299 |   -1.62 2900 |  -18.73 2780 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Ana Zesati                =  -2.44      200  |   -0.96 2414 |   -1.48 2849 |  -14.58 2588 |  Manhattan
2792  Savannah Stoker           =  -2.44      323  |   +0.61 1072 |   -3.04 3187 |  -14.84 2606 |  Utah Tech
2793  Claudia Marina Gonzalez   =  -2.45      241  |   -1.31 2660 |   -1.13 2662 |  -22.79 2936 |  Merrimack
2794  Jaida Cameron             =  -2.45      186  |   -1.11 2535 |   -1.33 2777 |  -23.63 2958 |  UMES
2795  Amanda Ajobiewe           =  -2.45      310  |   -1.20 2598 |   -1.24 2737 |   -1.07 1603 |  Georgetown
2796  Julia Hall                =  -2.45      315  |   -1.10 2516 |   -1.36 2789 |  -10.55 2350 |  IU Indy
2797  Ane Valle                 =  -2.45      332  |   -2.44 3114 |   -0.01 1642 |  -10.11 2317 |  FDU
2798  Mia Jordan                =  -2.45      202  |   -2.01 3002 |   -0.45 2069 |  -10.93 2377 |  Fla. Atlantic
2799  Ndeye Sokhna Konteye      =  -2.46      107  |   -1.69 2855 |   -0.77 2364 |  -18.33 2755 |  Bethune-Cookman
2800  Aaliyah Gayles            =  -2.46      322  |   -0.58 2105 |   -1.88 2992 |  -19.44 2817 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Sol Depetris              =  -2.48      199  |   -0.52 2052 |   -1.96 3013 |  -11.09 2396 |  Bowling Green
2802  Anna Campanelli           =  -2.48      228  |   -1.59 2799 |   -0.89 2488 |  -20.16 2844 |  Kent St.
2803  Kaitlyn Adams             =  -2.48      277  |   -1.75 2899 |   -0.73 2323 |  -33.41 3138 |  Texas Southern
2804  Gemma Wichmann            =  -2.49      208  |   -1.74 2889 |   -0.75 2342 |  -14.70 2600 |  Loyola Chicago
2805  Hedda Hakanson            =  -2.49      135  |   -1.53 2774 |   -0.96 2537 |  -11.07 2395 |  UMass Lowell
2806  Avery Simmons             =  -2.49      132  |   -0.89 2357 |   -1.60 2898 |  -17.91 2744 |  Loyola Maryland
2807  Kamora Morgan             =  -2.49      273  |   -1.02 2460 |   -1.47 2846 |  -21.47 2885 |  Morehead St.
2808  Bojana Radnjic            =  -2.50      260  |   -2.24 3068 |   -0.25 1890 |   -6.17 2054 |  Idaho St.
2809  Kensley Feltner           =  -2.50      413  |   -0.61 2132 |   -1.89 2994 |  -18.17 2750 |  Morehead St.
2810  Tanavia Turpin            =  -2.50      322  |   -2.19 3056 |   -0.31 1929 |  -13.71 2540 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Arissa Jenkins            =  -2.50       99  |   -1.21 2602 |   -1.29 2760 |  -23.51 2950 |  Kennesaw St.
2812  Celina Vilcinskas         =  -2.51      220  |   -2.16 3049 |   -0.34 1961 |  -27.41 3065 |  Charleston So.
2813  Olivia Austin             =  -2.51      269  |   -2.60 3139 |   +0.09 1534 |   -9.36 2270 |  Dartmouth
2814  Tyra Robinson             =  -2.52      173  |   -1.85 2941 |   -0.67 2268 |  -13.01 2511 |  SIUE
2815  Aaliyah Grant             =  -2.52      255  |   -1.84 2937 |   -0.68 2272 |  -26.30 3036 |  N.C. Central
2816  Kamryn Wilson             =  -2.52      316  |   -0.95 2401 |   -1.58 2886 |   -7.76 2169 |  Lamar University
2817  Kate Donovan              =  -2.53      217  |   -1.54 2778 |   -0.99 2565 |   -4.07 1864 |  NJIT
2818  Jordyn Coleman            =  -2.53      119  |   -1.36 2684 |   -1.18 2693 |  -20.57 2857 |  Delaware
2819  London Harris             =  -2.54      167  |   -1.48 2751 |   -1.05 2615 |  -17.62 2728 |  North Dakota
2820  Taylor Swanson            =  -2.54      221  |   -2.62 3141 |   +0.09 1538 |  -20.27 2847 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Kylah Silver              =  -2.54      252  |   -2.55 3131 |   +0.01 1608 |  -10.04 2310 |  Providence
2822  Sini Luukkonen            =  -2.54      343  |   -0.56 2096 |   -1.98 3019 |  -16.89 2697 |  Kent St.
2823  MADDIE.PENNEY             =  -2.54      307  |   -1.49 2755 |   -1.05 2613 |  -18.59 2768 |  UT Martin
2824  Teniesha Clarke           =  -2.54      219  |   -1.05 2484 |   -1.50 2858 |  -15.30 2627 |  Akron
2825  Venla Ulander             =  -2.55      249  |   -2.04 3012 |   -0.51 2126 |  -10.84 2367 |  North Ala.
2826  Olivia Hilliard           =  -2.55      212  |   -1.20 2596 |   -1.35 2788 |   -7.75 2167 |  East Carolina
2827  CC Quigley                =  -2.55      123  |   -2.16 3048 |   -0.39 2005 |  -21.66 2892 |  Lipscomb
2828  Summer Davis              =  -2.56      315  |   -1.81 2925 |   -0.74 2340 |  -23.65 2959 |  Central Mich.
2829  Remy Hearn                =  -2.56      195  |   -1.71 2871 |   -0.85 2441 |  -26.72 3048 |  Houston Christian
2830  Kailee Bransford          =  -2.56      169  |   -1.69 2859 |   -0.87 2471 |  -19.30 2809 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Natiah Nelson             =  -2.56      248  |   -1.65 2835 |   -0.91 2507 |   -7.17 2120 |  Toledo
2832  Avery Kelley              =  -2.57      353  |   -0.86 2333 |   -1.71 2933 |  -19.89 2836 |  Evansville
2833  Anise Geiger              =  -2.57      188  |   -0.09 1641 |   -2.48 3129 |  -34.22 3149 |  Delaware St.
2834  Amaris Timmons            =  -2.57      123  |   -1.58 2794 |   -0.99 2564 |  -14.14 2563 |  Purdue Fort Wayne
2835  Kyla Hayes                =  -2.57      269  |   -0.27 1825 |   -2.30 3107 |   -3.11 1779 |  St. Bonaventure
2836  Kalise Hill               =  -2.57      278  |   -0.61 2138 |   -1.96 3014 |  -22.79 2935 |  UMES
2837  Lina Fimbo                =  -2.58      318  |   -1.18 2577 |   -1.40 2808 |  -19.61 2822 |  UTRGV
2838  Ophelia Powell            =  -2.58      118  |   -0.98 2426 |   -1.60 2897 |  -24.82 2998 |  Wyoming
2839  Janavia Gage              =  -2.59      154  |   -2.08 3024 |   -0.51 2127 |  -12.71 2496 |  Charlotte
2840  Kayten Donley             =  -2.59      450  |   -0.38 1941 |   -2.21 3081 |  -14.57 2587 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Sydney Piekny             =  -2.60      231  |   -0.79 2282 |   -1.81 2965 |  -17.11 2710 |  North Dakota
2842  Teagan Colvin             =  -2.60      377  |   -1.18 2580 |   -1.42 2816 |  -20.70 2863 |  Portland St.
2843  Kailani Merrell           =  -2.61      147  |   -1.99 2993 |   -0.62 2225 |   -8.72 2229 |  George Mason
2844  Nandinkhusel Nyamjav      =  -2.61      351  |   +0.35 1270 |   -2.96 3181 |  -18.68 2777 |  Tennessee St.
2845  Kellyn Hunter             =  -2.61      185  |   -1.42 2724 |   -1.19 2701 |  -25.32 3008 |  Bellarmine
2846  Candela Garcia-Escribano  =  -2.62      398  |   -2.62 3140 |   +0.01 1611 |  -17.77 2737 |  Stetson
2847  Delora Pricop             =  -2.62      117  |   -0.68 2188 |   -1.94 3009 |  -34.69 3152 |  Northwestern St.
2848  Yasmine Djibril           =  -2.62      317  |   -2.08 3023 |   -0.54 2161 |  -11.00 2392 |  Canisius
2849  Taylor Johnson            =  -2.62      149  |   -1.67 2841 |   -0.96 2534 |  -28.03 3075 |  Central Mich.
2850  Arene Iyekekpolor         =  -2.62      160  |   -1.00 2439 |   -1.62 2902 |  -37.05 3167 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Mireia Mustaros           =  -2.62      340  |   -1.61 2807 |   -1.01 2590 |  -22.82 2937 |  Evansville
2852  Deniya Thornton           =  -2.63      248  |   -2.37 3096 |   -0.27 1903 |  -35.43 3155 |  Southern U.
2853  Peyton Dincher            =  -2.63      133  |   -1.63 2820 |   -1.00 2574 |  -27.56 3069 |  Le Moyne
2854  Layke Fields              =  -2.64      170  |   -2.92 3168 |   +0.29 1313 |  -13.05 2512 |  Mercyhurst
2855  Dru Carlton               =  -2.65      336  |   +0.37 1251 |   -3.02 3185 |  -25.96 3024 |  Morgan St.
2856  Tre'Miyah Berry           =  -2.66      174  |   -1.48 2752 |   -1.17 2688 |  -21.48 2886 |  UNC Asheville
2857  Avery Blue                =  -2.66      145  |   -2.05 3015 |   -0.61 2214 |  -36.73 3166 |  Wagner
2858  Tove Caesar               =  -2.66      313  |   -0.61 2135 |   -2.05 3038 |  -17.79 2739 |  Houston Christian
2859  Maryan Eniafe             =  -2.67       99  |   -1.71 2869 |   -0.96 2538 |  -22.04 2905 |  Colgate
2860  Tyra Taylor               =  -2.67      282  |   -1.23 2617 |   -1.44 2826 |  -18.39 2757 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Kyori Lloyd               =  -2.67      131  |   -1.92 2963 |   -0.75 2349 |  -25.55 3016 |  UC Riverside
2862  Madeline Gibbs            =  -2.67      185  |   -1.50 2759 |   -1.17 2690 |   -3.93 1853 |  Eastern Wash.
2863  Kenedie Haruna            =  -2.67      243  |   -1.10 2519 |   -1.57 2884 |  -19.91 2838 |  Niagara
2864  Marley Jeffers            =  -2.67      236  |   -2.91 3165 |   +0.24 1367 |  -26.88 3053 |  UMES
2865  Anistan Leu               =  -2.67      217  |   -2.18 3053 |   -0.49 2112 |  -18.74 2783 |  Omaha
2866  Sidney Smith              =  -2.68      179  |   -0.51 2042 |   -2.17 3068 |  -11.59 2431 |  Elon
2867  Nisaa Muhammad            =  -2.68      179  |   -2.25 3069 |   -0.43 2055 |  -10.96 2385 |  UT Arlington
2868  Kyleigh Brown             =  -2.69      393  |   -0.26 1809 |   -2.43 3124 |  -20.38 2850 |  Portland St.
2869  Grace Okih                =  -2.69      177  |   -0.99 2431 |   -1.70 2929 |  -26.46 3042 |  Wright St.
2870  Savannah Rowland          =  -2.69      171  |   -1.96 2979 |   -0.74 2334 |  -33.32 3137 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Dylande Innocent          =  -2.69      145  |   -0.78 2274 |   -1.91 3001 |  -25.08 3002 |  Presbyterian
2872  Safiyah Sugapong          =  -2.70      105  |   -1.99 2996 |   -0.70 2292 |  -25.70 3022 |  Denver
2873  Ava Sollenne              =  -2.70      185  |   -0.69 2196 |   -2.02 3026 |  -14.06 2557 |  Quinnipiac
2874  Isys Dunphy               =  -2.71      139  |   -1.57 2787 |   -1.14 2666 |  -24.81 2997 |  Central Conn. St.
2875  Yasmeen Brightwell        =  -2.71      139  |   -0.98 2423 |   -1.73 2938 |  -26.44 3039 |  Presbyterian
2876  Alexa Washington          =  -2.71      283  |   -1.78 2910 |   -0.93 2523 |  -10.23 2327 |  North Florida
2877  Maya Anderson             =  -2.71      261  |   -1.80 2924 |   -0.91 2505 |  -12.13 2464 |  Detroit Mercy
2878  Shun'teria Anumele        =  -2.71      144  |   -1.79 2919 |   -0.92 2516 |  -29.31 3095 |  Alabama A&M
2879  Cristen Carter            =  -2.72      246  |   -1.91 2959 |   -0.81 2401 |  -22.06 2907 |  Penn St.
2880  Lihi Azouri               =  -2.72      211  |   -0.46 1999 |   -2.26 3099 |  -19.23 2801 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Kara Bartels              =  -2.72      235  |   -2.33 3084 |   -0.39 2011 |  -26.21 3033 |  Central Mich.
2882  Taziya Harris             =  -2.72      194  |   -1.40 2714 |   -1.32 2773 |  -26.29 3035 |  Alabama A&M
2883  London Gamble             =  -2.73      251  |   -1.94 2973 |   -0.79 2386 |  -19.62 2823 |  UC Riverside
2884  Aaliyah Broadus           =  -2.73      175  |   -1.69 2857 |   -1.04 2609 |  -10.66 2354 |  Wichita St.
2885  Leah Middleton            =  -2.75      442  |   -1.04 2472 |   -1.71 2934 |  -10.33 2335 |  NIU
2886  Raven LeXander            =  -2.75      183  |   -2.01 3004 |   -0.74 2336 |  -22.05 2906 |  Stetson
2887  Bella Edwards             =  -2.75      115  |   -1.01 2448 |   -1.75 2947 |  -20.44 2853 |  Kansas City
2888  Cassidy Gladney           =  -2.76      253  |   -1.17 2573 |   -1.59 2892 |  -19.29 2808 |  Jackson St.
2889  Krystal Haddock           =  -2.77      227  |   -1.95 2978 |   -0.82 2415 |  -22.32 2918 |  Presbyterian
2890  Anaja Hall                =  -2.78      118  |   -2.06 3017 |   -0.72 2306 |  -47.31 3202 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Shaniyah McCarthy         =  -2.78      152  |   -0.60 2119 |   -2.19 3074 |  -27.33 3063 |  Florida A&M
2892  Naima Diawara             =  -2.79      309  |   -1.19 2586 |   -1.60 2896 |   -9.92 2297 |  Detroit Mercy
2893  Zala Srot                 =  -2.79      239  |   -1.55 2781 |   -1.24 2730 |   -9.02 2246 |  Fordham
2894  Mya Mayberry              =  -2.80      133  |   -1.28 2643 |   -1.52 2867 |  -21.23 2877 |  North Florida
2895  Liana Salamone            =  -2.80      343  |   -1.68 2852 |   -1.12 2656 |  -16.99 2704 |  Central Conn. St.
2896  Sydney Pettis             =  -2.81      120  |   -1.75 2898 |   -1.05 2614 |  -41.94 3192 |  Texas Southern
2897  Tocarra Johnson           =  -2.81      146  |   -1.98 2990 |   -0.82 2419 |  -16.70 2688 |  Winthrop
2898  Breayah Jefferson         =  -2.82      163  |   -1.36 2686 |   -1.46 2837 |  -30.03 3104 |  Morehead St.
2899  Kambili Nelson            =  -2.82      168  |   -1.50 2758 |   -1.33 2775 |  -27.92 3073 |  Mississippi Val.
2900  Jasmine Felton            =  -2.82      459  |   -0.83 2317 |   -1.99 3022 |  -16.77 2692 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Lila Posthuma             =  -2.83      275  |   -0.60 2123 |   -2.23 3087 |   -9.75 2288 |  Bradley
2902  Jadaya Branch             =  -2.83      367  |   -1.17 2568 |   -1.66 2916 |  -23.84 2968 |  LSU New Orleans
2903  Aaliyah Baldwin           =  -2.83      350  |   -2.07 3020 |   -0.76 2354 |  -18.00 2745 |  Georgia St.
2904  Ebony Taylor-Smith        =  -2.84      269  |   -0.59 2113 |   -2.25 3096 |  -19.91 2837 |  Long Beach St.
2905  Lillian Merow             =  -2.84      145  |   -0.62 2145 |   -2.22 3085 |  -30.60 3109 |  Southeastern La.
2906  Dariasia Pitts            =  -2.84      231  |   -2.36 3094 |   -0.49 2105 |  -19.95 2839 |  UNC Asheville
2907  Jahzara Leamon            =  -2.85      146  |   -1.82 2929 |   -1.02 2601 |  -36.26 3157 |  Morgan St.
2908  Aloni Oliver              =  -2.86      159  |   -0.63 2146 |   -2.23 3089 |  -24.62 2990 |  CSU Bakersfield
2909  Carlota Rey Martinez      =  -2.86      156  |   -1.91 2961 |   -0.95 2531 |  -15.21 2620 |  Bradley
2910  Jolie Mantz               =  -2.87      232  |   -2.47 3119 |   -0.40 2013 |  -20.40 2851 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Haley Poser               =  -2.87      285  |   -1.09 2514 |   -1.78 2958 |  -16.23 2667 |  Lafayette
2912  Anja Bukvic               =  -2.87      171  |   -1.03 2468 |   -1.84 2982 |  -10.55 2349 |  Northeastern
2913  Corynne Hauser            =  -2.87      156  |   -1.05 2481 |   -1.83 2976 |  -18.63 2772 |  Kent St.
2914  Peyton Wohlford           =  -2.88      179  |   -1.36 2688 |   -1.51 2863 |  -22.25 2916 |  Wyoming
2915  Aretha Linger             =  -2.88      275  |   -1.34 2677 |   -1.54 2869 |  -20.81 2864 |  Presbyterian
2916  Hailey Buckman            =  -2.89      376  |   -0.83 2313 |   -2.06 3043 |  -20.54 2856 |  Southeast Mo. St.
2917  Lily Ba                   =  -2.90      108  |   -1.74 2894 |   -1.15 2676 |  -21.30 2880 |  Wichita St.
2918  Amber Howard              =  -2.90      255  |   -1.31 2653 |   -1.59 2894 |  -23.18 2941 |  Coppin St.
2919  Ebere Egbirika            =  -2.90      191  |   -1.69 2858 |   -1.21 2713 |  -25.69 3021 |  Saint Peter's
2920  Mireia Jurado             =  -2.91      234  |   -1.20 2597 |   -1.71 2931 |  -14.67 2597 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Grace Lanier              =  -2.92      425  |   -1.01 2447 |   -1.91 3003 |  -16.75 2689 |  Georgia St.
2922  Londyn Walker             =  -2.93      276  |   -2.49 3125 |   -0.44 2060 |  -17.15 2713 |  Alabama St.
2923  Oliwia Pelka              =  -2.94      302  |   -1.04 2480 |   -1.89 2996 |  -15.75 2641 |  Eastern Mich.
2924  Jayla Koser               =  -2.95      316  |   -2.17 3050 |   -0.78 2374 |  -24.53 2986 |  Mount St. Mary's
2925  Dallas Pierce             =  -2.95      106  |   -1.94 2971 |   -1.01 2585 |  -33.41 3139 |  Delaware St.
2926  Emilie Sorensen           =  -2.95      383  |   -1.98 2989 |   -0.97 2548 |  -11.17 2405 |  NIU
2927  Kendal Moxey              =  -2.95      311  |   -0.55 2085 |   -2.40 3118 |  -19.75 2830 |  Le Moyne
2928  Keanna Coburn             =  -2.95      176  |   -1.68 2846 |   -1.28 2751 |  -28.58 3084 |  Mississippi Val.
2929  Dekyra Mitchell           =  -2.96      189  |   -1.16 2567 |   -1.79 2961 |  -39.93 3187 |  Alcorn
2930  Da'Naya Ross              =  -2.96      389  |   -0.07 1618 |   -2.89 3176 |  -24.37 2983 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Morgan Boyd               =  -2.96      166  |   -0.24 1793 |   -2.72 3161 |  -21.96 2901 |  McNeese
2932  Caroline Eaglin           =  -2.97      225  |   -2.07 3019 |   -0.90 2496 |  -26.46 3044 |  Northern Ky.
2933  Gianna Ericksen           =  -2.97      253  |   -1.72 2879 |   -1.25 2740 |  -29.74 3101 |  LSU New Orleans
2934  Nyah Hardy                =  -2.97      167  |   -1.98 2985 |   -0.99 2569 |  -24.59 2989 |  Eastern Ill.
2935  Ruzgar Christina Boyle    =  -2.98      136  |   -2.13 3038 |   -0.85 2450 |  -18.53 2762 |  Manhattan
2936  Raegan Starks             =  -2.98      318  |   -1.44 2730 |   -1.54 2872 |  -18.58 2767 |  Tennessee St.
2937  Alecia Doyle              =  -2.98      267  |   -2.11 3035 |   -0.87 2470 |  -12.53 2483 |  NIU
2938  Alexis Swillis            =  -2.98      340  |   -1.47 2746 |   -1.51 2862 |  -13.31 2523 |  Nevada
2939  Mikayla Taborn            =  -2.98      188  |   -2.23 3063 |   -0.76 2353 |  -22.38 2919 |  Campbell
2940  Ashley Buragas            =  -2.99      309  |   -2.01 3005 |   -0.98 2558 |  -18.95 2789 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Armanda Sindalawa         =  -3.00      280  |   -2.09 3027 |   -0.90 2501 |   -8.32 2208 |  UTEP
2942  Braelynn Barnett          =  -3.01      140  |   -1.79 2920 |   -1.21 2710 |  -12.75 2498 |  San Diego
2943  Giselle Dogan             =  -3.01      142  |   -1.19 2594 |   -1.81 2971 |  -19.36 2813 |  SIUE
2944  Nikki Stanic              =  -3.01      227  |   -1.16 2566 |   -1.85 2984 |  -17.59 2726 |  Houston Christian
2945  Kaelyn Flowers            =  -3.01      326  |   -1.02 2464 |   -1.99 3020 |  -15.12 2616 |  Kennesaw St.
2946  Lily Espelet              =  -3.03      310  |   -0.88 2353 |   -2.14 3058 |  -18.99 2791 |  UT Martin
2947  Dessirae Ulmer            =  -3.03      136  |   -1.51 2765 |   -1.52 2866 |  -29.59 3099 |  Cal Poly
2948  Mercy Lasu                =  -3.03      123  |   -1.93 2967 |   -1.10 2646 |  -38.85 3183 |  Morgan St.
2949  Kendall Dykstra           =  -3.03      234  |   -0.82 2307 |   -2.21 3083 |  -19.31 2811 |  Utah Tech
2950  Mariah Jones              =  -3.03      183  |   -1.13 2551 |   -1.90 2998 |  -31.75 3125 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Selenay Tanik             =  -3.04      354  |   -0.87 2342 |   -2.17 3071 |  -23.25 2944 |  Charleston So.
2952  Allia von Schlegell       =  -3.04      410  |   -0.95 2408 |   -2.09 3046 |  -13.31 2524 |  Valparaiso
2953  Indiya Bowen              =  -3.04      369  |   -1.18 2576 |   -1.86 2988 |  -17.53 2725 |  Ark.-Pine Bluff
2954  Regan Juenemann           =  -3.04      104  |   -1.90 2955 |   -1.15 2673 |  -30.20 3106 |  Omaha
2955  Noemi Arvai               =  -3.05      297  |   -1.63 2814 |   -1.42 2817 |  -22.43 2923 |  Long Beach St.
2956  Kayla Hopson              =  -3.05      298  |   -1.31 2654 |   -1.74 2944 |  -12.84 2503 |  Quinnipiac
2957  Kristen Kelly             =  -3.05      382  |   -1.47 2744 |   -1.58 2889 |  -22.20 2912 |  Merrimack
2958  Tyler Jones               =  -3.06      246  |   -1.46 2741 |   -1.59 2895 |  -25.56 3019 |  UT Martin
2959  Erin Henry                =  -3.07      314  |   -2.09 3026 |   -0.98 2556 |  -16.28 2668 |  ULM
2960  Yazmin Edwards            =  -3.07      174  |   -2.70 3151 |   -0.37 1992 |  -13.50 2530 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Olivia Smith              =  -3.08      422  |   -0.80 2291 |   -2.27 3102 |  -18.56 2765 |  UT Martin
2962  Solene Jackson            =  -3.08      177  |   -2.02 3006 |   -1.06 2619 |  -16.61 2686 |  Jacksonville St.
2963  Camryn Golston            =  -3.08      321  |   -0.55 2086 |   -2.53 3134 |  -19.30 2810 |  South Alabama
2964  Jamaria Freeman           =  -3.10      323  |   -2.29 3079 |   -0.80 2398 |  -17.73 2732 |  UNC Asheville
2965  Sara Basaran              =  -3.10      325  |   -1.31 2658 |   -1.79 2960 |  -24.89 3000 |  Northern Ky.
2966  Lakresha Edwards          =  -3.11      376  |   -2.20 3058 |   -0.92 2512 |   -3.00 1773 |  Fordham
2967  Simone Lewis              =  -3.11      161  |   -2.45 3117 |   -0.66 2258 |  -18.75 2784 |  Holy Cross
2968  Molly Masingale           =  -3.11      287  |   -1.77 2908 |   -1.34 2783 |  -14.10 2559 |  Wofford
2969  Asia Keels                =  -3.13      327  |   -1.82 2931 |   -1.30 2766 |  -21.49 2887 |  Norfolk St.
2970  Kailey Kalet              =  -3.13      213  |   -1.02 2455 |   -2.11 3048 |  -14.26 2568 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Abby Price                =  -3.13      249  |   -1.70 2865 |   -1.43 2821 |  -19.88 2835 |  Maine
2972  Keelie Kronberger         =  -3.13      289  |   -0.99 2432 |   -2.14 3054 |  -17.50 2723 |  Oral Roberts
2973  Eli Clark                 =  -3.15      367  |   -1.70 2866 |   -1.45 2834 |  -18.63 2771 |  Le Moyne
2974  Sophia Georgiades         =  -3.15      349  |   -1.71 2872 |   -1.44 2829 |  -10.35 2338 |  Boston U.
2975  Elena Bertrand            =  -3.16      206  |   -2.42 3112 |   -0.74 2328 |  -18.21 2752 |  Lipscomb
2976  Aunyai' Deere             =  -3.16      304  |   -1.23 2613 |   -1.93 3007 |  -23.77 2963 |  Chicago St.
2977  Eryn McKinzie             =  -3.16      288  |   -1.69 2856 |   -1.48 2847 |  -24.20 2981 |  Southeastern La.
2978  Alexiz Graise             =  -3.17      106  |   -2.38 3099 |   -0.79 2388 |  -38.52 3179 |  Morgan St.
2979  Amaya Shaw                =  -3.17      253  |   -1.36 2687 |   -1.81 2966 |  -21.29 2879 |  UNC Asheville
2980  Yar Manyiel               =  -3.17      179  |   -2.67 3146 |   -0.50 2120 |  -24.15 2976 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Merit Innocent            =  -3.18      348  |   -1.26 2636 |   -1.91 3002 |  -26.88 3052 |  Morgan St.
2982  Lanae Riley               =  -3.18      330  |   -0.65 2162 |   -2.53 3135 |  -22.23 2914 |  Morehead St.
2983  Shania Nichols            =  -3.18      182  |   -1.34 2675 |   -1.84 2983 |  -18.65 2775 |  Kennesaw St.
2984  Maya McCorkle             =  -3.19      371  |   -2.38 3100 |   -0.81 2406 |  -26.90 3056 |  Delaware St.
2985  Madison Bush-Lewis        =  -3.19      348  |   -3.49 3199 |   +0.31 1292 |  -10.71 2356 |  Winthrop
2986  Sydney Thomas             =  -3.19      100  |   -0.92 2372 |   -2.28 3103 |  -43.79 3200 |  Prairie View
2987  Daniella Matus            =  -3.20      165  |   -1.15 2563 |   -2.04 3036 |  -17.90 2743 |  Delaware
2988  Stella Sgro               =  -3.20      151  |   -2.13 3041 |   -1.07 2624 |  -38.35 3178 |  Wagner
2989  Nicora Patrick            =  -3.20      164  |   -1.79 2917 |   -1.41 2813 |  -23.89 2970 |  Central Conn. St.
2990  Paula Acin                =  -3.20      168  |   -3.05 3179 |   -0.15 1785 |  -11.62 2434 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Kaylynn Janes             =  -3.21      191  |   -3.00 3175 |   -0.20 1843 |  -19.82 2833 |  UNI
2992  Kayla Sullivan            =  -3.21      149  |   -1.47 2743 |   -1.74 2946 |  -23.98 2972 |  Kennesaw St.
2993  Aliza Murray              =  -3.21      156  |   -2.42 3109 |   -0.79 2387 |  -30.31 3108 |  UMES
2994  Ella Pelletier            =  -3.23      347  |   -1.28 2644 |   -1.95 3010 |  -23.91 2971 |  Stonehill
2995  Reese Roggenburk          =  -3.23      249  |   -2.36 3095 |   -0.88 2476 |  -26.13 3028 |  Stonehill
2996  Ella Wedin                =  -3.24      204  |   -1.79 2918 |   -1.45 2833 |  -22.49 2926 |  Saint Mary's (CA)
2997  Natalie Barnes            =  -3.24      246  |   -1.64 2824 |   -1.61 2899 |  -16.76 2690 |  Samford
2998  JADORE.HAYES.HAYES        =  -3.28      319  |   -1.08 2510 |   -2.20 3080 |  -14.73 2601 |  South Carolina St.
2999  Olivia Alvarez            =  -3.29      421  |   -2.01 3003 |   -1.28 2753 |  -13.79 2545 |  Maine
3000  Iva Medugorac             =  -3.29      367  |   -1.80 2922 |   -1.49 2852 |  -24.06 2974 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kate Allard               =  -3.30      375  |   -0.54 2075 |   -2.76 3166 |   -9.91 2296 |  Boston U.
3002  Aliyah Collins            =  -3.30      361  |   -1.02 2454 |   -2.29 3105 |  -21.84 2900 |  Southeastern La.
3003  Jailynn Clayton           =  -3.31      288  |   -2.62 3142 |   -0.68 2278 |  -23.81 2964 |  UMES
3004  Neta Mayshar              =  -3.31      121  |   -1.85 2939 |   -1.47 2842 |  -16.54 2678 |  Vermont
3005  Laila Hankerson           =  -3.32      241  |   -2.12 3037 |   -1.20 2705 |  -16.46 2674 |  Colgate
3006  Naiya Carney              =  -3.32      248  |   -3.24 3190 |   -0.09 1728 |  -22.94 2938 |  A&M-Corpus Christi
3007  Zaria Hurston             =  -3.33      246  |   -2.21 3059 |   -1.12 2657 |  -38.97 3184 |  Southern U.
3008  Kenadi Banks              =  -3.33      138  |   -1.34 2679 |   -1.99 3021 |  -42.88 3194 |  N.C. Central
3009  Molly Corcoran            =  -3.33      114  |   -0.85 2327 |   -2.49 3130 |  -25.28 3006 |  Colgate
3010  Julieta Ceja              =  -3.34      411  |   -3.55 3201 |   +0.21 1404 |  -17.72 2731 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Janiya Murphy             =  -3.34      181  |   -1.89 2953 |   -1.45 2830 |  -34.15 3147 |  Prairie View
3012  Joy Osigwe                =  -3.36      135  |   -1.19 2592 |   -2.17 3067 |  -20.97 2869 |  Fordham
3013  Clara Glad                =  -3.36      442  |   -1.99 2995 |   -1.37 2798 |  -19.25 2804 |  Eastern Ill.
3014  Karmen McDuffie           =  -3.37      105  |   -1.71 2870 |   -1.66 2917 |  -40.83 3190 |  Mount St. Mary's
3015  Laynee Torres-Kahapea     =  -3.38      345  |   -1.35 2681 |   -2.02 3031 |  -21.80 2896 |  Portland St.
3016  Lenora Nkangwen           =  -3.39      196  |   -2.59 3135 |   -0.80 2393 |  -30.70 3110 |  Mount St. Mary's
3017  Praise Matthews           =  -3.40      147  |   -2.40 3104 |   -1.00 2576 |  -28.56 3082 |  Le Moyne
3018  Hillary Offing            =  -3.40      181  |   -1.58 2790 |   -1.82 2973 |  -19.96 2840 |  Valparaiso
3019  Bailey Burns              =  -3.40      190  |   -2.42 3107 |   -0.99 2561 |  -43.61 3199 |  Texas Southern
3020  Kendal Robinson           =  -3.40      200  |   -1.50 2757 |   -1.91 3000 |  -10.34 2337 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Kennedy Coles             =  -3.41      188  |   -1.85 2938 |   -1.57 2879 |  -28.39 3081 |  Niagara
3022  Makayla Legette           =  -3.42      329  |   -2.47 3120 |   -0.95 2529 |  -21.11 2874 |  Gardner-Webb
3023  Corniya Clay              =  -3.42      253  |   -1.73 2885 |   -1.70 2927 |  -14.84 2607 |  Canisius
3024  Katie Leonard             =  -3.43      259  |   -1.62 2810 |   -1.81 2968 |  -14.54 2584 |  Cornell
3025  Natalie Huff              =  -3.43      315  |   -1.28 2642 |   -2.15 3060 |  -23.21 2942 |  Southeastern La.
3026  Emma Dasovich             =  -3.44      268  |   -1.64 2827 |   -1.80 2962 |  -24.17 2978 |  Northern Ariz.
3027  Chloe Sisco               =  -3.45      214  |   -2.42 3111 |   -1.02 2600 |  -27.57 3071 |  Chicago St.
3028  Nyaluak Dak               =  -3.46      194  |   -1.23 2610 |   -2.23 3090 |  -22.61 2929 |  Omaha
3029  Phoena Dadson             =  -3.47      124  |   -2.00 2998 |   -1.47 2845 |  -35.07 3153 |  Stonehill
3030  Ahmani Klabunde           =  -3.49      271  |   -0.76 2253 |   -2.73 3163 |  -14.53 2583 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Annika Corcoran           =  -3.50      193  |   -2.76 3158 |   -0.74 2337 |  -13.74 2543 |  Cleveland St.
3032  Nahia Esnaola             =  -3.51      193  |   -1.64 2822 |   -1.87 2991 |  -36.54 3163 |  Wagner
3033  Megan Sias                =  -3.51      269  |   -1.29 2649 |   -2.22 3086 |  -29.57 3098 |  Stonehill
3034  Mimi Lazarevic            =  -3.51      143  |   -0.47 2008 |   -3.05 3188 |  -28.61 3086 |  UT Martin
3035  Sophie Chard Peloquin     =  -3.52      123  |   -0.93 2387 |   -2.59 3145 |  -32.89 3133 |  UT Martin
3036  Kayla Martin              =  -3.52      273  |   -2.80 3160 |   -0.72 2307 |  -22.77 2934 |  Gardner-Webb
3037  Nina Višnjevac            =  -3.52      212  |   -0.38 1930 |   -3.15 3190 |  -19.26 2805 |  American
3038  Ava Smith                 =  -3.53      302  |   -1.75 2897 |   -1.78 2957 |  -17.60 2727 |  Utah Tech
3039  Julia Webster             =  -3.53      269  |   -2.29 3080 |   -1.24 2726 |  -27.09 3059 |  Stonehill
3040  Zoe Newland               =  -3.53      320  |   -1.88 2948 |   -1.65 2911 |  -22.25 2917 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Maren McKenna             =  -3.54      119  |   -2.17 3051 |   -1.38 2801 |  -21.81 2898 |  Utah Valley
3042  Jade Brown                =  -3.55      245  |   -3.25 3192 |   -0.29 1921 |  -19.67 2825 |  Omaha
3043  Taylor Donaldson          =  -3.55      309  |   -1.38 2700 |   -2.17 3069 |  -20.62 2858 |  Wyoming
3044  Ella Meabon               =  -3.56      307  |   -2.39 3102 |   -1.17 2691 |  -14.48 2579 |  Colgate
3045  Lena Most                 =  -3.57      122  |   -0.70 2205 |   -2.87 3173 |  -31.12 3114 |  Cal Poly
3046  Rylan Buschell            =  -3.57      257  |   -2.97 3172 |   -0.60 2204 |  -28.56 3083 |  Central Mich.
3047  Marianah Achol            =  -3.57      266  |   -1.92 2962 |   -1.66 2914 |  -37.53 3171 |  Texas Southern
3048  Amy Pateman               =  -3.59      124  |   -1.74 2888 |   -1.85 2986 |  -30.87 3111 |  UC Riverside
3049  Izabella Asp              =  -3.59      173  |   -0.95 2405 |   -2.64 3156 |  -14.69 2599 |  UMass Lowell
3050  Cadence Johnson           =  -3.59      159  |   -2.43 3113 |   -1.16 2683 |  -21.73 2894 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Payton Miller             =  -3.60      357  |   -2.11 3032 |   -1.49 2854 |  -19.12 2799 |  Northwestern St.
3052  Talia Harris              =  -3.62      312  |   -1.19 2587 |   -2.43 3126 |  -21.08 2873 |  Kent St.
3053  Triniti Ralston           =  -3.62      285  |   -2.34 3090 |   -1.28 2756 |  -26.61 3046 |  Bellarmine
3054  Janae Tyler               =  -3.62      177  |   -1.58 2792 |   -2.04 3035 |  -27.97 3074 |  Kent St.
3055  Katarina Veljovic         =  -3.63      274  |   -1.95 2977 |   -1.68 2920 |  -26.71 3047 |  Niagara
3056  Danaeja Romero- Ah Sam    =  -3.63      286  |   -1.32 2665 |   -2.31 3109 |  -24.57 2987 |  Georgia St.
3057  Dezuray McGill            =  -3.63      225  |   -2.26 3070 |   -1.38 2803 |  -16.05 2653 |  North Florida
3058  Caitlin Lord              =  -3.65      107  |   -2.19 3055 |   -1.46 2839 |  -37.09 3169 |  A&M-Corpus Christi
3059  Kailyn Berry              =  -3.66      279  |   -1.63 2819 |   -2.03 3032 |  -22.64 2931 |  Long Beach St.
3060  Kristen Johnson           =  -3.67      236  |   -1.59 2796 |   -2.08 3045 |  -22.70 2932 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Vanessa Wimberly          =  -3.67      294  |   -1.98 2991 |   -1.68 2923 |  -23.82 2965 |  Alabama A&M
3062  Breana Delaney            =  -3.67      284  |   -2.16 3046 |   -1.51 2861 |  -26.86 3051 |  Stonehill
3063  Sidney Skrobot            =  -3.67      147  |   -3.15 3186 |   -0.52 2140 |  -26.19 3032 |  Western Ill.
3064  Faye Williams             =  -3.68      253  |   -2.60 3138 |   -1.08 2630 |  -26.13 3029 |  Southeast Mo. St.
3065  Janessa Williams          =  -3.69      342  |   -1.74 2887 |   -1.96 3012 |  -17.12 2711 |  LIU
3066  Michaela Bogans           =  -3.70      327  |   -3.22 3188 |   -0.48 2096 |  -34.36 3151 |  Texas Southern
3067  Ixana Winters             =  -3.70      390  |   -1.64 2823 |   -2.06 3042 |  -25.56 3018 |  Mississippi Val.
3068  Jaida Helm                =  -3.72      281  |   -1.19 2589 |   -2.54 3137 |  -30.26 3107 |  Delaware St.
3069  Sierra Chambers           =  -3.72      385  |   -1.84 2936 |   -1.88 2993 |  -12.07 2461 |  Nevada
3070  DeAvion Wilson            =  -3.73      343  |   -1.76 2904 |   -1.96 3015 |  -33.50 3140 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Sophia Zufelt             =  -3.73      287  |   -1.56 2784 |   -2.17 3070 |  -18.81 2786 |  Utah Tech
3072  Alana Shields             =  -3.75      199  |   -1.69 2860 |   -2.06 3041 |  -37.70 3175 |  Prairie View
3073  Asia Wilson               =  -3.76      325  |   -1.24 2619 |   -2.52 3133 |  -14.47 2578 |  Buffalo
3074  Lauren Nelson             =  -3.76      222  |   -1.74 2895 |   -2.02 3027 |  -42.59 3193 |  Alcorn
3075  Demya Porter              =  -3.76      219  |   -2.26 3073 |   -1.50 2859 |  -37.61 3174 |  Southern U.
3076  Briana Young              =  -3.76      198  |   -2.22 3062 |   -1.54 2870 |  -19.07 2795 |  Buffalo
3077  Payton Futch              =  -3.77      188  |   -2.28 3076 |   -1.49 2855 |  -23.57 2953 |  Little Rock
3078  Mackenzie Joseph          =  -3.79      169  |   -2.09 3028 |   -1.69 2925 |  -34.22 3150 |  LSU New Orleans
3079  TRINITY.BUTLER            =  -3.79      272  |   -2.23 3064 |   -1.56 2876 |  -16.04 2652 |  South Carolina St.
3080  Laura Ring                =  -3.79      258  |   -1.67 2845 |   -2.12 3050 |  -13.72 2542 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Princess Anderson         =  -3.79      346  |   -2.15 3043 |   -1.64 2909 |  -27.51 3067 |  Grambling
3082  Sophia Ross               =  -3.79      146  |   -2.58 3133 |   -1.22 2715 |  -27.83 3072 |  UNC Asheville
3083  Gaia Castelli             =  -3.83      261  |   -1.68 2848 |   -2.15 3061 |  -27.47 3066 |  Northern Ky.
3084  Persais Williams          =  -3.83      235  |   -2.45 3116 |   -1.38 2800 |  -25.09 3004 |  Florida A&M
3085  Maja Dilen                =  -3.84      240  |   -1.58 2795 |   -2.26 3097 |  -24.67 2993 |  Wright St.
3086  Nihoa Dunn                =  -3.85      314  |   -0.65 2169 |   -3.19 3192 |  -23.82 2967 |  Portland St.
3087  Kati Ollilainen           =  -3.87      346  |   -3.13 3184 |   -0.74 2339 |  -19.23 2802 |  Wyoming
3088  Sarah Hurley              =  -3.87      251  |   -1.68 2851 |   -2.19 3075 |  -13.69 2538 |  Cleveland St.
3089  Kiyla Fowler              =  -3.88      224  |   -1.52 2768 |   -2.36 3115 |  -28.61 3085 |  Mount St. Mary's
3090  Noelle Hubert             =  -3.89      364  |   -2.45 3115 |   -1.44 2822 |  -25.62 3020 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Lucia Chico Fernandez     =  -3.91      128  |   -1.72 2883 |   -2.19 3076 |  -36.46 3159 |  Long Beach St.
3092  Amira Ofunniyin           =  -3.91      207  |   -2.46 3118 |   -1.45 2832 |  -25.82 3023 |  Gardner-Webb
3093  Lamaria Estridge          =  -3.91      245  |   -1.32 2667 |   -2.59 3146 |  -23.73 2962 |  Saint Peter's
3094  Jade Campbell             =  -3.92      146  |   -1.99 2992 |   -1.93 3008 |  -38.78 3182 |  Niagara
3095  Aaliyah Youngblood        =  -3.95      390  |   -0.28 1828 |   -3.67 3205 |   -8.70 2228 |  Indiana St.
3096  Favour Anyaele            =  -3.95      282  |   -3.34 3195 |   -0.61 2216 |  -22.73 2933 |  Stetson
3097  Bray'ana Miles            =  -3.96      495  |   -2.53 3128 |   -1.43 2820 |  -23.53 2951 |  Coppin St.
3098  Blessing Teamer           =  -3.99      162  |   -2.42 3110 |   -1.57 2883 |  -33.20 3134 |  Little Rock
3099  Mia Smith                 =  -4.01      175  |   -1.89 2951 |   -2.12 3052 |  -28.06 3076 |  Lipscomb
3100  Taryn Thompson            =  -4.02      210  |   -2.68 3148 |   -1.34 2781 |  -27.06 3058 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Terren Coffil             =  -4.02      359  |   -1.23 2611 |   -2.80 3171 |  -20.33 2849 |  South Alabama
3102  Dejah Morris              =  -4.03      219  |   -1.88 2950 |   -2.15 3063 |  -37.58 3172 |  Texas Southern
3103  Tacko Sy                  =  -4.05      144  |   -1.87 2946 |   -2.18 3073 |  -40.56 3188 |  Bellarmine
3104  Marina Artero             =  -4.05      436  |   -2.70 3152 |   -1.34 2784 |  -23.67 2960 |  Evansville
3105  Leigha Acoff              =  -4.05      211  |   -1.65 2831 |   -2.40 3119 |  -33.23 3135 |  Bellarmine
3106  Jordan Jackson            =  -4.06      384  |   -0.56 2093 |   -3.50 3202 |  -18.02 2747 |  Houston Christian
3107  Jamie Kent                =  -4.08      374  |   -1.65 2833 |   -2.43 3123 |  -23.34 2947 |  Merrimack
3108  Madison Holden            =  -4.08      350  |   -0.75 2246 |   -3.33 3198 |  -26.03 3025 |  Grambling
3109  Samari Taylor             =  -4.10      372  |   -1.85 2942 |   -2.24 3095 |  -27.02 3057 |  Coppin St.
3110  Mazzy O'Brien             =  -4.10      213  |   -2.82 3163 |   -1.28 2757 |  -29.11 3092 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Tajenae Gooden            =  -4.12      350  |   -0.48 2021 |   -3.64 3204 |  -31.17 3115 |  LSU New Orleans
3112  Violeta Rojas             =  -4.14      279  |   -2.31 3082 |   -1.84 2980 |  -27.13 3061 |  Niagara
3113  Rosie Akot                =  -4.15      164  |   -3.23 3189 |   -0.92 2511 |  -31.66 3123 |  Long Beach St.
3114  Addison Melton            =  -4.16      365  |   -1.38 2703 |   -2.78 3167 |  -20.69 2862 |  Tennessee St.
3115  Leekaya Burke Perryman    =  -4.16      137  |   -1.62 2812 |   -2.53 3136 |  -35.36 3154 |  Omaha
3116  Micah Cooper              =  -4.16      240  |   -1.12 2538 |   -3.04 3186 |  -32.71 3132 |  Southeastern La.
3117  Sana'a Garrett            =  -4.16      305  |   -1.74 2893 |   -2.42 3121 |  -24.65 2992 |  Norfolk St.
3118  Annarose Tyre             =  -4.17      400  |   -1.00 2437 |   -3.17 3191 |  -15.07 2614 |  West Florida
3119  LaNicia Parker            =  -4.18      326  |   -1.80 2923 |   -2.37 3117 |  -20.97 2870 |  UNC Asheville
3120  Keona McGee               =  -4.19      383  |   -1.57 2785 |   -2.63 3151 |  -25.44 3012 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Alana Powell              =  -4.22      398  |   -2.65 3144 |   -1.57 2881 |  -23.82 2966 |  Mount St. Mary's
3122  Mariam Alowonle           =  -4.22      159  |   -2.08 3025 |   -2.14 3055 |  -43.38 3198 |  Grambling
3123  Becca Milon               =  -4.26      288  |   -2.06 3018 |   -2.20 3078 |  -23.39 2949 |  Northwestern St.
3124  Sylia Vigka               =  -4.26      105  |   -2.12 3036 |   -2.15 3059 |  -50.18 3205 |  Wagner
3125  Jaela Smith               =  -4.27      233  |   -2.33 3088 |   -1.93 3006 |  -42.92 3195 |  Alcorn
3126  Gabrielle Edo             =  -4.27      241  |   -2.81 3162 |   -1.46 2835 |  -33.97 3146 |  LSU New Orleans
3127  Layla Mapp                =  -4.28      125  |   -1.72 2881 |   -2.56 3141 |  -46.11 3201 |  Wagner
3128  Coumba Keita              =  -4.29      224  |   -3.69 3204 |   -0.60 2207 |  -31.63 3122 |  Bellarmine
3129  Shiriah Harris            =  -4.33      227  |   -2.75 3155 |   -1.58 2887 |  -26.40 3038 |  Gardner-Webb
3130  Jazlyn Johnson            =  -4.36      127  |   -1.74 2892 |   -2.61 3149 |  -49.86 3204 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Nseije Ortiz              =  -4.36      276  |   -3.08 3182 |   -1.28 2754 |  -20.88 2866 |  CSU Bakersfield
3132  Johari Hall               =  -4.37      156  |   -1.58 2791 |   -2.79 3170 |  -31.53 3120 |  Lafayette
3133  Zara Sestan               =  -4.38      403  |   -3.59 3202 |   -0.79 2384 |  -26.37 3037 |  Charleston So.
3134  Sille-Liis Mölder         =  -4.40      253  |   -2.26 3071 |   -2.14 3056 |  -23.73 2961 |  A&M-Corpus Christi
3135  Abigail Shoff             =  -4.42      332  |   -2.21 3061 |   -2.21 3084 |  -20.30 2848 |  Saint Mary's (CA)
3136  CHASE.THOMAS              =  -4.43      534  |   -2.33 3087 |   -2.09 3047 |  -12.59 2486 |  South Carolina St.
3137  Dacarra Ward              =  -4.45      278  |   -2.11 3034 |   -2.34 3112 |  -25.29 3007 |  Southeast Mo. St.
3138  Jah'Nae Stevens           =  -4.45      145  |   -1.82 2930 |   -2.63 3152 |  -32.53 3130 |  Central Conn. St.
3139  Avani Tella               =  -4.45      247  |   -3.55 3200 |   -0.91 2502 |  -12.50 2481 |  Mercer
3140  Rhian Comery              =  -4.46      401  |   -0.28 1838 |   -4.18 3210 |  -27.12 3060 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Jada Landers              =  -4.46      208  |   -2.86 3164 |   -1.59 2893 |  -38.76 3181 |  Texas Southern
3142  Chrishunti Walker         =  -4.46      139  |   -2.71 3153 |   -1.76 2949 |  -52.31 3209 |  Alcorn
3143  Jordan Brooks             =  -4.51      225  |   -2.50 3126 |   -2.01 3025 |  -26.90 3055 |  Gardner-Webb
3144  Olivia Borsutzki          =  -4.51      294  |   -2.78 3159 |   -1.74 2941 |  -28.11 3079 |  Merrimack
3145  Dzenifera Rieksta         =  -4.53      244  |   -2.11 3033 |   -2.42 3122 |  -31.75 3124 |  Northern Ky.
3146  Courtney Swider           =  -4.57      179  |   -2.14 3042 |   -2.43 3125 |  -25.50 3013 |  Wofford
3147  Agatha Agba               =  -4.58      191  |   -2.42 3108 |   -2.17 3066 |  -39.66 3185 |  Wagner
3148  Valentina Vrcan           =  -4.59      323  |   -2.03 3009 |   -2.56 3140 |  -20.82 2865 |  Central Conn. St.
3149  Alaina Nettles            =  -4.65      133  |   -1.78 2912 |   -2.86 3172 |  -43.23 3196 |  Charleston So.
3150  Talia Zurinskas           =  -4.65      118  |   -1.86 2944 |   -2.79 3169 |  -36.62 3164 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Genesis Schneeberg        =  -4.65      303  |   -2.29 3078 |   -2.36 3116 |  -23.60 2955 |  Campbell
3152  Amanda Baumgarte          =  -4.66      326  |   -2.69 3150 |   -1.97 3017 |  -14.54 2585 |  Manhattan
3153  Eboni Clay                =  -4.66      444  |   -3.67 3203 |   -0.99 2568 |  -27.34 3064 |  N.C. Central
3154  Sophie Locatelli          =  -4.67      415  |   -2.96 3171 |   -1.71 2930 |  -20.16 2843 |  Stetson
3155  Zainab Olalekan           =  -4.67      192  |   -1.79 2914 |   -2.88 3174 |  -19.23 2803 |  UTEP
3156  Taylor Crawford           =  -4.67      150  |   -1.71 2874 |   -2.96 3180 |  -37.61 3173 |  Mississippi Val.
3157  Asha Walker               =  -4.67      172  |   -2.55 3130 |   -2.13 3053 |  -31.86 3127 |  A&M-Corpus Christi
3158  Valentina Saric           =  -4.68      340  |   -3.45 3197 |   -1.23 2725 |  -26.11 3026 |  Mount St. Mary's
3159  Alisha Nunley             =  -4.68      226  |   -3.32 3194 |   -1.36 2791 |  -43.29 3197 |  Southern U.
3160  Niah Rhodes               =  -4.68      317  |   -0.74 2237 |   -3.94 3207 |  -23.11 2940 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jayden Scott              =  -4.71      398  |   -1.45 2731 |   -3.27 3195 |  -22.59 2928 |  Evansville
3162  Mahogany Cottingham       =  -4.74      280  |   -3.85 3207 |   -0.89 2486 |  -32.60 3131 |  Delaware St.
3163  Chloe Crawford            =  -4.75      206  |   -2.13 3039 |   -2.62 3150 |  -36.47 3160 |  N.C. Central
3164  Delaney Cooper            =  -4.76      205  |   -2.57 3132 |   -2.19 3077 |  -33.30 3136 |  Coppin St.
3165  Kayce Hyman               =  -4.76      293  |   -2.75 3157 |   -2.01 3024 |  -29.74 3100 |  Bellarmine
3166  Diamond Fields            =  -4.77      188  |   -2.66 3145 |   -2.11 3049 |  -15.26 2624 |  St. Bonaventure
3167  Bryana Block              =  -4.78      441  |   -3.31 3193 |   -1.47 2843 |  -28.10 3078 |  Mississippi Val.
3168  Jayla Cornelius           =  -4.81      321  |   -2.17 3052 |   -2.63 3153 |  -37.38 3170 |  Texas Southern
3169  Kaylie Carr               =  -4.81      261  |   -2.49 3123 |   -2.32 3110 |  -35.92 3156 |  Prairie View
3170  Rylee Sagester            =  -4.85      336  |   -1.54 2777 |   -3.31 3197 |  -24.50 2985 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Janai Jordan              =  -4.87      313  |   -2.80 3161 |   -2.07 3044 |  -18.72 2779 |  West Florida
3172  Emerson Thompson          =  -4.90      295  |   -2.64 3143 |   -2.26 3101 |  -23.87 2969 |  Campbell
3173  Jailenn Green             =  -4.92      231  |   -2.27 3074 |   -2.65 3159 |  -33.70 3143 |  Central Mich.
3174  Destinie Gordon           =  -4.93      407  |   -2.51 3127 |   -2.41 3120 |  -27.21 3062 |  LSU New Orleans
3175  Ja'la Douglas             =  -5.01      340  |   -2.37 3097 |   -2.64 3155 |  -30.96 3112 |  Mississippi Val.
3176  Saray White               =  -5.02      171  |   -2.24 3066 |   -2.78 3168 |  -24.99 3001 |  CSUN
3177  Jacque Giron              =  -5.02      213  |   -3.25 3191 |   -1.78 2956 |  -40.67 3189 |  Prairie View
3178  Joi Williams              =  -5.09      339  |   -3.36 3196 |   -1.73 2936 |  -26.13 3027 |  Merrimack
3179  Gabby Sweeney             =  -5.10      205  |   -3.08 3180 |   -2.02 3028 |  -17.00 2706 |  Rider
3180  Sierra Patricio           =  -5.10      287  |   -2.95 3170 |   -2.16 3064 |  -26.76 3049 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Jada Johnson              =  -5.11      121  |   -1.55 2780 |   -3.56 3203 |  -51.13 3207 |  Wagner
3182  Iva Cholakoska            =  -5.12      240  |   -2.47 3121 |   -2.65 3158 |  -34.16 3148 |  Charleston So.
3183  Skye Pepp                 =  -5.15      383  |   -3.15 3187 |   -1.99 3023 |  -29.99 3103 |  Delaware St.
3184  Telynn Lee-Rose           =  -5.15      380  |   -2.91 3166 |   -2.23 3091 |  -29.08 3091 |  Mississippi Val.
3185  Sophia Edwin              =  -5.21      462  |   -3.04 3177 |   -2.17 3072 |  -26.46 3043 |  LSU New Orleans
3186  Sydnei Marshall           =  -5.26      400  |   -1.91 2958 |   -3.35 3200 |  -29.48 3097 |  Mississippi Val.
3187  Mihjae Hayes              =  -5.37      435  |   -2.02 3008 |   -3.34 3199 |  -30.20 3105 |  Morgan St.
3188  Sofia Ekh                 =  -5.43      387  |   -3.14 3185 |   -2.29 3106 |  -28.07 3077 |  Charleston So.
3189  Grace Strickland          =  -5.50      286  |   -2.98 3174 |   -2.51 3132 |  -39.71 3186 |  Texas Southern
3190  Eva Andrews               =  -5.54      328  |   -2.30 3081 |   -3.25 3194 |  -28.64 3089 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Victoria Morris           =  -5.55      544  |   -2.92 3167 |   -2.63 3154 |  -26.45 3040 |  N.C. Central
3192  Alyssa Febres             =  -5.56      277  |   -2.48 3122 |   -3.07 3189 |  -26.90 3054 |  Presbyterian
3193  Alivia Landy              =  -5.58      279  |   -4.59 3208 |   -0.99 2570 |  -37.76 3176 |  Wagner
3194  Jalyn Moore               =  -5.60      366  |   -2.69 3149 |   -2.91 3177 |  -26.13 3030 |  Niagara
3195  Lauren Cummings           =  -5.69      240  |   -2.39 3103 |   -3.30 3196 |  -36.71 3165 |  Charleston So.
3196  Kenya Ramsey              =  -5.73      149  |   -3.08 3181 |   -2.65 3160 |  -51.71 3208 |  Morgan St.
3197  Fatime Seck               =  -5.83      111  |   -1.97 2983 |   -3.86 3206 |  -62.95 3210 |  Alcorn
3198  Joyce Mulumba             =  -5.90      270  |   -3.01 3176 |   -2.89 3175 |  -37.06 3168 |  Mississippi Val.
3199  Chardae Rumph             =  -5.94      250  |   -2.94 3169 |   -3.00 3184 |  -38.11 3177 |  Morgan St.
3200  Jada Morgan               =  -5.96      213  |   -2.97 3173 |   -2.99 3183 |  -49.07 3203 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Mia Carter                =  -6.09      266  |   -3.09 3183 |   -2.99 3182 |  -32.24 3128 |  Chicago St.
3202  Skylah Kemp               =  -6.09      281  |   -2.10 3031 |   -3.99 3208 |  -36.36 3158 |  Delaware St.
3203  Sami Mancini              =  -6.12      242  |   -1.99 2994 |   -4.12 3209 |  -33.73 3144 |  Utah St.
3204  Jisca Bila                =  -6.18      222  |   -2.72 3154 |   -3.45 3201 |  -38.59 3180 |  Niagara
3205  Jillian Dingler           =  -6.26      442  |   -3.71 3206 |   -2.55 3138 |  -21.76 2895 |  Central Conn. St.
3206  Kaiden Kreinhagen         =  -6.27      473  |   -3.05 3178 |   -3.22 3193 |  -25.55 3017 |  Evansville
3207  Shrouq Amer               =  -6.38      374  |   -3.47 3198 |   -2.92 3178 |  -33.85 3145 |  N.C. Central
3208  Janna Dauer               =  -6.42      166  |   -3.69 3205 |   -2.72 3162 |  -50.78 3206 |  Wagner
3209  Lana Beslic               =  -7.26      292  |   -4.61 3209 |   -2.64 3157 |  -41.45 3191 |  Wagner
3210  Marisa Gant               =  -7.28      322  |   -4.70 3210 |   -2.59 3144 |  -33.58 3142 |  Chicago St.
```
