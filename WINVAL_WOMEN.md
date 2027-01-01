# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-30. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 30 Wednesday, 2314 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 104+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.5 points
per 40 minutes; pace = 71.4 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.41      507  |   +6.35    2 |   +4.07    8 |  +50.05    2 |  LSU
   2  Jada Williams             = +10.08      500  |   +5.61   10 |   +4.48    3 |  +49.98    3 |  LSU
   3  JuJu Watkins              =  +9.19      508  |   +4.21   44 |   +4.98    1 |  +29.74  109 |  Southern California
   4  Tessa Johnson             =  +9.17      467  |   +6.64    1 |   +2.53  121 |  +34.84   56 |  South Carolina
   5  Olivia Olson              =  +9.07      420  |   +5.27   12 |   +3.79   17 |  +40.83   18 |  Michigan
   6  Aubrey Galvan             =  +9.06      475  |   +6.30    3 |   +2.76   87 |  +38.33   29 |  Vanderbilt
   7  Saniyah Hall              =  +9.01      444  |   +4.76   27 |   +4.24    6 |  +32.49   76 |  Southern California
   8  Syla Swords               =  +8.82      426  |   +5.26   14 |   +3.57   23 |  +40.12   21 |  Michigan
   9  Breya Cunningham          =  +8.73      380  |   +6.27    5 |   +2.46  134 |  +41.40   17 |  Texas
  10  Ajsa Sivka                =  +8.45      375  |   +4.85   22 |   +3.60   22 |  +41.65   16 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jenica Lewis              =  +8.38      427  |   +5.62    9 |   +2.76   89 |  +24.98  208 |  Notre Dame
  12  Jayda Clark               =  +8.36      441  |   +5.07   17 |   +3.28   37 |  +37.28   36 |  Texas
  13  Zamareya Jones            =  +8.34      418  |   +5.25   15 |   +3.08   52 |  +34.75   58 |  Louisville
  14  Grace Knox                =  +8.17      390  |   +4.17   45 |   +4.00   10 |  +51.85    1 |  LSU
  15  Joyce Edwards             =  +7.98      408  |   +6.11    6 |   +1.87  292 |  +35.41   48 |  South Carolina
  16  Agot Makeer               =  +7.95      407  |   +6.10    7 |   +1.85  300 |  +33.01   71 |  South Carolina
  17  Te'Yala Delfosse          =  +7.89      404  |   +4.81   25 |   +3.08   53 |  +39.21   25 |  Michigan
  18  Sarah Strong              =  +7.89      494  |   +4.47   34 |   +3.42   31 |  +15.46  480 |  UConn
  19  Tajianna Roberts          =  +7.88      456  |   +4.92   19 |   +2.96   65 |  +32.56   75 |  Louisville
  20  Yuting Deng               =  +7.82      405  |   +6.29    4 |   +1.53  419 |  +28.18  135 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Mikayla Blakes            =  +7.72      494  |   +4.27   41 |   +3.44   29 |  +35.38   49 |  Vanderbilt
  22  Bryanna Preston           =  +7.58      380  |   +4.74   28 |   +2.84   77 |  +35.71   46 |  Texas
  23  Jaloni Cambridge          =  +7.41      466  |   +5.37   11 |   +2.04  241 |  +27.10  156 |  Ohio St.
  24  Madison Booker            =  +7.38      493  |   +5.00   18 |   +2.38  150 |  +33.44   67 |  Texas
  25  Kathy-Emma Otto           =  +7.38      289  |   +3.57   83 |   +3.81   16 |  +32.99   72 |  Michigan St.
  26  Chloe Kitts               =  +7.34      347  |   +4.08   48 |   +3.27   39 |  +35.52   47 |  South Carolina
  27  Kennedy Smith             =  +7.34      467  |   +3.91   60 |   +3.43   30 |  +28.47  129 |  Southern California
  28  Jazzy Davidson            =  +7.31      490  |   +4.90   20 |   +2.41  145 |  +28.71  127 |  Southern California
  29  Clara Strack              =  +7.30      339  |   +3.32  108 |   +3.98   11 |  +42.30   14 |  Kentucky
  30  Jerzy Robinson            =  +7.27      321  |   +4.37   38 |   +2.90   70 |  +35.80   44 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Dallas Loughridge         =  +7.21      346  |   +5.26   13 |   +1.95  267 |  +39.62   23 |  Michigan
  32  Kendall Dudley            =  +7.20      360  |   +4.68   29 |   +2.52  126 |  +39.77   22 |  Michigan
  33  Gabby Minus               =  +7.17      345  |   +4.23   43 |   +2.95   66 |  +34.93   55 |  Tennessee
  34  Hannah Hidalgo            =  +7.03      535  |   +4.77   26 |   +2.26  175 |  +21.53  285 |  Notre Dame
  35  Imari Berry               =  +7.01      380  |   +4.63   31 |   +2.39  148 |  +36.03   42 |  Louisville
  36  Berry Wallace             =  +6.98      296  |   +5.71    8 |   +1.27  555 |  +40.64   19 |  Illinois
  37  Jadyn Wooten              =  +6.98      462  |   +4.81   24 |   +2.17  204 |  +30.12  102 |  TCU
  38  Jovana Popovic            =  +6.96      495  |   +3.99   53 |   +2.97   64 |  +13.58  547 |  UConn
  39  Grace Grocholski          =  +6.96      447  |   +3.98   55 |   +2.98   62 |  +27.00  159 |  Minnesota
  40  Samyha Suffren            =  +6.95      393  |   +4.29   40 |   +2.66  100 |  +31.56   84 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Donovyn Hunter            =  +6.85      402  |   +3.62   77 |   +3.22   44 |  +21.30  289 |  UCLA
  42  Avery Howell              =  +6.83      357  |   +4.63   30 |   +2.20  190 |  +33.57   65 |  Washington
  43  Elif Istanbulluoglu       =  +6.81      328  |   +2.91  164 |   +3.90   14 |  +35.91   43 |  Louisville
  44  Gal Raviv                 =  +6.71      534  |   +3.47   93 |   +3.24   43 |  +25.20  205 |  Miami (FL)
  45  Sienna Betts              =  +6.71      384  |   +2.20  304 |   +4.50    2 |  +21.73  282 |  UCLA
  46  Sayvia Sellers            =  +6.65      392  |   +4.88   21 |   +1.77  317 |  +30.12  103 |  Washington
  47  MiLaysia Fulwiley         =  +6.62      365  |   +3.36  104 |   +3.26   40 |  +47.11    5 |  LSU
  48  Tianna Thompson           =  +6.60      363  |   +4.04   49 |   +2.56  116 |  +34.61   60 |  Baylor
  49  Kate Koval                =  +6.60      394  |   +3.94   57 |   +2.66  101 |  +31.19   90 |  Baylor
  50  Taissa Queiroz            =  +6.51      308  |   +3.21  125 |   +3.29   36 |  +27.51  150 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Riley Nelson              =  +6.50      292  |   +2.19  308 |   +4.31    4 |  +20.43  310 |  Duke
  52  Aaliyah Crump             =  +6.50      337  |   +3.17  134 |   +3.33   34 |  +18.14  386 |  Duke
  53  Addy Nyemchek             =  +6.49      437  |   +3.91   59 |   +2.58  111 |  +24.55  215 |  Indiana
  54  Chazadi Wright            =  +6.48      453  |   +3.88   62 |   +2.61  108 |  +24.46  217 |  Iowa
  55  LeeLee Bell               =  +6.42      387  |   +3.15  138 |   +3.27   38 |  +28.89  124 |  Oklahoma
  56  Milou van Vliet           =  +6.28      257  |   +3.53   87 |   +2.75   90 |  +27.19  154 |  Fairfield
  57  Britt Prince              =  +6.27      373  |   +3.62   78 |   +2.65  102 |  +31.33   88 |  Nebraska
  58  Kaylene Smikle            =  +6.25      411  |   +4.01   51 |   +2.24  180 |  +30.09  104 |  Tennessee
  59  Laci Steele               =  +6.24      296  |   +2.22  299 |   +4.02    9 |  +29.05  121 |  Wisconsin
  60  Zya Vann                  =  +6.23      363  |   +3.63   76 |   +2.60  109 |  +35.06   54 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Ahnay Adams               =  +6.22      464  |   +3.60   81 |   +2.62  105 |  +26.58  172 |  Miami (FL)
  62  Alana Obianozie           =  +6.20      336  |   +2.95  156 |   +3.25   41 |  +25.81  193 |  Louisiana Tech
  63  Kennedy Blair             =  +6.18      427  |   +3.94   58 |   +2.24  179 |  +26.10  183 |  Michigan St.
  64  McKenna Woliczko          =  +6.17      363  |   +5.17   16 |   +1.01  726 |  +27.79  143 |  Iowa
  65  Jordyn Jackson            =  +6.15      256  |   +3.73   69 |   +2.43  138 |  +31.39   86 |  Maryland
  66  Amari Whiting             =  +6.15      349  |   +2.33  275 |   +3.82   15 |  +26.83  166 |  Iowa
  67  Leila Wells               =  +6.14      427  |   +3.53   84 |   +2.61  107 |  +29.36  116 |  Virginia Tech
  68  Mackenly Randolph         =  +6.12      306  |   +4.82   23 |   +1.30  545 |  +33.75   64 |  Louisville
  69  Liv McGill                =  +6.10      405  |   +4.46   35 |   +1.64  370 |  +26.05  184 |  Oklahoma St.
  70  Trinity Turner            =  +6.10      449  |   +4.42   36 |   +1.68  352 |  +28.40  131 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Amarachi Kimpson          =  +6.08      471  |   +3.15  139 |   +2.94   68 |  +25.84  191 |  Miami (FL)
  72  Tilda Trygger             =  +6.07      340  |   +3.52   89 |   +2.54  119 |  +31.08   92 |  Washington
  73  Diana Collins             =  +6.05      331  |   +2.56  219 |   +3.49   26 |  +38.64   28 |  Kentucky
  74  Taylor Stremlow           =  +6.04      297  |   +3.97   56 |   +2.07  232 |  +28.03  137 |  Iowa
  75  Addi Mack                 =  +6.01      404  |   +3.20  127 |   +2.81   82 |  +22.37  265 |  Maryland
  76  KK Arnold                 =  +6.00      427  |   +3.26  117 |   +2.74   91 |  +14.43  520 |  UConn
  77  Kate Harpring             =  +6.00      423  |   +3.53   88 |   +2.47  130 |  +19.93  326 |  North Carolina
  78  ZaKiyah Johnson           =  +5.98      378  |   +3.17  133 |   +2.81   83 |  +49.41    4 |  LSU
  79  Sahara Williams           =  +5.97      431  |   +3.15  136 |   +2.82   79 |  +27.72  145 |  Oklahoma
  80  Alayna West               =  +5.95      400  |   +3.22  123 |   +2.73   94 |  +32.58   74 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Ashlynn Shade             =  +5.92      433  |   +4.53   32 |   +1.39  500 |  +13.95  531 |  UConn
  82  Emely Rodriguez           =  +5.90      335  |   +1.70  462 |   +4.19    7 |  +19.08  347 |  Syracuse
  83  Alicia Tournebize         =  +5.86      179  |   +2.48  244 |   +3.38   32 |  +46.01    8 |  South Carolina
  84  Asia Boone                =  +5.81      356  |   +3.24  119 |   +2.57  113 |  +37.76   34 |  Kentucky
  85  Kennedy Simpson           =  +5.77      269  |   +3.22  122 |   +2.55  118 |  +31.13   91 |  Tulane
  86  Gretchen Dolan            =  +5.77      364  |   +3.87   63 |   +1.90  284 |  +35.11   53 |  Illinois
  87  Jada Eads                 =  +5.75      365  |   +3.19  129 |   +2.55  117 |  +27.52  149 |  Tennessee
  88  Destiny Jackson           =  +5.73      300  |   +3.41   99 |   +2.32  163 |  +39.23   24 |  Illinois
  89  Brooklyn Stewart          =  +5.70      328  |   +3.18  131 |   +2.52  125 |  +31.04   94 |  Oklahoma
  90  Zahirah Walton            =  +5.69      417  |   +2.70  199 |   +2.99   59 |  +19.56  330 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Laila Hull                =  +5.68      286  |   +3.36  105 |   +2.32  162 |  +26.89  162 |  North Carolina
  92  Natalie Potts             =  +5.65      289  |   +3.69   72 |   +1.96  262 |  +33.36   70 |  Nebraska
  93  Ava Heiden                =  +5.63      344  |   +2.11  327 |   +3.52   25 |  +26.42  177 |  Iowa
  94  Tamar Singer              =  +5.62      547  |   +1.83  415 |   +3.79   18 |  +24.40  220 |  Butler
  95  Allison Weidner           =  +5.60      249  |   +2.96  154 |   +2.65  103 |  +36.58   40 |  Nebraska
  96  Natalie Kussow            =  +5.54      413  |   +4.49   33 |   +1.05  700 |  +27.30  153 |  Minnesota
  97  Laila Reynolds            =  +5.53      345  |   +2.18  309 |   +3.35   33 |  +43.45   13 |  LSU
  98  Clara Bielefeld           =  +5.53      300  |   +1.89  390 |   +3.64   20 |  +33.46   66 |  TCU
  99  Jordan Lee                =  +5.51      446  |   +2.92  160 |   +2.59  110 |  +30.02  105 |  South Carolina
 100  Monique Bobongie          =  +5.50      359  |   +2.69  202 |   +2.81   81 |  +27.95  140 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Toby Fournier             =  +5.49      299  |   +2.25  292 |   +3.24   42 |  +17.13  427 |  Duke
 102  Devin Coppinger           =  +5.48      394  |   +4.41   37 |   +1.06  688 |  +27.99  138 |  Washington
 103  Jacy Abii                 =  +5.45      436  |   +3.99   52 |   +1.45  462 |  +21.36  287 |  Notre Dame
 104  Fadima Tall               =  +5.44      409  |   +3.99   54 |   +1.46  460 |  +12.31  602 |  Princeton
 105  KK Bransford              =  +5.41      375  |   +2.49  239 |   +2.92   69 |  +19.47  334 |  UCLA
 106  Ashlyn Watkins            =  +5.36      303  |   +2.55  222 |   +2.82   80 |  +32.30   78 |  South Carolina
 107  Maddie Webber             =  +5.35      328  |   +3.64   75 |   +1.71  342 |  +35.18   52 |  Illinois
 108  Courtney Ogden            =  +5.34      265  |   +1.39  608 |   +3.95   13 |  +39.16   26 |  Michigan
 109  Ava Watson                =  +5.33      442  |   +2.68  204 |   +2.65  104 |  +23.92  232 |  Ohio St.
 110  Favour Nwaedozi           =  +5.30      354  |   +3.27  114 |   +2.03  243 |  +26.88  163 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Anovia Sheals             =  +5.27      509  |   +2.86  173 |   +2.41  144 |  +10.72  666 |  George Mason
 112  Amiah Hargrove            =  +5.24      280  |   +1.78  438 |   +3.46   28 |  +33.39   69 |  Nebraska
 113  Rashunda Jones            =  +5.23      469  |   +2.69  203 |   +2.54  120 |  +23.04  252 |  Arizona St.
 114  Zakiya Stephenson         =  +5.22      441  |   +2.49  238 |   +2.73   93 |  +17.11  428 |  James Madison
 115  Tara Daye                 =  +5.22      448  |   +3.73   68 |   +1.49  449 |  +24.15  227 |  Rutgers
 116  Claire Johnson            =  +5.22      402  |   +2.88  167 |   +2.34  157 |  +19.23  340 |  Murray St.
 117  Lizzy Spaight             =  +5.19      164  |   +2.86  171 |   +2.33  161 |  +44.06   11 |  Texas
 118  Solè Williams             =  +5.18      384  |   +3.73   67 |   +1.44  472 |  +18.63  365 |  Florida St.
 119  Kate Sears                =  +5.14      382  |   +3.53   86 |   +1.61  381 |  +28.98  122 |  Virginia Tech
 120  Uche Izoje                =  +5.09      410  |   +2.27  289 |   +2.83   78 |  +16.20  455 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Talaysia Cooper           =  +5.09      385  |   +1.55  534 |   +3.54   24 |  +25.29  203 |  Ole Miss
 122  Sophia Vital              =  +5.09      458  |   +3.04  147 |   +2.05  237 |  +18.71  363 |  Rhode Island
 123  Gia Cooke                 =  +5.08      448  |   +3.64   74 |   +1.44  473 |  +18.40  375 |  West Virginia
 124  Kylee Kitts               =  +5.04      377  |   +3.43   96 |   +1.61  384 |  +26.20  181 |  Ohio St.
 125  Jade Tillman              =  +5.03      290  |   +3.29  111 |   +1.74  330 |  +28.83  125 |  Ole Miss
 126  Audi Crooks               =  +5.02      394  |   +3.18  130 |   +1.84  305 |  +24.24  225 |  Oklahoma St.
 127  Karlee White              =  +5.02      417  |   +3.65   73 |   +1.37  512 |   +6.23  966 |  Harvard
 128  Daniela Abies             =  +5.01      440  |   +3.76   66 |   +1.25  563 |  +19.16  343 |  St. John's (NY)
 129  Blanca Quinonez           =  +5.01      349  |   +1.88  395 |   +3.13   50 |  +13.68  543 |  UConn
 130  Naomi White               =  +5.00      372  |   +2.91  163 |   +2.08  225 |  +26.04  185 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Theryn Hallock            =  +4.96      307  |   +2.55  223 |   +2.41  143 |  +26.87  164 |  Michigan St.
 132  Libby Fandel              =  +4.95      501  |   +3.25  118 |   +1.70  347 |   +9.35  736 |  Kansas
 133  Sara Sambolic             =  +4.95      220  |   +2.87  170 |   +2.08  229 |  +31.47   85 |  Michigan St.
 134  Mia Woolfolk              =  +4.94      387  |   +2.88  166 |   +2.05  235 |  +33.97   63 |  Vanderbilt
 135  Savannah Swords           =  +4.92      310  |   +3.52   90 |   +1.40  492 |  +34.78   57 |  Kentucky
 136  Aaliyah Chavez            =  +4.91      390  |   +2.15  317 |   +2.76   88 |  +22.10  274 |  Oklahoma
 137  Shaila Nde                =  +4.90      448  |   +2.73  195 |   +2.17  205 |  +18.31  381 |  Kansas St.
 138  Lena Girardi              =  +4.90      427  |   +2.68  206 |   +2.21  186 |  +17.66  404 |  Utah
 139  Divine Tumba              =  +4.88      250  |   +2.44  253 |   +2.45  135 |  +24.44  219 |  West Virginia
 140  Jessie-May Hall           =  +4.88      319  |   +4.24   42 |   +0.64 1011 |  +27.99  139 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Delaney Thomas            =  +4.80      294  |   +2.38  265 |   +2.42  139 |  +16.00  464 |  Duke
 142  Anna Minaeva              =  +4.80      256  |   +2.51  228 |   +2.29  169 |  +46.16    7 |  LSU
 143  Jessica Dimaro            =  +4.79      260  |   +1.78  435 |   +3.02   58 |  +30.43   98 |  Virginia Tech
 144  Clara Silva               =  +4.79      413  |   +2.76  191 |   +2.03  242 |  +26.93  161 |  TCU
 145  Gina Garcia               =  +4.79      466  |   +3.28  112 |   +1.51  432 |  +17.43  414 |  Kansas St.
 146  Reese Beaty               =  +4.75      416  |   +3.09  144 |   +1.66  358 |  +23.74  236 |  Mississippi St.
 147  Maya Makalusky            =  +4.72      361  |   +2.84  179 |   +1.88  289 |  +25.27  204 |  Indiana
 148  Aniya Trent               =  +4.72      360  |   +2.87  168 |   +1.85  301 |  +28.72  126 |  Virginia Tech
 149  McKinna Brackens          =  +4.66      435  |   +3.53   85 |   +1.13  640 |  +23.53  243 |  Arizona St.
 150  Kymora Johnson            =  +4.66      517  |   +4.08   47 |   +0.58 1062 |  +12.38  594 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Lanie Grant               =  +4.65      414  |   +3.89   61 |   +0.77  910 |  +25.68  195 |  TCU
 152  Kailey Woolston           =  +4.65      440  |   +2.63  210 |   +2.02  247 |  +18.69  364 |  BYU
 153  Diawna Carter-Hartley     =  +4.64      294  |   +2.70  200 |   +1.94  268 |  +13.14  563 |  Xavier
 154  Gianna Corbitt            =  +4.63      344  |   +1.76  444 |   +2.87   73 |  +25.30  202 |  Miami (FL)
 155  Me'Arah O'Neal            =  +4.62      321  |   +1.91  383 |   +2.72   96 |  +38.01   31 |  Kentucky
 156  Hilke Feldrappe           =  +4.62      416  |   +1.59  518 |   +3.03   56 |  +10.87  659 |  Columbia
 157  Naomi Jones               =  +4.61      310  |   +3.02  150 |   +1.59  389 |  +30.18  100 |  Alabama
 158  Madison Morson            =  +4.61      377  |   +0.99  809 |   +3.62   21 |  +22.31  267 |  Arizona St.
 159  Jess-Mine Zodia           =  +4.60      305  |   +2.21  301 |   +2.39  147 |  +26.84  165 |  Miami (FL)
 160  Lola Lampley              =  +4.57      235  |   +2.10  335 |   +2.47  132 |  +46.48    6 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Gisella Maul              =  +4.57      353  |   +2.70  198 |   +1.86  295 |  +20.90  297 |  California
 162  Skye Belker               =  +4.55      402  |   +1.67  482 |   +2.88   71 |  +11.58  631 |  Princeton
 163  Stailee Heard             =  +4.54      460  |   +3.21  126 |   +1.33  528 |  +21.50  286 |  Oklahoma St.
 164  Adriana Díaz              =  +4.50      212  |   +4.04   50 |   +0.46 1149 |  +29.18  120 |  Ohio St.
 165  Kennedy Cambridge         =  +4.48      455  |   +0.82  911 |   +3.66   19 |  +22.63  262 |  Ohio St.
 166  Aaliyah Moore             =  +4.48      283  |   +2.37  266 |   +2.11  218 |  +26.14  182 |  Tennessee
 167  Amori Jarrett             =  +4.46      293  |   +2.35  269 |   +2.11  217 |  +22.17  270 |  Rhode Island
 168  Laia Conesa               =  +4.45      380  |   +3.22  121 |   +1.23  573 |  +18.03  388 |  Utah
 169  Mia Pauldo                =  +4.45      550  |   +3.03  148 |   +1.42  481 |  +20.04  317 |  Rutgers
 170  Kennedy Fauntleroy        =  +4.45      386  |   +3.00  151 |   +1.45  464 |  +24.01  231 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Desiree Wooten            =  +4.45      485  |   +2.52  226 |   +1.93  278 |  +12.54  589 |  NC State
 172  Kennedy Klick             =  +4.44      225  |   +3.40  102 |   +1.04  705 |  +29.72  110 |  Minnesota
 173  Shay Bollin               =  +4.42      244  |   +2.32  280 |   +2.10  220 |  +28.28  133 |  Wisconsin
 174  Autumn Fleary             =  +4.37      311  |   +2.42  257 |   +1.96  266 |  +14.50  517 |  Duke
 175  Meghan Andersen           =  +4.37      429  |   +2.86  174 |   +1.51  431 |  +16.51  445 |  Fairfield
 176  Madison Francis           =  +4.37      396  |   +3.62   79 |   +0.75  928 |  +23.74  237 |  Mississippi St.
 177  Mykelle Richards          =  +4.36      215  |   +1.37  625 |   +2.99   60 |  +35.32   51 |  Alabama
 178  Elsa Lemmilä              =  +4.35      370  |   +1.37  623 |   +2.98   61 |  +24.16  226 |  Ohio St.
 179  Mackenzie Nelson          =  +4.35      446  |   +0.08 1472 |   +4.27    5 |  +19.10  345 |  Clemson
 180  Chyra Evans               =  +4.35      373  |   +2.30  285 |   +2.04  239 |  +18.33  380 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jill Jekot                =  +4.33      345  |   +2.41  258 |   +1.91  282 |   +6.46  948 |  Saint Joseph's
 182  Hannah Chicken            =  +4.32      369  |   +2.78  188 |   +1.55  413 |  +16.37  452 |  Illinois St.
 183  Bri McDaniel              =  +4.32      326  |   +2.19  307 |   +2.13  214 |  +17.16  425 |  Maryland
 184  Ayla McDowell             =  +4.32      121  |   +2.11  329 |   +2.21  187 |  +44.20   10 |  South Carolina
 185  Tzoana Tampakou           =  +4.30      285  |   +1.84  408 |   +2.46  133 |  +20.96  296 |  Kansas St.
 186  Nunu Agara                =  +4.29      373  |   +1.42  598 |   +2.87   72 |  +19.07  348 |  Maryland
 187  Cassie Gallagher          =  +4.28      467  |   +2.60  212 |   +1.68  354 |   +8.57  791 |  Marshall
 188  Brooke Moore              =  +4.28      297  |   +2.08  343 |   +2.20  191 |  +22.73  258 |  St. John's (NY)
 189  Jordan Marshall           =  +4.28      367  |   +1.49  566 |   +2.79   85 |  +21.05  294 |  Louisiana Tech
 190  Isimenme Ozzy-Momodu      =  +4.27      242  |   +2.86  175 |   +1.41  483 |  +29.88  107 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Ashley Sofilkanich        =  +4.27      221  |   +2.09  338 |   +2.18  198 |  +40.20   20 |  Michigan
 192  Elodie Lutbert            =  +4.25      396  |   +2.81  182 |   +1.43  475 |  +12.92  572 |  Houston
 193  Bella Hines               =  +4.24      289  |   +2.12  326 |   +2.12  216 |  +31.66   82 |  TCU
 194  Timea Gardiner            =  +4.22      345  |   +2.34  272 |   +1.88  288 |  +19.23  339 |  UCLA
 195  Taylor Feldman            =  +4.21      158  |   +2.14  322 |   +2.07  231 |  +25.53  198 |  High Point
 196  Leah Macy                 =  +4.18      504  |   +2.17  311 |   +2.01  250 |  +17.76  401 |  Notre Dame
 197  Jasmine Brown-Hagger      =  +4.18      327  |   +1.90  385 |   +2.28  171 |  +33.44   68 |  Illinois
 198  Aaliyah Guyton            =  +4.18      329  |   +3.84   64 |   +0.34 1279 |  +32.41   77 |  Illinois
 199  Ayanna-Sarai Darrington   =  +4.16      237  |   +1.78  439 |   +2.39  146 |  +27.44  151 |  Arizona St.
 200  Milan Brown               =  +4.16      409  |   +0.68 1018 |   +3.48   27 |  +20.00  318 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Qadence Samuels           =  +4.16      453  |   +2.62  211 |   +1.54  416 |  +11.86  621 |  NC State
 202  Tianna Chambers           =  +4.14      376  |   +1.61  508 |   +2.53  123 |  +29.30  118 |  Alabama
 203  Alex-Anne Bessette        =  +4.14      264  |   +3.14  140 |   +1.00  731 |  +19.99  319 |  Iowa St.
 204  Olivia Vukosa             =  +4.13      231  |   +0.81  917 |   +3.32   35 |  +15.40  482 |  UConn
 205  Kristina Ouimette         =  +4.12      318  |   +3.26  115 |   +0.86  836 |  +12.57  588 |  Green Bay
 206  Chloe Briggs              =  +4.10      385  |   +1.97  360 |   +2.13  215 |  +11.38  638 |  California Baptist
 207  Meredith Venner           =  +4.10      293  |   +2.94  157 |   +1.16  625 |  +26.51  173 |  Pittsburgh
 208  Madison St. Rose          =  +4.10      461  |   +4.12   46 |   -0.02 1647 |  +18.72  361 |  Notre Dame
 209  Judit Valero              =  +4.10      445  |   +0.91  853 |   +3.19   45 |  +23.91  233 |  Butler
 210  Tori Oehrlein             =  +4.10      266  |   +3.69   71 |   +0.41 1208 |  +28.29  132 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Khamil Pierre             =  +4.10      460  |   +3.46   94 |   +0.63 1020 |  +12.19  611 |  NC State
 212  Jhai Johnson              =  +4.09      269  |   +2.91  162 |   +1.17  613 |  +36.67   39 |  Vanderbilt
 213  Taliyah Henderson         =  +4.08      351  |   +1.67  483 |   +2.41  142 |  +19.94  323 |  Clemson
 214  Meredith Mayes            =  +4.06      175  |   +2.55  221 |   +1.50  439 |  +24.69  212 |  Abilene Christian
 215  Ny'Ceara Pryor            =  +4.04      513  |   +2.34  273 |   +1.71  346 |  +17.28  418 |  St. John's (NY)
 216  Stefanie Ingram           =  +4.04      469  |   +3.31  110 |   +0.73  935 |  +15.96  466 |  South Fla.
 217  Melissa Guillet           =  +4.04      313  |   +3.41  100 |   +0.63 1023 |  +24.39  221 |  Mississippi St.
 218  Fatou Diakite             =  +4.03      363  |   +3.15  137 |   +0.88  819 |  +18.21  383 |  South Fla.
 219  Mecailin Marshall         =  +4.03      320  |   +2.49  240 |   +1.54  415 |  +15.07  492 |  Colorado
 220  Jordan Speiser            =  +4.03      381  |   +2.40  261 |   +1.62  376 |  +23.60  238 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Taryn Barbot              =  +4.03      508  |   +2.83  181 |   +1.20  600 |  +20.57  307 |  Pittsburgh
 222  Caliyah DeVillasee        =  +4.03      454  |   +2.15  319 |   +1.88  290 |   +9.55  720 |  Cincinnati
 223  Kennedie Shuler           =  +4.02      419  |   +2.47  247 |   +1.55  404 |   +7.01  907 |  Oregon St.
 224  Olivia Hutcherson         =  +4.01      373  |   +1.63  493 |   +2.37  151 |   +9.91  698 |  Princeton
 225  Shawnee Nordstrom         =  +4.00      382  |   +2.51  231 |   +1.50  442 |  +11.61  627 |  LMU (CA)
 226  Lili Krasovec             =  +4.00      399  |   +1.76  445 |   +2.24  181 |  +24.37  222 |  Butler
 227  Sara Okeke                =  +4.00      336  |   +3.61   80 |   +0.38 1232 |  +28.68  128 |  Southern California
 228  Maddi Stewart             =  +3.98      177  |   +0.96  827 |   +3.02   57 |  +37.36   35 |  Nebraska
 229  Mara Braun                =  +3.98      449  |   +3.20  128 |   +0.78  896 |  +22.79  256 |  Minnesota
 230  Sienna Harvey             =  +3.97      443  |   +2.03  349 |   +1.94  270 |  +14.84  501 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Fatmata Janneh            =  +3.97      342  |   +2.87  169 |   +1.10  660 |  +26.50  174 |  Tennessee
 232  Carys Baker               =  +3.97      329  |   +1.93  377 |   +2.04  240 |  +31.36   87 |  Louisville
 233  Savannah Catalon          =  +3.97      464  |   +1.50  557 |   +2.47  131 |   +5.76  993 |  Seton Hall
 234  Kenzie Hare               =  +3.96      436  |   +2.14  321 |   +1.82  306 |  +21.30  290 |  Indiana
 235  Taryn Sides               =  +3.96      530  |   +0.78  934 |   +3.18   48 |  +15.11  490 |  Kansas St.
 236  Brooklyn Meyer            =  +3.93      355  |   +3.49   92 |   +0.45 1167 |   +5.40 1027 |  South Dakota St.
 237  Lety Vasconcelos          =  +3.93      227  |   +1.21  690 |   +2.72   95 |  +37.17   37 |  Illinois
 238  Kennadi Williams          =  +3.93      244  |   +0.74  959 |   +3.19   46 |  +31.82   80 |  Nebraska
 239  Nevaeh Foster             =  +3.92      414  |   +1.82  419 |   +2.10  221 |  +14.65  508 |  UIC
 240  Ashlyn Koupal             =  +3.91      259  |   +3.11  143 |   +0.81  869 |  +29.32  117 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ace Austin                =  +3.91      530  |   +3.32  109 |   +0.59 1053 |  +25.57  197 |  Alabama
 242  Evalyse Cole              =  +3.90      315  |   +1.04  782 |   +2.86   74 |   +9.44  728 |  Toledo
 243  Jada Richard              =  +3.90      434  |   +2.16  314 |   +1.74  333 |  +22.42  264 |  Ole Miss
 244  Alexia Weaver             =  +3.87      387  |   +2.32  278 |   +1.55  410 |  +18.61  366 |  Louisiana Tech
 245  Lainie Douglas            =  +3.86      364  |   +2.94  158 |   +0.92  793 |  +12.13  613 |  Missouri St.
 246  Johnea Donahue            =  +3.86      467  |   +3.76   65 |   +0.10 1517 |   +8.38  804 |  Georgetown
 247  Rylie Theuerkauf          =  +3.86      296  |   +2.08  341 |   +1.78  315 |  +27.42  152 |  Tennessee
 248  Tanja Valancic            =  +3.85      391  |   +2.48  243 |   +1.38  505 |   +2.44 1282 |  Washington St.
 249  Avary Cain                =  +3.84      429  |   +3.12  142 |   +0.73  939 |  +13.71  540 |  Oregon
 250  Camille Williams          =  +3.84      128  |   +2.92  161 |   +0.92  792 |  +44.27    9 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Marley Washenitz          =  +3.83      264  |   +3.36  106 |   +0.48 1136 |   +9.84  707 |  UNLV
 252  Alisa Williams            =  +3.83      247  |   +2.29  287 |   +1.54  414 |  +26.03  186 |  Indiana
 253  Marta Llompart            =  +3.83      480  |   +2.23  298 |   +1.60  386 |  +10.15  683 |  Houston
 254  Nya Smith                 =  +3.82      455  |   +1.81  422 |   +2.01  252 |  +20.07  316 |  Georgia
 255  Justine Loubens           =  +3.82      123  |   +1.95  367 |   +1.87  291 |  +42.23   15 |  South Carolina
 256  Addison Harris            =  +3.80      234  |   -0.17 1716 |   +3.96   12 |  +11.05  648 |  Montana St.
 257  Kayla Nelms               =  +3.79      233  |   +3.02  149 |   +0.77  900 |  +28.97  123 |  Baylor
 258  Brooke Quarles-Daniels    =  +3.79      139  |   +1.61  505 |   +2.18  199 |  +37.92   32 |  South Carolina
 259  Ja'Mia Harris             =  +3.78      397  |   +2.03  350 |   +1.75  326 |  +13.08  566 |  Auburn
 260  Mekhia Chase              =  +3.78      415  |   +2.83  180 |   +0.95  772 |  +15.79  469 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Gracie Merkle             =  +3.78      275  |   +2.64  209 |   +1.14  636 |  +27.18  155 |  Minnesota
 262  Emilee Skinner            =  +3.77      244  |   +2.25  293 |   +1.53  424 |  +13.97  530 |  Duke
 263  Cearah Parchment          =  +3.77      166  |   +2.74  193 |   +1.03  717 |  +38.24   30 |  Illinois
 264  Ariyana Cradle            =  +3.77      221  |   +1.85  405 |   +1.92  281 |  +31.24   89 |  Louisville
 265  Rhyan Mogel               =  +3.76      317  |   +1.52  547 |   +2.25  178 |  +13.69  541 |  Portland
 266  Trinity Jones             =  +3.76      320  |   +0.57 1110 |   +3.18   47 |  +19.23  338 |  Maryland
 267  Skye Owen                 =  +3.75      283  |   +2.20  305 |   +1.55  407 |  +24.45  218 |  Florida
 268  Ambrosia Cole             =  +3.73      462  |   +1.43  590 |   +2.30  166 |  +11.33  641 |  Texas Tech
 269  Logan Nissley             =  +3.71      209  |   +3.12  141 |   +0.59 1054 |  +27.72  146 |  Nebraska
 270  Oluchi Okananwa           =  +3.71      349  |   +3.51   91 |   +0.21 1417 |  +17.90  391 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Ryann Bennett             =  +3.71      264  |   +3.26  116 |   +0.45 1168 |  +25.46  200 |  Southern California
 272  Anaya Hardy               =  +3.70      409  |   +1.83  413 |   +1.87  294 |  +18.41  372 |  Notre Dame
 273  Arianna Roberson          =  +3.68      261  |   +2.30  286 |   +1.38  503 |  +12.29  605 |  Duke
 274  Aryss Macktoon            =  +3.68      196  |   +1.90  388 |   +1.78  316 |  +28.14  136 |  Mississippi St.
 275  Madison O'Connor          =  +3.65      177  |   +0.52 1150 |   +3.13   49 |  +14.99  495 |  Montana St.
 276  Fliss Henderson           =  +3.65      376  |   +2.24  295 |   +1.41  486 |   +7.99  831 |  Columbia
 277  Janeya Grant              =  +3.64      387  |   +1.44  585 |   +2.20  189 |  +19.09  346 |  St. John's (NY)
 278  Leia Edwards              =  +3.64      258  |   +2.53  224 |   +1.11  656 |   +8.96  762 |  Lehigh
 279  Ari Long                  =  +3.64      493  |   +1.87  399 |   +1.77  318 |  +10.95  650 |  Oregon
 280  Taliah Scott              =  +3.64      455  |   +2.90  165 |   +0.73  936 |  +24.91  209 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Lay Fantroy               =  +3.60      429  |   +1.34  637 |   +2.26  173 |  +20.80  300 |  Texas St.
 282  Moriah Murray             =  +3.60      407  |   +3.22  124 |   +0.38 1237 |  +17.02  432 |  Florida
 283  Julia Scott               =  +3.60      238  |   +2.10  332 |   +1.49  445 |  +23.00  253 |  Clemson
 284  Rusne Augustinaite        =  +3.59      275  |   +1.51  553 |   +2.08  227 |  +22.19  269 |  Clemson
 285  Jamison Philip            =  +3.58      219  |   +0.74  963 |   +2.84   76 |  +13.06  567 |  Montana St.
 286  Nevaeh Jackson            =  +3.57      503  |   +1.77  441 |   +1.81  307 |  +22.51  263 |  Butler
 287  Katie Vasecka             =  +3.56      363  |   +2.40  262 |   +1.16  626 |   +4.41 1120 |  South Dakota St.
 288  Macie Arzner              =  +3.56      264  |   +1.22  685 |   +2.34  158 |  +23.44  247 |  Pittsburgh
 289  Kate Novik                =  +3.54      354  |   +0.98  812 |   +2.57  115 |  +17.60  407 |  South Fla.
 290  Kennedy Sanders           =  +3.54      344  |   +2.50  232 |   +1.04  710 |  +13.26  557 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Adeang Ring               =  +3.53      225  |   +1.67  480 |   +1.86  296 |  +16.63  443 |  Virginia
 292  Rachael Okokoh            =  +3.53      221  |   +0.49 1163 |   +3.03   55 |  +30.40   99 |  Ole Miss
 293  Madison Greene            =  +3.51      290  |   +1.35  633 |   +2.16  207 |  +31.73   81 |  Vanderbilt
 294  Katie Fiso                =  +3.51      562  |   +3.57   82 |   -0.06 1689 |  +10.18  682 |  Oregon
 295  Giselle Janowski          =  +3.51      241  |   +1.58  523 |   +1.93  279 |  +23.57  240 |  Wisconsin
 296  Claire O'Connor           =  +3.50      226  |   +2.06  345 |   +1.43  474 |  +17.65  405 |  Colorado
 297  Rylee Little              =  +3.50      287  |   +2.45  252 |   +1.05  697 |  +20.29  312 |  Utah
 298  Lucia Yenes               =  +3.49      304  |   +2.85  176 |   +0.63 1021 |  +12.34  597 |  San Francisco
 299  Jailyn Banks              =  +3.48      340  |   +1.22  689 |   +2.26  174 |  +20.79  301 |  Georgia
 300  Macie Phifer              =  +3.47      301  |   +1.17  712 |   +2.31  165 |  +21.81  280 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Savannah Henderson        =  +3.47      326  |   +2.77  190 |   +0.70  963 |  +18.43  371 |  Florida St.
 302  Malia Samuels             =  +3.47      426  |   +1.70  464 |   +1.77  319 |  +20.57  306 |  Indiana
 303  Brynn McGaughy            =  +3.46      337  |   +2.09  337 |   +1.37  508 |  +27.04  157 |  Washington
 304  Martina Borrellas         =  +3.46      348  |   +2.56  220 |   +0.91  805 |  +18.36  378 |  Rhode Island
 305  McKenna Johnson           =  +3.46      302  |   +2.48  242 |   +0.98  749 |  +11.66  625 |  Green Bay
 306  Kaleo Anderson            =  +3.46      286  |   +1.04  781 |   +2.42  141 |  +26.35  178 |  Virginia Tech
 307  Camdyn Nelson             =  +3.45      501  |   +2.35  268 |   +1.10  664 |   +6.55  941 |  Northwestern
 308  Ashley Knox               =  +3.45      160  |   +2.79  184 |   +0.65 1002 |  +22.33  266 |  Auburn
 309  Nikki Kerstein            =  +3.44      202  |   +1.79  432 |   +1.66  362 |  +28.22  134 |  Wisconsin
 310  Brooke Carlson            =  +3.44      245  |   +2.15  318 |   +1.29  550 |  +26.66  170 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Brinley Cannon            =  +3.44      360  |   +1.79  426 |   +1.64  367 |  +18.35  379 |  BYU
 312  Kiyomi McMiller           =  +3.43      283  |   +1.75  448 |   +1.67  355 |  +12.50  591 |  Florida
 313  Adaline Sheplee           =  +3.41      356  |   +2.77  189 |   +0.64 1013 |  +17.54  409 |  Wisconsin
 314  Aliyahna Morris           =  +3.41      399  |   +2.59  213 |   +0.81  868 |   +7.32  877 |  Arizona
 315  Ruby Whitehorn            =  +3.40      450  |   +1.85  404 |   +1.55  406 |  +20.73  302 |  Arizona St.
 316  Dora Toman                =  +3.40      338  |   +2.20  306 |   +1.20  594 |  +18.84  358 |  Tulsa
 317  Edie Clarke               =  +3.39      328  |   +0.86  886 |   +2.53  124 |  +16.68  440 |  Clemson
 318  Brihanna Crittendon       =  +3.38      231  |   +0.80  925 |   +2.58  112 |  +30.97   95 |  Texas
 319  Carter McCray             =  +3.38      170  |   +2.33  276 |   +1.05  696 |  +26.82  167 |  Michigan St.
 320  Aiyana Mitchell           =  +3.37      279  |   +1.36  630 |   +2.01  249 |  +32.89   73 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Dakota Howard             =  +3.37      312  |   +0.95  829 |   +2.42  140 |  +22.66  260 |  Georgia
 322  Sofia Ceppellotti         =  +3.37      446  |   +2.50  236 |   +0.87  829 |  +20.84  299 |  Texas St.
 323  Shannon Dowell            =  +3.36      353  |   +1.18  705 |   +2.18  200 |  +17.73  402 |  California
 324  Jocelyn Faison            =  +3.35      226  |   +1.08  757 |   +2.27  172 |  +23.45  246 |  Iowa
 325  Reychel Douglas           =  +3.35      194  |   +1.13  727 |   +2.22  185 |  +23.19  250 |  Rice
 326  Addison Deal              =  +3.35      369  |   +3.17  132 |   +0.18 1448 |  +18.52  369 |  Wisconsin
 327  Tjasa Turnsek             =  +3.35      383  |   +1.42  597 |   +1.93  277 |  +14.47  518 |  Iowa St.
 328  Prasayus Notoa            =  +3.35      358  |   +1.83  417 |   +1.51  430 |  +18.53  368 |  BYU
 329  Cali Smallwood            =  +3.34      235  |   +2.59  214 |   +0.75  929 |  +25.58  196 |  Mississippi St.
 330  Mary Moses Amaniyo        =  +3.34      320  |   +1.05  776 |   +2.28  170 |   +7.87  843 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Meeyah Green              =  +3.34      197  |   +2.20  302 |   +1.13  644 |  +26.61  171 |  Clemson
 332  Ellie Muller              =  +3.33      286  |   +3.17  135 |   +0.17 1454 |  +17.64  406 |  Missouri
 333  Ky'She Lunan              =  +3.33      378  |   +1.40  603 |   +1.93  276 |  +14.02  529 |  NC State
 334  Alicia Courthiau          =  +3.30      341  |   +2.51  229 |   +0.79  886 |  +17.81  396 |  Wisconsin
 335  Filipa Barros             =  +3.30      432  |   +2.45  251 |   +0.85  841 |  +14.82  502 |  Utah
 336  Reese Ross                =  +3.28      379  |   +2.50  233 |   +0.77  901 |  +26.69  169 |  Baylor
 337  Khyala Ngodu              =  +3.28      363  |   +1.78  436 |   +1.50  441 |  +16.94  434 |  West Virginia
 338  Bonnie Deas               =  +3.27      241  |   +1.51  549 |   +1.76  323 |  +24.12  229 |  UCLA
 339  Arisa Ihara               =  +3.26      411  |   +3.05  146 |   +0.21 1412 |  +14.87  500 |  Richmond
 340  Blessing Adebanjo         =  +3.26      265  |   +0.31 1300 |   +2.95   67 |  +24.02  230 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Taliyah Parker            =  +3.25      243  |   +0.68 1016 |   +2.57  114 |  +22.66  261 |  Florida
 342  Talexa Weeter             =  +3.25      196  |   +1.48  569 |   +1.77  320 |  +26.44  176 |  Oklahoma St.
 343  Ehis Etute                =  +3.25      481  |   +3.23  120 |   +0.02 1609 |  +11.31  642 |  Oregon
 344  Mary-Anna Asare           =  +3.24      477  |   +2.71  196 |   +0.53 1101 |   +9.93  697 |  Virginia
 345  Chloe Sotell              =  +3.24      147  |   +1.82  421 |   +1.42  479 |  +36.95   38 |  Maryland
 346  Emily Fisher              =  +3.24      190  |   +1.21  691 |   +2.02  245 |  +30.15  101 |  Nebraska
 347  Mya Babbitt               =  +3.23      321  |   +2.14  323 |   +1.09  672 |  +17.26  419 |  Iowa St.
 348  Addison Baxter            =  +3.22      349  |   +1.68  475 |   +1.53  418 |   +9.69  714 |  Miami (OH)
 349  Sa'Mya Wyatt              =  +3.20      399  |   +2.41  259 |   +0.79  883 |  +18.08  387 |  St. John's (NY)
 350  Reniya Kelly              =  +3.19      390  |   +1.93  376 |   +1.26  560 |  +14.94  496 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Clare Coyle               =  +3.19      435  |   +1.08  760 |   +2.11  219 |  +10.76  663 |  Furman
 352  Trista Fayta              =  +3.18      422  |   +2.31  282 |   +0.87  831 |  +13.19  559 |  Illinois St.
 353  Keira Lindemans           =  +3.18      180  |   +2.50  235 |   +0.68  977 |  +10.42  674 |  Oregon St.
 354  Mary Ashley Stevenson     =  +3.17      374  |   +1.53  543 |   +1.64  369 |   +9.19  744 |  Columbia
 355  Delanie Hill              =  +3.16      410  |   +2.24  294 |   +0.92  794 |  +16.46  446 |  Rhode Island
 356  Saniyah King              =  +3.16      389  |   +0.54 1133 |   +2.61  106 |   +7.23  881 |  Seton Hall
 357  Addy Brown                =  +3.15      322  |   +1.79  433 |   +1.37  510 |  +15.61  475 |  UCLA
 358  Olivia Jones              =  +3.15      439  |   +2.52  225 |   +0.63 1024 |   +4.66 1096 |  Harvard
 359  Emma Troxell              =  +3.14      209  |   +2.07  344 |   +1.07  682 |  +20.62  304 |  Abilene Christian
 360  Zoe Best                  =  +3.13      365  |   +1.28  657 |   +1.85  302 |   +4.43 1118 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Saniya Jackson            =  +3.13      479  |   +1.63  492 |   +1.49  447 |  +21.94  279 |  Butler
 362  Izzy Sullivan             =  +3.11      209  |   +2.01  353 |   +1.10  661 |   +4.72 1093 |  Nevada
 363  Knisha Godfrey            =  +3.11      254  |   +1.48  573 |   +1.63  373 |  +27.92  141 |  Ole Miss
 364  Halli Poock               =  +3.10      483  |   +4.30   39 |   -1.20 2671 |  +13.74  539 |  Murray St.
 365  Payton Hull               =  +3.08      271  |   +1.61  507 |   +1.46  458 |  +17.85  393 |  Abilene Christian
 366  Nyla Brooks               =  +3.08      476  |   +2.46  250 |   +0.62 1030 |  +15.14  489 |  North Carolina
 367  Kierra Merchant           =  +3.07      282  |   +0.63 1068 |   +2.45  136 |   +4.40 1121 |  UTSA
 368  Jess Ross                 =  +3.07      291  |   +1.86  402 |   +1.21  588 |   +6.85  923 |  Massachusetts
 369  Emilee Fox                =  +3.07      364  |   +3.46   95 |   -0.39 1988 |   +4.09 1141 |  South Dakota St.
 370  Jade Weathersby           =  +3.06      205  |   +1.57  525 |   +1.49  448 |  +13.16  562 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Mataya Gayle              =  +3.06      376  |   +2.80  183 |   +0.26 1357 |   +9.74  712 |  Penn
 372  Louann Battiston          =  +3.06      475  |   -0.01 1552 |   +3.06   54 |  +15.39  483 |  Rice
 373  Madalena Amaro            =  +3.05      360  |   +0.87  879 |   +2.18  197 |  +12.22  609 |  Monmouth
 374  Lola Donez                =  +3.05      382  |   +1.09  753 |   +1.96  263 |  +14.77  504 |  Fresno St.
 375  Tori Schlagel             =  +3.05      329  |   +2.39  263 |   +0.66  999 |   +8.65  786 |  South Dakota
 376  Erin Woodson              =  +3.04      215  |   +2.21  300 |   +0.83  853 |  +17.51  410 |  Abilene Christian
 377  Jaida Civil               =  +3.03      356  |   +1.79  430 |   +1.24  571 |  +23.46  245 |  Ole Miss
 378  Kierra Morrow             =  +3.03      281  |   +0.64 1055 |   +2.39  149 |   +9.37  734 |  Elon
 379  Lilyana Fontcha           =  +3.02      234  |   +0.34 1282 |   +2.69   98 |  +16.45  449 |  New Mexico St.
 380  Mya Pauldo                =  +3.02      305  |   +0.59 1096 |   +2.43  137 |  +21.21  292 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Katie Collins             =  +3.02      380  |   +2.11  330 |   +0.91  800 |   +9.68  715 |  Penn
 382  Emma Risch                =  +3.02      300  |   +1.92  380 |   +1.10  665 |  +16.02  463 |  Florida St.
 383  Leah Harmon               =  +3.02      342  |   +2.37  267 |   +0.65 1005 |  +23.49  244 |  Minnesota
 384  Keziah Lofton             =  +3.01      113  |   +1.02  790 |   +1.99  256 |  +43.57   12 |  Oklahoma
 385  Ines Garcia Monje         =  +3.01      249  |   +1.28  658 |   +1.73  337 |  +12.01  619 |  Davidson
 386  Allison Heathcock         =  +3.01      398  |   +1.37  626 |   +1.64  371 |   +3.68 1172 |  Creighton
 387  Leah Philpotts            =  +3.01      262  |   +0.15 1415 |   +2.85   75 |  +10.08  687 |  Stony Brook
 388  Ashlinn James             =  +3.00      177  |   +1.53  541 |   +1.47  452 |  +27.83  142 |  Indiana
 389  Olivia Hamlin             =  +3.00      449  |   +2.85  177 |   +0.14 1480 |  +16.46  447 |  BYU
 390  Anete Adler               =  +2.99      107  |   +1.87  397 |   +1.12  645 |  +27.03  158 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jianna Morris             =  +2.99      456  |   +3.42   98 |   -0.43 2016 |  +12.80  575 |  Arkansas
 392  Rainey Welson             =  +2.99      251  |   +1.05  779 |   +1.94  269 |  +18.38  376 |  Maryland
 393  Olivia Jones              =  +2.99      387  |   +1.88  396 |   +1.11  655 |  +29.46  114 |  Vanderbilt
 394  Zennia Thomas             =  +2.99      305  |   +2.17  313 |   +0.82  867 |  +24.13  228 |  Rutgers
 395  Ksenija Scepanovic        =  +2.98      404  |   +1.25  672 |   +1.74  334 |   +7.20  885 |  Seton Hall
 396  Ines Noguero              =  +2.98      336  |   +1.79  428 |   +1.19  604 |   +5.56 1008 |  Georgia Tech
 397  Riley Makalusky           =  +2.97      216  |   +1.53  544 |   +1.45  467 |  +26.47  175 |  Tennessee
 398  Nene Ndiaye               =  +2.97      446  |   +2.59  215 |   +0.38 1238 |  +19.95  320 |  Oklahoma St.
 399  Khady Leye                =  +2.97      382  |   +3.38  103 |   -0.41 2007 |  +10.89  654 |  NC State
 400  Albina Syla               =  +2.97      268  |   +1.96  366 |   +1.00  727 |  +21.75  281 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Marya Boiko               =  +2.96      155  |   +1.25  670 |   +1.71  344 |  +31.89   79 |  Maryland
 402  Victoria Flores           =  +2.96      120  |   +0.73  977 |   +2.23  182 |  +25.48  199 |  Rice
 403  Meadow Roland             =  +2.96      278  |   +1.49  562 |   +1.47  455 |   +5.28 1041 |  UNLV
 404  Nadia Moore               =  +2.96      430  |   +1.78  434 |   +1.18  611 |   +8.45  800 |  Duquesne
 405  Ahrray Young              =  +2.95      278  |   +1.05  778 |   +1.91  283 |   +9.26  742 |  UC Irvine
 406  Tatum Greene              =  +2.95      349  |   +0.93  837 |   +2.02  246 |  +16.20  456 |  Florida St.
 407  Gigi Bower                =  +2.95      165  |   +1.52  546 |   +1.43  477 |  +11.55  632 |  Ohio
 408  Taylor Barbot             =  +2.95      460  |   +1.99  358 |   +0.96  768 |  +19.68  329 |  Pittsburgh
 409  Grace Oliver              =  +2.95      319  |   +2.10  333 |   +0.84  845 |   +7.04  901 |  Boston College
 410  Jaylah Lampley            =  +2.94      427  |   +1.81  424 |   +1.13  638 |  +20.34  311 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Aneisha Scott             =  +2.93      484  |   +2.79  186 |   +0.14 1479 |  +12.90  573 |  Richmond
 412  Olivia Johnston           =  +2.93      273  |   +0.77  937 |   +2.16  206 |   +7.76  853 |  Lehigh
 413  Kaety L'Amoreaux          =  +2.93      497  |   +2.47  246 |   +0.46 1152 |  +13.86  535 |  Fairfield
 414  Maddyn Greenway           =  +2.93      207  |   +1.46  577 |   +1.47  457 |  +35.72   45 |  Kentucky
 415  Alyssa Latham             =  +2.92      302  |   +1.94  371 |   +0.98  744 |  +24.77  210 |  Virginia Tech
 416  Vivian Iwuchukwu          =  +2.92      387  |   +2.69  201 |   +0.22 1401 |  +15.65  473 |  Florida
 417  Elisa Mevius              =  +2.91      408  |   +2.47  245 |   +0.44 1173 |   +8.91  766 |  Green Bay
 418  Caitlin Kramer            =  +2.90      440  |   +1.38  618 |   +1.52  427 |  +14.39  521 |  Colorado St.
 419  Maddy Skorupski           =  +2.90      433  |   +2.79  185 |   +0.11 1506 |   +8.49  798 |  Green Bay
 420  Kimora Fields             =  +2.90      252  |   +1.92  378 |   +0.98  746 |  +20.90  298 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Grace McCallop            =  +2.89      199  |   +0.72  985 |   +2.17  202 |  +21.60  284 |  Arkansas
 422  Emma Broliron             =  +2.89      181  |   +1.22  686 |   +1.67  356 |  +26.32  179 |  Michigan St.
 423  Kendall Puryear           =  +2.89      338  |   +1.30  648 |   +1.59  394 |  +14.55  514 |  South Fla.
 424  Aga Makurat               =  +2.88      408  |   +1.72  457 |   +1.16  627 |  +14.31  523 |  Florida St.
 425  Lainey Spear              =  +2.87      285  |   +1.69  471 |   +1.18  607 |  +12.98  569 |  Portland
 426  Maysen Hill               =  +2.87      305  |   +1.84  412 |   +1.04  714 |  +25.95  188 |  Pittsburgh
 427  Jaecy Eggers              =  +2.87      351  |   +3.07  145 |   -0.20 1824 |   +9.58  718 |  Eastern Wash.
 428  Mia Moore                 =  +2.86      426  |   +1.42  596 |   +1.45  469 |  +16.45  448 |  Clemson
 429  Journey Houston           =  +2.86      263  |   +2.34  271 |   +0.52 1111 |  +20.44  309 |  Iowa
 430  Danyella Mporokoso        =  +2.86      359  |   +3.27  113 |   -0.41 2002 |  +14.27  525 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Keanna Salave'a           =  +2.86      281  |   +1.16  718 |   +1.70  348 |  +16.85  436 |  Idaho
 432  Ady Ketterhagen           =  +2.84      113  |   +0.76  950 |   +2.09  224 |  +19.22  341 |  Green Bay
 433  Taylee Chirrick           =  +2.84      309  |   +0.37 1256 |   +2.47  129 |   +6.87  921 |  Montana St.
 434  Ashanti Fox               =  +2.84      400  |   +2.04  348 |   +0.80  874 |   +6.65  933 |  Elon
 435  Jana Sallman              =  +2.84      262  |   +1.73  453 |   +1.11  659 |  +11.43  636 |  Grand Canyon
 436  Ayanna Franks             =  +2.84      359  |   +1.83  414 |   +1.00  728 |   +6.12  973 |  Massachusetts
 437  Sophie Burrows            =  +2.83      305  |   +3.43   97 |   -0.60 2168 |  +19.13  344 |  North Carolina
 438  Maya Foz                  =  +2.83      324  |   +1.65  487 |   +1.17  612 |   +9.63  717 |  Grand Canyon
 439  Vernell Atamah            =  +2.82      220  |   +1.59  514 |   +1.23  576 |  +36.22   41 |  Vanderbilt
 440  Lara Somfai               =  +2.82      381  |   +1.79  427 |   +1.03  716 |  +24.70  211 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Mariah Clayton            =  +2.82      281  |   +1.61  504 |   +1.20  596 |  +14.46  519 |  Southern Miss.
 442  Erica Gribble             =  +2.81      112  |   +1.93  375 |   +0.88  823 |  +29.60  113 |  Virginia
 443  Hope Hassmann             =  +2.80      350  |   +2.51  230 |   +0.29 1323 |  +14.67  507 |  Idaho
 444  Eva Hamlil                =  +2.80      224  |   +1.41  601 |   +1.39  497 |  +16.13  458 |  New Mexico St.
 445  Paige Kohler              =  +2.80      294  |   +1.01  797 |   +1.79  313 |  +15.15  488 |  Fairfield
 446  Nuria Jurjo               =  +2.79      294  |   +1.28  660 |   +1.51  434 |  +12.03  618 |  Miami (OH)
 447  Bergan Kinnebrew          =  +2.78      307  |   +1.72  458 |   +1.06  686 |   +4.46 1112 |  UNLV
 448  Pania Davis               =  +2.78      131  |   +1.88  394 |   +0.90  808 |  +34.74   59 |  Southern California
 449  Jacy Weisbrod             =  +2.76      190  |   +2.35  270 |   +0.42 1194 |  +24.67  213 |  Butler
 450  Deniya Prawl              =  +2.76      164  |   +0.39 1238 |   +2.37  152 |  +29.83  108 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  McKayla Hosley            =  +2.76      241  |   +1.84  410 |   +0.92  791 |   +5.82  989 |  Longwood
 452  Lulu Twidale              =  +2.76      429  |   +2.33  274 |   +0.43 1188 |  +16.26  454 |  California
 453  Shania James              =  +2.76      394  |   +1.16  716 |   +1.60  388 |  +10.11  685 |  SMU
 454  Gabby White               =  +2.76      290  |   +1.93  372 |   +0.82  860 |  +18.72  362 |  North Carolina
 455  Mady Cartwright           =  +2.76      361  |   +1.58  522 |   +1.18  609 |  +17.79  399 |  Tulsa
 456  Tateyoina Harris          =  +2.76      323  |   +1.36  631 |   +1.40  495 |   +3.04 1230 |  Coastal Carolina
 457  Raina Tomasicka           =  +2.75      323  |   +0.52 1148 |   +2.23  183 |  +13.77  536 |  New Mexico St.
 458  Edina Strausz             =  +2.74      361  |   +0.59 1090 |   +2.15  208 |  +18.95  353 |  Tulane
 459  Alana Reddy               =  +2.74      272  |   +0.01 1539 |   +2.74   92 |   +5.97  979 |  Lehigh
 460  Júlia Garcia Roig         =  +2.74      367  |   +0.66 1034 |   +2.08  226 |   +8.69  785 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Grace Ezebilo             =  +2.74      445  |   +1.02  794 |   +1.72  340 |   +8.55  795 |  SMU
 462  Sara Caetano              =  +2.73      339  |   +1.67  479 |   +1.06  694 |   +4.52 1106 |  Bowling Green
 463  Kambree Taylor            =  +2.73      309  |   +1.12  737 |   +1.61  383 |  +17.81  395 |  BYU
 464  Libby Hutton              =  +2.71      369  |   +2.86  172 |   -0.15 1780 |   +8.13  818 |  Boise St.
 465  Bree Robinson             =  +2.71      493  |   +0.74  967 |   +1.97  261 |  +12.04  617 |  James Madison
 466  Brianna McDermott         =  +2.71      276  |   +1.74  450 |   +0.97  753 |   +2.46 1278 |  Holy Cross
 467  Amayah Garcia             =  +2.71      266  |   +1.74  451 |   +0.97  755 |  +25.42  201 |  Washington
 468  Macie Mays                =  +2.70      326  |   +1.13  730 |   +1.57  398 |  +10.87  657 |  Missouri St.
 469  Ellie Brueggemann         =  +2.70      239  |   +3.71   70 |   -1.01 2552 |  +19.94  324 |  Oklahoma St.
 470  Mallory Heyer             =  +2.69      369  |   +2.59  216 |   +0.10 1516 |  +12.89  574 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Kelsey Joens              =  +2.69      427  |   +2.02  352 |   +0.67  989 |   +1.40 1362 |  Villanova
 472  Shayla Smith              =  +2.69      402  |   +1.28  656 |   +1.41  487 |   +4.93 1077 |  Temple
 473  Jacey Boesel              =  +2.69      256  |   +1.55  536 |   +1.14  634 |  +16.13  459 |  Idaho
 474  Molly Lavin               =  +2.67      289  |   +1.12  736 |   +1.55  408 |  +10.66  667 |  Drexel
 475  Aaliyah Roberson          =  +2.67      373  |   +2.99  152 |   -0.32 1916 |  +26.27  180 |  Alabama
 476  Makayla Presser-Palmer    =  +2.67      338  |   +0.88  873 |   +1.79  312 |   +8.38  803 |  Arizona
 477  Kylie Buckley             =  +2.67      263  |   +1.57  526 |   +1.10  666 |   +9.38  733 |  St. Bonaventure
 478  GiGi Battle               =  +2.66      222  |   +1.99  357 |   +0.67  984 |  +24.26  223 |  Indiana
 479  Jillian Huerter           =  +2.66      334  |   +2.51  227 |   +0.15 1472 |  +14.38  522 |  Fairfield
 480  Kylie Torrence            =  +2.66      323  |   +0.53 1141 |   +2.14  212 |  +27.77  144 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Zoe Borter                =  +2.66      309  |   +0.91  854 |   +1.75  325 |  +10.28  678 |  UC Santa Barbara
 482  Marie Outlay              =  +2.66      353  |   +0.47 1184 |   +2.19  194 |   +1.59 1345 |  Detroit Mercy
 483  Lilli Onnela              =  +2.66      354  |   +1.30  647 |   +1.36  514 |   +4.51 1108 |  Davidson
 484  Jordin Blackmon           =  +2.64      337  |   +0.97  818 |   +1.68  353 |  +17.89  392 |  Rice
 485  Ruby Perkins              =  +2.64      390  |   +0.55 1127 |   +2.09  223 |  +16.77  438 |  California
 486  Lourdes Da Silva Costa    =  +2.63      430  |   +1.00  801 |   +1.63  374 |   +8.57  792 |  George Mason
 487  Sitaya Fagan              =  +2.63      229  |   +1.80  425 |   +0.83  858 |  +25.80  194 |  Southern California
 488  Mafalda Monteiro          =  +2.63      271  |   +0.71  991 |   +1.92  280 |   +7.01  906 |  Bowling Green
 489  Laniah Wills              =  +2.61      220  |   +2.70  197 |   -0.09 1728 |  +22.92  254 |  Butler
 490  Addison Bjorn             =  +2.60      241  |   +2.85  178 |   -0.24 1864 |  +29.21  119 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Breanna Williams          =  +2.60      252  |   +2.75  192 |   -0.15 1779 |  +10.77  662 |  Arizona
 492  Lily Zeinstra             =  +2.60      466  |   +1.53  540 |   +1.06  687 |   +0.01 1484 |  FGCU
 493  Rhema Collins             =  +2.59      310  |   +1.23  680 |   +1.35  515 |   +8.86  770 |  Texas Tech
 494  Nevaeh Thomas             =  +2.58      414  |   +2.12  324 |   +0.46 1147 |  +12.75  577 |  Illinois St.
 495  Daniah Trammell           =  +2.57      249  |   +1.00  802 |   +1.57  401 |  +16.68  439 |  Arkansas
 496  Jessica Peterson          =  +2.56      369  |   +0.71  990 |   +1.85  299 |  +11.30  643 |  Auburn
 497  Josephine Fontana         =  +2.56      366  |   +1.56  527 |   +1.00  733 |  +14.79  503 |  Richmond
 498  Syvannah Dawson           =  +2.55      328  |   +2.28  288 |   +0.27 1343 |  +17.15  426 |  St. John's (NY)
 499  Queen Ikhiuwu             =  +2.55      249  |   +0.96  821 |   +1.59  390 |  +19.83  327 |  Rhode Island
 500  Taylor Barnes             =  +2.55      415  |   +1.56  531 |   +0.99  742 |  +16.16  457 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Jasmine Bascoe            =  +2.54      540  |   +2.15  315 |   +0.39 1224 |   +0.89 1403 |  Villanova
 502  Kyra Bruyndoncx           =  +2.54      400  |   +1.71  460 |   +0.82  861 |   +5.78  992 |  Davidson
 503  Achol Akot                =  +2.53      270  |   +1.29  653 |   +1.24  568 |  +14.69  506 |  North Carolina
 504  Grace Kingery             =  +2.53      476  |   +1.00  803 |   +1.53  421 |   -1.12 1596 |  Ball St.
 505  Meghan Schultz            =  +2.53      232  |   +0.60 1088 |   +1.93  275 |  +12.29  604 |  Green Bay
 506  Maya Anderson             =  +2.53      162  |   +0.72  979 |   +1.80  309 |  +29.68  111 |  Ole Miss
 507  Ja'Quoia Jones-Brown      =  +2.52      322  |   +2.08  342 |   +0.45 1166 |  +15.56  478 |  James Madison
 508  S'Mya Nichols             =  +2.52      431  |   +1.68  476 |   +0.84  846 |   +7.25  879 |  Kansas
 509  Alexia Bujold             =  +2.52      431  |   +1.54  538 |   +0.98  745 |   +2.03 1312 |  UAlbany
 510  Nastja Claessens          =  +2.52      508  |   +0.26 1335 |   +2.26  176 |  +13.87  533 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Caya Smith                =  +2.51      332  |   +1.58  521 |   +0.94  783 |  +25.96  187 |  Oklahoma
 512  Ines Goryanova            =  +2.51      173  |   +2.12  325 |   +0.40 1214 |  +34.53   61 |  Baylor
 513  Destiny Agubata           =  +2.51      506  |   +1.90  386 |   +0.61 1043 |   +6.65  932 |  Georgetown
 514  Halle Vice                =  +2.51      145  |   +0.51 1156 |   +2.00  254 |  +17.17  423 |  Marquette
 515  Anya McKenzie             =  +2.51      233  |   +1.44  587 |   +1.07  684 |  +12.23  608 |  New Hampshire
 516  Sydney Benally            =  +2.50      384  |   +1.63  496 |   +0.88  824 |  +17.35  417 |  BYU
 517  Maggie Mendelson          =  +2.50      307  |   +0.57 1113 |   +1.93  274 |   +9.08  754 |  Pepperdine
 518  Jaya McClure              =  +2.49      107  |   +0.76  945 |   +1.73  338 |  +17.46  413 |  Miami (OH)
 519  Riley Weiss               =  +2.49      467  |   +2.43  255 |   +0.06 1562 |   +7.05  899 |  Columbia
 520  Dionna Gray               =  +2.49      222  |   -0.48 1990 |   +2.97   63 |  +14.64  509 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Kate Hollifield           =  +2.49      322  |   +1.38  617 |   +1.11  658 |  +12.97  570 |  Western Caro.
 522  Crystal Henderson         =  +2.48      511  |   +1.21  692 |   +1.27  554 |  +18.58  367 |  Texas St.
 523  Brittani Wells            =  +2.48      397  |   +1.44  586 |   +1.04  708 |  +17.07  430 |  Louisiana Tech
 524  Julia Coleman             =  +2.48      402  |   +2.46  249 |   +0.02 1607 |  +13.17  560 |  UIC
 525  Jasia Ross                =  +2.48      224  |   +0.42 1221 |   +2.06  234 |   +9.34  737 |  Austin Peay
 526  BO.FROST                  =  +2.48      127  |   +1.29  654 |   +1.19  605 |  +19.94  322 |  Georgetown
 527  Delaney Gibb              =  +2.48      357  |   +1.94  370 |   +0.53 1102 |  +16.03  462 |  BYU
 528  Alexis Black              =  +2.47      135  |   +1.20  699 |   +1.28  553 |  +15.76  470 |  Fordham
 529  Heather Baymon            =  +2.46      351  |   +2.11  331 |   +0.35 1263 |   +1.48 1356 |  Northern Colo.
 530  Aurora Sørbye             =  +2.46      388  |   +2.93  159 |   -0.48 2074 |  +10.33  677 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Kendall Bennett           =  +2.46      435  |   +1.77  440 |   +0.68  978 |   +1.04 1392 |  Binghamton
 532  Zawadi Ogot               =  +2.45      303  |   +0.89  863 |   +1.56  403 |  +15.58  477 |  Fresno St.
 533  Ally Sweeney              =  +2.45      520  |   +2.32  281 |   +0.13 1486 |  +11.85  622 |  Richmond
 534  Alexa Kinas               =  +2.44      420  |   +0.70 1004 |   +1.74  331 |  +17.05  431 |  Tulsa
 535  Blanca Thomas             =  +2.44      224  |   +1.11  743 |   +1.33  526 |  +17.97  389 |  North Carolina
 536  Quanirah Montague         =  +2.43      246  |   +0.79  931 |   +1.64  368 |  +10.88  656 |  Auburn
 537  Mailien Rolf              =  +2.43      362  |   +1.23  682 |   +1.20  601 |   +9.47  726 |  SMU
 538  Saniyah Craig             =  +2.43      414  |   +1.86  401 |   +0.57 1073 |   +4.75 1089 |  Temple
 539  Aniah Smith               =  +2.42      220  |   +2.74  194 |   -0.31 1907 |   -0.37 1518 |  Jacksonville
 540  Tiffany Barbosa           =  +2.42      179  |   +2.26  290 |   +0.17 1456 |  +14.56  513 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jana El Alfy              =  +2.41      168  |   +1.02  789 |   +1.39  498 |  +15.10  491 |  UConn
 542  Isi Etute                 =  +2.41      282  |   +1.86  400 |   +0.55 1087 |  +25.87  190 |  Texas
 543  Destiny Thomas            =  +2.41      199  |   +2.78  187 |   -0.38 1959 |  +20.12  315 |  Murray St.
 544  Gabby Spink               =  +2.41      287  |   +0.62 1074 |   +1.79  311 |   +5.69  996 |  Saint Louis
 545  Kaylah Turner             =  +2.39      441  |   +2.38  264 |   +0.01 1620 |   +3.82 1158 |  Temple
 546  Aniah Alexis              =  +2.39      443  |   +0.32 1288 |   +2.07  233 |  +15.03  493 |  Rice
 547  Divine Bourrage           =  +2.39      176  |   +1.26  665 |   +1.13  642 |  +35.33   50 |  Illinois
 548  Alisha Peavy              =  +2.39      312  |   +1.29  652 |   +1.10  670 |  +17.42  415 |  Tulsa
 549  Eris Lester               =  +2.39      193  |   +2.31  283 |   +0.08 1542 |  +16.97  433 |  Virginia
 550  Johanna Potter            =  +2.39      233  |   +0.13 1431 |   +2.25  177 |   +9.31  740 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Lucía Martínez López      =  +2.38      204  |   +1.07  764 |   +1.32  533 |  +13.53  549 |  Miami (OH)
 552  Sintija Aukštikalnytė     =  +2.38      245  |   +2.09  336 |   +0.29 1327 |  +16.31  453 |  Virginia
 553  Bralyah Miller            =  +2.38      170  |   +1.62  502 |   +0.76  914 |   +7.48  865 |  North Texas
 554  Sophie Swanson            =  +2.38      427  |   +1.70  468 |   +0.68  976 |   +9.12  749 |  Dayton
 555  Noa Morro                 =  +2.37      196  |   +0.18 1392 |   +2.19  193 |  +39.14   27 |  LSU
 556  Tutu Clayton              =  +2.37      425  |   +1.38  619 |   +0.99  737 |  +12.07  616 |  UIC
 557  Jordan Hunter             =  +2.37      324  |   +1.03  784 |   +1.34  521 |   +6.98  912 |  Memphis
 558  Lauryn Madsen             =  +2.37      293  |   +1.07  765 |   +1.30  542 |   +7.04  900 |  UC Irvine
 559  Rachel Thatcher           =  +2.36      376  |   +1.61  510 |   +0.76  922 |   +8.81  775 |  Penn
 560  Milena Lund               =  +2.34      223  |   +2.23  296 |   +0.11 1504 |   +8.62  787 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Candy Edokpaigbe          =  +2.34      425  |   +0.47 1180 |   +1.87  293 |   +8.13  819 |  San Francisco
 562  Cassidy Geddes            =  +2.34      289  |   +0.03 1523 |   +2.31  164 |   +7.99  830 |  William & Mary
 563  Lauren Olsen              =  +2.34      356  |   +2.59  217 |   -0.25 1869 |   +8.19  815 |  California Baptist
 564  Saniya Burks              =  +2.33      458  |   +1.33  641 |   +1.01  724 |  +18.81  359 |  Texas St.
 565  TaTianna Stovall          =  +2.32      305  |   +1.83  418 |   +0.49 1125 |  +10.05  690 |  Chattanooga
 566  Alancia Ramsey            =  +2.31      290  |   +1.54  537 |   +0.77  908 |  +22.16  271 |  Pittsburgh
 567  Maggie Taylor             =  +2.31      185  |   +1.10  746 |   +1.21  591 |   +6.37  956 |  Drake
 568  Olivia Leung              =  +2.30      458  |   +1.26  663 |   +1.04  709 |   +8.56  793 |  Dayton
 569  Anala Nelson              =  +2.30      344  |   +0.93  839 |   +1.37  507 |   +9.70  713 |  ETSU
 570  Chelby Jordan             =  +2.30      427  |   +1.84  407 |   +0.46 1156 |   -4.38 1897 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  McKenzie Mathurin         =  +2.30      442  |   +3.34  107 |   -1.05 2580 |  +11.59  628 |  Missouri
 572  Trynce Taylor             =  +2.29      275  |   +0.20 1381 |   +2.10  222 |  +15.46  481 |  James Madison
 573  EJ Bender                 =  +2.28      230  |   +2.44  254 |   -0.16 1785 |   +4.05 1143 |  Villanova
 574  Riley Grohman             =  +2.27      228  |   +1.32  644 |   +0.96  770 |  +15.95  467 |  Abilene Christian
 575  Martina Anyango           =  +2.27      263  |   +1.20  696 |   +1.07  685 |  +12.34  598 |  Texas Tech
 576  Brooklynn Renn            =  +2.27      291  |   +0.96  823 |   +1.31  537 |   +8.87  768 |  Kansas
 577  Grace Ndubueze            =  +2.27      151  |   +0.65 1043 |   +1.62  377 |  +25.89  189 |  Mississippi St.
 578  Mya Moore                 =  +2.26      421  |   +1.11  740 |   +1.15  631 |   +2.46 1280 |  Creighton
 579  Jelena Bulajic            =  +2.26      429  |   +1.89  391 |   +0.38 1242 |   +9.42  729 |  Purdue
 580  Tayla Thomas              =  +2.26      258  |   +2.20  303 |   +0.06 1567 |  +23.14  251 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Tatum West                =  +2.26      316  |   +1.20  697 |   +1.06  692 |   +0.90 1401 |  Northern Colo.
 582  Aima Ofunrein             =  +2.26      298  |   +1.67  481 |   +0.59 1056 |   +3.14 1220 |  Brown
 583  Imani Lester              =  +2.26      226  |   +0.45 1193 |   +1.81  308 |  +20.47  308 |  Rutgers
 584  Ella Johnson              =  +2.26      208  |   -0.86 2320 |   +3.12   51 |   +7.66  857 |  Montana St.
 585  Mackenzie Shivers         =  +2.26      138  |   +1.05  775 |   +1.20  598 |  +15.81  468 |  Oregon St.
 586  Brooke Coffey             =  +2.25      133  |   +0.28 1324 |   +1.97  260 |  +37.88   33 |  Alabama
 587  Divine Dibula             =  +2.25      252  |   +1.55  535 |   +0.70  964 |   +9.87  704 |  Monmouth
 588  Blair Baugus              =  +2.25      483  |   +0.59 1091 |   +1.66  361 |   +3.45 1188 |  Middle Tenn.
 589  Julianna LaMendola        =  +2.25      322  |   +1.73  455 |   +0.52 1110 |   +8.90  767 |  Miami (OH)
 590  Callin Hake               =  +2.24      353  |   +1.70  463 |   +0.54 1096 |  +17.80  398 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  McKenna Murphy            =  +2.24      376  |   +1.82  420 |   +0.41 1199 |  +14.04  527 |  Colorado St.
 592  Jayda Brown               =  +2.24      311  |   +0.30 1313 |   +1.94  271 |  +20.63  303 |  Tulane
 593  Samantha Voll             =  +2.23      278  |   +1.30  650 |   +0.93  784 |   +3.16 1219 |  St. Thomas (MN)
 594  Sa'Myah Smith             =  +2.23      292  |   +1.62  501 |   +0.61 1037 |  +22.79  257 |  Oklahoma
 595  JBionna Robinson          =  +2.23      120  |   +0.01 1536 |   +2.22  184 |  +17.48  412 |  Georgetown
 596  Abigail Wright            =  +2.23      396  |   +1.23  681 |   +0.99  736 |   +3.87 1151 |  Harvard
 597  Kennedy Austin            =  +2.23      270  |   +1.46  576 |   +0.77  912 |   +9.55  719 |  UMBC
 598  Maya Hernandez            =  +2.22      357  |   +1.43  588 |   +0.79  885 |   +8.58  790 |  LMU (CA)
 599  Hannah Kohn               =  +2.22      438  |   +2.33  277 |   -0.10 1741 |  +14.03  528 |  South Fla.
 600  Charnelle Hoof            =  +2.22      284  |   +0.02 1527 |   +2.19  195 |   +2.84 1249 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Anna Shreeve              =  +2.21      257  |   -0.57 2071 |   +2.78   86 |   +7.23  880 |  Utah Valley
 602  Sharni Reisinger          =  +2.21      368  |   +0.74  962 |   +1.47  454 |   +7.42  871 |  Davidson
 603  Lauren Whittaker          =  +2.20      382  |   +0.86  882 |   +1.34  520 |   +4.22 1131 |  Gonzaga
 604  Marisa Frost              =  +2.19      355  |   +2.48  241 |   -0.29 1893 |   +1.87 1323 |  North Dakota St.
 605  Jalynn Bristow            =  +2.19      419  |   +0.53 1138 |   +1.66  360 |   +9.52  724 |  Texas Tech
 606  Anna Liepina              =  +2.19      183  |   +1.15  720 |   +1.04  712 |  +25.84  192 |  Miami (FL)
 607  LA Sneed                  =  +2.19      219  |   +1.93  374 |   +0.26 1363 |  +25.01  207 |  Oklahoma St.
 608  Cristina Parrella         =  +2.19      140  |   +0.57 1112 |   +1.62  380 |  +13.64  544 |  Princeton
 609  Eva Ruse                  =  +2.18      391  |   +1.99  355 |   +0.19 1431 |   +6.12  972 |  San Diego
 610  Aaliyah Blanchard         =  +2.18      425  |   +0.89  866 |   +1.29  548 |   +3.01 1232 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Latazia Williamson        =  +2.17      291  |   +1.21  694 |   +0.96  762 |   +7.79  848 |  South Dakota
 612  MacKenzie Givens          =  +2.17      343  |   +1.49  564 |   +0.68  975 |   +6.29  963 |  Marquette
 613  Lily Carmody              =  +2.17      489  |   +1.59  517 |   +0.58 1063 |   +5.48 1016 |  Northwestern
 614  Anyla Herbert             =  +2.16      370  |   +1.49  560 |   +0.66  993 |   +6.78  926 |  Iona
 615  Kalysta Martin            =  +2.16      283  |   +0.73  971 |   +1.42  480 |   +3.09 1226 |  North Texas
 616  Daniela López             =  +2.16      350  |   +0.27 1327 |   +1.88  287 |   +8.39  802 |  ETSU
 617  Mackenzie Pettinelli      =  +2.15      315  |   +0.85  895 |   +1.30  543 |   +7.91  840 |  St. Bonaventure
 618  Ebele Mbagwu              =  +2.15      105  |   +1.09  752 |   +1.06  689 |  +11.77  623 |  Montana St.
 619  Amy Terrian               =  +2.15      273  |   +0.54 1132 |   +1.60  385 |  +19.69  328 |  Michigan St.
 620  Maggie Warpus             =  +2.15      267  |   +0.90  861 |   +1.25  566 |   +6.44  949 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Emily McElmurry           =  +2.15      315  |   +1.61  506 |   +0.53 1103 |   +9.40  730 |  Eastern Wash.
 622  Chloe Spreen              =  +2.14      177  |   +1.19  702 |   +0.95  774 |  +12.96  571 |  Illinois St.
 623  Sahnya Jah                =  +2.14      242  |   +0.74  968 |   +1.40  493 |   +8.48  799 |  Cincinnati
 624  Averie Lower              =  +2.13      212  |   +1.38  620 |   +0.75  926 |  +22.16  272 |  Arizona St.
 625  Brooke Zartman            =  +2.13      173  |   -0.02 1567 |   +2.15  211 |  +17.49  411 |  Miami (OH)
 626  Olivia Anderson           =  +2.12      179  |   +0.59 1094 |   +1.53  420 |  +13.33  556 |  UC Santa Barbara
 627  Keiara Curtis             =  +2.12      259  |   +1.93  373 |   +0.19 1433 |   +2.99 1236 |  New Mexico
 628  Neleigh Gessert           =  +2.11      313  |   +1.39  613 |   +0.72  945 |   +3.38 1191 |  Creighton
 629  Anne Bair                 =  +2.11      365  |   +1.70  465 |   +0.41 1203 |   +7.00  909 |  George Washington
 630  Trystan James             =  +2.10      303  |   +2.68  205 |   -0.58 2155 |   +3.42 1189 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Tyreona Sibley            =  +2.10      239  |   +1.25  674 |   +0.86  837 |  +19.30  337 |  Georgia
 632  Cyanne Coe                =  +2.10      254  |   -0.19 1740 |   +2.30  168 |  +13.35  555 |  Fairfield
 633  Vittoria Blasigh          =  +2.10      561  |   +1.91  382 |   +0.19 1434 |   +7.54  862 |  UCF
 634  Danielle Osho             =  +2.09      346  |   +1.06  766 |   +1.03  715 |   +9.99  693 |  Auburn
 635  Somto Okafor              =  +2.09      169  |   +0.88  871 |   +1.21  589 |  +11.63  626 |  UCLA
 636  Kassie Ingram             =  +2.09      371  |   +0.59 1098 |   +1.50  440 |   +7.21  883 |  Marshall
 637  Aina Cargol               =  +2.09      441  |   +0.76  944 |   +1.33  527 |   +8.02  828 |  San Francisco
 638  Lilly Taulelei            =  +2.09      254  |   +0.92  846 |   +1.16  619 |  +17.80  397 |  Rice
 639  Baylee Lowder             =  +2.08      179  |   +1.32  642 |   +0.75  924 |   +4.21 1132 |  Coastal Carolina
 640  Sophie Glancey            =  +2.08      369  |   +2.32  279 |   -0.25 1865 |   +2.60 1269 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Chrysta Narcisse          =  +2.08      353  |   +0.00 1542 |   +2.07  230 |  +10.49  672 |  Southern Miss.
 642  Caitlin Staley            =  +2.07      137  |   +1.22  687 |   +0.85  839 |  +34.07   62 |  Alabama
 643  Alicia Newell             =  +2.07      389  |   +1.24  678 |   +0.83  852 |   +6.28  964 |  George Washington
 644  Juliann Woodard           =  +2.06      497  |   +0.86  887 |   +1.20  595 |   +7.20  886 |  High Point
 645  Harmonie Ware             =  +2.06      207  |   +0.53 1139 |   +1.53  425 |  +19.30  336 |  Georgia
 646  Heidi Williams            =  +2.05      347  |   +1.06  768 |   +0.99  738 |   +7.63  858 |  UMBC
 647  Kendall Alexander         =  +2.05      158  |   -0.64 2137 |   +2.69   97 |   -3.04 1765 |  N.C. Central
 648  Alexis Bordas             =  +2.05      130  |   +0.71  988 |   +1.34  519 |  +26.94  160 |  West Virginia
 649  Peyton Gerdes             =  +2.05      428  |   +0.95  830 |   +1.10  669 |   +8.29  810 |  High Point
 650  Jaleesa Molina            =  +2.05      254  |   -0.13 1677 |   +2.17  203 |  +11.50  633 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Hannah Linthacum          =  +2.05      277  |   +1.46  578 |   +0.59 1059 |  +10.91  651 |  Missouri St.
 652  Aubrey Shaw               =  +2.05      189  |   +0.26 1339 |   +1.78  314 |   +9.38  732 |  Harvard
 653  Nylah Wilson              =  +2.04      242  |   +0.86  892 |   +1.18  608 |  +16.11  460 |  West Virginia
 654  Koko Akridge              =  +2.03      358  |   -0.05 1597 |   +2.08  228 |   +7.60  861 |  Sacramento St.
 655  Hannah Wickstrom          =  +2.03      518  |   +1.95  368 |   +0.08 1539 |   +7.50  864 |  Purdue
 656  Aniss Tagayi              =  +2.03      343  |   +1.09  754 |   +0.95  778 |   +0.07 1479 |  Ball St.
 657  Zania Socka-Nguemen       =  +2.03      313  |   +0.56 1124 |   +1.47  453 |  +19.39  335 |  Indiana
 658  Sarah Taub                =  +2.03      156  |   -0.27 1809 |   +2.30  167 |   +2.60 1268 |  McNeese
 659  Gift Ezekiel              =  +2.03      149  |   +1.43  591 |   +0.60 1047 |  +21.94  278 |  Iowa St.
 660  Amber Tretter             =  +2.02      290  |   +1.10  747 |   +0.92  790 |   +9.84  708 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Ella Uriarte              =  +2.01      340  |   +0.92  849 |   +1.09  673 |  +13.47  552 |  Idaho
 662  Natasa Tausova            =  +2.01      258  |   +2.10  334 |   -0.09 1724 |  +10.04  691 |  San Francisco
 663  Alyse Aby                 =  +2.01      236  |   -0.03 1580 |   +2.04  238 |  +10.21  681 |  Eastern Wash.
 664  Kendall Carruthers        =  +2.01      273  |   +0.94  835 |   +1.07  683 |   +5.66  999 |  Toledo
 665  Giana Hoddinott           =  +2.01      236  |   +0.93  844 |   +1.08  679 |  +10.05  689 |  Rider
 666  Natalie Wetzel            =  +2.00      239  |   +2.08  340 |   -0.08 1717 |  +24.48  216 |  Miami (FL)
 667  Emily McDonald            =  +2.00      223  |   +1.71  459 |   +0.29 1330 |  +31.64   83 |  Kentucky
 668  Logyn Greer               =  +2.00      355  |   +1.03  787 |   +0.97  756 |  +10.60  668 |  Colorado
 669  Kayla Cooper              =  +2.00      485  |   +1.69  472 |   +0.31 1308 |   +6.29  962 |  Southern Ill.
 670  Lea Bartelme              =  +2.00      288  |   +0.88  876 |   +1.12  652 |  +14.94  497 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Amiya Joyner              =  +1.99      191  |   +1.69  469 |   +0.30 1318 |  +28.45  130 |  Louisville
 672  LaNae' Corbett            =  +1.99      269  |   -0.54 2053 |   +2.53  122 |   +8.09  821 |  Elon
 673  McKynnlie Dalan           =  +1.99      210  |   +1.42  595 |   +0.57 1070 |   +8.36  806 |  Gonzaga
 674  Zoe Brooks                =  +1.98      337  |   +1.14  726 |   +0.84  847 |   +9.18  745 |  NC State
 675  Gina Davorija             =  +1.98      413  |   +3.40  101 |   -1.42 2795 |   +6.55  940 |  DePaul
 676  Maya Braxton-Young        =  +1.97      352  |   +0.92  847 |   +1.05  699 |   +7.79  847 |  New Hampshire
 677  JaNyla Bush               =  +1.97      294  |   +0.26 1340 |   +1.71  343 |   +8.33  808 |  Missouri St.
 678  Jasleen Green             =  +1.97      354  |   +2.95  155 |   -0.98 2519 |   +6.78  927 |  Arizona
 679  La'Nya Foster             =  +1.97      347  |   +2.42  256 |   -0.45 2044 |   +7.02  903 |  Georgia Tech
 680  Journee Hampton           =  +1.97      297  |   +0.65 1041 |   +1.32  532 |   +2.86 1244 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Alicia Mitchell           =  +1.96      128  |   +1.25  675 |   +0.72  951 |  +14.92  498 |  Columbia
 682  Katie Reed                =  +1.96      207  |   +1.79  429 |   +0.17 1453 |  +19.00  350 |  Murray St.
 683  Shelley Duchemin          =  +1.96      211  |   +0.16 1413 |   +1.80  310 |   +3.21 1216 |  Seattle U
 684  Stella Szabo              =  +1.96      295  |   +2.11  328 |   -0.15 1783 |   +1.55 1348 |  Pacific
 685  Leah Brooks               =  +1.96      201  |   +0.80  927 |   +1.16  617 |  +30.55   97 |  Alabama
 686  Alyssa Sand               =  +1.96      303  |   +0.75  954 |   +1.21  593 |   +2.43 1285 |  St. Thomas (MN)
 687  Haven Ford                =  +1.96      438  |   +2.96  153 |   -1.00 2542 |  +12.49  592 |  Murray St.
 688  Kinley Asp                =  +1.96      420  |   +1.45  581 |   +0.50 1116 |   +3.83 1157 |  Marquette
 689  Opal Bird                 =  +1.95      386  |   +0.80  920 |   +1.15  632 |   +7.16  890 |  Wake Forest
 690  Kennedy Henry             =  +1.94      521  |   +2.65  207 |   -0.70 2279 |   +0.09 1477 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Ivana Krajina             =  +1.94      106  |   +0.32 1296 |   +1.62  379 |  +21.04  295 |  LMU (CA)
 692  Edessa Noyan              =  +1.94      164  |   +1.95  369 |   -0.01 1639 |  +27.52  148 |  Nebraska
 693  Skylar Jones              =  +1.94      271  |   +1.98  359 |   -0.05 1674 |  +21.25  291 |  Baylor
 694  Ella Weaver               =  +1.93      338  |   +0.39 1246 |   +1.55  411 |   +5.68  998 |  Toledo
 695  Key Roseby                =  +1.93      449  |   +1.88  393 |   +0.05 1573 |   +8.91  765 |  UCF
 696  Niamya Holloway           =  +1.93      333  |   -0.06 1607 |   +1.99  257 |   +2.58 1271 |  Creighton
 697  Avery Wagner              =  +1.93      357  |   +0.41 1227 |   +1.52  429 |   +3.49 1185 |  Purdue Fort Wayne
 698  Taliyah Logwood           =  +1.92      249  |   +1.53  542 |   +0.39 1226 |   +6.53  943 |  Temple
 699  Lilly Williams            =  +1.91      122  |   +0.93  838 |   +0.98  750 |  +29.63  112 |  Michigan St.
 700  Clarence Djuela           =  +1.91      106  |   +0.41 1228 |   +1.50  438 |  +19.55  331 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Emilija Dakic             =  +1.91      147  |   +0.75  953 |   +1.15  628 |  +21.34  288 |  Iowa St.
 702  Kyndal Walker             =  +1.91      218  |   +0.74  957 |   +1.16  620 |   +0.14 1472 |  Georgia Tech
 703  Dally Moreno              =  +1.90      170  |   +1.01  796 |   +0.89  813 |   +5.04 1065 |  Howard
 704  Natalia Martinez          =  +1.90      450  |   +0.86  889 |   +1.04  706 |   +5.90  984 |  San Diego St.
 705  Ines Bettencourt          =  +1.90      394  |   +0.45 1196 |   +1.45  465 |   +3.35 1197 |  Gonzaga
 706  Camryn Runner             =  +1.90      427  |   +1.59  515 |   +0.30 1315 |  +12.61  585 |  Colorado St.
 707  Hailey Adams              =  +1.90      447  |   -0.44 1968 |   +2.34  156 |  +13.64  545 |  Rice
 708  Alyssa Jackson            =  +1.89      254  |   +1.16  714 |   +0.73  940 |   +9.46  727 |  San Diego St.
 709  Natassja Kolff            =  +1.89      106  |   +0.32 1290 |   +1.57  402 |  +29.97  106 |  Rutgers
 710  Jaeden Pratt              =  +1.88      296  |   +0.66 1032 |   +1.22  585 |  +13.48  551 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Natalya Hodge             =  +1.88      295  |   +0.38 1249 |   +1.50  443 |  +13.87  534 |  Missouri
 712  Kaylinn Bethea            =  +1.88      267  |   +1.92  379 |   -0.04 1666 |   +3.27 1206 |  Saint Joseph's
 713  Emmy Ersdala              =  +1.88      109  |   +0.61 1076 |   +1.26  559 |   +9.39  731 |  UC Davis
 714  Erin Martin               =  +1.87      113  |   -0.15 1702 |   +2.03  244 |   -6.75 2096 |  Tennessee St.
 715  Miriley Simon             =  +1.87      275  |   +1.16  719 |   +0.72  953 |   +3.25 1212 |  North Dakota St.
 716  Dyani Ananiev             =  +1.87      316  |   +1.73  452 |   +0.13 1484 |   +7.92  837 |  Portland
 717  Gabby Casey               =  +1.86      393  |   +1.88  392 |   -0.02 1652 |   +1.21 1381 |  Saint Joseph's
 718  Michaela Fairwell         =  +1.86      154  |   +1.89  389 |   -0.03 1662 |  +12.78  576 |  UC San Diego
 719  Manuella Alves            =  +1.86      213  |   +1.06  767 |   +0.79  882 |  +31.06   93 |  Illinois
 720  Laylah Reese              =  +1.85      326  |   -0.11 1657 |   +1.96  264 |   +0.93 1400 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Erica Moon                =  +1.85      340  |   +0.59 1089 |   +1.26  562 |   +4.75 1090 |  Georgia Tech
 722  Chloe Dix                 =  +1.85      170  |   +1.17  708 |   +0.67  981 |   +9.17  747 |  Columbia
 723  Izzie Harms               =  +1.85      174  |   +0.11 1452 |   +1.74  332 |  +13.51  550 |  Boise St.
 724  Grace McDonough           =  +1.85      335  |   +1.19  704 |   +0.66  995 |  +12.19  612 |  James Madison
 725  Ashley Redd               =  +1.85      235  |   -0.35 1886 |   +2.20  192 |   +3.12 1223 |  Binghamton
 726  Brooke Walker             =  +1.84      165  |   +0.99  807 |   +0.85  840 |  +17.10  429 |  Colorado
 727  Nyadieng Yiech            =  +1.84      397  |   +1.45  583 |   +0.39 1218 |   +6.61  934 |  Grand Canyon
 728  Kayleigh Heckel           =  +1.84      166  |   +1.39  612 |   +0.45 1160 |   +9.85  705 |  UConn
 729  Ana Pinheiro              =  +1.84      290  |   +0.64 1050 |   +1.19  602 |  +14.69  505 |  Idaho
 730  Sarah Owona               =  +1.84      374  |   +0.88  874 |   +0.96  767 |   +8.70  784 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Florence Dallow           =  +1.83      251  |   +1.42  592 |   +0.41 1205 |  +11.29  644 |  Portland
 732  Taylor Henderson          =  +1.83      466  |   +1.71  461 |   +0.13 1489 |   +7.13  893 |  Purdue
 733  Vanessa McManus           =  +1.83      190  |   +1.49  565 |   +0.34 1276 |  +10.88  655 |  Monmouth
 734  Fiona Madigan             =  +1.83      120  |   +0.60 1083 |   +1.22  582 |   +3.64 1174 |  NIU
 735  Inia Jones                =  +1.82      262  |   +2.25  291 |   -0.43 2018 |   +5.22 1047 |  Bradley
 736  Laura Williams            =  +1.81      240  |   -0.03 1575 |   +1.84  303 |  +20.21  314 |  Southern California
 737  Molly Rullo               =  +1.81      368  |   +1.35  634 |   +0.46 1157 |   +6.52  944 |  Drexel
 738  Gabby Grantham-Medley     =  +1.81      363  |   +1.65  488 |   +0.16 1463 |   +5.60 1005 |  Duquesne
 739  Shannon Blacher           =  +1.81      305  |   +0.20 1383 |   +1.61  382 |   -2.52 1706 |  Southern Ind.
 740  Malia Lenz                =  +1.80      123  |   +1.05  777 |   +0.75  927 |  +16.64  442 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Marley Bell               =  +1.80      193  |   +1.60  512 |   +0.21 1416 |   +2.01 1315 |  Bethune-Cookman
 742  Sophia Gregory            =  +1.80      277  |   -0.16 1705 |   +1.96  265 |   -0.65 1543 |  Liberty
 743  Thalia Shepard            =  +1.80      304  |   -0.21 1755 |   +2.01  251 |   +3.72 1165 |  Towson
 744  Nasi Simmons              =  +1.80      209  |   +0.64 1058 |   +1.16  622 |   +9.11  750 |  Columbia
 745  Taylor Wilson             =  +1.79      314  |   +0.74  965 |   +1.05  695 |   +5.57 1007 |  Army West Point
 746  Dee Alexander             =  +1.78      268  |   +1.81  423 |   -0.02 1653 |   +8.61  788 |  Cincinnati
 747  Alyssa Berry              =  +1.78      215  |   +1.46  579 |   +0.32 1288 |   +5.95  980 |  Purdue Fort Wayne
 748  Skylar Forbes             =  +1.78      381  |   +1.97  362 |   -0.19 1814 |  +13.76  537 |  West Virginia
 749  Kyla Abraham              =  +1.78      152  |   +0.38 1250 |   +1.40  496 |  +26.71  168 |  Baylor
 750  Lydia Ledford             =  +1.78      282  |   +0.38 1255 |   +1.41  490 |   +9.80  710 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Allie Turner              =  +1.77      452  |   +0.60 1086 |   +1.17  614 |   +3.23 1214 |  Gonzaga
 752  Dionne Madjo              =  +1.77      261  |   +1.20  695 |   +0.56 1078 |   +9.88  700 |  San Diego St.
 753  Elli Guiney               =  +1.76      401  |   +0.21 1371 |   +1.55  405 |   +5.45 1021 |  Pepperdine
 754  Lilli Barnes              =  +1.76      374  |   +1.79  431 |   -0.03 1660 |   -0.84 1568 |  Ball St.
 755  Esmeralda Enriquez        =  +1.76      441  |   +1.56  529 |   +0.20 1425 |   +8.98  761 |  Houston
 756  Magdalena Winter          =  +1.75      305  |   -0.25 1780 |   +2.00  253 |  +12.67  581 |  UIC
 757  Tabitha Betson            =  +1.75      194  |   +0.73  969 |   +1.02  721 |  +27.69  147 |  Michigan St.
 758  Kayla King                =  +1.75      180  |   +0.76  947 |   +0.99  739 |  +14.61  510 |  Houston
 759  Raevin Washington         =  +1.75      308  |   +1.50  558 |   +0.25 1368 |   +7.12  895 |  Duquesne
 760  Mimi Thiero               =  +1.75      107  |   +0.63 1069 |   +1.12  646 |  +30.64   96 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Dani Ceseretti            =  +1.75      372  |   +1.83  416 |   -0.09 1723 |   +1.18 1384 |  Villanova
 762  Amaya Stewart             =  +1.75      308  |   +1.41  600 |   +0.34 1281 |  +13.69  542 |  Rhode Island
 763  Aimee Michel              =  +1.74      392  |   +1.37  627 |   +0.38 1240 |   +9.88  702 |  New Mexico St.
 764  Grace Slaughter           =  +1.74      483  |   +2.50  237 |   -0.75 2316 |   +9.91  699 |  Missouri
 765  Amber Bullard             =  +1.74      285  |   +0.39 1239 |   +1.35  517 |   +8.93  764 |  Cincinnati
 766  Theresa Hagans            =  +1.74      503  |   +0.17 1398 |   +1.57  399 |   +7.12  896 |  SMU
 767  Gina Nikola Pirjak        =  +1.74      297  |   +0.15 1416 |   +1.59  395 |  +17.39  416 |  Tulsa
 768  Amandine Amorich          =  +1.74      233  |   +0.15 1420 |   +1.59  392 |   +1.99 1316 |  Loyola Maryland
 769  Raegan McCowan            =  +1.74      466  |   +2.46  248 |   -0.72 2295 |   +7.39  873 |  Houston
 770  Lauryn Swann              =  +1.74      179  |   +0.08 1475 |   +1.66  359 |  +25.09  206 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  London Weaver             =  +1.73      226  |   +0.33 1286 |   +1.40  491 |  +11.58  630 |  Chattanooga
 772  Kylee Fox                 =  +1.73      341  |   +2.23  297 |   -0.50 2086 |   +2.82 1252 |  Santa Clara
 773  Alyssa Ervin              =  +1.73      444  |   +1.13  734 |   +0.61 1041 |   +8.54  797 |  Furman
 774  Mariam Traore             =  +1.72      175  |   +1.70  467 |   +0.03 1596 |  +18.72  360 |  BYU
 775  Alayna Rocco              =  +1.72      180  |   +0.52 1152 |   +1.21  590 |   +7.38  874 |  Harvard
 776  Rieyan DeSouze            =  +1.72      253  |   +0.88  878 |   +0.85  842 |  +12.70  579 |  Texas A&M
 777  Lani Smallwood            =  +1.72      135  |   +0.45 1199 |   +1.28  552 |  +24.25  224 |  Mississippi St.
 778  Mahli Abdouch             =  +1.72      343  |   +1.07  763 |   +0.65 1003 |   +0.59 1431 |  South Dakota St.
 779  Shadasia Brackens         =  +1.72      313  |   +1.01  795 |   +0.70  961 |   +0.00 1486 |  Old Dominion
 780  Asha Sra                  =  +1.71      223  |   -0.63 2132 |   +2.34  155 |  +19.93  325 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kendall Hendrix           =  +1.71      323  |   +0.32 1289 |   +1.39  501 |   -3.10 1768 |  Loyola Chicago
 782  Ashleigh Connor           =  +1.71      386  |   +0.89  868 |   +0.82  863 |  +11.08  647 |  Iowa St.
 783  NYA.ROBERTSON             =  +1.71      226  |   +1.47  574 |   +0.23 1391 |  +23.76  235 |  Tennessee
 784  Shailyn Pinkney           =  +1.70      143  |   -0.03 1576 |   +1.73  336 |   +9.77  711 |  Seton Hall
 785  Ally Hollifield           =  +1.70      343  |   +0.41 1225 |   +1.29  547 |  +10.36  676 |  Western Caro.
 786  Morgan Stewart            =  +1.69      319  |   +1.68  477 |   +0.02 1612 |  +13.16  561 |  Florida St.
 787  Natalia Chavez            =  +1.69      165  |   +1.50  555 |   +0.19 1438 |  +15.74  472 |  Abilene Christian
 788  Gracie Grzesk             =  +1.68      203  |   +2.01  354 |   -0.32 1917 |   +9.07  755 |  Green Bay
 789  Kathy Kersaint            =  +1.68      334  |   +0.43 1217 |   +1.25  564 |   +8.74  778 |  Monmouth
 790  Serenity Lancaster        =  +1.68      112  |   +1.33  639 |   +0.35 1270 |  +22.14  273 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Amor Harris               =  +1.68      216  |   +0.96  819 |   +0.72  954 |   +8.72  780 |  George Washington
 792  Addison Carr              =  +1.68      170  |   +0.18 1390 |   +1.49  444 |  +21.98  276 |  Texas St.
 793  Lilah Moore               =  +1.68      227  |   +0.03 1521 |   +1.65  365 |   +1.62 1343 |  Northern Colo.
 794  Teigh Yeast               =  +1.67      401  |   +0.16 1406 |   +1.51  433 |   +2.16 1303 |  Robert Morris
 795  Mya Johnson               =  +1.67      120  |   +0.90  858 |   +0.77  905 |   +6.84  925 |  Bethune-Cookman
 796  Summer Yancy              =  +1.67      361  |   +0.94  833 |   +0.73  942 |   +5.52 1012 |  George Mason
 797  Grace Galbavy             =  +1.67      273  |   -0.85 2310 |   +2.51  127 |   +9.54  721 |  Wake Forest
 798  Harissoum Coulibaly       =  +1.66      261  |   +0.70 1006 |   +0.97  758 |  +19.53  333 |  Tennessee
 799  Laura Vilcinskas          =  +1.66      146  |   +1.59  519 |   +0.08 1549 |  +29.40  115 |  TCU
 800  Tiara Thompson            =  +1.65      248  |   -0.10 1653 |   +1.75  324 |   +9.88  703 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Brianne Bailey            =  +1.65      144  |   +0.81  918 |   +0.84  843 |   +4.89 1080 |  Montana St.
 802  Taylor Young              =  +1.65      402  |   +1.49  563 |   +0.16 1460 |   +3.12 1224 |  Oregon St.
 803  Deb Okechukwu             =  +1.65      108  |   +0.98  813 |   +0.67  988 |  +14.30  524 |  Stony Brook
 804  Dani Carnegie             =  +1.65      368  |   +1.28  661 |   +0.37 1251 |  +18.85  357 |  Iowa
 805  Emma Briggs               =  +1.64      403  |   +0.01 1540 |   +1.63  372 |   +9.85  706 |  Furman
 806  Jaliya Davis              =  +1.64      458  |   +1.63  494 |   +0.01 1624 |   +6.31  957 |  Kansas
 807  Yohana Fami               =  +1.63      221  |   -0.51 2021 |   +2.15  210 |  +18.40  374 |  St. John's (NY)
 808  Tootie Lockett            =  +1.63      293  |   +1.13  733 |   +0.50 1122 |  +18.25  382 |  Mississippi St.
 809  Beautiful Waheed          =  +1.62      277  |   +0.26 1345 |   +1.37  511 |  +12.35  596 |  Arkansas
 810  Taija Sta. Maria          =  +1.61      341  |   +0.31 1304 |   +1.30  546 |   +6.37  955 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Zara Russell              =  +1.61      205  |   +1.27  662 |   +0.34 1280 |  +15.31  484 |  California
 812  Ainaya Williams           =  +1.61      245  |   +0.13 1432 |   +1.48  451 |   +7.01  905 |  Memphis
 813  Caitlyn Kramer            =  +1.60      328  |   +0.97  815 |   +0.63 1018 |   +0.48 1441 |  Brown
 814  Cori Allen                =  +1.60      284  |   +1.23  683 |   +0.37 1244 |   +8.99  760 |  Dayton
 815  Elisha Dykstra            =  +1.60      248  |   +0.21 1368 |   +1.38  504 |   +0.02 1482 |  Lindenwood
 816  Allie Ziebell             =  +1.59      200  |   +1.51  552 |   +0.08 1533 |  +12.37  595 |  UConn
 817  Brooke McLeod             =  +1.59      342  |   +0.04 1508 |   +1.55  412 |   +8.79  777 |  Dayton
 818  Sinai Douglas             =  +1.59      230  |   +1.46  575 |   +0.12 1491 |   -1.63 1630 |  FGCU
 819  Lala Woods                =  +1.59      171  |   +1.30  651 |   +0.29 1324 |   +6.98  911 |  Maine
 820  Ja'Kahla Craft            =  +1.58      471  |   +0.64 1059 |   +0.95  775 |   +3.53 1183 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Bella Flemings            =  +1.58      294  |   +0.18 1394 |   +1.41  489 |   +7.03  902 |  Duke
 822  Elyn Bowers               =  +1.58      364  |   +1.84  406 |   -0.27 1875 |   +7.78  851 |  Eastern Wash.
 823  Savanna Creal             =  +1.58      278  |   +1.15  723 |   +0.43 1187 |   +7.07  898 |  Vermont
 824  Natalie Picton            =  +1.57      359  |   -0.02 1565 |   +1.59  393 |   +6.94  915 |  Sacramento St.
 825  Kaylea Lacey              =  +1.57      334  |   +0.94  836 |   +0.63 1019 |   +2.21 1301 |  Wichita St.
 826  Jadyn Atchison            =  +1.57      246  |   +1.63  497 |   -0.06 1693 |   -1.13 1598 |  App State
 827  Rhian Stokes              =  +1.56      179  |   -0.43 1956 |   +1.99  255 |   +3.28 1203 |  Saint Joseph's
 828  Aubrey Beckham            =  +1.56      326  |   -0.65 2150 |   +2.21  188 |  +17.17  424 |  Georgia
 829  Julia Karpell             =  +1.56      232  |   +1.00  805 |   +0.56 1077 |   +9.35  735 |  Rider
 830  Jenessa Cotton            =  +1.56      142  |   -0.14 1694 |   +1.70  349 |  +11.50  634 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Lana McCarthy             =  +1.56      266  |   +1.46  580 |   +0.10 1514 |  +15.21  487 |  Fairfield
 832  Jaelynn Housey            =  +1.56      371  |   +0.44 1205 |   +1.12  649 |   +1.24 1376 |  Fla. Atlantic
 833  Maya Aguilar              =  +1.56      245  |   +0.68 1020 |   +0.88  826 |   -4.14 1874 |  Mercyhurst
 834  Aniya Hooker              =  +1.55      345  |   +1.68  473 |   -0.13 1764 |   +2.67 1261 |  Santa Clara
 835  Lamiracle Lebon           =  +1.55      219  |   +0.56 1123 |   +1.00  735 |   +3.62 1178 |  Pacific
 836  Camryn Tade               =  +1.55      372  |   +1.08  758 |   +0.47 1146 |   +5.29 1039 |  Army West Point
 837  Keslyn Secrist            =  +1.55      424  |   +2.15  316 |   -0.60 2174 |  +12.24  607 |  Murray St.
 838  Michelle Ugwah            =  +1.55      225  |   -0.20 1745 |   +1.75  328 |   +8.01  829 |  Eastern Ky.
 839  Kira Reynolds             =  +1.54      206  |   +0.22 1363 |   +1.32  529 |  +13.93  532 |  Colorado
 840  Sarah Rambus              =  +1.54      360  |   +0.99  808 |   +0.55 1088 |  +10.28  679 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Rachel Wirts              =  +1.54      111  |   +0.39 1247 |   +1.15  630 |   +6.29  960 |  Villanova
 842  Bailey Hape               =  +1.53      183  |   +0.27 1332 |   +1.26  558 |   -1.53 1624 |  Samford
 843  Jada Kendrick             =  +1.53      232  |   -1.14 2518 |   +2.67   99 |   +2.66 1264 |  Howard
 844  Teryn Gardner             =  +1.53      361  |   +2.64  208 |   -1.11 2619 |   +3.35 1196 |  Gonzaga
 845  Breona Hurd               =  +1.53      417  |   +1.75  447 |   -0.23 1848 |   +9.34  738 |  Virginia
 846  Laia Crespin Pastor       =  +1.52      382  |   +1.16  715 |   +0.36 1258 |   +6.87  920 |  VCU
 847  Idara Udo                 =  +1.52      315  |   -0.06 1609 |   +1.58  397 |   -0.27 1505 |  UTSA
 848  Winner Bartholomew        =  +1.52      306  |   +0.56 1114 |   +0.96  769 |   +7.71  855 |  Georgetown
 849  Safi Kolliegbo            =  +1.52      312  |   +0.80  924 |   +0.72  950 |   +1.78 1331 |  Delaware
 850  Helen Holley              =  +1.52      229  |   +0.46 1189 |   +1.06  690 |   -0.58 1537 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Anastasija Veljovic       =  +1.52      344  |   -0.81 2285 |   +2.33  160 |   +5.02 1067 |  Fordham
 852  Joy Egbuna                =  +1.51      113  |   +1.03  785 |   +0.48 1135 |  +21.63  283 |  Florida St.
 853  Ella Brow                 =  +1.51      152  |   +1.11  741 |   +0.40 1217 |  +18.19  384 |  Baylor
 854  Jyah LoVett               =  +1.50      292  |   +0.65 1048 |   +0.86  833 |   +4.42 1119 |  Toledo
 855  Louis Volker              =  +1.50      445  |   +1.25  668 |   +0.25 1373 |   +6.21  968 |  DePaul
 856  Jasmyn Cooper-Derba       =  +1.50      498  |   +2.50  234 |   -1.00 2534 |   +4.25 1128 |  Northwestern
 857  Hila Karsh                =  +1.50      214  |   +1.01  798 |   +0.50 1124 |   +6.25  965 |  Xavier
 858  Stephanie Okechukwu       =  +1.50      222  |   +0.07 1482 |   +1.43  476 |  +12.41  593 |  Texas Tech
 859  Dora Kastl                =  +1.50      248  |   +1.39  605 |   +0.11 1510 |   +8.36  807 |  Yale
 860  Lucile Jerome             =  +1.50      455  |   +2.17  312 |   -0.67 2245 |   +3.08 1228 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Desrae Kyles              =  +1.50      242  |   +0.55 1130 |   +0.95  771 |  +19.20  342 |  Ole Miss
 862  Daejah Richmond           =  +1.50      338  |   +0.26 1343 |   +1.24  570 |   +7.48  866 |  Memphis
 863  Kaniya Boyd               =  +1.50      369  |   +0.40 1231 |   +1.10  671 |   +6.90  918 |  Texas A&M
 864  Lucia France              =  +1.50      203  |   +1.13  729 |   +0.37 1255 |   +9.99  692 |  ETSU
 865  Landon Forbes             =  +1.50      220  |   +0.91  852 |   +0.59 1058 |  +10.27  680 |  Missouri St.
 866  Daniele Paunksnyte        =  +1.50      418  |   +1.50  554 |   -0.01 1637 |   +3.89 1149 |  Boston College
 867  Savannah Curry            =  +1.49      280  |   +0.59 1092 |   +0.90  811 |  +13.63  546 |  South Fla.
 868  Loghan Johnson            =  +1.49      171  |   +0.57 1109 |   +0.91  798 |  +12.71  578 |  UNCW
 869  Kloe Froebe               =  +1.49      429  |   +1.64  491 |   -0.15 1782 |  +12.64  584 |  Colorado St.
 870  Elena Alvarez Castellanos =  +1.49      372  |   +0.35 1268 |   +1.13  643 |   +5.32 1036 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Lauren Jacobs             =  +1.48      208  |   +0.59 1101 |   +0.90  809 |  +22.29  268 |  Ole Miss
 872  Marissa Gingrich          =  +1.48      114  |   -0.01 1553 |   +1.49  446 |  +15.51  479 |  NJIT
 873  Kate Amelotte             =  +1.48      233  |   +0.05 1496 |   +1.43  478 |   +1.70 1337 |  Creighton
 874  Kennedy Harris            =  +1.47      289  |   +0.45 1198 |   +1.03  718 |  +14.53  515 |  West Virginia
 875  Caitlyn Martin            =  +1.47      201  |   -0.37 1909 |   +1.84  304 |  +13.58  548 |  Fordham
 876  Kam Herring               =  +1.47      132  |   +1.32  643 |   +0.15 1466 |  +13.08  565 |  Marquette
 877  Solenne Olenga            =  +1.47      259  |   +0.67 1027 |   +0.80  876 |   +0.94 1398 |  Lamar University
 878  Ashlyn Rean               =  +1.47      379  |   +0.37 1262 |   +1.10  663 |  +11.98  620 |  Fresno St.
 879  Angelina Nice             =  +1.47      360  |   -1.03 2433 |   +2.50  128 |   -2.25 1687 |  Radford
 880  Ariel Little              =  +1.47      293  |   +0.68 1017 |   +0.78  890 |   +6.16  969 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Neenah George             =  +1.46      304  |   +1.63  495 |   -0.17 1792 |   -1.56 1626 |  Northern Colo.
 882  Ella Bobe                 =  +1.46      173  |   +1.36  632 |   +0.10 1519 |   -2.83 1742 |  Southern Ind.
 883  Phoenix Stotijn           =  +1.45      340  |   +0.12 1439 |   +1.33  522 |  +10.10  686 |  Auburn
 884  Tahys Da Silva            =  +1.45      319  |   +0.44 1200 |   +1.01  725 |   +9.68  716 |  Texas Tech
 885  Gia Vukona                =  +1.44      142  |   +0.58 1107 |   +0.87  832 |   +5.52 1010 |  Idaho St.
 886  Dymonique Maxie           =  +1.44      289  |   +0.81  915 |   +0.63 1025 |   +4.49 1111 |  UC San Diego
 887  Ella Wigal                =  +1.43      246  |   -1.37 2650 |   +2.80   84 |   -1.42 1617 |  Winthrop
 888  Amirah Anderson           =  +1.43      405  |   +1.96  365 |   -0.53 2122 |  +23.84  234 |  Alabama
 889  Kamie Ellis               =  +1.43      191  |   +1.48  567 |   -0.05 1681 |   +4.55 1104 |  Ohio
 890  Tessa Liggio              =  +1.43      348  |   +1.69  470 |   -0.26 1873 |   +2.13 1306 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Ella Trinkaus             =  +1.43      233  |   +0.50 1159 |   +0.93  788 |   +4.77 1086 |  St. Bonaventure
 892  Sofia Munoz               =  +1.43      184  |   +1.08  759 |   +0.35 1271 |   +9.13  748 |  Georgia Tech
 893  Adrianna Gonzalez         =  +1.43      420  |   +1.39  607 |   +0.04 1589 |   +5.47 1019 |  Iona
 894  Zoey Ward                 =  +1.42      530  |   +2.05  346 |   -0.62 2201 |   +3.85 1154 |  DePaul
 895  Kamora Pruitt             =  +1.42      255  |   -0.11 1660 |   +1.53  422 |   +9.17  746 |  NC State
 896  Emma Schoen               =  +1.42      179  |   +1.16  717 |   +0.26 1353 |  +14.52  516 |  Richmond
 897  Hayleigh Breland          =  +1.42      436  |   +1.39  614 |   +0.04 1587 |   +7.81  846 |  Southern Miss.
 898  Malia Ruud                =  +1.42      284  |   +0.06 1493 |   +1.36  513 |   -1.10 1590 |  Washington St.
 899  Shakira Gresham           =  +1.42      257  |   -0.12 1667 |   +1.54  417 |   +0.40 1446 |  Longwood
 900  Eva Agba                  =  +1.42      270  |   +0.44 1202 |   +0.98  751 |  +11.36  640 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Alaina Williams           =  +1.41      246  |   +0.86  884 |   +0.55 1086 |   +8.73  779 |  UMBC
 902  Kinley Lewis              =  +1.41      184  |   +0.01 1533 |   +1.40  494 |  +11.59  629 |  James Madison
 903  Evelina Otto              =  +1.41      209  |   +0.82  909 |   +0.59 1052 |  +12.52  590 |  Utah
 904  Caterina Piatti           =  +1.41      386  |   +1.84  409 |   -0.43 2015 |   +9.03  757 |  Virginia
 905  Paloma Garcia Rosado      =  +1.41      248  |   -0.12 1672 |   +1.53  423 |   +4.09 1142 |  Hofstra
 906  Julia Dalan               =  +1.41      251  |   +0.44 1204 |   +0.97  761 |  +11.19  646 |  Portland
 907  Ava Uhrich                =  +1.40      412  |   +0.97  816 |   +0.44 1176 |   -0.82 1564 |  Southern Utah
 908  Bryn Martin               =  +1.40      131  |   +0.81  913 |   +0.59 1055 |  +22.69  259 |  Ohio St.
 909  Kobe Johnson              =  +1.40      135  |   +1.08  755 |   +0.32 1302 |   +4.19 1133 |  UTEP
 910  Gabby Robinson            =  +1.40      128  |   -0.06 1612 |   +1.47  456 |   -0.11 1491 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  McKinley Willardson       =  +1.40      233  |   -0.77 2257 |   +2.17  201 |   +7.78  850 |  California Baptist
 912  Karrington Asp            =  +1.39      319  |   +1.18  706 |   +0.21 1413 |   +0.34 1449 |  North Dakota St.
 913  Nicole Ogun               =  +1.39      349  |   +0.56 1119 |   +0.83  854 |   -7.15 2124 |  Utah St.
 914  Emily Eadie               =  +1.38      223  |   +0.69 1009 |   +0.69  967 |   +6.58  936 |  Princeton
 915  Kyla Bryant               =  +1.38      319  |   +0.52 1143 |   +0.85  838 |   +1.40 1363 |  Ga. Southern
 916  Whitley Rogers            =  +1.38      341  |   +1.84  411 |   -0.46 2056 |   +9.83  709 |  Arkansas
 917  Adja Kane                 =  +1.37      398  |   +0.89  865 |   +0.48 1132 |   +8.14  817 |  SMU
 918  Adriana Robles            =  +1.37      351  |   -0.76 2244 |   +2.13  213 |   -0.55 1536 |  UTSA
 919  Ava Schmidt               =  +1.37      109  |   +0.76  943 |   +0.61 1040 |  +16.39  451 |  Santa Clara
 920  Savi Mi                   =  +1.37      190  |   +1.52  545 |   -0.15 1781 |  +10.14  684 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Theresa Biladi            =  +1.37      328  |   +0.72  981 |   +0.65 1006 |   -3.78 1836 |  FDU
 922  Abbey Schreacke           =  +1.37      196  |   +1.48  571 |   -0.11 1743 |  +12.25  606 |  Missouri
 923  GiGi Gamble               =  +1.36      380  |   +1.48  568 |   -0.12 1752 |   +8.07  823 |  Monmouth
 924  Oshauna Holland           =  +1.36      341  |   +2.14  320 |   -0.78 2353 |   +6.31  958 |  Wake Forest
 925  Antonicia Moultrie        =  +1.35      224  |   +0.63 1063 |   +0.72  956 |   +1.26 1373 |  Ohio
 926  Lauren Johnson            =  +1.35      271  |   -0.10 1654 |   +1.45  463 |   +3.01 1233 |  Utah Valley
 927  Alonya Waldon             =  +1.35      203  |   +2.04  347 |   -0.70 2272 |   +0.83 1409 |  North Florida
 928  Praise Egharevba          =  +1.35      167  |   +0.07 1486 |   +1.28  551 |   +4.85 1081 |  UTSA
 929  AVERY.HURST               =  +1.34      350  |   +1.48  570 |   -0.14 1767 |   -5.37 1992 |  Kansas City
 930  Brooklynn Haywood         =  +1.34      339  |   +0.79  929 |   +0.55 1089 |   +7.21  882 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Natalie Fox               =  +1.34      232  |   -0.17 1714 |   +1.50  437 |   +6.66  931 |  William & Mary
 932  J'Niya Weaver             =  +1.33      179  |   +1.24  677 |   +0.10 1526 |   -0.88 1572 |  Jacksonville
 933  Destinee Hooks            =  +1.33      402  |   +0.55 1125 |   +0.78  895 |   +7.68  856 |  Texas Tech
 934  Nataliyah Gray            =  +1.33      245  |   +0.45 1194 |   +0.88  822 |  +16.40  450 |  Tulane
 935  London Caldwell           =  +1.33      170  |   +0.83  906 |   +0.50 1123 |   +4.15 1138 |  Delaware
 936  Chinenye Odenigbo         =  +1.33      280  |   +0.94  832 |   +0.38 1235 |   +5.83  987 |  Massachusetts
 937  Tessa Grady               =  +1.32      308  |   +1.56  528 |   -0.24 1856 |   +1.87 1325 |  Coastal Carolina
 938  Karina Bystry             =  +1.32      248  |   +0.64 1060 |   +0.69  973 |  +18.85  356 |  Butler
 939  Jada Maples               =  +1.32      114  |   +1.06  773 |   +0.26 1356 |  +18.91  354 |  Missouri
 940  Reganne Reardon           =  +1.32      254  |   +1.33  640 |   -0.01 1638 |   +5.22 1044 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Alice Veilleux            =  +1.31      436  |   +1.65  486 |   -0.34 1932 |   -1.35 1611 |  Bradley
 942  Layla-J Cameron           =  +1.31      169  |   +0.62 1070 |   +0.69  971 |   +3.48 1187 |  Central Ark.
 943  Karisma Flores            =  +1.31      215  |   +0.34 1280 |   +0.97  754 |   +8.24  813 |  UC Santa Barbara
 944  Addison Rhodes            =  +1.31      292  |   +2.17  310 |   -0.86 2432 |  +12.33  599 |  Fairfield
 945  Clare Valentine           =  +1.30      280  |   -0.60 2105 |   +1.90  285 |   +2.88 1241 |  Idaho St.
 946  Jamonica Chambers         =  +1.30      113  |   +0.70  996 |   +0.60 1049 |   +0.44 1445 |  Troy
 947  Reyleigh Hess             =  +1.30      279  |   +1.32  645 |   -0.02 1645 |   +8.27  812 |  California Baptist
 948  Lynn Peters               =  +1.30      134  |   +0.74  966 |   +0.56 1080 |   +2.71 1258 |  Liberty
 949  KK Brodie                 =  +1.29      295  |   +0.26 1341 |   +1.04  713 |   -4.93 1955 |  Belmont
 950  Lara Alonso               =  +1.29      282  |   -0.13 1680 |   +1.41  484 |   +3.41 1190 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Mable Doumbia             =  +1.28      229  |   +0.03 1517 |   +1.25  565 |   +7.26  878 |  FIU
 952  Mia Mancini               =  +1.28      362  |   +0.45 1190 |   +0.83  859 |   +7.87  844 |  Bryant
 953  Hillary Dawson            =  +1.28      209  |   +0.90  855 |   +0.38 1241 |  +17.77  400 |  Louisiana Tech
 954  Brooke Fatupaito          =  +1.27      113  |   -0.17 1715 |   +1.44  470 |   +5.19 1049 |  Montana St.
 955  Kate Clarke               =  +1.27      497  |   +0.72  982 |   +0.55 1090 |   +4.51 1107 |  DePaul
 956  Ella Riggs                =  +1.27      228  |   +0.33 1287 |   +0.94  782 |   -8.84 2236 |  Oakland
 957  Maggie Hutka              =  +1.27      250  |   +0.49 1170 |   +0.78  893 |   +2.88 1243 |  Idaho St.
 958  Ja'naya Meyers            =  +1.27      242  |   +1.49  561 |   -0.23 1847 |  -15.99 2645 |  Morgan St.
 959  Zoli Khalil               =  +1.27      291  |   +0.52 1145 |   +0.75  930 |   +2.29 1294 |  Towson
 960  Brooke Bender             =  +1.26      154  |   +0.90  860 |   +0.37 1254 |   +5.47 1018 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Emma Haan                 =  +1.26      361  |   +1.97  364 |   -0.71 2281 |   +5.20 1048 |  Vermont
 962  Angela Carroll            =  +1.26      279  |   +1.26  666 |   +0.00 1628 |   +3.01 1231 |  Arkansas St.
 963  Allison Kaminski          =  +1.26      105  |   +1.43  589 |   -0.17 1794 |   -4.43 1902 |  FDU
 964  Nile Muguira Orbe         =  +1.24      187  |   +0.39 1244 |   +0.86  835 |   +1.90 1319 |  Western Mich.
 965  Tyi Skinner               =  +1.24      324  |   +0.58 1103 |   +0.66  997 |  +11.22  645 |  Syracuse
 966  Marta Fernandez           =  +1.24      250  |   +1.26  664 |   -0.02 1655 |   +7.37  875 |  Cincinnati
 967  Ava Leroux                =  +1.23      236  |   +1.36  628 |   -0.13 1762 |   +3.24 1213 |  Robert Morris
 968  Kaliyah Sain              =  +1.23      329  |   +0.96  822 |   +0.27 1346 |   -5.60 2006 |  Maine
 969  Damara Allen              =  +1.23      277  |   -0.11 1664 |   +1.34  518 |   +0.55 1433 |  UTSA
 970  Naylee Cortes             =  +1.23      195  |   +0.10 1460 |   +1.13  641 |  +12.19  610 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kailyn Fields             =  +1.23      305  |   +0.66 1033 |   +0.57 1071 |   -0.26 1504 |  Radford
 972  Lydia Chatira             =  +1.22      420  |   +1.20  698 |   +0.02 1604 |   +2.29 1295 |  Harvard
 973  Addie Biel                =  +1.22      218  |   +1.39  606 |   -0.17 1790 |   +0.10 1476 |  App State
 974  Raven Preston             =  +1.22      196  |   +1.00  806 |   +0.23 1398 |   -0.17 1498 |  App State
 975  Mia Broom                 =  +1.22      447  |   +1.09  751 |   +0.13 1487 |   +5.58 1006 |  Columbia
 976  Sophie Hawkinson          =  +1.21      273  |   +0.77  939 |   +0.45 1169 |   +0.47 1442 |  North Dakota St.
 977  Macy Spencer              =  +1.21      473  |   -0.20 1743 |   +1.41  488 |   +6.40  952 |  VCU
 978  Reagan Jackson            =  +1.21      263  |   -0.23 1766 |   +1.44  471 |   +7.40  872 |  Cincinnati
 979  Myanna Hatchette          =  +1.20      417  |   +0.06 1491 |   +1.14  635 |   +3.12 1222 |  Siena
 980  Bella Toomey              =  +1.20      154  |   +0.30 1312 |   +0.90  807 |   +8.06  825 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Denza Allen               =  +1.19      304  |   +1.41  599 |   -0.21 1840 |   -4.34 1893 |  Valparaiso
 982  Raiane Dos Santos         =  +1.19      188  |   +0.92  848 |   +0.27 1344 |   +4.93 1075 |  Stony Brook
 983  Hodaya Kabada             =  +1.19      127  |   +0.81  916 |   +0.38 1230 |   +3.26 1209 |  CSUN
 984  Brittany Harshaw          =  +1.19      414  |   +1.20  700 |   -0.01 1634 |   +7.54  863 |  Kansas
 985  Kejia Ran                 =  +1.19      254  |   +1.40  602 |   -0.21 1839 |   +5.41 1026 |  Xavier
 986  Fanta Kone                =  +1.19      269  |   -0.52 2029 |   +1.71  345 |   +1.44 1358 |  Sam Houston
 987  Stella Mavuanga           =  +1.19      186  |   +0.28 1323 |   +0.91  804 |   +6.69  930 |  Xavier
 988  Khia Miller               =  +1.18      521  |   +0.96  826 |   +0.23 1396 |   +5.08 1055 |  Georgetown
 989  Abby Tuttle               =  +1.18      322  |   +0.92  850 |   +0.27 1349 |   -7.25 2137 |  UNI
 990  Orlagh Gormley            =  +1.18      465  |   +0.95  828 |   +0.23 1394 |   -4.85 1947 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Regan Williams            =  +1.18      144  |   +0.55 1129 |   +0.63 1015 |   +8.11  820 |  Kansas
 992  Sina Höllerl              =  +1.18      188  |   +0.83  901 |   +0.34 1273 |  +24.64  214 |  Oklahoma
 993  Ava Andrews               =  +1.17      269  |   +0.70 1003 |   +0.47 1143 |   +0.25 1460 |  Delaware
 994  Reese Zemitis             =  +1.17      376  |   +1.38  622 |   -0.21 1834 |   +1.17 1385 |  Bucknell
 995  Talayah Walker            =  +1.16      429  |   +1.42  593 |   -0.26 1871 |   +2.70 1259 |  Georgia Tech
 996  Gabbie Grooms             =  +1.16      328  |   +0.32 1293 |   +0.84  848 |   +9.09  753 |  Chattanooga
 997  Mackenzie Chatfield       =  +1.16      482  |   +0.60 1087 |   +0.56 1083 |   -2.56 1710 |  Washington St.
 998  Ramiyah Byrd              =  +1.15      114  |   +0.77  940 |   +0.38 1233 |  +14.61  511 |  Wake Forest
 999  Ariadna Vidales           =  +1.15      108  |   +0.42 1219 |   +0.73  943 |  +12.64  583 |  Seton Hall
1000  Brynna Pukis              =  +1.14      242  |   -0.08 1629 |   +1.22  579 |  +12.61  586 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Alyssa Koerkenmeier       =  +1.14      304  |   -0.50 2011 |   +1.65  366 |   +4.37 1123 |  Saint Louis
1002  Jordana Codio             =  +1.14      266  |   -0.51 2017 |   +1.65  363 |  +16.68  441 |  Georgia
1003  Meredith Tippner          =  +1.13      338  |   -0.25 1783 |   +1.39  502 |   +7.00  910 |  High Point
1004  Darrionna Howard          =  +1.13      215  |   +0.85  897 |   +0.29 1334 |   -2.01 1666 |  N.C. A&T
1005  Esther Rodellar           =  +1.13      213  |   +0.41 1223 |   +0.72  948 |   +0.69 1422 |  Sam Houston
1006  Tish Blackwood            =  +1.13      206  |   -0.18 1726 |   +1.31  539 |   +8.06  826 |  Austin Peay
1007  Jocelyne Grier            =  +1.13      488  |   +0.80  919 |   +0.32 1289 |   +3.31 1201 |  Boston College
1008  De'Naya Rippey            =  +1.13      291  |   +1.51  551 |   -0.38 1968 |   +6.57  937 |  Duquesne
1009  Gabriella Kelley          =  +1.13      127  |   +0.65 1036 |   +0.47 1142 |   +9.52  723 |  Penn
1010  Adama Badjie Coly         =  +1.13      206  |   +0.77  942 |   +0.36 1259 |   +6.85  924 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Reagan Hurst              =  +1.13      253  |   +1.06  772 |   +0.07 1558 |   +6.07  975 |  Massachusetts
1012  Marta Moscarella          =  +1.13      183  |   +2.09  339 |   -0.96 2507 |   +7.88  841 |  Xavier
1013  Tamia Watkins             =  +1.12      312  |   +0.17 1402 |   +0.96  765 |   +3.36 1194 |  Elon
1014  Jocelyn Land              =  +1.12      227  |   +1.20  701 |   -0.07 1711 |   -2.79 1738 |  Montana
1015  Vivian Onugha             =  +1.11      252  |   +0.21 1369 |   +0.90  806 |   +0.29 1455 |  Fla. Atlantic
1016  Bri Robinson              =  +1.11      220  |   +0.13 1433 |   +0.99  743 |   +8.86  769 |  South Dakota
1017  Lizzy Gruber              =  +1.11      322  |   +1.39  610 |   -0.28 1885 |   -3.99 1860 |  Maine
1018  Zyanna Walker             =  +1.11      373  |   -0.09 1645 |   +1.20  599 |   +8.84  771 |  Colorado
1019  Meri Kanerva              =  +1.10      465  |   +0.11 1454 |   +1.00  734 |   +2.85 1245 |  Xavier
1020  Yasmeen Schmidt           =  +1.10      207  |   +0.82  908 |   +0.28 1337 |   +8.72  781 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Gianna Smith              =  +1.10      120  |   +1.15  721 |   -0.05 1682 |  +14.57  512 |  Colorado St.
1022  Nevaeh Caffey             =  +1.10      495  |   +1.60  513 |   -0.50 2088 |   +8.55  794 |  Missouri
1023  Kiera Pemberton           =  +1.10      338  |   +0.98  811 |   +0.12 1499 |   +5.32 1035 |  San Diego
1024  Ashleigh Battle           =  +1.09      200  |   -0.33 1863 |   +1.42  482 |   -7.41 2149 |  Charleston So.
1025  Rose Simpson              =  +1.09      247  |   +0.75  955 |   +0.34 1277 |   +1.53 1351 |  UNC Greensboro
1026  Paris Gilmore             =  +1.09      207  |   +1.01  800 |   +0.08 1536 |   +7.92  838 |  Marshall
1027  Sara Mangan               =  +1.09      326  |   +1.97  361 |   -0.89 2455 |   +6.02  976 |  Portland
1028  Ashley Singhateh          =  +1.07      448  |   +1.08  762 |   -0.01 1642 |   -3.22 1782 |  Indiana St.
1029  Sharnecce Currie-Jelks    =  +1.07      420  |   +1.73  456 |   -0.66 2240 |  +10.86  660 |  Murray St.
1030  Ann Zachariah             =  +1.06      291  |   +1.13  732 |   -0.06 1694 |   +9.05  756 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Jade Jones                =  +1.06      317  |   -0.65 2154 |   +1.71  341 |   +7.43  869 |  Cincinnati
1032  Saroiya Ajomale           =  +1.06      386  |   +1.60  511 |   -0.54 2130 |   -0.83 1566 |  Indiana St.
1033  Katie Donovan             =  +1.06      276  |   -0.14 1692 |   +1.19  603 |   +1.37 1368 |  Davidson
1034  Maia Jones                =  +1.05      339  |   +2.57  218 |   -1.51 2836 |   +1.16 1387 |  Santa Clara
1035  Tierney Madigan           =  +1.05      315  |   +1.68  474 |   -0.63 2208 |   -3.21 1781 |  Milwaukee
1036  Jamisyn Stinson           =  +1.05      278  |   +1.73  454 |   -0.68 2260 |   -1.96 1663 |  North Florida
1037  Joanie Quinn              =  +1.05      354  |   +0.09 1465 |   +0.96  764 |   -3.13 1771 |  La Salle
1038  Shay Ijiwoye              =  +1.05      511  |   +0.83  904 |   +0.22 1406 |   -4.70 1935 |  Stanford
1039  Fiona Hastick             =  +1.05      338  |   +0.27 1329 |   +0.78  898 |   +4.43 1117 |  Army West Point
1040  Samirah Mamoudou          =  +1.05      215  |   +1.65  489 |   -0.60 2175 |   -4.09 1868 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Rebecca Donnelly          =  +1.05      363  |   +1.45  582 |   -0.40 1998 |   -0.64 1540 |  UC Davis
1042  Kyla Hollier              =  +1.04      114  |   +0.15 1424 |   +0.90  810 |  +14.14  526 |  Colorado St.
1043  Jordan Wood               =  +1.04      124  |   +0.56 1116 |   +0.48 1138 |   +8.59  789 |  Duke
1044  Amina Gray                =  +1.04      453  |   -0.00 1545 |   +1.04  707 |   +0.88 1405 |  Arkansas St.
1045  Tiara Bellamy             =  +1.04      271  |   +0.67 1026 |   +0.37 1252 |   +6.78  928 |  UMBC
1046  Aroa Mangas               =  +1.04      142  |   +0.26 1344 |   +0.78  892 |   -6.19 2049 |  South Alabama
1047  Kortney Doman             =  +1.04      408  |   +0.35 1273 |   +0.69  969 |   -0.97 1577 |  Southern Utah
1048  Stella Lockhart           =  +1.03      195  |   +0.44 1203 |   +0.58 1060 |   +4.44 1115 |  Georgetown
1049  Ellie McDermid            =  +1.03      476  |   -0.54 2052 |   +1.57  400 |   -1.05 1586 |  Bradley
1050  Chelsea Bishop            =  +1.02      227  |   +1.21  693 |   -0.19 1813 |   +1.45 1357 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Xamiya Walton             =  +1.02      299  |   +1.58  520 |   -0.56 2142 |   +4.66 1097 |  Northwestern
1052  E'Marriha Johnson         =  +1.02      203  |   +1.67  478 |   -0.66 2231 |  +13.76  538 |  Louisiana Tech
1053  Trinity Moore             =  +1.02      371  |   +0.73  973 |   +0.29 1332 |   +9.93  696 |  James Madison
1054  Kearra Jones              =  +1.01      279  |   -0.20 1746 |   +1.22  587 |   +1.54 1350 |  Howard
1055  Elina Aarnisalo           =  +1.01      264  |   +1.51  548 |   -0.51 2098 |   +5.52 1011 |  UCLA
1056  CJ Latta                  =  +1.01      225  |   +1.61  503 |   -0.61 2180 |   +5.15 1052 |  Boise St.
1057  Emma Blair                =  +1.01      226  |   -0.25 1790 |   +1.26  561 |   +4.43 1116 |  USC Upstate
1058  Gerda Raulusaityte        =  +1.00      288  |   +0.76  951 |   +0.25 1378 |   +4.45 1114 |  Arizona
1059  Molly Ladwig              =  +1.00      252  |   -0.17 1717 |   +1.18  610 |   +8.55  796 |  Arizona
1060  Amari Worsham             =  +1.00      108  |   -0.22 1761 |   +1.23  578 |   +0.51 1436 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Brooke Nichelson          =  +1.00      176  |   +0.48 1171 |   +0.52 1109 |   +7.91  839 |  Eastern Ky.
1062  Talia Maxwell             =  +1.00      260  |   +1.65  490 |   -0.65 2223 |   +0.78 1413 |  Cal St. Fullerton
1063  Carmaya Bowman            =  +1.00      178  |   +0.09 1462 |   +0.91  803 |   -3.26 1787 |  Mercyhurst
1064  Bailey Flavell            =  +1.00      399  |   +1.09  749 |   -0.10 1731 |   -3.58 1815 |  Hawaii
1065  Jayda McNabb              =  +0.99      429  |   +0.76  948 |   +0.23 1392 |   +2.65 1266 |  Air Force
1066  Elise Horne               =  +0.99      130  |   +0.83  905 |   +0.16 1457 |   -6.08 2038 |  UTRGV
1067  Kayl Petersen             =  +0.99      344  |   +0.64 1051 |   +0.35 1267 |   +4.32 1126 |  Marquette
1068  Crislyn Rose              =  +0.99      488  |   +1.76  446 |   -0.77 2333 |   +0.46 1444 |  Arkansas St.
1069  Krista Lukasevica         =  +0.99      204  |   -0.38 1923 |   +1.37  506 |   +2.70 1260 |  UTEP
1070  Carleigh Wenzel           =  +0.99      197  |   +0.02 1526 |   +0.97  757 |  +23.55  242 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Paulina Hernandez         =  +0.99      261  |   +0.44 1201 |   +0.54 1093 |   -2.47 1704 |  Youngstown St.
1072  Hilary Behrens            =  +0.99      139  |   +1.97  363 |   -0.98 2524 |   +1.21 1380 |  South Dakota St.
1073  Ja'Kyah Smith             =  +0.98      320  |   -0.33 1867 |   +1.32  531 |  +17.19  422 |  Tulane
1074  Olivia Fleming            =  +0.98      329  |   -0.07 1622 |   +1.06  693 |   +1.37 1367 |  Lehigh
1075  Heloisa Carrera           =  +0.98      327  |   +0.83  902 |   +0.15 1469 |  +17.85  394 |  Arizona St.
1076  Candace Kpetikou          =  +0.98      376  |   +0.66 1030 |   +0.31 1306 |   +8.14  816 |  UCF
1077  Destiny Thomas            =  +0.98      253  |   +0.78  932 |   +0.20 1427 |   +5.05 1061 |  Memphis
1078  Amiyah Buchanan           =  +0.98      218  |   +0.69 1012 |   +0.29 1328 |   -4.48 1912 |  Southern Ind.
1079  Kailyn Gilbert            =  +0.98      464  |   -0.18 1729 |   +1.16  621 |   +8.95  763 |  Texas A&M
1080  Erin Rodgers              =  +0.98      296  |   +0.63 1066 |   +0.34 1275 |   +1.01 1393 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Nicole Torresani          =  +0.97      437  |   -0.11 1659 |   +1.08  680 |   +6.56  938 |  VCU
1082  Shamira Morton            =  +0.97      177  |   +0.96  825 |   +0.01 1616 |   +3.49 1184 |  Seton Hall
1083  Jessica Ajayi             =  +0.97      135  |   +0.86  891 |   +0.11 1503 |   +7.98  833 |  San Diego
1084  Kaylyn Buchanon           =  +0.97      109  |   +0.70 1002 |   +0.27 1347 |   +5.27 1042 |  Western Mich.
1085  Kyra Anderson             =  +0.97      329  |   +0.95  831 |   +0.02 1611 |  +17.21  421 |  Texas St.
1086  Caia Rose                 =  +0.95      225  |   -0.02 1571 |   +0.97  752 |  +16.87  435 |  Wisconsin
1087  Monet Dance               =  +0.95      225  |   +0.28 1322 |   +0.67  991 |   +5.39 1028 |  William & Mary
1088  Mary Hollensteiner        =  +0.95      214  |   -0.19 1736 |   +1.14  637 |   +3.69 1170 |  Harvard
1089  Laine McGurk              =  +0.94      368  |   +0.03 1518 |   +0.91  802 |   +5.36 1030 |  Drexel
1090  Anna Foley                =  +0.94      265  |   +0.82  907 |   +0.12 1500 |   +0.75 1416 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Asha Nightingale          =  +0.94      233  |   +0.37 1258 |   +0.57 1072 |   +5.94  981 |  Davidson
1092  KaMyra Barber             =  +0.93      244  |   +0.40 1232 |   +0.53 1099 |   +2.46 1277 |  North Texas
1093  Kenley McCarn             =  +0.93      435  |   +0.73  975 |   +0.20 1419 |   -6.54 2080 |  Belmont
1094  Carmen Richardson         =  +0.93      318  |   -0.93 2352 |   +1.86  297 |   +7.02  904 |  ETSU
1095  Krystal Arnason           =  +0.93      254  |   +0.05 1504 |   +0.88  818 |   +2.53 1273 |  Idaho St.
1096  Taya Ellis                =  +0.93      252  |   -0.19 1730 |   +1.12  653 |  +18.40  373 |  Butler
1097  Mia Kalich                =  +0.93      295  |   +0.50 1161 |   +0.43 1181 |   -0.53 1532 |  Youngstown St.
1098  Eleonora Villa            =  +0.93      384  |   -0.29 1832 |   +1.22  584 |   -2.95 1754 |  Washington St.
1099  Jovana Jevtovic           =  +0.92      137  |   +0.88  872 |   +0.04 1584 |  +16.61  444 |  California
1100  Zachara Perkins           =  +0.92      458  |   +0.68 1019 |   +0.24 1387 |  +15.01  494 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Emma Leon                 =  +0.92      140  |   +0.70  997 |   +0.22 1411 |   -0.75 1550 |  Liberty
1102  Kaylee Yarbrough          =  +0.92      322  |   +0.72  984 |   +0.20 1426 |   -5.11 1972 |  Samford
1103  Kirston Verhulst          =  +0.91      378  |   +0.75  952 |   +0.16 1462 |   -0.20 1502 |  Middle Tenn.
1104  Sylvie Jackson            =  +0.91      149  |   -0.82 2290 |   +1.73  335 |   +6.86  922 |  Davidson
1105  Evie Bruce                =  +0.91      159  |   +0.59 1095 |   +0.32 1298 |  +10.90  652 |  Chattanooga
1106  Erica Carr                =  +0.91      276  |   +0.79  928 |   +0.12 1498 |   -8.98 2244 |  Northwestern St.
1107  Sara Lewis                =  +0.91      381  |   +0.98  810 |   -0.08 1715 |   +5.07 1059 |  George Washington
1108  Jing Xuan Zheng           =  +0.91      394  |   -0.41 1936 |   +1.32  535 |  -10.22 2324 |  Tennessee St.
1109  Vivien Nejašmić           =  +0.90      316  |   -1.15 2529 |   +2.05  236 |   -1.40 1616 |  La Salle
1110  Jazmyne Jackson           =  +0.90      348  |   +1.70  466 |   -0.79 2364 |   -0.64 1542 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Courtenay Lee             =  +0.90      110  |   -0.26 1797 |   +1.16  623 |   -9.38 2269 |  Southeast Mo. St.
1112  Madison Naro              =  +0.90      294  |   +0.25 1348 |   +0.66 1000 |   +6.55  939 |  UC Santa Barbara
1113  Kendall Perry             =  +0.90      120  |   -0.01 1561 |   +0.91  799 |  +12.09  615 |  Georgetown
1114  Athena Tomlinson          =  +0.89      474  |   +0.13 1434 |   +0.77  909 |   +3.28 1204 |  Boston College
1115  Akeelah Lafleur           =  +0.89      149  |   -0.33 1866 |   +1.22  580 |   +7.14  892 |  Towson
1116  Greta Ramon               =  +0.89      184  |   -0.27 1808 |   +1.16  618 |   +0.60 1429 |  North Ala.
1117  Carletta Bennett          =  +0.89      344  |   +0.85  896 |   +0.05 1575 |   -0.50 1527 |  Binghamton
1118  Delilah Soltys            =  +0.89      342  |   +0.22 1365 |   +0.67  987 |   +9.22  743 |  James Madison
1119  Destiny Bynum-Johnson     =  +0.89      379  |   +0.90  857 |   -0.01 1643 |   -1.54 1625 |  Howard
1120  Khadee Hession            =  +0.88      328  |   +0.31 1305 |   +0.57 1065 |  +14.91  499 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Allie Daniels             =  +0.88      258  |   +1.99  356 |   -1.11 2627 |  -12.21 2461 |  Wright St.
1122  Helena Danielewicz        =  +0.88      250  |   +0.89  869 |   -0.01 1632 |   +7.44  868 |  Wake Forest
1123  Princess Okafor Nweze     =  +0.88      173  |   +0.39 1240 |   +0.49 1129 |   -0.53 1533 |  CSUN
1124  Kaelyn Hamilton           =  +0.88      380  |   +1.54  539 |   -0.66 2233 |   +5.29 1040 |  Houston
1125  Jessica Petrie            =  +0.88      188  |   +0.46 1187 |   +0.41 1198 |  +15.64  474 |  Indiana
1126  Mariyah Noel              =  +0.88      246  |   -1.06 2460 |   +1.94  272 |   +4.84 1083 |  Kansas
1127  Awa Fane                  =  +0.86      174  |   -0.58 2090 |   +1.45  468 |   +5.46 1020 |  Stony Brook
1128  Brooke Wilson             =  +0.86      289  |   -0.65 2151 |   +1.51  436 |   +4.83 1084 |  Army West Point
1129  Juliana Rodger            =  +0.86      201  |   +1.29  655 |   -0.43 2020 |   -2.98 1756 |  Morehead St.
1130  Elisabeth Aegisdottir     =  +0.85      224  |   +0.67 1025 |   +0.18 1441 |   -3.17 1777 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Savannah Stricker         =  +0.85      147  |   +0.07 1480 |   +0.78  894 |   +0.00 1487 |  New Mexico
1132  Mya Kone                  =  +0.85      428  |   -0.70 2192 |   +1.55  409 |   +0.67 1424 |  Middle Tenn.
1133  Kaemyn Bekemeier          =  +0.85      423  |   -0.67 2164 |   +1.52  428 |   +5.63 1004 |  Missouri St.
1134  Sophia Askew-Goncalves    =  +0.85      115  |   +0.71  995 |   +0.14 1478 |  -10.99 2382 |  Grambling
1135  Tamya Smith               =  +0.85      238  |   +1.76  442 |   -0.91 2477 |   +3.84 1156 |  Memphis
1136  Bailey Tabeling           =  +0.85      288  |   +0.74  964 |   +0.11 1505 |   -0.95 1576 |  Ohio
1137  Marina Radocaj            =  +0.85      176  |   -0.31 1856 |   +1.16  624 |   +1.50 1352 |  Pacific
1138  Payton Muma               =  +0.85      235  |   +1.25  669 |   -0.41 2000 |   -9.25 2259 |  Wyoming
1139  Aurora Almón              =  +0.84      126  |   -0.16 1711 |   +1.00  730 |  +15.59  476 |  Florida
1140  Danae Powell              =  +0.84      333  |   -1.35 2641 |   +2.19  196 |   +6.02  977 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Lexi Carlsen              =  +0.84      306  |   +1.30  649 |   -0.46 2058 |   +0.01 1485 |  Drake
1142  Cerina Rolle              =  +0.83      423  |   +0.93  840 |   -0.10 1732 |   -1.81 1652 |  FGCU
1143  Kynnedi Davis             =  +0.83      378  |   +1.13  731 |   -0.30 1901 |   +4.75 1088 |  Southern Ill.
1144  Sanaa Tripp               =  +0.83      192  |   -0.10 1655 |   +0.93  785 |  +15.28  485 |  St. John's (NY)
1145  Pien Steenbergen          =  +0.83      209  |   -0.70 2195 |   +1.53  426 |   +8.09  822 |  Texas A&M
1146  Jovi Lefotu               =  +0.83      285  |   -0.63 2136 |   +1.46  459 |   -2.93 1751 |  Hawaii
1147  Stella Sakalas            =  +0.82      116  |   +1.03  788 |   -0.21 1835 |  +18.87  355 |  BYU
1148  Kimmie Hicks              =  +0.81      162  |   +0.57 1111 |   +0.24 1384 |  +10.44  673 |  UNCW
1149  Alexis Cortez             =  +0.81      406  |   +1.14  725 |   -0.33 1926 |   +2.44 1283 |  Air Force
1150  Piper Engelby             =  +0.81      351  |   -0.28 1820 |   +1.09  675 |   +4.84 1082 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Caroline Lyles            =  +0.81      296  |   -0.30 1838 |   +1.10  662 |   -2.29 1689 |  Tarleton St.
1152  Kristen McMillan          =  +0.81      307  |   -0.07 1620 |   +0.88  820 |   -0.27 1507 |  Indiana St.
1153  Evelyn McKnight           =  +0.80      291  |   +0.47 1182 |   +0.33 1282 |   -1.70 1642 |  Youngstown St.
1154  Sumayah Sugapong          =  +0.80      406  |   +0.72  983 |   +0.08 1541 |   +4.59 1101 |  Arizona
1155  Yu Han Lin                =  +0.80      360  |   +0.78  936 |   +0.02 1603 |   +2.49 1276 |  Marquette
1156  Zoe Shaw                  =  +0.80      120  |   +0.55 1126 |   +0.25 1380 |  +13.23  558 |  UC Santa Barbara
1157  Emilie Bessell            =  +0.80      342  |   +0.65 1047 |   +0.15 1470 |   +5.02 1068 |  Davidson
1158  Ayala Oren                =  +0.79      473  |   +0.29 1317 |   +0.50 1120 |   +4.93 1076 |  Duquesne
1159  Erin Condron              =  +0.79      314  |   +0.16 1412 |   +0.63 1022 |   +0.94 1399 |  UC San Diego
1160  Jasmyn Lott               =  +0.79      376  |   +1.39  615 |   -0.60 2173 |   +0.08 1478 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Macey Fegan               =  +0.78      333  |   +1.10  745 |   -0.32 1912 |   -6.14 2042 |  Akron
1162  Brilee Price              =  +0.78      198  |   -0.44 1963 |   +1.22  581 |   +4.99 1070 |  Austin Peay
1163  Aubrie Kierscht           =  +0.78      235  |   -0.24 1777 |   +1.02  720 |   +5.82  988 |  USC Upstate
1164  Mariah Cross              =  +0.78      232  |   +0.56 1120 |   +0.22 1404 |   +2.24 1298 |  Temple
1165  Shariah Gailes            =  +0.77      265  |   +0.87  881 |   -0.10 1733 |   -1.13 1597 |  Canisius
1166  Nila Giraud               =  +0.77      167  |   +0.80  926 |   -0.03 1663 |   +4.25 1129 |  Siena
1167  Sophia Loden              =  +0.76      297  |   +1.08  761 |   -0.32 1911 |   -4.96 1959 |  Southern Ind.
1168  Millie Pearson            =  +0.76      134  |   +0.41 1229 |   +0.36 1262 |   -9.64 2283 |  Morehead St.
1169  My'Asia Young             =  +0.76      249  |   -0.00 1549 |   +0.76  913 |  +10.08  688 |  Western Caro.
1170  Francie Morris            =  +0.76      310  |   +0.73  974 |   +0.03 1598 |   -4.79 1941 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Seleh Harmon              =  +0.75      307  |   +1.15  722 |   -0.40 1990 |   +4.97 1072 |  Pepperdine
1172  Jacklynn Hosier           =  +0.75      345  |   +1.13  735 |   -0.38 1958 |   +4.98 1071 |  Vermont
1173  Angela Williams           =  +0.75      281  |   +0.27 1326 |   +0.48 1139 |   +5.35 1032 |  UMBC
1174  Samara Morrow             =  +0.75      175  |   +1.36  629 |   -0.62 2192 |  +13.47  553 |  Abilene Christian
1175  Angelica Velez            =  +0.75      229  |   +0.37 1257 |   +0.37 1245 |   +9.88  701 |  Syracuse
1176  Yahmani McKayle           =  +0.73      410  |   +0.09 1464 |   +0.65 1007 |   +2.14 1305 |  Massachusetts
1177  Chikae Desdunes           =  +0.73      204  |   -0.01 1556 |   +0.74  931 |  +16.83  437 |  Rutgers
1178  Princess Moody            =  +0.73      417  |   -1.61 2777 |   +2.34  159 |   -4.70 1934 |  Providence
1179  Leah Keyes                =  +0.73      129  |   -0.25 1789 |   +0.98  747 |   +6.39  953 |  UNCW
1180  Ilse de Vries             =  +0.73      186  |   +0.29 1316 |   +0.43 1177 |   -2.24 1684 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Kennedy Umeh              =  +0.73      156  |   -0.36 1899 |   +1.08  677 |   -3.77 1834 |  Stanford
1182  Kyiah Prestridge          =  +0.72      307  |   +1.11  739 |   -0.39 1982 |  +10.73  665 |  Arkansas
1183  Luisa Vydrova             =  +0.72      330  |   -0.06 1603 |   +0.78  897 |   +5.63 1002 |  Yale
1184  Ava Zediker               =  +0.72      485  |   +1.18  707 |   -0.46 2047 |   -0.31 1511 |  Creighton
1185  Vanessa Harris            =  +0.72      403  |   +0.70  998 |   +0.02 1606 |  +11.38  639 |  Florida
1186  Camila De Pool            =  +0.72      130  |   +0.26 1336 |   +0.46 1154 |   -2.62 1716 |  Col. of Charleston
1187  Alli Robertson            =  +0.72      113  |   +0.93  843 |   -0.21 1831 |   -0.72 1548 |  Southern Ind.
1188  Amelia Pfeiffer           =  +0.72      166  |   +0.47 1177 |   +0.25 1376 |   +3.26 1207 |  Tennessee Tech
1189  Amya Moody                =  +0.72      117  |   +0.60 1082 |   +0.11 1502 |   -0.39 1523 |  CSUN
1190  Samantha Serrano          =  +0.72      214  |   -0.20 1747 |   +0.92  796 |   -0.80 1558 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Emily Robinson            =  +0.71      493  |   +1.25  673 |   -0.54 2126 |   +9.31  739 |  Arkansas
1192  Angelina Hodgens          =  +0.71      112  |   -0.41 1935 |   +1.12  650 |   -6.65 2089 |  Sacred Heart
1193  Jania Akins               =  +0.71      138  |   -0.03 1574 |   +0.73  934 |   -2.26 1688 |  Canisius
1194  Keira Scott               =  +0.71      238  |   -0.39 1926 |   +1.10  668 |  +12.30  603 |  Syracuse
1195  Trinity Rowe              =  +0.70      331  |   +1.40  604 |   -0.69 2264 |   -0.37 1517 |  Western Ky.
1196  Raina McGowens            =  +0.70      388  |   +0.05 1497 |   +0.65 1008 |   +7.43  870 |  Furman
1197  Kamari Sims               =  +0.70      308  |   +1.22  684 |   -0.53 2116 |   +5.04 1064 |  George Washington
1198  Felicia Jacobs            =  +0.70      208  |   -1.16 2538 |   +1.86  298 |   +3.89 1150 |  Hofstra
1199  Olivia Moore              =  +0.69      231  |   +0.97  814 |   -0.28 1887 |  -10.74 2358 |  Northern Ariz.
1200  Believe Tshibangu         =  +0.69      207  |   +0.23 1356 |   +0.46 1158 |   -6.15 2043 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Deborah Davenport         =  +0.69      152  |   -1.01 2415 |   +1.70  350 |  +18.37  377 |  Arizona St.
1202  Evyn Carrier              =  +0.69      202  |   +1.62  498 |   -0.94 2489 |   +9.96  695 |  UIC
1203  Eva Levingston            =  +0.68      220  |   +0.86  888 |   -0.18 1803 |   -1.66 1636 |  Robert Morris
1204  Abigail Casper            =  +0.68      206  |   +0.34 1277 |   +0.34 1278 |   -1.77 1649 |  Holy Cross
1205  Belle Ratliff             =  +0.68      246  |   +0.05 1499 |   +0.63 1026 |   -4.17 1878 |  North Florida
1206  Precious Omoshola         =  +0.68      230  |   -0.03 1584 |   +0.71  958 |   +3.26 1208 |  Fordham
1207  Morgan Hawkins            =  +0.68      221  |   +0.45 1195 |   +0.23 1399 |  -12.39 2471 |  Northern Ariz.
1208  Tina Njike                =  +0.67      320  |   -0.00 1544 |   +0.67  983 |   +5.22 1045 |  Penn
1209  Ari Woodard               =  +0.67      333  |   +0.73  976 |   -0.06 1688 |   +1.74 1334 |  Seton Hall
1210  Jocelyn Schiller          =  +0.67      323  |   +0.74  961 |   -0.07 1706 |   -0.35 1514 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Maren Westin              =  +0.66      127  |   +0.16 1403 |   +0.50 1121 |   +7.75  854 |  Green Bay
1212  Marta Forsline            =  +0.66      362  |   +0.72  980 |   -0.06 1692 |   -2.31 1693 |  UC Davis
1213  Emma Zuccon               =  +0.66      220  |   +0.67 1029 |   -0.01 1636 |   -4.48 1911 |  UAlbany
1214  Luna Ueda                 =  +0.66      398  |   -0.14 1691 |   +0.79  881 |   +3.89 1148 |  Eastern Ky.
1215  Cail Jahnke               =  +0.65      114  |   -0.15 1696 |   +0.80  875 |  +15.75  471 |  Colorado
1216  Aleah Snead               =  +0.65      327  |   +0.48 1172 |   +0.17 1455 |   +0.32 1451 |  Saint Joseph's
1217  Madisyn Jordan            =  +0.65      183  |   -0.44 1964 |   +1.09  674 |   +6.69  929 |  Wake Forest
1218  Sammie Wagner             =  +0.65      293  |   +1.50  556 |   -0.85 2419 |   +2.74 1255 |  San Diego
1219  Jaeda Murphy              =  +0.65      319  |   -0.03 1581 |   +0.68  979 |   -3.41 1799 |  Milwaukee
1220  Lizzie Holder             =  +0.64      260  |   +0.49 1166 |   +0.15 1467 |   -5.90 2028 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Doneelah Washington       =  +0.64      310  |   +0.06 1489 |   +0.58 1064 |  +19.54  332 |  Ole Miss
1222  Samira Khalil             =  +0.64      122  |   +1.90  387 |   -1.26 2711 |   +3.28 1205 |  Elon
1223  Ava Card                  =  +0.64      262  |   +0.68 1021 |   -0.04 1670 |   +8.37  805 |  Chattanooga
1224  Francesca Schiro          =  +0.64      363  |   +0.36 1265 |   +0.28 1339 |   +0.20 1463 |  Siena
1225  Sofia Alonso              =  +0.63      383  |   +2.41  260 |   -1.77 2926 |   +5.93  983 |  California Baptist
1226  Kylee Hunt                =  +0.63      392  |   -0.42 1943 |   +1.05  698 |   -7.44 2152 |  ULM
1227  Casey Harter              =  +0.63      528  |   +1.90  384 |   -1.27 2714 |   +2.35 1291 |  Northwestern
1228  Zuri Ransom               =  +0.63      273  |   -0.16 1710 |   +0.79  884 |   +0.28 1457 |  Western Mich.
1229  Amanda Muse               =  +0.62      128  |   +0.83  903 |   -0.21 1836 |  +16.09  461 |  UCLA
1230  Ivona Djikanovic          =  +0.62      356  |   +0.70  999 |   -0.08 1722 |   +3.71 1168 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Charlotte Tuhy            =  +0.62      158  |   +0.37 1261 |   +0.25 1372 |   -0.79 1557 |  Stanford
1232  Daisia Mitchell           =  +0.61      268  |   -1.41 2675 |   +2.02  248 |   -2.22 1681 |  App State
1233  Elizabeth Gentry          =  +0.61      285  |   -1.33 2630 |   +1.94  273 |   +1.43 1360 |  Utah Valley
1234  Mia James                 =  +0.61      291  |   +0.30 1308 |   +0.31 1313 |   -6.50 2075 |  Col. of Charleston
1235  Larissa Hubbard           =  +0.61      143  |   -1.38 2655 |   +1.99  258 |   +5.07 1058 |  Lamar University
1236  Anaiah Jenkins            =  +0.61      167  |   +0.12 1443 |   +0.49 1128 |   -3.22 1784 |  Radford
1237  Whitney Hart              =  +0.61      260  |   +0.48 1173 |   +0.13 1485 |   +5.68  997 |  Southern Miss.
1238  Avery Sussex              =  +0.61      410  |   +0.52 1151 |   +0.09 1528 |   -2.02 1667 |  UC Davis
1239  Deja Evans                =  +0.60      324  |   +0.43 1215 |   +0.18 1450 |   -0.16 1497 |  Saint Joseph's
1240  Olivia Ostoni             =  +0.60      256  |   -0.71 2199 |   +1.31  541 |   -2.06 1672 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Alana Rouser              =  +0.60      196  |   +0.42 1218 |   +0.18 1442 |   +1.18 1383 |  Charlotte
1242  Sydney Mobley             =  +0.60      214  |   +0.19 1385 |   +0.41 1202 |  +18.46  370 |  Ohio St.
1243  Karolina Padilla          =  +0.60      227  |   -0.66 2160 |   +1.26  557 |   -5.41 1995 |  Denver
1244  Reagan Wilson             =  +0.60      185  |   +0.80  923 |   -0.20 1829 |   +3.64 1175 |  Toledo
1245  Rylie Hite                =  +0.60      252  |   +0.65 1038 |   -0.05 1683 |   -1.39 1615 |  East Carolina
1246  Sarah Miller              =  +0.59      209  |   -0.44 1966 |   +1.04  711 |   +3.74 1163 |  UC Irvine
1247  Charish Thompson          =  +0.59      260  |   -0.72 2214 |   +1.31  540 |   +1.39 1365 |  Charlotte
1248  Makayla Jackson           =  +0.59      420  |   -0.51 2014 |   +1.10  667 |   -3.37 1796 |  Detroit Mercy
1249  Layla Hays                =  +0.59      112  |   -0.54 2054 |   +1.13  639 |  +21.08  293 |  Iowa
1250  Avory DeCoite             =  +0.59      122  |   +0.11 1449 |   +0.48 1137 |   -0.83 1567 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Mahliya Wilson            =  +0.59      106  |   +0.18 1389 |   +0.40 1209 |   +1.08 1391 |  Seattle U
1252  Tatum Woodson             =  +0.58      286  |   -0.38 1922 |   +0.97  759 |   -7.07 2117 |  Belmont
1253  Kylie Ray                 =  +0.58      467  |   +0.91  851 |   -0.33 1928 |   +2.43 1286 |  San Diego
1254  Maja Uranker              =  +0.58      125  |   +0.38 1251 |   +0.20 1422 |  +23.20  249 |  Miami (FL)
1255  Asani Ceaser              =  +0.58      219  |   +0.61 1080 |   -0.03 1659 |   +2.05 1311 |  Harvard
1256  Jasmine Timmerson         =  +0.58      202  |   -0.03 1582 |   +0.61 1038 |   +4.45 1113 |  Davidson
1257  Yakiya Milton             =  +0.57      127  |   +0.65 1046 |   -0.07 1707 |  +13.45  554 |  Clemson
1258  Teagan Erickson           =  +0.57      141  |   +0.32 1297 |   +0.25 1379 |   +0.28 1456 |  Montana St.
1259  Chauncey Andersen         =  +0.56      196  |   -0.35 1893 |   +0.91  801 |   +7.48  867 |  UC Santa Barbara
1260  Carmen Morales Romero     =  +0.56      258  |   +1.04  780 |   -0.48 2080 |   +6.54  942 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Breauna Ware              =  +0.56      387  |   +0.34 1276 |   +0.22 1410 |   +4.18 1134 |  Wake Forest
1262  Olivia Olson              =  +0.55      436  |   -0.04 1591 |   +0.59 1051 |   +4.25 1130 |  Marshall
1263  Bailey Barnhard           =  +0.55      370  |   +0.38 1253 |   +0.18 1449 |   +3.73 1164 |  San Diego St.
1264  Kennedy Holman            =  +0.55      160  |   -0.76 2247 |   +1.32  534 |   +7.35  876 |  Oregon
1265  Amaya Williams            =  +0.55      166  |   +0.15 1417 |   +0.40 1213 |  +18.14  385 |  Arizona St.
1266  Aolani Woldai             =  +0.55      306  |   -1.07 2471 |   +1.62  378 |   +2.11 1308 |  UTEP
1267  Milana Nenadic            =  +0.55      108  |   +1.05  774 |   -0.51 2099 |   +0.72 1421 |  Seattle U
1268  Miyah Verse               =  +0.55      372  |   +0.25 1349 |   +0.30 1316 |   +7.08  897 |  Texas A&M
1269  Mallory Miller            =  +0.55      150  |   +0.75  956 |   -0.20 1827 |  +19.95  321 |  Florida
1270  Terrayah McCoy            =  +0.55      250  |   +1.25  671 |   -0.70 2280 |   -3.80 1841 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jaidyn Harper             =  +0.54      149  |   +0.18 1391 |   +0.36 1257 |   +7.61  860 |  ETSU
1272  Alli Zajac                =  +0.54      186  |   +1.56  530 |   -1.02 2562 |   -7.08 2118 |  Eastern Mich.
1273  Claudia Acin              =  +0.54      165  |   +2.03  351 |   -1.49 2826 |   -3.16 1775 |  Liberty
1274  Emma Rogers               =  +0.54      107  |   +0.64 1056 |   -0.10 1739 |  +16.00  465 |  Fairfield
1275  Natalie Ramsey            =  +0.54      124  |   +0.11 1453 |   +0.43 1184 |   +5.87  986 |  South Dakota
1276  Naomi Benson              =  +0.54      160  |   +0.19 1388 |   +0.35 1268 |   +7.98  832 |  Cincinnati
1277  Hailee Swain              =  +0.54      422  |   -0.23 1763 |   +0.76  916 |   -2.31 1694 |  Stanford
1278  Ivy Brown                 =  +0.53      309  |   -0.12 1676 |   +0.65 1001 |  +10.89  653 |  Fresno St.
1279  Grace Mbugua              =  +0.53      143  |   +0.23 1355 |   +0.29 1322 |  +23.55  241 |  Louisville
1280  Naomy Zonzon-Huyghe       =  +0.53      192  |   -1.07 2470 |   +1.60  387 |   +5.17 1051 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Nia Scott                 =  +0.53      340  |   -0.26 1801 |   +0.79  880 |   +6.93  917 |  Bryant
1282  Addisen Mastriano         =  +0.53      107  |   +0.14 1426 |   +0.38 1229 |   -5.51 1999 |  Detroit Mercy
1283  Eleecia Carter            =  +0.52      291  |   +1.04  783 |   -0.51 2102 |   +4.96 1073 |  UAB
1284  Hadley Thul               =  +0.52      323  |   +1.22  688 |   -0.70 2267 |   -1.73 1645 |  South Dakota St.
1285  Cambree Blackham          =  +0.52      326  |   -0.60 2108 |   +1.12  648 |   -0.15 1495 |  Utah Valley
1286  Jada Gay                  =  +0.52      237  |   -0.24 1774 |   +0.76  918 |   +7.17  889 |  Southern Miss.
1287  Indiah Hutchinson         =  +0.52      121  |   +0.40 1233 |   +0.12 1493 |   +0.73 1419 |  Howard
1288  Lev Feiman                =  +0.52      259  |   -0.18 1722 |   +0.70  966 |   +3.59 1179 |  UC San Diego
1289  Hanna Medina Kajevic      =  +0.52      201  |   -1.85 2920 |   +2.37  153 |   +3.22 1215 |  Cleveland St.
1290  Danika Galea              =  +0.51      106  |   +0.06 1490 |   +0.45 1164 |   -3.14 1773 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Alden Yergey              =  +0.51      192  |   +0.78  935 |   -0.27 1878 |   +7.96  834 |  UMBC
1292  Lucia Navarro             =  +0.50      193  |   -0.34 1875 |   +0.84  849 |   -3.47 1807 |  Tarleton St.
1293  Eve Alexander             =  +0.50      181  |   -0.30 1847 |   +0.80  872 |   -0.88 1573 |  FGCU
1294  Carrington Jones          =  +0.50      320  |   +0.71  993 |   -0.21 1832 |  -14.24 2563 |  Southeast Mo. St.
1295  Mikayla Werner            =  +0.50      313  |   -1.01 2413 |   +1.51  435 |   -0.87 1571 |  St. Thomas (MN)
1296  Ritorya Tamilo            =  +0.50      338  |   -0.27 1812 |   +0.77  903 |   -4.59 1920 |  Hawaii
1297  Aurelie Vanderstraeten    =  +0.50      259  |   -0.29 1826 |   +0.79  888 |   -0.99 1579 |  Bowling Green
1298  Ofir Parpara              =  +0.50      121  |   +0.23 1359 |   +0.27 1351 |   -2.24 1686 |  Akron
1299  Janae Kent                =  +0.50      314  |   +0.56 1117 |   -0.07 1697 |   +5.05 1060 |  Texas A&M
1300  Osadebamwen Igbinedion Om =  +0.49      293  |   -0.79 2266 |   +1.29  549 |   -5.77 2021 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Aicha Bah                 =  +0.49      291  |   +0.35 1271 |   +0.14 1477 |   -3.09 1767 |  Washington St.
1302  Jordan Ode                =  +0.49      385  |   +1.17  711 |   -0.68 2254 |   +0.83 1410 |  Georgia Tech
1303  Ella Ryan                 =  +0.49      149  |   -0.44 1961 |   +0.93  789 |  +18.96  352 |  Arizona St.
1304  Janessa Kelley            =  +0.49      179  |   -0.15 1704 |   +0.64 1010 |  -14.03 2550 |  Alabama A&M
1305  Kya Smith                 =  +0.49      327  |   -0.13 1685 |   +0.61 1035 |   +3.72 1167 |  Army West Point
1306  Cora Horvath              =  +0.49      298  |   +0.43 1214 |   +0.06 1571 |   -1.68 1638 |  East Texas A&M
1307  Dorja Zaja                =  +0.48      145  |   -0.27 1807 |   +0.75  925 |  +12.32  600 |  Wisconsin
1308  Makena Christian          =  +0.48      181  |   +0.61 1079 |   -0.13 1759 |  +22.05  275 |  Minnesota
1309  Grace Hintz               =  +0.48      258  |   +1.35  635 |   -0.86 2431 |   +0.17 1468 |  Weber St.
1310  Shakara McCline           =  +0.48      273  |   -0.25 1788 |   +0.74  933 |   +5.51 1013 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Kamryn Doty               =  +0.48      311  |   -0.32 1862 |   +0.81  870 |   +2.67 1262 |  Elon
1312  Alannah Nerocker          =  +0.48      280  |   -1.88 2933 |   +2.36  154 |   -3.72 1825 |  Bethune-Cookman
1313  Channah Gannon            =  +0.48      185  |   -0.53 2043 |   +1.01  722 |   -6.26 2058 |  Southern Ind.
1314  Madison Roman             =  +0.47      387  |   +0.25 1346 |   +0.22 1403 |   +0.07 1480 |  UAlbany
1315  Keiara Gregory            =  +0.47      112  |   -0.68 2174 |   +1.15  629 |   +3.77 1161 |  Bethune-Cookman
1316  Destiny Whitaker          =  +0.47      125  |   +0.61 1075 |   -0.15 1778 |   +1.91 1318 |  UIW
1317  Alisha Murray             =  +0.47      206  |   -0.85 2312 |   +1.31  536 |  -13.80 2538 |  Alabama A&M
1318  Shorna Preston            =  +0.46      115  |   -1.16 2539 |   +1.63  375 |   +5.97  978 |  FIU
1319  Quinn Eubank              =  +0.46      407  |   -0.09 1644 |   +0.55 1085 |   -6.63 2086 |  Belmont
1320  Aubrey Hishaw             =  +0.46      219  |   -0.77 2258 |   +1.23  574 |   -7.05 2115 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Aliya McIver              =  +0.46      356  |   -0.19 1734 |   +0.64 1009 |   +3.78 1160 |  Rider
1322  Anjanae Richardson        =  +0.45      316  |   +0.90  856 |   -0.45 2037 |   +2.92 1238 |  Memphis
1323  Dominique Nesland         =  +0.45      258  |   +1.62  499 |   -1.17 2654 |   -5.14 1973 |  Montana
1324  Mauriana Hashemian-Orr    =  +0.45      107  |   -0.34 1874 |   +0.79  887 |   +8.81  776 |  UC Santa Barbara
1325  Amit Arieli               =  +0.45      201  |   +0.83  899 |   -0.38 1971 |   -7.96 2188 |  Campbell
1326  Ashley Chea               =  +0.45      383  |   +1.74  449 |   -1.28 2723 |   +4.49 1110 |  Princeton
1327  Francesca Baldassarre     =  +0.45      139  |   +0.23 1358 |   +0.22 1405 |  +22.86  255 |  Virginia Tech
1328  Sophia Mindermann         =  +0.44      320  |   +0.49 1168 |   -0.04 1673 |   -1.95 1661 |  Pacific
1329  Gabriela Escorial Ferrero =  +0.44      186  |   +0.46 1188 |   -0.02 1646 |   +2.53 1274 |  Seattle U
1330  Jaidyn Gunter             =  +0.44      162  |   -0.60 2110 |   +1.05  701 |   +7.00  908 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Jayci Rath                =  +0.44      215  |   -0.26 1795 |   +0.70  965 |   +0.77 1414 |  St. Thomas (MN)
1332  Emmie Streams-Stevens     =  +0.44      258  |   +0.82  910 |   -0.38 1962 |   -8.66 2226 |  Maine
1333  Mikaia Litza              =  +0.44      548  |   +1.66  484 |   -1.22 2680 |   +3.12 1221 |  DePaul
1334  Georgia Simonsen          =  +0.44      306  |   -0.59 2101 |   +1.03  719 |   -3.31 1792 |  Radford
1335  Emerie Bohanon            =  +0.44      153  |   +0.61 1077 |   -0.18 1800 |   +3.35 1195 |  Central Ark.
1336  E'Zaria Adams             =  +0.44      235  |   +1.91  381 |   -1.48 2824 |   -3.94 1855 |  IU Indy
1337  Caroline Mullins          =  +0.43      307  |   +0.93  841 |   -0.49 2084 |   -2.48 1705 |  Coastal Carolina
1338  Alyvia McCorkle           =  +0.43      310  |   +0.71  994 |   -0.27 1881 |   +3.87 1152 |  Houston
1339  Lyriq Mastin              =  +0.43      231  |   -0.10 1652 |   +0.54 1098 |   +0.16 1470 |  Tennessee Tech
1340  Lauren Bailey             =  +0.43      174  |   -1.23 2588 |   +1.67  357 |  +10.54  669 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Brooklyn Hall             =  +0.43      297  |   +0.47 1181 |   -0.04 1669 |   +3.76 1162 |  Marquette
1342  Claire Fraser             =  +0.43      337  |   +1.17  710 |   -0.75 2307 |   +1.44 1359 |  Seattle U
1343  Caroline Dotsey           =  +0.42      312  |   +0.01 1535 |   +0.41 1200 |   +1.73 1335 |  Massachusetts
1344  Alexica Murphy            =  +0.42      265  |   +1.06  769 |   -0.64 2212 |   -3.52 1813 |  South Carolina St.
1345  Jacei Denley              =  +0.42      320  |   -0.34 1878 |   +0.76  917 |   -1.03 1583 |  Lamar University
1346  Jordan Barnes             =  +0.42      113  |   +0.31 1302 |   +0.10 1513 |   +4.65 1098 |  Rider
1347  Maayan Cohen              =  +0.42      286  |   +0.81  914 |   -0.40 1991 |   +3.36 1193 |  Middle Tenn.
1348  Kaitlyn Duhon             =  +0.41      289  |   +1.12  738 |   -0.71 2283 |   +3.72 1166 |  Auburn
1349  Blayke Brackens           =  +0.40      181  |   -0.82 2292 |   +1.22  583 |   -1.22 1605 |  East Texas A&M
1350  Olivia Rodrigues          =  +0.40      294  |   +0.14 1428 |   +0.26 1364 |   -4.73 1938 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Lia Anderson              =  +0.39      165  |   -0.23 1764 |   +0.62 1029 |   +0.95 1397 |  Ga. Southern
1352  Meghan Gentile            =  +0.39      326  |   +0.71  989 |   -0.32 1914 |   +0.80 1411 |  West Ga.
1353  Savannah Scott            =  +0.39      142  |   +0.54 1135 |   -0.15 1775 |   +6.13  970 |  Auburn
1354  Abbie Boutilier           =  +0.39      264  |   -1.76 2873 |   +2.15  209 |  -12.88 2505 |  Eastern Ill.
1355  Khloe Ford                =  +0.39      343  |   +1.39  609 |   -1.00 2535 |   +6.97  913 |  Missouri
1356  Laterria Green            =  +0.39      107  |   -0.09 1647 |   +0.48 1133 |   -0.75 1551 |  Longwood
1357  Maliyah Meeks             =  +0.39      172  |   +0.45 1197 |   -0.06 1691 |   -4.33 1892 |  Troy
1358  Bella Hasan               =  +0.39      208  |   +0.47 1185 |   -0.08 1716 |   -1.23 1606 |  Southern Utah
1359  Jailynn Brill             =  +0.38      279  |   -0.12 1673 |   +0.51 1115 |   -2.04 1670 |  East Texas A&M
1360  Sam Wills                 =  +0.38      131  |   +0.38 1252 |   +0.01 1625 |   -3.65 1821 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Nyla McFadden             =  +0.38      226  |   +0.03 1520 |   +0.35 1264 |   +7.87  842 |  UCF
1362  Jayla McClinton           =  +0.38      254  |   +1.38  621 |   -1.00 2533 |   -1.72 1644 |  SIUE
1363  Tannika Leger-Walker      =  +0.38      112  |   +0.08 1477 |   +0.30 1314 |  -11.14 2396 |  Omaha
1364  Drew Jordon               =  +0.38      186  |   -1.20 2571 |   +1.58  396 |   -2.69 1729 |  New Mexico
1365  Maria Burliga             =  +0.38      317  |   -0.04 1588 |   +0.42 1195 |   +6.49  945 |  San Francisco
1366  Ma'Riya Vincent           =  +0.38      369  |   -0.03 1583 |   +0.41 1201 |   -1.14 1599 |  Wichita St.
1367  Addy Horsley              =  +0.38      199  |   +0.52 1149 |   -0.14 1772 |   -4.26 1884 |  Utah St.
1368  Isabella Casey            =  +0.38      256  |   +1.61  509 |   -1.23 2689 |   +2.50 1275 |  Bucknell
1369  Rubi Gray                 =  +0.38      338  |   -0.59 2099 |   +0.97  760 |  +10.37  675 |  Fresno St.
1370  Melicia Nelson            =  +0.37      206  |   -0.19 1739 |   +0.57 1069 |   -1.82 1654 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Amaya Redd                =  +0.37      253  |   -0.98 2388 |   +1.35  516 |   +0.59 1430 |  Tennessee Tech
1372  Avery Waddington          =  +0.37      282  |   +0.77  938 |   -0.40 1993 |   -6.52 2079 |  Montana
1373  Caitlin Frost             =  +0.37      252  |   +0.58 1104 |   -0.21 1833 |   +2.85 1246 |  Stony Brook
1374  Diann Jackson             =  +0.37      216  |   +0.56 1122 |   -0.19 1818 |   -4.66 1929 |  Buffalo
1375  Zy Thompson               =  +0.36      191  |   +0.07 1484 |   +0.29 1321 |   +1.21 1379 |  McNeese
1376  Anna Kunzwiler            =  +0.36      244  |   -0.20 1744 |   +0.56 1082 |   -0.12 1493 |  Bucknell
1377  Mary-Kate Tshibuabua      =  +0.36      313  |   +1.00  804 |   -0.64 2213 |   +4.35 1124 |  George Mason
1378  Ada Anamekwe              =  +0.36      233  |   -0.51 2020 |   +0.87  827 |   +0.54 1434 |  Mercer
1379  Marisa Chapman            =  +0.36      292  |   -1.10 2488 |   +1.45  461 |   +4.17 1136 |  Yale
1380  Dakota Nap                =  +0.36      209  |   -0.41 1934 |   +0.76  915 |   +0.97 1395 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Ava Sawi                  =  +0.36      203  |   -0.52 2030 |   +0.88  825 |   +8.23  814 |  Furman
1382  Shy Hawkins               =  +0.35      123  |   -0.60 2111 |   +0.96  766 |  +13.02  568 |  Syracuse
1383  Charia Smith              =  +0.35      448  |   +1.38  616 |   -1.03 2573 |   -0.80 1559 |  Bradley
1384  Gabby Reynolds            =  +0.34      392  |   +1.02  791 |   -0.67 2250 |   +3.99 1146 |  George Washington
1385  Soma Okolo                =  +0.34      133  |   +0.52 1142 |   -0.18 1804 |  +20.60  305 |  Miami (FL)
1386  Madison Lepley            =  +0.34      149  |   -0.59 2094 |   +0.93  787 |   -1.49 1619 |  Purdue Fort Wayne
1387  Zynaye Henry              =  +0.34      124  |   -0.39 1925 |   +0.73  937 |   -2.85 1744 |  La Salle
1388  Emma Lizotte              =  +0.34      127  |   -0.40 1931 |   +0.74  932 |   -0.76 1553 |  Holy Cross
1389  Chloe Emanga              =  +0.34      106  |   -1.05 2449 |   +1.39  499 |  +10.52  671 |  FIU
1390  Olivia Kulyk              =  +0.33      239  |   -0.61 2115 |   +0.94  781 |   +5.05 1062 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Josie Gilvin              =  +0.33      263  |   +0.09 1463 |   +0.25 1381 |   -1.58 1627 |  Western Ky.
1392  Emmy Stout                =  +0.33      283  |   -0.34 1882 |   +0.68  980 |   -4.65 1927 |  Liberty
1393  Maeva GAUFFRENET          =  +0.33      204  |   +0.39 1248 |   -0.05 1684 |   +1.11 1390 |  Idaho St.
1394  Kaylah Thornton           =  +0.33      205  |   -0.28 1818 |   +0.61 1039 |   -9.66 2285 |  Akron
1395  Peris Smith               =  +0.33      182  |   -0.02 1563 |   +0.34 1272 |   -8.47 2217 |  Campbell
1396  Isabella Wesley           =  +0.33      323  |   +0.31 1301 |   +0.01 1617 |   -1.81 1653 |  Brown
1397  Emmah McAmis              =  +0.33      345  |   +0.73  972 |   -0.40 1997 |   +5.22 1046 |  ETSU
1398  Zeryhia Aokuso            =  +0.32      278  |   +0.71  992 |   -0.38 1973 |   +1.26 1371 |  Gonzaga
1399  Rezia Castillo            =  +0.32      316  |   -0.57 2073 |   +0.89  814 |   -2.66 1721 |  East Texas A&M
1400  Frances Ulysse            =  +0.32      252  |   +1.02  792 |   -0.70 2274 |   -0.61 1538 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Jorey Buwalda             =  +0.32      180  |   +0.49 1169 |   -0.17 1789 |   +3.79 1159 |  Green Bay
1402  Filippa Tilliander        =  +0.31      167  |   -1.45 2703 |   +1.77  321 |   +4.92 1078 |  Oregon
1403  Shelby Bowman             =  +0.31      212  |   +0.09 1468 |   +0.22 1402 |   -5.60 2007 |  Western Ill.
1404  Gabby Wilke               =  +0.31      261  |   -0.01 1555 |   +0.32 1300 |   -6.24 2056 |  Loyola Chicago
1405  Nuria Mucongo             =  +0.31      179  |   -0.49 1991 |   +0.79  879 |  -10.94 2376 |  ULM
1406  Myka Perry                =  +0.31      297  |   -0.26 1798 |   +0.57 1074 |   -3.86 1847 |  SFA
1407  Madison Howard            =  +0.30      226  |   +1.17  709 |   -0.87 2441 |   +5.50 1014 |  Syracuse
1408  Nora Ezike                =  +0.30      366  |   +0.20 1376 |   +0.10 1522 |   -6.06 2036 |  Stanford
1409  Jordyn DeVaughn           =  +0.30      336  |   +0.58 1105 |   -0.27 1884 |   +2.66 1263 |  Air Force
1410  PATIENCE JOHN             =  +0.30      147  |   -0.24 1773 |   +0.54 1095 |  -14.10 2555 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Sienna Papanastasiou-Thom =  +0.30      300  |   +1.56  532 |   -1.26 2707 |   +3.33 1199 |  Vermont
1412  Kayla Jones               =  +0.30      340  |   +0.26 1342 |   +0.04 1580 |   +5.07 1057 |  LMU (CA)
1413  Jami Hill                 =  +0.30      244  |   +1.14  724 |   -0.84 2407 |  +15.28  486 |  Pittsburgh
1414  Brianna Mead              =  +0.29      309  |   +0.93  842 |   -0.63 2210 |   -4.07 1864 |  North Florida
1415  Ines Zounia               =  +0.29      122  |   +0.58 1106 |   -0.28 1890 |   +3.25 1210 |  Grand Canyon
1416  Holland Harris            =  +0.29      148  |   -0.51 2013 |   +0.79  878 |  +12.10  614 |  Clemson
1417  Yanniah Boyd              =  +0.29      403  |   +0.83  900 |   -0.55 2132 |   -2.44 1701 |  Binghamton
1418  Shay Shippen              =  +0.29      206  |   +0.68 1023 |   -0.39 1981 |   -5.62 2009 |  Montana
1419  Rayna Williams            =  +0.29      256  |   -1.46 2707 |   +1.75  327 |  -11.39 2418 |  A&M-Corpus Christi
1420  Brooke Suttle             =  +0.29      368  |   +0.65 1044 |   -0.36 1948 |   +5.00 1069 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Ada Toribio               =  +0.28      447  |   +0.12 1440 |   +0.16 1461 |   +6.13  971 |  VCU
1422  Miriam Diala              =  +0.28      128  |   +1.10  744 |   -0.82 2390 |   +1.87 1322 |  Toledo
1423  Gabby Mundy               =  +0.28      180  |   +0.40 1236 |   -0.12 1749 |   -0.67 1544 |  Wofford
1424  Channing Williams         =  +0.28      229  |   -0.49 1995 |   +0.77  911 |  -18.12 2734 |  Delaware St.
1425  Ari Mercado               =  +0.28      135  |   -0.55 2058 |   +0.82  862 |   +3.11 1225 |  William & Mary
1426  Madison Huhn              =  +0.28      116  |   +0.64 1054 |   -0.37 1954 |  -12.59 2486 |  UTRGV
1427  JaKayla Thompson          =  +0.27      247  |   -1.62 2781 |   +1.89  286 |   -5.04 1965 |  Liberty
1428  Caitlyn Jones             =  +0.27      544  |   +1.09  748 |   -0.82 2389 |   +5.49 1015 |  UCF
1429  Angel Jones               =  +0.27      314  |   -1.02 2426 |   +1.30  544 |   +1.62 1342 |  Hofstra
1430  Vienna Murray             =  +0.27      111  |   +0.49 1164 |   -0.23 1845 |  +23.58  239 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Rebecca Osei-Owusu        =  +0.27      316  |   +0.26 1337 |   +0.01 1626 |   -7.13 2120 |  FDU
1432  Kate Wernli               =  +0.25      259  |   +0.39 1243 |   -0.13 1765 |   -2.54 1707 |  New Mexico
1433  Julia Leach               =  +0.25      270  |   -1.19 2561 |   +1.45  466 |   +1.39 1364 |  Air Force
1434  Eva Wilkerson             =  +0.25      260  |   -0.42 1944 |   +0.67  985 |   -0.39 1522 |  Towson
1435  Ramiah Augurson           =  +0.25      258  |   -1.23 2583 |   +1.48  450 |   +6.58  935 |  Southern Miss.
1436  Mary Carter               =  +0.25      429  |   +0.84  898 |   -0.59 2161 |   +5.03 1066 |  Wake Forest
1437  Ni'Kiah Chesterfield      =  +0.24      286  |   +1.28  659 |   -1.04 2574 |   +4.91 1079 |  Marshall
1438  Zoe Stewart               =  +0.24      501  |   +0.81  912 |   -0.57 2151 |   -2.04 1669 |  Howard
1439  Alexandra Eschmeyer       =  +0.24      397  |   +0.18 1393 |   +0.06 1563 |   -5.74 2018 |  Stanford
1440  Viki Matulevicius         =  +0.24      164  |   -0.02 1569 |   +0.26 1360 |   +0.64 1426 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Sienna Dauer              =  +0.23      220  |   -0.59 2093 |   +0.82  866 |   +8.84  772 |  UNCW
1442  Isabella Miljkovic        =  +0.23      114  |   +0.39 1245 |   -0.16 1784 |   +0.77 1415 |  Western Mich.
1443  Chaney Spencer            =  +0.23      221  |   +0.05 1501 |   +0.18 1444 |  +10.87  658 |  Texas A&M
1444  Mia Moore                 =  +0.23      260  |   -1.10 2493 |   +1.33  525 |   -3.19 1779 |  Queens (NC)
1445  Mia Hammonds              =  +0.23      330  |   -0.88 2333 |   +1.11  657 |   -2.74 1733 |  UTSA
1446  Kamille Brown             =  +0.23      270  |   +0.90  859 |   -0.67 2248 |   -1.64 1632 |  Western Ky.
1447  Sienna Wolfe              =  +0.23      179  |   +0.66 1031 |   -0.44 2029 |   -5.14 1975 |  Wofford
1448  Ruke Ogbevire             =  +0.22      119  |   +0.27 1330 |   -0.04 1672 |   -1.49 1620 |  Sam Houston
1449  Taylah Murtagh            =  +0.22      286  |   -0.71 2206 |   +0.93  786 |   -3.86 1846 |  Manhattan
1450  Aisha Dabo                =  +0.21      176  |   -0.00 1550 |   +0.22 1407 |   +4.01 1145 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Aili Tanke                =  +0.21      406  |   +0.20 1378 |   +0.01 1615 |   -6.51 2077 |  Nevada
1452  Marta Guilera             =  +0.21      278  |   -0.22 1760 |   +0.43 1182 |   -2.98 1758 |  Winthrop
1453  Diamond Watters           =  +0.21      172  |   +0.96  820 |   -0.75 2313 |   +0.84 1408 |  Towson
1454  Claudia Fiel              =  +0.21      323  |   -0.28 1819 |   +0.49 1130 |   +5.79  991 |  Iona
1455  Kaitlin Cassidy           =  +0.21      205  |   -0.25 1786 |   +0.46 1155 |   -3.28 1789 |  SIUE
1456  Caitie Gingras            =  +0.20      152  |   -0.15 1700 |   +0.35 1265 |   +4.75 1091 |  Eastern Wash.
1457  Chloe Mann                =  +0.20      328  |   +0.17 1401 |   +0.04 1588 |   +2.92 1239 |  Grand Canyon
1458  Karsyn Norman             =  +0.20      453  |   +0.65 1037 |   -0.45 2038 |   -5.69 2013 |  Ball St.
1459  Jada Kennedy              =  +0.20      167  |   +1.51  550 |   -1.31 2732 |   +7.15  891 |  Portland
1460  Isaline Alexander         =  +0.20      160  |   +0.65 1035 |   -0.45 2041 |  +17.25  420 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Gracyn Lovette            =  +0.20      400  |   -0.19 1733 |   +0.39 1225 |   -1.05 1585 |  Lehigh
1462  Jayden McBride            =  +0.20      202  |   +0.63 1064 |   -0.44 2028 |   -3.94 1856 |  App State
1463  Alexis Eberz              =  +0.20      244  |   +1.03  786 |   -0.84 2403 |   -0.17 1500 |  Villanova
1464  Torin Rogers              =  +0.19      299  |   -0.59 2091 |   +0.77  904 |   -5.18 1978 |  App State
1465  Mar'Cyah Willis           =  +0.18      136  |   +0.17 1399 |   +0.01 1619 |   -4.26 1885 |  Sam Houston
1466  Morgan Maldonado          =  +0.18      321  |   +0.80  921 |   -0.62 2200 |   +5.12 1054 |  Boise St.
1467  NaTallia Urlacher         =  +0.18      251  |   -0.66 2157 |   +0.83  851 |   -9.59 2282 |  Saint Mary's (CA)
1468  Joy Madison-Key           =  +0.18      294  |   -0.62 2125 |   +0.80  877 |  +11.45  635 |  Louisiana Tech
1469  KLEIGHONNA.GRABLE         =  +0.17      132  |   -1.24 2592 |   +1.41  485 |   -6.99 2112 |  South Carolina St.
1470  Milee Smith               =  +0.17      252  |   +0.23 1357 |   -0.06 1690 |   +8.82  774 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  J'Adore Young             =  +0.17      404  |   +0.65 1045 |   -0.48 2072 |   -6.19 2048 |  Providence
1472  Anisa Akinola             =  +0.17      273  |   -1.81 2904 |   +1.98  259 |   -1.76 1647 |  Queens (NC)
1473  Paula Tirado              =  +0.17      116  |   -0.33 1870 |   +0.50 1118 |   +6.30  959 |  San Francisco
1474  Morgan Sieper             =  +0.17      350  |   +0.16 1408 |   +0.01 1627 |   -3.54 1814 |  Tennessee Tech
1475  MG Talle                  =  +0.16      354  |   +0.03 1522 |   +0.14 1483 |   +6.47  947 |  Dayton
1476  Imani Daniel              =  +0.16      326  |   +0.23 1360 |   -0.07 1699 |   -1.87 1655 |  Louisiana
1477  Peyton White              =  +0.16      141  |   -0.46 1975 |   +0.62 1031 |   +0.97 1396 |  Towson
1478  Chloe Oliver              =  +0.15      304  |   +1.57  524 |   -1.42 2788 |   -0.32 1513 |  Cleveland St.
1479  Ally Timm                 =  +0.15      455  |   +0.71  987 |   -0.56 2144 |   +3.25 1211 |  DePaul
1480  Tyonna Bailey             =  +0.15      492  |   +0.77  941 |   -0.61 2188 |   +0.74 1418 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Emma Zuniga               =  +0.15      278  |   +1.11  742 |   -0.96 2505 |  -14.40 2570 |  Portland St.
1482  Keyarah Rainey            =  +0.15      153  |   +0.63 1065 |   -0.48 2078 |   +4.61 1100 |  Towson
1483  Spela Brecelj             =  +0.15      309  |   +0.22 1366 |   -0.07 1702 |   +6.09  974 |  California Baptist
1484  Mia Bergstrom             =  +0.15      423  |   +0.29 1314 |   -0.14 1774 |   +0.29 1454 |  Saint Louis
1485  Ciniya Moore              =  +0.15      321  |   +0.94  834 |   -0.79 2363 |   +5.13 1053 |  Yale
1486  Aliyah Green              =  +0.15      156  |   -0.42 1949 |   +0.57 1066 |   -8.64 2225 |  North Dakota
1487  Dani Guedet               =  +0.14      345  |   -0.11 1658 |   +0.25 1370 |   -6.83 2100 |  Valparaiso
1488  Desireck Nieves           =  +0.14      375  |   -0.43 1952 |   +0.57 1067 |  -12.41 2474 |  Stetson
1489  Isabel Joao               =  +0.14      357  |   -1.03 2435 |   +1.17  615 |   +0.51 1437 |  UTEP
1490  N'na Konate               =  +0.14      176  |   +0.04 1510 |   +0.10 1525 |   +4.70 1094 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Mary Gibbons              =  +0.14      340  |   -0.06 1613 |   +0.20 1423 |   -7.10 2119 |  Navy
1492  Tristan Rickenbacker      =  +0.14      191  |   -0.13 1688 |   +0.27 1348 |   -2.82 1740 |  East Carolina
1493  Bailey Timmons            =  +0.14      278  |   -0.35 1890 |   +0.49 1131 |   -1.93 1659 |  Louisiana
1494  Syriah Daniels            =  +0.13      105  |   -0.26 1800 |   +0.40 1215 |   +9.09  752 |  Auburn
1495  Aliyah Duval              =  +0.13      182  |   +0.04 1512 |   +0.09 1527 |  -10.61 2349 |  Oral Roberts
1496  Jahda Denis               =  +0.13      512  |   +1.62  500 |   -1.49 2827 |   +0.38 1447 |  Saint Louis
1497  Fatima Ibrahim            =  +0.13      157  |   +0.76  946 |   -0.63 2205 |   +8.28  811 |  Dayton
1498  Brecken Snotherly         =  +0.13      490  |   +0.39 1242 |   -0.26 1870 |   +4.93 1074 |  High Point
1499  Alanna Benoit             =  +0.13      160  |   -0.64 2140 |   +0.77  907 |   -5.87 2027 |  Quinnipiac
1500  Ava Miles                 =  +0.12      145  |   +0.52 1147 |   -0.39 1987 |  +23.25  248 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Kennedy Langham           =  +0.12      230  |   -1.12 2511 |   +1.25  567 |   -0.81 1560 |  Southern Miss.
1502  Atlee Vanesko             =  +0.12      138  |   +0.69 1010 |   -0.57 2150 |  +20.28  313 |  Ohio St.
1503  Olivia O'Meally           =  +0.12      138  |   -0.83 2297 |   +0.95  776 |   +2.33 1292 |  NJIT
1504  Aniyah Riddell            =  +0.12      134  |   +0.51 1157 |   -0.39 1983 |   +8.07  824 |  Idaho
1505  Alexandra Eldredge        =  +0.12      148  |   -1.47 2712 |   +1.59  391 |   +0.37 1448 |  Dartmouth
1506  Tamar Bargal              =  +0.12      136  |   -0.17 1713 |   +0.28 1336 |   -3.64 1820 |  San Jose St.
1507  Taylor Rietveld           =  +0.12      144  |   +0.49 1165 |   -0.38 1961 |   -3.81 1843 |  North Texas
1508  Kimora Jenkins            =  +0.11      117  |   +0.07 1488 |   +0.04 1579 |   -4.54 1917 |  Mercer
1509  Taia McMechan             =  +0.11      216  |   +0.05 1502 |   +0.06 1568 |   -1.02 1581 |  Sacred Heart
1510  Ariella Henigan           =  +0.11      409  |   -0.58 2088 |   +0.69  968 |   -3.19 1780 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Whitney Stafford          =  +0.11      376  |   +0.23 1361 |   -0.12 1756 |  -14.58 2582 |  Kent St.
1512  Kameryn Dorsey            =  +0.10      259  |   -0.37 1911 |   +0.47 1144 |   -0.79 1556 |  Binghamton
1513  Olivia Brown              =  +0.10      312  |   +0.50 1158 |   -0.40 1995 |  -14.99 2601 |  Wright St.
1514  Kate Holmquist            =  +0.10      125  |   -0.78 2261 |   +0.88  817 |   -5.29 1987 |  Montana
1515  Taylor Spencer            =  +0.10      138  |   +0.60 1085 |   -0.50 2091 |   -1.03 1582 |  Sam Houston
1516  Maria Messling            =  +0.10      214  |   +0.02 1531 |   +0.08 1535 |   -4.80 1944 |  Western Ill.
1517  TeSani Green              =  +0.10      125  |   +0.17 1397 |   -0.07 1704 |   -1.39 1613 |  Lamar University
1518  Paula Lopez               =  +0.10      469  |   -0.08 1623 |   +0.17 1452 |   -3.27 1788 |  Detroit Mercy
1519  Anna Habra                =  +0.09      290  |   -0.85 2313 |   +0.95  777 |   -9.29 2263 |  Eastern Mich.
1520  Aspen Caldwell            =  +0.09      381  |   -0.16 1708 |   +0.25 1365 |   +0.14 1473 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Jaety Mandaquit           =  +0.09      153  |   -0.21 1756 |   +0.31 1312 |   +3.69 1169 |  Sacramento St.
1522  Faith McCallop            =  +0.09      208  |   -0.08 1631 |   +0.18 1447 |   -1.25 1607 |  Central Ark.
1523  Taelar Felton             =  +0.09      156  |   -0.10 1650 |   +0.19 1428 |  -26.15 3014 |  Southern U.
1524  Ella Mahaffey             =  +0.09      271  |   +0.21 1374 |   -0.12 1747 |   -7.54 2157 |  Colgate
1525  Emilia Coleman            =  +0.09      266  |   -0.68 2173 |   +0.77  906 |   -5.82 2026 |  La Salle
1526  Angeliki Ziaka            =  +0.09      373  |   -0.51 2015 |   +0.60 1050 |   -2.88 1747 |  UC Davis
1527  Kobi Barnes               =  +0.09      264  |   +1.09  750 |   -1.00 2538 |   +0.74 1417 |  West Ga.
1528  Mya Nicholson             =  +0.09      251  |   -0.74 2226 |   +0.83  856 |   -8.35 2211 |  UNI
1529  Lexi Sepulveda            =  +0.09      251  |   +0.59 1100 |   -0.50 2094 |   -5.26 1986 |  Southern Ind.
1530  Nohealani Stores          =  +0.09      118  |   -0.88 2334 |   +0.96  763 |   +5.43 1023 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Hannah Robbins            =  +0.09      265  |   -0.09 1641 |   +0.18 1446 |   -0.52 1531 |  Weber St.
1532  Delaney White             =  +0.09      223  |   -0.74 2229 |   +0.83  855 |   +2.72 1256 |  UC Irvine
1533  Maria Konstantinidou      =  +0.09      122  |   -0.14 1695 |   +0.23 1397 |   +2.42 1287 |  San Diego St.
1534  Khloe Miller              =  +0.08      209  |   -0.74 2230 |   +0.83  857 |   -1.08 1589 |  Temple
1535  Olivia Downs              =  +0.08      282  |   -0.19 1738 |   +0.28 1341 |   +3.18 1217 |  South Dakota
1536  Avery Watkins             =  +0.08      163  |   -0.03 1577 |   +0.11 1508 |   +9.30  741 |  Pittsburgh
1537  Katie Diao                =  +0.08      182  |   +0.70 1000 |   -0.62 2198 |   +5.41 1025 |  Yale
1538  Taja Bennett              =  +0.08      145  |   +0.20 1384 |   -0.12 1748 |   +0.15 1471 |  SFA
1539  Arly Zapata               =  +0.08      177  |   -0.21 1753 |   +0.29 1331 |  -16.05 2650 |  Coppin St.
1540  Katelyn Field             =  +0.07      127  |   +0.37 1260 |   -0.29 1896 |   +4.76 1087 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Ema Rychtecka             =  +0.07      203  |   +0.80  922 |   -0.73 2298 |   -1.59 1628 |  Delaware
1542  NiYonna Asbelle           =  +0.07      387  |   -0.29 1836 |   +0.36 1256 |  -11.30 2407 |  UNC Asheville
1543  Oralye Kiefer             =  +0.07      292  |   -0.25 1782 |   +0.32 1304 |   -3.15 1774 |  Sacred Heart
1544  Liz Freihofer             =  +0.07      440  |   -0.40 1927 |   +0.46 1150 |   +2.77 1254 |  Eastern Ky.
1545  Jala Wilson               =  +0.05      270  |   -0.70 2198 |   +0.76  921 |   -1.11 1592 |  Mercer
1546  Izzy Pugh                 =  +0.05      251  |   +0.65 1039 |   -0.60 2171 |   -4.50 1915 |  Milwaukee
1547  Mary Carden               =  +0.05      114  |   -0.19 1735 |   +0.24 1389 |   +0.28 1458 |  Cincinnati
1548  Isobel Bunyan             =  +0.05      133  |   -1.00 2404 |   +1.04  704 |   -1.04 1584 |  Montana St.
1549  Geren Hawthorne           =  +0.04      107  |   -0.35 1884 |   +0.39 1223 |   -9.49 2276 |  Jacksonville
1550  Jorah Eppley              =  +0.04      356  |   +0.69 1013 |   -0.64 2220 |  -11.93 2449 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Sofia Vitucci             =  +0.04      367  |   +1.78  437 |   -1.73 2914 |   -4.30 1888 |  Canisius
1552  Simone Pelish             =  +0.04      301  |   +0.85  894 |   -0.81 2380 |   -0.40 1524 |  Villanova
1553  Isla Juffermans           =  +0.04      282  |   +0.23 1362 |   -0.19 1817 |   -7.59 2162 |  Col. of Charleston
1554  Julia Corsentino          =  +0.04      258  |   -0.25 1791 |   +0.29 1326 |   -3.05 1766 |  Marist
1555  Danni Scully              =  +0.03      165  |   +0.89  867 |   -0.85 2422 |   -0.31 1512 |  Ohio
1556  Madilyn Dogs              =  +0.03      296  |   -1.04 2443 |   +1.07  681 |   +1.87 1324 |  NJIT
1557  Maddy Potts               =  +0.03      224  |   -0.59 2098 |   +0.62 1032 |   -3.73 1826 |  Saint Joseph's
1558  Evangelia Paulk           =  +0.03      134  |   +0.65 1040 |   -0.62 2199 |  +10.77  661 |  Iowa St.
1559  Zhen Craft                =  +0.03      159  |   +0.11 1451 |   -0.08 1719 |  +21.97  277 |  Tennessee
1560  Jayla Constant            =  +0.03      329  |   -0.06 1604 |   +0.09 1531 |   -2.22 1682 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Amiya Moses               =  +0.03      251  |   -0.64 2147 |   +0.67  986 |   -5.10 1970 |  La Salle
1562  Jim'Miyah Branton         =  +0.03      305  |   -0.48 1985 |   +0.50 1117 |   +1.26 1372 |  Austin Peay
1563  Joya Crawford             =  +0.02      298  |   +0.87  880 |   -0.85 2415 |   +4.02 1144 |  Cincinnati
1564  Olivia Medford            =  +0.02      266  |   -0.50 2005 |   +0.52 1106 |   -3.66 1822 |  Tarleton St.
1565  Aryelle Stevens           =  +0.02      215  |   +0.64 1061 |   -0.61 2187 |  -11.48 2425 |  Georgia St.
1566  Deborah Ogayemi           =  +0.02      276  |   -1.19 2558 |   +1.21  592 |   -1.66 1637 |  Sam Houston
1567  Colleen Besachio          =  +0.02      224  |   +0.20 1379 |   -0.18 1806 |   +3.38 1192 |  Rider
1568  Briana Rivera             =  +0.02      361  |   -0.09 1636 |   +0.10 1512 |   -6.85 2101 |  Samford
1569  Morgan Trigueiro          =  +0.02      194  |   -0.37 1915 |   +0.39 1227 |   -0.85 1569 |  Southern Utah
1570  Macie Taylor              =  +0.01      402  |   +0.62 1073 |   -0.61 2179 |   -0.52 1530 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Brynn Lusby               =  +0.01      153  |   -0.14 1693 |   +0.15 1468 |   -2.66 1722 |  North Ala.
1572  Martina Boba              =  +0.01      284  |   -0.38 1921 |   +0.39 1220 |   +5.72  995 |  Bryant
1573  Savannah White            =  +0.01      344  |   -0.30 1849 |   +0.31 1310 |  -12.25 2463 |  Penn St.
1574  Komari Booker             =  +0.01      106  |   +0.67 1028 |   -0.66 2241 |   -3.50 1812 |  NIU
1575  Grace Booth               =  +0.01      350  |   +0.73  978 |   -0.72 2293 |   +1.81 1329 |  USC Upstate
1576  Myriam Traore             =  +0.01      238  |   -0.49 1992 |   +0.49 1126 |   -0.23 1503 |  Robert Morris
1577  Morgan Matthews           =  +0.00      274  |   -0.16 1709 |   +0.16 1458 |   +0.73 1420 |  Northeastern
1578  Elyse MacDonough          =  -0.00      352  |   -0.55 2059 |   +0.55 1091 |   +2.45 1281 |  St. Bonaventure
1579  Jada Williams             =  -0.00      193  |   +0.34 1275 |   -0.35 1937 |   -7.89 2185 |  Milwaukee
1580  Yirsy Quéliz              =  -0.01      303  |   -0.37 1910 |   +0.36 1260 |   +0.49 1439 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Tahira Muhammad           =  -0.01      198  |   +0.51 1154 |   -0.52 2113 |   -2.91 1749 |  Dartmouth
1582  Saniya Jackson            =  -0.01      382  |   +1.76  443 |   -1.77 2928 |   -5.91 2029 |  Troy
1583  D'Asia Thomas-Harris      =  -0.01      276  |   -0.47 1984 |   +0.46 1151 |   +8.71  782 |  Arkansas
1584  Adora Nwude               =  -0.01      231  |   -0.29 1827 |   +0.28 1340 |   +4.39 1122 |  Wake Forest
1585  Jailah Pelly              =  -0.01      340  |   +0.39 1237 |   -0.41 2001 |  -10.81 2365 |  Ark.-Pine Bluff
1586  Reagan Bender             =  -0.01      127  |   +0.01 1534 |   -0.03 1658 |  +17.56  408 |  Louisville
1587  Dayana Mendes             =  -0.01      205  |   +0.64 1052 |   -0.66 2234 |  +17.95  390 |  Miami (FL)
1588  Justice Zimmerman         =  -0.02      138  |   -0.55 2056 |   +0.53 1105 |   +7.94  836 |  Western Caro.
1589  Ava Gugliuzza             =  -0.02      404  |   +0.42 1220 |   -0.44 2030 |   -3.22 1783 |  SIUE
1590  Avery Gordon              =  -0.02      239  |   +0.32 1292 |   -0.34 1933 |   +5.88  985 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Sophia LeGoullon          =  -0.02      123  |   -0.64 2143 |   +0.62 1033 |   +2.07 1310 |  William & Mary
1592  Maren Schmotzer           =  -0.03      195  |   -1.15 2527 |   +1.12  647 |   -8.03 2192 |  UNI
1593  Mylea Monahan             =  -0.03      401  |   -0.81 2282 |   +0.78  889 |   -2.24 1683 |  Drake
1594  Mari Milton               =  -0.03      459  |   -0.06 1614 |   +0.04 1586 |   -2.46 1703 |  Wichita St.
1595  Maya Layton               =  -0.03      249  |   -1.40 2667 |   +1.37  509 |  -18.62 2754 |  Northern Ky.
1596  Sara Schmerbach           =  -0.03      188  |   +0.50 1160 |   -0.53 2118 |   -3.00 1761 |  Santa Clara
1597  Nevaeh Parrish            =  -0.03      160  |   -0.21 1754 |   +0.18 1440 |   +5.25 1043 |  Eastern Wash.
1598  Jasmynne Gibson           =  -0.03      227  |   +0.30 1310 |   -0.33 1927 |   +9.01  758 |  UCF
1599  Ariadna Termis            =  -0.03      304  |   +0.27 1333 |   -0.30 1902 |   -0.55 1535 |  Georgia Tech
1600  Rosalie Esser             =  -0.03      158  |   -0.06 1611 |   +0.03 1597 |   +3.93 1147 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Kylie Diaz                =  -0.04      234  |   -0.35 1897 |   +0.32 1303 |   -1.11 1591 |  UMass Lowell
1602  Brianna Hill              =  -0.04      186  |   -0.75 2237 |   +0.71  957 |  -19.76 2818 |  Chicago St.
1603  Justice Tramble           =  -0.04      234  |   +0.85  893 |   -0.89 2459 |   +1.25 1374 |  Northeastern
1604  Cate Carlson              =  -0.04      322  |   -0.29 1828 |   +0.25 1367 |   -4.73 1937 |  Radford
1605  Cheyanne Kemp             =  -0.04      222  |   +0.13 1436 |   -0.17 1787 |   +0.24 1462 |  Central Ark.
1606  Amani Jenkins             =  -0.04      112  |   -0.61 2119 |   +0.57 1068 |  +19.00  351 |  Virginia Tech
1607  Emani Bennett             =  -0.05      446  |   +1.08  756 |   -1.13 2635 |   -7.33 2142 |  Kansas City
1608  Julianna Almeida          =  -0.05      377  |   +1.86  403 |   -1.91 2972 |   -6.26 2057 |  Navy
1609  Aniyah Ruddock            =  -0.05      312  |   +0.88  877 |   -0.92 2485 |   -0.50 1526 |  Arkansas St.
1610  Xiao Zhang                =  -0.05      185  |   -0.08 1628 |   +0.03 1591 |   +9.48  725 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Celaine Ricco             =  -0.05      138  |   -0.37 1917 |   +0.32 1296 |  +11.42  637 |  Syracuse
1612  Cora Olsen                =  -0.05      227  |   -1.37 2652 |   +1.31  538 |   -8.10 2195 |  Omaha
1613  Markayla Holland          =  -0.05      437  |   -0.57 2081 |   +0.52 1112 |   -1.97 1664 |  Ga. Southern
1614  Ava Persichetti           =  -0.05      446  |   +1.24  676 |   -1.30 2729 |   +8.71  783 |  Richmond
1615  Skyla Tuthill             =  -0.06      379  |   -0.12 1668 |   +0.06 1564 |   -2.84 1743 |  Fla. Atlantic
1616  Kayla Mount               =  -0.06      249  |   +0.53 1140 |   -0.58 2159 |   +5.45 1022 |  Western Caro.
1617  Jaeda Wilson              =  -0.06      262  |   -0.64 2145 |   +0.58 1061 |   +2.23 1299 |  George Washington
1618  Maggie Cavanaugh          =  -0.06      435  |   -0.57 2080 |   +0.51 1114 |   +3.69 1171 |  New Hampshire
1619  Taliah Cornish            =  -0.06      107  |   +0.11 1448 |   -0.17 1798 |   +0.99 1394 |  Charlotte
1620  Lanaijha Johnson          =  -0.06      205  |   -0.51 2018 |   +0.45 1165 |   -2.99 1760 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Lanelle Wright            =  -0.06      234  |   +0.63 1062 |   -0.70 2273 |   +2.84 1247 |  Grand Canyon
1622  Mary Amoateng             =  -0.07      513  |   -0.09 1638 |   +0.02 1605 |   +3.55 1181 |  George Mason
1623  Kadidia Toure             =  -0.07      146  |   +0.61 1078 |   -0.68 2258 |  +13.12  564 |  Wisconsin
1624  Teagan Mallegni           =  -0.07      330  |   +0.07 1478 |   -0.14 1773 |  +12.31  601 |  Wisconsin
1625  Sadie Sin                 =  -0.07      304  |   +1.17  713 |   -1.24 2694 |   +2.12 1307 |  UC San Diego
1626  Mia Galbraith             =  -0.07      263  |   +0.56 1115 |   -0.64 2214 |   -4.41 1899 |  Northern Colo.
1627  Averi Aaron               =  -0.08      341  |   -0.52 2033 |   +0.44 1172 |   +5.63 1003 |  Purdue
1628  Myah Hazelton             =  -0.08      178  |   -1.32 2626 |   +1.24  572 |  +11.75  624 |  Rice
1629  Salma Khedr               =  -0.08      317  |   -0.97 2380 |   +0.88  816 |   +6.42  951 |  UIC
1630  Nayli Padilla             =  -0.08      292  |   +0.11 1445 |   -0.20 1826 |   +2.31 1293 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Logan Luebbers Palmer     =  -0.08      259  |   +0.29 1315 |   -0.38 1960 |   -4.92 1954 |  Radford
1632  Nicole Steiner            =  -0.09      189  |   -0.09 1637 |   +0.00 1630 |   +4.59 1102 |  UC Santa Barbara
1633  Anna Wypych               =  -0.09      131  |   +0.15 1414 |   -0.24 1858 |  +17.67  403 |  Michigan St.
1634  Kyndal Graham             =  -0.09      231  |   -0.68 2171 |   +0.59 1057 |   -0.38 1520 |  North Texas
1635  Klarissa Goode            =  -0.09      146  |   +0.97  817 |   -1.06 2589 |   -3.91 1850 |  Binghamton
1636  Evelyn Martyn             =  -0.09      124  |   +0.37 1259 |   -0.46 2053 |   +0.32 1452 |  Pepperdine
1637  Jasmine Nivar             =  -0.09      200  |   -0.08 1630 |   -0.01 1633 |   +5.38 1029 |  Florida St.
1638  Zaviyana Madison          =  -0.09      222  |   -0.10 1651 |   +0.01 1621 |   -2.68 1728 |  UIW
1639  Emma Deste                =  -0.09      135  |   -1.07 2468 |   +0.98  748 |  -11.15 2397 |  North Ala.
1640  Jordan Jones              =  -0.09      146  |   -0.70 2193 |   +0.61 1042 |   +5.93  982 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kali Barrett              =  -0.09      127  |   -0.96 2376 |   +0.87  830 |   +3.30 1202 |  Cincinnati
1642  Eva Bradshaw              =  -0.09      137  |   +0.30 1311 |   -0.40 1989 |   -6.23 2054 |  Stetson
1643  Jenna Villa               =  -0.09      409  |   +0.14 1427 |   -0.23 1853 |   +0.18 1466 |  Oregon St.
1644  Karina Gordon             =  -0.10      294  |   -0.18 1727 |   +0.08 1532 |   -2.60 1714 |  FGCU
1645  Megan Hollingsworth       =  -0.10      356  |   -0.31 1854 |   +0.21 1414 |   +0.88 1406 |  Boston College
1646  Camri Hobbs               =  -0.10      220  |   +0.69 1015 |   -0.79 2359 |   +6.29  961 |  Western Caro.
1647  Naya Ojukwu               =  -0.10      159  |   -0.08 1625 |   -0.02 1654 |   +9.97  694 |  California
1648  Jamila Ray                =  -0.11      170  |   -0.04 1587 |   -0.07 1705 |   -3.82 1844 |  Western Ky.
1649  Audrey Annee              =  -0.11      123  |   -0.09 1640 |   -0.02 1650 |   +3.01 1234 |  Army West Point
1650  Wilma Tuomi               =  -0.11      349  |   -0.50 2008 |   +0.39 1221 |   +3.66 1173 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Arianna Jackson           =  -0.11      356  |   -0.19 1732 |   +0.08 1548 |   +6.95  914 |  Iowa St.
1652  Macie Brown               =  -0.12      106  |   -0.35 1883 |   +0.23 1395 |   -5.10 1971 |  Utah St.
1653  Ashlynn Brooke            =  -0.12      277  |   +0.32 1294 |   -0.44 2024 |   -5.73 2017 |  NIU
1654  Jordyn Hollawell          =  -0.12      122  |   -1.18 2546 |   +1.06  691 |   -9.30 2264 |  American
1655  Malia Tharpe              =  -0.12      204  |   +0.40 1230 |   -0.52 2110 |   +4.80 1085 |  FIU
1656  Amy Kurkowski             =  -0.12      300  |   -0.37 1912 |   +0.25 1377 |   -3.11 1769 |  North Ala.
1657  Sophie Sene               =  -0.13      186  |   -0.35 1895 |   +0.23 1400 |   +8.33  809 |  Colorado St.
1658  Vera Söderblom            =  -0.13      227  |   -0.08 1626 |   -0.05 1679 |   +0.61 1428 |  USC Upstate
1659  Olivia Stephens           =  -0.14      142  |   -0.18 1725 |   +0.05 1574 |   -0.86 1570 |  Utah Valley
1660  Sanai Tyler               =  -0.14      139  |   -0.84 2304 |   +0.70  960 |   +5.19 1050 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Tristen Taylor            =  -0.14      391  |   -0.13 1679 |   -0.01 1641 |   +0.54 1435 |  Temple
1662  Lucia Sotelo Miguez       =  -0.14      143  |   -0.82 2295 |   +0.68  974 |   +0.46 1443 |  VCU
1663  Sarah Deng                =  -0.14      233  |   -0.87 2326 |   +0.73  941 |   +1.48 1355 |  LMU (CA)
1664  Stanislava Kabernick      =  -0.14      106  |   -0.08 1624 |   -0.06 1696 |   -0.17 1499 |  Middle Tenn.
1665  Johanna Flores            =  -0.15      183  |   -0.33 1872 |   +0.18 1439 |   -3.43 1801 |  Iona
1666  Caydence Hadley           =  -0.15      355  |   +0.47 1183 |   -0.62 2197 |   +2.36 1290 |  Siena
1667  Lina Falk                 =  -0.15      357  |   -0.35 1896 |   +0.20 1421 |   +2.84 1248 |  Pepperdine
1668  Elyse Mitchell            =  -0.15      206  |   -0.48 1987 |   +0.32 1290 |  -10.40 2336 |  CSU Bakersfield
1669  Tanyuel Welch             =  -0.15      291  |   +1.24  679 |   -1.39 2775 |   +5.34 1033 |  Missouri
1670  Tierney Kelsey            =  -0.15      315  |   +0.86  890 |   -1.01 2555 |   +2.88 1242 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Maya Woodson              =  -0.16      212  |   -0.86 2318 |   +0.70  962 |   -3.43 1802 |  Hampton
1672  Jayla Hearp               =  -0.16      331  |   +0.13 1430 |   -0.30 1898 |   -1.65 1634 |  East Carolina
1673  Olivia Klanac             =  -0.16      354  |   +1.87  398 |   -2.03 3004 |   -3.38 1797 |  Coastal Carolina
1674  Alexis Leyva              =  -0.17      393  |   -1.34 2634 |   +1.17  616 |   -3.48 1809 |  Wichita St.
1675  Carsyn Swaney             =  -0.17      170  |   -0.36 1901 |   +0.19 1430 |   -3.44 1805 |  Middle Tenn.
1676  Rachel Kaus               =  -0.17      317  |   +0.36 1264 |   -0.53 2120 |   -5.55 2001 |  Cornell
1677  Jada Cook                 =  -0.18      204  |   +0.15 1421 |   -0.33 1922 |   -0.35 1515 |  Stony Brook
1678  Jada Hunter               =  -0.18      336  |   -1.26 2602 |   +1.08  676 |   +7.76  852 |  Fresno St.
1679  Tatum Boettjer            =  -0.19      108  |   +0.04 1506 |   -0.23 1852 |   -1.91 1657 |  Western Ky.
1680  Sidney Quinn              =  -0.19      116  |   -0.38 1918 |   +0.19 1437 |   -6.31 2064 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Cortney Howell            =  -0.19      182  |   -0.51 2019 |   +0.32 1292 |   -4.14 1875 |  Manhattan
1682  Jazlyn Powell             =  -0.19      160  |   -0.49 1999 |   +0.30 1317 |   -7.14 2123 |  Lindenwood
1683  Maya Linton               =  -0.19      134  |   -0.24 1767 |   +0.04 1583 |   -4.28 1886 |  UTSA
1684  CJ Wilson                 =  -0.20      315  |   -0.51 2016 |   +0.31 1307 |  -10.21 2323 |  South Alabama
1685  Sofia Wilson              =  -0.20      329  |   -0.06 1610 |   -0.13 1763 |   -6.94 2109 |  Mercyhurst
1686  Catherine Gilwee          =  -0.20      368  |   +1.66  485 |   -1.85 2956 |   +2.82 1251 |  Vermont
1687  Caylee Simpson            =  -0.20      189  |   -0.87 2323 |   +0.67  990 |  -11.61 2433 |  Alabama St.
1688  Ave Odegard               =  -0.20      152  |   +0.15 1418 |   -0.35 1944 |  -11.20 2401 |  Saint Mary's (CA)
1689  Ericka Huggins            =  -0.20      158  |   +0.64 1049 |   -0.85 2413 |   -1.27 1608 |  Northern Colo.
1690  Kennedy Younkin           =  -0.21      231  |   -1.45 2700 |   +1.24  569 |  -18.05 2732 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Mariah Sain               =  -0.21      347  |   -1.09 2487 |   +0.88  815 |   -0.75 1552 |  Charlotte
1692  Bella Pucci               =  -0.21      457  |   -0.54 2048 |   +0.33 1285 |   -2.71 1731 |  Binghamton
1693  Jadeah Marshall           =  -0.21      126  |   -0.24 1771 |   +0.03 1595 |   -6.34 2067 |  Buffalo
1694  Salese Blow               =  -0.21      123  |   +0.31 1299 |   -0.53 2115 |   +6.90  919 |  Texas A&M
1695  Amourie Porter            =  -0.21      350  |   +0.34 1279 |   -0.55 2137 |   +8.05  827 |  South Fla.
1696  Delaney Arredondo         =  -0.21      175  |   -0.64 2138 |   +0.42 1192 |   -4.99 1961 |  Nevada
1697  Hayven Smith              =  -0.21      254  |   +0.70 1001 |   -0.91 2473 |   -2.82 1741 |  Western Ky.
1698  Kassidy Thompson          =  -0.22      265  |   -0.62 2123 |   +0.40 1210 |   +4.16 1137 |  New Hampshire
1699  Tayla Barros              =  -0.22      217  |   -1.16 2536 |   +0.94  779 |   -7.02 2113 |  Troy
1700  Cloe Vecina               =  -0.22      382  |   +0.72  986 |   -0.93 2488 |   +4.17 1135 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Maya Kovacic              =  -0.22      109  |   -0.26 1796 |   +0.04 1585 |   -3.40 1798 |  St. Thomas (MN)
1702  Da'Brya Clark             =  -0.22      259  |   -0.37 1908 |   +0.15 1476 |   -1.01 1580 |  Charlotte
1703  Jada Graves               =  -0.22      203  |   -1.12 2504 |   +0.89  812 |   -4.35 1894 |  Lamar University
1704  Celeste Harper            =  -0.22      253  |   -0.30 1839 |   +0.07 1552 |   -3.16 1776 |  Manhattan
1705  Abby Krzewinski           =  -0.22      186  |   -1.21 2575 |   +0.99  741 |   -2.13 1679 |  North Dakota St.
1706  Ava Raymond               =  -0.22      293  |   -0.13 1684 |   -0.09 1730 |   -0.83 1565 |  UT Arlington
1707  Doyinsola Modesayor Lijir =  -0.22      263  |   +1.48  572 |   -1.70 2906 |   +1.59 1346 |  DePaul
1708  Jazzy Wilkerson           =  -0.23      246  |   -0.95 2370 |   +0.72  946 |   -1.51 1622 |  Idaho St.
1709  Melissa Odom              =  -0.23      172  |   -0.04 1590 |   -0.19 1820 |   +6.49  946 |  Florida St.
1710  Leah Crosby               =  -0.23      386  |   -0.50 2009 |   +0.27 1345 |   -8.18 2204 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Anna Gooden               =  -0.23      338  |   +0.89  864 |   -1.12 2630 |   +3.56 1180 |  Kansas
1712  Sierra Carson             =  -0.23      170  |   -1.01 2417 |   +0.78  899 |   -1.37 1612 |  Dartmouth
1713  Casey Vyverman            =  -0.24      199  |   -1.02 2423 |   +0.78  891 |   -0.61 1539 |  Western Mich.
1714  Claire Sheppard           =  -0.24      232  |   -0.27 1806 |   +0.03 1602 |   -4.43 1901 |  South Dakota St.
1715  Destiny Robinson          =  -0.24      177  |   -0.11 1661 |   -0.13 1766 |   -0.18 1501 |  Toledo
1716  Brooke Winchester         =  -0.24      261  |   -0.35 1894 |   +0.11 1507 |   -5.42 1996 |  North Florida
1717  Marya Hudgins             =  -0.24      126  |   -0.56 2066 |   +0.32 1305 |  +12.57  587 |  West Virginia
1718  Kanija Daniel             =  -0.24      326  |   +0.11 1455 |   -0.35 1942 |  +12.69  580 |  Tulane
1719  Stephany Goncalves        =  -0.25      258  |   -0.46 1979 |   +0.22 1409 |   -3.78 1838 |  Tarleton St.
1720  Chloe Escanillas          =  -0.25      251  |   +0.11 1446 |   -0.36 1952 |   -2.95 1752 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jessie Joaquim            =  -0.25      306  |   -0.68 2170 |   +0.42 1193 |   -6.70 2094 |  Akron
1722  Veronaye Charlton         =  -0.25      275  |   -0.34 1877 |   +0.08 1534 |   -1.18 1601 |  Austin Peay
1723  Aniya' Foy                =  -0.26      115  |   -0.10 1648 |   -0.16 1786 |   +7.12  894 |  Colorado
1724  Kiara Croskey             =  -0.26      297  |   -1.03 2431 |   +0.77  902 |   +1.48 1354 |  Austin Peay
1725  Haven Joseph              =  -0.26      186  |   -0.77 2255 |   +0.51 1113 |  -13.69 2531 |  Oral Roberts
1726  Lydia Cajuste             =  -0.27      210  |   +0.15 1419 |   -0.42 2011 |   -3.45 1806 |  SFA
1727  Jalayah Ingram            =  -0.27      210  |   +1.13  728 |   -1.40 2780 |   +5.55 1009 |  Texas Tech
1728  Emma Najjuma              =  -0.27      176  |   +0.15 1425 |   -0.41 2005 |   -2.54 1708 |  Santa Clara
1729  Leyocha Marigney          =  -0.27      190  |   -1.03 2429 |   +0.76  919 |   -0.30 1509 |  Marshall
1730  Alexis Hess               =  -0.27      163  |   -0.82 2287 |   +0.55 1092 |   +3.54 1182 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Janie Bachmann            =  -0.27      374  |   -0.36 1902 |   +0.09 1529 |   -6.35 2068 |  Holy Cross
1732  Aidan Langley             =  -0.27      273  |   -0.22 1759 |   -0.05 1680 |   -5.14 1974 |  Loyola Maryland
1733  Katie Fox                 =  -0.27      176  |   -0.57 2076 |   +0.30 1319 |   -4.40 1898 |  SFA
1734  Georgi Buzzetti           =  -0.28      136  |   +0.25 1350 |   -0.52 2112 |   -6.73 2095 |  North Florida
1735  Kiaya Davis               =  -0.28      197  |   +0.28 1320 |   -0.56 2147 |  -11.54 2428 |  Campbell
1736  Laila Abdurraqib          =  -0.28      272  |   +0.16 1411 |   -0.43 2023 |   -4.90 1952 |  New Mexico
1737  Claudia Lazaro            =  -0.28      304  |   -0.33 1869 |   +0.06 1569 |   -9.25 2260 |  New Haven
1738  Braxcynn Baker            =  -0.28      424  |   -0.62 2129 |   +0.34 1274 |   +2.46 1279 |  Southern Ill.
1739  Cherie Spencer            =  -0.28      326  |   -0.53 2046 |   +0.25 1369 |   -0.72 1546 |  North Texas
1740  Rita Nazario              =  -0.28      228  |   -0.22 1758 |   -0.06 1695 |   -5.44 1997 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Emilia Dannebauer         =  -0.29      118  |   -0.09 1646 |   -0.19 1819 |   +1.32 1369 |  UAB
1742  Laura Silva               =  -0.29      335  |   -1.09 2479 |   +0.80  873 |   -4.98 1960 |  Winthrop
1743  Britiya Curtis            =  -0.29      296  |   -0.61 2116 |   +0.32 1293 |   -2.76 1734 |  Nicholls
1744  Cha Gardner               =  -0.29      204  |   -0.72 2208 |   +0.43 1190 |   -4.79 1942 |  SFA
1745  Kayanna Cox               =  -0.29      273  |   +0.47 1174 |   -0.76 2328 |   -2.40 1698 |  UIW
1746  Rita Gomes                =  -0.29      116  |   +0.67 1024 |   -0.96 2506 |   -7.55 2159 |  Milwaukee
1747  ZaRihanna Rudolph         =  -0.29      225  |   +0.69 1008 |   -0.99 2526 |   -6.78 2097 |  Jacksonville
1748  Jestiny Dixon             =  -0.29      230  |   -2.02 2979 |   +1.73  339 |  -29.27 3075 |  Southern U.
1749  Audreonia Benson          =  -0.29      235  |   -1.63 2789 |   +1.33  523 |   -2.60 1712 |  Arkansas St.
1750  Alondra Lizama            =  -0.29      147  |   +0.59 1099 |   -0.88 2453 |  -12.50 2480 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Stephie Salumu            =  -0.30      279  |   -1.01 2420 |   +0.72  952 |  -13.17 2513 |  Northwestern St.
1752  Sydney Bass               =  -0.30      281  |   -0.71 2200 |   +0.41 1207 |   -4.89 1950 |  Loyola Maryland
1753  Danielle Cameron          =  -0.30      328  |   +0.06 1494 |   -0.36 1947 |   -3.14 1772 |  Youngstown St.
1754  Gracie Gallegos           =  -0.31      307  |   -0.72 2211 |   +0.41 1204 |   +1.82 1328 |  UC Irvine
1755  Mary Copple               =  -0.31      116  |   -1.53 2749 |   +1.22  586 |   -7.15 2126 |  Canisius
1756  Ugne Sirtautaite          =  -0.31      282  |   -0.24 1772 |   -0.07 1709 |   -2.10 1676 |  Fordham
1757  Alli Carlson              =  -0.31      291  |   -1.64 2803 |   +1.33  524 |   -1.69 1640 |  Western Mich.
1758  Nya Burns                 =  -0.31      299  |   -0.76 2243 |   +0.44 1171 |   +0.12 1474 |  UAB
1759  Alayna Kraus              =  -0.32      204  |   -0.19 1741 |   -0.12 1755 |   +1.78 1332 |  San Diego St.
1760  Malaya Jones              =  -0.32      385  |   -1.05 2451 |   +0.73  938 |   -2.55 1709 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Va'Nyah Otey              =  -0.32      224  |   -0.47 1983 |   +0.15 1474 |  -13.35 2519 |  Central Conn. St.
1762  Anja Ekstrom              =  -0.32      169  |   +1.01  799 |   -1.33 2740 |   -8.03 2193 |  McNeese
1763  Emma Hart                 =  -0.32      210  |   -0.76 2245 |   +0.44 1175 |  -11.73 2442 |  Denver
1764  Kirsten Lewis-Williams    =  -0.32      373  |   -0.40 1928 |   +0.07 1553 |   +1.68 1340 |  Eastern Ky.
1765  Avery Cooper              =  -0.33      131  |   +0.34 1278 |   -0.67 2242 |   -4.10 1869 |  Creighton
1766  Mikayla Johnson           =  -0.33      197  |   +0.32 1291 |   -0.65 2227 |   +4.26 1127 |  UCF
1767  Jade Clack                =  -0.33      296  |   -0.00 1548 |   -0.32 1918 |  +12.64  582 |  Tulsa
1768  Alexandra Cummins         =  -0.33      302  |   +0.28 1321 |   -0.61 2184 |   +0.17 1467 |  UC San Diego
1769  Sophie Nascimento         =  -0.33      321  |   -0.40 1929 |   +0.07 1556 |   -5.55 2003 |  Sacred Heart
1770  Elizabeth Archer          =  -0.33      202  |   +0.51 1153 |   -0.85 2412 |  -10.40 2335 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Destiny Lewis             =  -0.33      112  |   -0.43 1958 |   +0.10 1518 |  -24.76 2979 |  Grambling
1772  Rosa Smith                =  -0.34      280  |   -0.94 2364 |   +0.60 1045 |   +0.89 1404 |  UC San Diego
1773  Alanna Neale              =  -0.34      345  |   +0.55 1131 |   -0.89 2456 |   -0.31 1510 |  Seattle U
1774  Colleena Bryant           =  -0.35      186  |   +1.26  667 |   -1.60 2864 |   -6.66 2090 |  Detroit Mercy
1775  Colleen Phiri             =  -0.35      373  |   -0.98 2392 |   +0.64 1012 |   -5.62 2010 |  Holy Cross
1776  Raven Sims                =  -0.35      257  |   +1.37  624 |   -1.72 2912 |  -10.75 2359 |  UT Martin
1777  Jordin Richardson         =  -0.35      177  |   -0.67 2166 |   +0.32 1291 |   -7.71 2174 |  Radford
1778  LaReesha Cawthorn         =  -0.35      262  |   +0.05 1503 |   -0.40 1994 |   -5.63 2012 |  Tennessee Tech
1779  Camryn Collins            =  -0.35      271  |   +0.29 1318 |   -0.64 2216 |   -0.28 1508 |  Northeastern
1780  Heidur Karlsdottir        =  -0.35      171  |   +0.24 1353 |   -0.59 2162 |  +10.75  664 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Izzy Adams                =  -0.35      320  |   -0.36 1904 |   +0.01 1622 |   +5.31 1037 |  Bryant
1782  Jenna Twedt               =  -0.35      264  |   +0.78  933 |   -1.14 2640 |  -11.08 2391 |  UNI
1783  Rachael Chilicki          =  -0.35      225  |   +0.12 1441 |   -0.47 2069 |  -18.83 2772 |  Mount St. Mary's
1784  Zoe Shanahan              =  -0.36      156  |   -0.11 1663 |   -0.25 1866 |   +1.82 1327 |  Pepperdine
1785  Destini Craig             =  -0.36      329  |   +0.65 1042 |   -1.01 2553 |   -5.07 1968 |  IU Indy
1786  Madison Eddings           =  -0.36      198  |   -0.57 2074 |   +0.20 1420 |  -15.80 2629 |  Jackson St.
1787  Kayla Greyvensteyn        =  -0.36      119  |   +0.69 1011 |   -1.05 2588 |  -10.81 2364 |  American
1788  Carla Viegas              =  -0.37      432  |   +0.35 1269 |   -0.72 2292 |   +2.15 1304 |  Duquesne
1789  Angel Wilkinson           =  -0.37      224  |   -1.68 2826 |   +1.32  530 |  -13.22 2516 |  Grambling
1790  Madison Fitzgibbon        =  -0.37      293  |   +0.40 1235 |   -0.76 2330 |   -5.75 2020 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Amy Jakpa                 =  -0.37      184  |   -0.80 2271 |   +0.43 1179 |   -6.10 2040 |  UNC Greensboro
1792  Lily Graves               =  -0.37      177  |   -1.04 2436 |   +0.67  992 |   -8.14 2199 |  Southern Ind.
1793  Chloe Gannon              =  -0.37      245  |   +0.43 1209 |   -0.81 2376 |   -7.63 2167 |  Southern Ind.
1794  Nalyce Dudley             =  -0.37      330  |   -1.52 2741 |   +1.15  633 |   -5.38 1993 |  Sacred Heart
1795  Otaifo Esenabhalu         =  -0.37      258  |   -1.01 2416 |   +0.64 1014 |   -1.12 1595 |  North Texas
1796  Yana Karamfilova          =  -0.37      193  |   -0.17 1721 |   -0.20 1828 |   -5.40 1994 |  Pacific
1797  Lianna Baxter             =  -0.38      165  |   -0.70 2194 |   +0.32 1295 |   -4.02 1861 |  Oakland
1798  Celena Grant              =  -0.38      248  |   +0.16 1407 |   -0.54 2127 |   -7.42 2151 |  Canisius
1799  Sophie Lentfer            =  -0.38      251  |   -0.84 2301 |   +0.46 1153 |   -3.79 1840 |  UC Davis
1800  Ny'Keria Flowers          =  -0.38      202  |   -0.81 2275 |   +0.43 1185 |   -9.88 2297 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Jada Leonard              =  -0.38      223  |   -0.69 2185 |   +0.31 1309 |   -4.65 1926 |  Youngstown St.
1802  Sa'lah Hemingway          =  -0.38      303  |   +0.07 1481 |   -0.45 2042 |   -3.33 1793 |  Howard
1803  Shirel Nahum              =  -0.38      272  |   +0.17 1400 |   -0.55 2139 |   +2.01 1314 |  UC Irvine
1804  Avery Mier                =  -0.38      122  |   -0.95 2367 |   +0.56 1079 |   -4.43 1903 |  Central Ark.
1805  Justine Mouyokolo         =  -0.38      176  |   -0.24 1768 |   -0.15 1777 |   +5.72  994 |  New Mexico St.
1806  Norah Gessert             =  -0.39      257  |   +0.07 1483 |   -0.46 2048 |   -2.07 1673 |  Creighton
1807  Amelia Hobson             =  -0.39      344  |   +0.76  949 |   -1.15 2645 |   -4.64 1925 |  FGCU
1808  Josie Agnew               =  -0.39      316  |   -0.99 2394 |   +0.60 1048 |   +2.57 1272 |  California Baptist
1809  Katarina Knezevic         =  -0.39      116  |   -0.32 1861 |   -0.07 1698 |   +6.94  916 |  VCU
1810  Sydney White              =  -0.39      261  |   -0.30 1841 |   -0.09 1729 |   -1.39 1614 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Clearia Peterson          =  -0.39      188  |   -0.65 2155 |   +0.26 1354 |   +0.04 1481 |  Austin Peay
1812  Kaleigh Thompson          =  -0.39      195  |   +0.34 1274 |   -0.73 2300 |   +9.53  722 |  Louisiana Tech
1813  Payton Dulin              =  -0.39      276  |   +0.86  883 |   -1.25 2706 |   -7.81 2181 |  Quinnipiac
1814  Kinley Paterson           =  -0.40      207  |   +0.44 1207 |   -0.83 2398 |   +1.43 1361 |  USC Upstate
1815  Naia Tanuvasa             =  -0.40      229  |   -0.63 2134 |   +0.24 1390 |   -0.38 1521 |  Utah Valley
1816  Ava Locklear              =  -0.40      350  |   -1.11 2503 |   +0.72  949 |   +2.26 1297 |  NJIT
1817  Tiani Ellison             =  -0.40      218  |   +0.04 1509 |   -0.44 2031 |   -2.59 1711 |  Central Ark.
1818  Delainey Miller           =  -0.40      304  |   +0.10 1457 |   -0.50 2095 |   -2.37 1696 |  Santa Clara
1819  Ellery Minch              =  -0.40      127  |   +0.05 1498 |   -0.45 2046 |   -5.32 1990 |  Western Ky.
1820  Noelle Anthon             =  -0.40      110  |   -0.55 2062 |   +0.15 1473 |   +7.21  884 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Merceius Mili             =  -0.41      117  |   +0.21 1375 |   -0.61 2183 |  -14.88 2598 |  Wyoming
1822  McKenna Johnson           =  -0.41      125  |   -1.35 2639 |   +0.94  780 |   -4.32 1891 |  North Dakota St.
1823  Elizabeth Abiara          =  -0.41      172  |   +0.43 1216 |   -0.84 2402 |   +3.34 1198 |  Sacramento St.
1824  Neso Anisiobi             =  -0.41      254  |   +0.17 1395 |   -0.58 2158 |  -17.03 2691 |  Little Rock
1825  Tkiyah Nelson             =  -0.41      446  |   +0.33 1285 |   -0.75 2308 |   +3.06 1229 |  Southern Ill.
1826  Sydney Huber              =  -0.41      337  |   +1.56  533 |   -1.97 2989 |   +9.01  759 |  Murray St.
1827  Alex Pirog                =  -0.41      218  |   -0.98 2387 |   +0.56 1075 |   -5.78 2022 |  Northern Colo.
1828  Pahlyss Hokianga          =  -0.41      207  |   +0.43 1212 |   -0.85 2411 |   +3.48 1186 |  Portland
1829  Ongolea Afu               =  -0.42      218  |   +1.02  793 |   -1.43 2797 |   +0.02 1483 |  West Ga.
1830  Zaniah Zellous            =  -0.42      188  |   -0.49 1994 |   +0.07 1557 |   -1.76 1648 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Chelsy Singleton          =  -0.42      216  |   -0.57 2075 |   +0.15 1475 |  -11.22 2402 |  A&M-Corpus Christi
1832  Bolanle Yussuf            =  -0.42      115  |   -0.54 2049 |   +0.12 1495 |  +10.53  670 |  BYU
1833  Aiyanna Perkins           =  -0.42      317  |   -1.04 2445 |   +0.62 1028 |   -0.40 1525 |  Massachusetts
1834  Chloe Vasquez             =  -0.42      440  |   -0.57 2082 |   +0.15 1471 |   +2.59 1270 |  Iona
1835  Grecia Ferrer Leal        =  -0.42      377  |   -2.17 3038 |   +1.74  329 |   +1.70 1338 |  FIU
1836  Aubree Hupp               =  -0.43      318  |   +0.02 1525 |   -0.46 2051 |   -5.53 2000 |  Canisius
1837  Eva DeChent               =  -0.43      358  |   -0.12 1671 |   -0.31 1909 |   +2.44 1284 |  San Diego St.
1838  Kamryn Corporan           =  -0.43      315  |   +0.35 1270 |   -0.78 2356 |   -5.34 1991 |  Jacksonville St.
1839  Jasmine Mckay             =  -0.44      302  |   -0.55 2060 |   +0.11 1501 |  -11.13 2395 |  New Haven
1840  Mahogany Chandler-Roberts =  -0.44      523  |   +1.44  584 |   -1.88 2966 |   +4.58 1103 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Laura Hauge               =  -0.44      233  |   +0.12 1442 |   -0.56 2141 |   -3.31 1790 |  St. Thomas (MN)
1842  Julia Wilson              =  -0.44      133  |   +0.70 1005 |   -1.14 2642 |   +0.90 1402 |  Gonzaga
1843  Dany Diaz                 =  -0.45      267  |   -0.89 2339 |   +0.44 1174 |   +2.38 1289 |  Siena
1844  Hannah Coons              =  -0.45      210  |   +0.59 1093 |   -1.04 2575 |  -10.84 2369 |  Oral Roberts
1845  Paris Lauro               =  -0.45      148  |   +0.69 1007 |   -1.14 2643 |   -2.44 1700 |  Weber St.
1846  Haeli Tart                =  -0.45      158  |   -1.05 2448 |   +0.60 1046 |   +0.51 1438 |  Southern Ill.
1847  Amaya Williams            =  -0.45      187  |   +0.07 1479 |   -0.52 2111 |   -2.78 1736 |  UT Arlington
1848  Nevaeh Scott              =  -0.45      401  |   +0.03 1516 |   -0.48 2077 |   -9.40 2270 |  ULM
1849  Janyah Bohanon            =  -0.45      376  |   +0.38 1254 |   -0.82 2395 |  -14.43 2572 |  Eastern Ill.
1850  Ofek Talker               =  -0.45      129  |   +0.33 1283 |   -0.78 2357 |   +5.63 1000 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Inieye Oruh               =  -0.45      180  |   -1.45 2701 |   +1.00  732 |   +0.30 1453 |  Seton Hall
1852  Joniyah Bland-Fitzpatrick =  -0.45      346  |   +0.16 1409 |   -0.61 2182 |   -1.77 1650 |  Bowling Green
1853  Mia Davis                 =  -0.45      321  |   +0.16 1405 |   -0.62 2195 |   -5.75 2019 |  Old Dominion
1854  Stacy Chovino             =  -0.46      291  |   -0.39 1924 |   -0.07 1710 |   +5.63 1001 |  New Mexico St.
1855  Kiyoko Proctor            =  -0.46      420  |   -0.83 2299 |   +0.37 1249 |   -3.74 1828 |  SIUE
1856  Brenna Burk               =  -0.46      282  |   -0.54 2047 |   +0.07 1551 |  -13.95 2545 |  Little Rock
1857  Madison Hurta             =  -0.46      148  |   +0.73  970 |   -1.20 2667 |   -4.86 1949 |  Houston Christian
1858  Grace Carstensen          =  -0.47      122  |   -1.42 2678 |   +0.95  773 |   -8.02 2190 |  Fla. Atlantic
1859  Kristian Hieskill         =  -0.47      174  |   -0.29 1829 |   -0.18 1802 |   -7.31 2141 |  Tarleton St.
1860  Tiana Thompson            =  -0.47      338  |   -0.25 1778 |   -0.23 1849 |   -5.80 2024 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Maja Rohkohl              =  -0.47      177  |   -0.15 1698 |   -0.33 1921 |   +3.18 1218 |  Duquesne
1862  Taryn Campbell            =  -0.47      288  |   +0.52 1144 |   -0.99 2531 |  -12.88 2503 |  Central Conn. St.
1863  Emerald Parker            =  -0.48      330  |   -0.93 2356 |   +0.45 1162 |   +7.20  887 |  Texas A&M
1864  Kylie Marshall            =  -0.48      210  |   -1.14 2523 |   +0.66  996 |   +5.36 1031 |  Southern Miss.
1865  Tatiana Collazo           =  -0.48      211  |   -1.17 2540 |   +0.69  970 |   -2.98 1757 |  UTEP
1866  Taliah Lee                =  -0.48      226  |   -0.04 1586 |   -0.44 2033 |  -10.61 2350 |  Lipscomb
1867  Olivia Tredrea            =  -0.48      179  |   -0.29 1834 |   -0.19 1812 |   -2.30 1690 |  North Ala.
1868  Peyton Hill               =  -0.48      381  |   +0.79  930 |   -1.27 2713 |  -10.85 2370 |  Eastern Mich.
1869  Gianna Angiolet           =  -0.48      284  |   -0.12 1669 |   -0.37 1955 |  -12.42 2475 |  UTRGV
1870  Ruth Banjoko              =  -0.48      234  |   +0.19 1386 |   -0.67 2249 |  -13.06 2508 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Mason Quinn               =  -0.48      301  |   +0.57 1108 |   -1.06 2592 |   +1.20 1382 |  Boise St.
1872  Abby Jegede               =  -0.48      281  |   -0.88 2336 |   +0.40 1216 |   -7.55 2160 |  Col. of Charleston
1873  Apostolia Zormpala        =  -0.48      128  |   +0.17 1396 |   -0.66 2230 |   -6.37 2070 |  UTEP
1874  Jasmine Davis             =  -0.49      301  |   -0.36 1906 |   -0.12 1753 |  -13.92 2544 |  Ark.-Pine Bluff
1875  Maria Sánchez Pitarch     =  -0.50      336  |   +0.04 1514 |   -0.53 2124 |   -6.38 2071 |  Canisius
1876  Olivia DiFranco           =  -0.50      113  |   -2.14 3023 |   +1.65  364 |   -2.97 1755 |  St. Bonaventure
1877  Makayla Johnson           =  -0.50      272  |   -1.58 2768 |   +1.08  678 |   +0.63 1427 |  George Mason
1878  Karis Finley              =  -0.50      226  |   -0.93 2358 |   +0.43 1189 |   -2.67 1726 |  Drake
1879  Audrey Shindelar          =  -0.50      288  |   +0.54 1136 |   -1.04 2578 |   -4.45 1905 |  South Dakota St.
1880  Anna Stromberg            =  -0.51      195  |   -0.28 1817 |   -0.23 1850 |   -9.82 2289 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Aina Grane Torres         =  -0.51      217  |   -0.96 2374 |   +0.45 1161 |   -5.16 1976 |  Boston U.
1882  Morgan Borgstadt          =  -0.51      266  |   -2.20 3049 |   +1.69  351 |   -4.35 1895 |  UIW
1883  Karris Allen              =  -0.52      347  |   +0.49 1167 |   -1.00 2544 |  -14.08 2553 |  Southeast Mo. St.
1884  D'Myjah Bolds             =  -0.52      447  |   +1.42  594 |   -1.94 2981 |   -0.36 1516 |  Saint Louis
1885  Mya Wardle                =  -0.52      509  |   -1.75 2868 |   +1.23  575 |   -3.36 1795 |  Bradley
1886  Anaya Harris              =  -0.52      184  |   -0.06 1602 |   -0.47 2061 |   -2.70 1730 |  Marshall
1887  Unique Horton             =  -0.52      324  |   -0.33 1864 |   -0.19 1822 |   -3.90 1849 |  Ga. Southern
1888  Brooke Murrell            =  -0.52      298  |   -0.48 1989 |   -0.04 1671 |   -9.97 2307 |  Denver
1889  Hope Counts               =  -0.52      256  |   -0.05 1596 |   -0.48 2075 |  -10.95 2379 |  Lipscomb
1890  Kate Schat                =  -0.53      228  |   +0.32 1295 |   -0.85 2414 |   -2.99 1759 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Emily Bratton             =  -0.53      295  |   +0.22 1367 |   -0.75 2309 |   +1.28 1370 |  Marshall
1892  Maeva Fotsa               =  -0.53      126  |   -0.31 1853 |   -0.22 1843 |   -7.63 2168 |  Robert Morris
1893  Brynn Smith               =  -0.53      153  |   +0.13 1435 |   -0.66 2237 |   +5.48 1017 |  Portland
1894  Summah Hanson             =  -0.53      195  |   -1.07 2464 |   +0.53 1100 |   +1.54 1349 |  UC Irvine
1895  Shaneka Campbell          =  -0.54      127  |   +0.45 1191 |   -0.99 2529 |   +1.89 1320 |  Richmond
1896  Enjulina Gonzalez         =  -0.54      379  |   +0.93  845 |   -1.47 2816 |  -14.21 2562 |  Penn St.
1897  Kyndall Hunter            =  -0.54      481  |   +0.59 1097 |   -1.13 2637 |   +5.32 1034 |  Purdue
1898  Miyah Brown               =  -0.54      390  |   -0.21 1748 |   -0.34 1930 |   +7.95  835 |  UIC
1899  Kendall Barnes            =  -0.55      130  |   -0.36 1898 |   -0.19 1816 |   -6.50 2076 |  Milwaukee
1900  Jalei Pillow              =  -0.55      322  |   +1.34  638 |   -1.88 2967 |   -5.72 2015 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jesstynie Scott           =  -0.55      339  |   -0.83 2298 |   +0.28 1335 |   -4.32 1890 |  Longwood
1902  Ashlynn Chlarson          =  -0.55      179  |   -0.38 1919 |   -0.17 1799 |   +2.27 1296 |  Grand Canyon
1903  Mackenzie Wright-Rawls    =  -0.55      282  |   -0.99 2393 |   +0.43 1178 |   +1.76 1333 |  NJIT
1904  Taylor Derkack            =  -0.55      172  |   -0.11 1662 |   -0.44 2032 |   -1.70 1641 |  Massachusetts
1905  N'Kiyah Burge             =  -0.55      163  |   +0.04 1515 |   -0.59 2166 |   -4.69 1932 |  UIW
1906  Ava Renninger             =  -0.56      155  |   +0.88  875 |   -1.44 2804 |   +0.68 1423 |  Towson
1907  Ashley Garner             =  -0.56      277  |   -0.49 2001 |   -0.07 1700 |   -0.11 1490 |  UAB
1908  Ella Wickstrom            =  -0.56      255  |   -0.36 1900 |   -0.20 1830 |   -6.80 2098 |  Buffalo
1909  Quinn Vice                =  -0.56      317  |   -0.09 1633 |   -0.48 2073 |   -5.23 1983 |  Drake
1910  Brianna Byars             =  -0.56      579  |   +0.36 1267 |   -0.92 2479 |   +1.23 1377 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Grace Sundback            =  -0.56      197  |   -0.52 2025 |   -0.05 1675 |   -0.81 1563 |  Siena
1912  Malvina Haziri            =  -0.56      237  |   -0.29 1835 |   -0.27 1880 |   -5.99 2031 |  Washington St.
1913  Maya Chocano              =  -0.57      163  |   -0.67 2168 |   +0.11 1509 |   -2.24 1685 |  Arkansas St.
1914  Quinn Boettinger          =  -0.57      226  |   -0.30 1842 |   -0.27 1883 |   -8.50 2220 |  Navy
1915  Abbey Vallance            =  -0.57      193  |   -2.33 3073 |   +1.76  322 |   -4.47 1909 |  St. Thomas (MN)
1916  Norah Moo                 =  -0.57      319  |   -0.05 1601 |   -0.52 2109 |   -2.85 1745 |  UNLV
1917  Indya Davis               =  -0.57      276  |   -1.19 2556 |   +0.61 1036 |  -19.57 2805 |  Central Mich.
1918  Lorena Awou               =  -0.57      128  |   +0.09 1466 |   -0.66 2239 |  +19.02  349 |  Baylor
1919  Ineivi Plata              =  -0.58      209  |   -0.10 1656 |   -0.47 2067 |  -17.69 2715 |  Saint Peter's
1920  SaBreya Monsanto          =  -0.58      160  |   -1.40 2665 |   +0.82  865 |   -1.35 1610 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Kayla Cleaveland          =  -0.58      443  |   -1.01 2414 |   +0.43 1186 |   -2.92 1750 |  Ga. Southern
1922  Aiyanna Culver            =  -0.58      120  |   +0.32 1298 |   -0.90 2464 |   -7.33 2143 |  ULM
1923  Tiarna Chambers-Desmond   =  -0.58      174  |   -0.86 2316 |   +0.27 1342 |   -3.75 1829 |  UNC Greensboro
1924  Maiesha Washington        =  -0.58      216  |   -1.79 2889 |   +1.20  597 |   +0.19 1465 |  Missouri St.
1925  Camille Wiley             =  -0.58      118  |   -0.98 2390 |   +0.40 1211 |  -24.15 2955 |  LIU
1926  Maya Thompson             =  -0.58      177  |   +1.34  636 |   -1.93 2976 |   -6.32 2065 |  New Mexico
1927  Madyson Elliott           =  -0.58      223  |   +0.01 1537 |   -0.59 2165 |  -12.34 2467 |  Kennesaw St.
1928  Breaunna Ward             =  -0.59      156  |   -1.30 2616 |   +0.72  955 |   -1.19 1604 |  FIU
1929  Laura Molnárová           =  -0.59      121  |   +0.20 1382 |   -0.78 2358 |  -18.64 2759 |  LIU
1930  Keelie O'Hollaren         =  -0.59      421  |   -0.38 1920 |   -0.22 1841 |   +0.17 1469 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Ellie Richardson          =  -0.60      259  |   +0.27 1331 |   -0.87 2433 |   +5.07 1056 |  Western Caro.
1932  Nina Horvath              =  -0.60      156  |   -1.00 2403 |   +0.40 1212 |   -4.63 1923 |  East Texas A&M
1933  Mya Hamilton              =  -0.60      204  |   -0.43 1953 |   -0.17 1793 |   -6.20 2050 |  Winthrop
1934  Cyriah Griffin            =  -0.60      254  |   -0.97 2384 |   +0.37 1247 |   +3.00 1235 |  VCU
1935  Crystal Hardy             =  -0.60      121  |   -1.32 2629 |   +0.72  947 |   -8.96 2242 |  N.C. A&T
1936  Lauren Miller             =  -0.61      106  |   +0.64 1057 |   -1.25 2698 |   -4.90 1951 |  SIUE
1937  Liv Collins               =  -0.61      124  |   -0.43 1951 |   -0.18 1809 |  -17.03 2692 |  Portland St.
1938  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.31 1855 |   -0.30 1900 |   +7.83  845 |  Idaho
1939  Kyra Perkins              =  -0.61      291  |   +0.63 1067 |   -1.24 2696 |   -2.65 1719 |  Ga. Southern
1940  Mallory McQuietor         =  -0.61      286  |   +0.39 1241 |   -1.00 2541 |   -9.84 2292 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Jaida Mcdonald            =  -0.61      178  |   -1.17 2544 |   +0.56 1081 |  -10.51 2342 |  Old Dominion
1942  Kat Righeimer             =  -0.61      176  |   +2.31  284 |   -2.92 3155 |   -1.08 1588 |  Northwestern
1943  Shaena Brew               =  -0.62      323  |   +0.54 1134 |   -1.16 2650 |   -9.86 2296 |  Akron
1944  Alaina Dadzie             =  -0.62      122  |   +0.61 1081 |   -1.22 2679 |   -2.61 1715 |  Bucknell
1945  Katka Sediva              =  -0.62      147  |   -0.66 2161 |   +0.05 1576 |   +2.08 1309 |  Purdue
1946  Grace Foster              =  -0.62      261  |   +0.08 1471 |   -0.70 2275 |   +1.85 1326 |  Boise St.
1947  Claudia Clement Marsan    =  -0.62      132  |   +0.27 1328 |   -0.89 2458 |   -4.94 1957 |  Marist
1948  Nia Chima                 =  -0.63      286  |   -0.69 2181 |   +0.06 1565 |   -0.72 1547 |  UMass Lowell
1949  Allyson Ferguson          =  -0.63      196  |   -0.99 2395 |   +0.36 1261 |   -4.46 1908 |  Arkansas St.
1950  Erin Sellers              =  -0.63      158  |   -0.41 1933 |   -0.22 1844 |   -4.67 1931 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Jade Rucker               =  -0.63      237  |   -1.75 2864 |   +1.12  654 |   +0.25 1461 |  Austin Peay
1952  A'Maya Holton             =  -0.63      252  |   -0.22 1757 |   -0.41 2004 |   -6.55 2081 |  UIW
1953  Diamond Hunter            =  -0.63      114  |   -1.27 2605 |   +0.63 1017 |  -31.54 3098 |  Southern U.
1954  Aoibhe Gormley            =  -0.64      146  |   -0.12 1674 |   -0.52 2104 |   -4.19 1881 |  Boston U.
1955  Kennedy Hall              =  -0.64      146  |   -0.01 1554 |   -0.63 2206 |   -3.93 1853 |  Hampton
1956  Fernanda Ovalle           =  -0.64      347  |   -0.26 1792 |   -0.39 1975 |  -10.60 2348 |  Eastern Mich.
1957  Kenleigh Woods            =  -0.64      310  |   -0.66 2159 |   +0.01 1613 |   -0.76 1554 |  Eastern Ky.
1958  Brooklyn Vaughn           =  -0.65      391  |   +0.12 1444 |   -0.76 2331 |   -8.62 2224 |  Loyola Chicago
1959  Peyton Jones              =  -0.65      287  |   -0.40 1930 |   -0.25 1868 |   +6.44  950 |  Utah
1960  Yaiza Paredes Diaz        =  -0.65      160  |   -1.07 2466 |   +0.41 1197 |   +2.94 1237 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Jordan Thomas             =  -0.65      182  |   -0.04 1593 |   -0.61 2185 |  +10.98  649 |  Georgia
1962  Preslee Hartsock          =  -0.66      292  |   -0.15 1697 |   -0.51 2101 |  -11.04 2385 |  Oral Roberts
1963  Aniya Hubbard             =  -0.66      399  |   +0.25 1347 |   -0.91 2470 |   -6.31 2062 |  Troy
1964  Madison Ohm               =  -0.66      379  |   +0.00 1543 |   -0.66 2238 |   -4.95 1958 |  Marist
1965  Helena Keane              =  -0.66      155  |   -0.84 2303 |   +0.18 1451 |   +2.66 1265 |  Yale
1966  Hannah Moss               =  -0.66      231  |   -0.01 1557 |   -0.65 2229 |   +5.05 1063 |  Western Caro.
1967  Mallory Heise             =  -0.67      113  |   -1.85 2921 |   +1.19  606 |   -3.93 1852 |  St. Bonaventure
1968  Gwendlyn McGrew           =  -0.67      309  |   +0.56 1118 |   -1.23 2687 |   -3.44 1803 |  UIW
1969  Amelia Raidaveta          =  -0.67      107  |   -0.28 1822 |   -0.39 1979 |   -6.52 2078 |  Nevada
1970  Kayte-Madison Bjornstad   =  -0.67      293  |   +0.10 1459 |   -0.77 2337 |   -8.73 2230 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Kam'Ren Rhodes            =  -0.68      144  |   +0.24 1351 |   -0.92 2482 |  -10.99 2383 |  Akron
1972  Grace O'Gara              =  -0.68      422  |   +0.55 1128 |   -1.23 2685 |   -0.12 1492 |  West Ga.
1973  Destinee Salgado          =  -0.68      155  |   -0.09 1639 |   -0.59 2163 |   -2.64 1718 |  Charlotte
1974  Ella Corry                =  -0.68      342  |   +0.35 1272 |   -1.03 2565 |   -7.25 2136 |  Buffalo
1975  Jelena Savic              =  -0.68      214  |   -0.93 2359 |   +0.25 1366 |   +3.08 1227 |  Sacramento St.
1976  Madison Williams          =  -0.68      193  |   +0.43 1210 |   -1.11 2626 |   -4.69 1933 |  UIW
1977  Silvia Gonzalez           =  -0.68      333  |   -0.07 1618 |   -0.61 2191 |   -0.90 1574 |  Cleveland St.
1978  Yves Cox                  =  -0.69      152  |   -0.27 1811 |   -0.41 2008 |   -9.06 2248 |  N.C. A&T
1979  Cate MacDonald            =  -0.69      368  |   +0.28 1325 |   -0.96 2510 |   -5.63 2011 |  Dartmouth
1980  Liv Yergensen             =  -0.69      221  |   -1.51 2731 |   +0.82  864 |   -4.06 1863 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Denver Carlton            =  -0.69      211  |   -0.60 2106 |   -0.10 1735 |   +0.66 1425 |  William & Mary
1982  Lili Harrison             =  -0.69      147  |   -1.12 2507 |   +0.43 1191 |   -5.45 1998 |  Wichita St.
1983  Xai Whitfield             =  -0.70      325  |   -0.21 1750 |   -0.49 2083 |   -2.95 1753 |  Middle Tenn.
1984  Maeve McErlane            =  -0.70      111  |   -0.94 2363 |   +0.24 1383 |   +5.81  990 |  Colorado
1985  Amaya Harris              =  -0.70      354  |   -0.52 2034 |   -0.17 1797 |  -15.60 2625 |  N.C. Central
1986  Anja Djukic               =  -0.70      265  |   -0.68 2175 |   -0.02 1644 |   -5.58 2004 |  Coastal Carolina
1987  Marley Long               =  -0.70      183  |   -0.35 1891 |   -0.35 1938 |   -1.12 1594 |  William & Mary
1988  MELONEY.THAMES            =  -0.70      324  |   -0.27 1810 |   -0.43 2021 |   +3.63 1177 |  Southern Miss.
1989  Evelyn Shane              =  -0.71      345  |   +1.39  611 |   -2.09 3022 |   -2.09 1674 |  Saint Louis
1990  Carolina Williams         =  -0.71      293  |   -1.19 2559 |   +0.48 1134 |   +3.86 1153 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Cristina Jones            =  -0.71      390  |   +0.54 1137 |   -1.25 2700 |   -0.52 1529 |  Seattle U
1992  Leyla Minor               =  -0.72      294  |   -0.73 2223 |   +0.02 1610 |   -3.63 1819 |  UNC Greensboro
1993  Jocelyn Tate              =  -0.72      222  |   -1.03 2428 |   +0.31 1311 |  -29.74 3081 |  Southern U.
1994  Hailey Chiles             =  -0.72      112  |   -0.91 2345 |   +0.19 1432 |   -6.90 2103 |  Ga. Southern
1995  Anika Hyland              =  -0.72      158  |   -1.11 2498 |   +0.39 1222 |   -8.01 2189 |  SFA
1996  Mirembe Twehamye Montanan =  -0.73      303  |   +0.74  958 |   -1.47 2821 |  -14.36 2568 |  Utah St.
1997  Arynn Finley              =  -0.73      240  |   -1.23 2585 |   +0.50 1119 |   -1.78 1651 |  Arizona
1998  Emilie Brzoňová           =  -0.73      154  |   -0.47 1982 |   -0.26 1874 |   +1.11 1389 |  Virginia
1999  Milagros Morell           =  -0.74      243  |   +0.07 1485 |   -0.81 2377 |  -10.89 2374 |  Oakland
2000  Paige Engels              =  -0.74      196  |   -0.44 1967 |   -0.29 1894 |   -8.76 2233 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Micaela Carter            =  -0.74      422  |   +0.47 1178 |   -1.21 2674 |   -8.50 2219 |  Kansas City
2002  Miya Giles-Jones          =  -0.74      215  |   -0.72 2213 |   -0.02 1657 |  -13.71 2532 |  Florida A&M
2003  Callie Levin              =  -0.75      349  |   +0.89  862 |   -1.64 2876 |  -10.80 2362 |  UNI
2004  Giselle Grant             =  -0.75      180  |   -1.62 2788 |   +0.88  821 |   -1.30 1609 |  Iona
2005  Tasha Chudy               =  -0.75      206  |   +0.88  870 |   -1.64 2874 |  -13.82 2540 |  Lafayette
2006  Sania Richardson          =  -0.75      348  |   -0.63 2133 |   -0.12 1757 |   +3.64 1176 |  Auburn
2007  Kyraha Parnell            =  -0.75      155  |   -0.42 1946 |   -0.33 1925 |   +2.90 1240 |  Furman
2008  Mahaila Harrison          =  -0.75      392  |   +0.02 1530 |   -0.77 2338 |   -7.26 2138 |  Nevada
2009  Keandra Koorits           =  -0.75      201  |   +0.05 1500 |   -0.81 2378 |   +0.58 1432 |  Pepperdine
2010  Layla Gold                =  -0.76      258  |   -0.80 2268 |   +0.03 1592 |  -12.77 2500 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Laila Tull                =  -0.77      199  |   -0.68 2172 |   -0.09 1725 |  -19.54 2803 |  Gardner-Webb
2012  Izzy McPherson            =  -0.77      394  |   -1.52 2745 |   +0.76  923 |   +5.30 1038 |  Chattanooga
2013  Braylee Winfrey           =  -0.77      301  |   +0.05 1505 |   -0.81 2382 |   -6.13 2041 |  SFA
2014  Kenaya Klintman           =  -0.77      353  |   -0.49 1993 |   -0.28 1889 |  -12.81 2502 |  Georgia St.
2015  Karma Wynn                =  -0.77      237  |   -0.42 1947 |   -0.35 1940 |  -12.40 2473 |  Northwestern St.
2016  Gabriella Morales         =  -0.77      120  |   -0.35 1887 |   -0.42 2012 |  -10.35 2333 |  Jacksonville St.
2017  Alex Newson               =  -0.77      314  |   -0.03 1578 |   -0.74 2303 |   +9.10  751 |  Rhode Island
2018  Antil Snoddy              =  -0.77      198  |   +0.06 1492 |   -0.84 2401 |   +1.56 1347 |  Missouri St.
2019  Shakirah Edwards          =  -0.78      327  |   -0.88 2335 |   +0.10 1520 |   -7.22 2133 |  Troy
2020  Maxine Sutisna            =  -0.78      126  |   -0.09 1635 |   -0.69 2263 |   -4.72 1936 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Mia Gaines                =  -0.78      145  |   -1.21 2579 |   +0.43 1183 |   -1.12 1593 |  Southern Ill.
2022  Maddie Fitzpatrick        =  -0.78      414  |   -0.68 2176 |   -0.10 1740 |   -8.93 2240 |  Maine
2023  MADDIE.LEACH              =  -0.79      209  |   -0.22 1762 |   -0.56 2149 |   +6.23  967 |  James Madison
2024  Amiyah Reynolds           =  -0.79      226  |   -0.91 2349 |   +0.13 1488 |   -4.85 1948 |  UT Arlington
2025  Linda Amaning             =  -0.79      197  |   -1.05 2446 |   +0.26 1359 |   -4.08 1865 |  Central Ark.
2026  Rory Conboy               =  -0.79      152  |   -0.54 2055 |   -0.24 1860 |   -7.46 2153 |  SIUE
2027  Kendall Lacoste           =  -0.79      176  |   -1.16 2534 |   +0.37 1250 |   -9.44 2273 |  West Florida
2028  Chanel Ndi                =  -0.79      150  |   -0.45 1971 |   -0.34 1934 |  -11.52 2427 |  Col. of Charleston
2029  MD Ntambue                =  -0.79      432  |   -1.09 2480 |   +0.30 1320 |   -9.46 2274 |  Loyola Chicago
2030  Idaysia Mercer            =  -0.79      266  |   -0.14 1690 |   -0.66 2235 |   -3.50 1810 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Chloe Chard Peloquin      =  -0.79      142  |   -0.75 2232 |   -0.05 1677 |  -19.83 2821 |  UT Martin
2032  Denika Lightbourne        =  -0.80      342  |   -0.02 1568 |   -0.78 2349 |   -5.29 1988 |  FGCU
2033  Dylan Philip              =  -0.80      149  |   -0.87 2322 |   +0.07 1560 |   -7.54 2158 |  Montana St.
2034  Niylia Wilkins            =  -0.80      216  |   -0.15 1703 |   -0.65 2226 |  -18.74 2768 |  Norfolk St.
2035  Parris Parham             =  -0.80      365  |   -0.82 2289 |   +0.01 1614 |   -0.15 1494 |  West Ga.
2036  Jordyn Dyer               =  -0.80      298  |   -0.41 1938 |   -0.39 1984 |   -4.47 1910 |  Pacific
2037  Anna McCarn               =  -0.81      204  |   -1.72 2847 |   +0.92  797 |  -10.41 2337 |  Lindenwood
2038  Camille Nesmith           =  -0.81      162  |   -1.10 2490 |   +0.29 1325 |   +4.73 1092 |  SMU
2039  Eanae Dagons              =  -0.81      385  |   -0.88 2338 |   +0.08 1546 |   -6.16 2045 |  Indiana St.
2040  Denver Anderson           =  -0.81      271  |   -0.62 2128 |   -0.18 1810 |   -5.01 1963 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Elizaveta Filchagina      =  -0.81      120  |   -0.34 1876 |   -0.48 2071 |   -9.32 2265 |  Washington St.
2042  Emma Pique                =  -0.81      181  |   -2.04 2986 |   +1.23  577 |   +8.82  773 |  Texas St.
2043  Amiyah Donaldson          =  -0.82      161  |   -1.80 2898 |   +0.99  740 |   -3.98 1859 |  Hampton
2044  Jenna Hopp                =  -0.82      197  |   -0.29 1824 |   -0.53 2121 |   -0.67 1545 |  South Dakota
2045  Aina Perez Mesquida       =  -0.82      267  |   -0.78 2259 |   -0.04 1668 |   +1.61 1344 |  Rider
2046  Kennedi Alexander         =  -0.82      293  |   +0.08 1476 |   -0.90 2462 |   -5.02 1964 |  Lamar University
2047  Hilary Fuller             =  -0.82      138  |   -0.58 2089 |   -0.24 1857 |   +1.72 1336 |  Oregon
2048  Autumn McCall             =  -0.82      224  |   -0.85 2311 |   +0.03 1600 |   -5.16 1977 |  St. Thomas (MN)
2049  Alex Brown                =  -0.83      160  |   -1.07 2465 |   +0.24 1386 |   -2.11 1677 |  Stony Brook
2050  Kourtney Grossman         =  -0.83      284  |   -0.81 2284 |   -0.02 1649 |   +4.62 1099 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Addison Godby             =  -0.83      279  |   -1.67 2815 |   +0.84  850 |  -14.15 2559 |  Stetson
2052  Lauren Wright             =  -0.83      210  |   -0.90 2343 |   +0.07 1559 |   -9.85 2295 |  American
2053  Skylar Durley             =  -0.83      279  |   -0.25 1787 |   -0.58 2157 |  -14.05 2551 |  Penn St.
2054  Zanai Barnett-Gay         =  -0.83      361  |   -0.03 1579 |   -0.80 2373 |   -5.19 1979 |  Navy
2055  Inés Sotelo Míguez        =  -0.84      466  |   -0.53 2041 |   -0.30 1904 |   -7.23 2134 |  Stanford
2056  Mearah Whitehead          =  -0.84      343  |   +0.31 1307 |   -1.15 2647 |   -9.09 2250 |  Wofford
2057  Sydney-James Desroches    =  -0.84      304  |   -1.09 2484 |   +0.25 1375 |   +1.87 1321 |  ETSU
2058  Trinity Massenberg        =  -0.84      233  |   -0.57 2078 |   -0.27 1882 |   -0.04 1489 |  George Mason
2059  Sa'Mahn Johnson           =  -0.84      295  |   -0.07 1617 |   -0.77 2346 |   -8.74 2231 |  NIU
2060  Teaira Kelley             =  -0.85      395  |   -0.25 1781 |   -0.60 2170 |  -11.98 2451 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Ariana Meriedy            =  -0.85      216  |   -0.28 1814 |   -0.57 2152 |   -4.09 1867 |  Temple
2062  Gracyn Gilliard           =  -0.85      190  |   -0.78 2260 |   -0.07 1708 |  -13.19 2514 |  Stanford
2063  Toni Smith                =  -0.85      124  |   +0.01 1538 |   -0.86 2430 |  -12.05 2455 |  American
2064  Esther Kursite            =  -0.86      228  |   -0.92 2351 |   +0.06 1570 |  -14.53 2576 |  South Alabama
2065  Valencia Fontenelle-Posso =  -0.86      252  |   -0.63 2131 |   -0.23 1851 |  -13.55 2525 |  McNeese
2066  T'yana Todd               =  -0.86      330  |   +0.74  960 |   -1.60 2865 |   +1.97 1317 |  Grand Canyon
2067  Drew Alexander            =  -0.87      113  |   -0.19 1737 |   -0.68 2253 |  -12.74 2496 |  N.C. A&T
2068  Mariyah Brown             =  -0.87      120  |   -0.05 1598 |   -0.82 2393 |  -17.03 2690 |  Jacksonville
2069  Eunicia Salgado           =  -0.87      358  |   -0.16 1707 |   -0.71 2289 |   +1.15 1388 |  Boston College
2070  Gabby Scott               =  -0.87      125  |   +0.41 1224 |   -1.28 2721 |   -4.45 1904 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Ava Marr                  =  -0.88      348  |   -0.53 2038 |   -0.35 1939 |   +7.78  849 |  Fresno St.
2072  Mia Gestosani             =  -0.88      361  |   -1.41 2677 |   +0.53 1104 |   +1.79 1330 |  NJIT
2073  Grace Koepke              =  -0.88      198  |   -1.09 2485 |   +0.21 1415 |  -13.62 2527 |  American
2074  Rebecca Moors             =  -0.88      303  |   -0.27 1804 |   -0.62 2193 |   -7.16 2127 |  Hawaii
2075  Daria Shishkina           =  -0.89      379  |   -0.75 2233 |   -0.14 1770 |   -4.17 1880 |  UAlbany
2076  Alanna Tatum              =  -0.89      164  |   -0.96 2378 |   +0.08 1545 |   -2.04 1671 |  ETSU
2077  Monajah Ford              =  -0.89      434  |   -1.75 2865 |   +0.86  834 |   -6.90 2105 |  South Carolina St.
2078  Sydnie Rodriguez          =  -0.90      334  |   -0.07 1621 |   -0.82 2388 |   -8.67 2227 |  San Jose St.
2079  Trinity Vance             =  -0.90      271  |   +0.44 1206 |   -1.34 2748 |   -6.19 2047 |  Old Dominion
2080  Maria Serrano             =  -0.90      244  |   -1.01 2410 |   +0.10 1515 |  -22.27 2896 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Johlana Tatum             =  -0.90      167  |   -1.32 2625 |   +0.42 1196 |  -20.15 2831 |  Grambling
2082  Grace O'Sullivan          =  -0.91      318  |   +0.41 1226 |   -1.32 2737 |   +1.63 1341 |  Princeton
2083  Mame Kane                 =  -0.91      162  |   -1.11 2501 |   +0.21 1418 |  -28.23 3062 |  Texas Southern
2084  Mackenzie Blackford       =  -0.91      316  |   -0.53 2040 |   -0.38 1963 |   -3.78 1837 |  Robert Morris
2085  Rania Curry               =  -0.91      161  |   -0.55 2061 |   -0.36 1949 |   -9.77 2288 |  N.C. A&T
2086  Amaya Lacy                =  -0.91      110  |   -1.00 2405 |   +0.09 1530 |   -7.17 2128 |  Wichita St.
2087  Anaya Karriem             =  -0.92      184  |   -0.79 2264 |   -0.12 1758 |   -9.55 2278 |  N.C. A&T
2088  Samari Bankhead           =  -0.92      308  |   +1.59  516 |   -2.51 3111 |   -2.13 1678 |  Seton Hall
2089  Lilah Turnbull            =  -0.92      226  |   -1.92 2944 |   +1.00  729 |  -21.40 2869 |  Central Mich.
2090  Rylee Bess                =  -0.92      381  |   -1.30 2618 |   +0.38 1231 |   +2.82 1250 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Jarahle Daniels           =  -0.92      319  |   -1.68 2822 |   +0.76  920 |   -4.23 1883 |  Bethune-Cookman
2092  Nuria Ausaverri           =  -0.92      114  |   -0.33 1865 |   -0.59 2167 |   -0.27 1506 |  Boston College
2093  Mya Moore                 =  -0.92      165  |   -0.94 2362 |   +0.01 1618 |   -3.62 1818 |  Xavier
2094  Emma Bryant               =  -0.93      118  |   -2.05 2991 |   +1.12  651 |   -4.58 1919 |  Idaho St.
2095  Cristina Sánchez Cerqueir =  -0.93      290  |   -1.80 2897 |   +0.87  828 |  -10.53 2345 |  San Jose St.
2096  Alexis Riggs              =  -0.93      142  |   -0.53 2042 |   -0.40 1992 |   -4.66 1928 |  VCU
2097  Magda Freire              =  -0.93      227  |   -0.06 1605 |   -0.87 2443 |  -10.51 2341 |  Dartmouth
2098  Fantasia James            =  -0.94      217  |   -1.20 2568 |   +0.26 1355 |   -3.01 1762 |  FIU
2099  Gianna Nichols            =  -0.94      360  |   +0.07 1487 |   -1.01 2554 |  -14.68 2590 |  Le Moyne
2100  Ava Markowski             =  -0.94      283  |   -0.07 1616 |   -0.88 2448 |  -11.80 2445 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Cherish Haywood           =  -0.95      297  |   -0.71 2203 |   -0.24 1859 |   -5.55 2002 |  Radford
2102  Peyton Bradley            =  -0.95      303  |   +0.51 1155 |   -1.47 2815 |   -0.78 1555 |  UAB
2103  Elizabeth Lavoie          =  -0.96      206  |   -0.58 2084 |   -0.38 1965 |   -0.81 1561 |  New Hampshire
2104  Somah Kamara              =  -0.96      385  |   -0.49 1996 |   -0.47 2065 |  -13.38 2522 |  Tennessee St.
2105  Ella Kreuzer              =  -0.96      276  |   +0.02 1529 |   -0.98 2521 |   -3.76 1832 |  Bucknell
2106  Peyton Hoblock            =  -0.96      203  |   -1.23 2582 |   +0.26 1352 |   -6.62 2083 |  Dartmouth
2107  Madison Bob               =  -0.97      279  |   +0.16 1410 |   -1.12 2632 |   -0.38 1519 |  George Mason
2108  Haley Walker              =  -0.97      165  |   +0.09 1467 |   -1.05 2587 |   -2.80 1739 |  Fla. Atlantic
2109  Danielle Bennett          =  -0.97      158  |   -0.53 2045 |   -0.44 2027 |   -4.17 1879 |  Nicholls
2110  Jayleen Jones             =  -0.97      304  |   +0.11 1450 |   -1.08 2604 |  -19.27 2787 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Emaya Lewis               =  -0.97      106  |   -0.01 1560 |   -0.96 2504 |  -19.59 2806 |  Kennesaw St.
2112  Cristina Osazuwa          =  -0.97      181  |   -0.72 2216 |   -0.25 1867 |   +4.35 1125 |  Kansas St.
2113  Carol Silva               =  -0.97      324  |   +0.08 1470 |   -1.05 2586 |   -2.63 1717 |  Bowling Green
2114  Jorynn Ross               =  -0.97      145  |   -0.53 2037 |   -0.45 2035 |   +1.16 1386 |  Houston
2115  Tuana Coskun              =  -0.98      353  |   -1.00 2407 |   +0.02 1608 |   -2.66 1723 |  East Carolina
2116  Angelina Pelayo           =  -0.99      170  |   -0.69 2188 |   -0.29 1895 |  -11.24 2404 |  Wofford
2117  Brooklin Dailey           =  -0.99      367  |   -0.95 2371 |   -0.03 1665 |   -3.42 1800 |  Drake
2118  Genevive Wedemeyer        =  -0.99      261  |   -0.60 2112 |   -0.38 1974 |   +2.81 1253 |  Bryant
2119  Natalia Hall-Rosa         =  -0.99      111  |   +0.24 1354 |   -1.23 2683 |   -2.89 1748 |  Boston College
2120  Ali'a Matavao             =  -0.99      128  |   -1.84 2910 |   +0.84  844 |   -3.67 1823 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Audia Young               =  -0.99      123  |   -0.09 1642 |   -0.90 2466 |   -7.35 2145 |  Charlotte
2122  Monet Witherspoon         =  -0.99      120  |   -0.88 2328 |   -0.12 1750 |   -8.83 2235 |  Brown
2123  Maria Anais Rodriguez     =  -0.99      274  |   -1.21 2578 |   +0.22 1408 |   -2.88 1746 |  Xavier
2124  Tess Wiczek               =  -1.00      277  |   +0.69 1014 |   -1.69 2900 |  -11.45 2422 |  Lipscomb
2125  Rayne Wright              =  -1.00      231  |   +0.58 1102 |   -1.58 2857 |   +4.15 1139 |  Richmond
2126  Mya Jones                 =  -1.01      231  |   +0.05 1495 |   -1.06 2596 |   -1.60 1629 |  West Ga.
2127  Kennedy Lee               =  -1.01      214  |   -1.27 2603 |   +0.26 1361 |   -0.52 1528 |  San Diego St.
2128  Makenzie Luehring         =  -1.01      336  |   -0.17 1720 |   -0.83 2397 |  -12.13 2458 |  Oakland
2129  Tiauna King               =  -1.01      285  |   -0.55 2063 |   -0.45 2045 |   -6.22 2052 |  Troy
2130  Sophia Pearl              =  -1.01      404  |   +0.12 1438 |   -1.13 2636 |   +4.67 1095 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Nora Arozena              =  -1.01      129  |   -0.99 2399 |   -0.02 1651 |   -3.90 1848 |  Boston College
2132  Reese Downey              =  -1.01      419  |   -2.06 2999 |   +1.04  702 |   -9.17 2255 |  FDU
2133  Victoria Rivera           =  -1.02      212  |   -1.42 2685 |   +0.41 1206 |  -10.94 2378 |  Pacific
2134  Gentry Baldwin            =  -1.02      417  |   -0.02 1570 |   -0.99 2530 |  -12.67 2490 |  Oral Roberts
2135  Ryiah Wilson              =  -1.02      218  |   -1.39 2662 |   +0.37 1253 |   -7.94 2187 |  Winthrop
2136  Asianae Nicholson         =  -1.02      207  |   -1.10 2489 |   +0.08 1543 |  -23.54 2934 |  Alabama A&M
2137  Lexi Blue                 =  -1.02      326  |   -0.56 2067 |   -0.46 2057 |   +0.48 1440 |  Northwestern
2138  Cam Ward                  =  -1.02      279  |   +0.50 1162 |   -1.52 2839 |   -7.58 2161 |  Jacksonville St.
2139  Savanna Jones             =  -1.02      203  |   -0.91 2346 |   -0.11 1746 |   +0.85 1407 |  Seton Hall
2140  LAKIARA ALEXANDER         =  -1.03      328  |   -0.05 1599 |   -0.98 2520 |  -13.68 2529 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Ema Karim                 =  -1.03      269  |   -0.18 1728 |   -0.84 2410 |   -0.15 1496 |  Hofstra
2142  Juju Leroux               =  -1.03      345  |   -0.56 2068 |   -0.47 2066 |   -4.46 1907 |  Fla. Atlantic
2143  Taylor Smith              =  -1.03      345  |   -0.16 1706 |   -0.87 2444 |   -1.90 1656 |  Gonzaga
2144  Maleyni Tolliver          =  -1.03      223  |   -0.60 2109 |   -0.43 2013 |  -12.35 2469 |  San Jose St.
2145  Maya Robinson             =  -1.03      115  |   -0.80 2273 |   -0.23 1846 |  -11.63 2436 |  Winthrop
2146  Petra Bozan               =  -1.03      370  |   +0.13 1429 |   -1.17 2653 |  -14.66 2589 |  Penn St.
2147  Hildur Gunnsteinsdóttir   =  -1.03      275  |   -0.34 1879 |   -0.69 2265 |   -6.05 2035 |  Boston U.
2148  Jakyra Jackson            =  -1.04      308  |   -0.01 1551 |   -1.03 2571 |  -14.12 2557 |  Ark.-Pine Bluff
2149  Kailey Starks             =  -1.04      297  |   -0.13 1678 |   -0.91 2474 |   -3.96 1857 |  Western Mich.
2150  Dagny Slomack             =  -1.04      192  |   -0.30 1837 |   -0.74 2305 |   +2.64 1267 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Taryn Bond                =  -1.04      180  |   -1.28 2609 |   +0.24 1385 |  -11.16 2399 |  Hawaii
2152  Talasia Thomas            =  -1.04      186  |   -0.91 2347 |   -0.13 1760 |  -10.45 2340 |  Kansas City
2153  Dylan Swindle             =  -1.05      325  |   +0.26 1334 |   -1.31 2736 |   -4.42 1900 |  Cal St. Fullerton
2154  Nevaeh Wingate            =  -1.05      211  |   -2.32 3069 |   +1.27  556 |  -12.05 2454 |  NIU
2155  Mildred Dibua             =  -1.05      338  |   -1.25 2599 |   +0.20 1424 |   -2.67 1727 |  East Carolina
2156  Joi Williams              =  -1.06      381  |   -0.15 1701 |   -0.91 2471 |   -6.48 2073 |  App State
2157  Kateri Poole              =  -1.06      217  |   -0.72 2215 |   -0.34 1929 |   +7.17  888 |  Arkansas
2158  Sravya Janapati           =  -1.06      159  |   +0.03 1524 |   -1.08 2608 |   -6.64 2087 |  Brown
2159  Hayden Hearst             =  -1.06      132  |   -0.09 1643 |   -0.97 2515 |   +8.43  801 |  Texas St.
2160  Saoirse Smart             =  -1.07      164  |   -0.20 1742 |   -0.87 2442 |  -16.60 2671 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kaylani Polk              =  -1.07      195  |   -0.27 1803 |   -0.80 2374 |  -15.97 2644 |  UC Riverside
2162  Karis Thomas              =  -1.07      296  |   -0.36 1903 |   -0.71 2285 |   -2.66 1725 |  Purdue Fort Wayne
2163  Kennedy Herrig            =  -1.07      137  |   -0.12 1666 |   -0.96 2503 |  -12.88 2504 |  Western Ill.
2164  Aminata Sowe              =  -1.07      347  |   -0.58 2083 |   -0.50 2087 |   -4.45 1906 |  Louisiana
2165  Cire Worley               =  -1.07      418  |   -0.76 2246 |   -0.31 1906 |  -18.12 2735 |  Norfolk St.
2166  Ophir Weintraub           =  -1.08      198  |   -1.88 2931 |   +0.80  871 |  -15.82 2631 |  FDU
2167  Zoey Rixter               =  -1.08      231  |   -1.34 2637 |   +0.27 1350 |   -6.07 2037 |  Hampton
2168  Aaryn Battle              =  -1.08      279  |   -1.74 2860 |   +0.66  998 |   -6.41 2072 |  Hampton
2169  Kaila Francis             =  -1.08      139  |   -1.62 2785 |   +0.54 1097 |  -11.91 2448 |  Colgate
2170  Olivia McGhee             =  -1.08      200  |   -0.82 2291 |   -0.27 1876 |   +3.84 1155 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Jade Crook                =  -1.09      256  |   -0.24 1770 |   -0.85 2417 |   +5.42 1024 |  Colorado
2172  Lea Vukic                 =  -1.09      296  |   -1.80 2896 |   +0.71  959 |   +2.72 1257 |  Yale
2173  Shanaii Gamble            =  -1.09      320  |   -0.81 2281 |   -0.28 1886 |  -20.46 2843 |  Coppin St.
2174  Molly Mescall             =  -1.09      181  |   -2.01 2975 |   +0.92  795 |   -7.69 2171 |  Canisius
2175  Erica King                =  -1.09      286  |   -0.65 2156 |   -0.44 2026 |   -6.00 2032 |  Youngstown St.
2176  Erica Hall                =  -1.09      296  |   +0.56 1121 |   -1.65 2883 |   -9.97 2308 |  Mercyhurst
2177  Olivia Flynn              =  -1.09      253  |   +0.02 1532 |   -1.11 2621 |   -6.92 2108 |  IU Indy
2178  Shyla Montgomery          =  -1.09      434  |   -1.14 2521 |   +0.04 1578 |   -4.16 1877 |  UAlbany
2179  Taliah Martin             =  -1.09      137  |   -0.25 1779 |   -0.85 2416 |  -12.19 2460 |  Troy
2180  Justus Fitzgerald         =  -1.10      125  |   -1.12 2510 |   +0.03 1599 |   -9.28 2262 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Gloria Tony               =  -1.10      274  |   -1.03 2434 |   -0.07 1701 |   -5.06 1966 |  UNC Greensboro
2182  Isis Johnson-Musah        =  -1.10      237  |   -1.13 2514 |   +0.03 1594 |   -4.29 1887 |  Charlotte
2183  Nika Lokica               =  -1.10      399  |   +0.60 1084 |   -1.70 2904 |   -2.30 1691 |  Purdue Fort Wayne
2184  Sanyiah Littlejohn        =  -1.10      141  |   -0.24 1776 |   -0.86 2427 |  -11.31 2409 |  Delaware
2185  Aniya Palmer              =  -1.10      165  |   -1.78 2884 |   +0.67  982 |  -16.41 2664 |  Alabama A&M
2186  Ni'Rah Clark              =  -1.10      168  |   -0.73 2218 |   -0.38 1964 |  -11.08 2390 |  Eastern Mich.
2187  Akilah Shelton            =  -1.11      301  |   -1.63 2793 |   +0.52 1107 |   -6.29 2061 |  Bethune-Cookman
2188  Hannah Griffin            =  -1.11      411  |   -0.49 2003 |   -0.61 2189 |   -7.20 2130 |  Holy Cross
2189  Brooke Williams           =  -1.11      110  |   -0.61 2114 |   -0.50 2093 |  -31.11 3092 |  Gardner-Webb
2190  Clara Koulibaly           =  -1.11      154  |   -0.79 2267 |   -0.32 1913 |   -5.82 2025 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Norah Clark               =  -1.11      368  |   -0.46 1977 |   -0.65 2225 |  -14.28 2565 |  Wyoming
2192  Samaria Taylor            =  -1.11      116  |   -1.08 2477 |   -0.03 1664 |  -28.97 3073 |  Morehead St.
2193  Lisa Thompson             =  -1.11      212  |   -0.34 1880 |   -0.77 2339 |  -16.51 2665 |  Utah St.
2194  April Edwards             =  -1.11      231  |   -0.45 1970 |   -0.67 2243 |   -4.60 1922 |  Howard
2195  Faith Acker               =  -1.12      174  |   -0.24 1775 |   -0.88 2449 |   -8.57 2223 |  SFA
2196  Kiarra McElrath           =  -1.12      315  |   -1.76 2874 |   +0.63 1016 |   -5.21 1981 |  Hampton
2197  Ryann Jennings            =  -1.12      334  |   +0.21 1373 |   -1.33 2744 |   -3.80 1842 |  Lehigh
2198  Giselle Eke               =  -1.13      135  |   -0.43 1957 |   -0.70 2269 |  -13.13 2510 |  West Florida
2199  Jordan Meulemans          =  -1.13      350  |   -0.18 1724 |   -0.95 2496 |   -4.22 1882 |  Marquette
2200  Meja Jägerskog            =  -1.13      143  |   +0.47 1175 |   -1.60 2866 |   -1.18 1602 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Alena Fusetti             =  -1.13      240  |   -0.59 2097 |   -0.55 2133 |   -8.30 2208 |  Mercyhurst
2202  Makiah Asidanya           =  -1.14      134  |   -1.14 2519 |   +0.00 1629 |   -4.05 1862 |  UC Irvine
2203  Taylor Ross               =  -1.14      207  |   +0.30 1309 |   -1.44 2803 |   -7.50 2156 |  UTSA
2204  Elise McClain             =  -1.14      107  |   -1.19 2557 |   +0.05 1572 |  -23.59 2937 |  Norfolk St.
2205  Mya Skoff                 =  -1.14      403  |   +0.13 1437 |   -1.26 2710 |   -9.57 2281 |  Omaha
2206  Savannah McGowan          =  -1.14      151  |   -0.43 1954 |   -0.71 2287 |   -9.22 2257 |  St. Thomas (MN)
2207  Brooklyn Fely             =  -1.14      336  |   -0.13 1689 |   -1.01 2551 |   -5.71 2014 |  Southern Utah
2208  Kyaija Stewart            =  -1.15      203  |   -0.72 2210 |   -0.43 2019 |  -15.48 2620 |  Presbyterian
2209  Trinity Jones             =  -1.15      158  |   -0.02 1562 |   -1.13 2638 |   -4.49 1913 |  Cornell
2210  Ashari Cassell            =  -1.15      224  |   -0.68 2179 |   -0.47 2062 |   -6.81 2099 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Deena Holmes              =  -1.15      110  |   -0.43 1955 |   -0.72 2294 |  -24.84 2982 |  Southeastern La.
2212  Rose Azmoudeh             =  -1.16      310  |   -0.17 1719 |   -0.98 2522 |   -6.69 2093 |  Boston U.
2213  Skyler Walker             =  -1.16      210  |   -1.02 2422 |   -0.14 1771 |  -19.72 2816 |  Stonehill
2214  Nadia Bernard             =  -1.16      174  |   -0.77 2250 |   -0.39 1978 |   -8.50 2218 |  CSUN
2215  Kira-May Filemu           =  -1.16      251  |   -0.63 2130 |   -0.53 2123 |   -7.21 2132 |  CSUN
2216  Na-kyah Williams          =  -1.16      254  |   -1.42 2679 |   +0.26 1358 |  -14.19 2561 |  Central Conn. St.
2217  Kirstine Munk             =  -1.16      230  |   -1.24 2591 |   +0.08 1547 |  -18.47 2749 |  Portland St.
2218  Brenna Rucker             =  -1.16      411  |   -1.35 2643 |   +0.19 1429 |   -8.85 2237 |  Lindenwood
2219  Justine Henry             =  -1.16      443  |   -0.41 1940 |   -0.75 2312 |   -5.32 1989 |  Marist
2220  Jayda Queeley             =  -1.16      109  |   -0.71 2207 |   -0.45 2039 |   -2.46 1702 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Madison Hall              =  -1.16      104  |   +0.03 1519 |   -1.19 2666 |   -7.66 2169 |  Vermont
2222  Tessa Towers              =  -1.17      313  |   +0.20 1377 |   -1.37 2768 |   -7.37 2147 |  Ball St.
2223  Arionna Patterson         =  -1.17      212  |   -0.21 1752 |   -0.96 2502 |   -9.15 2254 |  Louisiana
2224  Lexi Carnegie             =  -1.17      195  |   -0.27 1813 |   -0.90 2461 |   +2.02 1313 |  Monmouth
2225  Jana Falsdottir           =  -1.17      310  |   -0.75 2240 |   -0.42 2010 |   -5.19 1980 |  Cal St. Fullerton
2226  Chrishawn Coleman         =  -1.17      355  |   -0.53 2039 |   -0.64 2219 |   -9.95 2304 |  Kansas City
2227  Amina Traore              =  -1.17      336  |   -0.58 2085 |   -0.60 2169 |   -1.14 1600 |  Marquette
2228  Takeira Ramey             =  -1.17      211  |   -1.07 2472 |   -0.10 1738 |   -9.65 2284 |  Loyola Maryland
2229  Kendall Scott             =  -1.18      148  |   -0.30 1843 |   -0.88 2450 |  -15.48 2621 |  Delaware
2230  Madison Ruff              =  -1.18      343  |   -1.10 2494 |   -0.08 1712 |   -6.68 2092 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kya Hurt                  =  -1.18      146  |   +0.33 1284 |   -1.51 2835 |   +1.38 1366 |  UCF
2232  Eve Blagrove              =  -1.18      263  |   -0.26 1793 |   -0.92 2483 |  -11.34 2413 |  San Jose St.
2233  Bria Watkins              =  -1.18      323  |   -0.69 2187 |   -0.49 2082 |   +1.24 1375 |  Drexel
2234  Breah Franks              =  -1.18      130  |   -0.85 2314 |   -0.33 1920 |  -11.25 2406 |  Queens (NC)
2235  Lara Langermann           =  -1.18      451  |   -0.62 2126 |   -0.56 2140 |   -4.30 1889 |  UAlbany
2236  Lucy Aherne               =  -1.19      162  |   -0.52 2023 |   -0.67 2247 |  -15.19 2604 |  Saint Mary's (CA)
2237  Dahni Suggs               =  -1.19      153  |   -1.58 2769 |   +0.39 1219 |  -20.33 2837 |  Norfolk St.
2238  Mya Zaccagnini            =  -1.19      224  |   +0.43 1211 |   -1.62 2870 |   -3.50 1811 |  Iona
2239  Elana Weisman             =  -1.19      361  |   -0.67 2167 |   -0.52 2107 |   -3.25 1786 |  Bucknell
2240  Kaylen Reed               =  -1.20      358  |   -0.06 1608 |   -1.14 2641 |   -8.52 2222 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Camiah Muldrow            =  -1.20      128  |   +0.47 1176 |   -1.67 2890 |  -10.94 2377 |  App State
2242  Kaylyn Lelie              =  -1.20      156  |   -1.14 2525 |   -0.05 1685 |  -23.61 2939 |  Bellarmine
2243  Zahra King                =  -1.20      344  |   -1.34 2636 |   +0.14 1481 |   +2.39 1288 |  SMU
2244  Nevaeh Lucious            =  -1.20      233  |   -1.24 2596 |   +0.04 1582 |   -0.74 1549 |  Missouri St.
2245  Amber Scalia              =  -1.20      238  |   -0.71 2205 |   -0.49 2081 |   +2.16 1302 |  Miami (OH)
2246  Alyssa Bartlett           =  -1.21      182  |   -1.44 2698 |   +0.24 1388 |   -3.83 1845 |  South Dakota
2247  Asia Patin                =  -1.21      148  |   -1.86 2922 |   +0.65 1004 |   -7.13 2122 |  Coastal Carolina
2248  Sidni Middleton           =  -1.21      331  |   -0.41 1942 |   -0.79 2362 |  -12.55 2482 |  UT Martin
2249  Lauren Gerken             =  -1.21      404  |   -0.04 1585 |   -1.17 2656 |   -1.93 1658 |  Bowling Green
2250  JoJo Nworie               =  -1.21      232  |   -0.80 2272 |   -0.41 1999 |  -10.29 2327 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Lilly Thomas              =  -1.21      319  |   +1.49  559 |   -2.70 3138 |  -10.18 2320 |  Quinnipiac
2252  Maddie Heiss              =  -1.21      349  |   -0.21 1749 |   -1.01 2545 |  -10.17 2319 |  Wofford
2253  Emory Klatt               =  -1.22      282  |   +0.31 1306 |   -1.53 2842 |  -16.71 2674 |  Kent St.
2254  Kendall Eddy              =  -1.22      398  |   -0.84 2307 |   -0.38 1970 |   -7.15 2125 |  Holy Cross
2255  Monica Williams           =  -1.23      231  |   -1.91 2942 |   +0.69  972 |   -5.96 2030 |  Ohio
2256  Tatum Brown               =  -1.23      223  |   -0.00 1547 |   -1.23 2684 |   -9.15 2253 |  Jacksonville
2257  Jada Mills                =  -1.24      179  |   -1.48 2719 |   +0.25 1382 |  -17.06 2694 |  Saint Peter's
2258  Nikola Zdenkova           =  -1.24      156  |   -0.70 2191 |   -0.55 2131 |  -16.01 2647 |  Saint Peter's
2259  Kodee Williams-Sefo       =  -1.25      162  |   -1.17 2542 |   -0.08 1713 |   -2.02 1668 |  Xavier
2260  Meghan Murray             =  -1.25      259  |   +0.96  824 |   -2.21 3058 |   -2.77 1735 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Elle Blatchford           =  -1.25      284  |   -0.44 1959 |   -0.81 2381 |   -7.61 2165 |  North Florida
2262  Kelian Cedano             =  -1.25      253  |   -0.37 1913 |   -0.88 2451 |   -3.18 1778 |  Hofstra
2263  Erica Finney              =  -1.25      224  |   +1.06  771 |   -2.31 3085 |   -1.94 1660 |  LMU (CA)
2264  Ta'Niyah Davis            =  -1.26      169  |   -0.44 1960 |   -0.82 2387 |   -8.14 2200 |  Arkansas St.
2265  Rylie Whitehair           =  -1.26      151  |   +0.04 1513 |   -1.30 2724 |  -18.26 2740 |  UTRGV
2266  Olivia Grgicevich Lassey  =  -1.26      334  |   -0.24 1769 |   -1.02 2564 |   -6.67 2091 |  Manhattan
2267  Meg Lucas                 =  -1.26      403  |   -0.23 1765 |   -1.03 2568 |   -8.24 2207 |  Buffalo
2268  Fabiana Poindujour        =  -1.26      300  |   -0.86 2317 |   -0.40 1996 |  -10.13 2318 |  LIU
2269  Yonta Vaughn              =  -1.26      310  |   -0.37 1907 |   -0.89 2460 |  -27.95 3056 |  Morgan St.
2270  Jaidyn Elam               =  -1.26      132  |   -0.97 2379 |   -0.29 1897 |   -6.29 2060 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Isa Grant                 =  -1.26      146  |   +0.34 1281 |   -1.60 2862 |  -13.17 2512 |  Navy
2272  Alex Covill               =  -1.26      267  |   -0.51 2012 |   -0.76 2319 |   -7.67 2170 |  Washington St.
2273  Janna Vogelaar            =  -1.26      332  |   -0.42 1948 |   -0.84 2405 |   -9.08 2249 |  Col. of Charleston
2274  Vanessa Sepulveda         =  -1.26      210  |   -0.77 2249 |   -0.50 2089 |  -10.10 2313 |  Old Dominion
2275  Tabi Clark                =  -1.27      167  |   -1.64 2799 |   +0.37 1246 |   -5.22 1982 |  Utah Valley
2276  Aikaterini Sotiria Yfanto =  -1.27      108  |   -1.06 2456 |   -0.21 1837 |  -24.74 2978 |  Georgia St.
2277  Jamiria Jones             =  -1.27      342  |   -1.16 2532 |   -0.11 1744 |   -4.79 1940 |  Ga. Southern
2278  Alanah Pooler             =  -1.27      249  |   -1.14 2520 |   -0.13 1761 |  -13.22 2517 |  Alabama St.
2279  Carla Ramirez             =  -1.27      410  |   -1.52 2742 |   +0.25 1374 |  -10.66 2355 |  New Haven
2280  Madison Davis             =  -1.27      307  |   -0.13 1686 |   -1.14 2644 |   -7.75 2177 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Reagan Sipla              =  -1.28      341  |   -0.65 2152 |   -0.63 2204 |   -7.74 2175 |  IU Indy
2282  Sydne Tolbert             =  -1.28      383  |   -0.10 1649 |   -1.18 2658 |   -1.63 1631 |  West Ga.
2283  Nevaeh Williams           =  -1.28      190  |   -1.46 2709 |   +0.19 1435 |  -20.88 2859 |  Central Mich.
2284  Mariah Knight             =  -1.28      212  |   -0.52 2026 |   -0.76 2324 |  -17.67 2714 |  Georgia St.
2285  Zaniyah Williams          =  -1.28      128  |   -0.46 1978 |   -0.82 2386 |   -2.30 1692 |  Auburn
2286  Elizabeth Johnson         =  -1.28      204  |   -1.53 2750 |   +0.25 1371 |  -14.60 2583 |  CSU Bakersfield
2287  Kayla Lee                 =  -1.28      146  |   -0.49 2004 |   -0.79 2360 |  -10.66 2356 |  Bethune-Cookman
2288  Anna Becker               =  -1.29      404  |   -0.82 2288 |   -0.47 2068 |   -4.12 1871 |  Drake
2289  Nykira Arrington          =  -1.29      160  |   -1.12 2508 |   -0.17 1788 |  -10.81 2363 |  Queens (NC)
2290  Elauni Bennett            =  -1.29      326  |   -0.29 1830 |   -1.00 2537 |  -10.53 2343 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Zamyra Goode              =  -1.29      130  |   -0.44 1965 |   -0.85 2418 |   -6.58 2082 |  North Ala.
2292  Maddie Vejsicky           =  -1.29      307  |   +0.08 1474 |   -1.37 2769 |  -10.97 2381 |  Valparaiso
2293  Asa Wolfram               =  -1.30      177  |   -0.75 2239 |   -0.54 2129 |   -4.08 1866 |  Idaho St.
2294  Clarke Jackson            =  -1.30      275  |   -0.84 2308 |   -0.46 2050 |   -7.05 2114 |  Cornell
2295  Diana Szakolczi           =  -1.30      262  |   -0.53 2044 |   -0.77 2332 |  -19.78 2819 |  Southeastern La.
2296  Anna Hamilton             =  -1.30      317  |   -0.68 2180 |   -0.62 2194 |  -20.89 2860 |  Northern Ky.
2297  Amani Williams            =  -1.30      128  |   -1.18 2553 |   -0.12 1754 |  -16.19 2658 |  ULM
2298  Ava Thomas                =  -1.31      263  |   +0.09 1461 |   -1.40 2778 |   -9.33 2267 |  Quinnipiac
2299  Madison Austin            =  -1.31      151  |   -0.30 1846 |   -1.01 2550 |   -0.54 1534 |  Illinois St.
2300  Devyn Quigley             =  -1.31      424  |   +0.45 1192 |   -1.76 2921 |  -15.92 2640 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ify Nwaobi                =  -1.31      271  |   -1.11 2499 |   -0.20 1825 |   -8.04 2194 |  Liberty
2302  Paris Santacaterina       =  -1.31      192  |   -1.77 2882 |   +0.46 1148 |   -7.74 2176 |  Central Ark.
2303  Keshia Vitalicio          =  -1.31      113  |   -0.49 2000 |   -0.82 2384 |   -7.20 2131 |  Lehigh
2304  Carla Baguda              =  -1.31      150  |   -1.18 2547 |   -0.14 1768 |  -14.40 2569 |  Samford
2305  Audrey Shields            =  -1.32      153  |   -0.54 2051 |   -0.77 2344 |  -10.02 2309 |  Providence
2306  Ar'Jayla Elder            =  -1.32      127  |   -1.29 2611 |   -0.02 1656 |  -12.67 2491 |  Old Dominion
2307  Michaela Hodge            =  -1.32      106  |   -0.56 2070 |   -0.75 2311 |   -7.59 2164 |  Hofstra
2308  Amerie Flowers            =  -1.32      263  |   -0.56 2065 |   -0.76 2322 |   -9.32 2266 |  Indiana St.
2309  Christina Liggio          =  -1.32      184  |   -1.58 2766 |   +0.26 1362 |   -8.47 2216 |  Navy
2310  Alejandra Rioja           =  -1.32      202  |   +0.43 1213 |   -1.75 2919 |  -19.64 2810 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Presly Samz               =  -1.33      188  |   -1.36 2647 |   +0.03 1590 |  -14.45 2573 |  Lipscomb
2312  Makayla Roberson          =  -1.33      331  |   -0.02 1572 |   -1.31 2733 |   -9.91 2300 |  Samford
2313  Torri James               =  -1.35      266  |   +0.10 1458 |   -1.44 2807 |   -4.66 1930 |  Western Ky.
2314  Autumn Simon              =  -1.35      133  |   -1.73 2852 |   +0.38 1234 |  -25.37 2993 |  Delaware St.
2315  Kailah Correa             =  -1.36      143  |   -1.48 2718 |   +0.12 1494 |   -1.64 1633 |  Monmouth
2316  Tyja Beans                =  -1.36      168  |   -0.08 1632 |   -1.28 2718 |  -13.88 2542 |  Col. of Charleston
2317  Maddie Moody              =  -1.37      248  |   +0.08 1473 |   -1.44 2808 |   -2.60 1713 |  Marshall
2318  Zyriah Price              =  -1.37      172  |   -0.35 1888 |   -1.02 2559 |   -9.94 2303 |  Hawaii
2319  Josefine Enander          =  -1.37      258  |   -0.93 2361 |   -0.43 2022 |   -6.91 2106 |  McNeese
2320  Madison Watts             =  -1.37      293  |   -0.59 2104 |   -0.77 2340 |  -17.73 2716 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Maraja Pass               =  -1.37      190  |   -0.19 1731 |   -1.19 2663 |  -11.70 2440 |  N.C. A&T
2322  Mayla Ham                 =  -1.37      112  |   -0.52 2024 |   -0.85 2424 |   -7.78 2179 |  Bethune-Cookman
2323  Katie Duncan              =  -1.38      245  |   -0.05 1600 |   -1.33 2739 |   -8.16 2201 |  New Mexico
2324  Maggie Hartwig            =  -1.38      134  |   -0.33 1871 |   -1.04 2576 |  -11.73 2441 |  South Dakota St.
2325  Megan Rullo               =  -1.38      126  |   -0.77 2251 |   -0.61 2178 |   -2.65 1720 |  Drexel
2326  Tegan Young               =  -1.38      201  |   -0.69 2182 |   -0.69 2262 |   -9.56 2280 |  UC Davis
2327  Zia-Daye Anderson         =  -1.38      366  |   +0.40 1234 |   -1.78 2930 |   +0.12 1475 |  Boise St.
2328  Kennedy Moore             =  -1.39      156  |   -0.45 1969 |   -0.95 2494 |  -14.65 2587 |  Montana
2329  Laura Martinez            =  -1.40      272  |   +0.24 1352 |   -1.64 2877 |  -12.66 2488 |  McNeese
2330  Tracey Bershers           =  -1.40      254  |   +0.10 1456 |   -1.50 2833 |  -14.00 2548 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Karsen Marshall           =  -1.41      239  |   -1.76 2875 |   +0.35 1266 |   -5.07 1969 |  Indiana St.
2332  Siena Guttadauro          =  -1.41      216  |   +0.64 1053 |   -2.05 3009 |   -6.50 2074 |  Weber St.
2333  Milly Sharp               =  -1.41      169  |   -0.76 2248 |   -0.64 2218 |   -0.95 1575 |  Boise St.
2334  Maia Rhay                 =  -1.41      148  |   -0.77 2253 |   -0.64 2215 |  -11.37 2416 |  Utah Tech
2335  Megan Campbell            =  -1.41      194  |   +1.30  646 |   -2.72 3140 |  -16.93 2684 |  Wright St.
2336  Alena Cofield             =  -1.41      163  |   -0.53 2036 |   -0.89 2457 |   -3.77 1835 |  Rider
2337  Lexi Primus               =  -1.42      305  |   -0.41 1941 |   -1.01 2548 |  -13.35 2518 |  Lipscomb
2338  Tianna Knighton           =  -1.44      134  |   -0.02 1564 |   -1.42 2794 |  -24.77 2980 |  Northern Ariz.
2339  Katie Criswell            =  -1.44      226  |   -0.73 2220 |   -0.71 2284 |  -11.98 2450 |  Belmont
2340  Kyra Webb                 =  -1.44      228  |   -1.82 2907 |   +0.38 1236 |   -7.34 2144 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Jordanna Schrecker        =  -1.44      270  |   -1.90 2935 |   +0.45 1159 |   -9.26 2261 |  Sacred Heart
2342  Camryn O'Neil             =  -1.44      249  |   -1.10 2492 |   -0.34 1935 |  -18.70 2765 |  Jackson St.
2343  Ellie Taylor              =  -1.44      190  |   -0.32 1860 |   -1.12 2631 |  -14.52 2575 |  Utah Tech
2344  Kyara Champagne           =  -1.44      249  |   +0.41 1222 |   -1.86 2958 |  -22.42 2900 |  Chicago St.
2345  Finley van Bree           =  -1.44      187  |   -1.14 2522 |   -0.30 1905 |   +0.19 1464 |  Western Caro.
2346  Noelia Mourino            =  -1.44      167  |   -1.20 2567 |   -0.24 1863 |   -1.98 1665 |  San Francisco
2347  Aysia Hinton              =  -1.44      361  |   -0.50 2006 |   -0.94 2491 |  -18.48 2750 |  N.C. Central
2348  Faith Walker              =  -1.44      206  |   -0.41 1939 |   -1.03 2572 |   -9.34 2268 |  Ball St.
2349  Hana Abdel Aal            =  -1.45      226  |   -0.60 2113 |   -0.84 2409 |  -22.60 2908 |  Bellarmine
2350  Shelcie LeBlanc           =  -1.45      208  |   -0.77 2256 |   -0.68 2256 |   -4.49 1914 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Olivia Shaughnessy        =  -1.45      185  |   -2.50 3104 |   +1.04  703 |   -8.94 2241 |  Loyola Maryland
2352  Elise Hill                =  -1.46      208  |   -1.95 2951 |   +0.49 1127 |   -1.95 1662 |  SMU
2353  Kiyah Lewis               =  -1.46      168  |   -0.17 1718 |   -1.28 2722 |   -7.47 2154 |  Ga. Southern
2354  Cici Hernandez            =  -1.46      336  |   -0.13 1681 |   -1.33 2742 |   -7.69 2172 |  Mercyhurst
2355  Kimora Smith              =  -1.46      129  |   -1.12 2506 |   -0.34 1931 |  -15.90 2638 |  South Carolina St.
2356  Jalyn Brown               =  -1.46      273  |   -0.13 1683 |   -1.33 2743 |   -4.10 1870 |  UT Arlington
2357  Riley Stack               =  -1.46      356  |   +1.06  770 |   -2.52 3113 |   -8.11 2196 |  Old Dominion
2358  Paula Pique               =  -1.46      431  |   -0.86 2321 |   -0.60 2172 |   -2.38 1697 |  Cleveland St.
2359  Evelyn Freeman            =  -1.47      176  |   -0.30 1840 |   -1.17 2655 |  -10.77 2361 |  Tennessee Tech
2360  Gia Powell                =  -1.47      330  |   -1.37 2653 |   -0.10 1742 |   -5.79 2023 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Savannah Robinson-Holmes  =  -1.47      184  |   -1.58 2765 |   +0.11 1511 |   -6.04 2034 |  UNC Greensboro
2362  Liz Murphy                =  -1.47      140  |   -0.46 1974 |   -1.02 2560 |   -7.87 2184 |  UT Arlington
2363  Voldie Basana             =  -1.47      156  |   -1.48 2722 |   +0.01 1623 |  -12.21 2462 |  Providence
2364  Sarah Baker               =  -1.48      223  |   -1.15 2526 |   -0.33 1923 |   -7.59 2163 |  Youngstown St.
2365  Angela Le Faou            =  -1.48      263  |   -0.90 2342 |   -0.57 2154 |  -12.73 2494 |  Loyola Chicago
2366  Tali Fa'i                 =  -1.48      132  |   -1.38 2658 |   -0.10 1734 |   -2.78 1737 |  Sacramento St.
2367  Kaylin Jackson            =  -1.48      205  |   -1.81 2901 |   +0.33 1286 |   -0.98 1578 |  SMU
2368  Shiloh Kalenga            =  -1.48      287  |   +0.16 1404 |   -1.65 2882 |  -11.98 2453 |  Kansas City
2369  Desi Taylor               =  -1.49      248  |   -0.93 2360 |   -0.55 2138 |  -19.71 2815 |  UMES
2370  Carly Sweazie             =  -1.49      136  |   -0.58 2086 |   -0.91 2469 |   -6.31 2063 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Sophi Hutchison           =  -1.49      151  |   -1.41 2674 |   -0.08 1718 |   -9.84 2293 |  La Salle
2372  Anilys Rolon              =  -1.49      258  |   -1.10 2495 |   -0.39 1977 |   -9.95 2305 |  Col. of Charleston
2373  Summer Faleafa            =  -1.51      305  |   -1.43 2688 |   -0.08 1720 |  -11.66 2437 |  ULM
2374  Lana Korićanac            =  -1.51      165  |   -1.13 2515 |   -0.38 1969 |  -16.57 2667 |  Eastern Ill.
2375  Emma Heaney               =  -1.51      135  |   -1.59 2771 |   +0.08 1538 |  -12.47 2479 |  Lafayette
2376  Frances Anyakudo          =  -1.51      118  |   -0.93 2355 |   -0.59 2160 |  -36.52 3146 |  Alcorn
2377  Constanza Aravena         =  -1.52      218  |   -1.43 2692 |   -0.08 1721 |  -11.33 2411 |  Valparaiso
2378  Aubrey Cook               =  -1.52      113  |   -1.70 2838 |   +0.19 1436 |  -19.34 2791 |  Utah Tech
2379  Shaine Parker             =  -1.52      216  |   -1.97 2959 |   +0.44 1170 |  -20.46 2844 |  Southeastern La.
2380  Ebbony Wilson             =  -1.53      141  |   +0.21 1372 |   -1.74 2915 |   -3.97 1858 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Comari Mitchell           =  -1.53      175  |   -2.13 3018 |   +0.60 1044 |   -2.66 1724 |  Hofstra
2382  Claudia Crespo Sanchez    =  -1.53      162  |   -1.16 2535 |   -0.37 1956 |  -25.42 2996 |  Merrimack
2383  Avery Knapp               =  -1.53      145  |   -1.06 2461 |   -0.47 2064 |  -22.07 2891 |  Cal Poly
2384  Payton Montgomery         =  -1.53      108  |   -0.67 2165 |   -0.86 2426 |  -10.87 2371 |  Pacific
2385  Kimora Hughes             =  -1.53      238  |   -2.19 3046 |   +0.66  994 |   -8.75 2232 |  Troy
2386  Tamia King                =  -1.53      107  |   -0.67 2162 |   -0.87 2434 |   -1.52 1623 |  Houston
2387  Hailey Jackson            =  -1.53      364  |   -0.01 1558 |   -1.52 2841 |   -0.81 1562 |  UAB
2388  Keke Butler               =  -1.54      248  |   -1.06 2455 |   -0.48 2076 |   -7.83 2183 |  Fla. Atlantic
2389  Olivia Young              =  -1.54      433  |   -1.61 2779 |   +0.07 1550 |   -4.80 1945 |  Brown
2390  Kamryn Grant              =  -1.54      258  |   -1.07 2473 |   -0.47 2063 |  -16.93 2683 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Eszter Turi               =  -1.54      145  |   -0.59 2096 |   -0.96 2501 |  -25.03 2986 |  Saint Peter's
2392  Senoj Jones               =  -1.54      342  |   -1.28 2608 |   -0.27 1877 |  -17.84 2721 |  Little Rock
2393  Millie Perry              =  -1.55      175  |   +0.15 1422 |   -1.69 2903 |   -3.75 1830 |  Rider
2394  Gracie Kelsey             =  -1.55      283  |   +0.62 1072 |   -2.17 3042 |   -7.37 2148 |  New Mexico
2395  Jessica Woods             =  -1.55      410  |   -0.59 2103 |   -0.95 2499 |  -15.83 2633 |  Campbell
2396  Abby Duchscherer          =  -1.55      120  |   -0.45 1972 |   -1.10 2613 |  -19.10 2781 |  North Dakota
2397  Kitali Youmans            =  -1.55      158  |   -1.51 2739 |   -0.04 1667 |  -18.68 2763 |  Chicago St.
2398  Talia Kemp                =  -1.55      315  |   -1.00 2408 |   -0.55 2134 |  -19.33 2790 |  Little Rock
2399  Amber Furch               =  -1.56      186  |   -0.69 2190 |   -0.86 2429 |  -18.62 2755 |  Long Beach St.
2400  Mia Nicastro              =  -1.56      331  |   -0.37 1916 |   -1.18 2661 |   -9.00 2245 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Khloe Lemon               =  -1.56      315  |   -0.74 2228 |   -0.81 2379 |   +1.22 1378 |  High Point
2402  Mylee Guinn               =  -1.56      147  |   -1.62 2787 |   +0.07 1561 |   +6.38  954 |  Rice
2403  Viktoria Ranisavljevic    =  -1.56      275  |   -1.03 2430 |   -0.53 2119 |   -3.02 1763 |  UAB
2404  Madison Ayers             =  -1.56      279  |   -0.52 2027 |   -1.04 2579 |  -16.59 2669 |  Southeast Mo. St.
2405  Stephanie Utomi           =  -1.56      327  |   -1.47 2713 |   -0.09 1726 |   -7.06 2116 |  Detroit Mercy
2406  Paris Bass                =  -1.56      155  |   -2.19 3044 |   +0.63 1027 |  -19.92 2826 |  Chicago St.
2407  Molly Driscoll            =  -1.56      325  |   -0.98 2391 |   -0.58 2156 |  -12.27 2464 |  American
2408  Jasmine Jordan            =  -1.57      136  |   -0.80 2269 |   -0.77 2336 |   -9.12 2252 |  Arkansas St.
2409  Jayla Williams            =  -1.58      170  |   -2.05 2996 |   +0.48 1141 |   -8.40 2212 |  Creighton
2410  Rachel Griffin            =  -1.58      177  |   -1.96 2955 |   +0.38 1243 |  -17.04 2693 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Emma Kirby                =  -1.58      301  |   -2.05 2997 |   +0.47 1145 |   -6.89 2102 |  Sacred Heart
2412  Zoe Richardson            =  -1.58      164  |   -2.13 3014 |   +0.54 1094 |   -5.61 2008 |  USC Upstate
2413  Emily VanTimmeren         =  -1.59      219  |   -1.20 2566 |   -0.39 1976 |   -7.13 2121 |  Western Mich.
2414  Marckalia Celestine       =  -1.59      181  |   -1.66 2811 |   +0.08 1544 |   -3.75 1831 |  North Ala.
2415  Chloe Parker              =  -1.59      197  |   -0.71 2204 |   -0.87 2446 |   -3.70 1824 |  Air Force
2416  Makayla Minshall          =  -1.59      241  |   -0.77 2252 |   -0.82 2385 |  -12.46 2478 |  Queens (NC)
2417  Amany Lopez               =  -1.59      167  |   -2.11 3008 |   +0.52 1108 |  -15.21 2605 |  UNC Asheville
2418  Eva Love                  =  -1.59      181  |   -1.55 2751 |   -0.05 1676 |   -4.94 1956 |  Air Force
2419  Halle Dolliver            =  -1.59      361  |   -0.41 1937 |   -1.19 2662 |  -12.11 2456 |  Omaha
2420  Jasmine Matthews          =  -1.60      251  |   +0.19 1387 |   -1.79 2935 |   -5.60 2005 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Skyla Mastronardi         =  -1.60      154  |   -0.82 2296 |   -0.78 2348 |   -3.74 1827 |  William & Mary
2422  Sophie Buzzard            =  -1.60      298  |   -0.35 1885 |   -1.25 2705 |   -1.19 1603 |  Seattle U
2423  Kimora Berry              =  -1.60      174  |   -0.93 2357 |   -0.67 2251 |  -17.76 2718 |  Niagara
2424  Micah O'Dell              =  -1.60      399  |   -1.55 2752 |   -0.05 1686 |   -4.56 1918 |  Mercer
2425  Sophie Alexander          =  -1.61      131  |   -1.84 2911 |   +0.23 1393 |   -7.63 2166 |  Bowling Green
2426  Raimi McCrary             =  -1.61      119  |   -0.37 1914 |   -1.24 2692 |   -0.02 1488 |  Abilene Christian
2427  Jermesha Frierson         =  -1.61      383  |   -0.96 2377 |   -0.65 2222 |   -3.58 1816 |  Arkansas St.
2428  Mydrea Moore              =  -1.61      287  |   -1.43 2693 |   -0.18 1801 |  -14.57 2581 |  CSU Bakersfield
2429  Alahnna Simpson           =  -1.62      259  |   -0.88 2330 |   -0.74 2302 |  -18.56 2752 |  Eastern Ill.
2430  Addison Klosterbuer       =  -1.62      174  |   -0.99 2401 |   -0.62 2202 |  -14.88 2597 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Monica Marsh              =  -1.62      121  |   -0.28 1815 |   -1.34 2752 |  -13.82 2541 |  Arkansas St.
2432  Kayla Washington          =  -1.62      159  |   +0.31 1303 |   -1.93 2978 |  -12.28 2465 |  Longwood
2433  Kasey Bretones            =  -1.62      352  |   -0.52 2031 |   -1.10 2614 |   -6.23 2053 |  Marist
2434  Madison Carlton           =  -1.62      254  |   +0.29 1319 |   -1.91 2973 |   -1.73 1646 |  Houston
2435  Haya Abdel Aal            =  -1.62      122  |   -1.43 2689 |   -0.19 1821 |  -28.62 3072 |  Bellarmine
2436  Kamryn McLaurin           =  -1.63      241  |   -1.69 2828 |   +0.06 1566 |  -18.89 2775 |  UTRGV
2437  Emily Monson              =  -1.63      309  |   -0.29 1831 |   -1.34 2749 |   -8.02 2191 |  Jacksonville St.
2438  Lena Walz                 =  -1.63      322  |   -1.48 2723 |   -0.15 1776 |   -8.51 2221 |  Mercyhurst
2439  Teriyah McFadden          =  -1.63      314  |   -1.92 2943 |   +0.29 1333 |  -14.61 2585 |  LIU
2440  Grace Lesko               =  -1.63      110  |   -1.72 2844 |   +0.08 1537 |  -11.84 2446 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Avril Smith               =  -1.64      305  |   -0.02 1566 |   -1.62 2869 |  -12.36 2470 |  Omaha
2442  Elise Jaeger              =  -1.64      324  |   -0.27 1802 |   -1.37 2771 |  -12.79 2501 |  UNI
2443  Jolie Bonderer            =  -1.65      210  |   -1.83 2908 |   +0.18 1443 |  -20.24 2832 |  Southeast Mo. St.
2444  Promise Njoku             =  -1.65      189  |   -1.63 2795 |   -0.01 1640 |   -4.12 1872 |  UNCW
2445  Inés Monteagudo           =  -1.65      196  |   +0.20 1380 |   -1.85 2952 |   -9.96 2306 |  Boston U.
2446  Allison Schwertner        =  -1.65      296  |   -0.81 2276 |   -0.84 2408 |   -7.42 2150 |  Boston U.
2447  Mikaylah Manley           =  -1.65      139  |   -0.59 2102 |   -1.06 2595 |  -11.61 2434 |  Louisiana
2448  Roge'Ne' Hillard          =  -1.65      137  |   -1.60 2774 |   -0.05 1687 |  -18.76 2769 |  ULM
2449  Rhianna Battles           =  -1.66      188  |   -1.48 2714 |   -0.18 1805 |  -18.41 2744 |  Jackson St.
2450  Avary Brewer              =  -1.66      141  |   -1.42 2682 |   -0.24 1855 |  -15.88 2636 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Kendal Brueggen           =  -1.66      233  |   -0.29 1833 |   -1.37 2766 |   -2.10 1675 |  Missouri St.
2452  Carley Hamilton           =  -1.66      153  |   -0.31 1852 |   -1.35 2758 |  -18.84 2773 |  McNeese
2453  Paulina Reichenauer       =  -1.66      117  |   -1.05 2447 |   -0.61 2190 |  -15.44 2617 |  Queens (NC)
2454  Jovana Spasovski          =  -1.67      185  |   -1.35 2640 |   -0.32 1915 |  -10.27 2325 |  Tarleton St.
2455  Tea Cleante               =  -1.67      195  |   -2.04 2987 |   +0.37 1248 |   +4.55 1105 |  Kansas St.
2456  Laryn Scott               =  -1.67      264  |   -0.83 2300 |   -0.84 2399 |   -5.24 1985 |  Nicholls
2457  Taniya Lawson             =  -1.67      240  |   -1.60 2776 |   -0.07 1703 |  -32.42 3111 |  Southern U.
2458  Bailey Breen              =  -1.68      134  |   -1.32 2624 |   -0.36 1950 |  -21.33 2868 |  Maine
2459  Ally Pape                 =  -1.68      187  |   -1.42 2684 |   -0.26 1872 |  -11.07 2388 |  Cornell
2460  Valerie Norwood           =  -1.68      149  |   -1.86 2926 |   +0.18 1445 |  -11.45 2424 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Allison Clarke            =  -1.69      350  |   +0.11 1447 |   -1.80 2938 |   +0.34 1450 |  LMU (CA)
2462  Anna Bassett              =  -1.69      236  |   -1.41 2676 |   -0.28 1888 |   -7.71 2173 |  UC Davis
2463  Carrington Davis          =  -1.69      139  |   -1.06 2457 |   -0.63 2209 |  -12.59 2485 |  UC Davis
2464  Anya George               =  -1.69      309  |   -1.79 2894 |   +0.10 1523 |  -21.52 2871 |  Coppin St.
2465  Keileen Thompson-Edwards  =  -1.69      132  |   -2.02 2977 |   +0.32 1297 |  -31.24 3095 |  N.C. Central
2466  Maci Rhoades              =  -1.70      172  |   -1.01 2411 |   -0.69 2261 |  -15.31 2610 |  Valparaiso
2467  Olivia Owens              =  -1.70      314  |   -0.82 2286 |   -0.88 2452 |   -1.69 1639 |  San Diego
2468  Payton Rechlicz           =  -1.70      380  |   -0.67 2163 |   -1.03 2570 |   -7.93 2186 |  Milwaukee
2469  Madison Butcher           =  -1.70      153  |   -1.48 2717 |   -0.22 1842 |  -21.01 2862 |  Cal Poly
2470  Yasmyn Palmer             =  -1.70      308  |   -0.35 1889 |   -1.35 2756 |  -15.89 2637 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jarius Powers             =  -1.70      295  |   -1.20 2564 |   -0.51 2100 |  -10.10 2314 |  Lindenwood
2472  Kaylee Ward               =  -1.71      198  |   -0.28 1821 |   -1.42 2792 |  -16.52 2666 |  Oral Roberts
2473  Keira Hudson              =  -1.71      254  |   -2.03 2983 |   +0.32 1299 |   -3.31 1791 |  USC Upstate
2474  Hannah Smith              =  -1.71      384  |   +0.04 1511 |   -1.75 2920 |   -9.42 2272 |  Troy
2475  Audrey Chen               =  -1.71      233  |   -0.64 2144 |   -1.07 2602 |  -10.44 2339 |  Cornell
2476  Mylee Stiefel             =  -1.71      166  |   -1.15 2530 |   -0.56 2148 |  -14.93 2599 |  Western Ill.
2477  Nia Coleman               =  -1.71      391  |   -0.35 1892 |   -1.36 2763 |   -9.85 2294 |  West Florida
2478  Juliana Aragon            =  -1.72      345  |   +0.52 1146 |   -2.24 3067 |   -5.24 1984 |  Cal St. Fullerton
2479  Keiryn McGuff             =  -1.72      137  |   -0.80 2274 |   -0.91 2476 |   -4.14 1876 |  San Francisco
2480  Yolanda Floyd             =  -1.72      308  |   -0.33 1868 |   -1.39 2772 |  -16.16 2656 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ophelia Powell            =  -1.72      139  |   -0.44 1962 |   -1.28 2719 |  -18.46 2748 |  Wyoming
2482  Hayden Kaut               =  -1.72      125  |   +0.08 1469 |   -1.80 2939 |  -14.02 2549 |  Montana
2483  Isabella Ragone           =  -1.72      158  |   -0.00 1546 |   -1.72 2911 |   +4.51 1109 |  Notre Dame
2484  Irene Asensio Mañosa      =  -1.72      175  |   -0.90 2344 |   -0.82 2383 |   -9.82 2290 |  Ohio
2485  Rylie Beers               =  -1.72      143  |   -1.62 2786 |   -0.10 1737 |  -16.23 2660 |  Belmont
2486  Brenae Jones-Grant        =  -1.72      261  |   -1.67 2819 |   -0.05 1678 |   -9.90 2299 |  Queens (NC)
2487  Mackenzie Mori            =  -1.72      104  |   -1.24 2595 |   -0.48 2079 |  -21.79 2880 |  Maine
2488  Elliott Jessup            =  -1.73      185  |   -1.31 2619 |   -0.42 2009 |  -15.24 2606 |  Alabama St.
2489  Alia Cordone              =  -1.73      116  |   -1.85 2915 |   +0.12 1497 |   -4.83 1946 |  New Hampshire
2490  Kyra Taylor               =  -1.73      173  |   -1.26 2601 |   -0.46 2060 |  -11.18 2400 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Zeynep Ozel               =  -1.73      380  |   -0.70 2197 |   -1.03 2566 |   -7.25 2135 |  Dartmouth
2492  Taler Thornton            =  -1.73      285  |   -1.43 2687 |   -0.30 1903 |  -18.42 2747 |  Jackson St.
2493  Mya Cotto                 =  -1.74      336  |   -1.73 2850 |   -0.01 1635 |  -18.93 2776 |  Little Rock
2494  Karen Nimo                =  -1.74      369  |   -1.24 2593 |   -0.50 2090 |  -21.06 2863 |  Coppin St.
2495  Kendall Sneed             =  -1.74      328  |   -0.97 2385 |   -0.77 2334 |   -4.79 1943 |  East Carolina
2496  Kamrah Banks              =  -1.74      137  |   -1.51 2732 |   -0.23 1854 |  -23.06 2919 |  Penn St.
2497  Danijela Kujovic          =  -1.74      200  |   -0.69 2189 |   -1.05 2582 |  -18.69 2764 |  Long Beach St.
2498  Page Greenburg            =  -1.74      176  |   -0.77 2254 |   -0.97 2516 |   -8.11 2197 |  Robert Morris
2499  Jasmine Perry             =  -1.74      289  |   +0.15 1423 |   -1.89 2969 |  -12.45 2476 |  Loyola Chicago
2500  Lucy Hood                 =  -1.75      156  |   -0.55 2057 |   -1.20 2669 |   -3.03 1764 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Maria Mejia               =  -1.75      153  |   -0.99 2397 |   -0.76 2326 |  -19.69 2814 |  UC Riverside
2502  Dylan Mogel               =  -1.75      108  |   -0.78 2262 |   -0.97 2514 |   -6.24 2055 |  Seattle U
2503  Charlotte Adams-Lopez     =  -1.75      386  |   -0.64 2149 |   -1.11 2622 |   -6.15 2044 |  Brown
2504  ADENA.WEBSTER             =  -1.75      517  |   -1.19 2560 |   -0.56 2146 |   -9.71 2287 |  South Carolina St.
2505  Averie Harding            =  -1.76      180  |   -0.33 1873 |   -1.42 2796 |   -3.60 1817 |  New Hampshire
2506  Lexi Salazar              =  -1.76      221  |   -0.06 1606 |   -1.70 2905 |  -11.44 2421 |  American
2507  Olivia Johnson            =  -1.76      166  |   -2.19 3047 |   +0.43 1180 |  -15.54 2623 |  UNC Asheville
2508  Kaiya Rain Tucker         =  -1.77      421  |   -0.99 2400 |   -0.78 2352 |   -1.50 1621 |  Siena
2509  Sophia Rampulla           =  -1.77      125  |   -0.70 2196 |   -1.07 2600 |  -15.83 2632 |  Milwaukee
2510  Olivia Smith              =  -1.78      376  |   -1.32 2623 |   -0.46 2054 |   -8.96 2243 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jaida Redwine             =  -1.78      351  |   -2.11 3009 |   +0.33 1283 |  -16.03 2649 |  South Alabama
2512  Ari Mason                 =  -1.78      194  |   -1.04 2438 |   -0.74 2304 |  -19.96 2828 |  LSU New Orleans
2513  Ebba Zalamans             =  -1.78      231  |   -0.21 1751 |   -1.57 2855 |  -13.38 2521 |  West Florida
2514  Kelsey Langston           =  -1.79      265  |   -1.94 2949 |   +0.16 1464 |  -11.34 2414 |  Cornell
2515  Courtney Smith            =  -1.79      238  |   -0.55 2064 |   -1.23 2690 |  -18.21 2739 |  Morehead St.
2516  Laura Di Stefano          =  -1.79      161  |   -1.91 2941 |   +0.12 1492 |   +7.62  859 |  Tulsa
2517  Ava Lamonica              =  -1.79      444  |   -1.38 2654 |   -0.41 2006 |   -9.10 2251 |  Buffalo
2518  Anyra Wilson              =  -1.79      367  |   -1.09 2482 |   -0.70 2277 |   -4.91 1953 |  Nicholls
2519  Kiara Williams            =  -1.79      270  |   -0.85 2309 |   -0.95 2493 |   -9.66 2286 |  La Salle
2520  Jade Hamilton-Gill        =  -1.79      217  |   -0.64 2142 |   -1.15 2649 |  -24.38 2962 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Mimi Moon                 =  -1.80      119  |   -0.93 2353 |   -0.87 2439 |  -11.12 2393 |  Cal St. Fullerton
2522  Ashantay Noble            =  -1.80      235  |   -1.77 2880 |   -0.03 1661 |  -13.60 2526 |  Queens (NC)
2523  Azalia Hoover             =  -1.80      114  |   -0.59 2095 |   -1.21 2676 |  -29.36 3077 |  Grambling
2524  Jasmine Fearne            =  -1.80      199  |   -0.12 1670 |   -1.69 2897 |  -17.86 2722 |  Wright St.
2525  Caroline Thiel            =  -1.80      117  |   -1.19 2554 |   -0.62 2196 |  -10.19 2321 |  Charlotte
2526  Lea Nadolny               =  -1.81      346  |   -2.14 3021 |   +0.33 1284 |  -13.92 2543 |  ULM
2527  Jadyn Fife                =  -1.81      204  |   -0.42 1945 |   -1.39 2774 |   -9.48 2275 |  East Texas A&M
2528  Hailey Smith              =  -1.81      282  |   -1.30 2613 |   -0.52 2103 |  -12.74 2498 |  IU Indy
2529  Leila Nunez               =  -1.81      372  |   -1.28 2607 |   -0.54 2125 |  -13.21 2515 |  LIU
2530  Tyler Edwards             =  -1.81      238  |   -0.84 2302 |   -0.97 2518 |  -10.13 2316 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Erika Mace                =  -1.83      426  |   -0.73 2221 |   -1.10 2615 |  -10.53 2344 |  San Jose St.
2532  Haylie Adamski            =  -1.83      336  |   -1.20 2565 |   -0.63 2211 |  -13.75 2535 |  Lafayette
2533  Acacia Hayes              =  -1.83      219  |   -1.52 2740 |   -0.31 1910 |  -22.45 2903 |  Utah St.
2534  Tyla Heard                =  -1.83      353  |   -1.13 2512 |   -0.71 2282 |  -11.06 2386 |  Akron
2535  Hannah Wallace            =  -1.84      177  |   -1.87 2928 |   +0.03 1593 |  -10.29 2328 |  Sam Houston
2536  Alli Harness              =  -1.84      132  |   -1.67 2814 |   -0.17 1796 |  -11.23 2403 |  Western Mich.
2537  Molly O'Riordan           =  -1.84      329  |   -1.23 2589 |   -0.61 2181 |   +0.79 1412 |  Dayton
2538  Alyssa Bowen              =  -1.85      143  |   -0.62 2122 |   -1.23 2688 |  -19.55 2804 |  Utah Tech
2539  Shariah Baynes            =  -1.85      269  |   -1.30 2617 |   -0.55 2135 |   -2.17 1680 |  UMBC
2540  Mikayla Parks             =  -1.86      319  |   -0.31 1851 |   -1.55 2847 |   +4.14 1140 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ana Conde                 =  -1.86      197  |   -1.08 2476 |   -0.78 2351 |  -15.96 2643 |  Denver
2542  Asiah Baxter              =  -1.86      230  |   -0.94 2365 |   -0.92 2481 |   -8.17 2202 |  Ohio
2543  Kali Fortson              =  -1.86      121  |   -2.88 3144 |   +1.01  723 |  -14.49 2574 |  Bradley
2544  Achol Agok                =  -1.87      322  |   -2.43 3090 |   +0.56 1084 |   -3.33 1794 |  UMass Lowell
2545  Zoe Guice                 =  -1.87      240  |   -0.63 2135 |   -1.24 2693 |  -18.41 2746 |  Eastern Mich.
2546  Nal'La Bennett            =  -1.87      366  |   -1.75 2869 |   -0.12 1751 |   -6.65 2088 |  Longwood
2547  Liv Blomkvist             =  -1.87      224  |   -1.42 2686 |   -0.45 2034 |  -17.01 2689 |  Wyoming
2548  Dakota Alston             =  -1.87      157  |   -2.19 3048 |   +0.32 1294 |  -26.80 3033 |  Morgan St.
2549  MORGAN.COCHRAN            =  -1.87      184  |   -2.16 3033 |   +0.29 1329 |  -14.96 2600 |  South Carolina St.
2550  Maddie Rice               =  -1.88      303  |   -0.04 1592 |   -1.83 2951 |   -1.71 1643 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Mya Crawford              =  -1.88      340  |   -1.23 2587 |   -0.65 2228 |   -8.43 2214 |  Drake
2552  Ana Oliveira Dias         =  -1.89      274  |   -0.81 2283 |   -1.08 2605 |  -15.59 2624 |  Georgia St.
2553  Chania Price              =  -1.89      324  |   -1.48 2720 |   -0.41 2003 |   -4.13 1873 |  North Texas
2554  Janette Aarnio            =  -1.89      428  |   +0.43 1208 |   -2.33 3088 |  -16.18 2657 |  UTRGV
2555  Shaila Forman             =  -1.90      298  |   -0.62 2124 |   -1.28 2716 |   -9.40 2271 |  Lamar University
2556  Feryal Defne Atli         =  -1.90      264  |   +0.68 1022 |   -2.58 3118 |  -10.89 2372 |  App State
2557  Macy Wike                 =  -1.90      142  |   -0.26 1799 |   -1.64 2875 |   -6.91 2107 |  USC Upstate
2558  Amijah Price              =  -1.90      300  |   -0.46 1976 |   -1.44 2806 |   -7.82 2182 |  Louisiana
2559  Karissa Antoine           =  -1.90      301  |   -0.79 2265 |   -1.11 2623 |   -3.47 1808 |  Siena
2560  Violet McNece             =  -1.90      368  |   -1.25 2597 |   -0.66 2232 |  -10.28 2326 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Paige Lofing              =  -1.91      240  |   -0.09 1634 |   -1.82 2947 |  -12.69 2492 |  Montana
2562  Mani Piljevic             =  -1.91      320  |   -0.57 2072 |   -1.34 2750 |   -6.33 2066 |  Fla. Atlantic
2563  Mathis Dritz              =  -1.91      113  |   -1.14 2517 |   -0.77 2341 |  -10.62 2351 |  Columbia
2564  Riley Milausnic           =  -1.91      118  |   -1.81 2903 |   -0.10 1736 |  -19.47 2798 |  UNC Asheville
2565  Tyana Walker              =  -1.92      340  |   -0.72 2212 |   -1.20 2668 |   +1.50 1353 |  Elon
2566  Lauren Walker             =  -1.92      157  |   -0.96 2375 |   -0.96 2509 |  -16.88 2680 |  UNI
2567  Mason Borcherding         =  -1.92      179  |   -0.47 1981 |   -1.46 2811 |   -3.13 1770 |  Boise St.
2568  Lily Deng Lual            =  -1.92      108  |   -1.64 2798 |   -0.29 1892 |  -33.54 3123 |  Niagara
2569  Cece McNair               =  -1.92      183  |   -0.57 2079 |   -1.35 2759 |  -12.69 2493 |  Milwaukee
2570  Kayden Clark              =  -1.93      251  |   -0.81 2278 |   -1.12 2629 |  -17.35 2704 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Jada Bates                =  -1.93      257  |   -0.80 2270 |   -1.13 2639 |  -11.70 2439 |  N.C. A&T
2572  Sara Barhoum              =  -1.93      268  |   -0.84 2305 |   -1.09 2609 |  -20.62 2848 |  Portland St.
2573  Audrey Bhesania           =  -1.94      212  |   -1.34 2635 |   -0.60 2176 |  -16.10 2652 |  Saint Mary's (CA)
2574  Mya Alston                =  -1.94      229  |   -0.88 2331 |   -1.07 2599 |  -11.37 2417 |  Quinnipiac
2575  Kiera Neal                =  -1.95      172  |   -1.12 2509 |   -0.82 2391 |  -11.41 2420 |  Bethune-Cookman
2576  Ciona Wells               =  -1.95      199  |   -1.74 2857 |   -0.21 1838 |  -15.40 2614 |  North Dakota
2577  Cameron McNamara          =  -1.95      297  |   -1.30 2614 |   -0.65 2221 |   +1.69 1339 |  Bryant
2578  Lexi Castator             =  -1.95      296  |   -0.61 2117 |   -1.34 2747 |   -2.36 1695 |  USC Upstate
2579  Konstantina Mantziori     =  -1.95      317  |   -0.60 2107 |   -1.35 2757 |  -10.65 2353 |  Lindenwood
2580  Victoria Baker            =  -1.95      412  |   -0.32 1859 |   -1.63 2872 |  -11.98 2452 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Grace Nelson              =  -1.96      219  |   -1.17 2541 |   -0.79 2361 |   -0.64 1541 |  Illinois St.
2582  Ayianna Johnson           =  -1.96      172  |   -0.89 2340 |   -1.07 2603 |   +2.22 1300 |  Arkansas
2583  Jana Nogues               =  -1.97      441  |   -1.04 2437 |   -0.93 2487 |  -10.21 2322 |  Valparaiso
2584  Nicole Melious            =  -1.97      432  |   +1.19  703 |   -3.16 3169 |   -1.66 1635 |  Siena
2585  Alma Rashelbach           =  -1.97      141  |   -2.36 3081 |   +0.38 1228 |  -27.56 3052 |  Northern Ky.
2586  Kaliya Perry              =  -1.97      327  |   -1.50 2728 |   -0.48 2070 |  -20.42 2840 |  UMES
2587  Morane Dossou             =  -1.98      281  |   +0.02 1528 |   -2.00 2993 |   -6.26 2059 |  UT Arlington
2588  Abigail Holtman           =  -1.98      351  |   -1.80 2899 |   -0.17 1795 |   -4.64 1924 |  Mercer
2589  Draya Wacker              =  -1.98      111  |   -0.34 1881 |   -1.63 2873 |  -11.56 2429 |  Weber St.
2590  Amiyah Ferguson           =  -1.98      275  |   -2.02 2982 |   +0.05 1577 |   -6.90 2104 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Susan Fahnbulleh          =  -1.98      254  |   -1.22 2581 |   -0.76 2321 |  -21.96 2886 |  Southeastern La.
2592  Cece Bonner               =  -1.98      313  |   -0.15 1699 |   -1.83 2950 |  -13.97 2546 |  Oakland
2593  Madison Johnson           =  -1.98      250  |   -2.12 3012 |   +0.14 1482 |  -18.53 2751 |  CSU Bakersfield
2594  Miracle Akpotayobo        =  -1.98      111  |   -1.18 2551 |   -0.80 2370 |  -27.53 3050 |  Alabama A&M
2595  Chloe Donnell             =  -1.98      242  |   -0.99 2398 |   -0.99 2528 |  -22.11 2892 |  Northwestern St.
2596  Matilde Motta             =  -1.99      201  |   -1.65 2807 |   -0.33 1924 |  -15.37 2611 |  McNeese
2597  Kristina Rakotobe         =  -1.99      235  |   -1.62 2782 |   -0.37 1957 |   -6.99 2111 |  UNC Greensboro
2598  Rayne Durant              =  -1.99      332  |   -0.71 2202 |   -1.27 2715 |   -7.28 2139 |  Howard
2599  Finley Kennedy            =  -1.99      358  |   -1.32 2628 |   -0.67 2244 |  -11.35 2415 |  West Florida
2600  Ava Black                 =  -1.99      362  |   -1.32 2627 |   -0.67 2246 |  -15.91 2639 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Dianna Blake              =  -1.99      230  |   -1.75 2870 |   -0.24 1862 |  -26.25 3018 |  N.C. Central
2602  Reneyia Pickering         =  -1.99      275  |   +0.04 1507 |   -2.03 3006 |  -13.52 2524 |  Lafayette
2603  Falon Bedke               =  -2.00      131  |   -2.72 3133 |   +0.72  944 |   -3.44 1804 |  Chattanooga
2604  Ne'vaeh Buntley           =  -2.00      280  |   -0.64 2148 |   -1.36 2762 |  -19.51 2801 |  Jackson St.
2605  Laia Monclova             =  -2.00      412  |   -1.29 2610 |   -0.71 2288 |  -12.46 2477 |  Denver
2606  Sara Menendez             =  -2.00      117  |   -0.75 2238 |   -1.25 2703 |  -25.13 2989 |  Gardner-Webb
2607  Hannah Richardson         =  -2.01      154  |   -0.31 1857 |   -1.69 2902 |  -19.19 2783 |  Lipscomb
2608  Maliyah Lofton            =  -2.01      287  |   -1.44 2694 |   -0.57 2153 |   -5.72 2016 |  Mercer
2609  Kailani Lindsey           =  -2.01      233  |   -0.75 2236 |   -1.26 2708 |   -3.77 1833 |  Eastern Ky.
2610  Hana Predojevic           =  -2.01      372  |   +0.26 1338 |   -2.27 3078 |  -17.51 2707 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Ava Miller                =  -2.01      120  |   -2.58 3116 |   +0.56 1076 |   -8.35 2210 |  South Dakota
2612  Arlisha Boston            =  -2.02      125  |   -1.63 2791 |   -0.39 1985 |  -13.63 2528 |  Hampton
2613  Charlese McClendon        =  -2.02      226  |   -1.49 2727 |   -0.53 2117 |  -15.96 2642 |  Alabama St.
2614  Dalayja Hurt-Floyd        =  -2.02      186  |   -2.02 2980 |   -0.00 1631 |  -36.50 3145 |  Southern U.
2615  Adriana Blazquez          =  -2.03      373  |   -0.75 2234 |   -1.28 2717 |   -6.09 2039 |  SIUE
2616  McKayla Miller            =  -2.03      361  |   -0.97 2382 |   -1.06 2590 |  -14.18 2560 |  Lipscomb
2617  Anna Lassan               =  -2.03      147  |   -1.05 2452 |   -0.97 2517 |  -14.24 2564 |  Detroit Mercy
2618  Ralee Bare                =  -2.03      111  |   -1.85 2917 |   -0.18 1807 |  -19.49 2799 |  Radford
2619  Karson Martin             =  -2.03      444  |   -0.72 2209 |   -1.31 2735 |   -6.20 2051 |  Tennessee Tech
2620  Breasia Coit              =  -2.03      114  |   -0.88 2332 |   -1.15 2648 |  -24.17 2957 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Ava Stoller               =  -2.03      445  |   -1.42 2680 |   -0.61 2186 |  -16.99 2688 |  Eastern Ill.
2622  Kayla Stidham             =  -2.03      141  |   -1.36 2644 |   -0.68 2255 |   -6.97 2110 |  Bowling Green
2623  Rissi Smith               =  -2.04      116  |   -0.25 1785 |   -1.78 2931 |  -25.53 2998 |  Stonehill
2624  Teresa Kiewiet            =  -2.04      208  |   -1.52 2744 |   -0.52 2105 |  -14.64 2586 |  Lafayette
2625  Malohni Warren            =  -2.04      189  |   -1.02 2424 |   -1.02 2563 |  -17.23 2699 |  CSU Bakersfield
2626  Klea Kaci                 =  -2.05      184  |   -1.18 2549 |   -0.87 2438 |   -8.13 2198 |  Wichita St.
2627  Deborah Orianegbena       =  -2.05      338  |   -0.13 1682 |   -1.92 2975 |  -16.97 2686 |  South Alabama
2628  Olivia Poulivaati         =  -2.05      322  |   -1.00 2402 |   -1.06 2593 |  -11.78 2443 |  Nevada
2629  Kamryn Kitchen            =  -2.06      347  |   -0.31 1850 |   -1.75 2917 |   -6.36 2069 |  Coastal Carolina
2630  Samiya Jones              =  -2.06      179  |   -1.20 2570 |   -0.85 2421 |  -14.33 2567 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  NyAsia McKelvey           =  -2.06      280  |   -2.15 3030 |   +0.10 1524 |  -16.85 2678 |  Central Conn. St.
2632  Ryan Oldaker              =  -2.06      261  |   -1.88 2930 |   -0.18 1808 |   -9.22 2258 |  Marist
2633  Aeris Macon               =  -2.06      215  |   -1.01 2409 |   -1.05 2583 |  -23.34 2927 |  Grambling
2634  Wesleigh Fergsuon         =  -2.06      193  |   -0.52 2035 |   -1.54 2846 |  -20.49 2845 |  Mount St. Mary's
2635  Elle Snyder               =  -2.07      324  |   -2.23 3059 |   +0.16 1459 |  -10.68 2357 |  Quinnipiac
2636  Chasity Wilson            =  -2.07      204  |   -1.38 2657 |   -0.70 2268 |  -24.66 2974 |  UMES
2637  Karly Fischer             =  -2.07      263  |   -1.72 2846 |   -0.35 1946 |   -9.21 2256 |  Marist
2638  Ysabella Von Seipler      =  -2.08      183  |   -0.88 2329 |   -1.20 2672 |  -23.05 2918 |  Cal Poly
2639  Adlee Blacklock           =  -2.08      405  |   -1.06 2459 |   -1.02 2561 |  -11.12 2392 |  San Jose St.
2640  Lilly Amor                =  -2.08      329  |   +0.86  885 |   -2.94 3157 |   -2.43 1699 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Abby Eller                =  -2.08      120  |   -1.76 2877 |   -0.33 1919 |  -21.23 2865 |  Wofford
2642  Maya Zilbershlag          =  -2.08      166  |   -1.12 2505 |   -0.97 2511 |   -3.78 1839 |  Purdue
2643  Kate McGinnis             =  -2.09      211  |   -0.03 1573 |   -2.06 3015 |  -13.36 2520 |  Belmont
2644  Dasia Hyams               =  -2.09      380  |   -0.76 2242 |   -1.33 2741 |  -16.14 2654 |  Houston Christian
2645  Jenna Mishou              =  -2.09      111  |   -0.52 2032 |   -1.57 2853 |  -27.15 3043 |  Merrimack
2646  Amarah Streiff            =  -2.10      283  |   -0.74 2225 |   -1.36 2761 |  -12.73 2495 |  Colgate
2647  Ashley Childers           =  -2.10      219  |   -0.71 2201 |   -1.39 2773 |  -11.48 2426 |  Cornell
2648  Maddie Kiper              =  -2.11      118  |   -2.23 3055 |   +0.12 1490 |  -24.50 2965 |  Kent St.
2649  Saniah Tyler              =  -2.11      243  |   -2.46 3097 |   +0.35 1269 |  -13.72 2533 |  Lindenwood
2650  Azjah Reeves              =  -2.11      289  |   -0.64 2146 |   -1.47 2817 |  -17.88 2723 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  ALEX.CROUSE               =  -2.11      239  |   -1.05 2453 |   -1.06 2591 |  -10.81 2366 |  SFA
2652  Jayden Terry              =  -2.11      332  |   +0.36 1266 |   -2.47 3105 |  -18.66 2761 |  Wright St.
2653  Meioshe Mason             =  -2.11      215  |   -1.08 2478 |   -1.03 2569 |  -19.38 2792 |  Eastern Ill.
2654  Makylah Moore             =  -2.12      300  |   -0.11 1665 |   -2.00 2995 |  -20.42 2841 |  UMES
2655  Graecyn Parahi            =  -2.12      247  |   -1.40 2673 |   -0.72 2290 |  -17.78 2719 |  UC Riverside
2656  Atreonia Garner           =  -2.12      128  |   -1.73 2854 |   -0.39 1980 |  -25.76 3004 |  Little Rock
2657  Frode Flos van der Schans =  -2.14      146  |   -2.02 2981 |   -0.11 1745 |  -10.13 2317 |  FIU
2658  Maddy Rendall             =  -2.14      133  |   -0.08 1627 |   -2.06 3012 |  -14.11 2556 |  West Florida
2659  Rosalie Mercille          =  -2.14      410  |   -0.01 1559 |   -2.13 3029 |  -11.60 2432 |  Loyola Chicago
2660  Brooke Paquette           =  -2.14      369  |   -1.46 2708 |   -0.68 2257 |  -20.92 2861 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Kailee Beaudion-Foliaki   =  -2.14      216  |   -0.47 1980 |   -1.68 2893 |   -6.01 2033 |  Northeastern
2662  Selina Gutierrez          =  -2.15      108  |   -0.49 2002 |   -1.65 2885 |  -26.88 3036 |  Jackson St.
2663  Riley Stoker              =  -2.15      133  |   -0.18 1723 |   -1.97 2990 |  -13.81 2539 |  App State
2664  Joi Johnson               =  -2.15      167  |   -1.50 2730 |   -0.65 2224 |  -22.49 2905 |  Jackson St.
2665  McKenna Hoyt              =  -2.15      106  |   -1.06 2454 |   -1.10 2611 |  -19.50 2800 |  Longwood
2666  Kelyn Johnson             =  -2.16      181  |   -0.98 2386 |   -1.18 2660 |  -24.69 2976 |  Evansville
2667  Stella Allison            =  -2.16      341  |   -2.23 3057 |   +0.07 1554 |  -18.00 2728 |  Northwestern St.
2668  Erin Edmonds              =  -2.17      328  |   -1.40 2669 |   -0.77 2345 |   +0.27 1459 |  New Hampshire
2669  Laniah Davis              =  -2.18      162  |   -1.23 2584 |   -0.95 2497 |  -14.61 2584 |  NIU
2670  Madisyn Moore-Nicholson   =  -2.18      190  |   -1.40 2671 |   -0.78 2350 |  -15.27 2608 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Anna Rodgers              =  -2.18      263  |   -2.00 2970 |   -0.18 1811 |  -23.56 2935 |  Bellarmine
2672  Jawelle Daquin            =  -2.18      162  |   -2.05 2993 |   -0.14 1769 |  -28.61 3071 |  Central Mich.
2673  Payton Dunbar             =  -2.19      243  |   -0.16 1712 |   -2.03 3001 |  -10.96 2380 |  Providence
2674  Noa Lopez Tallon          =  -2.19      261  |   -1.39 2664 |   -0.80 2369 |   -8.79 2234 |  UAlbany
2675  Carley Voce               =  -2.19      116  |   -1.44 2696 |   -0.75 2314 |  -25.38 2994 |  Lafayette
2676  Jayda Maves               =  -2.19      262  |   -1.74 2855 |   -0.46 2052 |  -14.65 2588 |  North Dakota
2677  Nyodie Guerard            =  -2.19      393  |   -2.64 3123 |   +0.45 1163 |  -20.82 2856 |  Mount St. Mary's
2678  Summer Henderson          =  -2.20      108  |   -1.74 2856 |   -0.46 2055 |  -19.66 2812 |  Winthrop
2679  Simran Williams           =  -2.20      170  |   -1.31 2621 |   -0.88 2454 |  -32.26 3109 |  Morgan St.
2680  Niveya Henley             =  -2.20      233  |   -0.12 1675 |   -2.07 3020 |  -17.88 2724 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Danyelle London           =  -2.20      142  |   -1.30 2615 |   -0.90 2463 |   -1.07 1587 |  UIC
2682  Maddy Tauro               =  -2.20      106  |   -1.84 2912 |   -0.36 1953 |  -34.63 3136 |  Cal Poly
2683  Natalia Williams          =  -2.21      204  |   -0.04 1595 |   -2.16 3041 |  -12.31 2466 |  Indiana St.
2684  Riley Talbert             =  -2.21      352  |   -0.52 2022 |   -1.69 2901 |  -15.84 2634 |  Kennesaw St.
2685  Zoe Mesuch                =  -2.21      470  |   +0.47 1179 |   -2.68 3133 |   -9.02 2246 |  Navy
2686  Tylissa Henderson         =  -2.21      268  |   -0.69 2186 |   -1.52 2840 |  -22.99 2917 |  Grambling
2687  LeAire Nicks              =  -2.22      194  |   -1.76 2879 |   -0.45 2043 |  -23.89 2950 |  Norfolk St.
2688  Kylie Morris              =  -2.22      176  |   -0.98 2389 |   -1.23 2691 |  -18.28 2742 |  LIU
2689  Destiny Macharia          =  -2.22      132  |   -0.65 2153 |   -1.57 2852 |   +3.33 1200 |  Butler
2690  Ashanti Dias              =  -2.22      229  |   -0.91 2348 |   -1.30 2731 |  -19.40 2793 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Emmanuelle Broude         =  -2.22      167  |   -1.51 2733 |   -0.71 2286 |  -17.21 2698 |  Wofford
2692  Evelini Smith             =  -2.22      187  |   +0.21 1370 |   -2.44 3102 |   -7.48 2155 |  Oregon St.
2693  Nicole Willardson         =  -2.23      237  |   -1.04 2439 |   -1.19 2664 |   -7.35 2146 |  Weber St.
2694  Lily Ba                   =  -2.23      129  |   -1.57 2758 |   -0.66 2236 |  -16.87 2679 |  Wichita St.
2695  Kamora Morgan             =  -2.23      296  |   -0.73 2219 |   -1.50 2831 |  -19.96 2827 |  Morehead St.
2696  Na'Kayjah Holman          =  -2.23      122  |   -0.81 2279 |   -1.42 2789 |  -21.31 2867 |  UT Martin
2697  Tyra Robinson             =  -2.23      184  |   -1.43 2691 |   -0.80 2367 |  -11.57 2430 |  SIUE
2698  Erin Maguire              =  -2.24      243  |   -0.30 1848 |   -1.94 2982 |  -19.45 2796 |  UTRGV
2699  Missy Nuku                =  -2.24      263  |   -2.72 3131 |   +0.48 1140 |  -10.41 2338 |  Sacred Heart
2700  Mariah Reed-Jones         =  -2.24      238  |   -1.36 2648 |   -0.88 2447 |  -24.63 2972 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Tahjae Hawes              =  -2.24      204  |   -0.30 1845 |   -1.95 2985 |  -13.08 2509 |  Bethune-Cookman
2702  Peyton Olufson            =  -2.25      116  |   -0.74 2227 |   -1.50 2832 |  -10.33 2331 |  Saint Louis
2703  Dalanna Carter            =  -2.25      403  |   -0.95 2369 |   -1.30 2727 |   -8.40 2213 |  Old Dominion
2704  Iriona Gravley            =  -2.25      171  |   -1.01 2412 |   -1.24 2697 |  -22.00 2887 |  FDU
2705  Aaliyah Smith             =  -2.26      342  |   +0.00 1541 |   -2.26 3077 |  -17.25 2701 |  Northern Ariz.
2706  Genesis Harris            =  -2.26      231  |   -2.28 3065 |   +0.03 1601 |  -20.64 2850 |  Tennessee St.
2707  Maya Summerville          =  -2.26      142  |   -1.53 2748 |   -0.73 2297 |  -10.90 2375 |  Northeastern
2708  Sumayah McIntosh          =  -2.27      146  |   -2.34 3079 |   +0.07 1555 |  -24.35 2960 |  Alabama A&M
2709  Kendall Mosley            =  -2.27      137  |   -1.60 2772 |   -0.68 2252 |  -12.40 2472 |  North Texas
2710  Kimora Fagan              =  -2.27      131  |   -0.72 2217 |   -1.55 2849 |  -16.33 2662 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Leah Bullard              =  -2.28      211  |   -1.65 2804 |   -0.63 2207 |  -18.98 2779 |  Northern Ariz.
2712  Liz Udeze                 =  -2.29      151  |   -0.06 1615 |   -2.22 3061 |  -16.89 2681 |  Hawaii
2713  Evelyn Tounkara           =  -2.29      357  |   -0.82 2293 |   -1.46 2814 |  -15.43 2616 |  Saint Mary's (CA)
2714  Kennedy Horton            =  -2.29      180  |   -0.95 2372 |   -1.33 2745 |  -22.41 2899 |  UT Martin
2715  Carys Roy                 =  -2.29      242  |   -1.45 2702 |   -0.84 2400 |  -17.33 2703 |  Saint Peter's
2716  Ana Milanovic             =  -2.29      166  |   -1.61 2778 |   -0.68 2259 |   -8.34 2209 |  LMU (CA)
2717  Carla Subirats            =  -2.29      254  |   -2.62 3120 |   +0.33 1287 |   -8.20 2205 |  UMass Lowell
2718  Kyera Thornsbury          =  -2.29      310  |   -0.29 1825 |   -2.01 2997 |   -9.55 2279 |  Jacksonville St.
2719  India McMahon             =  -2.29      127  |   -1.07 2467 |   -1.23 2682 |  -18.63 2758 |  Northwestern St.
2720  Ella Averill              =  -2.30      190  |   -1.57 2760 |   -0.73 2296 |   -6.62 2084 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Ndeye Sokhna Konteye      =  -2.31      121  |   -1.66 2812 |   -0.64 2217 |  -19.05 2780 |  Bethune-Cookman
2722  Carlotta Cocuzza          =  -2.31      183  |   -1.22 2580 |   -1.09 2610 |  -11.79 2444 |  CSUN
2723  Dresha Moore              =  -2.32      314  |   -1.46 2706 |   -0.86 2428 |  -16.90 2682 |  CSU Bakersfield
2724  Jesslynn Jalomo           =  -2.32      191  |   -1.07 2469 |   -1.25 2704 |  -16.57 2668 |  UTRGV
2725  Claire Gregwer            =  -2.33      437  |   -0.75 2235 |   -1.58 2858 |   -3.92 1851 |  Purdue Fort Wayne
2726  Paris Locke               =  -2.34      268  |   -1.51 2734 |   -0.83 2396 |  -11.45 2423 |  N.C. A&T
2727  Sini Luukkonen            =  -2.34      367  |   -0.52 2028 |   -1.82 2945 |  -18.10 2733 |  Kent St.
2728  Molly Joyce               =  -2.34      348  |   -1.33 2632 |   -1.01 2547 |   -1.46 1618 |  South Dakota
2729  Nevaeh Dickman            =  -2.34      469  |   -1.26 2600 |   -1.08 2607 |  -17.24 2700 |  Eastern Ill.
2730  Charlotte Abraham         =  -2.34      403  |   -1.43 2690 |   -0.91 2475 |   -7.80 2180 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Gemma Wichmann            =  -2.35      208  |   -1.81 2902 |   -0.54 2128 |  -14.69 2592 |  Loyola Chicago
2732  Sydney Postell            =  -2.36      162  |   -1.58 2764 |   -0.78 2355 |  -22.43 2902 |  Le Moyne
2733  Shayla Cordis             =  -2.36      156  |   -1.00 2406 |   -1.36 2760 |  -23.60 2938 |  Northern Ariz.
2734  Jessica Wangolo           =  -2.36      161  |   -1.15 2528 |   -1.21 2677 |  -22.05 2890 |  Le Moyne
2735  Taylor Barner             =  -2.36      246  |   -1.11 2502 |   -1.25 2699 |  -11.33 2412 |  Providence
2736  Jameela James             =  -2.36      148  |   -1.35 2638 |   -1.02 2558 |  -11.90 2447 |  Saint Louis
2737  Lily Esparza              =  -2.36      142  |   -1.21 2573 |   -1.16 2651 |  -21.61 2872 |  Denver
2738  Avari Berry               =  -2.36      428  |   -0.68 2178 |   -1.68 2896 |  -10.82 2367 |  McNeese
2739  Laura Frances Willis      =  -2.37      251  |   -1.56 2757 |   -0.80 2371 |  -18.97 2778 |  A&M-Corpus Christi
2740  Kayla Lorenz              =  -2.37      304  |   -0.69 2184 |   -1.68 2895 |  -12.57 2483 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Emmanuelle Kaldjob        =  -2.37      192  |   -1.57 2762 |   -0.80 2366 |  -25.41 2995 |  Chicago St.
2742  Avery Kelley              =  -2.37      354  |   -0.87 2327 |   -1.50 2830 |  -19.88 2823 |  Evansville
2743  Jizelle James             =  -2.37      226  |   -2.52 3111 |   +0.15 1465 |  -20.10 2830 |  Norfolk St.
2744  Kylani Rookstool          =  -2.37      434  |   -0.13 1687 |   -2.24 3069 |  -16.14 2655 |  Utah St.
2745  Angie Smith               =  -2.38      267  |   -2.50 3105 |   +0.12 1496 |  -16.36 2663 |  Oakland
2746  Kayla Solomon             =  -2.38      352  |   -1.95 2952 |   -0.44 2025 |   -5.01 1962 |  UMass Lowell
2747  Dylan Tse                 =  -2.39      120  |   -2.15 3024 |   -0.24 1861 |  -23.23 2924 |  UC Riverside
2748  Hannah Fields             =  -2.39      323  |   -1.63 2792 |   -0.76 2329 |  -17.50 2705 |  Houston Christian
2749  Janavia Gage              =  -2.39      168  |   -2.20 3050 |   -0.19 1815 |  -11.13 2394 |  Charlotte
2750  Anna Campanelli           =  -2.40      255  |   -1.47 2710 |   -0.93 2486 |  -21.64 2873 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Mecca Alexander           =  -2.41      135  |   -1.37 2651 |   -1.04 2577 |  -26.00 3008 |  Cal Poly
2752  Meegan Fahy               =  -2.41      337  |   -0.97 2383 |   -1.44 2801 |   -4.52 1916 |  Purdue Fort Wayne
2753  Alexa Hocevar             =  -2.41      370  |   -1.20 2563 |   -1.21 2675 |   -4.59 1921 |  Cleveland St.
2754  Amaya Robinson            =  -2.42      188  |   +0.46 1186 |   -2.89 3152 |   -8.71 2229 |  Duquesne
2755  Chazlyn Dettor            =  -2.42      240  |   -0.81 2277 |   -1.61 2868 |  -18.72 2766 |  UTRGV
2756  Nalah Smith               =  -2.43      214  |   -2.06 3000 |   -0.36 1951 |  -12.77 2499 |  Brown
2757  Sophia Priestley          =  -2.43      155  |   -1.67 2816 |   -0.76 2327 |  -31.81 3105 |  Wagner
2758  Sol Depetris              =  -2.43      199  |   -0.48 1988 |   -1.95 2986 |  -11.08 2389 |  Bowling Green
2759  Ryan Davis                =  -2.44      214  |   -1.33 2633 |   -1.10 2617 |  -14.81 2594 |  Queens (NC)
2760  Jailyn Williams           =  -2.44      379  |   -1.99 2965 |   -0.45 2040 |   -6.63 2085 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Heidi Smith               =  -2.44      387  |   -1.63 2796 |   -0.80 2375 |  -15.80 2630 |  Morehead St.
2762  Candela Garcia-Escribano  =  -2.44      434  |   -2.76 3136 |   +0.32 1301 |  -16.60 2670 |  Stetson
2763  Julia Hall                =  -2.44      315  |   -1.09 2483 |   -1.35 2755 |  -10.55 2347 |  IU Indy
2764  Zoie Lofton               =  -2.44      105  |   -1.59 2770 |   -0.85 2423 |  -30.68 3088 |  Stetson
2765  Jaida Cameron             =  -2.45      210  |   -1.05 2450 |   -1.40 2779 |  -22.87 2914 |  UMES
2766  Savannah Stoker           =  -2.45      324  |   +0.62 1071 |   -3.08 3165 |  -14.83 2595 |  Utah Tech
2767  Peyton Wohlford           =  -2.45      198  |   -1.11 2500 |   -1.34 2751 |  -19.47 2797 |  Wyoming
2768  Pearson McVay             =  -2.46      124  |   -2.16 3034 |   -0.30 1899 |  -27.93 3055 |  Little Rock
2769  Zhen Verburgt             =  -2.46      299  |   -1.71 2841 |   -0.75 2306 |  -11.30 2408 |  Ball St.
2770  Kylah Silver              =  -2.47      252  |   -2.51 3109 |   +0.04 1581 |  -10.04 2311 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Aaliyah Gayles            =  -2.47      322  |   -0.62 2120 |   -1.85 2955 |  -19.43 2794 |  Utah St.
2772  Hedda Hakanson            =  -2.47      135  |   -1.52 2747 |   -0.94 2492 |  -11.06 2387 |  UMass Lowell
2773  Imani Warren              =  -2.47      320  |   -1.70 2837 |   -0.77 2335 |   -4.37 1896 |  UTEP
2774  Kaitlyn Adams             =  -2.47      277  |   -1.71 2842 |   -0.76 2325 |  -33.39 3120 |  Texas Southern
2775  Jayla Koser               =  -2.49      344  |   -2.15 3025 |   -0.34 1936 |  -22.79 2913 |  Mount St. Mary's
2776  Laura Vera Ramirez        =  -2.49      385  |   -1.32 2622 |   -1.18 2659 |  -12.15 2459 |  New Haven
2777  Ane Valle                 =  -2.50      332  |   -2.48 3102 |   -0.02 1648 |  -10.11 2315 |  FDU
2778  Yasmeen Brightwell        =  -2.50      158  |   -0.75 2231 |   -1.75 2918 |  -23.76 2944 |  Presbyterian
2779  Avery Simmons             =  -2.50      134  |   -1.06 2463 |   -1.44 2799 |  -17.73 2717 |  Loyola Maryland
2780  Jayci Allen               =  -2.50      388  |   -1.20 2572 |   -1.30 2726 |   -8.21 2206 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Cadence Dykstra           =  -2.51      277  |   -2.43 3091 |   -0.08 1714 |  -14.54 2579 |  Lindenwood
2782  Summer Davis              =  -2.51      315  |   -1.80 2895 |   -0.72 2291 |  -23.64 2940 |  Central Mich.
2783  Teniesha Clarke           =  -2.52      219  |   -1.04 2441 |   -1.48 2823 |  -15.30 2609 |  Akron
2784  Bojana Radnjic            =  -2.52      261  |   -2.23 3056 |   -0.29 1891 |   -6.17 2046 |  Idaho St.
2785  Kamryn Wilson             =  -2.52      316  |   -0.93 2354 |   -1.59 2859 |   -7.75 2178 |  Lamar University
2786  Natiah Nelson             =  -2.52      248  |   -1.65 2805 |   -0.87 2440 |   -7.17 2129 |  Toledo
2787  Armanda Sindalawa         =  -2.52      286  |   -1.79 2890 |   -0.74 2301 |   -7.28 2140 |  UTEP
2788  London Harris             =  -2.52      167  |   -1.47 2711 |   -1.05 2581 |  -17.62 2713 |  North Dakota
2789  Venla Ulander             =  -2.53      249  |   -2.03 2984 |   -0.51 2097 |  -10.83 2368 |  North Ala.
2790  Mia Jordan                =  -2.54      212  |   -1.93 2948 |   -0.61 2177 |  -11.39 2419 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Marley Jeffers            =  -2.55      259  |   -2.92 3145 |   +0.38 1239 |  -25.77 3005 |  UMES
2792  Celina Vilcinskas         =  -2.55      220  |   -2.17 3037 |   -0.38 1966 |  -27.39 3047 |  Charleston So.
2793  Lily Espelet              =  -2.55      347  |   -0.49 1997 |   -2.06 3013 |  -15.09 2603 |  UT Martin
2794  Taylor Swanson            =  -2.55      221  |   -2.63 3122 |   +0.08 1540 |  -20.26 2833 |  UC Riverside
2795  Aaliyah Grant             =  -2.55      256  |   -1.86 2925 |   -0.69 2266 |  -26.29 3020 |  N.C. Central
2796  Allia von Schlegell       =  -2.56      441  |   -0.66 2158 |   -1.90 2971 |  -10.63 2352 |  Valparaiso
2797  CC Quigley                =  -2.56      123  |   -2.18 3040 |   -0.38 1967 |  -21.65 2874 |  Lipscomb
2798  Kensley Feltner           =  -2.56      450  |   -0.49 1998 |   -2.07 3019 |  -17.57 2710 |  Morehead St.
2799  Kailee Bransford          =  -2.56      169  |   -1.69 2832 |   -0.87 2435 |  -19.29 2788 |  Akron
2800  Yasmine Djibril           =  -2.57      317  |   -2.05 2994 |   -0.52 2106 |  -11.00 2384 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Amaris Timmons            =  -2.57      123  |   -1.56 2756 |   -1.00 2539 |  -14.13 2558 |  Purdue Fort Wayne
2802  Tyler Jones               =  -2.57      272  |   -1.13 2516 |   -1.43 2798 |  -21.15 2864 |  UT Martin
2803  Kalise Hill               =  -2.57      278  |   -0.48 1986 |   -2.09 3021 |  -22.78 2911 |  UMES
2804  Lina Fimbo                =  -2.57      318  |   -1.17 2545 |   -1.40 2777 |  -19.60 2807 |  UTRGV
2805  Maddison Krug             =  -2.57      161  |   -1.46 2704 |   -1.11 2625 |  -20.28 2834 |  Lafayette
2806  Anise Geiger              =  -2.57      188  |   -0.07 1619 |   -2.50 3110 |  -34.21 3131 |  Delaware St.
2807  Chelsea Dike              =  -2.57      114  |   -1.72 2845 |   -0.86 2425 |  -16.94 2685 |  East Carolina
2808  Teyahna Bond              =  -2.57      211  |   -1.23 2586 |   -1.35 2753 |  -16.00 2646 |  Hawaii
2809  Jordyn Coleman            =  -2.58      119  |   -1.38 2659 |   -1.20 2670 |  -20.56 2847 |  Delaware
2810  Tia Bryant                =  -2.59      160  |   -1.49 2724 |   -1.10 2616 |  -32.56 3113 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Kayten Donley             =  -2.59      450  |   -0.41 1932 |   -2.18 3048 |  -14.56 2580 |  Oral Roberts
2812  Sydney Piekny             =  -2.59      231  |   -0.79 2263 |   -1.80 2940 |  -17.11 2695 |  North Dakota
2813  Nandinkhusel Nyamjav      =  -2.61      352  |   +0.37 1263 |   -2.97 3161 |  -18.67 2762 |  Tennessee St.
2814  Sumer Lee                 =  -2.61      254  |   -1.78 2887 |   -0.82 2394 |  -18.77 2770 |  Cal Poly
2815  Tyra Taylor               =  -2.61      282  |   -1.20 2569 |   -1.41 2784 |  -18.39 2743 |  Ark.-Pine Bluff
2816  Delora Pricop             =  -2.61      117  |   -0.67 2169 |   -1.94 2980 |  -34.68 3137 |  Northwestern St.
2817  Zala Srot                 =  -2.61      256  |   -1.36 2646 |   -1.25 2701 |   -8.91 2238 |  Fordham
2818  Laia Izquierdo Altimira   =  -2.61      233  |   -2.19 3043 |   -0.43 2017 |  -10.35 2332 |  Manhattan
2819  Remy Hearn                =  -2.62      195  |   -1.74 2863 |   -0.87 2445 |  -26.70 3032 |  Houston Christian
2820  Kellyn Hunter             =  -2.62      185  |   -1.40 2668 |   -1.22 2681 |  -25.31 2992 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Arene Iyekekpolor         =  -2.62      160  |   -1.01 2418 |   -1.61 2867 |  -37.03 3150 |  Alcorn
2822  Cristen Carter            =  -2.63      273  |   -1.78 2883 |   -0.85 2420 |  -20.88 2858 |  Penn St.
2823  London Harvey             =  -2.63      224  |   -1.51 2738 |   -1.11 2624 |  -11.67 2438 |  Longwood
2824  Teagan Colvin             =  -2.63      377  |   -1.21 2576 |   -1.42 2787 |  -20.69 2852 |  Portland St.
2825  Dariasia Pitts            =  -2.63      246  |   -1.86 2923 |   -0.77 2342 |  -17.96 2726 |  UNC Asheville
2826  Taylor Johnson            =  -2.63      149  |   -1.67 2813 |   -0.97 2512 |  -28.02 3058 |  Central Mich.
2827  Sidney Smith              =  -2.63      179  |   -0.50 2010 |   -2.13 3030 |  -11.58 2431 |  Elon
2828  Kate Donovan              =  -2.64      229  |   -1.61 2780 |   -1.03 2567 |   -5.06 1967 |  NJIT
2829  Kenedie Haruna            =  -2.64      243  |   -1.09 2486 |   -1.55 2850 |  -19.91 2825 |  Niagara
2830  Alexa Washington          =  -2.65      302  |   -2.09 3003 |   -0.56 2143 |   -9.89 2298 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Kayla Hopson              =  -2.65      302  |   -1.23 2590 |   -1.42 2786 |  -12.94 2506 |  Quinnipiac
2832  Tove Caesar               =  -2.65      313  |   -0.61 2118 |   -2.04 3008 |  -17.79 2720 |  Houston Christian
2833  Layke Fields              =  -2.66      170  |   -2.93 3148 |   +0.28 1338 |  -13.05 2507 |  Mercyhurst
2834  Deniya Thornton           =  -2.66      249  |   -2.40 3086 |   -0.27 1879 |  -35.41 3140 |  Southern U.
2835  Peyton Dincher            =  -2.67      133  |   -1.65 2806 |   -1.01 2557 |  -27.55 3051 |  Le Moyne
2836  Olivia Hilliard           =  -2.68      226  |   -1.68 2820 |   -1.00 2536 |   -8.70 2228 |  East Carolina
2837  Avery Blue                =  -2.68      145  |   -2.09 3004 |   -0.59 2164 |  -36.72 3149 |  Wagner
2838  Alexis Davis              =  -2.68      278  |   -1.71 2840 |   -0.97 2513 |  -21.86 2883 |  Norfolk St.
2839  Anistan Leu               =  -2.68      218  |   -2.18 3042 |   -0.50 2092 |  -18.73 2767 |  Omaha
2840  Claudia Marina Gonzalez   =  -2.69      247  |   -1.42 2681 |   -1.26 2712 |  -23.44 2930 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Jolie Mantz               =  -2.69      238  |   -2.34 3075 |   -0.35 1941 |  -19.66 2811 |  South Alabama
2842  Madeline Gibbs            =  -2.69      185  |   -1.51 2736 |   -1.18 2657 |   -3.93 1854 |  Eastern Wash.
2843  Amaya Shaw                =  -2.69      287  |   -1.48 2721 |   -1.21 2673 |  -18.05 2731 |  UNC Asheville
2844  Kyori Lloyd               =  -2.69      131  |   -1.93 2946 |   -0.76 2323 |  -25.54 2999 |  UC Riverside
2845  Kara Bartels              =  -2.69      235  |   -2.34 3077 |   -0.35 1943 |  -26.20 3016 |  Central Mich.
2846  Breayah Jefferson         =  -2.69      163  |   -1.44 2697 |   -1.25 2702 |  -29.91 3083 |  Morehead St.
2847  Safiyah Sugapong          =  -2.69      105  |   -1.99 2969 |   -0.70 2276 |  -25.69 3002 |  Denver
2848  Isys Dunphy               =  -2.70      139  |   -1.57 2759 |   -1.13 2633 |  -24.80 2981 |  Central Conn. St.
2849  Savannah Rowland          =  -2.70      171  |   -1.95 2950 |   -0.76 2317 |  -33.31 3119 |  Bellarmine
2850  Mariah Hardy              =  -2.70      220  |   -1.70 2835 |   -1.00 2540 |  -10.31 2329 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Maya Anderson             =  -2.71      261  |   -1.81 2900 |   -0.90 2465 |  -12.12 2457 |  Detroit Mercy
2852  Kyleigh Brown             =  -2.71      393  |   -0.29 1823 |   -2.42 3098 |  -20.37 2839 |  Portland St.
2853  Julia Webster             =  -2.71      283  |   -1.75 2866 |   -0.96 2508 |  -23.89 2951 |  Stonehill
2854  Shun'teria Anumele        =  -2.71      144  |   -1.79 2892 |   -0.92 2484 |  -29.30 3076 |  Alabama A&M
2855  Taziya Harris             =  -2.72      194  |   -1.40 2670 |   -1.32 2738 |  -26.28 3019 |  Alabama A&M
2856  Ruzgar Christina Boyle    =  -2.72      156  |   -2.17 3036 |   -0.55 2136 |  -14.32 2566 |  Manhattan
2857  Lihi Azouri               =  -2.73      211  |   -0.45 1973 |   -2.28 3080 |  -19.22 2785 |  Saint Mary's (CA)
2858  Leah Middleton            =  -2.73      442  |   -1.03 2427 |   -1.70 2907 |  -10.32 2330 |  NIU
2859  Grace Okih                =  -2.73      177  |   -1.04 2442 |   -1.69 2898 |  -26.44 3024 |  Wright St.
2860  Corynne Hauser            =  -2.73      156  |   -0.96 2373 |   -1.77 2927 |  -18.62 2757 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Bella Edwards             =  -2.73      115  |   -0.99 2396 |   -1.74 2916 |  -20.43 2842 |  Kansas City
2862  Tre'Miyah Berry           =  -2.73      186  |   -1.79 2893 |   -0.94 2490 |  -20.30 2836 |  UNC Asheville
2863  Aaliyah Broadus           =  -2.74      175  |   -1.67 2817 |   -1.07 2601 |  -10.66 2354 |  Wichita St.
2864  London Gamble             =  -2.75      251  |   -1.95 2953 |   -0.80 2372 |  -19.62 2809 |  UC Riverside
2865  Aaliyah Baldwin           =  -2.75      350  |   -2.02 2978 |   -0.73 2299 |  -17.99 2727 |  Georgia St.
2866  Maria Kealy               =  -2.76      274  |   -0.36 1905 |   -2.39 3096 |  -13.17 2511 |  Quinnipiac
2867  Lakresha Edwards          =  -2.76      410  |   -1.89 2934 |   -0.87 2437 |   -3.22 1785 |  Fordham
2868  Madison Bush-Lewis        =  -2.76      382  |   -3.38 3178 |   +0.62 1034 |   -8.92 2239 |  Winthrop
2869  Liana Salamone            =  -2.77      343  |   -1.69 2833 |   -1.08 2606 |  -16.99 2687 |  Central Conn. St.
2870  Shaniyah McCarthy         =  -2.78      152  |   -0.59 2100 |   -2.19 3054 |  -27.32 3045 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Raven LeXander            =  -2.79      183  |   -1.99 2967 |   -0.80 2368 |  -22.04 2889 |  Stetson
2872  Jahzara Leamon            =  -2.79      157  |   -1.79 2888 |   -1.00 2543 |  -34.50 3134 |  Morgan St.
2873  Ana Zesati                =  -2.79      201  |   -1.16 2537 |   -1.63 2871 |  -14.53 2578 |  Manhattan
2874  Naima Diawara             =  -2.80      309  |   -1.21 2574 |   -1.60 2861 |   -9.92 2302 |  Detroit Mercy
2875  Kaelyn Flowers            =  -2.81      360  |   -0.69 2183 |   -2.12 3026 |  -15.66 2627 |  Kennesaw St.
2876  Sydney Pettis             =  -2.81      120  |   -1.75 2867 |   -1.06 2594 |  -41.92 3173 |  Texas Southern
2877  Anaja Hall                =  -2.81      118  |   -2.11 3007 |   -0.70 2278 |  -47.29 3183 |  Southern U.
2878  Krystal Haddock           =  -2.82      227  |   -2.07 3001 |   -0.75 2315 |  -22.31 2897 |  Presbyterian
2879  Mercy Lasu                =  -2.82      145  |   -1.69 2829 |   -1.13 2634 |  -33.99 3128 |  Morgan St.
2880  Olivia Smith              =  -2.82      457  |   -0.62 2127 |   -2.19 3056 |  -16.06 2651 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Neta Mayshar              =  -2.82      138  |   -1.52 2743 |   -1.30 2730 |  -10.77 2360 |  Vermont
2882  Grace Lanier              =  -2.82      425  |   -0.97 2381 |   -1.85 2954 |  -16.74 2675 |  Georgia St.
2883  Alexiz Graise             =  -2.82      114  |   -2.04 2989 |   -0.78 2354 |  -35.04 3138 |  Morgan St.
2884  Riley Rismiller           =  -2.83      258  |   -1.06 2462 |   -1.77 2924 |  -22.16 2894 |  Kent St.
2885  Jadaya Branch             =  -2.84      367  |   -1.16 2533 |   -1.68 2894 |  -23.83 2947 |  LSU New Orleans
2886  Kailani Merrell           =  -2.85      157  |   -2.00 2974 |   -0.84 2406 |  -10.02 2310 |  George Mason
2887  Kambili Nelson            =  -2.85      169  |   -1.51 2735 |   -1.34 2746 |  -27.91 3054 |  Mississippi Val.
2888  Jasmine Felton            =  -2.85      459  |   -0.84 2306 |   -2.01 2996 |  -16.77 2676 |  Campbell
2889  Jamaria Freeman           =  -2.85      356  |   -2.50 3103 |   -0.35 1945 |  -15.66 2626 |  UNC Asheville
2890  Ebony Taylor-Smith        =  -2.85      269  |   -0.62 2121 |   -2.23 3066 |  -19.90 2824 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Alexis Swillis            =  -2.85      363  |   -1.25 2598 |   -1.60 2863 |  -12.35 2468 |  Nevada
2892  Aloni Oliver              =  -2.86      159  |   -0.64 2139 |   -2.22 3063 |  -24.61 2970 |  CSU Bakersfield
2893  Myla Benton               =  -2.86      205  |   -1.08 2474 |   -1.79 2933 |   -9.92 2301 |  Temple
2894  Lillian Merow             =  -2.87      145  |   -0.64 2141 |   -2.23 3065 |  -30.59 3087 |  Southeastern La.
2895  Mireia Mustaros           =  -2.87      362  |   -1.52 2746 |   -1.35 2754 |  -23.73 2943 |  Evansville
2896  Sophia Georgiades         =  -2.88      371  |   -1.36 2649 |   -1.52 2838 |   -9.03 2247 |  Boston U.
2897  Kayla Lindsey             =  -2.88      284  |   -2.13 3017 |   -0.76 2318 |  -15.47 2618 |  ULM
2898  Tocarra Johnson           =  -2.89      146  |   -2.05 2995 |   -0.84 2404 |  -16.69 2673 |  Winthrop
2899  Amber Howard              =  -2.89      255  |   -1.30 2612 |   -1.59 2860 |  -23.17 2922 |  Coppin St.
2900  Oliwia Pelka              =  -2.89      302  |   -1.03 2432 |   -1.86 2960 |  -15.74 2628 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Maryan Eniafe             =  -2.89      120  |   -1.50 2729 |   -1.39 2776 |  -21.72 2876 |  Colgate
2902  Aliza Murray              =  -2.91      190  |   -2.45 3096 |   -0.46 2049 |  -26.83 3034 |  UMES
2903  Anja Bukvic               =  -2.91      171  |   -1.06 2458 |   -1.85 2953 |  -10.54 2346 |  Northeastern
2904  Dallas Pierce             =  -2.91      106  |   -1.93 2945 |   -0.98 2523 |  -33.40 3121 |  Delaware St.
2905  Taylor Donaldson          =  -2.91      347  |   -0.81 2280 |   -2.10 3024 |  -18.27 2741 |  Wyoming
2906  Emilie Sorensen           =  -2.91      383  |   -1.96 2956 |   -0.95 2495 |  -11.16 2398 |  NIU
2907  Fleur Gamal               =  -2.92      224  |   -1.97 2957 |   -0.95 2498 |  -17.33 2702 |  Colgate
2908  Ella Pelletier            =  -2.92      378  |   -1.21 2577 |   -1.71 2909 |  -21.96 2885 |  Stonehill
2909  Amanda Ajobiewe           =  -2.92      343  |   -1.48 2715 |   -1.44 2805 |   -2.71 1732 |  Georgetown
2910  Londyn Walker             =  -2.93      276  |   -2.50 3106 |   -0.43 2014 |  -17.14 2697 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kate Allard               =  -2.93      406  |   -0.30 1844 |   -2.63 3126 |   -8.18 2203 |  Boston U.
2912  Hailey Buckman            =  -2.93      376  |   -0.87 2324 |   -2.07 3018 |  -20.53 2846 |  Southeast Mo. St.
2913  Kristen Kelly             =  -2.94      412  |   -1.49 2726 |   -1.45 2809 |  -22.04 2888 |  Merrimack
2914  Erin Henry                =  -2.95      314  |   -2.16 3031 |   -0.80 2365 |  -16.27 2661 |  ULM
2915  Gianna Ericksen           =  -2.96      253  |   -1.72 2843 |   -1.24 2695 |  -29.73 3080 |  LSU New Orleans
2916  Nyah Hardy                =  -2.96      167  |   -1.97 2958 |   -0.99 2527 |  -24.58 2967 |  Eastern Ill.
2917  Morgan Boyd               =  -2.96      166  |   -0.25 1784 |   -2.70 3137 |  -21.95 2884 |  McNeese
2918  Dru Carlton               =  -2.96      348  |   +0.22 1364 |   -3.18 3171 |  -26.45 3027 |  Morgan St.
2919  Caroline Eaglin           =  -2.96      225  |   -2.06 2998 |   -0.90 2468 |  -26.45 3026 |  Northern Ky.
2920  Da'Naya Ross              =  -2.96      389  |   -0.04 1594 |   -2.92 3154 |  -24.36 2961 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Indiya Bowen              =  -2.97      369  |   -1.14 2524 |   -1.82 2948 |  -17.52 2708 |  Ark.-Pine Bluff
2922  Kendal Moxey              =  -2.97      311  |   -0.59 2092 |   -2.39 3095 |  -19.74 2817 |  Le Moyne
2923  Raegan Starks             =  -2.98      318  |   -1.44 2699 |   -1.54 2845 |  -18.57 2753 |  Tennessee St.
2924  Mikayla Taborn            =  -2.98      188  |   -2.22 3053 |   -0.76 2320 |  -22.37 2898 |  Campbell
2925  Mariah Jones              =  -2.98      183  |   -1.11 2497 |   -1.88 2964 |  -31.74 3103 |  Delaware St.
2926  Keanna Coburn             =  -2.98      176  |   -1.69 2830 |   -1.30 2725 |  -28.56 3070 |  Mississippi Val.
2927  Dekyra Mitchell           =  -3.00      190  |   -1.18 2548 |   -1.82 2946 |  -39.91 3168 |  Alcorn
2928  Braelynn Barnett          =  -3.00      140  |   -1.78 2885 |   -1.22 2678 |  -12.74 2497 |  San Diego
2929  Ashley Buragas            =  -3.00      310  |   -2.04 2990 |   -0.95 2500 |  -18.94 2777 |  Le Moyne
2930  Savannah Davis            =  -3.00      413  |   -0.42 1950 |   -2.58 3119 |   -8.46 2215 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Lanae Riley               =  -3.01      362  |   -0.32 1858 |   -2.69 3135 |  -20.80 2854 |  Morehead St.
2932  Kyla Hayes                =  -3.02      285  |   -0.54 2050 |   -2.47 3106 |   -4.76 1939 |  St. Bonaventure
2933  Mireia Jurado             =  -3.02      259  |   -1.09 2481 |   -1.93 2977 |  -15.25 2607 |  Loyola Chicago
2934  Simone Lewis              =  -3.02      178  |   -2.53 3114 |   -0.50 2085 |  -18.03 2730 |  Holy Cross
2935  Alecia Doyle              =  -3.03      268  |   -2.13 3016 |   -0.91 2472 |  -12.52 2481 |  NIU
2936  Lila Posthuma             =  -3.04      298  |   -0.88 2337 |   -2.16 3039 |   -9.82 2291 |  Bradley
2937  Nikki Stanic              =  -3.05      227  |   -1.17 2543 |   -1.88 2963 |  -17.58 2711 |  Houston Christian
2938  Carlota Rey Martinez      =  -3.05      171  |   -1.93 2947 |   -1.12 2628 |  -15.03 2602 |  Bradley
2939  Kendall Dykstra           =  -3.05      235  |   -0.82 2294 |   -2.23 3064 |  -19.30 2789 |  Utah Tech
2940  Giselle Dogan             =  -3.06      145  |   -1.18 2550 |   -1.88 2968 |  -19.53 2802 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Camryn Golston            =  -3.07      360  |   -0.57 2077 |   -2.50 3108 |  -19.45 2795 |  South Alabama
2942  Julieta Ceja              =  -3.07      449  |   -3.17 3164 |   +0.10 1521 |  -17.52 2709 |  South Alabama
2943  Selenay Tanik             =  -3.08      354  |   -0.87 2325 |   -2.21 3059 |  -23.24 2925 |  Charleston So.
2944  Noemi Arvai               =  -3.08      297  |   -1.66 2809 |   -1.42 2790 |  -22.42 2901 |  Long Beach St.
2945  Sara Basaran              =  -3.09      326  |   -1.31 2620 |   -1.78 2929 |  -24.88 2983 |  Northern Ky.
2946  Elena Bertrand            =  -3.10      206  |   -2.40 3087 |   -0.70 2270 |  -18.20 2738 |  Lipscomb
2947  Solene Jackson            =  -3.11      177  |   -2.04 2988 |   -1.06 2597 |  -16.60 2672 |  Jacksonville St.
2948  Merit Innocent            =  -3.11      349  |   -1.04 2444 |   -2.06 3017 |  -26.86 3035 |  Morgan St.
2949  Yazmin Edwards            =  -3.11      174  |   -2.71 3130 |   -0.39 1986 |  -13.49 2523 |  UMass Lowell
2950  Abby Price                =  -3.12      249  |   -1.70 2836 |   -1.42 2793 |  -19.87 2822 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Kayla Martin              =  -3.13      294  |   -2.61 3118 |   -0.52 2108 |  -23.45 2931 |  Gardner-Webb
2952  Nisaa Muhammad            =  -3.14      214  |   -2.67 3127 |   -0.46 2059 |  -10.89 2373 |  UT Arlington
2953  Mazzy O'Brien             =  -3.14      233  |   -1.99 2968 |   -1.15 2646 |  -24.72 2977 |  Chicago St.
2954  Molly Masingale           =  -3.14      287  |   -1.74 2861 |   -1.40 2781 |  -14.10 2554 |  Wofford
2955  Keelie Kronberger         =  -3.15      289  |   -1.01 2419 |   -2.13 3032 |  -17.50 2706 |  Oral Roberts
2956  Mya Mayberry              =  -3.15      144  |   -1.35 2642 |   -1.79 2936 |  -21.47 2870 |  North Florida
2957  Eryn McKinzie             =  -3.15      289  |   -1.68 2827 |   -1.47 2819 |  -24.19 2958 |  Southeastern La.
2958  Paula Acin                =  -3.16      168  |   -2.99 3154 |   -0.17 1791 |  -11.62 2435 |  FIU
2959  Megan Sias                =  -3.16      304  |   -1.04 2440 |   -2.12 3028 |  -26.63 3030 |  Stonehill
2960  Yar Manyiel               =  -3.16      179  |   -2.66 3126 |   -0.51 2096 |  -24.14 2954 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Eli Clark                 =  -3.17      368  |   -1.75 2872 |   -1.41 2785 |  -18.62 2756 |  Le Moyne
2962  Stella Sgro               =  -3.18      151  |   -2.12 3013 |   -1.05 2585 |  -38.33 3161 |  Wagner
2963  Kaylynn Janes             =  -3.18      191  |   -2.99 3153 |   -0.20 1823 |  -19.81 2820 |  UNI
2964  Dylande Innocent          =  -3.18      159  |   -0.94 2366 |   -2.24 3068 |  -25.95 3006 |  Presbyterian
2965  Laura Ring                =  -3.20      288  |   -1.19 2555 |   -2.01 2998 |  -10.04 2312 |  Manhattan
2966  Aretha Linger             =  -3.20      309  |   -1.56 2753 |   -1.64 2879 |  -20.63 2849 |  Presbyterian
2967  Shania Nichols            =  -3.20      182  |   -1.40 2666 |   -1.80 2941 |  -18.64 2760 |  Kennesaw St.
2968  Maya McCorkle             =  -3.21      371  |   -2.39 3084 |   -0.82 2392 |  -26.89 3037 |  Delaware St.
2969  Olivia Vick               =  -3.21      207  |   -0.04 1589 |   -3.17 3170 |  -24.59 2968 |  Merrimack
2970  Kayla Sullivan            =  -3.21      152  |   -1.57 2761 |   -1.64 2878 |  -23.73 2942 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Daniella Matus            =  -3.22      165  |   -1.19 2562 |   -2.03 3003 |  -17.90 2725 |  Delaware
2972  Breana Delaney            =  -3.23      305  |   -2.04 2985 |   -1.19 2665 |  -24.42 2963 |  Stonehill
2973  Ella Wedin                =  -3.25      204  |   -1.79 2891 |   -1.46 2810 |  -22.48 2904 |  Saint Mary's (CA)
2974  Nicora Patrick            =  -3.25      164  |   -1.85 2918 |   -1.41 2783 |  -23.88 2949 |  Central Conn. St.
2975  Olivia Alvarez            =  -3.26      422  |   -2.00 2971 |   -1.26 2709 |  -13.79 2537 |  Maine
2976  MADDIE.PENNEY             =  -3.26      325  |   -1.86 2924 |   -1.41 2782 |  -18.41 2745 |  UT Martin
2977  JADORE.HAYES.HAYES        =  -3.27      319  |   -1.08 2475 |   -2.19 3052 |  -14.72 2593 |  South Carolina St.
2978  Lena Most                 =  -3.28      135  |   -0.90 2341 |   -2.39 3093 |  -28.33 3063 |  Cal Poly
2979  Natalie Barnes            =  -3.30      265  |   -1.49 2725 |   -1.81 2944 |  -16.13 2653 |  Samford
2980  Aliyah Collins            =  -3.30      361  |   -1.02 2425 |   -2.28 3084 |  -21.83 2882 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Phoena Dadson             =  -3.31      137  |   -1.84 2913 |   -1.47 2818 |  -32.08 3108 |  Stonehill
2982  Iva Medugorac             =  -3.31      367  |   -1.82 2905 |   -1.50 2828 |  -24.05 2953 |  Charleston So.
2983  Naiya Carney              =  -3.31      248  |   -3.22 3169 |   -0.09 1727 |  -22.93 2916 |  A&M-Corpus Christi
2984  Janiya Murphy             =  -3.32      181  |   -1.88 2932 |   -1.44 2800 |  -34.13 3129 |  Prairie View
2985  Zaria Hurston             =  -3.32      246  |   -2.22 3052 |   -1.10 2612 |  -38.95 3165 |  Southern U.
2986  Ebere Egbirika            =  -3.32      216  |   -1.67 2818 |   -1.65 2884 |  -24.62 2971 |  Saint Peter's
2987  Talia Harris              =  -3.33      342  |   -1.15 2531 |   -2.18 3044 |  -22.15 2893 |  Kent St.
2988  Kendal Robinson           =  -3.34      212  |   -1.46 2705 |   -1.88 2965 |  -10.35 2334 |  Wichita St.
2989  Karmen McDuffie           =  -3.34      106  |   -1.77 2881 |   -1.57 2854 |  -40.16 3169 |  Mount St. Mary's
2990  Ava Sollenne              =  -3.34      212  |   -0.91 2350 |   -2.43 3101 |  -15.85 2635 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Kenadi Banks              =  -3.36      138  |   -1.40 2672 |   -1.96 2987 |  -42.86 3175 |  N.C. Central
2992  Clara Glad                =  -3.37      442  |   -2.00 2973 |   -1.37 2767 |  -19.24 2786 |  Eastern Ill.
2993  Emma Dasovich             =  -3.39      268  |   -1.63 2790 |   -1.76 2923 |  -24.16 2956 |  Northern Ariz.
2994  Praise Matthews           =  -3.40      147  |   -2.38 3083 |   -1.01 2556 |  -28.54 3067 |  Le Moyne
2995  Briana Young              =  -3.41      220  |   -1.87 2929 |   -1.54 2844 |  -15.38 2613 |  Buffalo
2996  Laynee Torres-Kahapea     =  -3.41      345  |   -1.38 2660 |   -2.03 3002 |  -21.79 2879 |  Portland St.
2997  Corniya Clay              =  -3.42      253  |   -1.71 2839 |   -1.71 2910 |  -14.84 2596 |  Canisius
2998  Bailey Burns              =  -3.42      190  |   -2.41 3088 |   -1.01 2549 |  -43.59 3180 |  Texas Southern
2999  Natalie Huff              =  -3.42      315  |   -1.28 2606 |   -2.15 3035 |  -23.20 2923 |  Southeastern La.
3000  Kennedy Coles             =  -3.43      188  |   -1.86 2927 |   -1.57 2851 |  -28.38 3066 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Tanavia Turpin            =  -3.45      348  |   -2.58 3117 |   -0.87 2436 |  -15.37 2612 |  New Haven
3002  Chloe Sisco               =  -3.45      230  |   -2.22 3054 |   -1.23 2686 |  -26.23 3017 |  Chicago St.
3003  Ahmani Klabunde           =  -3.46      271  |   -0.76 2241 |   -2.71 3139 |  -14.53 2577 |  Queens (NC)
3004  Nyaluak Dak               =  -3.50      194  |   -1.24 2594 |   -2.26 3076 |  -22.60 2907 |  Omaha
3005  Olivia Austin             =  -3.50      303  |   -3.12 3160 |   -0.38 1972 |  -12.66 2489 |  Dartmouth
3006  Mimi Lazarevic            =  -3.51      155  |   -0.28 1816 |   -3.23 3174 |  -25.72 3003 |  UT Martin
3007  Rylan Buschell            =  -3.51      257  |   -2.95 3151 |   -0.56 2145 |  -28.54 3068 |  Central Mich.
3008  Annika Corcoran           =  -3.52      193  |   -2.75 3135 |   -0.77 2343 |  -13.74 2534 |  Cleveland St.
3009  Nahia Esnaola             =  -3.53      193  |   -1.70 2834 |   -1.83 2949 |  -36.52 3147 |  Wagner
3010  Maren McKenna             =  -3.54      119  |   -2.18 3039 |   -1.36 2764 |  -21.80 2881 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Zoe Newland               =  -3.54      320  |   -1.90 2939 |   -1.64 2880 |  -22.24 2895 |  Southeast Mo. St.
3012  Ava Smith                 =  -3.55      303  |   -1.74 2858 |   -1.81 2942 |  -17.59 2712 |  Utah Tech
3013  Marianah Achol            =  -3.56      266  |   -1.90 2938 |   -1.66 2887 |  -37.52 3155 |  Texas Southern
3014  Haley Poser               =  -3.56      315  |   -1.38 2656 |   -2.18 3045 |  -16.82 2677 |  Lafayette
3015  Asia Keels                =  -3.57      365  |   -2.15 3027 |   -1.42 2791 |  -23.51 2932 |  Norfolk St.
3016  Izabella Asp              =  -3.57      174  |   -0.95 2368 |   -2.62 3124 |  -14.69 2591 |  UMass Lowell
3017  Cassidy Gladney           =  -3.58      281  |   -1.60 2775 |   -1.98 2991 |  -22.92 2915 |  Jackson St.
3018  Sophie Chard Peloquin     =  -3.58      126  |   -0.86 2319 |   -2.72 3141 |  -31.98 3107 |  UT Martin
3019  Danaeja Romero- Ah Sam    =  -3.59      286  |   -1.33 2631 |   -2.26 3074 |  -24.56 2966 |  Georgia St.
3020  Jade Brown                =  -3.59      245  |   -3.27 3172 |   -0.31 1908 |  -19.66 2813 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Katarina Veljovic         =  -3.60      274  |   -1.95 2954 |   -1.65 2881 |  -26.70 3031 |  Niagara
3022  Sierra Chambers           =  -3.60      416  |   -1.82 2906 |   -1.78 2932 |  -11.25 2405 |  Nevada
3023  Cadence Johnson           =  -3.60      159  |   -2.44 3094 |   -1.16 2652 |  -21.72 2875 |  UAlbany
3024  Amy Pateman               =  -3.61      124  |   -1.74 2862 |   -1.86 2962 |  -30.86 3089 |  UC Riverside
3025  Michaela Bogans           =  -3.62      327  |   -3.17 3165 |   -0.45 2036 |  -34.34 3133 |  Texas Southern
3026  Payton Miller             =  -3.62      357  |   -2.12 3011 |   -1.50 2829 |  -19.12 2782 |  Northwestern St.
3027  Kristen Johnson           =  -3.62      236  |   -1.56 2755 |   -2.06 3014 |  -22.69 2910 |  Florida A&M
3028  Janessa Williams          =  -3.63      342  |   -1.69 2831 |   -1.94 2983 |  -17.11 2696 |  LIU
3029  Dessirae Ulmer            =  -3.63      158  |   -1.98 2962 |   -1.65 2886 |  -29.89 3082 |  Cal Poly
3030  Triniti Ralston           =  -3.63      285  |   -2.32 3070 |   -1.31 2734 |  -26.60 3028 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Sophia Ross               =  -3.64      157  |   -2.34 3080 |   -1.30 2728 |  -25.27 2990 |  UNC Asheville
3032  Caitlin Lord              =  -3.64      107  |   -2.18 3041 |   -1.46 2813 |  -37.08 3153 |  A&M-Corpus Christi
3033  Vanessa Wimberly          =  -3.65      294  |   -1.98 2963 |   -1.67 2891 |  -23.81 2945 |  Alabama A&M
3034  Sana'a Garrett            =  -3.66      305  |   -1.48 2716 |   -2.19 3050 |  -24.64 2973 |  Norfolk St.
3035  DeAvion Wilson            =  -3.67      343  |   -1.73 2853 |   -1.93 2979 |  -33.49 3122 |  Texas Southern
3036  Faye Williams             =  -3.68      253  |   -2.63 3121 |   -1.05 2584 |  -26.12 3012 |  Southeast Mo. St.
3037  Kailyn Berry              =  -3.68      279  |   -1.66 2810 |   -2.02 2999 |  -22.63 2909 |  Long Beach St.
3038  LaNicia Parker            =  -3.68      360  |   -1.68 2825 |   -2.00 2994 |  -18.19 2736 |  UNC Asheville
3039  Sidney Skrobot            =  -3.69      147  |   -3.16 3163 |   -0.52 2114 |  -26.18 3015 |  Western Ill.
3040  Dezuray McGill            =  -3.69      232  |   -2.15 3029 |   -1.54 2843 |  -16.21 2659 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Lamaria Estridge          =  -3.70      270  |   -1.36 2645 |   -2.34 3089 |  -21.77 2878 |  Saint Peter's
3042  Ixana Winters             =  -3.70      390  |   -1.64 2802 |   -2.06 3011 |  -25.54 3000 |  Mississippi Val.
3043  Alonna Poole              =  -3.71      104  |   -1.27 2604 |   -2.44 3103 |  -46.35 3182 |  Morehead St.
3044  Nina Višnjevac            =  -3.71      231  |   -0.56 2069 |   -3.15 3168 |  -20.09 2829 |  American
3045  Janae Tyler               =  -3.72      177  |   -1.58 2763 |   -2.14 3034 |  -27.96 3057 |  Kent St.
3046  Jaida Helm                =  -3.73      281  |   -1.18 2552 |   -2.54 3116 |  -30.25 3086 |  Delaware St.
3047  Alana Shields             =  -3.74      199  |   -1.68 2821 |   -2.06 3016 |  -37.69 3159 |  Prairie View
3048  Sophia Zufelt             =  -3.75      287  |   -1.56 2754 |   -2.19 3051 |  -18.80 2771 |  Utah Tech
3049  Demya Porter              =  -3.76      219  |   -2.25 3062 |   -1.51 2834 |  -37.59 3158 |  Southern U.
3050  Reese Roggenburk          =  -3.76      262  |   -2.65 3125 |   -1.11 2620 |  -26.41 3022 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Keona McGee               =  -3.76      421  |   -1.10 2491 |   -2.66 3131 |  -23.25 2926 |  Chicago St.
3052  Lauren Nelson             =  -3.78      222  |   -1.75 2871 |   -2.03 3005 |  -42.57 3174 |  Alcorn
3053  TRINITY.BUTLER            =  -3.78      272  |   -2.23 3058 |   -1.55 2848 |  -16.03 2648 |  South Carolina St.
3054  Mackenzie Joseph          =  -3.78      169  |   -2.09 3006 |   -1.69 2899 |  -34.21 3132 |  LSU New Orleans
3055  Gaia Castelli             =  -3.79      261  |   -1.63 2797 |   -2.16 3038 |  -27.46 3048 |  Northern Ky.
3056  Kailey Kalet              =  -3.79      228  |   -1.51 2737 |   -2.28 3081 |  -15.41 2615 |  Loyola Maryland
3057  Jamie Kent                =  -3.80      405  |   -1.44 2695 |   -2.36 3091 |  -22.78 2912 |  Merrimack
3058  Princess Anderson         =  -3.81      346  |   -2.15 3026 |   -1.66 2888 |  -27.50 3049 |  Grambling
3059  Molly Corcoran            =  -3.81      124  |   -0.86 2315 |   -2.96 3158 |  -27.14 3042 |  Colgate
3060  Persais Williams          =  -3.82      235  |   -2.45 3095 |   -1.37 2770 |  -25.08 2987 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Joy Osigwe                =  -3.85      142  |   -1.60 2773 |   -2.25 3071 |  -23.07 2920 |  Fordham
3062  Annarose Tyre             =  -3.85      440  |   -1.10 2496 |   -2.75 3144 |  -12.61 2487 |  West Florida
3063  Maja Dilen                =  -3.87      240  |   -1.62 2783 |   -2.25 3072 |  -24.66 2975 |  Wright St.
3064  Jailynn Clayton           =  -3.87      303  |   -2.95 3150 |   -0.92 2480 |  -24.95 2984 |  UMES
3065  Nihoa Dunn                =  -3.87      314  |   -0.68 2177 |   -3.19 3172 |  -23.81 2946 |  Portland St.
3066  Sarah Hurley              =  -3.88      251  |   -1.68 2824 |   -2.20 3057 |  -13.68 2530 |  Cleveland St.
3067  Noelle Hubert             =  -3.89      364  |   -2.43 3092 |   -1.46 2812 |  -25.60 3001 |  Northern Ky.
3068  Jade Campbell             =  -3.90      146  |   -1.99 2966 |   -1.91 2974 |  -38.76 3164 |  Niagara
3069  Lucia Chico Fernandez     =  -3.91      128  |   -1.73 2848 |   -2.18 3046 |  -36.44 3143 |  Long Beach St.
3070  Aunyai' Deere             =  -3.94      318  |   -1.90 2937 |   -2.04 3007 |  -24.60 2969 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Bray'ana Miles            =  -3.94      495  |   -2.50 3108 |   -1.44 2802 |  -23.52 2933 |  Coppin St.
3072  Lenora Nkangwen           =  -3.95      204  |   -2.84 3141 |   -1.11 2618 |  -31.78 3104 |  Mount St. Mary's
3073  Alana Powell              =  -3.95      433  |   -2.48 3100 |   -1.47 2822 |  -22.58 2906 |  Mount St. Mary's
3074  Mia Smith                 =  -3.96      175  |   -1.90 2940 |   -2.06 3010 |  -28.05 3059 |  Lipscomb
3075  Kiyla Fowler              =  -3.97      233  |   -1.42 2683 |   -2.55 3117 |  -28.33 3064 |  Mount St. Mary's
3076  Marina Artero             =  -3.98      462  |   -2.46 3098 |   -1.52 2837 |  -23.95 2952 |  Evansville
3077  Favour Anyaele            =  -3.99      313  |   -3.25 3170 |   -0.75 2310 |  -21.26 2866 |  Stetson
3078  Dejah Morris              =  -4.00      219  |   -1.84 2914 |   -2.15 3037 |  -37.56 3156 |  Texas Southern
3079  Ella Meabon               =  -4.02      338  |   -2.29 3068 |   -1.72 2913 |  -15.47 2619 |  Colgate
3080  Tacko Sy                  =  -4.04      144  |   -1.85 2919 |   -2.19 3053 |  -40.54 3170 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Leigha Acoff              =  -4.05      211  |   -1.64 2800 |   -2.41 3097 |  -33.22 3117 |  Bellarmine
3082  Taryn Thompson            =  -4.05      260  |   -2.19 3045 |   -1.86 2959 |  -30.93 3090 |  Gardner-Webb
3083  Blessing Teamer           =  -4.05      179  |   -2.25 3063 |   -1.80 2937 |  -34.62 3135 |  Little Rock
3084  Amanda Baumgarte          =  -4.07      355  |   -2.36 3082 |   -1.70 2908 |  -11.32 2410 |  Manhattan
3085  Asia Wilson               =  -4.07      340  |   -1.39 2663 |   -2.68 3134 |  -14.08 2552 |  Buffalo
3086  Jordan Jackson            =  -4.09      385  |   -0.58 2087 |   -3.51 3182 |  -18.01 2729 |  Houston Christian
3087  Terren Coffil             =  -4.09      387  |   -1.02 2421 |   -3.08 3166 |  -20.69 2853 |  South Alabama
3088  Madison Holden            =  -4.10      350  |   -0.74 2224 |   -3.36 3180 |  -26.02 3009 |  Grambling
3089  Samari Taylor             =  -4.10      372  |   -1.85 2916 |   -2.25 3073 |  -27.01 3039 |  Coppin St.
3090  Violeta Rojas             =  -4.10      279  |   -2.29 3067 |   -1.81 2943 |  -27.12 3041 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Laila Hankerson           =  -4.10      270  |   -2.33 3072 |   -1.77 2925 |  -18.19 2737 |  Colgate
3092  Kati Ollilainen           =  -4.11      377  |   -3.05 3158 |   -1.07 2598 |  -18.85 2774 |  Wyoming
3093  Hillary Offing            =  -4.12      199  |   -1.73 2851 |   -2.39 3094 |  -20.33 2838 |  Valparaiso
3094  Payton Futch              =  -4.13      204  |   -2.17 3035 |   -1.97 2988 |  -26.63 3029 |  Little Rock
3095  Addison Melton            =  -4.15      365  |   -1.39 2661 |   -2.77 3145 |  -20.68 2851 |  Tennessee St.
3096  Aaliyah Youngblood        =  -4.15      411  |   -0.26 1794 |   -3.90 3187 |   -9.53 2277 |  Indiana St.
3097  Rosie Akot                =  -4.17      164  |   -3.25 3171 |   -0.92 2478 |  -31.65 3101 |  Long Beach St.
3098  Tajenae Gooden            =  -4.17      350  |   -0.50 2007 |   -3.67 3185 |  -31.15 3093 |  LSU New Orleans
3099  Micah Cooper              =  -4.17      240  |   -1.13 2513 |   -3.04 3163 |  -32.70 3116 |  Southeastern La.
3100  Leekaya Burke Perryman    =  -4.18      137  |   -1.63 2794 |   -2.54 3115 |  -35.34 3139 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Mariam Alowonle           =  -4.19      159  |   -2.05 2992 |   -2.14 3033 |  -43.36 3179 |  Grambling
3102  Valentina Saric           =  -4.25      369  |   -3.55 3181 |   -0.70 2271 |  -24.29 2959 |  Mount St. Mary's
3103  Becca Milon               =  -4.25      289  |   -2.07 3002 |   -2.19 3049 |  -23.38 2929 |  Northwestern St.
3104  Katie Leonard             =  -4.27      291  |   -1.99 2964 |   -2.28 3083 |  -15.94 2641 |  Cornell
3105  Jaela Smith               =  -4.27      233  |   -2.33 3071 |   -1.94 2984 |  -42.90 3176 |  Alcorn
3106  Layla Mapp                =  -4.28      125  |   -1.74 2859 |   -2.54 3114 |  -46.09 3181 |  Wagner
3107  Sylia Vigka               =  -4.29      105  |   -2.14 3020 |   -2.15 3036 |  -50.16 3187 |  Wagner
3108  Gabrielle Edo             =  -4.30      241  |   -2.83 3139 |   -1.47 2820 |  -33.95 3127 |  LSU New Orleans
3109  Coumba Keita              =  -4.33      224  |   -3.70 3185 |   -0.63 2203 |  -31.62 3099 |  Bellarmine
3110  Johari Hall               =  -4.35      157  |   -1.62 2784 |   -2.73 3142 |  -31.25 3096 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Sille-Liis Mölder         =  -4.36      253  |   -2.21 3051 |   -2.16 3040 |  -23.72 2941 |  A&M-Corpus Christi
3112  Janai Jordan              =  -4.38      345  |   -2.52 3112 |   -1.86 2961 |  -15.54 2622 |  West Florida
3113  Jazlyn Johnson            =  -4.39      127  |   -1.76 2878 |   -2.63 3125 |  -49.84 3186 |  Alcorn
3114  Nseije Ortiz              =  -4.41      277  |   -3.13 3161 |   -1.28 2720 |  -20.87 2857 |  CSU Bakersfield
3115  Rhian Comery              =  -4.42      401  |   -0.27 1805 |   -4.16 3191 |  -27.10 3040 |  LSU New Orleans
3116  Jah'Nae Stevens           =  -4.43      145  |   -1.83 2909 |   -2.59 3122 |  -32.51 3112 |  Central Conn. St.
3117  Zara Sestan               =  -4.44      403  |   -3.66 3183 |   -0.77 2347 |  -26.36 3021 |  Charleston So.
3118  CHASE.THOMAS              =  -4.44      534  |   -2.34 3078 |   -2.10 3023 |  -12.59 2484 |  South Carolina St.
3119  Jada Landers              =  -4.45      209  |   -2.87 3142 |   -1.58 2856 |  -38.74 3163 |  Texas Southern
3120  Abigail Shoff             =  -4.46      332  |   -2.24 3061 |   -2.22 3060 |  -20.29 2835 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Chrishunti Walker         =  -4.47      139  |   -2.71 3129 |   -1.76 2922 |  -52.29 3190 |  Alcorn
3122  Dacarra Ward              =  -4.49      278  |   -2.13 3019 |   -2.35 3090 |  -25.28 2991 |  Southeast Mo. St.
3123  Makayla Legette           =  -4.51      388  |   -2.84 3140 |   -1.67 2889 |  -27.01 3038 |  Gardner-Webb
3124  Dzenifera Rieksta         =  -4.51      244  |   -2.09 3005 |   -2.42 3099 |  -31.73 3102 |  Northern Ky.
3125  Valentina Vrcan           =  -4.53      323  |   -2.01 2976 |   -2.51 3112 |  -20.81 2855 |  Central Conn. St.
3126  Agatha Agba               =  -4.56      191  |   -2.44 3093 |   -2.12 3027 |  -39.64 3166 |  Wagner
3127  Courtney Swider           =  -4.58      179  |   -2.13 3015 |   -2.45 3104 |  -25.49 2997 |  Wofford
3128  Avani Tella               =  -4.60      273  |   -3.61 3182 |   -0.99 2532 |  -13.76 2536 |  Mercer
3129  Alaina Nettles            =  -4.63      133  |   -1.78 2886 |   -2.85 3148 |  -43.21 3177 |  Charleston So.
3130  Olivia Borsutzki          =  -4.63      324  |   -2.78 3137 |   -1.86 2957 |  -27.82 3053 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Genesis Schneeberg        =  -4.65      303  |   -2.29 3066 |   -2.37 3092 |  -23.59 2936 |  Campbell
3132  Asha Walker               =  -4.66      172  |   -2.52 3113 |   -2.13 3031 |  -31.84 3106 |  A&M-Corpus Christi
3133  Niah Rhodes               =  -4.67      317  |   -0.73 2222 |   -3.94 3188 |  -23.10 2921 |  Florida A&M
3134  Taylor Crawford           =  -4.69      150  |   -1.73 2849 |   -2.96 3159 |  -37.59 3157 |  Mississippi Val.
3135  Eboni Clay                =  -4.69      444  |   -3.68 3184 |   -1.01 2546 |  -27.33 3046 |  N.C. Central
3136  Sophie Locatelli          =  -4.70      448  |   -3.03 3157 |   -1.67 2892 |  -19.20 2784 |  Stetson
3137  Talia Zurinskas           =  -4.73      155  |   -1.68 2823 |   -3.05 3164 |  -30.13 3085 |  Lafayette
3138  Alisha Nunley             =  -4.73      226  |   -3.36 3177 |   -1.37 2765 |  -43.27 3178 |  Southern U.
3139  Diamond Fields            =  -4.73      208  |   -2.48 3101 |   -2.26 3075 |  -14.40 2571 |  St. Bonaventure
3140  Delaney Cooper            =  -4.75      205  |   -2.56 3115 |   -2.19 3055 |  -33.29 3118 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Mahogany Cottingham       =  -4.75      280  |   -3.85 3188 |   -0.90 2467 |  -32.59 3114 |  Delaware St.
3142  Kayce Hyman               =  -4.77      293  |   -2.75 3134 |   -2.02 3000 |  -29.73 3079 |  Bellarmine
3143  Chloe Crawford            =  -4.78      206  |   -2.16 3032 |   -2.62 3123 |  -36.45 3144 |  N.C. Central
3144  Kaylie Carr               =  -4.79      261  |   -2.47 3099 |   -2.32 3086 |  -35.91 3141 |  Prairie View
3145  Jayden Scott              =  -4.81      422  |   -1.66 2808 |   -3.15 3167 |  -23.36 2928 |  Evansville
3146  Bryana Block              =  -4.81      441  |   -3.33 3176 |   -1.48 2825 |  -28.09 3061 |  Mississippi Val.
3147  Jayla Cornelius           =  -4.81      322  |   -2.15 3028 |   -2.66 3129 |  -37.36 3154 |  Texas Southern
3148  Zainab Olalekan           =  -4.83      194  |   -1.97 2960 |   -2.86 3149 |  -19.61 2808 |  UTEP
3149  Amira Ofunniyin           =  -4.89      242  |   -2.65 3124 |   -2.24 3070 |  -32.64 3115 |  Gardner-Webb
3150  Jailenn Green             =  -4.90      231  |   -2.26 3064 |   -2.64 3127 |  -33.68 3124 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Emerson Thompson          =  -4.90      295  |   -2.62 3119 |   -2.28 3082 |  -23.86 2948 |  Campbell
3152  Gabby Sweeney             =  -4.92      218  |   -2.81 3138 |   -2.11 3025 |  -13.99 2547 |  Rider
3153  Destinie Gordon           =  -4.93      407  |   -2.51 3110 |   -2.43 3100 |  -27.20 3044 |  LSU New Orleans
3154  Mihjae Hayes              =  -4.96      470  |   -1.76 2876 |   -3.20 3173 |  -28.55 3069 |  Morgan St.
3155  Rylee Sagester            =  -4.98      336  |   -1.64 2801 |   -3.34 3177 |  -24.49 2964 |  Wright St.
3156  Jacque Giron              =  -5.00      213  |   -3.21 3168 |   -1.79 2934 |  -40.65 3171 |  Prairie View
3157  Saray White               =  -5.02      171  |   -2.23 3060 |   -2.79 3146 |  -24.98 2985 |  CSUN
3158  Ja'la Douglas             =  -5.05      340  |   -2.39 3085 |   -2.66 3130 |  -30.94 3091 |  Mississippi Val.
3159  Jada Johnson              =  -5.14      121  |   -1.58 2767 |   -3.56 3183 |  -51.10 3189 |  Wagner
3160  Sierra Patricio           =  -5.15      316  |   -2.88 3143 |   -2.28 3079 |  -25.13 2988 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Skye Pepp                 =  -5.15      383  |   -3.17 3166 |   -1.98 2992 |  -29.98 3084 |  Delaware St.
3162  Telynn Lee-Rose           =  -5.15      380  |   -2.93 3146 |   -2.22 3062 |  -29.07 3074 |  Mississippi Val.
3163  Jordan Brooks             =  -5.17      264  |   -2.33 3074 |   -2.83 3147 |  -31.64 3100 |  Gardner-Webb
3164  Iva Cholakoska            =  -5.17      240  |   -2.50 3107 |   -2.67 3132 |  -34.14 3130 |  Charleston So.
3165  Joi Williams              =  -5.19      366  |   -3.29 3175 |   -1.90 2970 |  -25.99 3007 |  Merrimack
3166  Sophia Edwin              =  -5.20      462  |   -3.02 3156 |   -2.17 3043 |  -26.45 3025 |  LSU New Orleans
3167  Sydnei Marshall           =  -5.24      400  |   -1.90 2936 |   -3.34 3179 |  -29.47 3078 |  Mississippi Val.
3168  Shiriah Harris            =  -5.37      274  |   -3.19 3167 |   -2.18 3047 |  -32.29 3110 |  Gardner-Webb
3169  Grace Strickland          =  -5.43      286  |   -2.95 3149 |   -2.49 3107 |  -39.69 3167 |  Texas Southern
3170  Sofia Ekh                 =  -5.44      387  |   -3.11 3159 |   -2.33 3087 |  -28.06 3060 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jalyn Moore               =  -5.56      366  |   -2.68 3128 |   -2.87 3150 |  -26.12 3013 |  Niagara
3172  Victoria Morris           =  -5.58      544  |   -2.93 3147 |   -2.64 3128 |  -26.44 3023 |  N.C. Central
3173  Alivia Landy              =  -5.61      279  |   -4.63 3189 |   -0.99 2525 |  -37.74 3160 |  Wagner
3174  Alyssa Febres             =  -5.66      299  |   -2.34 3076 |   -3.32 3176 |  -26.11 3011 |  Presbyterian
3175  Lauren Cummings           =  -5.76      240  |   -2.42 3089 |   -3.34 3178 |  -36.69 3148 |  Charleston So.
3176  Eva Andrews               =  -5.76      347  |   -2.14 3022 |   -3.61 3184 |  -28.33 3065 |  Mount St. Mary's
3177  Fatime Seck               =  -5.81      111  |   -1.97 2961 |   -3.84 3186 |  -62.93 3191 |  Alcorn
3178  Joyce Mulumba             =  -5.91      270  |   -3.02 3155 |   -2.89 3153 |  -37.05 3151 |  Mississippi Val.
3179  Jada Morgan               =  -5.99      213  |   -2.97 3152 |   -3.02 3162 |  -49.05 3184 |  Alcorn
3180  Sami Mancini              =  -6.12      242  |   -2.00 2972 |   -4.12 3190 |  -33.71 3125 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Skylah Kemp               =  -6.13      282  |   -2.12 3010 |   -4.01 3189 |  -36.34 3142 |  Delaware St.
3182  Jisca Bila                =  -6.15      222  |   -2.72 3132 |   -3.43 3181 |  -38.58 3162 |  Niagara
3183  Mia Carter                =  -6.16      277  |   -3.29 3174 |   -2.87 3151 |  -31.20 3094 |  Chicago St.
3184  Kenya Ramsey              =  -6.21      169  |   -3.52 3180 |   -2.69 3136 |  -49.65 3185 |  Morgan St.
3185  Jillian Dingler           =  -6.22      443  |   -3.72 3186 |   -2.50 3109 |  -21.76 2877 |  Central Conn. St.
3186  Chardae Rumph             =  -6.25      275  |   -3.28 3173 |   -2.97 3160 |  -37.07 3152 |  Morgan St.
3187  Shrouq Amer               =  -6.39      374  |   -3.47 3179 |   -2.92 3156 |  -33.84 3126 |  N.C. Central
3188  Kaiden Kreinhagen         =  -6.45      503  |   -3.15 3162 |   -3.30 3175 |  -26.08 3010 |  Evansville
3189  Janna Dauer               =  -6.46      166  |   -3.73 3187 |   -2.73 3143 |  -50.76 3188 |  Wagner
3190  Lana Beslic               =  -7.25      292  |   -4.67 3190 |   -2.58 3121 |  -41.43 3172 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Marisa Gant               =  -7.35      355  |   -4.77 3191 |   -2.58 3120 |  -31.49 3097 |  Chicago St.
```
