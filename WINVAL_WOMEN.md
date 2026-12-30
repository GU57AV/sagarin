# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-29. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 29 Tuesday, 2266 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 101+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.38      507  |   +6.34    2 |   +4.04    7 |  +50.06    2 |  LSU
   2  Jada Williams             = +10.05      500  |   +5.61   10 |   +4.45    2 |  +49.99    3 |  LSU
   3  Tessa Johnson             =  +9.17      467  |   +6.65    1 |   +2.52  118 |  +34.85   62 |  South Carolina
   4  JuJu Watkins              =  +9.15      507  |   +4.19   44 |   +4.96    1 |  +29.75  118 |  Southern California
   5  Olivia Olson              =  +9.06      420  |   +5.27   12 |   +3.79   17 |  +40.83   18 |  Michigan
   6  Aubrey Galvan             =  +9.04      475  |   +6.32    3 |   +2.72   91 |  +38.34   31 |  Vanderbilt
   7  Saniyah Hall              =  +9.00      444  |   +4.77   25 |   +4.23    5 |  +32.50   83 |  Southern California
   8  Syla Swords               =  +8.81      426  |   +5.25   13 |   +3.56   21 |  +40.13   22 |  Michigan
   9  Breya Cunningham          =  +8.71      380  |   +6.26    4 |   +2.45  131 |  +41.41   17 |  Texas
  10  Ajsa Sivka                =  +8.47      374  |   +4.87   22 |   +3.60   20 |  +41.66   16 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jayda Clark               =  +8.37      441  |   +5.10   17 |   +3.27   39 |  +37.29   38 |  Texas
  12  Jenica Lewis              =  +8.37      427  |   +5.61    9 |   +2.75   86 |  +24.98  220 |  Notre Dame
  13  Zamareya Jones            =  +8.31      418  |   +5.23   15 |   +3.08   50 |  +34.75   64 |  Louisville
  14  Grace Knox                =  +8.16      390  |   +4.17   45 |   +3.99    9 |  +51.86    1 |  LSU
  15  Joyce Edwards             =  +7.98      408  |   +6.13    6 |   +1.85  299 |  +35.42   53 |  South Carolina
  16  Agot Makeer               =  +7.94      407  |   +6.11    7 |   +1.83  304 |  +33.02   76 |  South Carolina
  17  Sarah Strong              =  +7.88      494  |   +4.48   33 |   +3.40   31 |  +15.46  488 |  UConn
  18  Te'Yala Delfosse          =  +7.88      404  |   +4.80   24 |   +3.07   51 |  +39.22   27 |  Michigan
  19  Tajianna Roberts          =  +7.85      456  |   +4.90   19 |   +2.95   61 |  +32.57   82 |  Louisville
  20  Yuting Deng               =  +7.78      375  |   +6.20    5 |   +1.58  388 |  +28.74  139 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Mikayla Blakes            =  +7.69      493  |   +4.28   42 |   +3.41   29 |  +35.38   54 |  Vanderbilt
  22  Bryanna Preston           =  +7.59      380  |   +4.75   27 |   +2.84   73 |  +35.72   50 |  Texas
  23  Jaloni Cambridge          =  +7.40      466  |   +5.37   11 |   +2.03  236 |  +27.10  168 |  Ohio St.
  24  Kathy-Emma Otto           =  +7.36      289  |   +3.56   85 |   +3.80   15 |  +33.00   77 |  Michigan St.
  25  Madison Booker            =  +7.36      493  |   +4.99   18 |   +2.37  150 |  +33.45   72 |  Texas
  26  Chloe Kitts               =  +7.35      347  |   +4.09   48 |   +3.25   41 |  +35.53   51 |  South Carolina
  27  Clara Strack              =  +7.32      339  |   +3.33  107 |   +3.98   10 |  +42.31   14 |  Kentucky
  28  Kennedy Smith             =  +7.29      467  |   +3.89   61 |   +3.40   30 |  +28.48  144 |  Southern California
  29  Jazzy Davidson            =  +7.28      490  |   +4.90   20 |   +2.37  149 |  +28.72  141 |  Southern California
  30  Jerzy Robinson            =  +7.26      321  |   +4.36   37 |   +2.90   68 |  +35.81   48 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Dallas Loughridge         =  +7.21      346  |   +5.25   14 |   +1.96  260 |  +39.63   24 |  Michigan
  32  Kendall Dudley            =  +7.19      360  |   +4.69   28 |   +2.51  123 |  +39.77   23 |  Michigan
  33  Gabby Minus               =  +7.16      345  |   +4.22   43 |   +2.94   62 |  +34.94   61 |  Tennessee
  34  Donovyn Hunter            =  +7.11      402  |   +3.61   81 |   +3.50   24 |  +21.31  298 |  UCLA
  35  Hannah Hidalgo            =  +7.01      535  |   +4.76   26 |   +2.25  177 |  +21.54  292 |  Notre Dame
  36  Imari Berry               =  +6.99      380  |   +4.61   30 |   +2.38  148 |  +36.04   45 |  Louisville
  37  Jovana Popovic            =  +6.95      495  |   +4.00   53 |   +2.95   60 |  +13.59  558 |  UConn
  38  Berry Wallace             =  +6.95      296  |   +5.69    8 |   +1.25  552 |  +40.65   20 |  Illinois
  39  Jadyn Wooten              =  +6.93      429  |   +4.54   32 |   +2.39  141 |  +32.75   79 |  TCU
  40  Samyha Suffren            =  +6.93      393  |   +4.30   39 |   +2.62  102 |  +31.56   93 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Avery Howell              =  +6.82      357  |   +4.64   29 |   +2.19  192 |  +33.58   71 |  Washington
  42  Elif Istanbulluoglu       =  +6.79      327  |   +2.90  161 |   +3.90   14 |  +35.91   47 |  Louisville
  43  Gal Raviv                 =  +6.70      534  |   +3.47   92 |   +3.23   45 |  +25.21  218 |  Miami (FL)
  44  Grace Grocholski          =  +6.66      403  |   +3.68   72 |   +2.99   57 |  +29.75  117 |  Minnesota
  45  Sayvia Sellers            =  +6.65      392  |   +4.88   21 |   +1.77  325 |  +30.12  109 |  Washington
  46  MiLaysia Fulwiley         =  +6.64      365  |   +3.38  103 |   +3.26   40 |  +47.12    5 |  LSU
  47  Tianna Thompson           =  +6.57      341  |   +4.17   46 |   +2.40  139 |  +35.46   52 |  Baylor
  48  Addy Nyemchek             =  +6.50      437  |   +3.91   60 |   +2.59  106 |  +24.56  226 |  Indiana
  49  Riley Nelson              =  +6.49      292  |   +2.17  302 |   +4.32    3 |  +20.43  329 |  Duke
  50  Taissa Queiroz            =  +6.49      308  |   +3.20  122 |   +3.28   38 |  +27.51  164 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Aaliyah Crump             =  +6.48      337  |   +3.14  134 |   +3.34   35 |  +18.14  406 |  Duke
  52  Kate Koval                =  +6.46      366  |   +4.04   50 |   +2.42  136 |  +31.80   89 |  Baylor
  53  Chazadi Wright            =  +6.45      453  |   +3.88   62 |   +2.58  109 |  +24.47  228 |  Iowa
  54  LeeLee Bell               =  +6.43      387  |   +3.18  126 |   +3.25   42 |  +28.90  137 |  Oklahoma
  55  Sienna Betts              =  +6.31      355  |   +2.34  264 |   +3.96   11 |  +21.01  309 |  UCLA
  56  Britt Prince              =  +6.27      373  |   +3.63   77 |   +2.64  100 |  +31.34   96 |  Nebraska
  57  Milou van Vliet           =  +6.26      257  |   +3.50   91 |   +2.76   85 |  +27.20  166 |  Fairfield
  58  Laci Steele               =  +6.25      296  |   +2.22  292 |   +4.03    8 |  +29.06  133 |  Wisconsin
  59  Kaylene Smikle            =  +6.21      411  |   +3.99   54 |   +2.22  184 |  +30.10  110 |  Tennessee
  60  Liv McGill                =  +6.21      367  |   +4.28   41 |   +1.93  269 |  +27.02  172 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Zya Vann                  =  +6.21      363  |   +3.62   79 |   +2.59  107 |  +35.07   60 |  Texas
  62  Ahnay Adams               =  +6.21      463  |   +3.60   83 |   +2.60  104 |  +26.58  181 |  Miami (FL)
  63  Alana Obianozie           =  +6.20      336  |   +2.95  152 |   +3.25   43 |  +25.81  203 |  Louisiana Tech
  64  Kennedy Blair             =  +6.17      427  |   +3.93   59 |   +2.23  181 |  +26.10  194 |  Michigan St.
  65  McKenna Woliczko          =  +6.14      363  |   +5.16   16 |   +0.98  735 |  +27.79  155 |  Iowa
  66  Leila Wells               =  +6.13      427  |   +3.53   86 |   +2.59  105 |  +29.37  125 |  Virginia Tech
  67  Amari Whiting             =  +6.12      348  |   +2.33  271 |   +3.79   16 |  +26.83  177 |  Iowa
  68  Mackenly Randolph         =  +6.11      306  |   +4.82   23 |   +1.29  537 |  +33.76   70 |  Louisville
  69  Trinity Turner            =  +6.08      420  |   +4.48   34 |   +1.60  379 |  +29.04  134 |  Baylor
  70  Amarachi Kimpson          =  +6.08      471  |   +3.15  133 |   +2.93   64 |  +25.85  201 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Tilda Trygger             =  +6.06      340  |   +3.52   88 |   +2.54  115 |  +31.09   98 |  Washington
  72  Diana Collins             =  +6.06      331  |   +2.57  217 |   +3.49   25 |  +38.65   30 |  Kentucky
  73  Taylor Stremlow           =  +6.03      297  |   +3.97   57 |   +2.06  233 |  +28.03  150 |  Iowa
  74  Kate Harpring             =  +6.01      423  |   +3.52   90 |   +2.49  127 |  +19.94  346 |  North Carolina
  75  Anovia Sheals             =  +6.00      473  |   +3.24  119 |   +2.76   84 |  +13.32  570 |  George Mason
  76  KK Arnold                 =  +5.98      427  |   +3.26  113 |   +2.72   89 |  +14.43  524 |  UConn
  77  Sahara Williams           =  +5.97      431  |   +3.17  131 |   +2.81   76 |  +27.73  157 |  Oklahoma
  78  ZaKiyah Johnson           =  +5.95      378  |   +3.16  132 |   +2.79   80 |  +49.42    4 |  LSU
  79  Alayna West               =  +5.94      400  |   +3.22  120 |   +2.72   90 |  +32.59   81 |  Alabama
  80  Ashlynn Shade             =  +5.90      433  |   +4.55   31 |   +1.35  498 |  +13.96  543 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Clara Bielefeld           =  +5.88      285  |   +2.35  263 |   +3.53   23 |  +36.34   43 |  TCU
  82  Emely Rodriguez           =  +5.88      335  |   +1.70  458 |   +4.19    6 |  +19.08  368 |  Syracuse
  83  Alicia Tournebize         =  +5.87      179  |   +2.49  239 |   +3.38   32 |  +46.01    8 |  South Carolina
  84  Jordyn Jackson            =  +5.84      244  |   +3.70   70 |   +2.14  212 |  +31.70   91 |  Maryland
  85  Asia Boone                =  +5.82      356  |   +3.25  117 |   +2.57  111 |  +37.76   36 |  Kentucky
  86  Addi Mack                 =  +5.75      366  |   +2.97  148 |   +2.78   82 |  +23.88  244 |  Maryland
  87  Gretchen Dolan            =  +5.73      364  |   +3.85   63 |   +1.88  289 |  +35.12   59 |  Illinois
  88  Destiny Jackson           =  +5.73      300  |   +3.42  100 |   +2.31  165 |  +39.24   25 |  Illinois
  89  Jada Eads                 =  +5.71      365  |   +3.17  127 |   +2.54  114 |  +27.52  162 |  Tennessee
  90  Brooklyn Stewart          =  +5.71      328  |   +3.20  123 |   +2.51  124 |  +31.04  100 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Laila Hull                =  +5.67      286  |   +3.35  105 |   +2.32  161 |  +26.89  173 |  North Carolina
  92  Natalie Potts             =  +5.64      289  |   +3.68   71 |   +1.96  262 |  +33.37   75 |  Nebraska
  93  Allison Weidner           =  +5.60      249  |   +2.96  150 |   +2.64   99 |  +36.59   42 |  Nebraska
  94  Ava Heiden                =  +5.60      344  |   +2.12  322 |   +3.48   27 |  +26.43  187 |  Iowa
  95  Zahirah Walton            =  +5.51      376  |   +2.80  182 |   +2.71   94 |  +20.06  341 |  West Virginia
  96  Laila Reynolds            =  +5.51      345  |   +2.18  300 |   +3.33   36 |  +43.46   13 |  LSU
  97  Jordan Lee                =  +5.50      446  |   +2.93  156 |   +2.56  112 |  +30.02  111 |  South Carolina
  98  Monique Bobongie          =  +5.49      359  |   +2.68  199 |   +2.81   78 |  +27.96  152 |  Michigan St.
  99  Toby Fournier             =  +5.48      299  |   +2.24  288 |   +3.24   44 |  +17.13  439 |  Duke
 100  Devin Coppinger           =  +5.47      394  |   +4.42   35 |   +1.05  688 |  +27.99  151 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Fadima Tall               =  +5.46      409  |   +3.98   56 |   +1.49  431 |  +12.31  616 |  Princeton
 102  Natalie Kussow            =  +5.42      394  |   +4.40   36 |   +1.03  706 |  +28.50  143 |  Minnesota
 103  Jacy Abii                 =  +5.42      436  |   +3.98   55 |   +1.44  456 |  +21.37  296 |  Notre Dame
 104  Ashlyn Watkins            =  +5.36      303  |   +2.55  222 |   +2.81   77 |  +32.31   85 |  South Carolina
 105  Courtney Ogden            =  +5.34      264  |   +1.39  610 |   +3.95   13 |  +39.17   28 |  Michigan
 106  Maddie Webber             =  +5.33      327  |   +3.62   80 |   +1.71  348 |  +35.19   58 |  Illinois
 107  Sophia Vital              =  +5.32      424  |   +3.02  143 |   +2.30  167 |  +19.74  347 |  Rhode Island
 108  Ava Watson                =  +5.32      442  |   +2.68  200 |   +2.64  101 |  +23.92  242 |  Ohio St.
 109  Tamar Singer              =  +5.28      507  |   +1.59  508 |   +3.69   18 |  +25.72  206 |  Butler
 110  Favour Nwaedozi           =  +5.27      354  |   +3.26  112 |   +2.01  247 |  +26.88  174 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Claire Johnson            =  +5.24      402  |   +2.88  162 |   +2.35  155 |  +19.23  361 |  Murray St.
 112  Amiah Hargrove            =  +5.23      280  |   +1.78  433 |   +3.46   28 |  +33.40   74 |  Nebraska
 113  Tara Daye                 =  +5.23      448  |   +3.74   67 |   +1.49  430 |  +24.15  237 |  Rutgers
 114  Zakiya Stephenson         =  +5.23      413  |   +2.32  274 |   +2.91   65 |  +17.57  421 |  James Madison
 115  Lena Girardi              =  +5.18      393  |   +2.86  170 |   +2.32  164 |  +18.64  389 |  Utah
 116  Lizzy Spaight             =  +5.18      164  |   +2.86  172 |   +2.32  162 |  +44.06   11 |  Texas
 117  Libby Fandel              =  +5.15      459  |   +3.47   93 |   +1.68  356 |  +11.51  643 |  Kansas
 118  Solè Williams             =  +5.14      384  |   +3.71   69 |   +1.43  459 |  +18.63  390 |  Florida St.
 119  Gia Cooke                 =  +5.13      409  |   +3.78   65 |   +1.35  500 |  +19.00  373 |  West Virginia
 120  McKinna Brackens          =  +5.12      420  |   +3.65   74 |   +1.47  439 |  +24.42  230 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Kate Sears                =  +5.11      382  |   +3.53   87 |   +1.58  390 |  +28.99  135 |  Virginia Tech
 122  Lanie Grant               =  +5.09      375  |   +4.00   52 |   +1.09  663 |  +29.31  127 |  TCU
 123  Talaysia Cooper           =  +5.09      385  |   +1.54  532 |   +3.54   22 |  +25.29  216 |  Ole Miss
 124  Uche Izoje                =  +5.07      410  |   +2.27  282 |   +2.80   79 |  +16.21  468 |  Syracuse
 125  Shaila Nde                =  +5.05      427  |   +2.66  205 |   +2.39  143 |  +19.18  364 |  Kansas St.
 126  Daniela Abies             =  +5.03      399  |   +3.36  104 |   +1.67  359 |  +21.45  295 |  St. John's (NY)
 127  Jade Tillman              =  +5.03      290  |   +3.28  110 |   +1.75  333 |  +28.83  138 |  Ole Miss
 128  Kylee Kitts               =  +5.02      377  |   +3.42   98 |   +1.60  381 |  +26.20  191 |  Ohio St.
 129  Karlee White              =  +5.00      417  |   +3.63   76 |   +1.37  494 |   +6.23  976 |  Harvard
 130  Jessie-May Hall           =  +4.99      304  |   +4.30   40 |   +0.69  975 |  +29.94  114 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Kailey Woolston           =  +4.99      411  |   +2.83  177 |   +2.16  205 |  +20.79  317 |  BYU
 132  Blanca Quinonez           =  +4.98      349  |   +1.88  394 |   +3.10   49 |  +13.68  554 |  UConn
 133  Naomi White               =  +4.97      372  |   +2.90  160 |   +2.06  230 |  +26.05  195 |  Tennessee
 134  Theryn Hallock            =  +4.96      306  |   +2.54  225 |   +2.41  137 |  +26.88  175 |  Michigan St.
 135  KK Bransford              =  +4.93      352  |   +2.47  248 |   +2.46  130 |  +18.40  399 |  UCLA
 136  Sara Sambolic             =  +4.93      220  |   +2.86  171 |   +2.07  229 |  +31.48   94 |  Michigan St.
 137  Savannah Swords           =  +4.92      310  |   +3.52   89 |   +1.40  479 |  +34.78   63 |  Kentucky
 138  Aaliyah Chavez            =  +4.91      390  |   +2.16  307 |   +2.75   87 |  +22.10  282 |  Oklahoma
 139  Mia Woolfolk              =  +4.91      386  |   +2.88  163 |   +2.02  243 |  +33.98   69 |  Vanderbilt
 140  Audi Crooks               =  +4.83      368  |   +2.94  154 |   +1.89  287 |  +24.21  234 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jessica Dimaro            =  +4.83      260  |   +1.79  428 |   +3.03   53 |  +30.44  104 |  Virginia Tech
 142  Kennedy Simpson           =  +4.80      248  |   +2.64  208 |   +2.16  207 |  +29.57  122 |  Tulane
 143  Delaney Thomas            =  +4.78      294  |   +2.36  261 |   +2.43  135 |  +16.01  474 |  Duke
 144  Anna Minaeva              =  +4.77      256  |   +2.50  235 |   +2.27  171 |  +46.17    7 |  LSU
 145  Reese Beaty               =  +4.73      416  |   +3.09  139 |   +1.63  371 |  +23.75  247 |  Mississippi St.
 146  Maya Makalusky            =  +4.71      361  |   +2.83  176 |   +1.87  290 |  +25.27  217 |  Indiana
 147  Aniya Trent               =  +4.69      360  |   +2.88  165 |   +1.82  307 |  +28.73  140 |  Virginia Tech
 148  Clara Silva               =  +4.66      376  |   +2.64  207 |   +2.02  244 |  +29.53  123 |  TCU
 149  Diawna Carter-Hartley     =  +4.65      294  |   +2.73  194 |   +1.91  278 |  +13.14  579 |  Xavier
 150  Kymora Johnson            =  +4.64      517  |   +4.08   49 |   +0.56 1078 |  +12.38  609 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Gianna Corbitt            =  +4.63      344  |   +1.77  437 |   +2.86   71 |  +25.31  215 |  Miami (FL)
 152  Me'Arah O'Neal            =  +4.63      321  |   +1.91  388 |   +2.71   92 |  +38.01   33 |  Kentucky
 153  Naomi Jones               =  +4.62      310  |   +3.02  144 |   +1.60  380 |  +30.19  107 |  Alabama
 154  Hilke Feldrappe           =  +4.61      416  |   +1.60  506 |   +3.01   55 |  +10.87  672 |  Columbia
 155  Jess-Mine Zodia           =  +4.60      305  |   +2.22  293 |   +2.38  147 |  +26.85  176 |  Miami (FL)
 156  Skye Belker               =  +4.58      402  |   +1.68  467 |   +2.91   66 |  +11.58  641 |  Princeton
 157  Alex-Anne Bessette        =  +4.58      241  |   +3.26  114 |   +1.32  511 |  +23.06  264 |  Iowa St.
 158  Gisella Maul              =  +4.57      353  |   +2.70  198 |   +1.87  293 |  +20.91  312 |  California
 159  Lola Lampley              =  +4.55      235  |   +2.10  331 |   +2.45  133 |  +46.49    6 |  LSU
 160  Bri McDaniel              =  +4.55      287  |   +2.03  349 |   +2.52  119 |  +19.68  350 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Rashunda Jones            =  +4.51      432  |   +2.62  212 |   +1.89  286 |  +23.14  261 |  Arizona St.
 162  Adriana Díaz              =  +4.49      212  |   +4.03   51 |   +0.46 1149 |  +29.19  131 |  Ohio St.
 163  Kennedy Cambridge         =  +4.47      455  |   +0.81  919 |   +3.66   19 |  +22.63  274 |  Ohio St.
 164  Mia Pauldo                =  +4.47      550  |   +3.04  142 |   +1.43  461 |  +20.04  342 |  Rutgers
 165  Tzoana Tampakou           =  +4.45      261  |   +1.97  370 |   +2.49  128 |  +23.10  262 |  Kansas St.
 166  Aaliyah Moore             =  +4.45      283  |   +2.34  268 |   +2.11  214 |  +26.15  193 |  Tennessee
 167  Gina Garcia               =  +4.45      432  |   +3.07  141 |   +1.37  491 |  +18.17  404 |  Kansas St.
 168  Kennedy Fauntleroy        =  +4.42      386  |   +2.98  147 |   +1.44  457 |  +24.02  240 |  Tennessee
 169  Desiree Wooten            =  +4.41      485  |   +2.51  231 |   +1.91  281 |  +12.55  605 |  NC State
 170  Shay Bollin               =  +4.40      244  |   +2.31  278 |   +2.10  217 |  +28.29  147 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Meghan Andersen           =  +4.37      429  |   +2.85  173 |   +1.52  418 |  +16.52  460 |  Fairfield
 172  Judit Valero              =  +4.37      406  |   +1.02  795 |   +3.35   33 |  +26.51  184 |  Butler
 173  Mykelle Richards          =  +4.36      215  |   +1.37  625 |   +2.99   56 |  +35.33   56 |  Alabama
 174  Autumn Fleary             =  +4.36      311  |   +2.39  256 |   +1.97  259 |  +14.50  521 |  Duke
 175  Brooklyn Meyer            =  +4.36      327  |   +3.64   75 |   +0.72  950 |   +6.97  918 |  South Dakota St.
 176  Madison Francis           =  +4.35      396  |   +3.62   78 |   +0.73  940 |  +23.74  248 |  Mississippi St.
 177  Madison Morson            =  +4.34      340  |   +1.01  803 |   +3.34   34 |  +23.43  257 |  Arizona St.
 178  Elsa Lemmilä              =  +4.34      370  |   +1.37  626 |   +2.97   59 |  +24.17  236 |  Ohio St.
 179  Nunu Agara                =  +4.34      330  |   +1.43  590 |   +2.91   67 |  +21.21  301 |  Maryland
 180  Mackenzie Nelson          =  +4.33      446  |   +0.09 1484 |   +4.24    4 |  +19.10  367 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Tori Oehrlein             =  +4.33      254  |   +3.94   58 |   +0.39 1218 |  +30.44  105 |  Minnesota
 182  Timea Gardiner            =  +4.33      324  |   +2.66  203 |   +1.66  361 |  +19.25  360 |  UCLA
 183  Ayla McDowell             =  +4.32      121  |   +2.12  323 |   +2.20  187 |  +44.20   10 |  South Carolina
 184  Cassie Gallagher          =  +4.31      427  |   +2.52  228 |   +1.79  315 |   +9.75  738 |  Marshall
 185  Hannah Chicken            =  +4.31      369  |   +2.78  185 |   +1.53  412 |  +16.38  464 |  Illinois St.
 186  Chyra Evans               =  +4.29      338  |   +2.21  296 |   +2.09  218 |  +18.74  385 |  Utah
 187  Isimenme Ozzy-Momodu      =  +4.28      242  |   +2.87  169 |   +1.41  466 |  +29.89  115 |  Oklahoma
 188  Jordan Marshall           =  +4.27      367  |   +1.49  558 |   +2.79   81 |  +21.05  307 |  Louisiana Tech
 189  Ashley Sofilkanich        =  +4.27      221  |   +2.09  335 |   +2.18  198 |  +40.21   21 |  Michigan
 190  Kennedy Klick             =  +4.23      208  |   +3.26  116 |   +0.98  738 |  +31.98   87 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Taylor Feldman            =  +4.19      158  |   +2.13  319 |   +2.06  231 |  +25.54  210 |  High Point
 192  Amori Jarrett             =  +4.18      272  |   +1.99  361 |   +2.19  190 |  +22.10  283 |  Rhode Island
 193  Milan Brown               =  +4.16      409  |   +0.68 1024 |   +3.48   26 |  +20.00  343 |  Georgia
 194  Leah Macy                 =  +4.16      504  |   +2.16  306 |   +2.00  249 |  +17.77  414 |  Notre Dame
 195  Aaliyah Guyton            =  +4.15      329  |   +3.82   64 |   +0.33 1276 |  +32.42   84 |  Illinois
 196  Jasmine Brown-Hagger      =  +4.15      327  |   +1.88  393 |   +2.27  173 |  +33.45   73 |  Illinois
 197  Chloe Briggs              =  +4.15      385  |   +2.01  356 |   +2.14  211 |  +11.38  649 |  California Baptist
 198  Brinley Cannon            =  +4.15      349  |   +2.34  266 |   +1.80  310 |  +20.88  314 |  BYU
 199  Kristina Ouimette         =  +4.13      318  |   +3.29  109 |   +0.84  846 |  +12.57  604 |  Green Bay
 200  Qadence Samuels           =  +4.13      453  |   +2.62  211 |   +1.51  422 |  +11.86  633 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Ayanna-Sarai Darrington   =  +4.13      218  |   +1.62  495 |   +2.51  122 |  +28.95  136 |  Arizona St.
 202  Tianna Chambers           =  +4.13      376  |   +1.61  500 |   +2.52  120 |  +29.30  128 |  Alabama
 203  Olivia Vukosa             =  +4.11      231  |   +0.80  933 |   +3.31   37 |  +15.40  492 |  UConn
 204  Madison St. Rose          =  +4.09      461  |   +4.10   47 |   -0.02 1649 |  +18.72  386 |  Notre Dame
 205  Meredith Mayes            =  +4.08      175  |   +2.57  219 |   +1.51  423 |  +24.69  223 |  Abilene Christian
 206  Meredith Venner           =  +4.07      292  |   +2.92  157 |   +1.15  623 |  +26.52  183 |  Pittsburgh
 207  Khamil Pierre             =  +4.07      460  |   +3.46   94 |   +0.61 1037 |  +12.19  625 |  NC State
 208  Caliyah DeVillasee        =  +4.07      427  |   +2.65  206 |   +1.42  464 |   +9.03  783 |  Cincinnati
 209  Jhai Johnson              =  +4.07      269  |   +2.91  159 |   +1.16  612 |  +36.68   41 |  Vanderbilt
 210  Bella Hines               =  +4.05      287  |   +1.97  365 |   +2.08  222 |  +32.17   86 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Stailee Heard             =  +4.05      436  |   +2.96  149 |   +1.09  662 |  +20.92  311 |  Oklahoma St.
 212  Lili Krasovec             =  +4.05      359  |   +1.48  568 |   +2.57  110 |  +27.04  169 |  Butler
 213  Taliyah Henderson         =  +4.05      351  |   +1.66  479 |   +2.39  142 |  +19.95  345 |  Clemson
 214  Jordan Speiser            =  +4.05      381  |   +2.43  254 |   +1.62  375 |  +23.61  249 |  Oklahoma
 215  Melissa Guillet           =  +4.03      313  |   +3.41  101 |   +0.62 1031 |  +24.40  231 |  Mississippi St.
 216  Mara Braun                =  +4.02      403  |   +3.17  130 |   +0.85  839 |  +25.81  204 |  Minnesota
 217  Brooke Moore              =  +4.02      258  |   +1.69  462 |   +2.33  159 |  +25.67  207 |  St. John's (NY)
 218  Kennedie Shuler           =  +4.01      419  |   +2.47  246 |   +1.55  401 |   +7.01  913 |  Oregon St.
 219  Claire O'Connor           =  +4.01      209  |   +2.56  221 |   +1.46  451 |  +21.49  293 |  Colorado
 220  Taryn Barbot              =  +4.00      508  |   +2.81  178 |   +1.19  591 |  +20.57  325 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Maddi Stewart             =  +3.98      177  |   +0.97  819 |   +3.01   54 |  +37.37   37 |  Nebraska
 222  Kenzie Hare               =  +3.98      435  |   +2.14  316 |   +1.84  302 |  +21.30  299 |  Indiana
 223  Olivia Hutcherson         =  +3.97      373  |   +1.60  503 |   +2.37  151 |   +9.92  723 |  Princeton
 224  Shawnee Nordstrom         =  +3.97      381  |   +2.50  233 |   +1.47  446 |  +11.62  637 |  LMU (CA)
 225  Sara Okeke                =  +3.96      336  |   +3.60   82 |   +0.35 1258 |  +28.68  142 |  Southern California
 226  Carys Baker               =  +3.95      329  |   +1.92  387 |   +2.04  234 |  +31.37   95 |  Louisville
 227  Fatou Diakite             =  +3.95      338  |   +3.26  115 |   +0.69  973 |  +17.15  438 |  South Fla.
 228  Fatmata Janneh            =  +3.95      342  |   +2.88  166 |   +1.07  678 |  +26.50  185 |  Tennessee
 229  Ace Austin                =  +3.94      530  |   +3.33  108 |   +0.61 1039 |  +25.58  209 |  Alabama
 230  Sienna Harvey             =  +3.93      407  |   +1.74  441 |   +2.18  194 |  +15.76  481 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Kennadi Williams          =  +3.92      243  |   +0.74  974 |   +3.18   46 |  +31.83   88 |  Nebraska
 232  Ashlyn Koupal             =  +3.91      259  |   +3.11  136 |   +0.80  881 |  +29.33  126 |  Nebraska
 233  Lety Vasconcelos          =  +3.91      227  |   +1.20  700 |   +2.71   95 |  +37.17   39 |  Illinois
 234  Jada Richard              =  +3.89      434  |   +2.15  314 |   +1.74  334 |  +22.42  276 |  Ole Miss
 235  Laia Conesa               =  +3.89      341  |   +2.84  175 |   +1.05  691 |  +17.50  425 |  Utah
 236  Nevaeh Foster             =  +3.89      414  |   +1.81  422 |   +2.08  224 |  +14.65  514 |  UIC
 237  Ny'Ceara Pryor            =  +3.89      469  |   +2.15  312 |   +1.73  341 |  +18.87  378 |  St. John's (NY)
 238  Evalyse Cole              =  +3.88      315  |   +1.03  792 |   +2.86   72 |   +9.44  755 |  Toledo
 239  Alexia Weaver             =  +3.87      387  |   +2.33  270 |   +1.54  403 |  +18.62  391 |  Louisiana Tech
 240  Lainie Douglas            =  +3.85      364  |   +2.94  155 |   +0.92  791 |  +12.14  626 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Johnea Donahue            =  +3.85      427  |   +3.74   68 |   +0.11 1513 |   +9.73  740 |  Georgetown
 242  Justine Loubens           =  +3.84      123  |   +1.97  366 |   +1.87  295 |  +42.24   15 |  South Carolina
 243  Nevaeh Jackson            =  +3.84      465  |   +1.59  510 |   +2.25  179 |  +24.59  225 |  Butler
 244  Alisa Williams            =  +3.83      247  |   +2.29  279 |   +1.55  402 |  +26.04  196 |  Indiana
 245  Avary Cain                =  +3.83      429  |   +3.10  137 |   +0.72  947 |  +13.71  552 |  Oregon
 246  Ambrosia Cole             =  +3.83      428  |   +1.48  561 |   +2.34  157 |  +14.01  541 |  Texas Tech
 247  Tanja Valancic            =  +3.82      391  |   +2.47  243 |   +1.35  499 |   +2.44 1277 |  Washington St.
 248  Nya Smith                 =  +3.82      455  |   +1.82  416 |   +2.00  250 |  +20.08  340 |  Georgia
 249  Brooke Quarles-Daniels    =  +3.81      139  |   +1.63  488 |   +2.17  201 |  +37.92   34 |  South Carolina
 250  Divine Tumba              =  +3.80      219  |   +1.62  494 |   +2.18  193 |  +22.56  275 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Elodie Lutbert            =  +3.80      371  |   +2.57  218 |   +1.23  567 |  +13.60  557 |  Houston
 252  Rylie Theuerkauf          =  +3.80      296  |   +2.06  343 |   +1.73  344 |  +27.42  165 |  Tennessee
 253  Addison Harris            =  +3.79      234  |   -0.17 1725 |   +3.96   12 |  +11.05  661 |  Montana St.
 254  Mary Moses Amaniyo        =  +3.79      297  |   +1.30  650 |   +2.49  126 |   +9.81  735 |  UTEP
 255  Kayla Nelms               =  +3.79      215  |   +3.45   95 |   +0.34 1272 |  +29.95  113 |  Baylor
 256  Emilee Skinner            =  +3.78      244  |   +2.25  286 |   +1.53  414 |  +13.97  542 |  Duke
 257  Rhyan Mogel               =  +3.76      317  |   +1.53  539 |   +2.23  183 |  +13.70  553 |  Portland
 258  Skye Owen                 =  +3.76      283  |   +2.20  298 |   +1.56  396 |  +24.45  229 |  Florida
 259  Cearah Parchment          =  +3.76      166  |   +2.73  192 |   +1.02  707 |  +38.24   32 |  Illinois
 260  Ariyana Cradle            =  +3.75      221  |   +1.83  410 |   +1.92  276 |  +31.24   97 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Savannah Catalon          =  +3.75      463  |   +1.37  627 |   +2.38  145 |   +5.76 1009 |  Seton Hall
 262  Edina Strausz             =  +3.75      337  |   +1.27  660 |   +2.48  129 |  +21.13  302 |  Tulane
 263  Ja'Mia Harris             =  +3.74      397  |   +2.00  358 |   +1.74  336 |  +13.08  583 |  Auburn
 264  Aliyahna Morris           =  +3.74      363  |   +2.50  237 |   +1.24  561 |  +10.36  700 |  Arizona
 265  Mecailin Marshall         =  +3.72      299  |   +2.34  267 |   +1.38  486 |  +15.89  479 |  Colorado
 266  Camille Williams          =  +3.71      128  |   +2.87  168 |   +0.84  860 |  +44.28    9 |  TCU
 267  Trinity Jones             =  +3.70      297  |   +0.95  830 |   +2.75   88 |  +20.35  331 |  Maryland
 268  Taryn Sides               =  +3.69      491  |   +0.71  995 |   +2.99   58 |  +15.98  477 |  Kansas St.
 269  Logan Nissley             =  +3.69      209  |   +3.09  140 |   +0.59 1053 |  +27.72  158 |  Nebraska
 270  Anaya Hardy               =  +3.68      409  |   +1.83  415 |   +1.86  296 |  +18.41  398 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Arianna Roberson          =  +3.68      261  |   +2.28  280 |   +1.40  480 |  +12.29  619 |  Duke
 272  Aryss Macktoon            =  +3.68      196  |   +1.91  389 |   +1.77  322 |  +28.15  149 |  Mississippi St.
 273  Lola Donez                =  +3.67      353  |   +1.41  605 |   +2.26  175 |  +17.64  418 |  Fresno St.
 274  Ryann Bennett             =  +3.66      264  |   +3.24  118 |   +0.42 1185 |  +25.46  212 |  Southern California
 275  Fliss Henderson           =  +3.65      376  |   +2.25  287 |   +1.40  476 |   +7.99  846 |  Columbia
 276  Madison O'Connor          =  +3.64      177  |   +0.52 1144 |   +3.12   47 |  +14.99  503 |  Montana St.
 277  Ari Long                  =  +3.63      493  |   +1.87  400 |   +1.77  327 |  +10.96  663 |  Oregon
 278  Jill Jekot                =  +3.62      313  |   +2.09  337 |   +1.53  410 |   +4.31 1130 |  Saint Joseph's
 279  Julia Scott               =  +3.61      238  |   +2.13  320 |   +1.48  432 |  +23.00  265 |  Clemson
 280  Marta Llompart            =  +3.61      440  |   +2.01  355 |   +1.59  384 |  +11.80  634 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Camdyn Nelson             =  +3.58      469  |   +2.64  209 |   +0.95  767 |   +8.71  803 |  Northwestern
 282  Oluchi Okananwa           =  +3.58      324  |   +2.94  153 |   +0.64 1019 |  +18.84  382 |  Maryland
 283  Jamison Philip            =  +3.58      219  |   +0.76  960 |   +2.82   74 |  +13.06  584 |  Montana St.
 284  Rusne Augustinaite        =  +3.57      275  |   +1.50  555 |   +2.08  225 |  +22.20  279 |  Clemson
 285  Taliah Scott              =  +3.57      418  |   +3.01  145 |   +0.56 1075 |  +25.34  214 |  Baylor
 286  Saniyah King              =  +3.57      362  |   +0.75  963 |   +2.82   75 |   +8.67  806 |  Seton Hall
 287  Moriah Murray             =  +3.56      407  |   +3.20  124 |   +0.36 1247 |  +17.03  444 |  Florida
 288  Zoe Best                  =  +3.56      329  |   +1.60  505 |   +1.96  263 |   +6.00  994 |  Charlotte
 289  Kennedy Sanders           =  +3.56      312  |   +2.38  257 |   +1.17  600 |  +15.41  490 |  Colorado
 290  Rachael Okokoh            =  +3.53      221  |   +0.49 1166 |   +3.04   52 |  +30.41  106 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Macie Arzner              =  +3.53      264  |   +1.21  696 |   +2.33  160 |  +23.44  256 |  Pittsburgh
 292  Adeang Ring               =  +3.52      225  |   +1.67  470 |   +1.85  300 |  +16.63  456 |  Virginia
 293  Giselle Janowski          =  +3.51      241  |   +1.58  515 |   +1.92  274 |  +23.57  251 |  Wisconsin
 294  Katie Fiso                =  +3.50      562  |   +3.56   84 |   -0.06 1687 |  +10.18  706 |  Oregon
 295  Gracie Merkle             =  +3.50      250  |   +2.55  224 |   +0.95  764 |  +29.29  129 |  Minnesota
 296  Madison Greene            =  +3.50      290  |   +1.38  623 |   +2.12  213 |  +31.73   90 |  Vanderbilt
 297  Lucia Yenes               =  +3.49      304  |   +2.88  164 |   +0.61 1036 |  +12.35  612 |  San Francisco
 298  Malia Samuels             =  +3.48      426  |   +1.70  456 |   +1.78  319 |  +20.58  323 |  Indiana
 299  Janeya Grant              =  +3.48      369  |   +1.40  608 |   +2.08  221 |  +19.68  349 |  St. John's (NY)
 300  Jailyn Banks              =  +3.48      340  |   +1.22  684 |   +2.26  176 |  +20.80  316 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  McKenna Johnson           =  +3.47      302  |   +2.50  238 |   +0.97  743 |  +11.66  636 |  Green Bay
 302  Macie Phifer              =  +3.46      301  |   +1.16  724 |   +2.30  168 |  +21.81  286 |  Mississippi St.
 303  Marya Boiko               =  +3.46      146  |   +1.43  595 |   +2.03  237 |  +35.96   46 |  Maryland
 304  Brynn McGaughy            =  +3.46      337  |   +2.09  334 |   +1.36  495 |  +27.04  170 |  Washington
 305  Savannah Henderson        =  +3.46      325  |   +2.76  189 |   +0.70  968 |  +18.43  397 |  Florida St.
 306  Nikki Kerstein            =  +3.45      202  |   +1.79  431 |   +1.66  363 |  +28.23  148 |  Wisconsin
 307  Martina Borrellas         =  +3.44      327  |   +2.67  201 |   +0.77  904 |  +19.01  371 |  Rhode Island
 308  Brooke Carlson            =  +3.44      245  |   +2.15  311 |   +1.28  540 |  +26.67  179 |  Washington
 309  Delanie Hill              =  +3.44      382  |   +2.47  244 |   +0.97  751 |  +17.45  429 |  Rhode Island
 310  Ashley Knox               =  +3.43      160  |   +2.78  184 |   +0.64 1010 |  +22.34  277 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Kaleo Anderson            =  +3.42      286  |   +1.03  789 |   +2.39  144 |  +26.36  188 |  Virginia Tech
 312  Adaline Sheplee           =  +3.41      356  |   +2.78  187 |   +0.63 1023 |  +17.54  423 |  Wisconsin
 313  Stefanie Ingram           =  +3.39      433  |   +3.20  125 |   +0.19 1434 |  +14.15  536 |  South Fla.
 314  Edie Clarke               =  +3.39      327  |   +0.85  901 |   +2.54  116 |  +16.68  452 |  Clemson
 315  Khyala Ngodu              =  +3.38      324  |   +2.05  346 |   +1.33  506 |  +17.59  419 |  West Virginia
 316  Dora Toman                =  +3.38      338  |   +2.20  297 |   +1.19  594 |  +18.85  381 |  Tulsa
 317  Shannon Dowell            =  +3.38      353  |   +1.19  709 |   +2.19  189 |  +17.74  415 |  California
 318  Kiyomi McMiller           =  +3.37      283  |   +1.72  445 |   +1.65  364 |  +12.50  606 |  Florida
 319  Brihanna Crittendon       =  +3.37      231  |   +0.79  940 |   +2.58  108 |  +30.97  101 |  Texas
 320  Carter McCray             =  +3.37      170  |   +2.32  273 |   +1.05  692 |  +26.82  178 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Dakota Howard             =  +3.36      312  |   +0.95  824 |   +2.41  138 |  +22.67  272 |  Georgia
 322  Aiyana Mitchell           =  +3.36      279  |   +1.38  618 |   +1.98  255 |  +32.90   78 |  Vanderbilt
 323  Saniya Jackson            =  +3.36      438  |   +1.53  537 |   +1.83  305 |  +24.19  235 |  Butler
 324  Reese Ross                =  +3.36      361  |   +2.47  247 |   +0.89  808 |  +27.17  167 |  Baylor
 325  Rylee Little              =  +3.36      251  |   +2.10  333 |   +1.26  549 |  +20.81  315 |  Utah
 326  Addison Deal              =  +3.35      369  |   +3.17  128 |   +0.17 1450 |  +18.52  394 |  Wisconsin
 327  Filipa Barros             =  +3.35      391  |   +2.36  259 |   +0.99  730 |  +15.28  496 |  Utah
 328  Jocelyn Faison            =  +3.34      226  |   +1.08  762 |   +2.26  174 |  +23.46  255 |  Iowa
 329  Ellie Muller              =  +3.34      286  |   +3.17  129 |   +0.17 1452 |  +17.64  417 |  Missouri
 330  Lay Fantroy               =  +3.34      395  |   +1.10  749 |   +2.24  180 |  +20.57  324 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Ky'She Lunan              =  +3.33      378  |   +1.41  604 |   +1.93  273 |  +14.02  540 |  NC State
 332  Meeyah Green              =  +3.33      197  |   +2.21  295 |   +1.12  639 |  +26.61  180 |  Clemson
 333  Talexa Weeter             =  +3.32      184  |   +1.52  547 |   +1.80  313 |  +27.59  160 |  Oklahoma St.
 334  Nene Ndiaye               =  +3.30      411  |   +2.72  197 |   +0.59 1059 |  +20.65  319 |  Oklahoma St.
 335  Sofia Ceppellotti         =  +3.30      409  |   +2.46  250 |   +0.84  852 |  +21.08  304 |  Texas St.
 336  Emilee Fox                =  +3.30      338  |   +3.66   73 |   -0.37 1967 |   +5.12 1068 |  South Dakota St.
 337  Cali Smallwood            =  +3.29      235  |   +2.58  216 |   +0.71  956 |  +25.58  208 |  Mississippi St.
 338  Alicia Courthiau          =  +3.29      341  |   +2.50  234 |   +0.79  896 |  +17.81  411 |  Wisconsin
 339  Mary-Anna Asare           =  +3.26      477  |   +2.72  195 |   +0.54 1092 |   +9.93  722 |  Virginia
 340  Taliyah Parker            =  +3.26      243  |   +0.70 1004 |   +2.56  113 |  +22.66  273 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Lara Somfai               =  +3.25      342  |   +1.83  412 |   +1.42  465 |  +28.42  146 |  TCU
 342  Blessing Adebanjo         =  +3.25      265  |   +0.31 1297 |   +2.94   63 |  +24.02  239 |  Georgia
 343  Emily Fisher              =  +3.24      190  |   +1.22  685 |   +2.02  245 |  +30.16  108 |  Nebraska
 344  Ehis Etute                =  +3.23      481  |   +3.22  121 |   +0.01 1610 |  +11.31  653 |  Oregon
 345  Mekhia Chase              =  +3.22      383  |   +2.72  196 |   +0.51 1112 |  +16.53  458 |  Fresno St.
 346  Brianna McDermott         =  +3.22      262  |   +1.75  440 |   +1.47  441 |   +4.44 1121 |  Holy Cross
 347  Addison Baxter            =  +3.21      349  |   +1.67  469 |   +1.54  407 |   +9.69  742 |  Miami (OH)
 348  Aneisha Scott             =  +3.20      450  |   +3.11  135 |   +0.08 1542 |  +14.40  526 |  Richmond
 349  Reniya Kelly              =  +3.20      390  |   +1.94  378 |   +1.26  551 |  +14.94  504 |  North Carolina
 350  Trista Fayta              =  +3.19      421  |   +2.33  269 |   +0.86  830 |  +13.19  575 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Keira Lindemans           =  +3.18      180  |   +2.51  232 |   +0.68  987 |  +10.42  697 |  Oregon St.
 352  Mary Ashley Stevenson     =  +3.18      374  |   +1.54  536 |   +1.64  367 |   +9.19  771 |  Columbia
 353  Olivia Jones              =  +3.18      439  |   +2.54  226 |   +0.63 1020 |   +4.66 1106 |  Harvard
 354  Prasayus Notoa            =  +3.17      334  |   +1.79  430 |   +1.38  483 |  +19.27  359 |  BYU
 355  Katie Vasecka             =  +3.17      336  |   +2.16  309 |   +1.02  708 |   +4.17 1137 |  South Dakota St.
 356  Ksenija Scepanovic        =  +3.17      377  |   +1.20  701 |   +1.98  257 |   +8.16  830 |  Seton Hall
 357  Ruby Whitehorn            =  +3.17      411  |   +1.70  457 |   +1.47  445 |  +21.47  294 |  Arizona St.
 358  Allison Heathcock         =  +3.15      374  |   +1.47  572 |   +1.68  357 |   +4.22 1132 |  Creighton
 359  Emma Troxell              =  +3.15      209  |   +2.08  339 |   +1.07  674 |  +20.63  320 |  Abilene Christian
 360  Reychel Douglas           =  +3.15      185  |   +1.07  767 |   +2.08  223 |  +22.80  268 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Clare Coyle               =  +3.15      435  |   +1.08  764 |   +2.07  228 |  +10.76  679 |  Furman
 362  Arisa Ihara               =  +3.12      393  |   +2.73  193 |   +0.39 1219 |  +15.45  489 |  Richmond
 363  Knisha Godfrey            =  +3.11      254  |   +1.47  570 |   +1.64  369 |  +27.93  153 |  Ole Miss
 364  Halli Poock               =  +3.11      483  |   +4.31   38 |   -1.19 2688 |  +13.74  551 |  Murray St.
 365  Chloe Sotell              =  +3.11      144  |   +1.86  402 |   +1.25  555 |  +37.13   40 |  Maryland
 366  Marley Washenitz          =  +3.11      240  |   +2.73  191 |   +0.37 1239 |   +6.96  920 |  UNLV
 367  Addy Brown                =  +3.10      295  |   +1.96  372 |   +1.14  627 |  +15.15  499 |  UCLA
 368  Payton Hull               =  +3.10      271  |   +1.63  491 |   +1.48  438 |  +17.85  410 |  Abilene Christian
 369  Rainey Welson             =  +3.10      229  |   +1.21  693 |   +1.89  288 |  +20.09  339 |  Maryland
 370  Jess Ross                 =  +3.09      291  |   +1.88  398 |   +1.22  573 |   +6.85  929 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Mataya Gayle              =  +3.08      376  |   +2.81  181 |   +0.27 1336 |   +9.74  739 |  Penn
 372  Erin Woodson              =  +3.08      215  |   +2.23  289 |   +0.85  843 |  +17.51  424 |  Abilene Christian
 373  Leah Harmon               =  +3.07      298  |   +2.28  281 |   +0.80  882 |  +27.51  163 |  Minnesota
 374  Olivia Hamlin             =  +3.07      418  |   +2.76  188 |   +0.31 1298 |  +18.08  407 |  BYU
 375  Lourdes Da Silva Costa    =  +3.07      393  |   +1.26  662 |   +1.81  309 |  +10.84  675 |  George Mason
 376  Nyla Brooks               =  +3.06      475  |   +2.44  252 |   +0.62 1029 |  +15.14  500 |  North Carolina
 377  Kassie Ingram             =  +3.06      340  |   +1.31  646 |   +1.75  328 |  +10.08  712 |  Marshall
 378  Ellie Brueggemann         =  +3.04      231  |   +3.77   66 |   -0.72 2313 |  +21.31  297 |  Oklahoma St.
 379  Kendall Puryear           =  +3.04      330  |   +1.43  593 |   +1.61  376 |  +13.46  565 |  South Fla.
 380  Madalena Amaro            =  +3.04      360  |   +0.87  884 |   +2.17  199 |  +12.22  623 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jaida Civil               =  +3.04      356  |   +1.79  432 |   +1.25  554 |  +23.46  254 |  Ole Miss
 382  Mya Pauldo                =  +3.04      304  |   +0.61 1087 |   +2.43  134 |  +21.21  300 |  Rutgers
 383  Tori Schlagel             =  +3.04      329  |   +2.37  258 |   +0.67  992 |   +8.66  807 |  South Dakota
 384  Kierra Morrow             =  +3.03      281  |   +0.65 1046 |   +2.38  146 |   +9.37  761 |  Elon
 385  Tjasa Turnsek             =  +3.03      350  |   +1.24  675 |   +1.79  316 |  +14.91  508 |  Iowa St.
 386  Bralyah Miller            =  +3.03      143  |   +2.14  315 |   +0.89  814 |  +14.18  534 |  North Texas
 387  Katie Collins             =  +3.03      380  |   +2.11  325 |   +0.91  794 |   +9.68  743 |  Penn
 388  Lilyana Fontcha           =  +3.02      234  |   +0.33 1283 |   +2.69   96 |  +16.46  462 |  New Mexico St.
 389  Keziah Lofton             =  +3.02      113  |   +1.03  790 |   +1.99  253 |  +43.58   12 |  Oklahoma
 390  Leah Philpotts            =  +3.02      262  |   +0.14 1431 |   +2.88   70 |  +10.09  711 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Jade Weathersby           =  +2.99      205  |   +1.53  546 |   +1.46  448 |  +13.16  578 |  Florida
 392  Emma Risch                =  +2.99      300  |   +1.90  390 |   +1.09  666 |  +16.03  473 |  Florida St.
 393  Ashlinn James             =  +2.99      177  |   +1.53  545 |   +1.46  449 |  +27.84  154 |  Indiana
 394  Jianna Morris             =  +2.98      456  |   +3.43   96 |   -0.45 2065 |  +12.80  593 |  Arkansas
 395  Leia Edwards              =  +2.98      233  |   +2.13  318 |   +0.86  832 |   +5.63 1022 |  Lehigh
 396  Ines Noguero              =  +2.98      336  |   +1.80  425 |   +1.18  597 |   +5.56 1027 |  Georgia Tech
 397  Olivia Jones              =  +2.97      386  |   +1.88  395 |   +1.09  667 |  +29.46  124 |  Vanderbilt
 398  Syvannah Dawson           =  +2.97      294  |   +2.05  347 |   +0.92  788 |  +20.60  322 |  St. John's (NY)
 399  Tatum Greene              =  +2.97      348  |   +0.95  829 |   +2.01  246 |  +16.21  469 |  Florida St.
 400  Zennia Thomas             =  +2.97      305  |   +2.16  308 |   +0.81  874 |  +24.14  238 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Albina Syla               =  +2.96      268  |   +1.96  373 |   +1.01  716 |  +21.75  287 |  California
 402  Bonnie Deas               =  +2.96      218  |   +1.13  734 |   +1.83  303 |  +23.91  243 |  UCLA
 403  Grace Oliver              =  +2.96      319  |   +2.11  326 |   +0.85  840 |   +7.04  905 |  Boston College
 404  Gigi Bower                =  +2.96      165  |   +1.53  540 |   +1.43  462 |  +11.55  642 |  Ohio
 405  Riley Makalusky           =  +2.95      215  |   +1.53  542 |   +1.43  463 |  +26.47  186 |  Tennessee
 406  Khady Leye                =  +2.95      382  |   +3.39  102 |   -0.43 2050 |  +10.89  667 |  NC State
 407  Jordin Blackmon           =  +2.95      306  |   +1.25  668 |   +1.70  351 |  +18.93  376 |  Rice
 408  Kelsey Joens              =  +2.95      404  |   +2.02  354 |   +0.93  774 |   +1.58 1358 |  Villanova
 409  Ahrray Young              =  +2.94      278  |   +1.03  793 |   +1.91  279 |   +9.26  768 |  UC Irvine
 410  Maddyn Greenway           =  +2.93      207  |   +1.47  569 |   +1.46  450 |  +35.73   49 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Kaety L'Amoreaux          =  +2.93      497  |   +2.46  249 |   +0.47 1145 |  +13.86  546 |  Fairfield
 412  Jaylah Lampley            =  +2.93      427  |   +1.80  424 |   +1.12  641 |  +20.35  332 |  Rutgers
 413  Taylor Barbot             =  +2.92      460  |   +1.97  364 |   +0.95  766 |  +19.68  351 |  Pittsburgh
 414  Mya Babbitt               =  +2.92      301  |   +2.18  299 |   +0.74  932 |  +17.33  433 |  Iowa St.
 415  Elisa Mevius              =  +2.92      408  |   +2.49  241 |   +0.43 1180 |   +8.91  790 |  Green Bay
 416  Anete Adler               =  +2.91      107  |   +1.80  427 |   +1.12  647 |  +27.04  171 |  Colorado
 417  Kimora Fields             =  +2.91      252  |   +1.94  377 |   +0.98  740 |  +20.90  313 |  Clemson
 418  Alyssa Latham             =  +2.91      302  |   +1.94  375 |   +0.97  744 |  +24.78  222 |  Virginia Tech
 419  Maddy Skorupski           =  +2.91      433  |   +2.81  179 |   +0.10 1528 |   +8.49  817 |  Green Bay
 420  Grace McCallop            =  +2.89      199  |   +0.71  993 |   +2.18  196 |  +21.60  289 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Emma Broliron             =  +2.89      181  |   +1.22  687 |   +1.67  358 |  +26.33  189 |  Michigan St.
 422  Jaecy Eggers              =  +2.88      351  |   +3.10  138 |   -0.21 1841 |   +9.58  747 |  Eastern Wash.
 423  Rhema Collins             =  +2.88      273  |   +1.77  436 |   +1.11  650 |  +13.30  571 |  Texas Tech
 424  Caitlin Kramer            =  +2.88      440  |   +1.38  620 |   +1.50  426 |  +14.39  527 |  Colorado St.
 425  Maysen Hill               =  +2.86      305  |   +1.84  409 |   +1.03  705 |  +25.96  198 |  Pittsburgh
 426  Keanna Salave'a           =  +2.86      281  |   +1.17  716 |   +1.69  353 |  +16.85  447 |  Idaho
 427  Mia Moore                 =  +2.86      426  |   +1.43  591 |   +1.43  460 |  +16.46  461 |  Clemson
 428  Ayanna Franks             =  +2.86      359  |   +1.84  406 |   +1.01  713 |   +6.12  988 |  Massachusetts
 429  Lainey Spear              =  +2.86      285  |   +1.69  461 |   +1.17  608 |  +12.98  587 |  Portland
 430  Vivian Iwuchukwu          =  +2.86      387  |   +2.66  204 |   +0.20 1419 |  +15.65  483 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Shayla Smith              =  +2.85      389  |   +1.53  541 |   +1.33  509 |   +5.51 1032 |  Temple
 432  Aga Makurat               =  +2.85      408  |   +1.70  454 |   +1.15  625 |  +14.31  529 |  Florida St.
 433  Ady Ketterhagen           =  +2.85      113  |   +0.78  945 |   +2.07  227 |  +19.23  362 |  Green Bay
 434  Ashanti Fox               =  +2.85      400  |   +2.05  345 |   +0.80  883 |   +6.65  943 |  Elon
 435  Danyella Mporokoso        =  +2.85      359  |   +3.27  111 |   -0.42 2038 |  +14.27  533 |  Illinois St.
 436  Journey Houston           =  +2.84      263  |   +2.32  272 |   +0.52 1107 |  +20.45  328 |  Iowa
 437  Taylee Chirrick           =  +2.84      309  |   +0.39 1243 |   +2.45  132 |   +6.87  928 |  Montana St.
 438  Sa'Mya Wyatt              =  +2.83      362  |   +1.94  376 |   +0.89  810 |  +19.41  355 |  St. John's (NY)
 439  Vernell Atamah            =  +2.83      220  |   +1.60  507 |   +1.24  563 |  +36.22   44 |  Vanderbilt
 440  Sophie Burrows            =  +2.82      305  |   +3.42   99 |   -0.60 2202 |  +19.13  366 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Erica Gribble             =  +2.81      112  |   +1.93  380 |   +0.88  815 |  +29.60  121 |  Virginia
 442  Mariah Clayton            =  +2.80      281  |   +1.60  502 |   +1.20  585 |  +14.46  522 |  Southern Miss.
 443  Paige Kohler              =  +2.80      294  |   +1.01  800 |   +1.79  314 |  +15.16  498 |  Fairfield
 444  Hope Hassmann             =  +2.80      350  |   +2.52  227 |   +0.28 1332 |  +14.67  512 |  Idaho
 445  Jana Sallman              =  +2.79      241  |   +1.59  512 |   +1.21  579 |  +11.07  660 |  Grand Canyon
 446  EJ Bender                 =  +2.79      216  |   +2.81  180 |   -0.01 1648 |   +5.59 1023 |  Villanova
 447  Eva Hamlil                =  +2.79      224  |   +1.41  602 |   +1.38  490 |  +16.13  471 |  New Mexico St.
 448  Nuria Jurjo               =  +2.78      294  |   +1.27  659 |   +1.52  420 |  +12.03  630 |  Miami (OH)
 449  Tateyoina Harris          =  +2.76      323  |   +1.36  629 |   +1.41  473 |   +3.04 1229 |  Coastal Carolina
 450  Louann Battiston          =  +2.76      442  |   +0.05 1517 |   +2.71   93 |  +14.92  507 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Bree Robinson             =  +2.75      458  |   +0.85  903 |   +1.90  285 |  +12.41  608 |  James Madison
 452  Pania Davis               =  +2.75      131  |   +1.88  397 |   +0.87  823 |  +34.75   65 |  Southern California
 453  Deniya Prawl              =  +2.75      164  |   +0.38 1249 |   +2.36  152 |  +29.83  116 |  Louisville
 454  Raina Tomasicka           =  +2.75      323  |   +0.52 1149 |   +2.23  182 |  +13.78  548 |  New Mexico St.
 455  Júlia Garcia Roig         =  +2.75      367  |   +0.66 1041 |   +2.09  219 |   +8.69  805 |  Drexel
 456  Kalysta Martin            =  +2.75      253  |   +1.27  656 |   +1.47  440 |   +7.20  890 |  North Texas
 457  Mady Cartwright           =  +2.74      360  |   +1.59  513 |   +1.16  616 |  +17.80  412 |  Tulsa
 458  Shania James              =  +2.74      394  |   +1.16  723 |   +1.58  389 |  +10.11  709 |  SMU
 459  Sara Caetano              =  +2.73      339  |   +1.67  471 |   +1.06  680 |   +4.52 1114 |  Bowling Green
 460  Gabby White               =  +2.73      290  |   +1.93  381 |   +0.80  876 |  +18.72  387 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Lulu Twidale              =  +2.73      429  |   +2.31  275 |   +0.42 1191 |  +16.27  467 |  California
 462  Libby Hutton              =  +2.72      369  |   +2.88  167 |   -0.15 1772 |   +8.13  832 |  Boise St.
 463  Sydney Benally            =  +2.71      370  |   +1.71  448 |   +1.00  721 |  +18.79  383 |  BYU
 464  Grace Ezebilo             =  +2.71      445  |   +1.00  809 |   +1.70  349 |   +8.56  814 |  SMU
 465  Macie Mays                =  +2.70      325  |   +1.13  737 |   +1.58  392 |  +10.88  670 |  Missouri St.
 466  Mallory Heyer             =  +2.70      369  |   +2.60  213 |   +0.10 1522 |  +12.89  590 |  Oregon
 467  Amayah Garcia             =  +2.70      266  |   +1.74  442 |   +0.96  752 |  +25.43  213 |  Washington
 468  Kylie Torrence            =  +2.70      323  |   +0.53 1137 |   +2.16  206 |  +27.78  156 |  Alabama
 469  Makayla Presser-Palmer    =  +2.69      323  |   +0.92  851 |   +1.77  326 |   +9.78  737 |  Arizona
 470  Jacey Boesel              =  +2.67      256  |   +1.55  526 |   +1.12  644 |  +16.13  472 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Aaliyah Roberson          =  +2.67      373  |   +2.99  146 |   -0.32 1926 |  +26.28  190 |  Alabama
 472  Zoe Borter                =  +2.67      309  |   +0.92  850 |   +1.75  332 |  +10.28  702 |  UC Santa Barbara
 473  GiGi Battle               =  +2.67      222  |   +2.00  359 |   +0.67  993 |  +24.27  232 |  Indiana
 474  Jillian Huerter           =  +2.66      334  |   +2.51  230 |   +0.15 1464 |  +14.38  528 |  Fairfield
 475  Molly Lavin               =  +2.66      289  |   +1.12  740 |   +1.54  408 |  +10.66  686 |  Drexel
 476  Marie Outlay              =  +2.66      353  |   +0.46 1186 |   +2.19  188 |   +1.59 1355 |  Detroit Mercy
 477  Ally Sweeney              =  +2.65      482  |   +2.51  229 |   +0.14 1477 |  +13.21  574 |  Richmond
 478  Ruby Perkins              =  +2.65      390  |   +0.55 1130 |   +2.10  216 |  +16.77  450 |  California
 479  Breanna Williams          =  +2.65      226  |   +2.78  186 |   -0.13 1758 |  +14.29  531 |  Arizona
 480  Bergan Kinnebrew          =  +2.64      274  |   +1.33  641 |   +1.31  522 |   +2.67 1257 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Lily Zeinstra             =  +2.63      466  |   +1.55  529 |   +1.09  668 |   +0.01 1496 |  FGCU
 482  Maya Foz                  =  +2.62      298  |   +1.59  514 |   +1.04  698 |   +8.85  793 |  Grand Canyon
 483  Mafalda Monteiro          =  +2.61      271  |   +0.71  997 |   +1.91  280 |   +7.01  912 |  Bowling Green
 484  Sophie Swanson            =  +2.61      395  |   +1.98  362 |   +0.63 1028 |   +9.37  760 |  Dayton
 485  Addison Bjorn             =  +2.61      241  |   +2.85  174 |   -0.24 1865 |  +29.22  130 |  Texas
 486  Nylah Wilson              =  +2.60      222  |   +1.29  652 |   +1.30  525 |  +18.16  405 |  West Virginia
 487  Sitaya Fagan              =  +2.60      229  |   +1.80  426 |   +0.79  885 |  +25.81  205 |  Southern California
 488  Nevaeh Thomas             =  +2.58      414  |   +2.12  321 |   +0.46 1151 |  +12.76  595 |  Illinois St.
 489  Tayla Thomas              =  +2.58      236  |   +2.26  283 |   +0.32 1289 |  +26.56  182 |  Minnesota
 490  Callin Hake               =  +2.57      327  |   +1.69  460 |   +0.88  816 |  +18.61  392 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Vittoria Blasigh          =  +2.57      520  |   +2.16  305 |   +0.41 1203 |  +10.14  708 |  UCF
 492  Ines Goryanova            =  +2.56      173  |   +2.03  350 |   +0.54 1094 |  +34.54   66 |  Baylor
 493  Daniah Trammell           =  +2.56      249  |   +1.00  806 |   +1.56  395 |  +16.68  451 |  Arkansas
 494  Achol Akot                =  +2.56      270  |   +1.29  653 |   +1.27  542 |  +14.69  511 |  North Carolina
 495  Jessica Peterson          =  +2.56      369  |   +0.71  998 |   +1.86  297 |  +11.30  654 |  Auburn
 496  Taylor Barnes             =  +2.55      415  |   +1.56  523 |   +0.99  722 |  +16.16  470 |  California
 497  Maggie Mendelson          =  +2.55      307  |   +0.62 1079 |   +1.93  268 |   +9.08  779 |  Pepperdine
 498  Queen Ikhiuwu             =  +2.55      223  |   +0.74  968 |   +1.80  311 |  +20.30  333 |  Rhode Island
 499  Asha Sra                  =  +2.54      216  |   -0.07 1628 |   +2.61  103 |  +22.71  270 |  Tulane
 500  Meghan Schultz            =  +2.53      232  |   +0.61 1083 |   +1.92  275 |  +12.29  618 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Dionna Gray               =  +2.53      222  |   -0.36 1908 |   +2.88   69 |  +14.64  515 |  Arizona
 502  Alexia Bujold             =  +2.52      430  |   +1.56  525 |   +0.97  749 |   +2.03 1315 |  UAlbany
 503  Caya Smith                =  +2.52      332  |   +1.59  509 |   +0.93  775 |  +25.96  197 |  Oklahoma
 504  Anya McKenzie             =  +2.51      233  |   +1.44  585 |   +1.07  679 |  +12.24  622 |  New Hampshire
 505  Maya Anderson             =  +2.51      162  |   +0.72  990 |   +1.79  317 |  +29.69  119 |  Ole Miss
 506  Kate Hollifield           =  +2.51      322  |   +1.40  609 |   +1.11  652 |  +12.97  588 |  Western Caro.
 507  Heather Baymon            =  +2.51      351  |   +2.13  317 |   +0.38 1233 |   +1.48 1369 |  Northern Colo.
 508  Skylar Forbes             =  +2.50      367  |   +2.36  260 |   +0.15 1474 |  +15.29  494 |  West Virginia
 509  Riley Weiss               =  +2.50      467  |   +2.44  251 |   +0.06 1562 |   +7.05  901 |  Columbia
 510  Kierra Merchant           =  +2.50      244  |   +0.63 1062 |   +1.87  294 |   +2.38 1286 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Izzy Sullivan             =  +2.50      189  |   +1.46  580 |   +1.04  694 |   +2.92 1236 |  Nevada
 512  Jaya McClure              =  +2.49      107  |   +0.76  958 |   +1.74  338 |  +17.46  428 |  Miami (OH)
 513  Halle Vice                =  +2.49      145  |   +0.54 1134 |   +1.95  264 |  +17.17  436 |  Marquette
 514  Jacy Weisbrod             =  +2.49      179  |   +1.98  363 |   +0.50 1114 |  +24.87  221 |  Butler
 515  Brittani Wells            =  +2.48      397  |   +1.44  584 |   +1.04  696 |  +17.07  442 |  Louisiana Tech
 516  Josephine Fontana         =  +2.48      336  |   +1.55  527 |   +0.93  778 |  +16.00  476 |  Richmond
 517  Crystal Henderson         =  +2.48      473  |   +1.19  702 |   +1.29  538 |  +18.75  384 |  Texas St.
 518  Kendall Bennett           =  +2.48      435  |   +1.77  435 |   +0.71  963 |   +1.04 1407 |  Binghamton
 519  Jasia Ross                =  +2.48      224  |   +0.42 1216 |   +2.06  232 |   +9.34  763 |  Austin Peay
 520  Alicia Newell             =  +2.48      373  |   +1.47  571 |   +1.00  719 |   +6.56  948 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Julia Coleman             =  +2.47      402  |   +2.47  245 |   +0.00 1622 |  +13.18  576 |  UIC
 522  Aniah Smith               =  +2.47      220  |   +2.75  190 |   -0.29 1902 |   -0.37 1527 |  Jacksonville
 523  Saniyah Craig             =  +2.46      376  |   +1.87  399 |   +0.59 1057 |   +4.82 1096 |  Temple
 524  Petra Toman               =  +2.46      102  |   +1.12  744 |   +1.35  502 |  +35.27   57 |  Washington
 525  Aurora Sørbye             =  +2.44      388  |   +2.92  158 |   -0.48 2094 |  +10.33  701 |  Wake Forest
 526  Blanca Thomas             =  +2.44      224  |   +1.10  746 |   +1.33  508 |  +17.97  408 |  North Carolina
 527  Lily Carmody              =  +2.43      455  |   +1.79  429 |   +0.64 1016 |   +7.93  851 |  Northwestern
 528  Alexa Kinas               =  +2.43      420  |   +0.70 1003 |   +1.73  345 |  +17.05  443 |  Tulsa
 529  Kambree Taylor            =  +2.42      284  |   +0.91  859 |   +1.51  424 |  +18.25  402 |  BYU
 530  Quanirah Montague         =  +2.42      246  |   +0.77  947 |   +1.64  368 |  +10.88  669 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Destiny Thomas            =  +2.41      199  |   +2.79  183 |   -0.37 1978 |  +20.13  337 |  Murray St.
 532  Mailien Rolf              =  +2.41      362  |   +1.22  682 |   +1.18  596 |   +9.48  753 |  SMU
 533  Tiffany Barbosa           =  +2.41      179  |   +2.26  284 |   +0.15 1469 |  +14.57  519 |  Portland
 534  Kylie Buckley             =  +2.40      237  |   +1.24  676 |   +1.17  606 |  +10.73  684 |  St. Bonaventure
 535  Isi Etute                 =  +2.40      282  |   +1.85  403 |   +0.55 1088 |  +25.88  200 |  Texas
 536  Jana El Alfy              =  +2.40      168  |   +1.02  796 |   +1.38  489 |  +15.10  501 |  UConn
 537  Nadia Moore               =  +2.39      395  |   +1.41  606 |   +0.99  729 |   +8.08  838 |  Duquesne
 538  Lucía Martínez López      =  +2.39      203  |   +1.07  768 |   +1.32  514 |  +13.53  560 |  Miami (OH)
 539  Jordan Hunter             =  +2.39      324  |   +1.05  780 |   +1.34  504 |   +6.98  917 |  Memphis
 540  Divine Bourrage           =  +2.39      176  |   +1.25  669 |   +1.14  634 |  +35.33   55 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Meadow Roland             =  +2.38      249  |   +1.12  742 |   +1.26  545 |   +2.53 1272 |  UNLV
 542  Alisha Peavy              =  +2.38      312  |   +1.30  649 |   +1.09  670 |  +17.42  430 |  Tulsa
 543  Kaylah Turner             =  +2.38      402  |   +2.35  262 |   +0.03 1597 |   +3.89 1155 |  Temple
 544  Cassidy Geddes            =  +2.38      289  |   +0.06 1511 |   +2.32  163 |   +7.99  845 |  William & Mary
 545  Eris Lester               =  +2.38      193  |   +2.31  277 |   +0.06 1563 |  +16.97  445 |  Virginia
 546  S'Mya Nichols             =  +2.37      400  |   +1.43  589 |   +0.94  771 |   +8.33  822 |  Kansas
 547  Lauryn Madsen             =  +2.37      293  |   +1.05  776 |   +1.32  519 |   +7.04  903 |  UC Irvine
 548  Lauren Olsen              =  +2.37      356  |   +2.62  210 |   -0.25 1873 |   +8.19  829 |  California Baptist
 549  Johanna Potter            =  +2.37      233  |   +0.10 1470 |   +2.27  172 |   +9.31  766 |  Stony Brook
 550  Candy Edokpaigbe          =  +2.36      425  |   +0.49 1164 |   +1.87  291 |   +8.13  833 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Grace Kingery             =  +2.36      437  |   +0.98  813 |   +1.38  488 |   -2.05 1685 |  Ball St.
 552  Tutu Clayton              =  +2.36      425  |   +1.38  616 |   +0.98  739 |  +12.07  629 |  UIC
 553  Noa Morro                 =  +2.35      196  |   +0.17 1400 |   +2.18  197 |  +39.15   29 |  LSU
 554  Sintija Aukštikalnytė     =  +2.35      245  |   +2.09  336 |   +0.26 1355 |  +16.31  465 |  Virginia
 555  Rachel Thatcher           =  +2.35      376  |   +1.61  497 |   +0.73  935 |   +8.81  796 |  Penn
 556  Saniya Burks              =  +2.33      419  |   +1.47  574 |   +0.87  828 |  +18.97  375 |  Texas St.
 557  Alancia Ramsey            =  +2.33      290  |   +1.56  519 |   +0.77  910 |  +22.17  280 |  Pittsburgh
 558  Amor Harris               =  +2.33      205  |   +1.19  706 |   +1.14  631 |  +10.91  665 |  George Washington
 559  Milena Lund               =  +2.33      223  |   +2.23  290 |   +0.10 1531 |   +8.62  810 |  UMass Lowell
 560  Trynce Taylor             =  +2.32      256  |   +0.02 1543 |   +2.31  166 |  +16.27  466 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  TaTianna Stovall          =  +2.32      305  |   +1.83  411 |   +0.49 1124 |  +10.05  716 |  Chattanooga
 562  McKenzie Mathurin         =  +2.30      442  |   +3.35  106 |   -1.05 2595 |  +11.60  638 |  Missouri
 563  Riley Grohman             =  +2.29      228  |   +1.34  636 |   +0.96  759 |  +15.95  478 |  Abilene Christian
 564  Kate Novik                =  +2.29      316  |   +0.59 1096 |   +1.70  352 |  +14.43  525 |  South Fla.
 565  Ciara Byars               =  +2.29      102  |   +1.19  707 |   +1.11  655 |  +40.78   19 |  Michigan
 566  Anala Nelson              =  +2.29      344  |   +0.94  835 |   +1.35  501 |   +9.70  741 |  ETSU
 567  Tatum West                =  +2.29      316  |   +1.21  690 |   +1.07  676 |   +0.90 1416 |  Northern Colo.
 568  Zawadi Ogot               =  +2.28      284  |   +0.88  879 |   +1.40  475 |  +16.52  459 |  Fresno St.
 569  Peyton Gerdes             =  +2.27      396  |   +1.04  783 |   +1.23  565 |   +9.44  756 |  High Point
 570  Jelena Bulajic            =  +2.27      428  |   +1.90  391 |   +0.37 1235 |   +9.42  757 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Imani Lester              =  +2.27      226  |   +0.46 1194 |   +1.81  308 |  +20.48  327 |  Rutgers
 572  Blair Baugus              =  +2.26      483  |   +0.59 1095 |   +1.67  360 |   +3.45 1197 |  Middle Tenn.
 573  Alexis Bordas             =  +2.26      121  |   +0.82  917 |   +1.44  454 |  +29.18  132 |  West Virginia
 574  Ella Johnson              =  +2.25      208  |   -0.86 2322 |   +3.11   48 |   +7.66  867 |  Montana St.
 575  Chelby Jordan             =  +2.25      427  |   +1.81  423 |   +0.45 1160 |   -4.38 1900 |  Belmont
 576  Mackenzie Shivers         =  +2.25      138  |   +1.06  775 |   +1.20  587 |  +15.81  480 |  Oregon St.
 577  Ines Garcia Monje         =  +2.24      230  |   +0.78  946 |   +1.47  443 |   +8.65  809 |  Davidson
 578  Grace Ndubueze            =  +2.24      151  |   +0.64 1055 |   +1.60  382 |  +25.90  199 |  Mississippi St.
 579  LA Sneed                  =  +2.24      218  |   +2.01  357 |   +0.23 1387 |  +25.48  211 |  Oklahoma St.
 580  Julianna LaMendola        =  +2.24      322  |   +1.72  446 |   +0.52 1103 |   +8.91  791 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Brooke Coffey             =  +2.24      133  |   +0.28 1325 |   +1.96  261 |  +37.88   35 |  Alabama
 582  Lilli Onnela              =  +2.23      330  |   +0.85  897 |   +1.38  487 |   +2.17 1303 |  Davidson
 583  JBionna Robinson          =  +2.23      120  |   +0.04 1520 |   +2.19  191 |  +17.48  427 |  Georgetown
 584  Anna Shreeve              =  +2.23      257  |   -0.55 2083 |   +2.78   83 |   +7.23  886 |  Utah Valley
 585  Jayda Brown               =  +2.23      283  |   +0.12 1447 |   +2.11  215 |  +20.98  310 |  Tulane
 586  Abigail Wright            =  +2.23      396  |   +1.25  666 |   +0.97  742 |   +3.87 1157 |  Harvard
 587  Mackenzie Pettinelli      =  +2.23      295  |   +1.24  674 |   +0.99  726 |   +9.22  769 |  St. Bonaventure
 588  Delaney Gibb              =  +2.23      325  |   +1.81  419 |   +0.41 1199 |  +17.13  440 |  BYU
 589  Kyra Bruyndoncx           =  +2.23      374  |   +1.45  582 |   +0.78  901 |   +3.82 1163 |  Davidson
 590  Sa'Myah Smith             =  +2.23      292  |   +1.63  490 |   +0.60 1049 |  +22.79  269 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  McKenna Murphy            =  +2.22      376  |   +1.84  408 |   +0.39 1216 |  +14.04  539 |  Colorado St.
 592  Samantha Voll             =  +2.22      278  |   +1.31  644 |   +0.91  802 |   +3.16 1220 |  St. Thomas (MN)
 593  Divine Dibula             =  +2.22      252  |   +1.54  533 |   +0.68  984 |   +9.88  729 |  Monmouth
 594  Marisa Frost              =  +2.22      355  |   +2.50  236 |   -0.29 1899 |   +1.87 1327 |  North Dakota St.
 595  Eva Ruse                  =  +2.21      391  |   +2.02  353 |   +0.19 1435 |   +6.12  987 |  San Diego
 596  Logyn Greer               =  +2.20      322  |   +1.16  725 |   +1.05  693 |  +12.83  592 |  Colorado
 597  Destiny Agubata           =  +2.20      491  |   +1.83  414 |   +0.38 1231 |   +6.61  944 |  Georgetown
 598  Charnelle Hoof            =  +2.20      284  |   +0.02 1539 |   +2.18  195 |   +2.84 1246 |  Nicholls
 599  Maya Hernandez            =  +2.20      357  |   +1.44  587 |   +0.76  915 |   +8.58  812 |  LMU (CA)
 600  Cristina Parrella         =  +2.20      140  |   +0.57 1110 |   +1.63  372 |  +13.64  555 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Kennedy Austin            =  +2.19      270  |   +1.46  578 |   +0.73  939 |   +9.55  749 |  UMBC
 602  Anyla Herbert             =  +2.19      370  |   +1.52  549 |   +0.67  991 |   +6.78  933 |  Iona
 603  Brooke Walker             =  +2.19      156  |   +1.39  612 |   +0.80  878 |  +20.10  338 |  Colorado
 604  Jasmine Bascoe            =  +2.18      503  |   +2.07  342 |   +0.11 1508 |   +0.00 1497 |  Villanova
 605  Latazia Williamson        =  +2.18      291  |   +1.19  703 |   +0.98  731 |   +7.79  860 |  South Dakota
 606  Anna Liepina              =  +2.18      183  |   +1.14  729 |   +1.03  700 |  +25.84  202 |  Miami (FL)
 607  Amandine Amorich          =  +2.17      201  |   +0.14 1430 |   +2.03  238 |   +3.65 1180 |  Loyola Maryland
 608  MacKenzie Givens          =  +2.17      343  |   +1.53  538 |   +0.64 1018 |   +6.29  971 |  Marquette
 609  Chloe Spreen              =  +2.16      177  |   +1.21  691 |   +0.95  760 |  +12.96  589 |  Illinois St.
 610  Emily McElmurry           =  +2.16      315  |   +1.64  484 |   +0.52 1104 |   +9.40  758 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Gabby Spink               =  +2.16      270  |   +0.61 1080 |   +1.55  400 |   +6.21  979 |  Saint Louis
 612  Trystan James             =  +2.16      286  |   +2.56  220 |   -0.40 2007 |   +2.35 1289 |  UNLV
 613  Amy Terrian               =  +2.15      273  |   +0.55 1129 |   +1.61  378 |  +19.69  348 |  Michigan St.
 614  Brooklynn Renn            =  +2.15      264  |   +1.25  672 |   +0.90  803 |  +10.64  688 |  Kansas
 615  Aaliyah Blanchard         =  +2.15      425  |   +0.85  902 |   +1.30  531 |   +3.01 1230 |  Middle Tenn.
 616  Ebele Mbagwu              =  +2.15      105  |   +1.09  757 |   +1.06  682 |  +11.78  635 |  Montana St.
 617  Daniela López             =  +2.14      350  |   +0.28 1326 |   +1.87  292 |   +8.39  818 |  ETSU
 618  Olivia Johnston           =  +2.14      246  |   +0.17 1395 |   +1.97  258 |   +3.92 1151 |  Lehigh
 619  Maggie Warpus             =  +2.14      267  |   +0.89  866 |   +1.25  559 |   +6.44  958 |  Oregon St.
 620  Tahys Da Silva            =  +2.13      300  |   +0.68 1020 |   +1.45  453 |  +13.04  585 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Olivia Anderson           =  +2.13      179  |   +0.60 1091 |   +1.53  413 |  +13.34  569 |  UC Santa Barbara
 622  Ja'Quoia Jones-Brown      =  +2.13      292  |   +1.85  405 |   +0.28 1331 |  +15.40  491 |  James Madison
 623  Brooke Zartman            =  +2.12      173  |   -0.03 1585 |   +2.15  209 |  +17.49  426 |  Miami (OH)
 624  Aniah Alexis              =  +2.12      417  |   +0.19 1386 |   +1.93  270 |  +14.46  523 |  Rice
 625  Aina Cargol               =  +2.11      441  |   +0.80  936 |   +1.32  518 |   +8.02  843 |  San Francisco
 626  Cyanne Coe                =  +2.10      254  |   -0.19 1745 |   +2.30  170 |  +13.35  568 |  Fairfield
 627  Tyreona Sibley            =  +2.10      239  |   +1.24  673 |   +0.86  835 |  +19.30  358 |  Georgia
 628  Nastja Claessens          =  +2.09      480  |   +0.17 1405 |   +1.93  272 |  +13.95  544 |  Kansas St.
 629  Chrysta Narcisse          =  +2.09      353  |   +0.01 1552 |   +2.08  220 |  +10.49  692 |  Southern Miss.
 630  Mariam Traore             =  +2.08      167  |   +2.17  303 |   -0.09 1713 |  +21.83  285 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Baylee Lowder             =  +2.08      179  |   +1.31  645 |   +0.77  909 |   +4.22 1133 |  Coastal Carolina
 632  Key Roseby                =  +2.08      425  |   +2.10  329 |   -0.02 1652 |  +10.83  677 |  UCF
 633  Alana Reddy               =  +2.07      245  |   +0.16 1414 |   +1.91  277 |   +2.35 1290 |  Lehigh
 634  Martina Anyango           =  +2.07      250  |   +1.35  631 |   +0.72  946 |  +13.76  550 |  Texas Tech
 635  Danielle Osho             =  +2.07      346  |   +1.04  782 |   +1.03  703 |   +9.99  719 |  Auburn
 636  Laura Vilcinskas          =  +2.07      142  |   +1.71  451 |   +0.36 1248 |  +32.64   80 |  TCU
 637  Heidi Williams            =  +2.07      347  |   +1.06  769 |   +1.01  717 |   +7.63  868 |  UMBC
 638  Lauren Whittaker          =  +2.07      353  |   +0.94  833 |   +1.12  640 |   +3.99 1146 |  Gonzaga
 639  Caitlin Staley            =  +2.06      137  |   +1.22  688 |   +0.84  847 |  +34.08   68 |  Alabama
 640  Harmonie Ware             =  +2.06      207  |   +0.53 1135 |   +1.53  415 |  +19.30  357 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Sophie Glancey            =  +2.06      369  |   +2.31  276 |   -0.25 1875 |   +2.60 1267 |  Santa Clara
 642  Dee Alexander             =  +2.06      263  |   +1.95  374 |   +0.11 1509 |   +8.94  788 |  Cincinnati
 643  Hannah Linthacum          =  +2.05      277  |   +1.46  576 |   +0.59 1055 |  +10.91  664 |  Missouri St.
 644  Mya Moore                 =  +2.05      390  |   +0.91  857 |   +1.15  626 |   +2.33 1292 |  Creighton
 645  McKynnlie Dalan           =  +2.05      194  |   +1.32  643 |   +0.73  938 |   +9.06  781 |  Gonzaga
 646  Kendall Alexander         =  +2.04      158  |   -0.65 2161 |   +2.69   97 |   -3.04 1769 |  N.C. Central
 647  Aubrey Shaw               =  +2.04      189  |   +0.27 1332 |   +1.77  324 |   +9.38  759 |  Harvard
 648  Zania Socka-Nguemen       =  +2.04      313  |   +0.56 1121 |   +1.48  436 |  +19.39  356 |  Indiana
 649  Jaleesa Molina            =  +2.03      254  |   -0.13 1686 |   +2.16  208 |  +11.50  644 |  Syracuse
 650  Koko Akridge              =  +2.03      358  |   -0.04 1602 |   +2.07  226 |   +7.60  871 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Sarah Taub                =  +2.03      156  |   -0.27 1826 |   +2.30  169 |   +2.60 1266 |  McNeese
 652  Giana Hoddinott           =  +2.02      236  |   +0.92  848 |   +1.10  661 |  +10.05  715 |  Rider
 653  Amber Tretter             =  +2.02      290  |   +1.09  754 |   +0.93  786 |   +9.84  732 |  Miami (OH)
 654  Alyse Aby                 =  +2.02      236  |   -0.01 1572 |   +2.03  240 |  +10.21  705 |  Eastern Wash.
 655  Kendall Carruthers        =  +2.01      273  |   +0.94  838 |   +1.07  675 |   +5.66 1016 |  Toledo
 656  Hailey Adams              =  +2.01      417  |   -0.24 1789 |   +2.25  178 |  +13.63  556 |  Rice
 657  Kayla Cooper              =  +2.01      485  |   +1.69  464 |   +0.32 1290 |   +6.29  970 |  Southern Ill.
 658  Ella Uriarte              =  +2.00      340  |   +0.92  849 |   +1.08  673 |  +13.48  563 |  Idaho
 659  Emily McDonald            =  +2.00      223  |   +1.71  449 |   +0.29 1321 |  +31.64   92 |  Kentucky
 660  Hannah Wickstrom          =  +1.99      518  |   +1.92  382 |   +0.07 1556 |   +7.50  872 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Natalie Wetzel            =  +1.99      239  |   +2.08  340 |   -0.09 1716 |  +24.49  227 |  Miami (FL)
 662  Natasa Tausova            =  +1.99      258  |   +2.10  330 |   -0.11 1736 |  +10.04  717 |  San Francisco
 663  Leah Brooks               =  +1.99      201  |   +0.80  928 |   +1.19  595 |  +30.55  103 |  Alabama
 664  Amiya Joyner              =  +1.99      191  |   +1.69  463 |   +0.30 1306 |  +28.45  145 |  Louisville
 665  Gina Davorija             =  +1.99      413  |   +3.43   97 |   -1.44 2817 |   +6.55  950 |  DePaul
 666  LaNae' Corbett            =  +1.98      269  |   -0.53 2065 |   +2.51  121 |   +8.09  836 |  Elon
 667  JaNyla Bush               =  +1.97      294  |   +0.26 1341 |   +1.72  347 |   +8.34  820 |  Missouri St.
 668  Maya Braxton-Young        =  +1.97      352  |   +0.92  847 |   +1.05  690 |   +7.79  859 |  New Hampshire
 669  Katie Reed                =  +1.97      207  |   +1.81  420 |   +0.16 1455 |  +19.01  372 |  Murray St.
 670  Alicia Mitchell           =  +1.97      128  |   +1.25  665 |   +0.72  951 |  +14.93  506 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Journee Hampton           =  +1.97      297  |   +0.67 1035 |   +1.30  530 |   +2.86 1242 |  UT Arlington
 672  Ivana Krajina             =  +1.96      106  |   +0.33 1285 |   +1.64  370 |  +21.05  308 |  LMU (CA)
 673  Haven Ford                =  +1.96      437  |   +2.95  151 |   -0.99 2551 |  +12.50  607 |  Murray St.
 674  Alexis Black              =  +1.96      109  |   +0.55 1127 |   +1.41  467 |  +20.22  335 |  Fordham
 675  Gabby Grantham-Medley     =  +1.96      338  |   +1.92  383 |   +0.04 1586 |   +6.13  986 |  Duquesne
 676  Kinley Asp                =  +1.95      420  |   +1.51  554 |   +0.45 1157 |   +3.83 1162 |  Marquette
 677  Stella Szabo              =  +1.95      295  |   +2.12  324 |   -0.16 1786 |   +1.55 1360 |  Pacific
 678  Zoe Brooks                =  +1.95      337  |   +1.14  731 |   +0.81  873 |   +9.18  772 |  NC State
 679  Juliann Woodard           =  +1.95      462  |   +0.78  944 |   +1.17  604 |   +7.73  865 |  High Point
 680  Edessa Noyan              =  +1.95      164  |   +1.97  367 |   -0.02 1654 |  +27.52  161 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Alyssa Sand               =  +1.95      303  |   +0.75  965 |   +1.20  586 |   +2.43 1280 |  St. Thomas (MN)
 682  La'Nya Foster             =  +1.94      347  |   +2.41  255 |   -0.47 2089 |   +7.02  909 |  Georgia Tech
 683  Natalia Martinez          =  +1.94      450  |   +0.89  872 |   +1.06  685 |   +5.90 1000 |  San Diego St.
 684  Laniah Wills              =  +1.94      210  |   +2.21  294 |   -0.27 1889 |  +21.60  290 |  Butler
 685  McKayla Hosley            =  +1.94      209  |   +1.42  598 |   +0.52 1105 |   +1.72 1340 |  Longwood
 686  Allie Turner              =  +1.94      418  |   +0.70 1002 |   +1.24  564 |   +3.48 1194 |  Gonzaga
 687  Nyadieng Yiech            =  +1.93      371  |   +1.64  487 |   +0.30 1303 |   +6.18  982 |  Grand Canyon
 688  Shelley Duchemin          =  +1.93      211  |   +0.15 1421 |   +1.78  320 |   +3.21 1218 |  Seattle U
 689  Opal Bird                 =  +1.93      386  |   +0.79  941 |   +1.14  630 |   +7.16  893 |  Wake Forest
 690  Kyndal Walker             =  +1.92      218  |   +0.76  955 |   +1.16  610 |   +0.14 1485 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Alyssa Jackson            =  +1.92      254  |   +1.18  711 |   +0.74  925 |   +9.47  754 |  San Diego St.
 692  Avery Wagner              =  +1.92      357  |   +0.40 1230 |   +1.52  419 |   +3.49 1192 |  Purdue Fort Wayne
 693  Rebecca Donnelly          =  +1.92      343  |   +1.92  386 |   +0.01 1617 |   +2.13 1307 |  UC Davis
 694  Jaeden Pratt              =  +1.92      296  |   +0.68 1021 |   +1.23  566 |  +13.49  562 |  Illinois St.
 695  Ella Weaver               =  +1.91      338  |   +0.38 1258 |   +1.54  405 |   +5.68 1014 |  Toledo
 696  Lilly Williams            =  +1.91      122  |   +0.93  840 |   +0.98  736 |  +29.63  120 |  Michigan St.
 697  Natassja Kolff            =  +1.91      106  |   +0.33 1282 |   +1.57  393 |  +29.98  112 |  Rutgers
 698  Caitlyn Kramer            =  +1.91      299  |   +1.04  786 |   +0.87  822 |   +2.65 1263 |  Brown
 699  Averie Lower              =  +1.90      190  |   +1.55  530 |   +0.36 1252 |  +23.42  258 |  Arizona St.
 700  Kennedy Henry             =  +1.90      487  |   +2.49  242 |   -0.58 2187 |   -0.40 1533 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  BO.FROST                  =  +1.89      116  |   +0.88  880 |   +1.02  710 |  +19.06  369 |  Georgetown
 702  Taylor Wilson             =  +1.89      291  |   +0.60 1089 |   +1.29  533 |   +4.90 1093 |  Army West Point
 703  Lea Bartelme              =  +1.89      270  |   +0.74  975 |   +1.16  614 |  +15.59  485 |  Maryland
 704  Miriley Simon             =  +1.89      275  |   +1.16  722 |   +0.73  941 |   +3.25 1215 |  North Dakota St.
 705  Clarence Djuela           =  +1.88      106  |   +0.40 1231 |   +1.48  435 |  +19.55  352 |  Georgetown
 706  Camryn Runner             =  +1.88      427  |   +1.61  498 |   +0.27 1342 |  +12.62  601 |  Colorado St.
 707  Dally Moreno              =  +1.88      170  |   +1.00  808 |   +0.88  818 |   +5.04 1077 |  Howard
 708  Erin Martin               =  +1.87      113  |   -0.15 1711 |   +2.03  241 |   -6.76 2090 |  Tennessee St.
 709  Michaela Fairwell         =  +1.87      154  |   +1.90  392 |   -0.02 1655 |  +12.78  594 |  UC San Diego
 710  Ja'Kahla Craft            =  +1.87      439  |   +0.72  987 |   +1.15  624 |   +4.35 1126 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Dyani Ananiev             =  +1.86      316  |   +1.73  443 |   +0.13 1488 |   +7.92  852 |  Portland
 712  Chloe Dix                 =  +1.86      170  |   +1.19  705 |   +0.67  990 |   +9.17  774 |  Columbia
 713  Natalya Hodge             =  +1.86      295  |   +0.38 1253 |   +1.48  434 |  +13.87  545 |  Missouri
 714  Gift Ezekiel              =  +1.86      137  |   +1.26  663 |   +0.60 1045 |  +23.07  263 |  Iowa St.
 715  Jalynn Bristow            =  +1.86      399  |   +0.45 1198 |   +1.41  472 |  +10.62  689 |  Texas Tech
 716  Izzie Harms               =  +1.85      174  |   +0.12 1449 |   +1.74  339 |  +13.52  561 |  Boise St.
 717  Manuella Alves            =  +1.85      213  |   +1.06  771 |   +0.79  888 |  +31.07   99 |  Illinois
 718  Ashley Redd               =  +1.85      235  |   -0.35 1901 |   +2.20  186 |   +3.12 1223 |  Binghamton
 719  Kayleigh Heckel           =  +1.85      166  |   +1.38  619 |   +0.47 1144 |   +9.86  730 |  UConn
 720  Amber Bullard             =  +1.84      269  |   +0.73  983 |   +1.12  646 |   +8.82  795 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Erica Moon                =  +1.84      339  |   +0.60 1093 |   +1.25  558 |   +4.75 1101 |  Georgia Tech
 722  Yohana Fami               =  +1.84      207  |   -0.52 2052 |   +2.36  153 |  +20.67  318 |  St. John's (NY)
 723  Raegan McCowan            =  +1.84      440  |   +2.67  202 |   -0.82 2410 |   +8.54  815 |  Houston
 724  Lilly Taulelei            =  +1.84      228  |   +0.88  881 |   +0.96  753 |  +17.30  434 |  Rice
 725  Ana Pinheiro              =  +1.84      290  |   +0.65 1047 |   +1.19  592 |  +14.70  510 |  Idaho
 726  Fiona Madigan             =  +1.84      120  |   +0.61 1085 |   +1.23  568 |   +3.65 1181 |  NIU
 727  Esmeralda Enriquez        =  +1.83      414  |   +1.29  651 |   +0.54 1093 |  +10.42  698 |  Houston
 728  Sarah Owona               =  +1.83      374  |   +0.89  870 |   +0.94  768 |   +8.70  804 |  Chattanooga
 729  Laylah Reese              =  +1.83      326  |   -0.12 1674 |   +1.95  265 |   +0.93 1414 |  Central Ark.
 730  Sharni Reisinger          =  +1.83      346  |   +0.42 1215 |   +1.41  469 |   +5.58 1025 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Malia Lenz                =  +1.82      123  |   +1.07  765 |   +0.75  920 |  +16.64  455 |  Vermont
 732  Amaya Stewart             =  +1.82      294  |   +1.65  481 |   +0.17 1453 |  +14.67  513 |  Rhode Island
 733  Sophia Gregory            =  +1.82      277  |   -0.17 1728 |   +1.99  254 |   -0.65 1554 |  Liberty
 734  Molly Rullo               =  +1.82      367  |   +1.36  628 |   +0.46 1148 |   +6.52  953 |  Drexel
 735  Shannon Blacher           =  +1.82      304  |   +0.22 1367 |   +1.59  385 |   -2.52 1722 |  Southern Ind.
 736  Marley Bell               =  +1.82      193  |   +1.62  496 |   +0.20 1418 |   +2.01 1318 |  Bethune-Cookman
 737  Laura Williams            =  +1.81      240  |   -0.03 1588 |   +1.84  301 |  +20.21  336 |  Southern California
 738  Florence Dallow           =  +1.81      251  |   +1.42  597 |   +0.39 1217 |  +11.29  655 |  Portland
 739  Ayanna Patterson          =  +1.81      102  |   +1.31  647 |   +0.51 1113 |  +39.23   26 |  Kentucky
 740  Keiara Curtis             =  +1.80      224  |   +1.66  480 |   +0.14 1475 |   +1.71 1342 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Taylor Henderson          =  +1.79      466  |   +1.68  465 |   +0.11 1517 |   +7.13  896 |  Purdue
 742  Nasi Simmons              =  +1.79      209  |   +0.64 1053 |   +1.14  629 |   +9.12  776 |  Columbia
 743  Neleigh Gessert           =  +1.79      294  |   +1.27  657 |   +0.51 1109 |   +2.90 1237 |  Creighton
 744  Elli Guiney               =  +1.78      401  |   +0.23 1364 |   +1.56  397 |   +5.46 1037 |  Pepperdine
 745  Dionne Madjo              =  +1.78      261  |   +1.20  699 |   +0.58 1064 |   +9.89  725 |  San Diego St.
 746  Alyssa Berry              =  +1.78      215  |   +1.46  579 |   +0.32 1285 |   +5.95  997 |  Purdue Fort Wayne
 747  Addison Carr              =  +1.78      161  |   +0.38 1257 |   +1.40  477 |  +22.87  266 |  Texas St.
 748  Niamya Holloway           =  +1.78      310  |   +0.04 1529 |   +1.74  337 |   +2.61 1265 |  Creighton
 749  Lydia Ledford             =  +1.78      282  |   +0.38 1248 |   +1.39  482 |   +9.80  736 |  Chattanooga
 750  Vanessa McManus           =  +1.77      189  |   +1.46  577 |   +0.31 1299 |  +10.88  668 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Thalia Shepard            =  +1.77      304  |   -0.22 1764 |   +1.99  252 |   +3.72 1172 |  Towson
 752  Skylar Jones              =  +1.77      252  |   +2.00  360 |   -0.23 1854 |  +21.12  303 |  Baylor
 753  Kayla King                =  +1.76      180  |   +0.83  908 |   +0.93  777 |  +14.62  516 |  Houston
 754  Ashlyn Rean               =  +1.76      340  |   +0.57 1111 |   +1.19  589 |  +14.55  520 |  Fresno St.
 755  Dani Ceseretti            =  +1.76      372  |   +1.83  413 |   -0.07 1694 |   +1.18 1391 |  Villanova
 756  Mimi Thiero               =  +1.75      107  |   +0.63 1068 |   +1.12  643 |  +30.65  102 |  Maryland
 757  Rhian Stokes              =  +1.75      163  |   -0.43 1963 |   +2.17  200 |   +3.66 1178 |  Saint Joseph's
 758  Magdalena Winter          =  +1.75      304  |   -0.24 1787 |   +1.98  256 |  +12.67  598 |  UIC
 759  Tabitha Betson            =  +1.74      194  |   +0.73  978 |   +1.01  714 |  +27.70  159 |  Michigan St.
 760  Aimee Michel              =  +1.74      392  |   +1.38  621 |   +0.37 1243 |   +9.88  727 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  London Weaver             =  +1.74      226  |   +0.34 1279 |   +1.40  474 |  +11.58  640 |  Chattanooga
 762  Alayna Rocco              =  +1.74      180  |   +0.53 1138 |   +1.20  583 |   +7.39  878 |  Harvard
 763  Caitlyn Martin            =  +1.74      201  |   -0.16 1720 |   +1.90  283 |  +13.58  559 |  Fordham
 764  Grace Slaughter           =  +1.73      482  |   +2.49  240 |   -0.76 2357 |   +9.91  724 |  Missouri
 765  Gina Nikola Pirjak        =  +1.73      297  |   +0.15 1426 |   +1.58  391 |  +17.40  431 |  Tulsa
 766  Shadasia Brackens         =  +1.72      313  |   +1.02  797 |   +0.70  965 |   +0.00 1498 |  Old Dominion
 767  Teryn Gardner             =  +1.72      344  |   +2.59  214 |   -0.87 2463 |   +3.64 1184 |  Gonzaga
 768  Lauryn Swann              =  +1.72      179  |   +0.07 1500 |   +1.65  366 |  +25.09  219 |  Rutgers
 769  NYA.ROBERTSON             =  +1.72      226  |   +1.48  564 |   +0.24 1379 |  +23.76  246 |  Tennessee
 770  Lilah Moore               =  +1.72      227  |   +0.03 1534 |   +1.69  354 |   +1.62 1351 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Rieyan DeSouze            =  +1.72      253  |   +0.88  876 |   +0.84  856 |  +12.70  597 |  Texas A&M
 772  Kylee Fox                 =  +1.71      341  |   +2.22  291 |   -0.51 2122 |   +2.82 1248 |  Santa Clara
 773  Alyssa Ervin              =  +1.71      444  |   +1.14  732 |   +0.57 1069 |   +8.54  816 |  Furman
 774  Theresa Hagans            =  +1.70      503  |   +0.15 1424 |   +1.55  399 |   +7.12  897 |  SMU
 775  Natalia Chavez            =  +1.70      165  |   +1.51  552 |   +0.19 1436 |  +15.75  482 |  Abilene Christian
 776  Olivia Leung              =  +1.70      424  |   +0.95  828 |   +0.75  923 |   +7.46  875 |  Dayton
 777  Lani Smallwood            =  +1.70      135  |   +0.44 1205 |   +1.26  548 |  +24.26  233 |  Mississippi St.
 778  Gracie Grzesk             =  +1.70      203  |   +2.02  351 |   -0.32 1925 |   +9.07  780 |  Green Bay
 779  Ally Hollifield           =  +1.69      343  |   +0.40 1233 |   +1.29  532 |  +10.37  699 |  Western Caro.
 780  Adriana Robles            =  +1.69      318  |   -0.24 1793 |   +1.94  267 |   -0.78 1563 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Tiara Thompson            =  +1.69      248  |   -0.06 1622 |   +1.74  335 |   +9.88  728 |  UNCW
 782  Inia Jones                =  +1.68      262  |   +2.10  332 |   -0.42 2029 |   +5.22 1059 |  Bradley
 783  Grace Galbavy             =  +1.68      273  |   -0.84 2313 |   +2.52  117 |   +9.54  750 |  Wake Forest
 784  Serenity Lancaster        =  +1.67      112  |   +1.44  586 |   +0.23 1388 |  +22.14  281 |  St. John's (NY)
 785  Kathy Kersaint            =  +1.67      334  |   +0.43 1213 |   +1.25  560 |   +8.74  800 |  Monmouth
 786  Evelina Otto              =  +1.67      201  |   +1.07  766 |   +0.60 1044 |  +13.85  547 |  Utah
 787  Mya Johnson               =  +1.67      120  |   +0.91  858 |   +0.76  914 |   +6.84  931 |  Bethune-Cookman
 788  Emilija Dakic             =  +1.65      140  |   +0.73  980 |   +0.92  787 |  +21.07  306 |  Iowa St.
 789  Morgan Stewart            =  +1.65      319  |   +1.65  482 |   +0.00 1620 |  +13.16  577 |  Florida St.
 790  Ashna Tambe               =  +1.65      101  |   +1.01  798 |   +0.63 1022 |  +14.16  535 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Brianne Bailey            =  +1.65      144  |   +0.81  921 |   +0.84  859 |   +4.89 1094 |  Montana St.
 792  Deb Okechukwu             =  +1.64      108  |   +0.96  821 |   +0.68  983 |  +14.30  530 |  Stony Brook
 793  Taylor Young              =  +1.64      402  |   +1.48  562 |   +0.16 1457 |   +3.12 1224 |  Oregon St.
 794  Taija Sta. Maria          =  +1.64      341  |   +0.33 1287 |   +1.31  523 |   +6.37  963 |  Pepperdine
 795  Teigh Yeast               =  +1.64      401  |   +0.13 1438 |   +1.50  427 |   +2.16 1305 |  Robert Morris
 796  Jasmyn Cooper-Derba       =  +1.63      466  |   +2.34  265 |   -0.71 2301 |   +6.27  973 |  Northwestern
 797  Zara Russell              =  +1.63      205  |   +1.28  655 |   +0.36 1253 |  +15.31  493 |  California
 798  Harissoum Coulibaly       =  +1.63      261  |   +0.68 1026 |   +0.95  761 |  +19.54  354 |  Tennessee
 799  Tootie Lockett            =  +1.63      292  |   +1.13  735 |   +0.50 1117 |  +18.25  403 |  Mississippi St.
 800  Dani Carnegie             =  +1.63      368  |   +1.27  658 |   +0.35 1255 |  +18.85  380 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Ainaya Williams           =  +1.62      245  |   +0.13 1441 |   +1.49  429 |   +7.02  911 |  Memphis
 802  Brooke Bender             =  +1.62      140  |   +1.03  787 |   +0.58 1060 |   +6.88  927 |  Villanova
 803  Emma Briggs               =  +1.61      402  |   +0.02 1541 |   +1.59  383 |   +9.85  731 |  Furman
 804  Alyssa Koerkenmeier       =  +1.61      281  |   -0.33 1876 |   +1.94  266 |   +6.74  936 |  Saint Louis
 805  Shailyn Pinkney           =  +1.61      143  |   -0.06 1619 |   +1.66  362 |   +9.56  748 |  Seton Hall
 806  Beautiful Waheed          =  +1.60      277  |   +0.26 1339 |   +1.34  503 |  +12.35  611 |  Arkansas
 807  Jaelynn Housey            =  +1.60      336  |   +0.68 1032 |   +0.93  782 |   +2.21 1301 |  Fla. Atlantic
 808  Aniss Tagayi              =  +1.60      306  |   +1.21  695 |   +0.40 1211 |   -1.57 1640 |  Ball St.
 809  Mahli Abdouch             =  +1.60      315  |   +0.85  904 |   +0.75  921 |   +0.64 1446 |  South Dakota St.
 810  Elyn Bowers               =  +1.60      364  |   +1.88  396 |   -0.28 1897 |   +7.78  862 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Trinity Moore             =  +1.59      342  |   +0.74  973 |   +0.85  837 |  +11.14  658 |  James Madison
 812  Gabby Casey               =  +1.59      362  |   +1.52  548 |   +0.07 1555 |   -0.36 1525 |  Saint Joseph's
 813  Taliyah Logwood           =  +1.59      224  |   +1.23  679 |   +0.36 1249 |   +5.67 1015 |  Temple
 814  Somto Okafor              =  +1.59      147  |   +0.48 1172 |   +1.11  651 |   +8.92  789 |  UCLA
 815  Jadyn Atchison            =  +1.59      246  |   +1.64  486 |   -0.05 1675 |   -1.13 1604 |  App State
 816  Sinai Douglas             =  +1.59      229  |   +1.45  581 |   +0.14 1480 |   -1.63 1645 |  FGCU
 817  Savanna Creal             =  +1.59      278  |   +1.16  721 |   +0.43 1181 |   +7.07  900 |  Vermont
 818  Rachel Wirts              =  +1.59      111  |   +0.41 1227 |   +1.18  599 |   +6.30  968 |  Villanova
 819  Allie Ziebell             =  +1.58      200  |   +1.53  544 |   +0.05 1572 |  +12.37  610 |  UConn
 820  Lala Woods                =  +1.57      171  |   +1.29  654 |   +0.29 1319 |   +6.98  916 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Maya Aguilar              =  +1.57      245  |   +0.70  999 |   +0.87  826 |   -4.14 1873 |  Mercyhurst
 822  Natalie Picton            =  +1.57      359  |   -0.01 1574 |   +1.58  386 |   +6.95  921 |  Sacramento St.
 823  Bella Flemings            =  +1.57      294  |   +0.16 1411 |   +1.41  471 |   +7.04  907 |  Duke
 824  Keslyn Secrist            =  +1.56      424  |   +2.15  313 |   -0.59 2193 |  +12.24  621 |  Murray St.
 825  Jenessa Cotton            =  +1.56      142  |   -0.13 1692 |   +1.69  355 |  +11.50  645 |  Sacramento St.
 826  Aubrey Beckham            =  +1.56      326  |   -0.65 2160 |   +2.20  185 |  +17.17  437 |  Georgia
 827  Kendall Hendrix           =  +1.55      301  |   +0.38 1252 |   +1.17  603 |   -2.25 1698 |  Loyola Chicago
 828  Lamiracle Lebon           =  +1.55      219  |   +0.57 1107 |   +0.98  734 |   +3.62 1186 |  Pacific
 829  Lana McCarthy             =  +1.55      266  |   +1.45  583 |   +0.10 1527 |  +15.21  497 |  Fairfield
 830  Julia Karpell             =  +1.54      232  |   +0.99  810 |   +0.55 1083 |   +9.36  762 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Aniya Hooker              =  +1.54      345  |   +1.67  468 |   -0.14 1760 |   +2.67 1258 |  Santa Clara
 832  Safi Kolliegbo            =  +1.54      312  |   +0.85  898 |   +0.69  978 |   +1.78 1335 |  Delaware
 833  Michelle Ugwah            =  +1.54      225  |   -0.19 1742 |   +1.72  346 |   +8.01  844 |  Eastern Ky.
 834  Bailey Hape               =  +1.53      182  |   +0.27 1327 |   +1.26  550 |   -1.53 1636 |  Samford
 835  Sarah Rambus              =  +1.53      360  |   +0.99  812 |   +0.55 1090 |  +10.28  703 |  Syracuse
 836  Jada Kendrick             =  +1.53      232  |   -1.15 2548 |   +2.68   98 |   +2.66 1261 |  Howard
 837  Saniyah Glenn-Bello       =  +1.53      102  |   +1.71  453 |   -0.18 1799 |  +34.27   67 |  Vanderbilt
 838  Anne Bair                 =  +1.53      332  |   +1.54  534 |   -0.01 1647 |   +5.77 1008 |  George Washington
 839  Kaylinn Bethea            =  +1.52      242  |   +1.94  379 |   -0.41 2028 |   +1.14 1397 |  Saint Joseph's
 840  Daejah Richmond           =  +1.52      338  |   +0.27 1333 |   +1.25  553 |   +7.48  873 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Breona Hurd               =  +1.52      416  |   +1.75  439 |   -0.23 1858 |   +9.34  764 |  Virginia
 842  Daniele Paunksnyte        =  +1.52      418  |   +1.51  550 |   +0.00 1621 |   +3.89 1153 |  Boston College
 843  Hannah Kohn               =  +1.51      405  |   +2.10  328 |   -0.59 2196 |  +11.89  632 |  South Fla.
 844  Joy Egbuna                =  +1.51      113  |   +1.03  788 |   +0.47 1140 |  +21.63  288 |  Florida St.
 845  Emmy Ersdala              =  +1.51      102  |   +0.45 1196 |   +1.05  689 |   +9.19  770 |  UC Davis
 846  Louis Volker              =  +1.50      444  |   +1.26  661 |   +0.24 1378 |   +6.21  978 |  DePaul
 847  Kailyn Fields             =  +1.50      287  |   +0.82  918 |   +0.68  979 |   -1.97 1677 |  Radford
 848  Landon Forbes             =  +1.50      220  |   +0.91  853 |   +0.58 1063 |  +10.27  704 |  Missouri St.
 849  Praise Egharevba          =  +1.49      153  |   +0.19 1389 |   +1.30  526 |   +5.09 1069 |  UTSA
 850  Neenah George             =  +1.49      304  |   +1.65  483 |   -0.15 1775 |   -1.56 1639 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Joanie Quinn              =  +1.49      324  |   +0.46 1193 |   +1.03  701 |   -1.71 1658 |  La Salle
 852  Kaniya Boyd               =  +1.49      369  |   +0.39 1245 |   +1.10  658 |   +6.90  925 |  Texas A&M
 853  Lucia France              =  +1.49      203  |   +1.12  739 |   +0.36 1246 |   +9.99  718 |  ETSU
 854  Lucile Jerome             =  +1.49      455  |   +2.18  301 |   -0.69 2284 |   +3.08 1227 |  Xavier
 855  Loghan Johnson            =  +1.49      171  |   +0.55 1125 |   +0.94  773 |  +12.72  596 |  UNCW
 856  Desrae Kyles              =  +1.48      242  |   +0.54 1132 |   +0.94  769 |  +19.21  363 |  Ole Miss
 857  Lauren Jacobs             =  +1.48      208  |   +0.59 1101 |   +0.90  807 |  +22.30  278 |  Ole Miss
 858  Hila Karsh                =  +1.48      214  |   +1.00  804 |   +0.47 1138 |   +6.25  974 |  Xavier
 859  Elena Alvarez Castellanos =  +1.48      348  |   +0.46 1188 |   +1.02  709 |   +3.80 1164 |  Davidson
 860  Marissa Gingrich          =  +1.48      114  |   -0.01 1564 |   +1.48  433 |  +15.51  487 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Delilah Soltys            =  +1.48      319  |   +0.27 1331 |   +1.21  582 |  +10.76  680 |  James Madison
 862  Savannah Curry            =  +1.47      250  |   +0.62 1078 |   +0.86  836 |  +13.37  567 |  South Fla.
 863  Vivien Nejašmić           =  +1.47      289  |   -0.56 2091 |   +2.03  239 |   +0.50 1457 |  La Salle
 864  Kam Herring               =  +1.47      132  |   +1.33  642 |   +0.14 1479 |  +13.09  582 |  Marquette
 865  Jyah LoVett               =  +1.47      292  |   +0.62 1073 |   +0.84  848 |   +4.42 1122 |  Toledo
 866  Ariel Little              =  +1.46      293  |   +0.67 1036 |   +0.80  884 |   +6.16  983 |  Stony Brook
 867  Solenne Olenga            =  +1.46      259  |   +0.66 1040 |   +0.80  879 |   +0.94 1412 |  Lamar University
 868  Dymonique Maxie           =  +1.46      289  |   +0.82  915 |   +0.64 1015 |   +4.49 1119 |  UC San Diego
 869  Gia Vukona                =  +1.46      142  |   +0.58 1104 |   +0.88  817 |   +5.52 1028 |  Idaho St.
 870  Kloe Froebe               =  +1.46      428  |   +1.64  485 |   -0.18 1804 |  +12.64  600 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Jasleen Green             =  +1.45      335  |   +2.59  215 |   -1.14 2649 |   +6.91  924 |  Arizona
 872  Amirah Anderson           =  +1.45      405  |   +1.97  368 |   -0.52 2129 |  +23.85  245 |  Alabama
 873  Ella Wigal                =  +1.45      222  |   -1.05 2467 |   +2.50  125 |   -1.48 1631 |  Winthrop
 874  Khia Miller               =  +1.45      484  |   +1.09  755 |   +0.36 1251 |   +6.29  972 |  Georgetown
 875  Ava Uhrich                =  +1.45      412  |   +1.00  807 |   +0.44 1164 |   -0.82 1572 |  Southern Utah
 876  Ella Bobe                 =  +1.44      173  |   +1.34  634 |   +0.11 1519 |   -2.83 1753 |  Southern Ind.
 877  Phoenix Stotijn           =  +1.43      340  |   +0.10 1468 |   +1.33  507 |  +10.10  710 |  Auburn
 878  Zoey Ward                 =  +1.43      530  |   +2.07  341 |   -0.64 2234 |   +3.85 1159 |  DePaul
 879  Idara Udo                 =  +1.43      290  |   -0.15 1707 |   +1.58  387 |   -1.34 1622 |  UTSA
 880  Adrianna Gonzalez         =  +1.43      420  |   +1.41  600 |   +0.02 1602 |   +5.47 1035 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Hayleigh Breland          =  +1.43      435  |   +1.38  614 |   +0.04 1580 |   +7.81  858 |  Southern Miss.
 882  Alaina Williams           =  +1.43      246  |   +0.86  892 |   +0.57 1072 |   +8.73  801 |  UMBC
 883  Gabby Robinson            =  +1.42      128  |   -0.04 1607 |   +1.47  442 |   -0.11 1501 |  Cal Poly
 884  Camryn Tade               =  +1.42      337  |   +1.17  719 |   +0.26 1359 |   +3.94 1149 |  Army West Point
 885  Sofia Munoz               =  +1.42      184  |   +1.08  760 |   +0.34 1267 |   +9.13  775 |  Georgia Tech
 886  Kamora Pruitt             =  +1.42      255  |   -0.11 1667 |   +1.53  411 |   +9.17  773 |  NC State
 887  Caterina Piatti           =  +1.42      386  |   +1.85  404 |   -0.43 2047 |   +9.03  782 |  Virginia
 888  Kyla Abraham              =  +1.41      137  |   +0.22 1369 |   +1.19  588 |  +26.19  192 |  Baylor
 889  Eva Agba                  =  +1.41      270  |   +0.45 1200 |   +0.96  754 |  +11.36  651 |  New Mexico St.
 890  Savi Mi                   =  +1.41      190  |   +1.56  521 |   -0.15 1768 |  +10.14  707 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Nicole Ogun               =  +1.41      349  |   +0.59 1099 |   +0.82  869 |   -7.15 2120 |  Utah St.
 892  Malia Ruud                =  +1.40      284  |   +0.05 1516 |   +1.36  496 |   -1.10 1597 |  Washington St.
 893  Kamie Ellis               =  +1.40      191  |   +1.48  559 |   -0.08 1706 |   +4.55 1112 |  Ohio
 894  Theresa Biladi            =  +1.40      328  |   +0.74  969 |   +0.66  997 |   -3.78 1837 |  FDU
 895  Emily Eadie               =  +1.40      222  |   +0.69 1016 |   +0.71  954 |   +6.58  947 |  Princeton
 896  Karrington Asp            =  +1.40      319  |   +1.19  708 |   +0.21 1410 |   +0.34 1464 |  North Dakota St.
 897  Bryn Martin               =  +1.40      131  |   +0.81  924 |   +0.59 1056 |  +22.69  271 |  Ohio St.
 898  Mariyah Noel              =  +1.39      235  |   -1.00 2419 |   +2.39  140 |   +7.09  898 |  Kansas
 899  Brooke McLeod             =  +1.39      318  |   +0.09 1479 |   +1.30  528 |   +8.10  835 |  Dayton
 900  Stephanie Okechukwu       =  +1.39      209  |   +0.31 1303 |   +1.08  672 |  +14.12  538 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  McKinley Willardson       =  +1.39      233  |   -0.78 2265 |   +2.17  203 |   +7.78  861 |  California Baptist
 902  Kinley Lewis              =  +1.39      184  |   +0.07 1502 |   +1.32  513 |  +11.59  639 |  James Madison
 903  Paloma Garcia Rosado      =  +1.39      248  |   -0.13 1687 |   +1.52  421 |   +4.09 1143 |  Hofstra
 904  Julia Dalan               =  +1.39      250  |   +0.44 1203 |   +0.95  765 |  +11.19  657 |  Portland
 905  Kyla Bryant               =  +1.38      319  |   +0.53 1136 |   +0.85  842 |   +1.40 1375 |  Ga. Southern
 906  Alonya Waldon             =  +1.37      203  |   +2.06  344 |   -0.68 2280 |   +0.83 1422 |  North Florida
 907  Nicole Torresani          =  +1.37      408  |   +0.22 1372 |   +1.15  619 |   +7.27  883 |  VCU
 908  Sylvie Jackson            =  +1.37      138  |   -0.43 1970 |   +1.80  312 |   +8.25  825 |  Davidson
 909  Candace Kpetikou          =  +1.37      352  |   +0.99  811 |   +0.38 1226 |  +10.84  676 |  UCF
 910  Natalie Fox               =  +1.36      232  |   -0.16 1721 |   +1.53  409 |   +6.66  941 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Ava Schmidt               =  +1.36      109  |   +0.77  952 |   +0.59 1054 |  +16.40  463 |  Santa Clara
 912  Lauren Johnson            =  +1.36      271  |   -0.08 1633 |   +1.44  458 |   +3.01 1231 |  Utah Valley
 913  Stella Lockhart           =  +1.36      181  |   +0.44 1202 |   +0.91  795 |   +6.79  932 |  Georgetown
 914  Adja Kane                 =  +1.36      398  |   +0.88  874 |   +0.47 1139 |   +8.14  831 |  SMU
 915  Abbey Schreacke           =  +1.35      196  |   +1.47  573 |   -0.12 1740 |  +12.25  620 |  Missouri
 916  Alice Veilleux            =  +1.35      408  |   +1.56  517 |   -0.21 1840 |   -1.26 1616 |  Bradley
 917  Whitley Rogers            =  +1.35      341  |   +1.84  407 |   -0.49 2103 |   +9.83  734 |  Arkansas
 918  J'Niya Weaver             =  +1.35      179  |   +1.25  671 |   +0.10 1525 |   -0.88 1579 |  Jacksonville
 919  Brooklynn Haywood         =  +1.35      339  |   +0.80  935 |   +0.55 1081 |   +7.21  887 |  Oregon
 920  Anastasija Veljovic       =  +1.35      315  |   -0.82 2302 |   +2.17  202 |   +6.23  977 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  GiGi Gamble               =  +1.34      380  |   +1.48  567 |   -0.14 1761 |   +8.07  839 |  Monmouth
 922  AVERY.HURST               =  +1.34      350  |   +1.50  556 |   -0.16 1779 |   -5.37 1995 |  Kansas City
 923  Reyleigh Hess             =  +1.34      279  |   +1.35  630 |   -0.01 1643 |   +8.27  823 |  California Baptist
 924  Payton Muma               =  +1.34      218  |   +1.33  640 |   +0.00 1619 |   -7.78 2179 |  Wyoming
 925  London Caldwell           =  +1.34      170  |   +0.86  894 |   +0.48 1134 |   +4.15 1142 |  Delaware
 926  Antonicia Moultrie        =  +1.33      224  |   +0.65 1049 |   +0.68  981 |   +1.26 1383 |  Ohio
 927  Sahnya Jah                =  +1.33      213  |   +0.22 1373 |   +1.11  654 |   +5.29 1053 |  Cincinnati
 928  Aima Ofunrein             =  +1.33      267  |   +1.18  712 |   +0.15 1473 |   +2.60 1268 |  Brown
 929  Reganne Reardon           =  +1.33      234  |   +1.22  683 |   +0.10 1524 |   +4.17 1136 |  Army West Point
 930  Tessa Grady               =  +1.32      308  |   +1.55  531 |   -0.23 1849 |   +1.87 1329 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Clare Valentine           =  +1.32      280  |   -0.58 2115 |   +1.90  282 |   +2.88 1239 |  Idaho St.
 932  Jovi Lefotu               =  +1.32      257  |   -0.41 1950 |   +1.73  342 |   -2.22 1693 |  Hawaii
 933  Vivian Onugha             =  +1.32      236  |   +0.23 1358 |   +1.09  669 |   +1.45 1371 |  Fla. Atlantic
 934  Oshauna Holland           =  +1.32      341  |   +2.11  327 |   -0.79 2380 |   +6.32  966 |  Wake Forest
 935  Jada Maples               =  +1.32      114  |   +1.06  774 |   +0.26 1353 |  +18.91  377 |  Missouri
 936  Addison Rhodes            =  +1.31      292  |   +2.17  304 |   -0.85 2442 |  +12.33  613 |  Fairfield
 937  Chinenye Odenigbo         =  +1.31      280  |   +0.93  842 |   +0.38 1223 |   +5.83 1004 |  Massachusetts
 938  Lynn Peters               =  +1.31      134  |   +0.72  986 |   +0.59 1058 |   +2.71 1254 |  Liberty
 939  Emma Schoen               =  +1.31      172  |   +1.10  751 |   +0.21 1408 |  +14.94  505 |  Richmond
 940  Layla-J Cameron           =  +1.31      168  |   +0.62 1072 |   +0.68  982 |   +3.48 1195 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Karisma Flores            =  +1.30      215  |   +0.34 1272 |   +0.96  757 |   +8.24  827 |  UC Santa Barbara
 942  Shakira Gresham           =  +1.30      227  |   -0.02 1582 |   +1.32  516 |   -1.89 1667 |  Longwood
 943  Karina Bystry             =  +1.30      242  |   +0.44 1204 |   +0.86  834 |  +19.15  365 |  Butler
 944  Lara Alonso               =  +1.29      282  |   -0.12 1677 |   +1.41  470 |   +3.41 1198 |  Oregon St.
 945  Katie Donovan             =  +1.29      276  |   +0.10 1465 |   +1.19  593 |   +1.37 1376 |  Davidson
 946  Xamiya Walton             =  +1.28      283  |   +1.54  535 |   -0.26 1876 |   +7.05  902 |  Northwestern
 947  Maggie Hutka              =  +1.28      250  |   +0.50 1160 |   +0.79  894 |   +2.88 1241 |  Idaho St.
 948  Hillary Dawson            =  +1.28      209  |   +0.90  862 |   +0.38 1232 |  +17.78  413 |  Louisiana Tech
 949  Maggie Taylor             =  +1.28      161  |   +0.70 1001 |   +0.58 1065 |   +2.60 1269 |  Drake
 950  Mia Mancini               =  +1.28      362  |   +0.46 1192 |   +0.82  867 |   +7.87  855 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Allison Kaminski          =  +1.27      105  |   +1.44  588 |   -0.16 1787 |   -4.43 1904 |  FDU
 952  Ella Riggs                =  +1.27      228  |   +0.34 1275 |   +0.93  776 |   -8.85 2241 |  Oakland
 953  Kate Clarke               =  +1.27      497  |   +0.74  971 |   +0.53 1098 |   +4.51 1116 |  DePaul
 954  Brooke Fatupaito          =  +1.27      113  |   -0.17 1726 |   +1.44  455 |   +5.20 1061 |  Montana St.
 955  Zyanna Walker             =  +1.27      338  |   -0.04 1606 |   +1.32  520 |  +10.85  674 |  Colorado
 956  KK Brodie                 =  +1.27      295  |   +0.24 1353 |   +1.03  704 |   -4.93 1952 |  Belmont
 957  Naylee Cortes             =  +1.26      195  |   +0.12 1446 |   +1.14  632 |  +12.19  624 |  UNCW
 958  Ja'naya Meyers            =  +1.26      242  |   +1.49  557 |   -0.23 1857 |  -16.00 2651 |  Morgan St.
 959  Mable Doumbia             =  +1.25      229  |   -0.01 1562 |   +1.26  547 |   +7.27  884 |  FIU
 960  Kobe Johnson              =  +1.25      126  |   +0.69 1018 |   +0.56 1073 |   +4.18 1134 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Emma Haan                 =  +1.25      361  |   +1.97  371 |   -0.72 2310 |   +5.20 1060 |  Vermont
 962  Jaliya Davis              =  +1.24      420  |   +1.71  452 |   -0.46 2082 |   +7.26  885 |  Kansas
 963  Kaliyah Sain              =  +1.24      329  |   +0.97  820 |   +0.28 1330 |   -5.60 2010 |  Maine
 964  Zoli Khalil               =  +1.22      291  |   +0.49 1167 |   +0.73  936 |   +2.29 1295 |  Towson
 965  Tyi Skinner               =  +1.22      324  |   +0.58 1105 |   +0.64 1013 |  +11.23  656 |  Syracuse
 966  Destinee Hooks            =  +1.22      367  |   +0.66 1042 |   +0.56 1077 |  +10.07  714 |  Texas Tech
 967  Nile Muguira Orbe         =  +1.22      187  |   +0.37 1262 |   +0.85  845 |   +1.90 1321 |  Western Mich.
 968  Lydia Chatira             =  +1.22      420  |   +1.21  692 |   +0.01 1615 |   +2.29 1296 |  Harvard
 969  Mia Broom                 =  +1.21      447  |   +1.10  752 |   +0.12 1498 |   +5.58 1024 |  Columbia
 970  Sophie Hawkinson          =  +1.21      273  |   +0.77  948 |   +0.44 1166 |   +0.47 1459 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kejia Ran                 =  +1.21      254  |   +1.41  603 |   -0.20 1823 |   +5.41 1040 |  Xavier
 972  Bella Toomey              =  +1.21      154  |   +0.31 1298 |   +0.90  806 |   +8.06  841 |  UNCW
 973  Myanna Hatchette          =  +1.21      417  |   +0.08 1495 |   +1.13  635 |   +3.12 1222 |  Siena
 974  Elisha Dykstra            =  +1.21      207  |   -0.05 1616 |   +1.26  546 |   -0.92 1582 |  Lindenwood
 975  Regan Williams            =  +1.21      144  |   +0.52 1145 |   +0.69  976 |   +8.12  834 |  Kansas
 976  Orlagh Gormley            =  +1.21      465  |   +0.98  816 |   +0.23 1394 |   -4.85 1947 |  Providence
 977  Denza Allen               =  +1.20      304  |   +1.42  599 |   -0.21 1836 |   -4.34 1895 |  Valparaiso
 978  Sina Höllerl              =  +1.20      188  |   +0.85  899 |   +0.35 1264 |  +24.64  224 |  Oklahoma
 979  Ava Leroux                =  +1.20      236  |   +1.34  635 |   -0.14 1764 |   +3.24 1216 |  Robert Morris
 980  Addie Biel                =  +1.19      217  |   +1.37  624 |   -0.18 1798 |   +0.10 1489 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Fanta Kone                =  +1.19      269  |   -0.51 2039 |   +1.70  350 |   +1.44 1372 |  Sam Houston
 982  Raevin Washington         =  +1.19      276  |   +1.39  613 |   -0.20 1821 |   +6.51  954 |  Duquesne
 983  Hodaya Kabada             =  +1.19      127  |   +0.81  922 |   +0.38 1224 |   +3.26 1212 |  CSUN
 984  Sanaa Tripp               =  +1.19      183  |   -0.35 1898 |   +1.54  404 |  +17.58  420 |  St. John's (NY)
 985  Stella Mavuanga           =  +1.18      186  |   +0.27 1329 |   +0.91  797 |   +6.69  940 |  Xavier
 986  De'Naya Rippey            =  +1.18      272  |   +1.63  489 |   -0.45 2063 |   +7.04  906 |  Duquesne
 987  Ella Brow                 =  +1.18      139  |   +1.33  639 |   -0.16 1781 |  +16.68  454 |  Baylor
 988  Emma Blair                =  +1.17      206  |   +0.21 1377 |   +0.96  755 |   +5.19 1062 |  USC Upstate
 989  Raven Preston             =  +1.17      196  |   +0.96  823 |   +0.21 1407 |   -0.17 1509 |  App State
 990  Ava Andrews               =  +1.17      269  |   +0.73  979 |   +0.44 1168 |   +0.25 1472 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Gabbie Grooms             =  +1.17      328  |   +0.33 1286 |   +0.84  858 |   +9.09  778 |  Chattanooga
 992  Raiane Dos Santos         =  +1.16      188  |   +0.89  869 |   +0.27 1339 |   +4.93 1090 |  Stony Brook
 993  Talayah Walker            =  +1.16      429  |   +1.42  596 |   -0.27 1882 |   +2.70 1256 |  Georgia Tech
 994  Abby Tuttle               =  +1.16      322  |   +0.91  861 |   +0.25 1366 |   -7.25 2130 |  UNI
 995  Elina Aarnisalo           =  +1.15      264  |   +1.48  560 |   -0.33 1937 |   +5.52 1029 |  UCLA
 996  Jordana Codio             =  +1.15      266  |   -0.50 2028 |   +1.65  365 |  +16.68  453 |  Georgia
 997  Kira Reynolds             =  +1.15      192  |   +0.13 1437 |   +1.01  715 |  +14.28  532 |  Colorado
 998  Darrionna Howard          =  +1.14      215  |   +0.85  896 |   +0.29 1315 |   -2.01 1680 |  N.C. A&T
 999  Esther Rodellar           =  +1.14      213  |   +0.42 1218 |   +0.73  945 |   +0.69 1439 |  Sam Houston
1000  Savannah Stricker         =  +1.14      146  |   +0.13 1442 |   +1.01  712 |   +0.82 1424 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Mackenzie Chatfield       =  +1.14      482  |   +0.59 1100 |   +0.55 1080 |   -2.56 1725 |  Washington St.
1002  Tish Blackwood            =  +1.14      206  |   -0.18 1739 |   +1.32  515 |   +8.06  842 |  Austin Peay
1003  Gabriella Kelley          =  +1.14      127  |   +0.66 1043 |   +0.48 1132 |   +9.52  752 |  Penn
1004  Brynna Pukis              =  +1.14      242  |   -0.08 1634 |   +1.21  576 |  +12.61  602 |  Idaho
1005  Jocelyne Grier            =  +1.14      488  |   +0.81  926 |   +0.33 1277 |   +3.31 1206 |  Boston College
1006  Summer Yancy              =  +1.13      360  |   +0.63 1063 |   +0.50 1118 |   +5.52 1030 |  George Mason
1007  Jocelyn Land              =  +1.13      227  |   +1.23  680 |   -0.09 1726 |   -2.79 1748 |  Montana
1008  Mariah Cross              =  +1.13      222  |   +0.90  863 |   +0.23 1392 |   +3.60 1187 |  Temple
1009  Kaylea Lacey              =  +1.13      317  |   +0.83  911 |   +0.30 1302 |   +2.00 1319 |  Wichita St.
1010  Reagan Hurst              =  +1.12      253  |   +1.06  773 |   +0.07 1559 |   +6.08  991 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Tamia Watkins             =  +1.12      312  |   +0.18 1393 |   +0.94  772 |   +3.36 1202 |  Elon
1012  Brooke Wilson             =  +1.12      267  |   -0.19 1746 |   +1.31  521 |   +4.40 1123 |  Army West Point
1013  Winner Bartholomew        =  +1.11      294  |   +0.57 1109 |   +0.54 1091 |   +7.35  880 |  Georgetown
1014  Adama Badjie Coly         =  +1.11      206  |   +0.74  967 |   +0.37 1240 |   +6.85  930 |  FIU
1015  Ashleigh Battle           =  +1.11      200  |   -0.35 1903 |   +1.47  444 |   -7.41 2141 |  Charleston So.
1016  Kiera Pemberton           =  +1.11      338  |   +1.00  805 |   +0.11 1518 |   +5.32 1050 |  San Diego
1017  Gracyn Lovette            =  +1.11      377  |   +0.40 1235 |   +0.71  957 |   -1.42 1628 |  Lehigh
1018  Rose Simpson              =  +1.11      247  |   +0.77  949 |   +0.34 1274 |   +1.53 1363 |  UNC Greensboro
1019  Ramiyah Byrd              =  +1.11      114  |   +0.74  972 |   +0.36 1245 |  +14.61  517 |  Wake Forest
1020  Macy Spencer              =  +1.10      437  |   -0.27 1827 |   +1.37  492 |   +6.32  965 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Lizzy Gruber              =  +1.10      322  |   +1.38  615 |   -0.28 1896 |   -3.99 1861 |  Maine
1022  Grace McDonough           =  +1.10      311  |   +1.21  694 |   -0.10 1731 |  +10.82  678 |  James Madison
1023  Bri Robinson              =  +1.10      220  |   +0.11 1455 |   +0.99  724 |   +8.87  792 |  South Dakota
1024  Heloisa Carrera           =  +1.10      306  |   +0.88  878 |   +0.22 1402 |  +18.68  388 |  Arizona St.
1025  Marta Moscarella          =  +1.10      183  |   +2.08  338 |   -0.98 2547 |   +7.88  854 |  Xavier
1026  Gianna Smith              =  +1.10      120  |   +1.15  726 |   -0.05 1680 |  +14.58  518 |  Colorado St.
1027  Ines Bettencourt          =  +1.09      363  |   -0.06 1623 |   +1.15  618 |   +1.89 1323 |  Gonzaga
1028  Nevaeh Caffey             =  +1.09      495  |   +1.59  511 |   -0.50 2109 |   +8.56  813 |  Missouri
1029  Fiona Hastick             =  +1.09      306  |   +0.43 1208 |   +0.65 1004 |   +3.30 1207 |  Army West Point
1030  Amaya Williams            =  +1.09      163  |   +0.25 1343 |   +0.83  861 |  +20.54  326 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Sara Mangan               =  +1.08      326  |   +1.97  369 |   -0.89 2476 |   +6.02  992 |  Portland
1032  Saroiya Ajomale           =  +1.08      386  |   +1.61  501 |   -0.52 2135 |   -0.83 1574 |  Indiana St.
1033  Tierney Madigan           =  +1.08      315  |   +1.70  455 |   -0.62 2223 |   -3.21 1786 |  Milwaukee
1034  Kate Amelotte             =  +1.08      221  |   -0.37 1922 |   +1.45  452 |   +0.52 1454 |  Creighton
1035  Kortney Doman             =  +1.07      407  |   +0.38 1250 |   +0.69  972 |   -0.97 1587 |  Southern Utah
1036  Meri Kanerva              =  +1.07      465  |   +0.09 1481 |   +0.99  727 |   +2.85 1243 |  Xavier
1037  Sharnecce Currie-Jelks    =  +1.07      420  |   +1.72  447 |   -0.65 2240 |  +10.86  673 |  Murray St.
1038  Ashley Singhateh          =  +1.07      448  |   +1.10  750 |   -0.03 1658 |   -3.22 1788 |  Indiana St.
1039  Samirah Mamoudou          =  +1.07      215  |   +1.66  478 |   -0.59 2195 |   -4.09 1869 |  Jacksonville
1040  Tiara Bellamy             =  +1.06      271  |   +0.68 1025 |   +0.38 1222 |   +6.78  934 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Yasmeen Schmidt           =  +1.06      199  |   +0.83  910 |   +0.24 1383 |   +8.25  826 |  Grand Canyon
1042  Aroa Mangas               =  +1.05      142  |   +0.26 1336 |   +0.79  892 |   -6.19 2052 |  South Alabama
1043  Tessa Liggio              =  +1.05      320  |   +1.43  594 |   -0.38 1986 |   -0.17 1508 |  Bucknell
1044  Shay Ijiwoye              =  +1.04      510  |   +0.85  900 |   +0.19 1429 |   -4.70 1938 |  Stanford
1045  Jamisyn Stinson           =  +1.04      278  |   +1.71  450 |   -0.67 2268 |   -1.96 1675 |  North Florida
1046  Maia Jones                =  +1.04      339  |   +2.55  223 |   -1.51 2850 |   +1.16 1393 |  Santa Clara
1047  Kyla Hollier              =  +1.04      114  |   +0.14 1436 |   +0.90  804 |  +14.15  537 |  Colorado St.
1048  Ella Trinkaus             =  +1.04      204  |   +0.15 1423 |   +0.89  813 |   +5.27 1055 |  St. Bonaventure
1049  Jordan Wood               =  +1.03      124  |   +0.54 1133 |   +0.49 1121 |   +8.59  811 |  Duke
1050  Chelsea Bishop            =  +1.03      227  |   +1.22  681 |   -0.19 1820 |   +1.45 1370 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Bailey Flavell            =  +1.03      367  |   +0.87  883 |   +0.16 1456 |   -3.90 1850 |  Hawaii
1052  Meredith Tippner          =  +1.03      338  |   -0.21 1762 |   +1.24  562 |   +7.00  914 |  High Point
1053  Kearra Jones              =  +1.02      279  |   -0.20 1752 |   +1.22  571 |   +1.54 1362 |  Howard
1054  E'Marriha Johnson         =  +1.02      203  |   +1.68  466 |   -0.66 2254 |  +13.77  549 |  Louisiana Tech
1055  Carleigh Wenzel           =  +1.02      197  |   +0.04 1525 |   +0.98  741 |  +23.55  253 |  Virginia Tech
1056  Carmaya Bowman            =  +1.02      178  |   +0.10 1463 |   +0.91  796 |   -3.26 1791 |  Mercyhurst
1057  Talia Maxwell             =  +1.01      260  |   +1.66  476 |   -0.65 2244 |   +0.78 1427 |  Cal St. Fullerton
1058  Alexis Cortez             =  +1.01      367  |   +0.93  843 |   +0.08 1540 |   +2.11 1309 |  Air Force
1059  CJ Latta                  =  +1.01      225  |   +1.61  499 |   -0.60 2199 |   +5.15 1065 |  Boise St.
1060  Ava Zediker               =  +1.01      453  |   +1.47  575 |   -0.45 2071 |   +0.10 1490 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jade Jones                =  +1.00      301  |   -0.74 2236 |   +1.75  331 |   +6.91  923 |  Cincinnati
1062  Asha Nightingale          =  +1.00      208  |   +0.16 1410 |   +0.84  849 |   +4.73 1104 |  Davidson
1063  Dora Kastl                =  +1.00      224  |   +1.22  686 |   -0.22 1846 |   +6.43  959 |  Yale
1064  Paulina Hernandez         =  +1.00      261  |   +0.45 1201 |   +0.55 1086 |   -2.47 1718 |  Youngstown St.
1065  Destiny Thomas            =  +0.99      253  |   +0.80  932 |   +0.19 1430 |   +5.06 1074 |  Memphis
1066  Elise Horne               =  +0.99      130  |   +0.83  907 |   +0.16 1458 |   -6.08 2042 |  UTRGV
1067  Marta Fernandez           =  +0.99      240  |   +1.12  741 |   -0.13 1759 |   +6.20  980 |  Cincinnati
1068  Krista Lukasevica         =  +0.98      183  |   -0.27 1824 |   +1.25  556 |   +3.36 1201 |  UTEP
1069  Amari Worsham             =  +0.98      108  |   -0.23 1775 |   +1.21  575 |   +0.51 1455 |  Liberty
1070  Kayl Petersen             =  +0.98      344  |   +0.64 1058 |   +0.34 1273 |   +4.32 1129 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Brooke Nichelson          =  +0.98      176  |   +0.49 1162 |   +0.48 1129 |   +7.92  853 |  Eastern Ky.
1072  Amiyah Buchanan           =  +0.97      217  |   +0.69 1011 |   +0.28 1327 |   -4.48 1912 |  Southern Ind.
1073  Avery Sussex              =  +0.97      377  |   +0.37 1260 |   +0.60 1048 |   +0.03 1493 |  UC Davis
1074  Monet Dance               =  +0.97      225  |   +0.30 1311 |   +0.68  988 |   +5.39 1041 |  William & Mary
1075  Kaylyn Buchanon           =  +0.97      109  |   +0.69 1010 |   +0.27 1341 |   +5.27 1054 |  Western Mich.
1076  Jing Xuan Zheng           =  +0.96      394  |   -0.39 1937 |   +1.35  497 |  -10.22 2326 |  Tennessee St.
1077  Mary Hollensteiner        =  +0.96      214  |   -0.14 1703 |   +1.11  653 |   +3.69 1175 |  Harvard
1078  Kailyn Gilbert            =  +0.95      464  |   -0.20 1747 |   +1.15  621 |   +8.95  787 |  Texas A&M
1079  Laine McGurk              =  +0.95      367  |   +0.04 1528 |   +0.92  792 |   +5.36 1044 |  Drexel
1080  Paris Gilmore             =  +0.95      184  |   +0.95  825 |   -0.00 1624 |   +8.26  824 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Olivia Olson              =  +0.95      393  |   +0.26 1340 |   +0.69  974 |   +5.63 1018 |  Marshall
1082  Olivia Ostoni             =  +0.95      227  |   -0.22 1769 |   +1.17  601 |   -0.64 1552 |  La Salle
1083  Jessica Ajayi             =  +0.95      135  |   +0.84  905 |   +0.11 1512 |   +7.98  847 |  San Diego
1084  Jayda McNabb              =  +0.95      391  |   +0.49 1168 |   +0.46 1153 |   +2.06 1313 |  Air Force
1085  Zachara Perkins           =  +0.94      458  |   +0.69 1015 |   +0.26 1357 |  +15.01  502 |  Rutgers
1086  Mia Kalich                =  +0.94      295  |   +0.50 1156 |   +0.44 1167 |   -0.53 1541 |  Youngstown St.
1087  Caia Rose                 =  +0.94      225  |   -0.03 1587 |   +0.97  746 |  +16.87  446 |  Wisconsin
1088  Krystal Arnason           =  +0.94      254  |   +0.05 1515 |   +0.89  811 |   +2.53 1273 |  Idaho St.
1089  Emma Leon                 =  +0.94      140  |   +0.71  996 |   +0.23 1391 |   -0.75 1560 |  Liberty
1090  Jovana Jevtovic           =  +0.93      137  |   +0.88  873 |   +0.05 1575 |  +16.61  457 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Ja'Kyah Smith             =  +0.93      297  |   -0.24 1779 |   +1.17  605 |  +17.36  432 |  Tulane
1092  Abigail Casper            =  +0.93      192  |   +0.45 1197 |   +0.48 1135 |   -0.23 1516 |  Holy Cross
1093  Kennedy Harris            =  +0.93      265  |   +0.00 1555 |   +0.93  783 |  +13.27  572 |  West Virginia
1094  Millie Pearson            =  +0.92      128  |   +0.63 1069 |   +0.30 1307 |   -8.77 2238 |  Morehead St.
1095  Eleonora Villa            =  +0.92      384  |   -0.29 1842 |   +1.21  577 |   -2.95 1761 |  Washington St.
1096  Laia Crespin Pastor       =  +0.92      348  |   +1.08  763 |   -0.16 1780 |   +5.73 1010 |  VCU
1097  Jasmyn Lott               =  +0.92      341  |   +1.20  698 |   -0.28 1898 |   -1.46 1630 |  UNLV
1098  Destiny Bynum-Johnson     =  +0.92      379  |   +0.92  845 |   -0.01 1629 |   -1.55 1637 |  Howard
1099  Madison Naro              =  +0.92      294  |   +0.26 1338 |   +0.66 1000 |   +6.55  949 |  UC Santa Barbara
1100  Evie Bruce                =  +0.92      159  |   +0.59 1094 |   +0.32 1281 |  +10.90  666 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Amina Gray                =  +0.92      430  |   +0.12 1450 |   +0.80  880 |   +0.74 1432 |  Arkansas St.
1102  Kaylee Yarbrough          =  +0.91      322  |   +0.72  988 |   +0.19 1427 |   -5.11 1970 |  Samford
1103  Carmen Richardson         =  +0.91      318  |   -0.91 2360 |   +1.82  306 |   +7.02  910 |  ETSU
1104  Allie Daniels             =  +0.91      258  |   +2.02  352 |   -1.11 2635 |  -12.21 2466 |  Wright St.
1105  Erica Carr                =  +0.91      276  |   +0.79  938 |   +0.12 1503 |   -8.98 2246 |  Northwestern St.
1106  Athena Tomlinson          =  +0.91      474  |   +0.13 1439 |   +0.78  902 |   +3.28 1208 |  Boston College
1107  KaMyra Barber             =  +0.91      229  |   +0.31 1299 |   +0.60 1051 |   +4.52 1115 |  North Texas
1108  Maliyah Meeks             =  +0.91      163  |   +0.77  950 |   +0.14 1482 |   -2.82 1752 |  Troy
1109  Jazmyne Jackson           =  +0.90      348  |   +1.69  459 |   -0.79 2389 |   -0.64 1553 |  Louisiana
1110  Hadley Thul               =  +0.90      306  |   +1.51  551 |   -0.61 2214 |   -0.77 1562 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Courtenay Lee             =  +0.90      110  |   -0.24 1785 |   +1.14  633 |   -9.38 2269 |  Southeast Mo. St.
1112  Carletta Bennett          =  +0.90      344  |   +0.83  906 |   +0.06 1564 |   -0.50 1536 |  Binghamton
1113  Kaelyn Hamilton           =  +0.90      341  |   +1.56  524 |   -0.66 2256 |   +7.29  882 |  Houston
1114  Jessica Petrie            =  +0.89      188  |   +0.47 1180 |   +0.42 1183 |  +15.64  484 |  Indiana
1115  Greta Ramon               =  +0.89      184  |   -0.26 1812 |   +1.15  617 |   +0.60 1448 |  North Ala.
1116  Akeelah Lafleur           =  +0.89      149  |   -0.32 1871 |   +1.21  580 |   +7.14  895 |  Towson
1117  Kendall Perry             =  +0.88      120  |   -0.05 1609 |   +0.93  781 |  +12.09  628 |  Georgetown
1118  Kenley McCarn             =  +0.88      435  |   +0.69 1012 |   +0.19 1431 |   -6.54 2075 |  Belmont
1119  Ivona Djikanovic          =  +0.88      329  |   +0.94  832 |   -0.06 1686 |   +5.34 1047 |  St. Bonaventure
1120  Ashleigh Connor           =  +0.88      352  |   +0.51 1150 |   +0.37 1244 |  +10.44  696 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Elisabeth Aegisdottir     =  +0.88      224  |   +0.66 1039 |   +0.22 1404 |   -3.17 1781 |  Liberty
1122  Princess Okafor Nweze     =  +0.88      173  |   +0.39 1244 |   +0.49 1127 |   -0.53 1542 |  CSUN
1123  Awa Fane                  =  +0.87      174  |   -0.59 2122 |   +1.46  447 |   +5.46 1036 |  Stony Brook
1124  Kirston Verhulst          =  +0.87      378  |   +0.71  991 |   +0.15 1463 |   -0.20 1513 |  Middle Tenn.
1125  Shamira Morton            =  +0.87      177  |   +0.91  856 |   -0.04 1672 |   +3.49 1191 |  Seton Hall
1126  Ellie McDermid            =  +0.87      445  |   -0.64 2154 |   +1.51  425 |   -1.20 1611 |  Bradley
1127  Tamya Smith               =  +0.86      238  |   +1.77  434 |   -0.91 2501 |   +3.84 1161 |  Memphis
1128  Ann Zachariah             =  +0.86      272  |   +0.88  882 |   -0.02 1650 |   +8.65  808 |  VCU
1129  Helena Danielewicz        =  +0.86      250  |   +0.87  885 |   -0.01 1630 |   +7.44  876 |  Wake Forest
1130  Kaemyn Bekemeier          =  +0.86      423  |   -0.67 2177 |   +1.52  417 |   +5.63 1021 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Cerina Rolle              =  +0.85      423  |   +0.93  839 |   -0.08 1705 |   -1.81 1664 |  FGCU
1132  Nataliyah Gray            =  +0.84      222  |   +0.14 1429 |   +0.70  966 |  +14.78  509 |  Tulane
1133  Marina Radocaj            =  +0.84      175  |   -0.32 1870 |   +1.16  615 |   +1.50 1364 |  Pacific
1134  Bailey Tabeling           =  +0.84      288  |   +0.76  956 |   +0.08 1545 |   -0.96 1586 |  Ohio
1135  Helen Holley              =  +0.84      208  |   +0.41 1223 |   +0.42 1184 |   -3.84 1844 |  Ball St.
1136  Angelina Nice             =  +0.83      334  |   -1.20 2585 |   +2.03  235 |   -6.17 2049 |  Radford
1137  Aurora Almón              =  +0.83      126  |   -0.16 1716 |   +0.99  723 |  +15.59  486 |  Florida
1138  Juliana Rodger            =  +0.83      199  |   +1.41  601 |   -0.58 2185 |   -2.81 1749 |  Morehead St.
1139  Lilli Barnes              =  +0.83      346  |   +1.06  772 |   -0.23 1851 |   -3.45 1808 |  Ball St.
1140  Mya Kone                  =  +0.83      428  |   -0.72 2219 |   +1.55  398 |   +0.67 1442 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Taya Ellis                =  +0.83      246  |   -0.29 1839 |   +1.12  648 |  +18.53  393 |  Butler
1142  Cail Jahnke               =  +0.83      109  |   -0.17 1729 |   +1.00  720 |  +18.32  401 |  Colorado
1143  Kynnedi Davis             =  +0.83      378  |   +1.12  738 |   -0.29 1906 |   +4.76 1100 |  Southern Ill.
1144  Makena Christian          =  +0.83      179  |   +0.86  891 |   -0.03 1659 |  +23.93  241 |  Minnesota
1145  Kimmie Hicks              =  +0.83      162  |   +0.56 1117 |   +0.26 1352 |  +10.44  695 |  UNCW
1146  Caroline Lyles            =  +0.83      296  |   -0.28 1830 |   +1.10  657 |   -2.29 1700 |  Tarleton St.
1147  Sophia Askew-Goncalves    =  +0.83      115  |   +0.70 1005 |   +0.13 1489 |  -10.99 2391 |  Grambling
1148  Cori Allen                =  +0.82      260  |   +0.91  854 |   -0.09 1724 |   +7.04  904 |  Dayton
1149  Danae Powell              =  +0.82      332  |   -1.34 2654 |   +2.17  204 |   +6.02  993 |  LMU (CA)
1150  Kristen McMillan          =  +0.82      306  |   -0.06 1621 |   +0.88  819 |   -0.27 1518 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Erin Condron              =  +0.82      313  |   +0.17 1399 |   +0.65 1008 |   +0.94 1413 |  UC San Diego
1152  Evelyn McKnight           =  +0.82      291  |   +0.47 1177 |   +0.34 1265 |   -1.70 1657 |  Youngstown St.
1153  Casey Harter              =  +0.82      493  |   +2.25  285 |   -1.44 2812 |   +4.38 1125 |  Northwestern
1154  Pien Steenbergen          =  +0.82      209  |   -0.71 2207 |   +1.52  416 |   +8.09  837 |  Texas A&M
1155  Laterria Green            =  +0.81      103  |   +0.08 1491 |   +0.73  934 |   +1.10 1403 |  Longwood
1156  Piper Engelby             =  +0.81      351  |   -0.28 1837 |   +1.09  665 |   +4.84 1095 |  NJIT
1157  Ritorya Tamilo            =  +0.81      316  |   -0.10 1660 |   +0.91  798 |   -4.22 1885 |  Hawaii
1158  Hilary Behrens            =  +0.81      129  |   +1.81  421 |   -1.00 2561 |   +0.64 1445 |  South Dakota St.
1159  Lexi Carlsen              =  +0.81      285  |   +1.19  704 |   -0.39 1992 |   -0.43 1534 |  Drake
1160  Gerda Raulusaityte        =  +0.81      273  |   +0.39 1239 |   +0.41 1197 |   +4.98 1085 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Olivia Fleming            =  +0.80      301  |   -0.03 1593 |   +0.84  857 |   -1.08 1596 |  Lehigh
1162  Yu Han Lin                =  +0.80      360  |   +0.79  937 |   +0.01 1616 |   +2.49 1275 |  Marquette
1163  Macey Fegan               =  +0.80      333  |   +1.10  747 |   -0.30 1914 |   -6.14 2045 |  Akron
1164  My'Asia Young             =  +0.79      249  |   +0.02 1538 |   +0.76  913 |  +10.08  713 |  Western Caro.
1165  Zoe Shaw                  =  +0.79      120  |   +0.56 1118 |   +0.23 1395 |  +13.23  573 |  UC Santa Barbara
1166  Angela Williams           =  +0.78      281  |   +0.29 1318 |   +0.50 1119 |   +5.35 1046 |  UMBC
1167  Anna Foley                =  +0.78      244  |   +0.83  912 |   -0.04 1673 |   -0.16 1507 |  Villanova
1168  Kyra Anderson             =  +0.78      300  |   +0.75  966 |   +0.04 1589 |  +16.78  449 |  Texas St.
1169  Reagan Jackson            =  +0.78      237  |   -0.12 1679 |   +0.90  805 |   +5.15 1066 |  Cincinnati
1170  Nila Giraud               =  +0.78      167  |   +0.81  920 |   -0.03 1660 |   +4.26 1131 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Deborah Davenport         =  +0.78      152  |   -1.01 2433 |   +1.79  318 |  +18.38  400 |  Arizona St.
1172  Sophia Loden              =  +0.78      297  |   +1.13  736 |   -0.35 1951 |   -4.96 1958 |  Southern Ind.
1173  Brilee Price              =  +0.78      198  |   -0.45 1982 |   +1.22  570 |   +4.99 1082 |  Austin Peay
1174  Amanda Muse               =  +0.78      118  |   +0.65 1045 |   +0.12 1496 |  +17.11  441 |  UCLA
1175  Chikae Desdunes           =  +0.77      204  |   +0.01 1551 |   +0.76  911 |  +16.84  448 |  Rutgers
1176  Francie Morris            =  +0.77      310  |   +0.73  977 |   +0.04 1585 |   -4.79 1943 |  Samford
1177  Stella Sakalas            =  +0.77      116  |   +0.98  815 |   -0.21 1834 |  +18.87  379 |  BYU
1178  Samara Morrow             =  +0.77      175  |   +1.38  622 |   -0.61 2212 |  +13.47  564 |  Abilene Christian
1179  Shariah Gailes            =  +0.77      264  |   +0.86  893 |   -0.09 1719 |   -1.13 1603 |  Canisius
1180  Seleh Harmon              =  +0.77      307  |   +1.17  717 |   -0.40 2012 |   +4.97 1086 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jacklynn Hosier           =  +0.76      345  |   +1.14  730 |   -0.38 1991 |   +4.98 1083 |  Vermont
1182  Yahmani McKayle           =  +0.76      410  |   +0.10 1467 |   +0.66 1003 |   +2.14 1306 |  Massachusetts
1183  Aili Tanke                =  +0.76      383  |   +0.41 1228 |   +0.35 1260 |   -5.88 2030 |  Nevada
1184  Amelia Pfeiffer           =  +0.75      166  |   +0.47 1175 |   +0.28 1324 |   +3.26 1211 |  Tennessee Tech
1185  Princess Moody            =  +0.75      417  |   -1.59 2791 |   +2.34  158 |   -4.70 1937 |  Providence
1186  Leah Keyes                =  +0.75      129  |   -0.22 1765 |   +0.97  747 |   +6.40  961 |  UNCW
1187  Kennedy Umeh              =  +0.74      156  |   -0.34 1890 |   +1.08  671 |   -3.77 1835 |  Stanford
1188  Maddy Potts               =  +0.74      215  |   -0.11 1668 |   +0.85  844 |   -2.41 1711 |  Saint Joseph's
1189  Jordyn DeVaughn           =  +0.74      302  |   +0.63 1066 |   +0.11 1515 |   +2.80 1250 |  Air Force
1190  Reese Zemitis             =  +0.74      351  |   +1.17  718 |   -0.43 2049 |   -1.12 1602 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Ilse de Vries             =  +0.73      186  |   +0.29 1315 |   +0.44 1161 |   -2.24 1695 |  Stanford
1192  Crislyn Rose              =  +0.73      458  |   +1.60  504 |   -0.87 2460 |   +0.32 1467 |  Arkansas St.
1193  Alli Robertson            =  +0.73      113  |   +0.96  822 |   -0.23 1850 |   -0.72 1558 |  Southern Ind.
1194  Camila De Pool            =  +0.73      130  |   +0.27 1335 |   +0.47 1147 |   -2.62 1732 |  Col. of Charleston
1195  Angelica Velez            =  +0.72      229  |   +0.37 1261 |   +0.35 1261 |   +9.88  726 |  Syracuse
1196  Jaelynn Scott             =  +0.72      104  |   -0.02 1584 |   +0.74  924 |  +20.36  330 |  Tulsa
1197  Aolani Woldai             =  +0.72      267  |   -0.82 2296 |   +1.54  406 |   +3.56 1189 |  UTEP
1198  Amya Moody                =  +0.72      117  |   +0.61 1086 |   +0.11 1506 |   -0.39 1531 |  CSUN
1199  Trinity Rowe              =  +0.72      331  |   +1.40  607 |   -0.68 2278 |   -0.37 1526 |  Western Ky.
1200  Kyiah Prestridge          =  +0.72      307  |   +1.11  745 |   -0.40 2006 |  +10.73  683 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Rylie Hite                =  +0.71      234  |   +0.80  931 |   -0.09 1722 |   -0.11 1502 |  East Carolina
1202  Keira Scott               =  +0.70      238  |   -0.39 1941 |   +1.10  659 |  +12.30  617 |  Syracuse
1203  Angelina Hodgens          =  +0.70      112  |   -0.41 1949 |   +1.11  649 |   -6.65 2082 |  Sacred Heart
1204  Emily Robinson            =  +0.70      493  |   +1.25  670 |   -0.55 2162 |   +9.31  765 |  Arkansas
1205  Believe Tshibangu         =  +0.70      207  |   +0.24 1347 |   +0.46 1152 |   -6.15 2046 |  Eastern Mich.
1206  Belle Ratliff             =  +0.70      246  |   +0.04 1524 |   +0.66  999 |   -4.17 1877 |  North Florida
1207  Olivia Moore              =  +0.70      231  |   +0.97  817 |   -0.28 1895 |  -10.75 2361 |  Northern Ariz.
1208  Jania Akins               =  +0.69      138  |   -0.04 1600 |   +0.73  943 |   -2.26 1699 |  Canisius
1209  Felicia Jacobs            =  +0.69      208  |   -1.17 2556 |   +1.85  298 |   +3.89 1154 |  Hofstra
1210  Eva Levingston            =  +0.68      220  |   +0.85  895 |   -0.17 1790 |   -1.66 1650 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Samantha Serrano          =  +0.68      214  |   -0.24 1786 |   +0.92  790 |   -0.80 1567 |  East Texas A&M
1212  Evyn Carrier              =  +0.68      202  |   +1.62  493 |   -0.94 2515 |   +9.96  721 |  UIC
1213  Angela Carroll            =  +0.68      261  |   +0.86  889 |   -0.18 1805 |   +1.71 1343 |  Arkansas St.
1214  Jaeda Murphy              =  +0.68      319  |   -0.02 1579 |   +0.70  970 |   -3.41 1801 |  Milwaukee
1215  Raina McGowens            =  +0.68      388  |   +0.06 1508 |   +0.61 1034 |   +7.43  877 |  Furman
1216  Tristan Rickenbacker      =  +0.68      170  |   +0.47 1176 |   +0.21 1411 |   +0.34 1463 |  East Carolina
1217  Sumayah Sugapong          =  +0.68      374  |   +0.78  943 |   -0.10 1732 |   +6.14  984 |  Arizona
1218  Amourie Porter            =  +0.68      329  |   +0.64 1056 |   +0.03 1592 |   +8.81  798 |  South Fla.
1219  Jocelyn Schiller          =  +0.68      323  |   +0.75  964 |   -0.07 1699 |   -0.35 1523 |  North Dakota St.
1220  Vanessa Harris            =  +0.67      403  |   +0.68 1029 |   -0.01 1633 |  +11.38  650 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Emma Zuccon               =  +0.67      220  |   +0.68 1031 |   -0.01 1635 |   -4.48 1911 |  UAlbany
1222  Sofia Alonso              =  +0.67      383  |   +2.44  253 |   -1.77 2942 |   +5.93  999 |  California Baptist
1223  Maren Westin              =  +0.67      127  |   +0.17 1396 |   +0.49 1123 |   +7.76  863 |  Green Bay
1224  Jasmine Timmerson         =  +0.66      190  |   -0.28 1836 |   +0.94  770 |   +3.96 1148 |  Davidson
1225  Tina Njike                =  +0.66      320  |   -0.01 1570 |   +0.67  994 |   +5.22 1057 |  Penn
1226  Morgan Hawkins            =  +0.66      221  |   +0.44 1206 |   +0.22 1403 |  -12.39 2475 |  Northern Ariz.
1227  Sammie Wagner             =  +0.65      293  |   +1.48  563 |   -0.83 2418 |   +2.74 1252 |  San Diego
1228  Samira Khalil             =  +0.64      122  |   +1.92  384 |   -1.28 2741 |   +3.28 1209 |  Elon
1229  Francesca Schiro          =  +0.63      363  |   +0.34 1274 |   +0.29 1309 |   +0.20 1476 |  Siena
1230  Emilie Bessell            =  +0.63      320  |   +0.50 1155 |   +0.13 1486 |   +3.48 1196 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Doneelah Washington       =  +0.63      310  |   +0.07 1504 |   +0.57 1070 |  +19.55  353 |  Ole Miss
1232  Daisia Mitchell           =  +0.62      268  |   -1.40 2691 |   +2.03  242 |   -2.22 1692 |  App State
1233  Madisyn Jordan            =  +0.62      182  |   -0.47 2002 |   +1.09  664 |   +6.69  939 |  Wake Forest
1234  Mia James                 =  +0.62      291  |   +0.31 1301 |   +0.31 1294 |   -6.50 2072 |  Col. of Charleston
1235  Larissa Hubbard           =  +0.62      143  |   -1.37 2670 |   +1.99  251 |   +5.07 1072 |  Lamar University
1236  Olivia Kulyk              =  +0.62      239  |   -0.36 1917 |   +0.99  728 |   +5.05 1075 |  Fordham
1237  Jayla McClinton           =  +0.62      225  |   +1.38  617 |   -0.76 2353 |   -1.24 1614 |  SIUE
1238  Mahliya Wilson            =  +0.62      106  |   +0.20 1384 |   +0.42 1187 |   +1.08 1405 |  Seattle U
1239  Charlotte Tuhy            =  +0.62      158  |   +0.40 1237 |   +0.22 1398 |   -0.79 1566 |  Stanford
1240  Elizabeth Gentry          =  +0.62      285  |   -1.31 2641 |   +1.93  271 |   +1.43 1374 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Whitney Hart              =  +0.61      260  |   +0.47 1179 |   +0.14 1476 |   +5.68 1013 |  Southern Miss.
1242  Luna Ueda                 =  +0.61      398  |   -0.12 1681 |   +0.74  931 |   +3.89 1152 |  Eastern Ky.
1243  Avory DeCoite             =  +0.61      122  |   +0.14 1432 |   +0.47 1142 |   -0.83 1575 |  Montana
1244  Ava Card                  =  +0.61      262  |   +0.69 1013 |   -0.08 1707 |   +8.37  819 |  Chattanooga
1245  Kylee Hunt                =  +0.61      392  |   -0.43 1966 |   +1.04  699 |   -7.44 2144 |  ULM
1246  Asani Ceaser              =  +0.61      219  |   +0.63 1071 |   -0.02 1653 |   +2.05 1314 |  Harvard
1247  Zuri Ransom               =  +0.60      273  |   -0.17 1727 |   +0.77  905 |   +0.28 1470 |  Western Mich.
1248  Sydney Mobley             =  +0.60      214  |   +0.19 1387 |   +0.41 1201 |  +18.46  396 |  Ohio St.
1249  Yakiya Milton             =  +0.60      127  |   +0.66 1044 |   -0.06 1683 |  +13.45  566 |  Clemson
1250  Layla Hays                =  +0.59      112  |   -0.54 2072 |   +1.13  636 |  +21.08  305 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Kylie Ray                 =  +0.59      467  |   +0.92  852 |   -0.32 1924 |   +2.43 1281 |  San Diego
1252  Sarah Miller              =  +0.59      209  |   -0.45 1981 |   +1.04  697 |   +3.74 1170 |  UC Irvine
1253  Reagan Wilson             =  +0.59      185  |   +0.80  934 |   -0.21 1833 |   +3.64 1182 |  Toledo
1254  Karolina Padilla          =  +0.58      227  |   -0.62 2144 |   +1.21  581 |   -5.41 1998 |  Denver
1255  Makayla Jackson           =  +0.58      420  |   -0.51 2045 |   +1.10  660 |   -3.37 1797 |  Detroit Mercy
1256  Bailey Barnhard           =  +0.58      370  |   +0.39 1241 |   +0.19 1432 |   +3.73 1171 |  San Diego St.
1257  Maja Uranker              =  +0.58      125  |   +0.38 1256 |   +0.20 1415 |  +23.20  260 |  Miami (FL)
1258  Tatum Woodson             =  +0.58      286  |   -0.40 1945 |   +0.98  733 |   -7.08 2113 |  Belmont
1259  Marta Forsline            =  +0.58      334  |   +0.45 1199 |   +0.13 1491 |   -1.15 1606 |  UC Davis
1260  Kaitlin Cassidy           =  +0.57      191  |   +0.30 1309 |   +0.27 1350 |   -2.30 1702 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Mallory Miller            =  +0.57      150  |   +0.76  959 |   -0.19 1816 |  +19.95  344 |  Florida
1262  Hailee Swain              =  +0.56      422  |   -0.18 1732 |   +0.74  926 |   -2.31 1705 |  Stanford
1263  Mary-Kate Tshibuabua      =  +0.56      294  |   +1.08  758 |   -0.52 2134 |   +5.99  995 |  George Mason
1264  Carmen Morales Romero     =  +0.56      258  |   +1.05  781 |   -0.48 2101 |   +6.54  952 |  Southern Ill.
1265  Claudia Acin              =  +0.56      165  |   +2.03  348 |   -1.47 2831 |   -3.16 1779 |  Liberty
1266  Chauncey Andersen         =  +0.56      196  |   -0.35 1893 |   +0.91  801 |   +7.48  874 |  UC Santa Barbara
1267  Cambree Blackham          =  +0.56      325  |   -0.56 2093 |   +1.12  642 |   -0.15 1505 |  Utah Valley
1268  Teagan Erickson           =  +0.56      141  |   +0.32 1291 |   +0.24 1382 |   +0.28 1469 |  Montana St.
1269  Gabby Reynolds            =  +0.56      361  |   +1.15  727 |   -0.59 2192 |   +3.89 1156 |  George Washington
1270  Kennedy Holman            =  +0.55      160  |   -0.77 2258 |   +1.32  512 |   +7.35  881 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Naomy Zonzon-Huyghe       =  +0.55      192  |   -1.07 2484 |   +1.63  373 |   +5.17 1064 |  UC Santa Barbara
1272  Ayala Oren                =  +0.55      435  |   +0.17 1406 |   +0.38 1225 |   +4.80 1097 |  Duquesne
1273  Emma Rogers               =  +0.54      107  |   +0.64 1057 |   -0.10 1727 |  +16.01  475 |  Fairfield
1274  Ari Woodard               =  +0.54      311  |   +0.73  984 |   -0.19 1810 |   +1.61 1353 |  Seton Hall
1275  Natalie Ramsey            =  +0.54      124  |   +0.10 1464 |   +0.44 1171 |   +5.88 1002 |  South Dakota
1276  Miyah Verse               =  +0.54      372  |   +0.24 1349 |   +0.30 1304 |   +7.09  899 |  Texas A&M
1277  Alli Zajac                =  +0.54      186  |   +1.56  518 |   -1.03 2586 |   -7.08 2114 |  Eastern Mich.
1278  Indiah Hutchinson         =  +0.53      121  |   +0.41 1224 |   +0.12 1495 |   +0.73 1433 |  Howard
1279  Breauna Ware              =  +0.53      387  |   +0.31 1296 |   +0.22 1401 |   +4.18 1135 |  Wake Forest
1280  Terrayah McCoy            =  +0.53      250  |   +1.23  678 |   -0.71 2296 |   -3.80 1841 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Milana Nenadic            =  +0.53      108  |   +1.05  779 |   -0.52 2131 |   +0.72 1436 |  Seattle U
1282  Lucia Navarro             =  +0.53      193  |   -0.31 1866 |   +0.84  855 |   -3.47 1809 |  Tarleton St.
1283  Danika Galea              =  +0.53      106  |   +0.08 1492 |   +0.45 1159 |   -3.14 1777 |  Utah St.
1284  Emma Lizotte              =  +0.52      125  |   -0.27 1817 |   +0.79  891 |   +0.56 1451 |  Holy Cross
1285  Brittany Harshaw          =  +0.52      386  |   +0.98  814 |   -0.46 2077 |   +7.68  866 |  Kansas
1286  Addisen Mastriano         =  +0.52      107  |   +0.14 1434 |   +0.38 1221 |   -5.51 2002 |  Detroit Mercy
1287  Jada Gay                  =  +0.52      237  |   -0.24 1784 |   +0.76  917 |   +7.17  892 |  Southern Miss.
1288  Alden Yergey              =  +0.52      192  |   +0.78  942 |   -0.26 1880 |   +7.96  848 |  UMBC
1289  Jaidyn Harper             =  +0.52      149  |   +0.16 1412 |   +0.36 1250 |   +7.61  870 |  ETSU
1290  Grace Booth               =  +0.52      318  |   +1.03  791 |   -0.51 2121 |   +2.94 1232 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Hanna Medina Kajevic      =  +0.52      201  |   -1.84 2930 |   +2.36  154 |   +3.22 1217 |  Cleveland St.
1292  Nia Scott                 =  +0.52      339  |   -0.27 1821 |   +0.78  897 |   +6.94  922 |  Bryant
1293  Eve Alexander             =  +0.51      181  |   -0.30 1855 |   +0.81  872 |   -0.88 1580 |  FGCU
1294  Alannah Nerocker          =  +0.51      280  |   -1.84 2931 |   +2.35  156 |   -3.72 1827 |  Bethune-Cookman
1295  Lev Feiman                =  +0.51      259  |   -0.18 1737 |   +0.69  977 |   +3.59 1188 |  UC San Diego
1296  Jordan Ode                =  +0.51      385  |   +1.18  710 |   -0.68 2274 |   +0.83 1423 |  Georgia Tech
1297  Osadebamwen Igbinedion Om =  +0.50      293  |   -0.79 2274 |   +1.29  534 |   -5.77 2024 |  Valparaiso
1298  Isabella Wesley           =  +0.50      294  |   +0.33 1284 |   +0.17 1449 |   +0.03 1494 |  Brown
1299  Grace Mbugua              =  +0.50      143  |   +0.22 1370 |   +0.28 1323 |  +23.55  252 |  Louisville
1300  Aurelie Vanderstraeten    =  +0.50      259  |   -0.29 1848 |   +0.79  887 |   -0.99 1589 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Luisa Vydrova             =  +0.50      300  |   -0.38 1926 |   +0.88  820 |   +4.60 1110 |  Yale
1302  Erin Rodgers              =  +0.50      266  |   +0.77  953 |   -0.27 1881 |   +0.63 1447 |  Fla. Atlantic
1303  Carrington Jones          =  +0.50      320  |   +0.73  981 |   -0.23 1852 |  -14.24 2568 |  Southeast Mo. St.
1304  Eleecia Carter            =  +0.50      291  |   +1.04  784 |   -0.54 2152 |   +4.96 1087 |  UAB
1305  Shakara McCline           =  +0.50      273  |   -0.24 1790 |   +0.74  930 |   +5.51 1031 |  Southern Ill.
1306  Grace Hintz               =  +0.50      258  |   +1.35  633 |   -0.85 2439 |   +0.17 1482 |  Weber St.
1307  Janessa Kelley            =  +0.49      179  |   -0.15 1713 |   +0.65 1009 |  -14.03 2555 |  Alabama A&M
1308  Keiara Gregory            =  +0.49      112  |   -0.67 2180 |   +1.17  609 |   +3.77 1168 |  Bethune-Cookman
1309  Mikayla Werner            =  +0.49      313  |   -1.01 2431 |   +1.50  428 |   -0.87 1578 |  St. Thomas (MN)
1310  Alyvia McCorkle           =  +0.49      301  |   +0.72  985 |   -0.24 1861 |   +4.54 1113 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Janae Kent                =  +0.49      313  |   +0.55 1124 |   -0.06 1690 |   +5.06 1073 |  Texas A&M
1312  Aicha Bah                 =  +0.49      291  |   +0.34 1277 |   +0.15 1470 |   -3.09 1771 |  Washington St.
1313  Kamryn Doty               =  +0.48      311  |   -0.32 1872 |   +0.80  877 |   +2.67 1259 |  Elon
1314  Lyriq Mastin              =  +0.48      231  |   -0.05 1615 |   +0.53 1096 |   +0.16 1483 |  Tennessee Tech
1315  Journee Harris            =  +0.48      102  |   +0.16 1418 |   +0.32 1280 |   -5.22 1981 |  Southeast Mo. St.
1316  Gabriela Escorial Ferrero =  +0.48      186  |   +0.46 1187 |   +0.02 1604 |   +2.53 1274 |  Seattle U
1317  Dorja Zaja                =  +0.48      145  |   -0.26 1808 |   +0.74  929 |  +12.32  614 |  Wisconsin
1318  Ofir Parpara              =  +0.47      121  |   +0.22 1374 |   +0.25 1362 |   -2.25 1697 |  Akron
1319  Aliya McIver              =  +0.47      356  |   -0.17 1722 |   +0.64 1017 |   +3.78 1167 |  Rider
1320  Dominique Nesland         =  +0.47      257  |   +1.66  477 |   -1.19 2687 |   -5.14 1972 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Alisha Murray             =  +0.47      206  |   -0.85 2317 |   +1.32  517 |  -13.80 2544 |  Alabama A&M
1322  Anjanae Richardson        =  +0.47      316  |   +0.91  855 |   -0.45 2062 |   +2.92 1235 |  Memphis
1323  Cora Horvath              =  +0.47      298  |   +0.41 1221 |   +0.05 1573 |   -1.68 1653 |  East Texas A&M
1324  Channah Gannon            =  +0.47      185  |   -0.54 2077 |   +1.01  718 |   -6.26 2058 |  Southern Ind.
1325  Molly Ladwig              =  +0.46      229  |   -0.50 2022 |   +0.96  756 |   +9.60  746 |  Arizona
1326  Ivy Brown                 =  +0.46      301  |   -0.00 1560 |   +0.47 1146 |  +11.43  647 |  Fresno St.
1327  Madison Roman             =  +0.46      387  |   +0.27 1328 |   +0.19 1438 |   +0.07 1491 |  UAlbany
1328  Sophia Mindermann         =  +0.46      320  |   +0.50 1157 |   -0.04 1669 |   -1.95 1673 |  Pacific
1329  Marta Guilera             =  +0.46      247  |   -0.41 1948 |   +0.87  827 |   -2.82 1750 |  Winthrop
1330  Gabby Wilke               =  +0.46      236  |   -0.36 1911 |   +0.82  870 |   -4.34 1896 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Ashley Chea               =  +0.45      383  |   +1.73  444 |   -1.27 2738 |   +4.50 1118 |  Princeton
1332  Mauriana Hashemian-Orr    =  +0.45      107  |   -0.34 1882 |   +0.79  890 |   +8.81  797 |  UC Santa Barbara
1333  N'na Konate               =  +0.45      170  |   +0.20 1380 |   +0.25 1364 |   +5.78 1007 |  George Washington
1334  Jordan Barnes             =  +0.45      113  |   +0.34 1280 |   +0.12 1501 |   +4.65 1107 |  Rider
1335  Jayci Rath                =  +0.45      215  |   -0.25 1801 |   +0.70  964 |   +0.77 1428 |  St. Thomas (MN)
1336  Mikaia Litza              =  +0.45      548  |   +1.67  472 |   -1.22 2708 |   +3.12 1221 |  DePaul
1337  E'Zaria Adams             =  +0.45      235  |   +1.92  385 |   -1.47 2832 |   -3.94 1855 |  IU Indy
1338  Caroline Mullins          =  +0.45      307  |   +0.92  846 |   -0.48 2093 |   -2.48 1720 |  Coastal Carolina
1339  Aubrey Hishaw             =  +0.44      219  |   -0.78 2264 |   +1.22  572 |   -7.06 2111 |  Oral Roberts
1340  Destiny Whitaker          =  +0.44      125  |   +0.60 1088 |   -0.16 1782 |   +1.91 1320 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Mikayla Johnson           =  +0.44      168  |   +0.63 1065 |   -0.19 1813 |  +10.46  693 |  UCF
1342  Emerie Bohanon            =  +0.44      153  |   +0.62 1077 |   -0.18 1795 |   +3.35 1203 |  Central Ark.
1343  Anaiah Jenkins            =  +0.44      158  |   +0.24 1356 |   +0.20 1412 |   -5.81 2026 |  Radford
1344  Mary Amoateng             =  +0.43      472  |   +0.24 1350 |   +0.19 1423 |   +5.37 1043 |  George Mason
1345  Caroline Dotsey           =  +0.43      311  |   +0.01 1548 |   +0.42 1188 |   +1.73 1339 |  Massachusetts
1346  Brooklyn Hall             =  +0.43      297  |   +0.49 1170 |   -0.06 1684 |   +3.76 1169 |  Marquette
1347  Claire Fraser             =  +0.43      337  |   +1.16  720 |   -0.74 2329 |   +1.44 1373 |  Seattle U
1348  Lizzie Holder             =  +0.42      234  |   +0.21 1375 |   +0.21 1409 |   -8.61 2229 |  Navy
1349  Francesca Baldassarre     =  +0.42      139  |   +0.23 1363 |   +0.19 1426 |  +22.86  267 |  Virginia Tech
1350  Jacei Denley              =  +0.42      320  |   -0.35 1895 |   +0.77  908 |   -1.03 1592 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Shorna Preston            =  +0.42      115  |   -1.19 2576 |   +1.61  377 |   +5.98  996 |  FIU
1352  Maayan Cohen              =  +0.42      285  |   +0.81  927 |   -0.39 1994 |   +3.36 1200 |  Middle Tenn.
1353  Emmie Streams-Stevens     =  +0.42      258  |   +0.81  925 |   -0.39 1997 |   -8.66 2232 |  Maine
1354  Damara Allen              =  +0.42      246  |   -0.37 1918 |   +0.79  893 |   -2.58 1726 |  UTSA
1355  Olivia Rodrigues          =  +0.41      294  |   +0.14 1427 |   +0.27 1344 |   -4.73 1940 |  Providence
1356  Kayla Greyvensteyn        =  +0.41      102  |   +1.05  778 |   -0.64 2237 |   -4.69 1934 |  American
1357  Addy Horsley              =  +0.41      199  |   +0.57 1115 |   -0.15 1776 |   -4.26 1888 |  Utah St.
1358  Abbie Boutilier           =  +0.41      264  |   -1.74 2879 |   +2.15  210 |  -12.88 2504 |  Eastern Ill.
1359  Jayla Hearp               =  +0.41      308  |   +0.59 1097 |   -0.18 1808 |   +0.68 1440 |  East Carolina
1360  Tannika Leger-Walker      =  +0.41      112  |   +0.10 1471 |   +0.31 1301 |  -11.15 2405 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Sam Wills                 =  +0.40      131  |   +0.39 1246 |   +0.02 1603 |   -3.66 1823 |  Harvard
1362  Melicia Nelson            =  +0.40      206  |   -0.18 1734 |   +0.58 1062 |   -1.82 1665 |  Southern Utah
1363  Bella Hasan               =  +0.40      208  |   +0.49 1169 |   -0.09 1714 |   -1.23 1613 |  Southern Utah
1364  Meghan Gentile            =  +0.40      326  |   +0.72  989 |   -0.31 1921 |   +0.80 1425 |  West Ga.
1365  Lauren Bailey             =  +0.40      174  |   -1.22 2597 |   +1.62  374 |  +10.54  690 |  Furman
1366  Ines Zounia               =  +0.40      122  |   +0.75  961 |   -0.35 1953 |   +3.26 1213 |  Grand Canyon
1367  Amaya Redd                =  +0.40      253  |   -0.97 2397 |   +1.37  493 |   +0.59 1449 |  Tennessee Tech
1368  Kaitlyn Duhon             =  +0.40      289  |   +1.10  748 |   -0.70 2292 |   +3.72 1173 |  Auburn
1369  Lia Anderson              =  +0.40      165  |   -0.24 1782 |   +0.63 1021 |   +0.95 1411 |  Ga. Southern
1370  Alexica Murphy            =  +0.40      265  |   +1.04  785 |   -0.64 2235 |   -3.52 1815 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Amit Arieli               =  +0.40      201  |   +0.82  913 |   -0.43 2043 |   -7.96 2191 |  Campbell
1372  Maria Burliga             =  +0.39      317  |   -0.03 1590 |   +0.43 1182 |   +6.50  955 |  San Francisco
1373  Quinn Eubank              =  +0.39      407  |   -0.14 1694 |   +0.53 1100 |   -6.63 2081 |  Belmont
1374  Aubrie Kierscht           =  +0.39      216  |   -0.46 1994 |   +0.85  841 |   +4.99 1081 |  USC Upstate
1375  Blayke Brackens           =  +0.39      181  |   -0.83 2309 |   +1.22  569 |   -1.22 1612 |  East Texas A&M
1376  Deja Evans                =  +0.39      294  |   +0.28 1321 |   +0.11 1520 |   -2.09 1686 |  Saint Joseph's
1377  Jailynn Brill             =  +0.38      279  |   -0.13 1689 |   +0.51 1110 |   -2.04 1683 |  East Texas A&M
1378  Khloe Ford                =  +0.38      343  |   +1.39  611 |   -1.01 2569 |   +6.97  919 |  Missouri
1379  Mary Carden               =  +0.38      112  |   -0.11 1665 |   +0.49 1128 |   +1.35 1377 |  Cincinnati
1380  Dakota Nap                =  +0.38      209  |   -0.40 1944 |   +0.78  900 |   +0.97 1409 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jaidyn Gunter             =  +0.38      145  |   -0.59 2124 |   +0.97  745 |   +6.18  981 |  Cincinnati
1382  Gabby Mundy               =  +0.38      180  |   +0.46 1184 |   -0.09 1721 |   -0.67 1555 |  Wofford
1383  Avery Waddington          =  +0.38      282  |   +0.79  939 |   -0.41 2025 |   -6.52 2074 |  Montana
1384  Caitlin Frost             =  +0.37      252  |   +0.57 1108 |   -0.20 1822 |   +2.85 1244 |  Stony Brook
1385  Anna Kunzwiler            =  +0.37      226  |   -0.10 1662 |   +0.48 1136 |   -1.56 1638 |  Bucknell
1386  Zy Thompson               =  +0.37      191  |   +0.08 1496 |   +0.29 1312 |   +1.21 1388 |  McNeese
1387  Savannah Scott            =  +0.37      142  |   +0.52 1146 |   -0.15 1771 |   +6.14  985 |  Auburn
1388  Marisa Chapman            =  +0.36      292  |   -1.03 2452 |   +1.40  478 |   +4.17 1138 |  Yale
1389  Ada Anamekwe              =  +0.36      233  |   -0.51 2046 |   +0.88  821 |   +0.54 1453 |  Mercer
1390  Diann Jackson             =  +0.36      216  |   +0.55 1126 |   -0.19 1812 |   -4.66 1931 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Kaylah Thornton           =  +0.36      205  |   -0.26 1809 |   +0.62 1032 |   -9.66 2283 |  Akron
1392  Kate Wernli               =  +0.35      231  |   +0.39 1240 |   -0.04 1664 |   -3.21 1787 |  New Mexico
1393  Ada Toribio               =  +0.35      420  |   +0.17 1402 |   +0.18 1443 |   +6.36  964 |  VCU
1394  Ni'Kiah Chesterfield      =  +0.35      256  |   +1.01  799 |   -0.66 2255 |   +6.11  989 |  Marshall
1395  Shy Hawkins               =  +0.35      123  |   -0.60 2129 |   +0.95  763 |  +13.02  586 |  Syracuse
1396  Anna Gooden               =  +0.35      310  |   +0.95  826 |   -0.61 2211 |   +6.47  957 |  Kansas
1397  Emmy Stout                =  +0.35      283  |   -0.35 1896 |   +0.70  967 |   -4.66 1930 |  Liberty
1398  Charish Thompson          =  +0.35      231  |   -0.83 2306 |   +1.17  602 |   +1.19 1390 |  Charlotte
1399  Maeva GAUFFRENET          =  +0.34      203  |   +0.39 1242 |   -0.05 1674 |   +1.11 1401 |  Idaho St.
1400  Soma Okolo                =  +0.34      133  |   +0.52 1147 |   -0.17 1794 |  +20.60  321 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Chloe Emanga              =  +0.34      106  |   -1.04 2460 |   +1.38  484 |  +10.52  691 |  FIU
1402  Madison Lepley            =  +0.34      149  |   -0.59 2120 |   +0.93  785 |   -1.49 1632 |  Purdue Fort Wayne
1403  Frances Ulysse            =  +0.33      252  |   +1.05  777 |   -0.72 2308 |   -0.61 1548 |  Delaware
1404  Emmah McAmis              =  +0.33      345  |   +0.74  970 |   -0.41 2026 |   +5.22 1058 |  ETSU
1405  Peris Smith               =  +0.33      182  |   -0.02 1577 |   +0.34 1266 |   -8.48 2223 |  Campbell
1406  Brianna Mead              =  +0.33      309  |   +0.93  844 |   -0.60 2201 |   -4.07 1866 |  North Florida
1407  Josie Gilvin              =  +0.33      263  |   +0.08 1490 |   +0.25 1372 |   -1.58 1641 |  Western Ky.
1408  Jorey Buwalda             =  +0.32      180  |   +0.50 1161 |   -0.17 1793 |   +3.79 1165 |  Green Bay
1409  Ava Sawi                  =  +0.32      203  |   -0.54 2068 |   +0.86  833 |   +8.23  828 |  Furman
1410  Ari Mercado               =  +0.32      135  |   -0.52 2049 |   +0.84  851 |   +3.11 1225 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Shay Shippen              =  +0.32      206  |   +0.73  982 |   -0.41 2016 |   -5.62 2012 |  Montana
1412  Ella Ryan                 =  +0.32      144  |   -0.34 1885 |   +0.66 1002 |  +18.51  395 |  Arizona St.
1413  Filippa Tilliander        =  +0.31      167  |   -1.46 2722 |   +1.77  323 |   +4.92 1091 |  Oregon
1414  Zeryhia Aokuso            =  +0.31      256  |   +0.70 1006 |   -0.39 1995 |   +1.24 1385 |  Gonzaga
1415  Rezia Castillo            =  +0.31      316  |   -0.58 2113 |   +0.89  809 |   -2.66 1736 |  East Texas A&M
1416  Georgia Simonsen          =  +0.31      280  |   -0.87 2332 |   +1.18  598 |   -6.69 2085 |  Radford
1417  Shelby Bowman             =  +0.31      212  |   +0.08 1485 |   +0.22 1399 |   -5.60 2011 |  Western Ill.
1418  PATIENCE JOHN             =  +0.30      147  |   -0.25 1795 |   +0.55 1079 |  -14.10 2560 |  UMES
1419  Nuria Mucongo             =  +0.30      179  |   -0.48 2012 |   +0.78  899 |  -10.94 2383 |  ULM
1420  Madison Howard            =  +0.30      226  |   +1.18  714 |   -0.88 2466 |   +5.50 1033 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Tyonna Bailey             =  +0.30      465  |   +0.57 1106 |   -0.27 1891 |   +1.90 1322 |  Saint Louis
1422  Rubi Gray                 =  +0.30      311  |   -0.87 2329 |   +1.17  607 |  +11.36  652 |  Fresno St.
1423  Jahda Denis               =  +0.30      477  |   +1.62  492 |   -1.33 2761 |   +1.59 1357 |  Saint Louis
1424  Sienna Papanastasiou-Thom =  +0.29      300  |   +1.56  522 |   -1.26 2732 |   +3.33 1205 |  Vermont
1425  Rayna Williams            =  +0.29      256  |   -1.46 2727 |   +1.75  329 |  -11.39 2422 |  A&M-Corpus Christi
1426  Channing Williams         =  +0.29      229  |   -0.47 2001 |   +0.76  916 |  -18.12 2739 |  Delaware St.
1427  Myka Perry                =  +0.29      297  |   -0.25 1794 |   +0.53 1095 |   -3.86 1847 |  SFA
1428  Yanniah Boyd              =  +0.29      403  |   +0.81  923 |   -0.52 2132 |   -2.44 1714 |  Binghamton
1429  Nora Ezike                =  +0.29      366  |   +0.20 1381 |   +0.09 1537 |   -6.06 2040 |  Stanford
1430  Alana Rouser              =  +0.29      175  |   +0.10 1473 |   +0.19 1440 |   +0.20 1477 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Jami Hill                 =  +0.28      243  |   +1.13  733 |   -0.85 2443 |  +15.28  495 |  Pittsburgh
1432  Rebecca Osei-Owusu        =  +0.28      316  |   +0.27 1330 |   +0.01 1607 |   -7.13 2117 |  FDU
1433  Mia Moore                 =  +0.28      260  |   -1.05 2472 |   +1.34  505 |   -3.19 1783 |  Queens (NC)
1434  Amiya Moses               =  +0.28      229  |   -0.49 2020 |   +0.77  907 |   -4.18 1880 |  La Salle
1435  Julia Leach               =  +0.28      253  |   -1.11 2517 |   +1.39  481 |   +1.11 1402 |  Air Force
1436  Brooke Suttle             =  +0.28      368  |   +0.65 1052 |   -0.37 1966 |   +5.00 1080 |  Penn
1437  JaKayla Thompson          =  +0.28      247  |   -1.62 2806 |   +1.90  284 |   -5.04 1963 |  Liberty
1438  Elyse MacDonough          =  +0.28      322  |   -0.23 1772 |   +0.50 1116 |   +4.16 1141 |  St. Bonaventure
1439  Madison Huhn              =  +0.27      116  |   +0.64 1060 |   -0.36 1964 |  -12.59 2486 |  UTRGV
1440  Vienna Murray             =  +0.27      111  |   +0.50 1159 |   -0.23 1848 |  +23.58  250 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Miriam Diala              =  +0.27      128  |   +1.09  756 |   -0.82 2408 |   +1.87 1326 |  Toledo
1442  Isabel Joao               =  +0.26      321  |   -0.93 2371 |   +1.19  590 |   +1.35 1378 |  UTEP
1443  Aisha Dabo                =  +0.26      175  |   +0.01 1545 |   +0.24 1374 |   +4.01 1145 |  Drexel
1444  Kayla Jones               =  +0.26      340  |   +0.25 1346 |   +0.01 1613 |   +5.08 1071 |  LMU (CA)
1445  Angel Jones               =  +0.26      313  |   -1.03 2447 |   +1.29  539 |   +1.62 1350 |  Hofstra
1446  Sienna Dauer              =  +0.25      220  |   -0.57 2096 |   +0.82  864 |   +8.84  794 |  UNCW
1447  Isabella Casey            =  +0.25      233  |   +0.97  818 |   -0.73 2314 |   +0.70 1437 |  Bucknell
1448  Jordyn Hollawell          =  +0.25      102  |   -0.57 2101 |   +0.82  868 |   -5.18 1976 |  American
1449  Alexandra Eschmeyer       =  +0.25      397  |   +0.20 1382 |   +0.05 1576 |   -5.74 2020 |  Stanford
1450  Kamille Brown             =  +0.24      270  |   +0.90  865 |   -0.66 2250 |   -1.64 1647 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Eva Wilkerson             =  +0.24      260  |   -0.41 1954 |   +0.66 1001 |   -0.39 1530 |  Towson
1452  Simone Pelish             =  +0.24      267  |   +1.01  802 |   -0.76 2362 |   -0.60 1547 |  Villanova
1453  Ramiah Augurson           =  +0.24      258  |   -1.24 2606 |   +1.48  437 |   +6.58  946 |  Southern Miss.
1454  Jalayah Ingram            =  +0.24      192  |   +1.20  697 |   -0.97 2540 |   +9.62  744 |  Texas Tech
1455  Mary Carter               =  +0.24      429  |   +0.82  916 |   -0.58 2186 |   +5.03 1079 |  Wake Forest
1456  Holland Harris            =  +0.23      148  |   -0.53 2060 |   +0.76  912 |  +12.10  627 |  Clemson
1457  Zoe Stewart               =  +0.23      501  |   +0.80  929 |   -0.57 2175 |   -2.04 1682 |  Howard
1458  Viki Matulevicius         =  +0.23      164  |   -0.01 1566 |   +0.24 1381 |   +0.64 1444 |  Towson
1459  NaTallia Urlacher         =  +0.23      250  |   -0.61 2137 |   +0.84  850 |   -9.59 2282 |  Saint Mary's (CA)
1460  Sienna Wolfe              =  +0.23      179  |   +0.68 1023 |   -0.46 2073 |   -5.14 1973 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Caitie Gingras            =  +0.22      152  |   -0.12 1682 |   +0.35 1263 |   +4.75 1102 |  Eastern Wash.
1462  Chaney Spencer            =  +0.22      221  |   +0.06 1509 |   +0.16 1454 |  +10.87  671 |  Texas A&M
1463  Morgan Sieper             =  +0.22      350  |   +0.23 1366 |   -0.01 1637 |   -3.54 1816 |  Tennessee Tech
1464  Timberlynn Yeast          =  +0.22      103  |   +0.65 1048 |   -0.44 2052 |   +2.31 1293 |  Robert Morris
1465  Isabella Miljkovic        =  +0.22      114  |   +0.38 1255 |   -0.16 1785 |   +0.77 1429 |  Western Mich.
1466  Ruke Ogbevire             =  +0.21      119  |   +0.27 1334 |   -0.05 1679 |   -1.49 1633 |  Sam Houston
1467  Alexis Leyva              =  +0.21      355  |   -1.05 2470 |   +1.27  544 |   -1.67 1652 |  Wichita St.
1468  Charia Smith              =  +0.21      420  |   +1.48  566 |   -1.27 2737 |   -0.95 1585 |  Bradley
1469  Torin Rogers              =  +0.20      299  |   -0.58 2105 |   +0.78  898 |   -5.18 1977 |  App State
1470  Aniyah Ruddock            =  +0.20      285  |   +0.62 1076 |   -0.42 2032 |   +0.44 1460 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Aleah Snead               =  +0.20      299  |   +0.17 1401 |   +0.03 1594 |   -1.92 1669 |  Saint Joseph's
1472  Taylah Murtagh            =  +0.20      286  |   -0.72 2216 |   +0.92  793 |   -3.86 1846 |  Manhattan
1473  Claudia Fiel              =  +0.20      323  |   -0.28 1832 |   +0.48 1137 |   +5.79 1006 |  Iona
1474  Elizabeth Archer          =  +0.20      186  |   +0.86  886 |   -0.67 2263 |   -7.39 2140 |  American
1475  Brecken Snotherly         =  +0.20      453  |   +0.41 1226 |   -0.21 1837 |   +5.58 1026 |  High Point
1476  Mia Hammonds              =  +0.20      296  |   -0.93 2378 |   +1.13  637 |   -3.95 1857 |  UTSA
1477  Morgan Maldonado          =  +0.19      321  |   +0.82  914 |   -0.63 2229 |   +5.12 1067 |  Boise St.
1478  J'Adore Young             =  +0.19      404  |   +0.67 1033 |   -0.48 2100 |   -6.19 2051 |  Providence
1479  Julia Wilson              =  +0.19      120  |   +1.30  648 |   -1.11 2636 |   +4.34 1128 |  Gonzaga
1480  Spela Brecelj             =  +0.19      309  |   +0.25 1345 |   -0.06 1688 |   +6.09  990 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Diamond Watters           =  +0.19      172  |   +0.95  827 |   -0.77 2364 |   +0.84 1421 |  Towson
1482  Isaline Alexander         =  +0.19      160  |   +0.65 1051 |   -0.46 2081 |  +17.25  435 |  Michigan St.
1483  Anisa Akinola             =  +0.18      273  |   -1.82 2918 |   +2.00  248 |   -1.76 1661 |  Queens (NC)
1484  Mar'Cyah Willis           =  +0.18      136  |   +0.17 1398 |   +0.01 1609 |   -4.26 1889 |  Sam Houston
1485  Jada Kennedy              =  +0.18      167  |   +1.51  553 |   -1.32 2760 |   +7.15  894 |  Portland
1486  Imani Daniel              =  +0.18      326  |   +0.24 1351 |   -0.06 1685 |   -1.88 1666 |  Louisiana
1487  Joy Madison-Key           =  +0.17      294  |   -0.62 2142 |   +0.79  886 |  +11.45  646 |  Louisiana Tech
1488  Aliyah Duval              =  +0.17      182  |   +0.08 1497 |   +0.10 1532 |  -10.61 2353 |  Oral Roberts
1489  Jayden McBride            =  +0.16      202  |   +0.61 1081 |   -0.44 2061 |   -3.94 1856 |  App State
1490  Emma Zuniga               =  +0.16      278  |   +1.12  743 |   -0.95 2524 |  -14.41 2577 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Dani Guedet               =  +0.16      345  |   -0.09 1647 |   +0.26 1360 |   -6.83 2096 |  Valparaiso
1492  KLEIGHONNA.GRABLE         =  +0.16      132  |   -1.25 2612 |   +1.41  468 |   -6.99 2109 |  South Carolina St.
1493  Peyton White              =  +0.16      141  |   -0.45 1983 |   +0.61 1041 |   +0.97 1410 |  Towson
1494  Mari Miller               =  +0.16      102  |   -0.41 1947 |   +0.56 1074 |   +4.98 1084 |  UAB
1495  Kennedy Langham           =  +0.16      229  |   -1.11 2513 |   +1.27  543 |   -0.81 1568 |  Southern Miss.
1496  Jayla Constant            =  +0.16      308  |   -0.01 1571 |   +0.17 1451 |   -3.41 1800 |  UNLV
1497  Paula Tirado              =  +0.15      116  |   -0.34 1889 |   +0.49 1122 |   +6.30  967 |  San Francisco
1498  Kameryn Dorsey            =  +0.15      259  |   -0.33 1879 |   +0.48 1133 |   -0.79 1565 |  Binghamton
1499  Aliyah Green              =  +0.14      156  |   -0.43 1974 |   +0.57 1068 |   -8.65 2231 |  North Dakota
1500  Alanna Benoit             =  +0.14      160  |   -0.58 2110 |   +0.72  948 |   -5.87 2029 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Keyarah Rainey            =  +0.14      153  |   +0.63 1067 |   -0.49 2106 |   +4.61 1109 |  Towson
1502  Desireck Nieves           =  +0.14      375  |   -0.43 1967 |   +0.57 1071 |  -12.41 2477 |  Stetson
1503  Ally Timm                 =  +0.13      455  |   +0.71  994 |   -0.58 2182 |   +3.25 1214 |  DePaul
1504  Chloe Oliver              =  +0.13      304  |   +1.56  520 |   -1.43 2807 |   -0.32 1522 |  Cleveland St.
1505  Bailey Timmons            =  +0.13      278  |   -0.36 1904 |   +0.49 1126 |   -1.93 1671 |  Louisiana
1506  Tayla Barros              =  +0.13      213  |   -0.93 2377 |   +1.06  681 |   -6.39 2068 |  Troy
1507  Olivia O'Meally           =  +0.13      138  |   -0.82 2301 |   +0.95  762 |   +2.33 1291 |  NJIT
1508  Syriah Daniels            =  +0.13      105  |   -0.27 1815 |   +0.40 1210 |   +9.09  777 |  Auburn
1509  Vera Söderblom            =  +0.13      209  |   -0.13 1691 |   +0.26 1354 |   +1.61 1352 |  USC Upstate
1510  Maria Messling            =  +0.12      214  |   +0.03 1531 |   +0.09 1536 |   -4.80 1945 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Ava Miles                 =  +0.12      145  |   +0.52 1142 |   -0.40 2010 |  +23.26  259 |  Nebraska
1512  Ariella Henigan           =  +0.12      409  |   -0.57 2103 |   +0.70  969 |   -3.19 1784 |  Howard
1513  Kimora Jenkins            =  +0.12      117  |   +0.08 1494 |   +0.04 1583 |   -4.54 1917 |  Mercer
1514  Taia McMechan             =  +0.11      216  |   +0.05 1514 |   +0.06 1565 |   -1.02 1590 |  Sacred Heart
1515  Atlee Vanesko             =  +0.11      138  |   +0.69 1017 |   -0.57 2177 |  +20.28  334 |  Ohio St.
1516  Olivia Brown              =  +0.11      312  |   +0.53 1140 |   -0.42 2033 |  -15.00 2611 |  Wright St.
1517  Whitney Stafford          =  +0.11      376  |   +0.23 1362 |   -0.12 1741 |  -14.58 2590 |  Kent St.
1518  Hannah Robbins            =  +0.11      264  |   -0.09 1643 |   +0.20 1422 |   -0.52 1540 |  Weber St.
1519  Aspen Caldwell            =  +0.10      381  |   -0.15 1712 |   +0.26 1356 |   +0.14 1486 |  Idaho St.
1520  Cherie Spencer            =  +0.10      301  |   -0.39 1939 |   +0.50 1120 |   +2.26 1299 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Aniyah Riddell            =  +0.10      134  |   +0.51 1152 |   -0.41 2017 |   +8.07  840 |  Idaho
1522  Lexi Sepulveda            =  +0.10      251  |   +0.63 1070 |   -0.53 2138 |   -5.26 1985 |  Southern Ind.
1523  Khadee Hession            =  +0.10      296  |   -0.09 1648 |   +0.19 1428 |  +13.09  581 |  Tulane
1524  Taylor Spencer            =  +0.10      138  |   +0.60 1090 |   -0.50 2113 |   -1.03 1591 |  Sam Houston
1525  Kate Holmquist            =  +0.10      125  |   -0.76 2252 |   +0.86  831 |   -5.29 1987 |  Montana
1526  Jaety Mandaquit           =  +0.10      153  |   -0.21 1763 |   +0.31 1295 |   +3.69 1174 |  Sacramento St.
1527  Kya Smith                 =  +0.10      296  |   -0.18 1731 |   +0.27 1340 |   +1.64 1348 |  Army West Point
1528  Xiao Zhang                =  +0.10      183  |   +0.01 1549 |   +0.09 1539 |   +9.60  745 |  Iowa St.
1529  Quinn Vice                =  +0.09      306  |   +0.22 1368 |   -0.13 1750 |   -3.85 1845 |  Drake
1530  Nohealani Stores          =  +0.09      118  |   -0.88 2337 |   +0.97  748 |   +5.43 1039 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Ciniya Moore              =  +0.09      287  |   +0.93  841 |   -0.84 2424 |   +4.35 1127 |  Yale
1532  Kobi Barnes               =  +0.09      264  |   +1.09  753 |   -1.00 2563 |   +0.74 1431 |  West Ga.
1533  Alexandra Eldredge        =  +0.09      148  |   -1.48 2738 |   +1.57  394 |   +0.37 1461 |  Dartmouth
1534  Kyndal Graham             =  +0.09      210  |   -0.14 1699 |   +0.23 1390 |   +2.18 1302 |  North Texas
1535  TeSani Green              =  +0.09      125  |   +0.16 1409 |   -0.07 1696 |   -1.39 1625 |  Lamar University
1536  Paula Lopez               =  +0.09      469  |   -0.08 1642 |   +0.18 1448 |   -3.27 1792 |  Detroit Mercy
1537  Taelar Felton             =  +0.09      156  |   -0.10 1658 |   +0.19 1433 |  -26.16 3025 |  Southern U.
1538  Mya Nicholson             =  +0.09      251  |   -0.74 2231 |   +0.83  863 |   -8.35 2219 |  UNI
1539  Maria Konstantinidou      =  +0.09      122  |   -0.14 1700 |   +0.22 1396 |   +2.42 1282 |  San Diego St.
1540  Khloe Miller              =  +0.09      195  |   -0.20 1755 |   +0.29 1314 |   -1.31 1620 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Ema Rychtecka             =  +0.08      203  |   +0.83  909 |   -0.75 2335 |   -1.59 1643 |  Delaware
1542  Oralye Kiefer             =  +0.08      292  |   -0.24 1788 |   +0.32 1284 |   -3.15 1778 |  Sacred Heart
1543  Kamari Sims               =  +0.08      280  |   +0.94  837 |   -0.85 2446 |   +3.27 1210 |  George Washington
1544  Faith McCallop            =  +0.08      208  |   -0.09 1649 |   +0.18 1447 |   -1.25 1615 |  Central Ark.
1545  Ava Persichetti           =  +0.08      411  |   +1.25  667 |   -1.17 2673 |   +9.84  733 |  Richmond
1546  Elli Porter               =  +0.08      104  |   -0.20 1748 |   +0.28 1329 |   -7.49 2148 |  Wofford
1547  Taja Bennett              =  +0.08      145  |   +0.20 1379 |   -0.12 1745 |   +0.15 1484 |  SFA
1548  Izzy Pugh                 =  +0.08      251  |   +0.67 1037 |   -0.59 2189 |   -4.50 1915 |  Milwaukee
1549  Anna Habra                =  +0.08      290  |   -0.85 2319 |   +0.93  780 |   -9.29 2263 |  Eastern Mich.
1550  Olivia Downs              =  +0.07      282  |   -0.20 1757 |   +0.28 1325 |   +3.19 1219 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Avery Watkins             =  +0.07      163  |   -0.03 1591 |   +0.11 1516 |   +9.30  767 |  Pittsburgh
1552  Katelyn Field             =  +0.07      127  |   +0.36 1265 |   -0.29 1904 |   +4.76 1099 |  Oregon St.
1553  Delaney White             =  +0.07      222  |   -0.75 2243 |   +0.83  862 |   +2.72 1253 |  UC Irvine
1554  Jala Wilson               =  +0.07      270  |   -0.68 2194 |   +0.75  922 |   -1.11 1599 |  Mercer
1555  Apostolia Zormpala        =  +0.06      120  |   +0.89  868 |   -0.83 2415 |   -3.50 1813 |  UTEP
1556  Jaeda Wilson              =  +0.06      245  |   -0.21 1758 |   +0.26 1351 |   +2.41 1283 |  George Washington
1557  Arly Zapata               =  +0.06      177  |   -0.23 1773 |   +0.28 1322 |  -16.05 2655 |  Coppin St.
1558  Mahogany Chandler-Roberts =  +0.06      496  |   +1.57  516 |   -1.52 2851 |   +6.60  945 |  UCF
1559  Tiana Thompson            =  +0.05      316  |   -0.20 1754 |   +0.26 1358 |   -4.19 1881 |  La Salle
1560  Liz Freihofer             =  +0.05      440  |   -0.38 1930 |   +0.43 1178 |   +2.77 1251 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Geren Hawthorne           =  +0.05      107  |   -0.35 1892 |   +0.40 1209 |   -9.49 2276 |  Jacksonville
1562  Morgan Trigueiro          =  +0.04      194  |   -0.33 1877 |   +0.38 1234 |   -0.85 1576 |  Southern Utah
1563  Mari Milton               =  +0.04      423  |   -0.08 1632 |   +0.12 1500 |   -1.32 1621 |  Wichita St.
1564  Isla Juffermans           =  +0.04      282  |   +0.23 1360 |   -0.19 1814 |   -7.59 2158 |  Col. of Charleston
1565  Jim'Miyah Branton         =  +0.04      305  |   -0.47 2004 |   +0.51 1108 |   +1.26 1382 |  Austin Peay
1566  Olivia Medford            =  +0.04      266  |   -0.48 2016 |   +0.52 1102 |   -3.66 1824 |  Tarleton St.
1567  Isobel Bunyan             =  +0.04      133  |   -0.99 2417 |   +1.03  702 |   -1.04 1593 |  Montana St.
1568  Sofia Vitucci             =  +0.03      367  |   +1.76  438 |   -1.73 2932 |   -4.30 1892 |  Canisius
1569  Madilyn Dogs              =  +0.03      296  |   -1.04 2456 |   +1.07  677 |   +1.87 1328 |  NJIT
1570  Colleen Besachio          =  +0.03      224  |   +0.21 1376 |   -0.18 1809 |   +3.38 1199 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Katie Diao                =  +0.03      148  |   +0.39 1238 |   -0.37 1968 |   +3.66 1179 |  Yale
1572  Jorah Eppley              =  +0.03      356  |   +0.68 1027 |   -0.65 2243 |  -11.93 2453 |  Stetson
1573  Julia Corsentino          =  +0.03      258  |   -0.26 1806 |   +0.29 1318 |   -3.05 1770 |  Marist
1574  Brynn Lusby               =  +0.02      153  |   -0.14 1698 |   +0.16 1459 |   -2.66 1737 |  North Ala.
1575  Jailah Pelly              =  +0.02      339  |   +0.41 1222 |   -0.40 2005 |  -10.81 2367 |  Ark.-Pine Bluff
1576  Deborah Ogayemi           =  +0.02      276  |   -1.19 2571 |   +1.20  584 |   -1.66 1651 |  Sam Houston
1577  Sophia LeGoullon          =  +0.01      123  |   -0.61 2139 |   +0.63 1027 |   +2.07 1312 |  William & Mary
1578  Cloe Vecina               =  +0.01      352  |   +0.70 1000 |   -0.69 2283 |   +3.98 1147 |  Yale
1579  Komari Booker             =  +0.01      106  |   +0.67 1038 |   -0.66 2249 |   -3.50 1814 |  NIU
1580  Danni Scully              =  +0.01      165  |   +0.89  867 |   -0.89 2475 |   -0.31 1521 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Zhen Craft                =  +0.01      159  |   +0.11 1459 |   -0.10 1728 |  +21.98  284 |  Tennessee
1582  Yirsy Quéliz              =  +0.00      303  |   -0.35 1899 |   +0.35 1254 |   +0.49 1458 |  Northeastern
1583  Mya Wardle                =  +0.00      484  |   -1.27 2624 |   +1.28  541 |   -2.62 1731 |  Bradley
1584  Morgan Matthews           =  +0.00      274  |   -0.15 1709 |   +0.15 1466 |   +0.73 1434 |  Northeastern
1585  Briana Rivera             =  +0.00      361  |   -0.11 1673 |   +0.12 1502 |   -6.85 2097 |  Samford
1586  Lucia Sotelo Miguez       =  +0.00      131  |   -0.79 2277 |   +0.79  889 |   +1.12 1399 |  VCU
1587  Macie Taylor              =  -0.00      402  |   +0.61 1084 |   -0.61 2210 |   -0.52 1539 |  Cleveland St.
1588  Martina Boba              =  -0.00      284  |   -0.39 1940 |   +0.39 1213 |   +5.72 1012 |  Bryant
1589  Ma'Riya Vincent           =  -0.00      338  |   -0.20 1751 |   +0.20 1420 |   -0.61 1549 |  Wichita St.
1590  Aryelle Stevens           =  -0.00      215  |   +0.62 1074 |   -0.62 2225 |  -11.48 2428 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Maya Layton               =  -0.01      249  |   -1.39 2685 |   +1.38  485 |  -18.62 2757 |  Northern Ky.
1592  Myah Hazelton             =  -0.01      166  |   -1.07 2482 |   +1.06  683 |  +11.98  631 |  Rice
1593  Dayana Mendes             =  -0.02      205  |   +0.64 1061 |   -0.65 2246 |  +17.95  409 |  Miami (FL)
1594  Justice Zimmerman         =  -0.02      138  |   -0.54 2076 |   +0.53 1101 |   +7.95  850 |  Western Caro.
1595  Laura Silva               =  -0.02      308  |   -1.07 2486 |   +1.06  687 |   -4.94 1953 |  Winthrop
1596  Taliah Cornish            =  -0.02      107  |   +0.10 1462 |   -0.12 1746 |   +0.99 1408 |  Charlotte
1597  Tamar Bargal              =  -0.02      136  |   -0.12 1683 |   +0.10 1523 |   -3.65 1822 |  San Jose St.
1598  D'Asia Thomas-Harris      =  -0.02      276  |   -0.48 2007 |   +0.46 1154 |   +8.71  802 |  Arkansas
1599  Karsyn Norman             =  -0.02      414  |   +0.57 1112 |   -0.59 2190 |   -7.10 2116 |  Ball St.
1600  Rosalie Esser             =  -0.02      158  |   -0.05 1610 |   +0.02 1600 |   +3.93 1150 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Quinn Boettinger          =  -0.02      215  |   -0.12 1680 |   +0.10 1529 |   -7.84 2186 |  Navy
1602  Tahira Muhammad           =  -0.02      198  |   +0.51 1154 |   -0.53 2145 |   -2.91 1757 |  Dartmouth
1603  Adora Nwude               =  -0.02      231  |   -0.29 1852 |   +0.27 1345 |   +4.39 1124 |  Wake Forest
1604  Jada Williams             =  -0.02      193  |   +0.33 1288 |   -0.35 1952 |   -7.89 2188 |  Milwaukee
1605  Kylie Diaz                =  -0.03      234  |   -0.35 1891 |   +0.32 1287 |   -1.11 1598 |  UMass Lowell
1606  Ariadna Termis            =  -0.03      304  |   +0.28 1324 |   -0.30 1912 |   -0.55 1545 |  Georgia Tech
1607  Kaelyn Carroll            =  -0.03      104  |   -0.72 2220 |   +0.70  971 |  +21.57  291 |  Washington
1608  Maren Schmotzer           =  -0.03      195  |   -1.13 2537 |   +1.10  656 |   -8.03 2197 |  UNI
1609  Myriam Traore             =  -0.03      238  |   -0.51 2038 |   +0.48 1131 |   -0.23 1515 |  Robert Morris
1610  Reagan Bender             =  -0.03      127  |   +0.00 1553 |   -0.03 1663 |  +17.56  422 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Zynaye Henry              =  -0.03      105  |   -0.45 1987 |   +0.42 1190 |   -5.27 1986 |  La Salle
1612  Mia Galbraith             =  -0.03      263  |   +0.57 1114 |   -0.60 2204 |   -4.41 1902 |  Northern Colo.
1613  Avery Gordon              =  -0.04      239  |   +0.31 1302 |   -0.34 1946 |   +5.88 1001 |  Purdue
1614  Justice Tramble           =  -0.04      234  |   +0.86  888 |   -0.90 2494 |   +1.25 1384 |  Northeastern
1615  Nevaeh Parrish            =  -0.04      160  |   -0.22 1767 |   +0.18 1442 |   +5.25 1056 |  Eastern Wash.
1616  Markayla Holland          =  -0.04      437  |   -0.55 2087 |   +0.51 1111 |   -1.97 1676 |  Ga. Southern
1617  Celaine Ricco             =  -0.05      138  |   -0.37 1923 |   +0.33 1279 |  +11.42  648 |  Syracuse
1618  Zaviyana Madison          =  -0.05      222  |   -0.09 1645 |   +0.05 1578 |   -2.68 1740 |  UIW
1619  Maggie Cavanaugh          =  -0.05      435  |   -0.56 2090 |   +0.50 1115 |   +3.69 1176 |  New Hampshire
1620  Sadie Sin                 =  -0.06      304  |   +1.17  715 |   -1.23 2712 |   +2.12 1308 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Sara Schmerbach           =  -0.06      188  |   +0.49 1165 |   -0.55 2160 |   -3.00 1764 |  Santa Clara
1622  Nayli Padilla             =  -0.06      292  |   +0.11 1460 |   -0.16 1784 |   +2.31 1294 |  San Diego St.
1623  Emani Bennett             =  -0.06      446  |   +1.08  759 |   -1.14 2653 |   -7.33 2134 |  Kansas City
1624  Cheyanne Kemp             =  -0.06      222  |   +0.14 1433 |   -0.20 1826 |   +0.24 1475 |  Central Ark.
1625  Kayla Mount               =  -0.06      249  |   +0.52 1148 |   -0.58 2183 |   +5.45 1038 |  Western Caro.
1626  Savannah White            =  -0.07      344  |   -0.34 1884 |   +0.27 1338 |  -12.25 2468 |  Penn St.
1627  Mia Bergstrom             =  -0.07      402  |   +0.36 1268 |   -0.42 2034 |   +0.80 1426 |  Saint Louis
1628  Lanaijha Johnson          =  -0.07      205  |   -0.51 2036 |   +0.44 1165 |   -2.99 1763 |  Sam Houston
1629  Teagan Mallegni           =  -0.07      330  |   +0.07 1498 |   -0.14 1766 |  +12.32  615 |  Wisconsin
1630  Brianna Hill              =  -0.08      186  |   -0.76 2247 |   +0.68  980 |  -19.77 2823 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Cora Olsen                =  -0.08      227  |   -1.37 2674 |   +1.30  529 |   -8.10 2203 |  Omaha
1632  Amani Jenkins             =  -0.08      112  |   -0.62 2146 |   +0.55 1089 |  +19.00  374 |  Virginia Tech
1633  Kadidia Toure             =  -0.08      146  |   +0.62 1075 |   -0.70 2291 |  +13.12  580 |  Wisconsin
1634  Naya Ojukwu               =  -0.08      159  |   -0.08 1635 |   -0.01 1627 |   +9.97  720 |  California
1635  Emma Deste                =  -0.08      135  |   -1.07 2479 |   +0.98  732 |  -11.15 2406 |  North Ala.
1636  Klarissa Goode            =  -0.08      146  |   +0.94  831 |   -1.03 2587 |   -3.91 1851 |  Binghamton
1637  Megan Hollingsworth       =  -0.09      356  |   -0.30 1856 |   +0.21 1406 |   +0.88 1420 |  Boston College
1638  Arianna Jackson           =  -0.09      330  |   -0.53 2062 |   +0.44 1163 |   +7.38  879 |  Iowa St.
1639  Anna Wypych               =  -0.09      131  |   +0.15 1419 |   -0.24 1867 |  +17.67  416 |  Michigan St.
1640  Jamila Ray                =  -0.09      170  |   -0.02 1580 |   -0.07 1700 |   -3.82 1842 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Nicole Steiner            =  -0.09      189  |   -0.08 1639 |   -0.01 1632 |   +4.59 1111 |  UC Santa Barbara
1642  Karina Gordon             =  -0.09      294  |   -0.17 1723 |   +0.07 1552 |   -2.60 1729 |  FGCU
1643  Averi Aaron               =  -0.09      341  |   -0.53 2061 |   +0.44 1175 |   +5.63 1020 |  Purdue
1644  Evelyn Martyn             =  -0.09      124  |   +0.36 1267 |   -0.45 2068 |   +0.32 1466 |  Pepperdine
1645  Salma Khedr               =  -0.10      317  |   -0.97 2393 |   +0.87  824 |   +6.42  960 |  UIC
1646  Wilma Tuomi               =  -0.10      349  |   -0.49 2021 |   +0.40 1208 |   +3.66 1177 |  Iona
1647  Jenna Villa               =  -0.10      409  |   +0.14 1428 |   -0.24 1868 |   +0.18 1480 |  Oregon St.
1648  Malia Tharpe              =  -0.10      203  |   +0.40 1229 |   -0.50 2116 |   +4.80 1098 |  FIU
1649  Kanija Daniel             =  -0.10      296  |   +0.15 1420 |   -0.26 1877 |  +12.86  591 |  Tulane
1650  Camri Hobbs               =  -0.10      220  |   +0.69 1014 |   -0.79 2390 |   +6.29  969 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  D'Myjah Bolds             =  -0.11      422  |   +1.82  418 |   -1.92 2995 |   +1.14 1398 |  Saint Louis
1652  Eva Bradshaw              =  -0.11      137  |   +0.29 1317 |   -0.39 2004 |   -6.23 2056 |  Stetson
1653  Ashlynn Brooke            =  -0.11      277  |   +0.33 1289 |   -0.43 2051 |   -5.73 2019 |  NIU
1654  Jordan Jones              =  -0.11      146  |   -0.71 2214 |   +0.60 1042 |   +5.93  998 |  Florida
1655  Lina Falk                 =  -0.11      357  |   -0.31 1867 |   +0.20 1417 |   +2.84 1245 |  Pepperdine
1656  Jasmine Nivar             =  -0.11      200  |   -0.10 1661 |   -0.01 1641 |   +5.38 1042 |  Florida St.
1657  Macie Brown               =  -0.12      106  |   -0.34 1886 |   +0.22 1397 |   -5.10 1969 |  Utah St.
1658  Amy Kurkowski             =  -0.12      300  |   -0.36 1913 |   +0.24 1373 |   -3.11 1774 |  North Ala.
1659  Olivia Stephens           =  -0.12      142  |   -0.16 1718 |   +0.04 1591 |   -0.86 1577 |  Utah Valley
1660  Ava Gugliuzza             =  -0.13      374  |   +0.49 1163 |   -0.62 2222 |   -3.48 1811 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Julianna Almeida          =  -0.13      342  |   +1.67  473 |   -1.80 2957 |   -8.18 2208 |  Navy
1662  Sydney Bass               =  -0.13      254  |   -0.77 2261 |   +0.64 1012 |   -4.90 1950 |  Loyola Maryland
1663  Tierney Kelsey            =  -0.13      315  |   +0.86  887 |   -0.99 2554 |   +2.88 1240 |  Memphis
1664  Stanislava Kabernick      =  -0.13      106  |   -0.07 1627 |   -0.06 1689 |   -0.17 1510 |  Middle Tenn.
1665  Sanai Tyler               =  -0.13      139  |   -0.84 2312 |   +0.71  961 |   +5.19 1063 |  Monmouth
1666  Ariana Meriedy            =  -0.13      207  |   +0.11 1453 |   -0.25 1871 |   -1.58 1642 |  Temple
1667  Cate Carlson              =  -0.13      300  |   -0.51 2044 |   +0.38 1228 |   -7.65 2168 |  Radford
1668  Jada Hunter               =  -0.13      312  |   -1.19 2580 |   +1.06  684 |   +9.03  784 |  Fresno St.
1669  Carsyn Swaney             =  -0.14      170  |   -0.33 1878 |   +0.20 1421 |   -3.44 1806 |  Middle Tenn.
1670  Caydence Hadley           =  -0.14      355  |   +0.48 1173 |   -0.62 2218 |   +2.36 1288 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Peyton Jones              =  -0.14      266  |   -0.41 1952 |   +0.27 1337 |   +7.74  864 |  Utah
1672  Maya Linton               =  -0.14      134  |   -0.28 1828 |   +0.13 1484 |   -4.29 1890 |  UTSA
1673  Maya Thompson             =  -0.15      163  |   +1.82  417 |   -1.96 3006 |   -5.36 1992 |  New Mexico
1674  Sarah Deng                =  -0.15      233  |   -0.87 2330 |   +0.72  952 |   +1.48 1368 |  LMU (CA)
1675  Rachel Kaus               =  -0.15      317  |   +0.37 1259 |   -0.53 2140 |   -5.55 2005 |  Cornell
1676  Tristen Taylor            =  -0.15      354  |   -0.03 1589 |   -0.12 1744 |   +0.25 1474 |  Temple
1677  Elyse Mitchell            =  -0.16      206  |   -0.48 2008 |   +0.32 1286 |  -10.41 2342 |  CSU Bakersfield
1678  Maya Woodson              =  -0.16      212  |   -0.87 2325 |   +0.71  962 |   -3.43 1803 |  Hampton
1679  Olivia Klanac             =  -0.16      354  |   +1.86  401 |   -2.02 3021 |   -3.39 1798 |  Coastal Carolina
1680  Sophie Sene               =  -0.16      186  |   -0.36 1914 |   +0.20 1416 |   +8.33  821 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Kiyoko Proctor            =  -0.16      378  |   -0.71 2213 |   +0.55 1084 |   -3.63 1819 |  SIUE
1682  Johanna Flores            =  -0.16      182  |   -0.28 1829 |   +0.11 1507 |   -3.43 1802 |  Iona
1683  Ericka Huggins            =  -0.16      158  |   +0.68 1030 |   -0.84 2427 |   -1.27 1617 |  Northern Colo.
1684  CJ Wilson                 =  -0.16      315  |   -0.51 2033 |   +0.34 1268 |  -10.21 2325 |  South Alabama
1685  Sara Lewis                =  -0.17      360  |   +0.34 1278 |   -0.50 2112 |   +2.71 1255 |  George Washington
1686  Tanyuel Welch             =  -0.17      291  |   +1.23  677 |   -1.40 2795 |   +5.34 1048 |  Missouri
1687  Abby Krzewinski           =  -0.17      186  |   -1.19 2569 |   +1.02  711 |   -2.13 1690 |  North Dakota St.
1688  Norah Gessert             =  -0.17      239  |   +0.17 1403 |   -0.34 1942 |   -1.39 1627 |  Creighton
1689  Alexis Eberz              =  -0.18      226  |   +0.89  871 |   -1.06 2607 |   -1.79 1663 |  Villanova
1690  Claire Sheppard           =  -0.18      208  |   -0.20 1753 |   +0.02 1601 |   -4.38 1899 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Allyson Ferguson          =  -0.18      182  |   -0.95 2387 |   +0.77  906 |   -2.23 1694 |  Arkansas St.
1692  Maja Rohkohl              =  -0.18      173  |   -0.19 1741 |   +0.00 1618 |   +4.16 1139 |  Duquesne
1693  Jana Vesic                =  -0.18      104  |   -0.26 1803 |   +0.07 1553 |   +6.24  975 |  New Mexico St.
1694  Jasmynne Gibson           =  -0.18      227  |   +0.17 1394 |   -0.36 1958 |   +9.01  785 |  UCF
1695  Emilia Coleman            =  -0.18      266  |   -0.86 2324 |   +0.68  986 |   -5.82 2027 |  La Salle
1696  Kennedy Younkin           =  -0.18      231  |   -1.44 2717 |   +1.25  557 |  -18.05 2737 |  Northern Ky.
1697  Sofia Wilson              =  -0.19      329  |   -0.06 1618 |   -0.13 1754 |   -6.94 2106 |  Mercyhurst
1698  Mariah Sain               =  -0.19      316  |   -0.85 2315 |   +0.66  998 |   -0.54 1544 |  Charlotte
1699  Tatum Boettjer            =  -0.19      108  |   +0.05 1519 |   -0.24 1863 |   -1.91 1668 |  Western Ky.
1700  Cortney Howell            =  -0.19      182  |   -0.51 2043 |   +0.32 1288 |   -4.14 1874 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Ave Odegard               =  -0.20      152  |   +0.16 1416 |   -0.35 1954 |  -11.21 2408 |  Saint Mary's (CA)
1702  Brooke Winchester         =  -0.20      261  |   -0.35 1900 |   +0.15 1460 |   -5.42 1999 |  North Florida
1703  Hayven Smith              =  -0.20      254  |   +0.70 1007 |   -0.90 2487 |   -2.82 1751 |  Western Ky.
1704  Bella Pucci               =  -0.20      457  |   -0.55 2080 |   +0.35 1262 |   -2.71 1743 |  Binghamton
1705  Kassidy Thompson          =  -0.20      265  |   -0.60 2128 |   +0.40 1207 |   +4.16 1140 |  New Hampshire
1706  Jada Cook                 =  -0.20      203  |   +0.12 1445 |   -0.33 1928 |   -0.35 1524 |  Stony Brook
1707  Caylee Simpson            =  -0.20      189  |   -0.87 2326 |   +0.66  995 |  -11.61 2436 |  Alabama St.
1708  Chloe Mann                =  -0.20      306  |   -0.36 1905 |   +0.15 1467 |   +1.27 1381 |  Grand Canyon
1709  Ava Marr                  =  -0.21      319  |   -0.06 1620 |   -0.15 1770 |  +10.46  694 |  Fresno St.
1710  Catherine Gilwee          =  -0.21      368  |   +1.66  475 |   -1.87 2983 |   +2.82 1247 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jordin Richardson         =  -0.21      166  |   -0.62 2145 |   +0.41 1196 |   -9.37 2268 |  Radford
1712  Arynn Finley              =  -0.21      229  |   -1.37 2673 |   +1.16  611 |   +0.75 1430 |  Arizona
1713  Jadeah Marshall           =  -0.21      126  |   -0.24 1780 |   +0.02 1599 |   -6.34 2065 |  Buffalo
1714  Jada Graves               =  -0.21      203  |   -1.12 2525 |   +0.91  800 |   -4.35 1897 |  Lamar University
1715  Jazzy Wilkerson           =  -0.22      246  |   -0.94 2381 |   +0.73  942 |   -1.51 1635 |  Idaho St.
1716  Salese Blow               =  -0.22      123  |   +0.32 1293 |   -0.53 2147 |   +6.90  926 |  Texas A&M
1717  Maya Kovacic              =  -0.22      109  |   -0.27 1818 |   +0.05 1574 |   -3.40 1799 |  St. Thomas (MN)
1718  Ava Raymond               =  -0.22      293  |   -0.11 1670 |   -0.11 1735 |   -0.83 1573 |  UT Arlington
1719  Stephany Goncalves        =  -0.22      258  |   -0.44 1979 |   +0.22 1400 |   -3.78 1839 |  Tarleton St.
1720  Toni Smith                =  -0.22      113  |   +0.36 1266 |   -0.58 2184 |   -7.54 2151 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Leah Crosby               =  -0.23      386  |   -0.50 2031 |   +0.28 1328 |   -8.18 2209 |  FDU
1722  Doyinsola Modesayor Lijir =  -0.23      263  |   +1.48  565 |   -1.71 2924 |   +1.59 1356 |  DePaul
1723  Destiny Robinson          =  -0.23      177  |   -0.10 1652 |   -0.14 1763 |   -0.18 1512 |  Toledo
1724  Rory Conboy               =  -0.24      140  |   -0.08 1641 |   -0.15 1773 |   -5.47 2001 |  SIUE
1725  Melissa Odom              =  -0.24      172  |   -0.05 1612 |   -0.19 1819 |   +6.49  956 |  Florida St.
1726  Caitlyn Jones             =  -0.24      511  |   +0.94  834 |   -1.18 2682 |   +6.40  962 |  UCF
1727  Celeste Harper            =  -0.24      253  |   -0.31 1861 |   +0.06 1561 |   -3.16 1780 |  Manhattan
1728  Kiara Croskey             =  -0.24      297  |   -1.03 2444 |   +0.79  895 |   +1.48 1367 |  Austin Peay
1729  Veronaye Charlton         =  -0.24      275  |   -0.33 1880 |   +0.09 1534 |   -1.18 1607 |  Austin Peay
1730  Audreonia Benson          =  -0.24      222  |   -1.28 2628 |   +1.04  695 |   -2.31 1706 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  ZaRihanna Rudolph         =  -0.24      225  |   +0.71  992 |   -0.96 2527 |   -6.78 2092 |  Jacksonville
1732  Sierra Carson             =  -0.25      170  |   -1.03 2443 |   +0.78  903 |   -1.37 1624 |  Dartmouth
1733  Evelyn Shane              =  -0.25      319  |   +1.34  637 |   -1.59 2880 |   -0.38 1528 |  Saint Louis
1734  Marya Hudgins             =  -0.26      126  |   -0.57 2098 |   +0.31 1291 |  +12.57  603 |  West Virginia
1735  Alex Newson               =  -0.26      297  |   +0.30 1306 |   -0.56 2167 |  +10.71  685 |  Rhode Island
1736  Chloe Escanillas          =  -0.26      251  |   +0.11 1456 |   -0.37 1973 |   -2.95 1759 |  Marist
1737  Claudia Lazaro            =  -0.26      266  |   -0.36 1912 |   +0.10 1526 |   -8.82 2240 |  New Haven
1738  Jessie Joaquim            =  -0.26      306  |   -0.67 2181 |   +0.41 1195 |   -6.70 2086 |  Akron
1739  Georgi Buzzetti           =  -0.27      136  |   +0.24 1355 |   -0.50 2114 |   -6.73 2088 |  North Florida
1740  Lydia Cajuste             =  -0.27      210  |   +0.16 1417 |   -0.42 2037 |   -3.45 1807 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Alexis Hess               =  -0.27      163  |   -0.82 2298 |   +0.55 1087 |   +3.54 1190 |  Sacramento St.
1742  Zaniah Zellous            =  -0.27      165  |   -0.46 1992 |   +0.19 1439 |   +0.89 1419 |  East Carolina
1743  Rita Gomes                =  -0.27      116  |   +0.68 1028 |   -0.95 2519 |   -7.55 2153 |  Milwaukee
1744  Cyriah Griffin            =  -0.27      246  |   -0.90 2354 |   +0.63 1025 |   +4.04 1144 |  VCU
1745  Haven Joseph              =  -0.27      186  |   -0.76 2249 |   +0.49 1125 |  -13.70 2537 |  Oral Roberts
1746  Katie Fox                 =  -0.28      176  |   -0.56 2094 |   +0.29 1317 |   -4.40 1901 |  SFA
1747  Janie Bachmann            =  -0.28      339  |   -0.29 1850 |   +0.02 1606 |   -5.71 2015 |  Holy Cross
1748  Lili Harrison             =  -0.28      139  |   -0.93 2370 |   +0.65 1006 |   -2.86 1754 |  Wichita St.
1749  Laila Abdurraqib          =  -0.28      249  |   +0.35 1269 |   -0.63 2227 |   -5.85 2028 |  New Mexico
1750  Taylor Rietveld           =  -0.28      137  |   +0.23 1359 |   -0.51 2120 |   -4.29 1891 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Emma Najjuma              =  -0.28      176  |   +0.15 1425 |   -0.43 2041 |   -2.54 1723 |  Santa Clara
1752  Casey Vyverman            =  -0.28      199  |   -1.03 2453 |   +0.75  918 |   -0.61 1550 |  Western Mich.
1753  Rita Nazario              =  -0.29      228  |   -0.22 1766 |   -0.06 1691 |   -5.44 2000 |  CSUN
1754  Kayanna Cox               =  -0.29      273  |   +0.46 1189 |   -0.75 2336 |   -2.40 1709 |  UIW
1755  Kiaya Davis               =  -0.29      197  |   +0.28 1323 |   -0.56 2170 |  -11.55 2432 |  Campbell
1756  Danielle Cameron          =  -0.29      328  |   +0.06 1506 |   -0.35 1956 |   -3.14 1776 |  Youngstown St.
1757  Cha Gardner               =  -0.29      203  |   -0.70 2206 |   +0.41 1194 |   -4.79 1944 |  SFA
1758  Jestiny Dixon             =  -0.29      230  |   -2.02 3001 |   +1.73  343 |  -29.28 3089 |  Southern U.
1759  Audrey Annee              =  -0.30      108  |   -0.48 2011 |   +0.18 1441 |   +0.69 1438 |  Army West Point
1760  Ella Mahaffey             =  -0.30      250  |   +0.03 1530 |   -0.33 1935 |   -7.57 2155 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Nyla McFadden             =  -0.30      214  |   -0.21 1759 |   -0.09 1720 |   +7.03  908 |  UCF
1762  Braxcynn Baker            =  -0.30      423  |   -0.64 2150 |   +0.34 1271 |   +2.46 1276 |  Southern Ill.
1763  Stephie Salumu            =  -0.30      278  |   -1.01 2432 |   +0.71  955 |  -13.17 2515 |  Northwestern St.
1764  Alexandra Cummins         =  -0.30      302  |   +0.29 1312 |   -0.59 2194 |   +0.17 1481 |  UC San Diego
1765  Emilia Dannebauer         =  -0.30      118  |   -0.10 1651 |   -0.21 1832 |   +1.32 1379 |  UAB
1766  Va'Nyah Otey              =  -0.30      224  |   -0.44 1980 |   +0.14 1478 |  -13.35 2524 |  Central Conn. St.
1767  Alondra Lizama            =  -0.31      147  |   +0.58 1103 |   -0.89 2479 |  -12.50 2482 |  Northern Ariz.
1768  Gracie Gallegos           =  -0.31      307  |   -0.73 2227 |   +0.42 1189 |   +1.82 1333 |  UC Irvine
1769  Emma Hart                 =  -0.31      210  |   -0.74 2237 |   +0.43 1176 |  -11.74 2446 |  Denver
1770  Mary Copple               =  -0.31      116  |   -1.53 2770 |   +1.21  574 |   -7.15 2121 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  LaReesha Cawthorn         =  -0.31      262  |   +0.10 1477 |   -0.41 2018 |   -5.63 2014 |  Tennessee Tech
1772  Malaya Jones              =  -0.31      385  |   -1.05 2469 |   +0.74  927 |   -2.55 1724 |  Louisiana
1773  Alayna Kraus              =  -0.32      204  |   -0.20 1756 |   -0.11 1738 |   +1.78 1336 |  San Diego St.
1774  Nya Burns                 =  -0.32      299  |   -0.75 2241 |   +0.44 1174 |   +0.12 1487 |  UAB
1775  Sophie Nascimento         =  -0.32      320  |   -0.39 1938 |   +0.08 1550 |   -5.55 2006 |  Sacred Heart
1776  Lanelle Wright            =  -0.32      209  |   +0.12 1444 |   -0.44 2058 |   +1.14 1396 |  Grand Canyon
1777  Rosa Smith                =  -0.32      280  |   -0.93 2375 |   +0.61 1035 |   +0.89 1418 |  UC San Diego
1778  Angeliki Ziaka            =  -0.32      346  |   -0.75 2240 |   +0.43 1177 |   -2.40 1710 |  UC Davis
1779  Britiya Curtis            =  -0.32      296  |   -0.62 2141 |   +0.30 1305 |   -2.76 1744 |  Nicholls
1780  Alanna Neale              =  -0.32      345  |   +0.54 1131 |   -0.87 2459 |   -0.31 1520 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Anja Ekstrom              =  -0.33      169  |   +1.01  801 |   -1.33 2764 |   -8.03 2198 |  McNeese
1782  Zoe Shanahan              =  -0.33      156  |   -0.10 1653 |   -0.23 1856 |   +1.83 1332 |  Pepperdine
1783  Madison Fitzgibbon        =  -0.33      293  |   +0.43 1211 |   -0.76 2355 |   -5.75 2022 |  Milwaukee
1784  Kat Righeimer             =  -0.34      164  |   +2.15  310 |   -2.49 3124 |   +1.49 1366 |  Northwestern
1785  Heidur Karlsdottir        =  -0.34      171  |   +0.26 1342 |   -0.60 2198 |  +10.75  682 |  Colorado St.
1786  Camryn Collins            =  -0.35      271  |   +0.30 1308 |   -0.65 2242 |   -0.28 1519 |  Northeastern
1787  Alli Carlson              =  -0.35      291  |   -1.66 2828 |   +1.31  524 |   -1.69 1655 |  Western Mich.
1788  Jade Clack                =  -0.35      296  |   +0.00 1556 |   -0.35 1949 |  +12.65  599 |  Tulsa
1789  Destiny Lewis             =  -0.35      112  |   -0.45 1984 |   +0.10 1530 |  -24.76 2989 |  Grambling
1790  Amy Jakpa                 =  -0.35      184  |   -0.79 2276 |   +0.44 1169 |   -6.11 2043 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Kirsten Lewis-Williams    =  -0.35      373  |   -0.39 1935 |   +0.04 1590 |   +1.68 1347 |  Eastern Ky.
1792  Kali Barrett              =  -0.35      112  |   -1.24 2611 |   +0.89  812 |   +0.56 1452 |  Cincinnati
1793  Lea Vukic                 =  -0.35      268  |   -1.26 2621 |   +0.91  799 |   +3.78 1166 |  Yale
1794  Drew Jordon               =  -0.36      167  |   -1.51 2756 |   +1.15  620 |   -6.73 2089 |  New Mexico
1795  Yana Karamfilova          =  -0.36      193  |   -0.16 1715 |   -0.20 1830 |   -5.40 1997 |  Pacific
1796  Nalyce Dudley             =  -0.36      330  |   -1.51 2758 |   +1.15  622 |   -5.38 1996 |  Sacred Heart
1797  Madison Eddings           =  -0.36      198  |   -0.55 2079 |   +0.19 1437 |  -15.80 2636 |  Jackson St.
1798  Colleena Bryant           =  -0.36      186  |   +1.25  664 |   -1.61 2889 |   -6.66 2083 |  Detroit Mercy
1799  Amelia Hobson             =  -0.36      344  |   +0.77  951 |   -1.13 2645 |   -4.64 1927 |  FGCU
1800  Lily Graves               =  -0.36      177  |   -1.02 2438 |   +0.65 1005 |   -8.14 2206 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Josie Agnew               =  -0.36      316  |   -0.96 2392 |   +0.60 1047 |   +2.57 1271 |  California Baptist
1802  Izzy Adams                =  -0.37      320  |   -0.37 1924 |   +0.01 1611 |   +5.31 1051 |  Bryant
1803  Lianna Baxter             =  -0.37      165  |   -0.70 2204 |   +0.33 1275 |   -4.02 1862 |  Oakland
1804  Sydney White              =  -0.37      261  |   -0.29 1851 |   -0.08 1703 |   -1.39 1626 |  Weber St.
1805  Evangelia Paulk           =  -0.37      128  |   +0.47 1178 |   -0.84 2425 |   +8.74  799 |  Iowa St.
1806  Chloe Gannon              =  -0.37      245  |   +0.46 1183 |   -0.83 2421 |   -7.63 2166 |  Southern Ind.
1807  Jada Leonard              =  -0.37      222  |   -0.68 2190 |   +0.31 1292 |   -4.65 1929 |  Youngstown St.
1808  Otaifo Esenabhalu         =  -0.37      237  |   -0.92 2364 |   +0.55 1085 |   +1.15 1394 |  North Texas
1809  Destini Craig             =  -0.37      329  |   +0.65 1050 |   -1.02 2580 |   -5.07 1967 |  IU Indy
1810  Shirel Nahum              =  -0.38      272  |   +0.17 1404 |   -0.54 2153 |   +2.01 1317 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Emily Bratton             =  -0.38      271  |   +0.04 1522 |   -0.42 2030 |   +2.27 1297 |  Marshall
1812  Alex Pirog                =  -0.38      218  |   -0.97 2396 |   +0.60 1050 |   -5.78 2025 |  Northern Colo.
1813  Emma Pique                =  -0.38      176  |   -1.70 2857 |   +1.33  510 |  +10.66  687 |  Texas St.
1814  Haley Walker              =  -0.38      138  |   +0.29 1314 |   -0.67 2269 |   +0.92 1415 |  Fla. Atlantic
1815  Naia Tanuvasa             =  -0.38      229  |   -0.61 2138 |   +0.23 1385 |   -0.38 1529 |  Utah Valley
1816  Precious Omoshola         =  -0.38      204  |   -0.46 1993 |   +0.08 1548 |   +2.07 1311 |  Fordham
1817  Angel Wilkinson           =  -0.38      224  |   -1.68 2846 |   +1.30  527 |  -13.22 2520 |  Grambling
1818  Avery Mier                =  -0.38      122  |   -0.96 2390 |   +0.58 1066 |   -4.43 1905 |  Central Ark.
1819  Clearia Peterson          =  -0.38      188  |   -0.65 2164 |   +0.27 1348 |   +0.04 1492 |  Austin Peay
1820  Justine Mouyokolo         =  -0.39      176  |   -0.24 1778 |   -0.15 1769 |   +5.73 1011 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Kya Hurt                  =  -0.39      137  |   +0.70 1008 |   -1.08 2620 |   +6.76  935 |  UCF
1822  Payton Dulin              =  -0.39      276  |   +0.88  877 |   -1.27 2735 |   -7.81 2182 |  Quinnipiac
1823  Ny'Keria Flowers          =  -0.39      202  |   -0.81 2295 |   +0.42 1186 |   -9.88 2293 |  Alabama St.
1824  Kaleigh Thompson          =  -0.39      195  |   +0.35 1271 |   -0.74 2327 |   +9.53  751 |  Louisiana Tech
1825  Celena Grant              =  -0.39      248  |   +0.15 1422 |   -0.54 2155 |   -7.43 2142 |  Canisius
1826  Sa'lah Hemingway          =  -0.40      303  |   +0.04 1523 |   -0.44 2053 |   -3.33 1795 |  Howard
1827  Ellery Minch              =  -0.40      127  |   +0.05 1513 |   -0.45 2067 |   -5.33 1990 |  Western Ky.
1828  Rayne Wright              =  -0.40      214  |   +1.15  728 |   -1.55 2860 |   +6.73  938 |  Richmond
1829  Jenna Twedt               =  -0.40      264  |   +0.76  954 |   -1.16 2667 |  -11.09 2400 |  UNI
1830  Ava Locklear              =  -0.40      350  |   -1.12 2522 |   +0.72  953 |   +2.26 1298 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Ongolea Afu               =  -0.40      218  |   +1.03  794 |   -1.43 2806 |   +0.02 1495 |  West Ga.
1832  Rachael Chilicki          =  -0.40      225  |   +0.10 1474 |   -0.50 2111 |  -18.84 2778 |  Mount St. Mary's
1833  McKenna Johnson           =  -0.40      125  |   -1.33 2650 |   +0.93  779 |   -4.32 1894 |  North Dakota St.
1834  Noelle Anthon             =  -0.41      110  |   -0.55 2086 |   +0.15 1471 |   +7.21  888 |  Marquette
1835  Colleen Phiri             =  -0.41      344  |   -1.27 2626 |   +0.87  829 |   -5.12 1971 |  Holy Cross
1836  Sydney Huber              =  -0.41      337  |   +1.55  528 |   -1.96 3004 |   +9.01  786 |  Murray St.
1837  Elizabeth Abiara          =  -0.41      172  |   +0.44 1207 |   -0.84 2433 |   +3.34 1204 |  Sacramento St.
1838  Aiyanna Perkins           =  -0.41      317  |   -1.04 2461 |   +0.63 1024 |   -0.40 1532 |  Massachusetts
1839  Chloe Vasquez             =  -0.41      440  |   -0.55 2078 |   +0.14 1481 |   +2.59 1270 |  Iona
1840  Neso Anisiobi             =  -0.41      254  |   +0.19 1391 |   -0.60 2200 |  -17.03 2697 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Delainey Miller           =  -0.42      304  |   +0.09 1480 |   -0.51 2118 |   -2.37 1707 |  Santa Clara
1842  Leyocha Marigney          =  -0.42      180  |   -1.10 2501 |   +0.68  985 |   -0.49 1535 |  Marshall
1843  Chelsy Singleton          =  -0.42      215  |   -0.57 2100 |   +0.15 1462 |  -11.22 2409 |  A&M-Corpus Christi
1844  Skyla Tuthill             =  -0.42      360  |   -0.29 1841 |   -0.13 1756 |   -3.20 1785 |  Fla. Atlantic
1845  Tiani Ellison             =  -0.42      217  |   +0.04 1527 |   -0.46 2086 |   -2.59 1727 |  Central Ark.
1846  Pahlyss Hokianga          =  -0.43      207  |   +0.43 1209 |   -0.85 2444 |   +3.48 1193 |  Portland
1847  Logan Luebbers Palmer     =  -0.43      237  |   -0.18 1736 |   -0.25 1870 |   -8.73 2235 |  Radford
1848  Tkiyah Nelson             =  -0.43      446  |   +0.32 1292 |   -0.75 2334 |   +3.06 1228 |  Southern Ill.
1849  Aubree Hupp               =  -0.43      318  |   +0.02 1540 |   -0.45 2069 |   -5.53 2004 |  Canisius
1850  Milee Smith               =  -0.44      222  |   -0.17 1730 |   -0.26 1878 |   +7.86  856 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Laila Tull                =  -0.44      177  |   -0.68 2185 |   +0.24 1376 |  -17.34 2711 |  Gardner-Webb
1852  Eva DeChent               =  -0.44      358  |   -0.12 1675 |   -0.32 1923 |   +2.44 1278 |  San Diego St.
1853  Haeli Tart                =  -0.44      158  |   -1.04 2462 |   +0.60 1043 |   +0.51 1456 |  Southern Ill.
1854  Mia Davis                 =  -0.44      321  |   +0.17 1397 |   -0.61 2216 |   -5.75 2021 |  Old Dominion
1855  Paris Lauro               =  -0.44      148  |   +0.69 1009 |   -1.14 2651 |   -2.44 1713 |  Weber St.
1856  Kristian Hieskill         =  -0.44      174  |   -0.27 1814 |   -0.18 1802 |   -7.31 2133 |  Tarleton St.
1857  Joniyah Bland-Fitzpatrick =  -0.44      346  |   +0.16 1415 |   -0.60 2206 |   -1.77 1662 |  Bowling Green
1858  Janyah Bohanon            =  -0.45      376  |   +0.38 1251 |   -0.83 2412 |  -14.43 2578 |  Eastern Ill.
1859  Mary Gibbons              =  -0.45      311  |   -0.38 1928 |   -0.07 1695 |  -10.08 2314 |  Navy
1860  Amaya Williams            =  -0.45      187  |   +0.09 1483 |   -0.54 2150 |   -2.78 1746 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Dany Diaz                 =  -0.45      267  |   -0.89 2351 |   +0.44 1162 |   +2.38 1287 |  Siena
1862  Grecia Ferrer Leal        =  -0.45      377  |   -2.20 3063 |   +1.75  330 |   +1.70 1344 |  FIU
1863  Ofek Talker               =  -0.45      129  |   +0.33 1281 |   -0.79 2379 |   +5.63 1017 |  DePaul
1864  Kinley Paterson           =  -0.46      186  |   +0.31 1305 |   -0.76 2358 |   +1.18 1392 |  USC Upstate
1865  Hannah Coons              =  -0.46      210  |   +0.59 1098 |   -1.05 2597 |  -10.84 2372 |  Oral Roberts
1866  Kamryn Corporan           =  -0.46      315  |   +0.37 1263 |   -0.83 2413 |   -5.34 1991 |  Jacksonville St.
1867  Morgan Borgstadt          =  -0.46      266  |   -2.19 3058 |   +1.74  340 |   -4.36 1898 |  UIW
1868  Makayla Johnson           =  -0.46      249  |   -1.39 2683 |   +0.93  784 |   +1.28 1380 |  George Mason
1869  Naomi Benson              =  -0.46      136  |   -0.43 1965 |   -0.03 1662 |   +2.39 1285 |  Cincinnati
1870  Joya Crawford             =  -0.46      276  |   +0.39 1247 |   -0.85 2435 |   +1.87 1324 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Laura Hauge               =  -0.46      233  |   +0.11 1452 |   -0.58 2181 |   -3.31 1793 |  St. Thomas (MN)
1872  Brenna Burk               =  -0.46      282  |   -0.52 2057 |   +0.06 1566 |  -13.95 2550 |  Little Rock
1873  Stacy Chovino             =  -0.47      291  |   -0.38 1929 |   -0.09 1723 |   +5.63 1019 |  New Mexico St.
1874  Katarina Knezevic         =  -0.47      113  |   -0.18 1738 |   -0.29 1900 |   +6.55  951 |  VCU
1875  Merceius Mili             =  -0.47      105  |   -0.10 1657 |   -0.37 1974 |  -16.60 2677 |  Wyoming
1876  Nevaeh Scott              =  -0.47      400  |   +0.03 1533 |   -0.50 2110 |   -9.40 2270 |  ULM
1877  Madison Hurta             =  -0.47      148  |   +0.73  976 |   -1.21 2694 |   -4.86 1949 |  Houston Christian
1878  Taryn Campbell            =  -0.48      288  |   +0.53 1141 |   -1.01 2565 |  -12.88 2502 |  Central Conn. St.
1879  Taliah Lee                =  -0.48      226  |   -0.04 1597 |   -0.44 2059 |  -10.61 2354 |  Lipscomb
1880  Abby Jegede               =  -0.48      281  |   -0.88 2340 |   +0.40 1206 |   -7.55 2154 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Trinity Massenberg        =  -0.48      219  |   -0.11 1669 |   -0.37 1975 |   +1.86 1330 |  George Mason
1882  Ruth Banjoko              =  -0.48      234  |   +0.19 1392 |   -0.67 2265 |  -13.06 2510 |  Ark.-Pine Bluff
1883  Kylie Marshall            =  -0.48      210  |   -1.14 2539 |   +0.66  996 |   +5.36 1045 |  Southern Miss.
1884  Mason Quinn               =  -0.48      301  |   +0.59 1102 |   -1.07 2610 |   +1.20 1389 |  Boise St.
1885  Alaina Dadzie             =  -0.48      122  |   +0.76  957 |   -1.24 2720 |   -2.61 1730 |  Bucknell
1886  Jasmine Davis             =  -0.48      301  |   -0.37 1920 |   -0.11 1739 |  -13.92 2549 |  Ark.-Pine Bluff
1887  Anaya Harris              =  -0.49      168  |   +0.08 1488 |   -0.57 2172 |   -2.69 1742 |  Marshall
1888  Gianna Angiolet           =  -0.49      284  |   -0.12 1684 |   -0.36 1963 |  -12.42 2478 |  UTRGV
1889  Olivia Tredrea            =  -0.49      179  |   -0.29 1844 |   -0.20 1827 |   -2.30 1701 |  North Ala.
1890  Emerald Parker            =  -0.49      330  |   -0.94 2380 |   +0.45 1158 |   +7.20  889 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Peyton Hill               =  -0.49      381  |   +0.80  930 |   -1.29 2746 |  -10.85 2373 |  Eastern Mich.
1892  Anna Stromberg            =  -0.50      195  |   -0.28 1834 |   -0.22 1847 |   -9.82 2288 |  NIU
1893  Maria Sánchez Pitarch     =  -0.51      336  |   +0.03 1537 |   -0.53 2144 |   -6.38 2067 |  Canisius
1894  Jalei Pillow              =  -0.51      322  |   +1.35  632 |   -1.85 2980 |   -5.72 2017 |  FGCU
1895  Shaneka Campbell          =  -0.51      116  |   +0.61 1082 |   -1.12 2641 |   +2.44 1279 |  Richmond
1896  Karis Finley              =  -0.51      215  |   -0.78 2269 |   +0.27 1349 |   -3.10 1772 |  Drake
1897  Aoibhe Gormley            =  -0.52      146  |   +0.01 1550 |   -0.53 2139 |   -4.19 1882 |  Boston U.
1898  Unique Horton             =  -0.52      324  |   -0.31 1865 |   -0.21 1838 |   -3.90 1849 |  Ga. Southern
1899  Hope Counts               =  -0.53      256  |   -0.04 1601 |   -0.48 2102 |  -10.95 2387 |  Lipscomb
1900  Maya Chocano              =  -0.53      163  |   -0.66 2170 |   +0.13 1487 |   -2.24 1696 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Grace Carstensen          =  -0.53      122  |   -1.48 2742 |   +0.96  758 |   -8.02 2195 |  Fla. Atlantic
1902  Amelia Raidaveta          =  -0.53      104  |   -0.22 1771 |   -0.30 1911 |   -6.23 2054 |  Nevada
1903  N'Kiyah Burge             =  -0.53      163  |   +0.04 1526 |   -0.57 2173 |   -4.69 1935 |  UIW
1904  Tiarna Chambers-Desmond   =  -0.53      174  |   -0.82 2297 |   +0.29 1316 |   -3.75 1829 |  UNC Greensboro
1905  Grace Koepke              =  -0.53      170  |   -0.72 2222 |   +0.19 1425 |  -11.56 2433 |  American
1906  Brooke Murrell            =  -0.53      298  |   -0.46 1996 |   -0.07 1693 |   -9.97 2302 |  Denver
1907  Summah Hanson             =  -0.53      195  |   -1.06 2476 |   +0.53 1097 |   +1.54 1361 |  UC Irvine
1908  Bolanle Yussuf            =  -0.53      109  |   -0.91 2361 |   +0.38 1227 |  +11.14  659 |  BYU
1909  Karris Allen              =  -0.53      347  |   +0.50 1158 |   -1.03 2590 |  -14.09 2558 |  Southeast Mo. St.
1910  Ava Renninger             =  -0.54      155  |   +0.90  864 |   -1.44 2813 |   +0.68 1441 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Taylor Derkack            =  -0.54      172  |   -0.10 1656 |   -0.44 2056 |   -1.70 1656 |  Massachusetts
1912  Kendall Barnes            =  -0.54      130  |   -0.36 1907 |   -0.18 1803 |   -6.51 2073 |  Milwaukee
1913  Lorena Awou               =  -0.54      128  |   +0.03 1532 |   -0.57 2174 |  +19.02  370 |  Baylor
1914  Maeva Fotsa               =  -0.54      126  |   -0.33 1874 |   -0.22 1845 |   -7.63 2167 |  Robert Morris
1915  Kate Schat                =  -0.55      228  |   +0.33 1290 |   -0.87 2462 |   -2.99 1762 |  Santa Clara
1916  Ineivi Plata              =  -0.55      209  |   -0.08 1640 |   -0.46 2088 |  -17.69 2722 |  Saint Peter's
1917  Mackenzie Wright-Rawls    =  -0.55      282  |   -0.98 2406 |   +0.44 1172 |   +1.76 1337 |  NJIT
1918  Grace Sundback            =  -0.55      196  |   -0.50 2027 |   -0.05 1676 |   -0.81 1571 |  Siena
1919  Destinee Salgado          =  -0.55      142  |   +0.09 1482 |   -0.64 2230 |   -1.75 1660 |  Charlotte
1920  Keelie O'Hollaren         =  -0.55      383  |   -0.52 2050 |   -0.03 1661 |   -0.58 1546 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Raven Sims                =  -0.55      233  |   +1.18  713 |   -1.73 2931 |  -13.42 2528 |  UT Martin
1922  Inieye Oruh               =  -0.55      180  |   -1.52 2766 |   +0.97  750 |   +0.30 1468 |  Seton Hall
1923  Brynn Smith               =  -0.56      153  |   +0.13 1443 |   -0.68 2279 |   +5.48 1034 |  Portland
1924  Miyah Brown               =  -0.56      390  |   -0.22 1770 |   -0.33 1939 |   +7.95  849 |  UIC
1925  Indya Davis               =  -0.56      276  |   -1.16 2553 |   +0.60 1046 |  -19.58 2812 |  Central Mich.
1926  Avery Cooper              =  -0.56      124  |   +0.21 1378 |   -0.77 2365 |   -5.58 2008 |  Creighton
1927  NiYonna Asbelle           =  -0.56      351  |   -0.52 2051 |   -0.04 1668 |  -13.61 2533 |  UNC Asheville
1928  Ashley Garner             =  -0.56      277  |   -0.49 2019 |   -0.07 1698 |   -0.11 1500 |  UAB
1929  Abbey Vallance            =  -0.56      193  |   -2.34 3086 |   +1.77  321 |   -4.47 1909 |  St. Thomas (MN)
1930  Malvina Haziri            =  -0.56      237  |   -0.29 1849 |   -0.27 1888 |   -5.99 2034 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Camille Wiley             =  -0.57      118  |   -0.97 2394 |   +0.40 1205 |  -24.16 2965 |  LIU
1932  Madyson Elliott           =  -0.57      223  |   -0.01 1563 |   -0.56 2166 |  -12.34 2471 |  Kennesaw St.
1933  Ellie Richardson          =  -0.57      259  |   +0.29 1313 |   -0.86 2456 |   +5.08 1070 |  Western Caro.
1934  Tessa Towers              =  -0.57      291  |   +0.35 1270 |   -0.91 2502 |   -6.82 2095 |  Ball St.
1935  Ella Wickstrom            =  -0.57      255  |   -0.37 1921 |   -0.20 1828 |   -6.80 2093 |  Buffalo
1936  Juju Leroux               =  -0.57      322  |   -0.23 1774 |   -0.34 1945 |   -3.23 1789 |  Fla. Atlantic
1937  Shaena Brew               =  -0.57      323  |   +0.56 1116 |   -1.14 2650 |   -9.86 2292 |  Akron
1938  Maiesha Washington        =  -0.57      216  |   -1.78 2905 |   +1.21  578 |   +0.19 1479 |  Missouri St.
1939  Aiyanna Culver            =  -0.58      120  |   +0.31 1294 |   -0.89 2485 |   -7.33 2135 |  ULM
1940  Kayla Cleaveland          =  -0.58      443  |   -0.99 2416 |   +0.41 1193 |   -2.92 1758 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  MG Talle                  =  -0.58      332  |   -0.37 1919 |   -0.21 1839 |   +4.49 1120 |  Dayton
1942  Laura Molnárová           =  -0.59      121  |   +0.20 1383 |   -0.78 2376 |  -18.64 2762 |  LIU
1943  Kyndall Hunter            =  -0.59      481  |   +0.57 1113 |   -1.15 2663 |   +5.32 1049 |  Purdue
1944  Crystal Hardy             =  -0.59      121  |   -1.31 2639 |   +0.72  949 |   -8.96 2243 |  N.C. A&T
1945  Jaida Mcdonald            =  -0.59      178  |   -1.17 2562 |   +0.58 1067 |  -10.51 2348 |  Old Dominion
1946  Nina Horvath              =  -0.59      156  |   -1.01 2427 |   +0.41 1200 |   -4.63 1924 |  East Texas A&M
1947  Liv Collins               =  -0.60      124  |   -0.41 1951 |   -0.18 1807 |  -17.04 2698 |  Portland St.
1948  Sydnie Rodriguez          =  -0.60      306  |   -0.23 1777 |   -0.36 1962 |   -7.63 2164 |  San Jose St.
1949  Aina Grane Torres         =  -0.60      196  |   -1.18 2567 |   +0.58 1061 |   -6.58 2077 |  Boston U.
1950  Erin Sellers              =  -0.60      158  |   -0.40 1942 |   -0.20 1829 |   -4.67 1933 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Zanai Barnett-Gay         =  -0.60      333  |   -0.15 1705 |   -0.46 2076 |   -5.95 2032 |  Navy
1952  SaBreya Monsanto          =  -0.60      160  |   -1.41 2698 |   +0.80  875 |   -1.35 1623 |  ETSU
1953  Mallory McQuietor         =  -0.60      286  |   +0.41 1225 |   -1.01 2576 |   -9.84 2290 |  Denver
1954  Sophie Lentfer            =  -0.61      236  |   -0.87 2334 |   +0.27 1347 |   -3.32 1794 |  UC Davis
1955  Grace Foster              =  -0.61      261  |   +0.10 1469 |   -0.71 2298 |   +1.85 1331 |  Boise St.
1956  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.30 1857 |   -0.31 1916 |   +7.83  857 |  Idaho
1957  Ashlynn Chlarson          =  -0.61      166  |   -0.48 2009 |   -0.13 1757 |   +1.22 1387 |  Grand Canyon
1958  Breaunna Ward             =  -0.61      156  |   -1.32 2644 |   +0.71  959 |   -1.19 1610 |  FIU
1959  Carla Viegas              =  -0.62      403  |   +0.23 1365 |   -0.84 2432 |   +1.69 1346 |  Duquesne
1960  Kyra Perkins              =  -0.62      291  |   +0.64 1059 |   -1.26 2727 |   -2.65 1734 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Claudia Clement Marsan    =  -0.62      132  |   +0.28 1322 |   -0.90 2492 |   -4.94 1956 |  Marist
1962  A'Maya Holton             =  -0.62      252  |   -0.24 1781 |   -0.39 2000 |   -6.55 2076 |  UIW
1963  Diamond Hunter            =  -0.63      114  |   -1.25 2613 |   +0.62 1030 |  -31.54 3112 |  Southern U.
1964  Jade Rucker               =  -0.63      237  |   -1.75 2887 |   +1.12  645 |   +0.25 1473 |  Austin Peay
1965  Brianna Byars             =  -0.63      540  |   +0.25 1344 |   -0.88 2473 |   +1.75 1338 |  Georgetown
1966  Fatima Ibrahim            =  -0.63      143  |   +0.19 1388 |   -0.82 2409 |   +4.90 1092 |  Dayton
1967  Nia Chima                 =  -0.64      286  |   -0.68 2191 |   +0.04 1584 |   -0.72 1557 |  UMass Lowell
1968  Kennedy Hall              =  -0.65      146  |   -0.00 1557 |   -0.65 2241 |   -3.93 1853 |  Hampton
1969  Sidney Quinn              =  -0.65      104  |   -0.48 2013 |   -0.17 1789 |  -10.94 2385 |  Navy
1970  Enjulina Gonzalez         =  -0.65      379  |   +0.86  890 |   -1.51 2849 |  -14.21 2567 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Gwendlyn McGrew           =  -0.65      309  |   +0.55 1123 |   -1.21 2692 |   -3.44 1804 |  UIW
1972  Yaiza Paredes Diaz        =  -0.65      160  |   -1.06 2475 |   +0.41 1198 |   +2.94 1233 |  Southern Ill.
1973  Fernanda Ovalle           =  -0.65      347  |   -0.25 1798 |   -0.40 2009 |  -10.60 2352 |  Eastern Mich.
1974  MADDIE.LEACH              =  -0.66      198  |   -0.13 1690 |   -0.53 2137 |   +6.74  937 |  James Madison
1975  Madison Williams          =  -0.66      193  |   +0.43 1210 |   -1.09 2622 |   -4.69 1936 |  UIW
1976  Kayte-Madison Bjornstad   =  -0.66      292  |   +0.10 1476 |   -0.75 2345 |   -8.73 2234 |  Samford
1977  Katka Sediva              =  -0.66      147  |   -0.69 2199 |   +0.03 1595 |   +2.08 1310 |  Purdue
1978  Jordan Thomas             =  -0.66      182  |   -0.04 1598 |   -0.63 2226 |  +10.98  662 |  Georgia
1979  Yves Cox                  =  -0.67      152  |   -0.25 1800 |   -0.41 2022 |   -9.06 2251 |  N.C. A&T
1980  Hannah Moss               =  -0.67      231  |   -0.00 1559 |   -0.66 2261 |   +5.05 1076 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Denver Carlton            =  -0.67      210  |   -0.58 2114 |   -0.08 1711 |   +0.66 1443 |  William & Mary
1982  Preslee Hartsock          =  -0.67      292  |   -0.14 1695 |   -0.53 2149 |  -11.04 2394 |  Oral Roberts
1983  Grace O'Gara              =  -0.67      422  |   +0.56 1122 |   -1.23 2710 |   -0.12 1503 |  West Ga.
1984  Marley Long               =  -0.67      183  |   -0.32 1873 |   -0.35 1950 |   -1.12 1601 |  William & Mary
1985  Hayden Hearst             =  -0.67      127  |   +0.29 1316 |   -0.96 2537 |  +10.75  681 |  Texas St.
1986  MD Ntambue                =  -0.67      409  |   -1.41 2701 |   +0.74  928 |   -8.43 2221 |  Loyola Chicago
1987  Liv Yergensen             =  -0.68      221  |   -1.49 2745 |   +0.81  871 |   -4.07 1865 |  Pacific
1988  Lola Bond                 =  -0.68      104  |   +0.06 1507 |   -0.74 2330 |   -4.23 1886 |  Western Ky.
1989  MELONEY.THAMES            =  -0.68      324  |   -0.27 1820 |   -0.41 2023 |   +3.63 1185 |  Southern Miss.
1990  Delaney Arredondo         =  -0.68      165  |   -0.96 2391 |   +0.28 1335 |   -7.48 2147 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Leyla Minor               =  -0.68      294  |   -0.69 2200 |   +0.01 1612 |   -3.63 1820 |  UNC Greensboro
1992  Amaya Harris              =  -0.68      354  |   -0.52 2053 |   -0.17 1788 |  -15.60 2633 |  N.C. Central
1993  Jelena Savic              =  -0.69      214  |   -0.93 2373 |   +0.24 1375 |   +3.08 1226 |  Sacramento St.
1994  Cate MacDonald            =  -0.69      368  |   +0.31 1300 |   -1.00 2555 |   -5.63 2013 |  Dartmouth
1995  Silvia Gonzalez           =  -0.69      333  |   -0.07 1629 |   -0.61 2215 |   -0.90 1581 |  Cleveland St.
1996  Cristina Jones            =  -0.69      390  |   +0.53 1139 |   -1.22 2706 |   -0.52 1538 |  Seattle U
1997  Kenleigh Woods            =  -0.69      310  |   -0.65 2167 |   -0.04 1667 |   -0.76 1561 |  Eastern Ky.
1998  Ella Corry                =  -0.69      342  |   +0.34 1276 |   -1.03 2588 |   -7.25 2129 |  Buffalo
1999  Anja Djukic               =  -0.69      265  |   -0.68 2186 |   -0.01 1644 |   -5.58 2007 |  Coastal Carolina
2000  Saniya Jackson            =  -0.69      340  |   +1.43  592 |   -2.12 3045 |   -8.05 2201 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Carolina Williams         =  -0.70      293  |   -1.15 2551 |   +0.45 1155 |   +3.86 1158 |  New Hampshire
2002  Madison Ohm               =  -0.70      379  |   -0.01 1569 |   -0.69 2285 |   -4.95 1957 |  Marist
2003  Chloe Chard Peloquin      =  -0.70      142  |   -0.61 2133 |   -0.09 1725 |  -19.83 2826 |  UT Martin
2004  Kam'Ren Rhodes            =  -0.70      144  |   +0.24 1352 |   -0.94 2516 |  -11.00 2392 |  Akron
2005  Emilie Brzoňová           =  -0.71      154  |   -0.46 1997 |   -0.25 1869 |   +1.11 1400 |  Virginia
2006  Mylea Monahan             =  -0.71      377  |   -1.00 2418 |   +0.29 1320 |   -3.68 1826 |  Drake
2007  Hailey Chiles             =  -0.72      112  |   -0.89 2352 |   +0.18 1445 |   -6.90 2100 |  Ga. Southern
2008  Jocelyn Tate              =  -0.72      222  |   -1.03 2449 |   +0.31 1297 |  -29.74 3095 |  Southern U.
2009  Brooklin Dailey           =  -0.72      347  |   -0.68 2192 |   -0.04 1665 |   -3.26 1790 |  Drake
2010  Paige Engels              =  -0.73      196  |   -0.44 1975 |   -0.29 1901 |   -8.76 2237 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Miya Giles-Jones          =  -0.73      215  |   -0.71 2208 |   -0.02 1651 |  -13.71 2539 |  Florida A&M
2012  Anika Hyland              =  -0.73      158  |   -1.11 2510 |   +0.38 1230 |   -8.01 2194 |  SFA
2013  Aniya Hubbard             =  -0.73      364  |   -0.12 1678 |   -0.61 2213 |   -7.23 2127 |  Troy
2014  Micaela Carter            =  -0.73      422  |   +0.48 1174 |   -1.21 2697 |   -8.50 2225 |  Kansas City
2015  Da'Brya Clark             =  -0.73      235  |   -0.72 2223 |   -0.01 1631 |   -2.47 1719 |  Charlotte
2016  Mirembe Twehamye Montanan =  -0.73      303  |   +0.75  962 |   -1.48 2840 |  -14.36 2574 |  Utah St.
2017  Idaysia Mercer            =  -0.73      226  |   -0.44 1978 |   -0.29 1905 |   -6.27 2060 |  Longwood
2018  Milagros Morell           =  -0.74      243  |   +0.07 1499 |   -0.81 2398 |  -10.89 2379 |  Oakland
2019  Amaya Lacy                =  -0.74      103  |   -0.80 2285 |   +0.06 1568 |   -5.37 1993 |  Wichita St.
2020  Ryiah Wilson              =  -0.74      199  |   -1.58 2786 |   +0.84  854 |   -7.99 2193 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Maeve McErlane            =  -0.74      111  |   -0.99 2413 |   +0.25 1365 |   +5.81 1005 |  Colorado
2022  Keandra Koorits           =  -0.74      201  |   +0.06 1505 |   -0.81 2396 |   +0.58 1450 |  Pepperdine
2023  Mahaila Harrison          =  -0.75      360  |   -0.08 1636 |   -0.67 2266 |   -7.60 2161 |  Nevada
2024  Xai Whitfield             =  -0.75      325  |   -0.25 1797 |   -0.50 2108 |   -2.95 1760 |  Middle Tenn.
2025  Audrey Shindelar          =  -0.75      263  |   +0.51 1151 |   -1.26 2730 |   -5.17 1975 |  South Dakota St.
2026  Layla Gold                =  -0.75      258  |   -0.79 2273 |   +0.03 1593 |  -12.77 2499 |  Oakland
2027  Callie Levin              =  -0.75      348  |   +0.91  860 |   -1.66 2908 |  -10.80 2364 |  UNI
2028  Gabriella Morales         =  -0.75      120  |   -0.35 1897 |   -0.40 2013 |  -10.35 2341 |  Jacksonville St.
2029  Giselle Grant             =  -0.76      180  |   -1.62 2802 |   +0.85  838 |   -1.30 1619 |  Iona
2030  Maxine Sutisna            =  -0.77      126  |   -0.07 1630 |   -0.70 2287 |   -4.72 1939 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Mia Gaines                =  -0.77      145  |   -1.21 2592 |   +0.44 1170 |   -1.12 1600 |  Southern Ill.
2032  Denver Anderson           =  -0.77      271  |   -0.59 2123 |   -0.18 1797 |   -5.01 1961 |  Southern Utah
2033  Antil Snoddy              =  -0.77      198  |   +0.07 1501 |   -0.84 2430 |   +1.56 1359 |  Missouri St.
2034  Amiyah Reynolds           =  -0.78      226  |   -0.88 2345 |   +0.11 1511 |   -4.86 1948 |  UT Arlington
2035  Kyraha Parnell            =  -0.78      155  |   -0.42 1961 |   -0.35 1955 |   +2.90 1238 |  Furman
2036  Jordyn Dyer               =  -0.78      298  |   -0.39 1936 |   -0.39 1999 |   -4.47 1910 |  Pacific
2037  Karma Wynn                =  -0.78      236  |   -0.42 1957 |   -0.36 1960 |  -12.40 2476 |  Northwestern St.
2038  Braylee Winfrey           =  -0.78      301  |   +0.05 1518 |   -0.83 2414 |   -6.13 2044 |  SFA
2039  Denika Lightbourne        =  -0.78      342  |   -0.01 1573 |   -0.77 2366 |   -5.29 1988 |  FGCU
2040  Mallory Heise             =  -0.78      106  |   -1.94 2964 |   +1.16  613 |   -4.65 1928 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Chanel Ndi                =  -0.79      150  |   -0.45 1985 |   -0.34 1940 |  -11.52 2430 |  Col. of Charleston
2042  Izzy McPherson            =  -0.79      393  |   -1.52 2767 |   +0.73  933 |   +5.30 1052 |  Chattanooga
2043  Kendall Lacoste           =  -0.79      176  |   -1.16 2554 |   +0.37 1238 |   -9.44 2273 |  West Florida
2044  Cristina Sánchez Cerqueir =  -0.79      261  |   -1.93 2961 |   +1.14  628 |   -9.92 2299 |  San Jose St.
2045  Sania Richardson          =  -0.79      348  |   -0.66 2174 |   -0.13 1753 |   +3.64 1183 |  Auburn
2046  Elizaveta Filchagina      =  -0.79      120  |   -0.33 1881 |   -0.46 2075 |   -9.33 2264 |  Washington St.
2047  Parris Parham             =  -0.79      365  |   -0.81 2291 |   +0.02 1605 |   -0.15 1504 |  West Ga.
2048  Eanae Dagons              =  -0.79      385  |   -0.85 2314 |   +0.05 1571 |   -6.16 2047 |  Indiana St.
2049  Jorynn Ross               =  -0.80      141  |   -0.42 1960 |   -0.38 1987 |   +2.66 1262 |  Houston
2050  Linda Amaning             =  -0.80      197  |   -1.05 2468 |   +0.25 1371 |   -4.08 1867 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Mearah Whitehead          =  -0.80      343  |   +0.34 1273 |   -1.15 2655 |   -9.09 2253 |  Wofford
2052  Amiyah Donaldson          =  -0.81      161  |   -1.79 2912 |   +0.99  725 |   -3.98 1860 |  Hampton
2053  Shakirah Edwards          =  -0.81      302  |   -1.10 2502 |   +0.29 1311 |   -8.06 2202 |  Troy
2054  Jenna Hopp                =  -0.81      197  |   -0.29 1846 |   -0.52 2127 |   -0.67 1556 |  South Dakota
2055  Dylan Philip              =  -0.81      149  |   -0.87 2328 |   +0.06 1567 |   -7.55 2152 |  Montana St.
2056  Aina Perez Mesquida       =  -0.81      267  |   -0.77 2254 |   -0.04 1671 |   +1.61 1354 |  Rider
2057  Niylia Wilkins            =  -0.81      216  |   -0.14 1697 |   -0.67 2270 |  -18.74 2774 |  Norfolk St.
2058  Kenaya Klintman           =  -0.81      353  |   -0.51 2037 |   -0.30 1910 |  -12.82 2501 |  Georgia St.
2059  Maddie Fitzpatrick        =  -0.81      414  |   -0.71 2209 |   -0.11 1734 |   -8.93 2242 |  Maine
2060  Hilary Fuller             =  -0.82      138  |   -0.58 2108 |   -0.24 1860 |   +1.72 1341 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Camille Nesmith           =  -0.82      162  |   -1.11 2511 |   +0.29 1310 |   +4.73 1103 |  SMU
2062  Drew Alexander            =  -0.82      113  |   -0.16 1717 |   -0.66 2258 |  -12.74 2496 |  N.C. A&T
2063  Kennedi Alexander         =  -0.82      293  |   +0.07 1503 |   -0.89 2481 |   -5.02 1962 |  Lamar University
2064  Inés Sotelo Míguez        =  -0.83      465  |   -0.52 2047 |   -0.31 1919 |   -7.23 2126 |  Stanford
2065  Lori Zlatoper             =  -0.83      102  |   -1.17 2564 |   +0.34 1269 |  -16.77 2683 |  A&M-Corpus Christi
2066  Sa'Mahn Johnson           =  -0.83      295  |   -0.07 1626 |   -0.76 2360 |   -8.74 2236 |  NIU
2067  Kourtney Grossman         =  -0.83      284  |   -0.78 2271 |   -0.05 1677 |   +4.62 1108 |  Eastern Wash.
2068  Addison Godby             =  -0.83      279  |   -1.67 2840 |   +0.84  853 |  -14.15 2564 |  Stetson
2069  Alex Brown                =  -0.84      160  |   -1.08 2489 |   +0.23 1384 |   -2.11 1689 |  Stony Brook
2070  Ari Turla                 =  -0.85      104  |   +0.11 1451 |   -0.96 2534 |  -11.11 2402 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Sydney-James Desroches    =  -0.85      304  |   -1.08 2490 |   +0.23 1393 |   +1.87 1325 |  ETSU
2072  Uliana Doronina           =  -0.85      103  |   +0.01 1546 |   -0.86 2458 |  -12.38 2474 |  Quinnipiac
2073  Autumn McCall             =  -0.85      224  |   -0.85 2316 |   -0.00 1625 |   -5.16 1974 |  St. Thomas (MN)
2074  Christina Liggio          =  -0.86      168  |   -1.11 2512 |   +0.25 1363 |   -8.28 2213 |  Navy
2075  Valencia Fontenelle-Posso =  -0.86      252  |   -0.63 2148 |   -0.23 1855 |  -13.56 2530 |  McNeese
2076  Eunicia Salgado           =  -0.86      358  |   -0.15 1708 |   -0.71 2299 |   +1.15 1395 |  Boston College
2077  ReRe Jennings             =  -0.86      104  |   -0.06 1625 |   -0.80 2392 |   -7.43 2143 |  Ohio
2078  Mariyah Brown             =  -0.86      120  |   -0.04 1604 |   -0.82 2405 |  -17.03 2696 |  Jacksonville
2079  Mya Hamilton              =  -0.86      193  |   -0.29 1843 |   -0.58 2178 |   -7.58 2157 |  Winthrop
2080  Mia Gestosani             =  -0.88      361  |   -1.41 2693 |   +0.53 1099 |   +1.79 1334 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Aidan Langley             =  -0.88      244  |   -0.79 2278 |   -0.09 1718 |   -7.37 2139 |  Loyola Maryland
2082  Trinity Vance             =  -0.88      271  |   +0.46 1190 |   -1.33 2766 |   -6.19 2050 |  Old Dominion
2083  Esther Kursite            =  -0.88      228  |   -0.92 2366 |   +0.04 1587 |  -14.53 2583 |  South Alabama
2084  Gabby Scott               =  -0.88      125  |   +0.42 1214 |   -1.31 2754 |   -4.45 1906 |  UMBC
2085  Monajah Ford              =  -0.89      434  |   -1.75 2892 |   +0.87  825 |   -6.91 2102 |  South Carolina St.
2086  Cristina Osazuwa          =  -0.89      174  |   -0.65 2166 |   -0.24 1864 |   +4.96 1088 |  Kansas St.
2087  Gracyn Gilliard           =  -0.89      190  |   -0.80 2288 |   -0.09 1715 |  -13.20 2516 |  Stanford
2088  Alexis Riggs              =  -0.89      140  |   -0.67 2182 |   -0.22 1842 |   -4.46 1908 |  VCU
2089  Grace O'Sullivan          =  -0.89      318  |   +0.40 1234 |   -1.29 2743 |   +1.63 1349 |  Princeton
2090  Daria Shishkina           =  -0.89      379  |   -0.74 2232 |   -0.15 1774 |   -4.18 1879 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Anaya Karriem             =  -0.90      184  |   -0.77 2255 |   -0.13 1749 |   -9.55 2278 |  N.C. A&T
2092  Somah Kamara              =  -0.90      385  |   -0.47 2003 |   -0.43 2040 |  -13.38 2527 |  Tennessee St.
2093  Mame Kane                 =  -0.90      162  |   -1.11 2518 |   +0.22 1405 |  -28.23 3074 |  Texas Southern
2094  Magda Freire              =  -0.90      227  |   -0.02 1576 |   -0.88 2472 |  -10.51 2346 |  Dartmouth
2095  Alanna Tatum              =  -0.90      164  |   -0.98 2400 |   +0.08 1549 |   -2.04 1684 |  ETSU
2096  Lilah Turnbull            =  -0.90      226  |   -1.88 2944 |   +0.98  737 |  -21.40 2874 |  Central Mich.
2097  Jarahle Daniels           =  -0.91      319  |   -1.66 2830 |   +0.75  919 |   -4.23 1887 |  Bethune-Cookman
2098  Skylar Durley             =  -0.91      279  |   -0.26 1813 |   -0.64 2236 |  -14.05 2556 |  Penn St.
2099  Rania Curry               =  -0.91      161  |   -0.54 2071 |   -0.37 1981 |   -9.77 2287 |  N.C. A&T
2100  Johlana Tatum             =  -0.91      167  |   -1.33 2647 |   +0.41 1202 |  -20.16 2835 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Emma Bryant               =  -0.92      118  |   -2.04 3008 |   +1.13  638 |   -4.58 1920 |  Idaho St.
2102  Carla Ramirez             =  -0.92      374  |   -1.35 2663 |   +0.43 1179 |  -10.01 2305 |  New Haven
2103  Nuria Ausaverri           =  -0.92      114  |   -0.33 1875 |   -0.59 2197 |   -0.27 1517 |  Boston College
2104  Gianna Nichols            =  -0.93      360  |   +0.10 1466 |   -1.03 2585 |  -14.68 2599 |  Le Moyne
2105  Zoe Richardson            =  -0.93      148  |   -1.65 2826 |   +0.73  944 |   -3.64 1821 |  USC Upstate
2106  Mackenzie Blackford       =  -0.93      316  |   -0.56 2088 |   -0.38 1984 |   -3.78 1838 |  Robert Morris
2107  Ava Markowski             =  -0.93      283  |   -0.05 1617 |   -0.88 2469 |  -11.80 2449 |  Omaha
2108  Samari Bankhead           =  -0.93      279  |   +1.67  474 |   -2.60 3139 |   -2.47 1717 |  Seton Hall
2109  Maria Serrano             =  -0.93      244  |   -1.01 2435 |   +0.08 1546 |  -22.28 2909 |  Evansville
2110  Fantasia James            =  -0.94      217  |   -1.20 2590 |   +0.27 1346 |   -3.01 1766 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Mya Moore                 =  -0.94      165  |   -0.95 2382 |   +0.00 1623 |   -3.62 1818 |  Xavier
2112  Elizabeth Lavoie          =  -0.95      206  |   -0.58 2109 |   -0.37 1972 |   -0.81 1569 |  New Hampshire
2113  Sira Diarra               =  -0.96      104  |   -1.00 2424 |   +0.04 1582 |   -6.02 2037 |  Robert Morris
2114  Jayleen Jones             =  -0.96      304  |   +0.11 1458 |   -1.07 2613 |  -19.27 2799 |  Coppin St.
2115  Brooklyn Vaughn           =  -0.96      365  |   +0.14 1435 |   -1.10 2629 |   -8.34 2217 |  Loyola Chicago
2116  Danielle Bennett          =  -0.96      158  |   -0.53 2058 |   -0.44 2054 |   -4.17 1878 |  Nicholls
2117  Peyton Hoblock            =  -0.96      203  |   -1.21 2591 |   +0.24 1377 |   -6.62 2079 |  Dartmouth
2118  Emaya Lewis               =  -0.97      106  |   -0.01 1567 |   -0.96 2529 |  -19.59 2813 |  Kennesaw St.
2119  Aniya Rowe                =  -0.97      104  |   -0.60 2126 |   -0.37 1980 |  -10.07 2313 |  Buffalo
2120  Taylor Smith              =  -0.97      324  |   -0.14 1701 |   -0.83 2420 |   -2.00 1679 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Peyton Bradley            =  -0.97      303  |   +0.51 1153 |   -1.48 2838 |   -0.78 1564 |  UAB
2122  Carol Silva               =  -0.98      324  |   +0.08 1489 |   -1.06 2608 |   -2.63 1733 |  Bowling Green
2123  Jaidyn Elam               =  -0.99      122  |   -0.97 2395 |   -0.01 1645 |   -4.56 1919 |  Arkansas St.
2124  Taylor Ross               =  -0.99      207  |   +0.28 1320 |   -1.27 2733 |   -7.51 2150 |  UTSA
2125  Kennedy Lee               =  -0.99      214  |   -1.26 2616 |   +0.27 1343 |   -0.52 1537 |  San Diego St.
2126  Maleyni Tolliver          =  -0.99      214  |   -0.53 2063 |   -0.46 2079 |  -11.68 2441 |  San Jose St.
2127  Madison Bob               =  -0.99      255  |   -0.04 1596 |   -0.95 2523 |   +0.35 1462 |  George Mason
2128  Genevive Wedemeyer        =  -0.99      261  |   -0.61 2132 |   -0.38 1989 |   +2.81 1249 |  Bryant
2129  Victoria Rivera           =  -0.99      212  |   -1.41 2696 |   +0.42 1192 |  -10.95 2386 |  Pacific
2130  Natalia Hall-Rosa         =  -0.99      111  |   +0.24 1357 |   -1.23 2715 |   -2.89 1756 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Reese Downey              =  -1.00      419  |   -2.05 3009 |   +1.06  686 |   -9.17 2257 |  FDU
2132  Angelina Pelayo           =  -1.00      170  |   -0.67 2178 |   -0.33 1932 |  -11.24 2411 |  Wofford
2133  LAKIARA ALEXANDER         =  -1.00      327  |   -0.03 1592 |   -0.96 2536 |  -13.68 2535 |  Tennessee St.
2134  Mya Jones                 =  -1.00      231  |   +0.06 1512 |   -1.06 2605 |   -1.60 1644 |  West Ga.
2135  Nora Arozena              =  -1.00      129  |   -0.99 2409 |   -0.01 1646 |   -3.90 1848 |  Boston College
2136  Tess Wiczek               =  -1.01      277  |   +0.69 1019 |   -1.70 2922 |  -11.45 2425 |  Lipscomb
2137  Ali'a Matavao             =  -1.02      128  |   -1.84 2925 |   +0.82  866 |   -3.67 1825 |  LMU (CA)
2138  Talasia Thomas            =  -1.02      186  |   -0.90 2356 |   -0.11 1737 |  -10.45 2345 |  Kansas City
2139  Asianae Nicholson         =  -1.02      207  |   -1.10 2503 |   +0.08 1543 |  -23.54 2945 |  Alabama A&M
2140  Gentry Baldwin            =  -1.02      417  |   -0.00 1561 |   -1.01 2573 |  -12.67 2491 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Hildur Gunnsteinsdóttir   =  -1.02      258  |   -0.43 1969 |   -0.59 2191 |   -6.90 2099 |  Boston U.
2142  Dylan Swindle             =  -1.02      325  |   +0.30 1310 |   -1.32 2757 |   -4.42 1903 |  Cal St. Fullerton
2143  Makenzie Luehring         =  -1.02      336  |   -0.17 1724 |   -0.86 2449 |  -12.13 2465 |  Oakland
2144  Maria Anais Rodriguez     =  -1.03      274  |   -1.23 2603 |   +0.20 1413 |   -2.88 1755 |  Xavier
2145  Nevaeh Wingate            =  -1.03      211  |   -2.32 3081 |   +1.29  536 |  -12.05 2460 |  NIU
2146  Jade Crook                =  -1.03      239  |   -0.31 1860 |   -0.73 2318 |   +6.65  942 |  Colorado
2147  Ema Karim                 =  -1.04      269  |   -0.19 1740 |   -0.85 2438 |   -0.15 1506 |  Hofstra
2148  Taryn Bond                =  -1.04      172  |   -1.15 2549 |   +0.12 1504 |  -11.14 2404 |  Hawaii
2149  Dagny Slomack             =  -1.04      192  |   -0.31 1863 |   -0.73 2320 |   +2.64 1264 |  UMBC
2150  T'yana Todd               =  -1.04      298  |   +0.28 1319 |   -1.32 2758 |   +0.72 1435 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Gloria Tony               =  -1.04      274  |   -0.98 2404 |   -0.06 1682 |   -5.06 1965 |  UNC Greensboro
2152  Joi Williams              =  -1.04      381  |   -0.15 1704 |   -0.90 2490 |   -6.48 2070 |  App State
2153  Sophia Pearl              =  -1.04      404  |   +0.11 1457 |   -1.15 2662 |   +4.67 1105 |  Furman
2154  Kayla Washington          =  -1.05      142  |   +0.46 1191 |   -1.50 2846 |  -12.32 2470 |  Longwood
2155  Cam Ward                  =  -1.05      279  |   +0.52 1143 |   -1.57 2871 |   -7.58 2156 |  Jacksonville St.
2156  Tatiana Collazo           =  -1.05      186  |   -1.68 2843 |   +0.63 1026 |   -4.78 1941 |  UTEP
2157  Ophir Weintraub           =  -1.05      198  |   -1.87 2941 |   +0.82  865 |  -15.82 2637 |  FDU
2158  Jazlyn Powell             =  -1.05      147  |   -0.68 2189 |   -0.37 1979 |  -12.11 2462 |  Lindenwood
2159  Khloe Lemon               =  -1.05      280  |   -0.65 2165 |   -0.40 2014 |   +2.66 1260 |  High Point
2160  Ta'Niyah Davis            =  -1.06      152  |   +0.06 1510 |   -1.11 2637 |   -7.17 2123 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Eve Blagrove              =  -1.06      237  |   -0.30 1858 |   -0.76 2347 |  -10.87 2374 |  San Jose St.
2162  Kateri Poole              =  -1.06      217  |   -0.72 2215 |   -0.35 1947 |   +7.17  891 |  Arkansas
2163  Kennedy Herrig            =  -1.06      137  |   -0.10 1663 |   -0.96 2528 |  -12.88 2503 |  Western Ill.
2164  Leah West                 =  -1.07      104  |   +0.48 1171 |   -1.55 2861 |  -17.01 2695 |  Belmont
2165  Lisa Thompson             =  -1.07      212  |   -0.28 1838 |   -0.79 2381 |  -16.51 2672 |  Utah St.
2166  Tegan Young               =  -1.07      181  |   -0.85 2318 |   -0.22 1844 |   -7.78 2178 |  UC Davis
2167  Kaylani Polk              =  -1.07      195  |   -0.26 1811 |   -0.81 2397 |  -15.97 2650 |  UC Riverside
2168  Karis Thomas              =  -1.07      296  |   -0.36 1909 |   -0.71 2302 |   -2.66 1739 |  Purdue Fort Wayne
2169  Ella Kreuzer              =  -1.07      254  |   -0.18 1735 |   -0.89 2483 |   -5.95 2031 |  Bucknell
2170  Zoey Rixter               =  -1.08      231  |   -1.33 2646 |   +0.25 1369 |   -6.08 2041 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Erica King                =  -1.08      285  |   -0.65 2163 |   -0.43 2046 |   -6.00 2035 |  Youngstown St.
2172  Aaryn Battle              =  -1.08      279  |   -1.72 2869 |   +0.64 1011 |   -6.41 2069 |  Hampton
2173  Kailey Starks             =  -1.08      297  |   -0.15 1706 |   -0.93 2513 |   -3.97 1858 |  Western Mich.
2174  Erica Hall                =  -1.08      296  |   +0.56 1120 |   -1.64 2895 |   -9.97 2303 |  Mercyhurst
2175  Sanyiah Littlejohn        =  -1.08      141  |   -0.24 1791 |   -0.84 2426 |  -11.31 2414 |  Delaware
2176  Olivia McGhee             =  -1.08      200  |   -0.81 2292 |   -0.27 1886 |   +3.84 1160 |  Virginia
2177  Aminata Sowe              =  -1.08      346  |   -0.59 2119 |   -0.49 2107 |   -4.45 1907 |  Louisiana
2178  Rylee Bess                =  -1.08      351  |   -1.70 2854 |   +0.61 1038 |   +2.93 1234 |  High Point
2179  Jakyra Jackson            =  -1.08      308  |   -0.04 1603 |   -1.04 2592 |  -14.12 2562 |  Ark.-Pine Bluff
2180  Akilah Shelton            =  -1.08      301  |   -1.60 2795 |   +0.52 1106 |   -6.30 2061 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Anna McCarn               =  -1.09      193  |   -1.47 2732 |   +0.38 1220 |  -12.37 2473 |  Lindenwood
2182  Molly Mescall             =  -1.09      181  |   -2.01 2998 |   +0.92  789 |   -7.69 2171 |  Canisius
2183  Cire Worley               =  -1.09      418  |   -0.75 2239 |   -0.34 1943 |  -18.13 2740 |  Norfolk St.
2184  Shyla Montgomery          =  -1.09      434  |   -1.13 2536 |   +0.04 1588 |   -4.16 1876 |  UAlbany
2185  Jesstynie Scott           =  -1.10      308  |   -0.82 2303 |   -0.27 1884 |   -7.35 2137 |  Longwood
2186  Olivia Flynn              =  -1.10      253  |   +0.01 1547 |   -1.11 2634 |   -6.92 2104 |  IU Indy
2187  Helena Keane              =  -1.10      142  |   -1.09 2498 |   -0.01 1634 |   -0.20 1514 |  Yale
2188  Nika Lokica               =  -1.10      399  |   +0.60 1092 |   -1.70 2921 |   -2.30 1703 |  Purdue Fort Wayne
2189  Aniya Palmer              =  -1.11      165  |   -1.78 2901 |   +0.68  989 |  -16.41 2670 |  Alabama A&M
2190  Justus Fitzgerald         =  -1.11      125  |   -1.12 2521 |   +0.01 1614 |   -9.28 2262 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Brooklyn Fely             =  -1.11      336  |   -0.11 1671 |   -1.00 2559 |   -5.72 2016 |  Southern Utah
2192  Taliah Martin             =  -1.11      132  |   -0.38 1932 |   -0.73 2323 |  -13.20 2517 |  Troy
2193  Alena Fusetti             =  -1.12      240  |   -0.56 2092 |   -0.56 2164 |   -8.30 2214 |  Mercyhurst
2194  Shanaii Gamble            =  -1.12      320  |   -0.83 2304 |   -0.29 1903 |  -20.46 2845 |  Coppin St.
2195  Ashari Cassell            =  -1.12      224  |   -0.66 2172 |   -0.46 2080 |   -6.81 2094 |  Cal St. Fullerton
2196  Jasmine Mckay             =  -1.12      280  |   -0.79 2279 |   -0.33 1934 |  -12.97 2506 |  New Haven
2197  Giselle Eke               =  -1.12      135  |   -0.43 1971 |   -0.69 2286 |  -13.14 2512 |  West Florida
2198  Petra Bozan               =  -1.12      370  |   +0.08 1493 |   -1.20 2691 |  -14.66 2597 |  Penn St.
2199  Savanna Jones             =  -1.13      193  |   -0.64 2157 |   -0.48 2095 |   +0.90 1417 |  Seton Hall
2200  April Edwards             =  -1.13      231  |   -0.46 1988 |   -0.67 2267 |   -4.60 1922 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Rebecca Moors             =  -1.13      274  |   -0.20 1749 |   -0.93 2511 |   -8.62 2230 |  Hawaii
2202  Elise McClain             =  -1.13      107  |   -1.19 2568 |   +0.05 1569 |  -23.60 2948 |  Norfolk St.
2203  Mya Skoff                 =  -1.13      402  |   +0.13 1440 |   -1.26 2731 |   -9.57 2280 |  Omaha
2204  Kiarra McElrath           =  -1.13      315  |   -1.74 2881 |   +0.61 1040 |   -5.21 1979 |  Hampton
2205  Trinity Jones             =  -1.14      158  |   -0.02 1581 |   -1.12 2639 |   -4.49 1913 |  Cornell
2206  Faith Acker               =  -1.14      174  |   -0.24 1792 |   -0.89 2486 |   -8.57 2228 |  SFA
2207  Ni'Rah Clark              =  -1.14      168  |   -0.73 2226 |   -0.41 2021 |  -11.08 2399 |  Eastern Mich.
2208  Mya Zaccagnini            =  -1.14      224  |   +0.46 1185 |   -1.60 2884 |   -3.50 1812 |  Iona
2209  Maddie Heiss              =  -1.14      349  |   -0.18 1733 |   -0.96 2532 |  -10.17 2322 |  Wofford
2210  Jana Falsdottir           =  -1.14      310  |   -0.72 2224 |   -0.41 2027 |   -5.19 1978 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ugne Sirtautaite          =  -1.14      253  |   -0.81 2293 |   -0.33 1931 |   -2.69 1741 |  Fordham
2212  Jayda Queeley             =  -1.14      109  |   -0.71 2210 |   -0.43 2048 |   -2.46 1715 |  San Francisco
2213  Lucy Aherne               =  -1.14      162  |   -0.48 2005 |   -0.66 2260 |  -15.19 2616 |  Saint Mary's (CA)
2214  Arionna Patterson         =  -1.14      212  |   -0.19 1744 |   -0.95 2521 |   -9.15 2256 |  Louisiana
2215  Audia Young               =  -1.14      114  |   +0.02 1542 |   -1.16 2665 |   -8.96 2245 |  Charlotte
2216  Kendall Scott             =  -1.15      148  |   -0.29 1840 |   -0.86 2451 |  -15.49 2630 |  Delaware
2217  Kirstine Munk             =  -1.15      229  |   -1.23 2602 |   +0.08 1544 |  -18.48 2750 |  Portland St.
2218  Makiah Asidanya           =  -1.15      133  |   -1.14 2540 |   -0.01 1628 |   -4.06 1864 |  UC Irvine
2219  Jordan Meulemans          =  -1.15      350  |   -0.14 1702 |   -1.01 2568 |   -4.22 1884 |  Marquette
2220  Na-kyah Williams          =  -1.15      254  |   -1.40 2689 |   +0.25 1368 |  -14.20 2566 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Deena Holmes              =  -1.15      110  |   -0.43 1964 |   -0.73 2315 |  -24.85 2993 |  Southeastern La.
2222  Meja Jägerskog            =  -1.16      143  |   +0.47 1182 |   -1.62 2893 |   -1.18 1608 |  Vermont
2223  Savannah McGowan          =  -1.16      151  |   -0.43 1968 |   -0.73 2317 |   -9.22 2259 |  St. Thomas (MN)
2224  Lexi Carnegie             =  -1.16      195  |   -0.26 1807 |   -0.90 2488 |   +2.02 1316 |  Monmouth
2225  Nadia Bernard             =  -1.16      174  |   -0.77 2257 |   -0.39 2001 |   -8.50 2224 |  CSUN
2226  Kira-May Filemu           =  -1.16      251  |   -0.63 2147 |   -0.53 2148 |   -7.21 2125 |  CSUN
2227  Madison Hall              =  -1.16      104  |   +0.03 1536 |   -1.19 2685 |   -7.66 2169 |  Vermont
2228  Lara Langermann           =  -1.16      451  |   -0.60 2131 |   -0.56 2165 |   -4.30 1893 |  UAlbany
2229  Skyler Walker             =  -1.17      210  |   -1.02 2439 |   -0.15 1767 |  -19.72 2821 |  Stonehill
2230  Bria Watkins              =  -1.17      323  |   -0.68 2193 |   -0.48 2097 |   +1.24 1386 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Amina Traore              =  -1.18      336  |   -0.54 2073 |   -0.64 2232 |   -1.14 1605 |  Marquette
2232  Samaria Taylor            =  -1.18      116  |   -1.04 2459 |   -0.13 1755 |  -28.97 3086 |  Morehead St.
2233  Hannah Griffin            =  -1.18      377  |   -0.42 1959 |   -0.76 2350 |   -6.78 2091 |  Holy Cross
2234  Chrishawn Coleman         =  -1.18      355  |   -0.50 2029 |   -0.68 2271 |   -9.95 2300 |  Kansas City
2235  Kaylen Reed               =  -1.18      358  |   -0.05 1611 |   -1.13 2648 |   -8.52 2227 |  Western Ill.
2236  Maya Robinson             =  -1.19      112  |   -0.92 2363 |   -0.27 1883 |  -13.00 2507 |  Winthrop
2237  JoJo Nworie               =  -1.19      232  |   -0.80 2287 |   -0.39 1996 |  -10.29 2332 |  Pacific
2238  Tatum Brown               =  -1.19      223  |   +0.02 1544 |   -1.21 2693 |   -9.15 2255 |  Jacksonville
2239  Keshia Vitalicio          =  -1.19      113  |   -0.48 2010 |   -0.72 2304 |   -7.20 2124 |  Lehigh
2240  Nevaeh Lucious            =  -1.19      233  |   -1.24 2609 |   +0.04 1579 |   -0.74 1559 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Faith Walker              =  -1.20      200  |   -0.20 1750 |   -1.00 2557 |   -9.00 2248 |  Ball St.
2242  Camiah Muldrow            =  -1.20      128  |   +0.47 1181 |   -1.67 2911 |  -10.94 2384 |  App State
2243  Kaylyn Lelie              =  -1.20      156  |   -1.14 2542 |   -0.06 1681 |  -23.61 2950 |  Bellarmine
2244  Norah Moo                 =  -1.20      289  |   -0.48 2014 |   -0.72 2307 |   -6.32 2064 |  UNLV
2245  Clara Koulibaly           =  -1.20      146  |   -0.70 2201 |   -0.51 2119 |   -5.77 2023 |  Wichita St.
2246  Chloe Parker              =  -1.20      173  |   -0.79 2284 |   -0.41 2020 |   -4.21 1883 |  Air Force
2247  Rose Azmoudeh             =  -1.21      298  |   -0.21 1760 |   -1.00 2556 |   -7.51 2149 |  Boston U.
2248  Lilly Thomas              =  -1.21      318  |   +1.53  543 |   -2.73 3155 |  -10.18 2323 |  Quinnipiac
2249  Lauren Gerken             =  -1.21      404  |   -0.04 1599 |   -1.17 2672 |   -1.93 1670 |  Bowling Green
2250  Asia Patin                =  -1.21      147  |   -1.85 2933 |   +0.64 1014 |   -7.13 2119 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Amber Scalia              =  -1.21      238  |   -0.72 2221 |   -0.49 2104 |   +2.17 1304 |  Miami (OH)
2252  Breah Franks              =  -1.21      130  |   -0.88 2341 |   -0.33 1933 |  -11.26 2412 |  Queens (NC)
2253  Alyssa Bartlett           =  -1.21      182  |   -1.45 2720 |   +0.24 1380 |   -3.83 1843 |  South Dakota
2254  Jada Mills                =  -1.21      179  |   -1.46 2729 |   +0.25 1367 |  -17.06 2700 |  Saint Peter's
2255  Dahni Suggs               =  -1.21      153  |   -1.59 2790 |   +0.37 1237 |  -20.34 2839 |  Norfolk St.
2256  Keira Hudson              =  -1.22      236  |   -1.50 2749 |   +0.28 1326 |   -2.10 1687 |  USC Upstate
2257  Justine Henry             =  -1.22      442  |   -0.43 1973 |   -0.78 2377 |   -5.32 1989 |  Marist
2258  Elle Blatchford           =  -1.23      284  |   -0.44 1977 |   -0.79 2382 |   -7.62 2162 |  North Florida
2259  Zahra King                =  -1.23      344  |   -1.36 2664 |   +0.12 1493 |   +2.39 1284 |  SMU
2260  Aikaterini Sotiria Yfanto =  -1.23      108  |   -1.05 2466 |   -0.19 1811 |  -24.75 2988 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Nikola Zdenkova           =  -1.23      156  |   -0.69 2197 |   -0.55 2158 |  -16.01 2652 |  Saint Peter's
2262  Emory Klatt               =  -1.24      282  |   +0.31 1295 |   -1.56 2865 |  -16.71 2681 |  Kent St.
2263  Vanessa Sepulveda         =  -1.24      210  |   -0.76 2251 |   -0.48 2096 |  -10.10 2316 |  Old Dominion
2264  Kaila Francis             =  -1.25      139  |   -1.60 2794 |   +0.35 1259 |  -11.91 2452 |  Colgate
2265  Meg Lucas                 =  -1.25      403  |   -0.24 1783 |   -1.01 2572 |   -8.25 2212 |  Buffalo
2266  Monica Williams           =  -1.25      231  |   -1.90 2951 |   +0.65 1007 |   -5.96 2033 |  Ohio
2267  Nevaeh Williams           =  -1.25      190  |   -1.43 2713 |   +0.18 1444 |  -20.88 2861 |  Central Mich.
2268  Kodee Williams-Sefo       =  -1.25      162  |   -1.17 2559 |   -0.08 1710 |   -2.02 1681 |  Xavier
2269  Alanah Pooler             =  -1.25      249  |   -1.13 2532 |   -0.13 1748 |  -13.23 2521 |  Alabama St.
2270  Janna Vogelaar            =  -1.26      332  |   -0.42 1956 |   -0.84 2423 |   -9.08 2252 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Olivia Grgicevich Lassey  =  -1.26      334  |   -0.23 1776 |   -1.03 2584 |   -6.67 2084 |  Manhattan
2272  Meghan Murray             =  -1.26      259  |   +0.94  836 |   -2.20 3071 |   -2.77 1745 |  Robert Morris
2273  Kayla Lee                 =  -1.26      146  |   -0.48 2015 |   -0.78 2373 |  -10.67 2358 |  Bethune-Cookman
2274  Molly O'Riordan           =  -1.26      317  |   -0.88 2339 |   -0.39 1993 |   +1.08 1404 |  Dayton
2275  Kelian Cedano             =  -1.27      253  |   -0.37 1925 |   -0.89 2482 |   -3.18 1782 |  Hofstra
2276  Jamiria Jones             =  -1.27      341  |   -1.15 2546 |   -0.12 1742 |   -4.79 1942 |  Ga. Southern
2277  Yonta Vaughn              =  -1.27      310  |   -0.38 1931 |   -0.89 2478 |  -27.95 3068 |  Morgan St.
2278  Tabi Clark                =  -1.27      167  |   -1.64 2815 |   +0.37 1241 |   -5.22 1980 |  Utah Valley
2279  Sydne Tolbert             =  -1.27      383  |   -0.09 1646 |   -1.18 2677 |   -1.63 1646 |  West Ga.
2280  Rylie Whitehair           =  -1.27      151  |   +0.03 1535 |   -1.30 2749 |  -18.26 2743 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Maddie Vejsicky           =  -1.27      307  |   +0.09 1478 |   -1.36 2780 |  -10.97 2389 |  Valparaiso
2282  Anna Hamilton             =  -1.27      317  |   -0.66 2173 |   -0.62 2217 |  -20.89 2862 |  Northern Ky.
2283  Madison Davis             =  -1.27      307  |   -0.13 1688 |   -1.15 2657 |   -7.75 2176 |  Western Ill.
2284  Madison Austin            =  -1.28      151  |   -0.28 1831 |   -1.00 2560 |   -0.54 1543 |  Illinois St.
2285  Diana Szakolczi           =  -1.28      262  |   -0.53 2059 |   -0.75 2339 |  -19.79 2824 |  Southeastern La.
2286  Nykira Arrington          =  -1.28      160  |   -1.12 2527 |   -0.16 1777 |  -10.81 2366 |  Queens (NC)
2287  Sravya Janapati           =  -1.28      154  |   -0.38 1934 |   -0.90 2489 |   -7.34 2136 |  Brown
2288  Zaniyah Williams          =  -1.28      128  |   -0.46 1995 |   -0.82 2404 |   -2.30 1704 |  Auburn
2289  Elauni Bennett            =  -1.28      326  |   -0.27 1825 |   -1.01 2575 |  -10.53 2349 |  Kansas City
2290  Reagan Sipla              =  -1.28      341  |   -0.65 2158 |   -0.64 2233 |   -7.74 2173 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Alex Covill               =  -1.28      267  |   -0.50 2030 |   -0.78 2372 |   -7.67 2170 |  Washington St.
2292  Erica Finney              =  -1.28      224  |   +1.06  770 |   -2.34 3102 |   -1.94 1672 |  LMU (CA)
2293  Elizabeth Johnson         =  -1.28      204  |   -1.53 2772 |   +0.25 1370 |  -14.60 2591 |  CSU Bakersfield
2294  Fabiana Poindujour        =  -1.28      300  |   -0.90 2353 |   -0.38 1990 |  -10.13 2319 |  LIU
2295  Zamyra Goode              =  -1.29      130  |   -0.44 1976 |   -0.85 2437 |   -6.58 2078 |  North Ala.
2296  Clarke Jackson            =  -1.29      275  |   -0.84 2311 |   -0.45 2070 |   -7.05 2110 |  Cornell
2297  Jasmine Jordan            =  -1.30      129  |   -0.47 2000 |   -0.83 2416 |   -8.04 2200 |  Arkansas St.
2298  Amani Williams            =  -1.30      128  |   -1.18 2565 |   -0.12 1743 |  -16.19 2662 |  ULM
2299  Ava Thomas                =  -1.30      263  |   +0.12 1448 |   -1.42 2799 |   -9.33 2267 |  Quinnipiac
2300  Ify Nwaobi                =  -1.30      271  |   -1.13 2530 |   -0.18 1796 |   -8.04 2199 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tuana Coskun              =  -1.30      331  |   -1.03 2448 |   -0.27 1887 |   -2.46 1716 |  East Carolina
2302  Asa Wolfram               =  -1.30      177  |   -0.76 2245 |   -0.55 2159 |   -4.08 1868 |  Idaho St.
2303  Sophie Elzina René        =  -1.31      104  |   -0.55 2081 |   -0.76 2354 |  -13.89 2547 |  Binghamton
2304  Audrey Shields            =  -1.31      153  |   -0.54 2067 |   -0.77 2367 |  -10.02 2306 |  Providence
2305  Amerie Flowers            =  -1.32      263  |   -0.54 2070 |   -0.78 2371 |   -9.33 2265 |  Indiana St.
2306  Ar'Jayla Elder            =  -1.32      127  |   -1.29 2631 |   -0.03 1657 |  -12.67 2492 |  Old Dominion
2307  Chania Price              =  -1.32      289  |   -0.86 2321 |   -0.46 2083 |   -0.93 1583 |  North Texas
2308  Mariah Knight             =  -1.32      212  |   -0.53 2066 |   -0.79 2385 |  -17.67 2721 |  Georgia St.
2309  Torri James               =  -1.33      266  |   +0.11 1461 |   -1.43 2810 |   -4.66 1932 |  Western Ky.
2310  Michaela Hodge            =  -1.33      106  |   -0.57 2097 |   -0.76 2352 |   -7.59 2160 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Paris Santacaterina       =  -1.33      192  |   -1.78 2904 |   +0.46 1150 |   -7.74 2174 |  Central Ark.
2312  Carla Baguda              =  -1.33      150  |   -1.19 2575 |   -0.14 1762 |  -14.40 2575 |  Samford
2313  Autumn Simon              =  -1.33      133  |   -1.72 2868 |   +0.39 1214 |  -25.37 3005 |  Delaware St.
2314  Alejandra Rioja           =  -1.33      202  |   +0.43 1212 |   -1.76 2938 |  -19.64 2816 |  Niagara
2315  Norah Clark               =  -1.33      331  |   -0.90 2355 |   -0.43 2045 |  -15.13 2614 |  Wyoming
2316  Amany Lopez               =  -1.34      167  |   -2.07 3019 |   +0.73  937 |  -15.22 2618 |  UNC Asheville
2317  Presly Samz               =  -1.34      188  |   -1.35 2660 |   +0.01 1608 |  -14.46 2579 |  Lipscomb
2318  Maraja Pass               =  -1.34      190  |   -0.16 1714 |   -1.18 2680 |  -11.70 2443 |  N.C. A&T
2319  Tyja Beans                =  -1.36      168  |   -0.08 1638 |   -1.28 2739 |  -13.88 2546 |  Col. of Charleston
2320  Mani Piljevic             =  -1.36      293  |   -0.02 1583 |   -1.34 2768 |   -4.64 1925 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Kailah Correa             =  -1.36      143  |   -1.48 2737 |   +0.12 1499 |   -1.64 1648 |  Monmouth
2322  Angela Mirkovic           =  -1.36      103  |   -0.02 1578 |   -1.35 2769 |  -21.82 2890 |  UT Martin
2323  Josefine Enander          =  -1.37      258  |   -0.93 2374 |   -0.44 2055 |   -6.91 2103 |  McNeese
2324  Tiauna King               =  -1.37      264  |   -0.52 2055 |   -0.84 2431 |   -7.90 2189 |  Troy
2325  Makayla Roberson          =  -1.37      331  |   -0.04 1608 |   -1.32 2759 |   -9.92 2297 |  Samford
2326  Monica Marsh              =  -1.37      104  |   -0.49 2018 |   -0.88 2471 |  -12.65 2488 |  Arkansas St.
2327  Jasmine Perry             =  -1.37      272  |   +0.24 1354 |   -1.61 2888 |  -10.87 2375 |  Loyola Chicago
2328  Madison Watts             =  -1.37      293  |   -0.60 2127 |   -0.78 2369 |  -17.73 2724 |  Northern Ariz.
2329  Tasha Chudy               =  -1.37      184  |   +0.45 1195 |   -1.83 2966 |  -16.77 2685 |  Lafayette
2330  Zia-Daye Anderson         =  -1.38      366  |   +0.42 1217 |   -1.80 2955 |   +0.12 1488 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Mylee Guinn               =  -1.38      145  |   -1.50 2752 |   +0.12 1494 |   +7.00  915 |  Rice
2332  Klea Kaci                 =  -1.38      167  |   -0.95 2388 |   -0.42 2035 |   -4.60 1923 |  Wichita St.
2333  Lexi Castator             =  -1.38      267  |   -0.43 1972 |   -0.95 2518 |   -1.28 1618 |  USC Upstate
2334  Mayla Ham                 =  -1.38      112  |   -0.52 2056 |   -0.85 2447 |   -7.79 2180 |  Bethune-Cookman
2335  Tracey Bershers           =  -1.38      254  |   +0.10 1472 |   -1.48 2837 |  -14.01 2553 |  Kennesaw St.
2336  Kennedy Moore             =  -1.38      156  |   -0.42 1955 |   -0.96 2535 |  -14.65 2595 |  Montana
2337  Madison Ruff              =  -1.38      314  |   -1.41 2699 |   +0.03 1596 |   -7.83 2185 |  Winthrop
2338  Megan Rullo               =  -1.39      126  |   -0.77 2262 |   -0.62 2220 |   -2.65 1735 |  Drexel
2339  Karsen Marshall           =  -1.39      239  |   -1.76 2896 |   +0.37 1242 |   -5.07 1968 |  Indiana St.
2340  Angela Le Faou            =  -1.39      250  |   -0.66 2171 |   -0.73 2324 |  -11.82 2450 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Alena Cofield             =  -1.39      163  |   -0.51 2041 |   -0.88 2470 |   -3.77 1836 |  Rider
2342  Milly Sharp               =  -1.39      169  |   -0.74 2235 |   -0.65 2245 |   -0.95 1584 |  Boise St.
2343  Katie Duncan              =  -1.39      227  |   +0.16 1408 |   -1.56 2866 |   -9.44 2272 |  New Mexico
2344  Siena Guttadauro          =  -1.39      215  |   +0.64 1054 |   -2.04 3024 |   -6.50 2071 |  Weber St.
2345  Laura Martinez            =  -1.40      272  |   +0.24 1348 |   -1.64 2896 |  -12.66 2489 |  McNeese
2346  Saoirse Smart             =  -1.40      138  |   -0.70 2202 |   -0.70 2295 |  -19.10 2788 |  Presbyterian
2347  Violet McNece             =  -1.40      338  |   -1.15 2550 |   -0.25 1874 |  -10.06 2311 |  Lindenwood
2348  Keke Butler               =  -1.41      237  |   -1.06 2474 |   -0.34 1944 |   -7.09 2115 |  Fla. Atlantic
2349  Maia Rhay                 =  -1.41      148  |   -0.77 2259 |   -0.64 2238 |  -11.37 2420 |  Utah Tech
2350  Zyriah Price              =  -1.41      158  |   -0.55 2084 |   -0.86 2454 |  -10.81 2368 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Lauren Wright             =  -1.42      196  |   -1.03 2455 |   -0.38 1988 |  -10.98 2390 |  American
2352  Devyn Quigley             =  -1.42      424  |   +0.38 1254 |   -1.80 2954 |  -15.92 2646 |  Penn St.
2353  Megan Campbell            =  -1.42      194  |   +1.34  638 |   -2.75 3158 |  -16.94 2691 |  Wright St.
2354  Savannah Robinson-Holmes  =  -1.42      184  |   -1.52 2769 |   +0.10 1521 |   -6.04 2038 |  UNC Greensboro
2355  Kendall Eddy              =  -1.42      370  |   -0.68 2183 |   -0.74 2332 |   -6.93 2105 |  Holy Cross
2356  Noelia Mourino            =  -1.42      167  |   -1.19 2570 |   -0.24 1862 |   -1.98 1678 |  San Francisco
2357  Cici Hernandez            =  -1.43      336  |   -0.09 1650 |   -1.33 2763 |   -7.69 2172 |  Mercyhurst
2358  Lexi Primus               =  -1.43      305  |   -0.40 1943 |   -1.03 2583 |  -13.35 2523 |  Lipscomb
2359  Ellie Taylor              =  -1.43      190  |   -0.31 1862 |   -1.12 2642 |  -14.52 2582 |  Utah Tech
2360  Finley van Bree           =  -1.43      187  |   -1.13 2531 |   -0.31 1915 |   +0.19 1478 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Jessica Borders           =  -1.44      102  |   -0.65 2159 |   -0.79 2383 |  -21.20 2868 |  UTRGV
2362  Kimora Smith              =  -1.44      129  |   -1.11 2515 |   -0.33 1927 |  -15.90 2644 |  South Carolina St.
2363  Jordanna Schrecker        =  -1.44      270  |   -1.89 2947 |   +0.45 1156 |   -9.26 2261 |  Sacred Heart
2364  Riley Stack               =  -1.44      355  |   +1.08  761 |   -2.52 3127 |   -8.11 2204 |  Old Dominion
2365  Shelcie LeBlanc           =  -1.44      208  |   -0.76 2250 |   -0.68 2277 |   -4.50 1914 |  Nicholls
2366  Camryn O'Neil             =  -1.44      249  |   -1.08 2493 |   -0.36 1961 |  -18.71 2768 |  Jackson St.
2367  Jalyn Brown               =  -1.45      273  |   -0.10 1654 |   -1.35 2773 |   -4.10 1870 |  UT Arlington
2368  Hana Abdel Aal            =  -1.45      226  |   -0.61 2136 |   -0.84 2422 |  -22.60 2920 |  Bellarmine
2369  Isis Johnson-Musah        =  -1.45      220  |   -1.13 2538 |   -0.32 1922 |   -5.52 2003 |  Charlotte
2370  Evelyn Freeman            =  -1.45      175  |   -0.29 1853 |   -1.16 2666 |  -10.77 2363 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Lexi Blue                 =  -1.45      304  |   -0.60 2130 |   -0.85 2445 |   +1.05 1406 |  Northwestern
2372  Kiyah Lewis               =  -1.46      168  |   -0.16 1719 |   -1.29 2747 |   -7.47 2145 |  Ga. Southern
2373  Liz Murphy                =  -1.46      140  |   -0.46 1989 |   -1.00 2564 |   -7.87 2187 |  UT Arlington
2374  Desi Taylor               =  -1.46      248  |   -0.94 2379 |   -0.53 2141 |  -19.72 2820 |  UMES
2375  Kyara Champagne           =  -1.46      249  |   +0.40 1232 |   -1.86 2982 |  -22.42 2912 |  Chicago St.
2376  Kali Fortson              =  -1.47      115  |   -2.76 3148 |   +1.29  535 |  -12.54 2484 |  Bradley
2377  Voldie Basana             =  -1.47      156  |   -1.46 2726 |   -0.01 1636 |  -12.22 2467 |  Providence
2378  Sarah Baker               =  -1.47      223  |   -1.14 2541 |   -0.33 1929 |   -7.59 2159 |  Youngstown St.
2379  Anna Bassett              =  -1.47      225  |   -1.30 2633 |   -0.18 1801 |   -6.30 2062 |  UC Davis
2380  Isa Grant                 =  -1.48      143  |   +0.42 1219 |   -1.89 2988 |  -14.80 2604 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Courtney Smith            =  -1.48      210  |   -0.41 1946 |   -1.07 2611 |  -18.73 2771 |  Morehead St.
2382  Aysia Hinton              =  -1.48      361  |   -0.51 2042 |   -0.96 2533 |  -18.48 2751 |  N.C. Central
2383  Paula Pique               =  -1.48      431  |   -0.87 2333 |   -0.60 2207 |   -2.38 1708 |  Cleveland St.
2384  Elise Hill                =  -1.48      208  |   -1.95 2968 |   +0.47 1141 |   -1.95 1674 |  SMU
2385  Tali Fa'i                 =  -1.48      132  |   -1.37 2672 |   -0.10 1730 |   -2.78 1747 |  Sacramento St.
2386  Carly Sweazie             =  -1.48      136  |   -0.58 2104 |   -0.90 2497 |   -6.31 2063 |  NJIT
2387  Molly Driscoll            =  -1.48      293  |   -0.73 2228 |   -0.75 2341 |  -11.11 2401 |  American
2388  Cherish Haywood           =  -1.48      272  |   -1.40 2687 |   -0.08 1712 |  -10.09 2315 |  Radford
2389  Anna Becker               =  -1.48      376  |   -0.95 2385 |   -0.53 2146 |   -4.99 1959 |  Drake
2390  Brenna Rucker             =  -1.48      370  |   -1.57 2784 |   +0.09 1535 |  -10.35 2339 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Macy Wike                 =  -1.48      131  |   +0.31 1304 |   -1.79 2952 |   -4.94 1955 |  USC Upstate
2392  Anilys Rolon              =  -1.49      258  |   -1.10 2505 |   -0.39 2002 |   -9.95 2301 |  Col. of Charleston
2393  Takeira Ramey             =  -1.49      187  |   -1.64 2819 |   +0.15 1461 |  -11.95 2455 |  Loyola Maryland
2394  Summer Faleafa            =  -1.49      305  |   -1.42 2708 |   -0.07 1697 |  -11.66 2439 |  ULM
2395  Lana Korićanac            =  -1.50      165  |   -1.13 2535 |   -0.36 1965 |  -16.58 2674 |  Eastern Ill.
2396  Ebbony Wilson             =  -1.50      141  |   +0.23 1361 |   -1.73 2930 |   -3.97 1859 |  UNCW
2397  Constanza Aravena         =  -1.50      217  |   -1.42 2704 |   -0.08 1704 |  -11.33 2416 |  Valparaiso
2398  Frances Anyakudo          =  -1.50      118  |   -0.92 2368 |   -0.57 2176 |  -36.53 3158 |  Alcorn
2399  Tianna Knighton           =  -1.50      134  |   -0.03 1586 |   -1.47 2833 |  -24.77 2990 |  Northern Ariz.
2400  Kaylin Jackson            =  -1.50      205  |   -1.83 2922 |   +0.33 1278 |   -0.98 1588 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Shiloh Kalenga            =  -1.50      287  |   +0.16 1413 |   -1.66 2907 |  -11.99 2458 |  Kansas City
2402  Kamryn Grant              =  -1.50      258  |   -1.05 2471 |   -0.45 2066 |  -16.93 2690 |  Florida A&M
2403  Aubrey Cook               =  -1.50      113  |   -1.70 2856 |   +0.19 1424 |  -19.35 2803 |  Utah Tech
2404  Payton Montgomery         =  -1.51      108  |   -0.65 2168 |   -0.86 2455 |  -10.87 2376 |  Pacific
2405  Allison Schwertner        =  -1.51      274  |   -0.79 2280 |   -0.72 2309 |   -7.99 2192 |  Boston U.
2406  Claudia Crespo Sanchez    =  -1.51      161  |   -1.15 2544 |   -0.37 1969 |  -25.43 3008 |  Merrimack
2407  Katie Criswell            =  -1.52      226  |   -0.77 2253 |   -0.75 2338 |  -11.98 2456 |  Belmont
2408  Kendall Mosley            =  -1.52      116  |   -1.38 2681 |   -0.13 1751 |   -7.63 2165 |  North Texas
2409  Riley Milausnic           =  -1.52      116  |   -1.63 2810 |   +0.11 1510 |  -18.38 2745 |  UNC Asheville
2410  Mildred Dibua             =  -1.52      310  |   -1.19 2578 |   -0.33 1936 |   -2.50 1721 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Shaine Parker             =  -1.53      216  |   -1.96 2973 |   +0.44 1173 |  -20.47 2846 |  Southeastern La.
2412  Olivia Young              =  -1.53      407  |   -1.40 2690 |   -0.13 1752 |   -4.05 1863 |  Brown
2413  Gia Powell                =  -1.53      312  |   -1.26 2618 |   -0.28 1892 |   -5.37 1994 |  Brown
2414  Avery Knapp               =  -1.54      145  |   -1.07 2480 |   -0.47 2090 |  -22.07 2901 |  Cal Poly
2415  Eszter Turi               =  -1.54      145  |   -0.58 2107 |   -0.96 2530 |  -25.03 2997 |  Saint Peter's
2416  Sophi Hutchison           =  -1.54      142  |   -1.67 2839 |   +0.13 1485 |  -10.28 2331 |  La Salle
2417  Comari Mitchell           =  -1.54      175  |   -2.14 3034 |   +0.59 1052 |   -2.66 1738 |  Hofstra
2418  Jessica Woods             =  -1.54      410  |   -0.59 2117 |   -0.96 2525 |  -15.84 2639 |  Campbell
2419  Senoj Jones               =  -1.54      342  |   -1.27 2622 |   -0.28 1894 |  -17.85 2729 |  Little Rock
2420  Mia Nicastro              =  -1.54      331  |   -0.36 1910 |   -1.18 2683 |   -9.00 2247 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Millie Perry              =  -1.54      175  |   +0.16 1407 |   -1.71 2925 |   -3.75 1830 |  Rider
2422  Skyla Mastronardi         =  -1.55      154  |   -0.79 2283 |   -0.75 2342 |   -3.74 1828 |  William & Mary
2423  Tea Cleante               =  -1.55      192  |   -1.93 2959 |   +0.37 1236 |   +5.04 1078 |  Kansas St.
2424  Talia Kemp                =  -1.55      315  |   -0.99 2410 |   -0.56 2168 |  -19.34 2802 |  Little Rock
2425  Sophie Buzzard            =  -1.55      298  |   -0.34 1887 |   -1.21 2702 |   -1.19 1609 |  Seattle U
2426  Madison Ayers             =  -1.55      279  |   -0.50 2032 |   -1.05 2598 |  -16.59 2676 |  Southeast Mo. St.
2427  Zhen Verburgt             =  -1.56      282  |   -1.10 2506 |   -0.46 2072 |  -10.02 2307 |  Ball St.
2428  Hailey Jackson            =  -1.56      364  |   -0.01 1575 |   -1.54 2858 |   -0.81 1570 |  UAB
2429  Kitali Youmans            =  -1.56      158  |   -1.51 2762 |   -0.05 1678 |  -18.68 2766 |  Chicago St.
2430  Viktoria Ranisavljevic    =  -1.56      275  |   -1.03 2445 |   -0.54 2151 |   -3.02 1767 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Stephanie Utomi           =  -1.56      327  |   -1.48 2740 |   -0.08 1708 |   -7.06 2112 |  Detroit Mercy
2432  Abby Duchscherer          =  -1.56      120  |   -0.46 1998 |   -1.10 2631 |  -19.10 2790 |  North Dakota
2433  Maddie Moody              =  -1.57      248  |   -0.01 1565 |   -1.56 2868 |   -2.60 1728 |  Marshall
2434  Rachel Griffin            =  -1.57      177  |   -1.95 2967 |   +0.38 1229 |  -17.04 2699 |  Alabama St.
2435  Emma Heaney               =  -1.58      135  |   -1.55 2776 |   -0.02 1656 |  -12.48 2481 |  Lafayette
2436  Micah O'Dell              =  -1.58      399  |   -1.51 2759 |   -0.07 1692 |   -4.56 1918 |  Mercer
2437  Emma Kirby                =  -1.58      301  |   -2.05 3010 |   +0.47 1143 |   -6.89 2098 |  Sacred Heart
2438  Paris Bass                =  -1.58      155  |   -2.20 3062 |   +0.62 1033 |  -19.93 2831 |  Chicago St.
2439  Makayla Minshall          =  -1.59      241  |   -0.77 2256 |   -0.82 2406 |  -12.46 2480 |  Queens (NC)
2440  Amber Furch               =  -1.59      186  |   -0.72 2225 |   -0.86 2457 |  -18.62 2758 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Halle Dolliver            =  -1.59      361  |   -0.41 1953 |   -1.18 2679 |  -12.11 2463 |  Omaha
2442  Raimi McCrary             =  -1.59      119  |   -0.36 1906 |   -1.24 2719 |   -0.02 1499 |  Abilene Christian
2443  Marckalia Celestine       =  -1.59      181  |   -1.66 2831 |   +0.07 1560 |   -3.75 1831 |  North Ala.
2444  Mydrea Moore              =  -1.60      287  |   -1.42 2705 |   -0.18 1800 |  -14.57 2588 |  CSU Bakersfield
2445  Kimora Berry              =  -1.60      174  |   -0.92 2367 |   -0.68 2273 |  -17.76 2726 |  Niagara
2446  Alahnna Simpson           =  -1.61      259  |   -0.88 2338 |   -0.73 2319 |  -18.56 2754 |  Eastern Ill.
2447  Madison Carlton           =  -1.61      227  |   -0.22 1768 |   -1.39 2789 |   -0.18 1511 |  Houston
2448  Lena Walz                 =  -1.61      322  |   -1.47 2730 |   -0.14 1765 |   -8.52 2226 |  Mercyhurst
2449  Sophie Alexander          =  -1.61      131  |   -1.84 2928 |   +0.23 1386 |   -7.63 2163 |  Bowling Green
2450  Jasmine Matthews          =  -1.61      250  |   +0.19 1385 |   -1.81 2960 |   -5.60 2009 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Addison Klosterbuer       =  -1.62      174  |   -0.99 2415 |   -0.62 2224 |  -14.88 2608 |  North Dakota
2452  Haya Abdel Aal            =  -1.62      122  |   -1.43 2710 |   -0.19 1817 |  -28.62 3085 |  Bellarmine
2453  Emily VanTimmeren         =  -1.62      219  |   -1.21 2595 |   -0.40 2011 |   -7.13 2118 |  Western Mich.
2454  Promise Njoku             =  -1.62      189  |   -1.62 2804 |   -0.00 1626 |   -4.12 1871 |  UNCW
2455  Avril Smith               =  -1.63      305  |   -0.01 1568 |   -1.62 2892 |  -12.36 2472 |  Omaha
2456  Grace Lesko               =  -1.64      110  |   -1.71 2863 |   +0.08 1551 |  -11.84 2451 |  Coastal Carolina
2457  Teriyah McFadden          =  -1.64      314  |   -1.95 2965 |   +0.31 1296 |  -14.62 2593 |  LIU
2458  Ryann Jennings            =  -1.64      308  |   -0.09 1644 |   -1.55 2859 |   -7.27 2131 |  Lehigh
2459  Kasey Bretones            =  -1.64      352  |   -0.52 2054 |   -1.12 2638 |   -6.23 2055 |  Marist
2460  Kamryn McLaurin           =  -1.64      241  |   -1.70 2855 |   +0.05 1570 |  -18.89 2780 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Paulina Reichenauer       =  -1.65      117  |   -1.05 2465 |   -0.60 2203 |  -15.44 2627 |  Queens (NC)
2462  Jolie Bonderer            =  -1.65      210  |   -1.82 2921 |   +0.18 1446 |  -20.25 2836 |  Southeast Mo. St.
2463  Elise Jaeger              =  -1.65      324  |   -0.26 1802 |   -1.39 2792 |  -12.80 2500 |  UNI
2464  Mikaylah Manley           =  -1.65      139  |   -0.59 2118 |   -1.06 2606 |  -11.61 2437 |  Louisiana
2465  Emily Monson              =  -1.65      309  |   -0.27 1822 |   -1.38 2788 |   -8.03 2196 |  Jacksonville St.
2466  Elana Weisman             =  -1.65      331  |   -1.08 2492 |   -0.58 2180 |   -6.06 2039 |  Bucknell
2467  London Harvey             =  -1.66      212  |   -1.46 2725 |   -0.20 1824 |  -10.06 2312 |  Longwood
2468  Jovana Spasovski          =  -1.66      185  |   -1.34 2655 |   -0.31 1918 |  -10.28 2330 |  Tarleton St.
2469  Keileen Thompson-Edwards  =  -1.66      132  |   -2.01 2995 |   +0.35 1257 |  -31.25 3109 |  N.C. Central
2470  Jayla Williams            =  -1.66      162  |   -1.89 2946 |   +0.23 1389 |   -9.33 2266 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Carley Hamilton           =  -1.66      153  |   -0.31 1864 |   -1.36 2775 |  -18.85 2779 |  McNeese
2472  Carrington Davis          =  -1.66      118  |   -1.25 2614 |   -0.41 2019 |  -11.72 2444 |  UC Davis
2473  Payton Rechlicz           =  -1.66      380  |   -0.65 2169 |   -1.01 2574 |   -7.93 2190 |  Milwaukee
2474  Olivia Owens              =  -1.66      314  |   -0.79 2275 |   -0.88 2467 |   -1.69 1654 |  San Diego
2475  Taniya Lawson             =  -1.66      240  |   -1.59 2792 |   -0.07 1701 |  -32.43 3124 |  Southern U.
2476  Rhianna Battles           =  -1.67      188  |   -1.47 2731 |   -0.20 1825 |  -18.41 2747 |  Jackson St.
2477  Ally Pape                 =  -1.67      187  |   -1.41 2694 |   -0.26 1879 |  -11.07 2397 |  Cornell
2478  Kendal Brueggen           =  -1.67      233  |   -0.30 1854 |   -1.37 2784 |   -2.10 1688 |  Missouri St.
2479  Avary Brewer              =  -1.67      141  |   -1.43 2714 |   -0.24 1859 |  -15.88 2642 |  Samford
2480  Laryn Scott               =  -1.67      264  |   -0.83 2307 |   -0.84 2429 |   -5.24 1983 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Inés Monteagudo           =  -1.67      167  |   +0.11 1454 |   -1.79 2950 |  -12.00 2459 |  Boston U.
2482  Rosalie Mercille          =  -1.68      397  |   +0.08 1487 |   -1.76 2939 |  -10.25 2329 |  Loyola Chicago
2483  Roge'Ne' Hillard          =  -1.68      137  |   -1.61 2799 |   -0.07 1702 |  -18.76 2775 |  ULM
2484  Juliana Aragon            =  -1.68      345  |   +0.56 1119 |   -2.24 3080 |   -5.24 1982 |  Cal St. Fullerton
2485  Maci Rhoades              =  -1.69      172  |   -1.00 2423 |   -0.69 2281 |  -15.31 2622 |  Valparaiso
2486  Bailey Breen              =  -1.69      133  |   -1.32 2643 |   -0.37 1976 |  -21.33 2873 |  Maine
2487  Keiryn McGuff             =  -1.69      137  |   -0.79 2281 |   -0.90 2496 |   -4.14 1875 |  San Francisco
2488  Mylee Stiefel             =  -1.70      166  |   -1.15 2547 |   -0.55 2163 |  -14.93 2609 |  Western Ill.
2489  Brenae Jones-Grant        =  -1.70      261  |   -1.67 2834 |   -0.04 1666 |   -9.90 2295 |  Queens (NC)
2490  Kaylee Ward               =  -1.71      198  |   -0.28 1833 |   -1.43 2805 |  -16.52 2673 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Madison Butcher           =  -1.71      153  |   -1.49 2744 |   -0.22 1843 |  -21.02 2866 |  Cal Poly
2492  Anya George               =  -1.71      309  |   -1.80 2913 |   +0.09 1538 |  -21.53 2878 |  Coppin St.
2493  Yasmyn Palmer             =  -1.71      308  |   -0.36 1916 |   -1.35 2771 |  -15.89 2643 |  Ark.-Pine Bluff
2494  Kimora Hughes             =  -1.71      227  |   -2.04 3005 |   +0.32 1283 |  -10.13 2320 |  Troy
2495  Nia Coleman               =  -1.71      391  |   -0.35 1902 |   -1.36 2778 |   -9.85 2291 |  West Florida
2496  Destiny Macharia          =  -1.71      129  |   -0.54 2075 |   -1.17 2674 |   +5.87 1003 |  Butler
2497  Taler Thornton            =  -1.71      285  |   -1.41 2702 |   -0.30 1909 |  -18.43 2749 |  Jackson St.
2498  Audrey Chen               =  -1.72      233  |   -0.64 2155 |   -1.07 2614 |  -10.44 2344 |  Cornell
2499  Mackenzie Mori            =  -1.72      104  |   -1.23 2604 |   -0.48 2098 |  -21.80 2888 |  Maine
2500  Zeynep Ozel               =  -1.72      380  |   -0.68 2184 |   -1.04 2594 |   -7.25 2128 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Isabella Ragone           =  -1.72      158  |   -0.00 1558 |   -1.72 2929 |   +4.51 1117 |  Notre Dame
2502  Elliott Jessup            =  -1.72      185  |   -1.30 2637 |   -0.42 2036 |  -15.24 2619 |  Alabama St.
2503  Mya Cotto                 =  -1.73      336  |   -1.72 2867 |   -0.01 1642 |  -18.94 2781 |  Little Rock
2504  Alia Cordone              =  -1.73      116  |   -1.84 2927 |   +0.11 1514 |   -4.83 1946 |  New Hampshire
2505  ADENA.WEBSTER             =  -1.73      517  |   -1.19 2574 |   -0.54 2154 |   -9.71 2285 |  South Carolina St.
2506  Hayden Kaut               =  -1.73      125  |   +0.08 1486 |   -1.82 2964 |  -14.02 2554 |  Montana
2507  Eva Love                  =  -1.73      181  |   -1.46 2724 |   -0.27 1890 |   -4.94 1954 |  Air Force
2508  Allison Clarke            =  -1.73      350  |   +0.10 1475 |   -1.83 2969 |   +0.34 1465 |  LMU (CA)
2509  Irene Asensio Mañosa      =  -1.73      175  |   -0.89 2348 |   -0.85 2434 |   -9.82 2289 |  Ohio
2510  Danijela Kujovic          =  -1.73      200  |   -0.68 2188 |   -1.06 2603 |  -18.69 2767 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Nal'La Bennett            =  -1.73      324  |   -1.99 2983 |   +0.26 1361 |   -9.06 2250 |  Longwood
2512  Kendall Sneed             =  -1.74      301  |   -1.12 2524 |   -0.62 2221 |   -3.76 1833 |  East Carolina
2513  Jermesha Frierson         =  -1.74      361  |   -1.43 2709 |   -0.31 1917 |   -3.76 1832 |  Arkansas St.
2514  Lucy Hood                 =  -1.74      156  |   -0.53 2064 |   -1.21 2696 |   -3.03 1768 |  ETSU
2515  Kamrah Banks              =  -1.74      137  |   -1.51 2761 |   -0.23 1853 |  -23.06 2932 |  Penn St.
2516  Kaiya Rain Tucker         =  -1.74      421  |   -0.98 2401 |   -0.76 2361 |   -1.50 1634 |  Siena
2517  Page Greenburg            =  -1.74      175  |   -0.78 2263 |   -0.97 2542 |   -8.11 2205 |  Robert Morris
2518  Dylan Mogel               =  -1.74      108  |   -0.78 2266 |   -0.97 2541 |   -6.24 2057 |  Seattle U
2519  Maria Mejia               =  -1.75      153  |   -0.99 2411 |   -0.76 2349 |  -19.69 2819 |  UC Riverside
2520  Sidni Middleton           =  -1.75      298  |   -0.69 2198 |   -1.06 2604 |  -16.06 2656 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Jaida Redwine             =  -1.75      351  |   -2.10 3024 |   +0.35 1256 |  -16.04 2654 |  South Alabama
2522  Kyra Webb                 =  -1.76      195  |   -1.96 2972 |   +0.20 1414 |  -10.24 2327 |  Hawaii
2523  Rylie Beers               =  -1.76      143  |   -1.63 2809 |   -0.12 1747 |  -16.23 2665 |  Belmont
2524  Averie Harding            =  -1.76      180  |   -0.34 1883 |   -1.42 2803 |   -3.61 1817 |  New Hampshire
2525  Caroline Thiel            =  -1.77      109  |   -1.22 2598 |   -0.55 2161 |  -10.92 2381 |  Charlotte
2526  Teyahna Bond              =  -1.77      193  |   -0.61 2135 |   -1.16 2664 |  -14.46 2580 |  Hawaii
2527  Liv Blomkvist             =  -1.77      220  |   -1.06 2477 |   -0.71 2297 |  -17.13 2703 |  Wyoming
2528  Karen Nimo                =  -1.77      369  |   -1.26 2619 |   -0.51 2125 |  -21.06 2867 |  Coppin St.
2529  Ella Averill              =  -1.78      187  |   -1.26 2620 |   -0.51 2123 |   -5.05 1964 |  Fordham
2530  Ari Mason                 =  -1.78      194  |   -1.03 2450 |   -0.74 2333 |  -19.97 2833 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Sophia Rampulla           =  -1.78      125  |   -0.70 2203 |   -1.08 2616 |  -15.83 2638 |  Milwaukee
2532  Adlee Blacklock           =  -1.78      381  |   -0.77 2260 |   -1.01 2567 |  -10.15 2321 |  San Jose St.
2533  Ebba Zalamans             =  -1.78      231  |   -0.21 1761 |   -1.57 2873 |  -13.38 2526 |  West Florida
2534  Maddison Krug             =  -1.78      144  |   -1.09 2494 |   -0.70 2288 |  -17.75 2725 |  Lafayette
2535  Kelsey Langston           =  -1.78      265  |   -1.93 2962 |   +0.15 1465 |  -11.34 2418 |  Cornell
2536  Ava Lamonica              =  -1.78      444  |   -1.38 2678 |   -0.41 2015 |   -9.10 2254 |  Buffalo
2537  Mimi Moon                 =  -1.79      119  |   -0.91 2358 |   -0.87 2465 |  -11.12 2403 |  Cal St. Fullerton
2538  Laura Di Stefano          =  -1.79      161  |   -1.90 2954 |   +0.12 1505 |   +7.62  869 |  Tulsa
2539  Gracie Kelsey             =  -1.79      250  |   +0.55 1128 |   -2.34 3100 |   -9.59 2281 |  New Mexico
2540  Anyra Wilson              =  -1.79      367  |   -1.08 2491 |   -0.71 2303 |   -4.91 1951 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Azalia Hoover             =  -1.79      114  |   -0.58 2111 |   -1.21 2700 |  -29.37 3091 |  Grambling
2542  Charlotte Adams-Lopez     =  -1.79      355  |   -0.54 2074 |   -1.25 2723 |   -5.26 1984 |  Brown
2543  Olivia Smith              =  -1.79      376  |   -1.33 2649 |   -0.46 2084 |   -8.96 2244 |  IU Indy
2544  Jasmine Fearne            =  -1.79      199  |   -0.10 1664 |   -1.69 2918 |  -17.87 2730 |  Wright St.
2545  Nalah Smith               =  -1.80      206  |   -1.69 2848 |   -0.11 1733 |  -10.04 2309 |  Brown
2546  Teresa Kiewiet            =  -1.80      170  |   -1.63 2807 |   -0.17 1791 |  -15.17 2615 |  Lafayette
2547  Tia Bryant                =  -1.80      151  |   -1.24 2608 |   -0.56 2169 |  -29.03 3087 |  Gardner-Webb
2548  Erika Mace                =  -1.80      392  |   -0.88 2343 |   -0.92 2506 |   -9.99 2304 |  San Jose St.
2549  Jade Hamilton-Gill        =  -1.81      217  |   -0.64 2151 |   -1.17 2670 |  -24.39 2972 |  Chicago St.
2550  Teaira Kelley             =  -1.81      367  |   -0.74 2233 |   -1.07 2609 |  -13.77 2542 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Mikayla Parks             =  -1.81      292  |   -0.26 1805 |   -1.55 2862 |   +4.94 1089 |  Kansas St.
2552  Tyla Heard                =  -1.81      353  |   -1.11 2520 |   -0.70 2290 |  -11.06 2395 |  Akron
2553  Jadyn Fife                =  -1.82      204  |   -0.42 1958 |   -1.40 2793 |   -9.49 2275 |  East Texas A&M
2554  Olivia Shaughnessy        =  -1.82      181  |   -2.53 3122 |   +0.71  958 |  -10.30 2334 |  Loyola Maryland
2555  Shariah Baynes            =  -1.82      269  |   -1.30 2636 |   -0.52 2130 |   -2.17 1691 |  UMBC
2556  Lea Nadolny               =  -1.82      346  |   -2.15 3037 |   +0.32 1282 |  -13.92 2548 |  ULM
2557  Ashantay Noble            =  -1.83      235  |   -1.81 2917 |   -0.01 1640 |  -13.60 2532 |  Queens (NC)
2558  Dakota Alston             =  -1.83      157  |   -2.17 3052 |   +0.34 1270 |  -26.81 3045 |  Morgan St.
2559  Tyler Edwards             =  -1.83      226  |   -0.93 2372 |   -0.90 2498 |  -10.51 2347 |  Loyola Maryland
2560  Acacia Hayes              =  -1.84      219  |   -1.51 2760 |   -0.33 1930 |  -22.46 2915 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Hannah Wallace            =  -1.84      177  |   -1.86 2938 |   +0.02 1598 |  -10.29 2333 |  Sam Houston
2562  Leila Nunez               =  -1.84      372  |   -1.31 2642 |   -0.53 2136 |  -13.21 2518 |  LIU
2563  Alyssa Bowen              =  -1.85      143  |   -0.62 2140 |   -1.23 2713 |  -19.55 2811 |  Utah Tech
2564  Zoe Guice                 =  -1.85      240  |   -0.59 2121 |   -1.26 2728 |  -18.42 2748 |  Eastern Mich.
2565  Alli Harness              =  -1.85      132  |   -1.67 2836 |   -0.18 1806 |  -11.23 2410 |  Western Mich.
2566  Hailey Smith              =  -1.85      282  |   -1.34 2653 |   -0.51 2124 |  -12.75 2498 |  IU Indy
2567  Reneyia Pickering         =  -1.87      250  |   -0.10 1655 |   -1.77 2940 |  -13.57 2531 |  Lafayette
2568  Ana Conde                 =  -1.87      197  |   -1.10 2500 |   -0.78 2370 |  -15.96 2649 |  Denver
2569  Kayden Clark              =  -1.87      250  |   -0.78 2268 |   -1.09 2626 |  -17.36 2712 |  Le Moyne
2570  Asiah Baxter              =  -1.87      230  |   -0.92 2365 |   -0.95 2522 |   -8.17 2207 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Achol Agok                =  -1.88      322  |   -2.43 3102 |   +0.55 1082 |   -3.34 1796 |  UMass Lowell
2572  Maggie Hartwig            =  -1.88      122  |   -0.54 2069 |   -1.35 2770 |  -15.07 2613 |  South Dakota St.
2573  Amijah Price              =  -1.89      300  |   -0.45 1986 |   -1.44 2816 |   -7.82 2184 |  Louisiana
2574  Shaila Forman             =  -1.89      298  |   -0.64 2152 |   -1.26 2726 |   -9.41 2271 |  Lamar University
2575  Maddie Rice               =  -1.90      303  |   -0.04 1605 |   -1.85 2977 |   -1.71 1659 |  UMass Lowell
2576  Feryal Defne Atli         =  -1.90      264  |   +0.67 1034 |   -2.57 3134 |  -10.89 2377 |  App State
2577  MORGAN.COCHRAN            =  -1.90      184  |   -2.18 3053 |   +0.28 1333 |  -14.96 2610 |  South Carolina St.
2578  Kyaija Stewart            =  -1.90      174  |   -1.26 2617 |   -0.65 2239 |  -18.99 2786 |  Presbyterian
2579  Jada Bates                =  -1.90      257  |   -0.76 2246 |   -1.15 2656 |  -11.70 2442 |  N.C. A&T
2580  Mathis Dritz              =  -1.91      113  |   -1.13 2534 |   -0.78 2368 |  -10.62 2355 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Paige Lofing              =  -1.91      240  |   -0.06 1624 |   -1.85 2974 |  -12.69 2493 |  Montana
2582  Janette Aarnio            =  -1.91      428  |   +0.42 1220 |   -2.33 3099 |  -16.18 2661 |  UTRGV
2583  Mason Borcherding         =  -1.91      179  |   -0.46 1990 |   -1.45 2824 |   -3.13 1775 |  Boise St.
2584  Jarius Powers             =  -1.91      264  |   -1.54 2773 |   -0.38 1982 |  -11.53 2431 |  Lindenwood
2585  Lexi Salazar              =  -1.91      221  |   -0.27 1823 |   -1.65 2900 |  -11.44 2424 |  American
2586  Kaliya Perry              =  -1.92      327  |   -1.48 2736 |   -0.44 2057 |  -20.42 2842 |  UMES
2587  Sara Barhoum              =  -1.92      268  |   -0.83 2305 |   -1.09 2623 |  -20.63 2851 |  Portland St.
2588  Tyana Walker              =  -1.92      340  |   -0.71 2211 |   -1.21 2695 |   +1.50 1365 |  Elon
2589  Cece McNair               =  -1.92      182  |   -0.57 2099 |   -1.35 2772 |  -12.69 2494 |  Milwaukee
2590  Karissa Antoine           =  -1.92      301  |   -0.81 2289 |   -1.12 2640 |   -3.47 1810 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Kennedy Horton            =  -1.93      177  |   -0.71 2212 |   -1.21 2703 |  -21.96 2895 |  UT Martin
2592  Valerie Norwood           =  -1.93      135  |   -2.01 2992 |   +0.08 1547 |  -14.26 2571 |  New Mexico
2593  Kristina Rakotobe         =  -1.93      235  |   -1.56 2779 |   -0.37 1970 |   -6.99 2108 |  UNC Greensboro
2594  Yolanda Floyd             =  -1.93      269  |   -0.51 2040 |   -1.42 2802 |  -17.31 2709 |  Presbyterian
2595  Mya Alston                =  -1.94      229  |   -0.87 2327 |   -1.07 2612 |  -11.37 2421 |  Quinnipiac
2596  Kiera Neal                =  -1.94      172  |   -1.12 2526 |   -0.82 2402 |  -11.41 2423 |  Bethune-Cookman
2597  Lily Deng Lual            =  -1.94      108  |   -1.65 2822 |   -0.30 1907 |  -33.55 3135 |  Niagara
2598  Nicole Melious            =  -1.95      432  |   +1.21  689 |   -3.16 3183 |   -1.66 1649 |  Siena
2599  Lauren Walker             =  -1.95      157  |   -0.97 2399 |   -0.97 2543 |  -16.88 2687 |  UNI
2600  Susan Fahnbulleh          =  -1.95      254  |   -1.20 2586 |   -0.75 2337 |  -21.97 2896 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Audrey Bhesania           =  -1.95      212  |   -1.34 2657 |   -0.60 2205 |  -16.10 2657 |  Saint Mary's (CA)
2602  Morane Dossou             =  -1.95      281  |   +0.04 1521 |   -2.00 3011 |   -6.26 2059 |  UT Arlington
2603  Victoria Baker            =  -1.95      412  |   -0.29 1845 |   -1.66 2910 |  -11.99 2457 |  Denver
2604  Jana Nogues               =  -1.96      441  |   -1.03 2451 |   -0.92 2508 |  -10.21 2324 |  Valparaiso
2605  Cameron McNamara          =  -1.96      297  |   -1.30 2634 |   -0.66 2253 |   +1.69 1345 |  Bryant
2606  Ciona Wells               =  -1.96      199  |   -1.75 2886 |   -0.21 1835 |  -15.40 2625 |  North Dakota
2607  Grace Nelson              =  -1.96      219  |   -1.17 2557 |   -0.79 2388 |   -0.64 1551 |  Illinois St.
2608  Ana Oliveira Dias         =  -1.96      274  |   -0.84 2310 |   -1.12 2644 |  -15.59 2632 |  Georgia St.
2609  Karson Martin             =  -1.97      444  |   -0.66 2176 |   -1.31 2755 |   -6.20 2053 |  Tennessee Tech
2610  Amiyah Ferguson           =  -1.97      275  |   -2.01 2996 |   +0.04 1581 |   -6.90 2101 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Kiara Williams            =  -1.97      257  |   -1.11 2514 |   -0.86 2453 |   -9.71 2284 |  La Salle
2612  Miracle Akpotayobo        =  -1.97      111  |   -1.18 2566 |   -0.79 2391 |  -27.53 3061 |  Alabama A&M
2613  Chloe Donnell             =  -1.97      242  |   -0.98 2403 |   -0.99 2553 |  -22.12 2902 |  Northwestern St.
2614  Ayianna Johnson           =  -1.97      172  |   -0.89 2349 |   -1.08 2621 |   +2.22 1300 |  Arkansas
2615  Abigail Holtman           =  -1.97      351  |   -1.79 2906 |   -0.19 1815 |   -4.64 1926 |  Mercer
2616  Cece Bonner               =  -1.98      313  |   -0.14 1696 |   -1.84 2973 |  -13.97 2551 |  Oakland
2617  Draya Wacker              =  -1.98      111  |   -0.34 1888 |   -1.63 2894 |  -11.56 2434 |  Weber St.
2618  Madison Johnson           =  -1.98      250  |   -2.13 3028 |   +0.15 1468 |  -18.53 2752 |  CSU Bakersfield
2619  Hana Predojevic           =  -1.98      372  |   +0.26 1337 |   -2.24 3083 |  -17.52 2715 |  Campbell
2620  Maliyah Lofton            =  -1.98      287  |   -1.41 2697 |   -0.58 2179 |   -5.72 2018 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Alma Rashelbach           =  -1.99      141  |   -2.38 3093 |   +0.39 1212 |  -27.56 3063 |  Northern Ky.
2622  Finley Kennedy            =  -1.99      358  |   -1.32 2645 |   -0.66 2262 |  -11.35 2419 |  West Florida
2623  Matilde Motta             =  -1.99      201  |   -1.66 2829 |   -0.33 1938 |  -15.37 2623 |  McNeese
2624  Dianna Blake              =  -1.99      230  |   -1.74 2883 |   -0.25 1872 |  -26.25 3029 |  N.C. Central
2625  Rayne Durant              =  -2.00      332  |   -0.72 2218 |   -1.28 2742 |   -7.29 2132 |  Howard
2626  Hannah Richardson         =  -2.00      154  |   -0.31 1859 |   -1.70 2920 |  -19.20 2792 |  Lipscomb
2627  Laia Monclova             =  -2.01      412  |   -1.27 2623 |   -0.74 2326 |  -12.46 2479 |  Denver
2628  Ne'vaeh Buntley           =  -2.01      280  |   -0.64 2153 |   -1.37 2781 |  -19.52 2810 |  Jackson St.
2629  Dalayja Hurt-Floyd        =  -2.01      186  |   -2.00 2990 |   -0.01 1639 |  -36.50 3157 |  Southern U.
2630  Falon Bedke               =  -2.01      131  |   -2.72 3143 |   +0.71  960 |   -3.44 1805 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Adriana Blazquez          =  -2.01      336  |   -0.78 2267 |   -1.24 2718 |   -6.72 2087 |  SIUE
2632  Ava Stoller               =  -2.02      444  |   -1.41 2700 |   -0.61 2209 |  -17.00 2694 |  Eastern Ill.
2633  Saniah Tyler              =  -2.02      225  |   -1.94 2963 |   -0.09 1717 |  -14.41 2576 |  Lindenwood
2634  Anna Lassan               =  -2.02      147  |   -1.04 2464 |   -0.98 2546 |  -14.24 2569 |  Detroit Mercy
2635  Charlese McClendon        =  -2.02      226  |   -1.49 2748 |   -0.53 2142 |  -15.96 2648 |  Alabama St.
2636  Ava Miller                =  -2.03      120  |   -2.59 3128 |   +0.56 1076 |   -8.35 2218 |  South Dakota
2637  Breasia Coit              =  -2.03      114  |   -0.87 2335 |   -1.15 2661 |  -24.17 2967 |  Florida A&M
2638  McKayla Miller            =  -2.03      361  |   -0.96 2389 |   -1.07 2615 |  -14.18 2565 |  Lipscomb
2639  Malohni Warren            =  -2.03      189  |   -1.01 2434 |   -1.02 2581 |  -17.23 2706 |  CSU Bakersfield
2640  Deborah Orianegbena       =  -2.03      338  |   -0.13 1685 |   -1.91 2993 |  -16.98 2692 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Arlisha Boston            =  -2.04      125  |   -1.62 2805 |   -0.41 2024 |  -13.63 2534 |  Hampton
2642  Kayla Lorenz              =  -2.04      273  |   -0.91 2357 |   -1.13 2647 |  -11.79 2447 |  San Jose St.
2643  Rissi Smith               =  -2.04      116  |   -0.25 1799 |   -1.79 2949 |  -25.54 3010 |  Stonehill
2644  Kayla Stidham             =  -2.05      141  |   -1.36 2666 |   -0.69 2282 |   -6.97 2107 |  Bowling Green
2645  Ava Black                 =  -2.05      362  |   -1.37 2671 |   -0.68 2276 |  -15.91 2645 |  Penn St.
2646  Kailani Lindsey           =  -2.05      233  |   -0.76 2244 |   -1.29 2745 |   -3.77 1834 |  Eastern Ky.
2647  Lilly Amor                =  -2.05      329  |   +0.88  875 |   -2.93 3171 |   -2.43 1712 |  San Diego
2648  Aeris Macon               =  -2.06      215  |   -1.01 2426 |   -1.05 2601 |  -23.34 2939 |  Grambling
2649  Kamryn Kitchen            =  -2.06      346  |   -0.31 1868 |   -1.74 2935 |   -6.36 2066 |  Coastal Carolina
2650  NyAsia McKelvey           =  -2.06      280  |   -2.15 3043 |   +0.09 1533 |  -16.85 2686 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Ryan Oldaker              =  -2.06      261  |   -1.86 2937 |   -0.20 1831 |   -9.22 2260 |  Marist
2652  Maddie Kiper              =  -2.07      118  |   -2.19 3059 |   +0.13 1490 |  -24.50 2975 |  Kent St.
2653  Konstantina Mantziori     =  -2.07      292  |   -1.02 2441 |   -1.05 2602 |  -11.95 2454 |  Lindenwood
2654  Elle Snyder               =  -2.07      324  |   -2.21 3064 |   +0.13 1483 |  -10.69 2359 |  Quinnipiac
2655  Amaya Robinson            =  -2.08      184  |   +0.68 1022 |   -2.76 3159 |   -7.82 2183 |  Duquesne
2656  Wesleigh Fergsuon         =  -2.08      193  |   -0.51 2034 |   -1.57 2872 |  -20.49 2847 |  Mount St. Mary's
2657  Chasity Wilson            =  -2.08      204  |   -1.38 2677 |   -0.70 2293 |  -24.66 2984 |  UMES
2658  Dasia Hyams               =  -2.08      380  |   -0.75 2238 |   -1.33 2762 |  -16.14 2659 |  Houston Christian
2659  Jayden Terry              =  -2.08      332  |   +0.40 1236 |   -2.48 3119 |  -18.67 2764 |  Wright St.
2660  Maya Zilbershlag          =  -2.08      166  |   -1.12 2523 |   -0.96 2538 |   -3.78 1840 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Jenna Mishou              =  -2.08      111  |   -0.52 2048 |   -1.57 2870 |  -27.15 3054 |  Merrimack
2662  Ysabella Von Seipler      =  -2.09      182  |   -0.89 2350 |   -1.20 2689 |  -23.06 2931 |  Cal Poly
2663  Karly Fischer             =  -2.09      263  |   -1.72 2866 |   -0.37 1977 |   -9.21 2258 |  Marist
2664  Ashley Childers           =  -2.09      219  |   -0.70 2205 |   -1.39 2790 |  -11.48 2429 |  Cornell
2665  Mya Crawford              =  -2.10      315  |   -1.09 2495 |   -1.01 2571 |   -9.45 2274 |  Drake
2666  Abby Eller                =  -2.10      120  |   -1.76 2897 |   -0.34 1941 |  -21.23 2869 |  Wofford
2667  Samiya Jones              =  -2.10      179  |   -1.23 2605 |   -0.87 2461 |  -14.33 2573 |  Belmont
2668  Makylah Moore             =  -2.11      300  |   -0.13 1693 |   -1.97 3008 |  -20.43 2843 |  UMES
2669  Meioshe Mason             =  -2.11      215  |   -1.09 2497 |   -1.02 2582 |  -19.38 2805 |  Eastern Ill.
2670  Kate McGinnis             =  -2.11      211  |   -0.05 1613 |   -2.06 3034 |  -13.37 2525 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Olivia Johnson            =  -2.11      150  |   -2.41 3098 |   +0.30 1308 |  -18.73 2770 |  UNC Asheville
2672  Atreonia Garner           =  -2.12      128  |   -1.73 2873 |   -0.39 2003 |  -25.77 3016 |  Little Rock
2673  Graecyn Parahi            =  -2.12      247  |   -1.41 2695 |   -0.72 2305 |  -17.78 2727 |  UC Riverside
2674  Frode Flos van der Schans =  -2.13      146  |   -2.02 3000 |   -0.10 1729 |  -10.13 2318 |  FIU
2675  Hannah Smith              =  -2.13      341  |   -0.11 1666 |   -2.02 3017 |  -11.46 2427 |  Troy
2676  ALEX.CROUSE               =  -2.13      239  |   -1.05 2473 |   -1.08 2618 |  -10.82 2369 |  SFA
2677  Maddy Rendall             =  -2.14      133  |   -0.08 1637 |   -2.06 3032 |  -14.11 2561 |  West Florida
2678  Brooke Paquette           =  -2.14      369  |   -1.46 2728 |   -0.68 2275 |  -20.93 2863 |  Stonehill
2679  Kailee Beaudion-Foliaki   =  -2.14      216  |   -0.46 1991 |   -1.68 2917 |   -6.01 2036 |  Northeastern
2680  Haylie Adamski            =  -2.15      310  |   -1.34 2652 |   -0.81 2399 |  -14.65 2594 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Selina Gutierrez          =  -2.15      108  |   -0.50 2026 |   -1.66 2905 |  -26.89 3048 |  Jackson St.
2682  Stella Allison            =  -2.15      341  |   -2.22 3067 |   +0.07 1557 |  -18.01 2735 |  Northwestern St.
2683  Sara Menendez             =  -2.16      117  |   -0.74 2234 |   -1.42 2798 |  -25.13 3001 |  Gardner-Webb
2684  Joi Johnson               =  -2.16      167  |   -1.50 2753 |   -0.66 2252 |  -22.49 2917 |  Jackson St.
2685  Madisyn Moore-Nicholson   =  -2.16      171  |   -1.38 2676 |   -0.78 2374 |  -14.57 2589 |  American
2686  Riley Talbert             =  -2.16      352  |   -0.51 2035 |   -1.65 2902 |  -15.84 2640 |  Kennesaw St.
2687  Riley Stoker              =  -2.16      133  |   -0.19 1743 |   -1.98 3009 |  -13.81 2545 |  App State
2688  Kelyn Johnson             =  -2.16      181  |   -0.99 2408 |   -1.18 2678 |  -24.69 2986 |  Evansville
2689  Erin Edmonds              =  -2.17      327  |   -1.40 2692 |   -0.76 2356 |   +0.27 1471 |  New Hampshire
2690  Laniah Davis              =  -2.17      162  |   -1.23 2601 |   -0.94 2514 |  -14.61 2592 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Anna Rodgers              =  -2.17      263  |   -2.00 2989 |   -0.17 1792 |  -23.56 2946 |  Bellarmine
2692  Payton Dunbar             =  -2.17      243  |   -0.15 1710 |   -2.02 3015 |  -10.97 2388 |  Providence
2693  Niveya Henley             =  -2.17      233  |   -0.11 1672 |   -2.06 3030 |  -17.89 2731 |  Saint Mary's (CA)
2694  Simran Williams           =  -2.18      170  |   -1.29 2632 |   -0.88 2474 |  -32.26 3123 |  Morgan St.
2695  Tylissa Henderson         =  -2.18      268  |   -0.69 2196 |   -1.49 2842 |  -22.99 2930 |  Grambling
2696  Jawelle Daquin            =  -2.18      161  |   -2.03 3002 |   -0.16 1778 |  -28.62 3084 |  Central Mich.
2697  Ashanti Dias              =  -2.19      229  |   -0.88 2342 |   -1.30 2750 |  -19.41 2806 |  Long Beach St.
2698  Natalia Williams          =  -2.19      204  |   -0.03 1594 |   -2.16 3058 |  -12.32 2469 |  Indiana St.
2699  Noa Lopez Tallon          =  -2.20      261  |   -1.38 2679 |   -0.82 2403 |   -8.79 2239 |  UAlbany
2700  Nicole Willardson         =  -2.20      236  |   -1.03 2454 |   -1.17 2671 |   -7.35 2138 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kyra Taylor               =  -2.21      151  |   -1.66 2833 |   -0.54 2156 |  -14.77 2603 |  Winthrop
2702  Genesis Harris            =  -2.21      231  |   -2.27 3077 |   +0.07 1558 |  -20.64 2852 |  Tennessee St.
2703  Kylie Morris              =  -2.21      175  |   -1.00 2420 |   -1.21 2701 |  -18.28 2744 |  LIU
2704  Evelini Smith             =  -2.21      187  |   +0.22 1371 |   -2.43 3116 |   -7.48 2146 |  Oregon St.
2705  Jayda Maves               =  -2.21      262  |   -1.75 2890 |   -0.46 2087 |  -14.65 2596 |  North Dakota
2706  Maddy Tauro               =  -2.21      106  |   -1.86 2936 |   -0.36 1959 |  -34.64 3148 |  Cal Poly
2707  Missy Nuku                =  -2.22      263  |   -2.70 3138 |   +0.48 1130 |  -10.41 2343 |  Sacred Heart
2708  Mariah Reed-Jones         =  -2.22      238  |   -1.35 2662 |   -0.87 2464 |  -24.64 2982 |  Mississippi Val.
2709  Emmanuelle Broude         =  -2.22      167  |   -1.50 2751 |   -0.73 2316 |  -17.22 2705 |  Wofford
2710  Danyelle London           =  -2.23      142  |   -1.31 2640 |   -0.92 2504 |   -1.07 1594 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Tahjae Hawes              =  -2.23      204  |   -0.28 1835 |   -1.95 3002 |  -13.09 2511 |  Bethune-Cookman
2712  LeAire Nicks              =  -2.23      194  |   -1.76 2895 |   -0.47 2092 |  -23.90 2960 |  Norfolk St.
2713  Evelyn Tounkara           =  -2.24      357  |   -0.78 2272 |   -1.45 2825 |  -15.44 2626 |  Saint Mary's (CA)
2714  Dalanna Carter            =  -2.24      403  |   -0.93 2376 |   -1.31 2753 |   -8.40 2220 |  Old Dominion
2715  Iriona Gravley            =  -2.24      171  |   -1.01 2436 |   -1.23 2714 |  -22.01 2897 |  FDU
2716  Laura Vera Ramirez        =  -2.24      352  |   -1.28 2627 |   -0.97 2539 |  -11.73 2445 |  New Haven
2717  Heidi Smith               =  -2.24      348  |   -1.68 2842 |   -0.57 2171 |  -16.40 2669 |  Morehead St.
2718  Azjah Reeves              =  -2.25      251  |   -0.98 2405 |   -1.27 2736 |  -19.10 2789 |  Presbyterian
2719  Maya Summerville          =  -2.26      142  |   -1.52 2765 |   -0.74 2325 |  -10.91 2380 |  Northeastern
2720  Zoe Mesuch                =  -2.26      433  |   +0.30 1307 |   -2.56 3133 |  -10.81 2365 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Erin Maguire              =  -2.26      243  |   -0.32 1869 |   -1.94 3001 |  -19.46 2809 |  UTRGV
2722  Nyodie Guerard            =  -2.26      393  |   -2.67 3135 |   +0.40 1204 |  -20.83 2858 |  Mount St. Mary's
2723  Carley Voce               =  -2.26      116  |   -1.41 2703 |   -0.85 2441 |  -25.38 3006 |  Lafayette
2724  Carys Roy                 =  -2.27      242  |   -1.44 2716 |   -0.83 2417 |  -17.33 2710 |  Saint Peter's
2725  Sumayah McIntosh          =  -2.27      146  |   -2.34 3090 |   +0.07 1554 |  -24.35 2970 |  Alabama A&M
2726  Fleur Gamal               =  -2.27      205  |   -1.62 2803 |   -0.66 2251 |  -15.05 2612 |  Colgate
2727  Ndeye Sokhna Konteye      =  -2.28      121  |   -1.65 2821 |   -0.64 2231 |  -19.06 2787 |  Bethune-Cookman
2728  Aaliyah Smith             =  -2.28      342  |   +0.00 1554 |   -2.29 3095 |  -17.26 2708 |  Northern Ariz.
2729  Na'Kayjah Holman          =  -2.28      120  |   -0.81 2294 |   -1.47 2835 |  -22.21 2905 |  UT Martin
2730  Kimora Fagan              =  -2.29      131  |   -0.74 2229 |   -1.55 2863 |  -16.33 2667 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Sini Luukkonen            =  -2.30      367  |   -0.50 2025 |   -1.80 2956 |  -18.10 2738 |  Kent St.
2732  Carla Subirats            =  -2.30      254  |   -2.61 3129 |   +0.31 1293 |   -8.20 2210 |  UMass Lowell
2733  India McMahon             =  -2.30      127  |   -1.07 2485 |   -1.23 2711 |  -18.63 2761 |  Northwestern St.
2734  Leah Bullard              =  -2.30      210  |   -1.64 2817 |   -0.66 2257 |  -18.98 2785 |  Northern Ariz.
2735  Ana Milanovic             =  -2.31      166  |   -1.61 2800 |   -0.70 2289 |   -8.34 2216 |  LMU (CA)
2736  Paris Locke               =  -2.31      268  |   -1.48 2739 |   -0.83 2419 |  -11.46 2426 |  N.C. A&T
2737  Carlotta Cocuzza          =  -2.31      183  |   -1.22 2596 |   -1.09 2627 |  -11.80 2448 |  CSUN
2738  Kyera Thornsbury          =  -2.31      310  |   -0.27 1816 |   -2.05 3028 |   -9.56 2279 |  Jacksonville St.
2739  Jesslynn Jalomo           =  -2.32      191  |   -1.08 2488 |   -1.24 2722 |  -16.58 2675 |  UTRGV
2740  Shayla Cordis             =  -2.33      156  |   -0.99 2412 |   -1.34 2767 |  -23.61 2949 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Dresha Moore              =  -2.33      314  |   -1.47 2733 |   -0.86 2450 |  -16.91 2689 |  CSU Bakersfield
2742  McKenna Hoyt              =  -2.34      103  |   -1.20 2584 |   -1.14 2652 |  -21.57 2879 |  Longwood
2743  Claire Gregwer            =  -2.34      437  |   -0.75 2242 |   -1.58 2879 |   -3.92 1852 |  Purdue Fort Wayne
2744  Taylor Barner             =  -2.34      246  |   -1.11 2509 |   -1.23 2717 |  -11.34 2417 |  Providence
2745  Nevaeh Dickman            =  -2.34      469  |   -1.25 2615 |   -1.09 2624 |  -17.25 2707 |  Eastern Ill.
2746  Chelsea Dike              =  -2.34      112  |   -1.60 2797 |   -0.74 2328 |  -15.47 2629 |  East Carolina
2747  Molly Joyce               =  -2.35      348  |   -1.35 2659 |   -1.00 2558 |   -1.46 1629 |  South Dakota
2748  Mariah Hardy              =  -2.35      206  |   -1.69 2853 |   -0.65 2248 |  -11.26 2413 |  Bucknell
2749  Sydney Postell            =  -2.35      162  |   -1.56 2778 |   -0.79 2387 |  -22.43 2914 |  Le Moyne
2750  Anna Campanelli           =  -2.35      255  |   -1.46 2723 |   -0.89 2484 |  -21.64 2881 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Jessica Wangolo           =  -2.35      161  |   -1.13 2533 |   -1.22 2709 |  -22.06 2900 |  Le Moyne
2752  Peyton Olufson            =  -2.36      116  |   -0.78 2270 |   -1.58 2877 |  -10.33 2336 |  Saint Louis
2753  Jizelle James             =  -2.36      226  |   -2.50 3119 |   +0.15 1472 |  -20.10 2834 |  Norfolk St.
2754  Kylani Rookstool          =  -2.36      434  |   -0.10 1659 |   -2.26 3086 |  -16.14 2660 |  Utah St.
2755  Avari Berry               =  -2.36      428  |   -0.68 2187 |   -1.68 2915 |  -10.82 2370 |  McNeese
2756  Hannah Fields             =  -2.36      323  |   -1.63 2808 |   -0.73 2321 |  -17.50 2713 |  Houston Christian
2757  Charlotte Abraham         =  -2.37      403  |   -1.43 2715 |   -0.93 2510 |   -7.80 2181 |  Washington St.
2758  Emmanuelle Kaldjob        =  -2.37      192  |   -1.56 2781 |   -0.81 2395 |  -25.41 3007 |  Chicago St.
2759  Laura Frances Willis      =  -2.37      250  |   -1.58 2787 |   -0.79 2384 |  -18.97 2783 |  A&M-Corpus Christi
2760  Angie Smith               =  -2.37      267  |   -2.49 3115 |   +0.12 1497 |  -16.37 2668 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Ryan Davis                =  -2.38      214  |   -1.29 2630 |   -1.09 2628 |  -14.81 2605 |  Queens (NC)
2762  Summer Henderson          =  -2.38      104  |   -1.91 2957 |   -0.47 2091 |  -21.68 2883 |  Winthrop
2763  Olivia Poulivaati         =  -2.39      296  |   -0.88 2344 |   -1.50 2847 |  -13.21 2519 |  Nevada
2764  Lily Esparza              =  -2.39      142  |   -1.22 2599 |   -1.17 2668 |  -21.62 2880 |  Denver
2765  Liz Udeze                 =  -2.39      151  |   -0.12 1676 |   -2.27 3090 |  -16.90 2688 |  Hawaii
2766  Dylan Tse                 =  -2.39      120  |   -2.15 3039 |   -0.24 1866 |  -23.24 2936 |  UC Riverside
2767  Kayla Solomon             =  -2.40      352  |   -1.95 2966 |   -0.45 2064 |   -5.01 1960 |  UMass Lowell
2768  Jameela James             =  -2.40      147  |   -1.30 2638 |   -1.10 2630 |  -11.68 2440 |  Saint Louis
2769  Avery Kelley              =  -2.40      353  |   -0.89 2347 |   -1.52 2852 |  -19.89 2828 |  Evansville
2770  Myla Benton               =  -2.41      175  |   -1.14 2543 |   -1.26 2729 |  -10.25 2328 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Alexa Hocevar             =  -2.41      370  |   -1.20 2587 |   -1.21 2698 |   -4.59 1921 |  Cleveland St.
2772  Kensley Feltner           =  -2.41      413  |   -0.58 2112 |   -1.83 2967 |  -18.17 2741 |  Morehead St.
2773  Cadence Dykstra           =  -2.41      277  |   -2.37 3092 |   -0.04 1670 |  -14.54 2586 |  Lindenwood
2774  Meegan Fahy               =  -2.41      337  |   -0.97 2398 |   -1.44 2814 |   -4.52 1916 |  Purdue Fort Wayne
2775  Imani Warren              =  -2.41      286  |   -1.74 2878 |   -0.68 2272 |   -4.13 1872 |  UTEP
2776  Sophia Priestley          =  -2.42      155  |   -1.63 2811 |   -0.78 2375 |  -31.81 3119 |  Wagner
2777  Mecca Alexander           =  -2.42      135  |   -1.38 2675 |   -1.04 2593 |  -26.00 3019 |  Cal Poly
2778  Chazlyn Dettor            =  -2.43      240  |   -0.82 2300 |   -1.61 2885 |  -18.72 2769 |  UTRGV
2779  Jailyn Williams           =  -2.43      379  |   -1.97 2979 |   -0.46 2074 |   -6.63 2080 |  Ga. Southern
2780  Mia Jordan                =  -2.43      202  |   -2.01 2994 |   -0.43 2042 |  -10.93 2382 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Zoie Lofton               =  -2.44      105  |   -1.58 2788 |   -0.85 2448 |  -30.69 3102 |  Stetson
2782  Sol Depetris              =  -2.44      199  |   -0.48 2006 |   -1.96 3005 |  -11.08 2398 |  Bowling Green
2783  Savannah Stoker           =  -2.44      324  |   +0.63 1064 |   -3.07 3179 |  -14.84 2606 |  Utah Tech
2784  Jaida Cameron             =  -2.45      210  |   -1.07 2481 |   -1.38 2786 |  -22.88 2927 |  UMES
2785  Amanda Ajobiewe           =  -2.45      310  |   -1.20 2583 |   -1.26 2724 |   -1.07 1595 |  Georgetown
2786  Candela Garcia-Escribano  =  -2.45      434  |   -2.76 3150 |   +0.31 1300 |  -16.60 2678 |  Stetson
2787  Aaliyah Gayles            =  -2.46      322  |   -0.57 2102 |   -1.88 2986 |  -19.44 2807 |  Utah St.
2788  Pearson McVay             =  -2.46      124  |   -2.16 3045 |   -0.30 1908 |  -27.93 3067 |  Little Rock
2789  Kamora Morgan             =  -2.46      273  |   -1.01 2428 |   -1.45 2822 |  -21.47 2875 |  Morehead St.
2790  Julia Hall                =  -2.46      315  |   -1.10 2504 |   -1.36 2777 |  -10.55 2351 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kaitlyn Adams             =  -2.46      277  |   -1.74 2876 |   -0.72 2311 |  -33.40 3132 |  Texas Southern
2792  Ane Valle                 =  -2.46      332  |   -2.45 3108 |   -0.01 1638 |  -10.11 2317 |  FDU
2793  Hedda Hakanson            =  -2.47      135  |   -1.53 2771 |   -0.94 2517 |  -11.07 2396 |  UMass Lowell
2794  Amarah Streiff            =  -2.47      257  |   -1.07 2478 |   -1.41 2796 |  -13.14 2513 |  Colgate
2795  Kylah Silver              =  -2.48      252  |   -2.53 3123 |   +0.05 1577 |  -10.04 2308 |  Providence
2796  Avery Simmons             =  -2.48      132  |   -0.87 2336 |   -1.61 2887 |  -17.90 2733 |  Loyola Maryland
2797  Jayci Allen               =  -2.49      388  |   -1.19 2572 |   -1.30 2752 |   -8.21 2211 |  Indiana St.
2798  Tyra Robinson             =  -2.49      173  |   -1.83 2923 |   -0.66 2259 |  -13.01 2508 |  SIUE
2799  Gemma Wichmann            =  -2.50      208  |   -1.75 2888 |   -0.75 2344 |  -14.70 2601 |  Loyola Chicago
2800  Bojana Radnjic            =  -2.50      261  |   -2.23 3071 |   -0.27 1885 |   -6.17 2048 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Aaliyah Grant             =  -2.51      256  |   -1.84 2929 |   -0.67 2264 |  -26.29 3031 |  N.C. Central
2802  Summer Davis              =  -2.51      315  |   -1.78 2900 |   -0.73 2322 |  -23.65 2951 |  Central Mich.
2803  Teniesha Clarke           =  -2.53      219  |   -1.04 2458 |   -1.48 2839 |  -15.30 2621 |  Akron
2804  Venla Ulander             =  -2.53      249  |   -2.03 3003 |   -0.51 2117 |  -10.83 2371 |  North Ala.
2805  London Harris             =  -2.53      167  |   -1.48 2743 |   -1.05 2600 |  -17.62 2720 |  North Dakota
2806  Kalise Hill               =  -2.53      278  |   -0.49 2017 |   -2.05 3027 |  -22.78 2924 |  UMES
2807  Marley Jeffers            =  -2.53      259  |   -2.92 3160 |   +0.39 1215 |  -25.78 3017 |  UMES
2808  Kamryn Wilson             =  -2.53      316  |   -0.95 2384 |   -1.59 2881 |   -7.76 2177 |  Lamar University
2809  MADDIE.PENNEY             =  -2.54      307  |   -1.50 2754 |   -1.03 2589 |  -18.59 2756 |  UT Martin
2810  Kailee Bransford          =  -2.54      169  |   -1.68 2844 |   -0.86 2452 |  -19.29 2800 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Natiah Nelson             =  -2.54      248  |   -1.65 2827 |   -0.89 2480 |   -7.17 2122 |  Toledo
2812  Taylor Swanson            =  -2.55      221  |   -2.63 3131 |   +0.08 1541 |  -20.27 2837 |  UC Riverside
2813  Jayla Koser               =  -2.55      344  |   -2.19 3056 |   -0.36 1957 |  -22.80 2926 |  Mount St. Mary's
2814  Allia von Schlegell       =  -2.55      441  |   -0.65 2162 |   -1.90 2991 |  -10.63 2356 |  Valparaiso
2815  Jordyn Coleman            =  -2.55      119  |   -1.37 2669 |   -1.19 2684 |  -20.56 2849 |  Delaware
2816  Janavia Gage              =  -2.55      154  |   -2.07 3018 |   -0.49 2105 |  -12.71 2495 |  Charlotte
2817  Tanavia Turpin            =  -2.56      322  |   -2.24 3074 |   -0.31 1920 |  -13.71 2538 |  New Haven
2818  Remy Hearn                =  -2.56      195  |   -1.71 2861 |   -0.85 2440 |  -26.71 3044 |  Houston Christian
2819  Celina Vilcinskas         =  -2.56      220  |   -2.18 3054 |   -0.38 1985 |  -27.40 3058 |  Charleston So.
2820  Amaris Timmons            =  -2.57      123  |   -1.57 2783 |   -1.00 2562 |  -14.14 2563 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  CC Quigley                =  -2.57      123  |   -2.17 3051 |   -0.40 2008 |  -21.66 2882 |  Lipscomb
2822  Yasmine Djibril           =  -2.57      317  |   -2.06 3012 |   -0.52 2128 |  -11.00 2393 |  Canisius
2823  Nandinkhusel Nyamjav      =  -2.58      352  |   +0.37 1264 |   -2.94 3172 |  -18.67 2765 |  Tennessee St.
2824  Olivia Hilliard           =  -2.58      212  |   -1.22 2600 |   -1.35 2774 |   -7.75 2175 |  East Carolina
2825  Anise Geiger              =  -2.58      188  |   -0.08 1631 |   -2.50 3125 |  -34.21 3143 |  Delaware St.
2826  Kyla Hayes                =  -2.58      270  |   -0.29 1847 |   -2.29 3096 |   -3.11 1773 |  St. Bonaventure
2827  Lina Fimbo                =  -2.58      318  |   -1.19 2579 |   -1.39 2791 |  -19.60 2814 |  UTRGV
2828  Kailani Merrell           =  -2.59      147  |   -1.97 2975 |   -0.62 2219 |   -8.72 2233 |  George Mason
2829  Kayten Donley             =  -2.59      450  |   -0.38 1933 |   -2.21 3072 |  -14.57 2587 |  Oral Roberts
2830  Ophelia Powell            =  -2.59      118  |   -0.98 2407 |   -1.61 2886 |  -24.81 2992 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Alexa Washington          =  -2.60      302  |   -2.07 3017 |   -0.53 2143 |   -9.89 2294 |  North Florida
2832  Teagan Colvin             =  -2.60      377  |   -1.19 2573 |   -1.41 2797 |  -20.69 2854 |  Portland St.
2833  Tyra Taylor               =  -2.60      282  |   -1.20 2589 |   -1.40 2794 |  -18.39 2746 |  Ark.-Pine Bluff
2834  Sydney Piekny             =  -2.60      231  |   -0.80 2286 |   -1.80 2959 |  -17.11 2701 |  North Dakota
2835  Delora Pricop             =  -2.61      117  |   -0.67 2179 |   -1.94 2999 |  -34.68 3149 |  Northwestern St.
2836  Sumer Lee                 =  -2.61      254  |   -1.79 2909 |   -0.82 2407 |  -18.77 2776 |  Cal Poly
2837  Taylor Johnson            =  -2.61      149  |   -1.66 2832 |   -0.95 2520 |  -28.02 3070 |  Central Mich.
2838  Arene Iyekekpolor         =  -2.62      160  |   -1.00 2421 |   -1.62 2890 |  -37.04 3163 |  Alcorn
2839  Laia Izquierdo Altimira   =  -2.62      233  |   -2.19 3055 |   -0.43 2044 |  -10.35 2340 |  Manhattan
2840  Kate Donovan              =  -2.63      229  |   -1.61 2801 |   -1.02 2578 |   -5.06 1966 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Kellyn Hunter             =  -2.64      185  |   -1.42 2706 |   -1.22 2704 |  -25.32 3004 |  Bellarmine
2842  Layke Fields              =  -2.64      170  |   -2.92 3158 |   +0.28 1334 |  -13.05 2509 |  Mercyhurst
2843  Sidney Smith              =  -2.64      179  |   -0.50 2023 |   -2.15 3054 |  -11.58 2435 |  Elon
2844  Tre'Miyah Berry           =  -2.65      174  |   -1.48 2735 |   -1.18 2676 |  -21.47 2876 |  UNC Asheville
2845  Kayla Hopson              =  -2.66      302  |   -1.20 2588 |   -1.45 2826 |  -12.94 2505 |  Quinnipiac
2846  Deniya Thornton           =  -2.66      249  |   -2.38 3094 |   -0.28 1893 |  -35.42 3152 |  Southern U.
2847  Tove Caesar               =  -2.66      313  |   -0.61 2134 |   -2.05 3026 |  -17.79 2728 |  Houston Christian
2848  Peyton Dincher            =  -2.66      133  |   -1.64 2816 |   -1.02 2579 |  -27.55 3062 |  Le Moyne
2849  Avery Blue                =  -2.66      145  |   -2.06 3013 |   -0.60 2208 |  -36.72 3162 |  Wagner
2850  Kenedie Haruna            =  -2.67      243  |   -1.11 2519 |   -1.56 2869 |  -19.91 2830 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Madeline Gibbs            =  -2.68      185  |   -1.49 2747 |   -1.18 2681 |   -3.93 1854 |  Eastern Wash.
2852  Kyori Lloyd               =  -2.68      131  |   -1.92 2958 |   -0.75 2343 |  -25.54 3011 |  UC Riverside
2853  Jolie Mantz               =  -2.68      238  |   -2.33 3085 |   -0.35 1948 |  -19.66 2817 |  South Alabama
2854  Kyleigh Brown             =  -2.68      393  |   -0.27 1819 |   -2.41 3112 |  -20.37 2841 |  Portland St.
2855  Claudia Marina Gonzalez   =  -2.68      247  |   -1.43 2711 |   -1.26 2725 |  -23.44 2942 |  Merrimack
2856  Alexis Davis              =  -2.68      278  |   -1.71 2859 |   -0.98 2545 |  -21.86 2892 |  Norfolk St.
2857  Safiyah Sugapong          =  -2.69      105  |   -1.99 2984 |   -0.70 2294 |  -25.70 3015 |  Denver
2858  Kara Bartels              =  -2.69      235  |   -2.32 3082 |   -0.37 1971 |  -26.20 3027 |  Central Mich.
2859  Savannah Rowland          =  -2.70      171  |   -1.95 2970 |   -0.74 2331 |  -33.32 3131 |  Bellarmine
2860  Anistan Leu               =  -2.70      217  |   -2.20 3061 |   -0.50 2115 |  -18.74 2772 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Julia Webster             =  -2.70      283  |   -1.75 2885 |   -0.96 2526 |  -23.90 2961 |  Stonehill
2862  Lihi Azouri               =  -2.70      211  |   -0.42 1962 |   -2.28 3094 |  -19.22 2794 |  Saint Mary's (CA)
2863  Yasmeen Brightwell        =  -2.71      139  |   -0.95 2386 |   -1.76 2937 |  -26.44 3034 |  Presbyterian
2864  Leah Middleton            =  -2.71      442  |   -1.03 2442 |   -1.68 2916 |  -10.33 2335 |  NIU
2865  Ruzgar Christina Boyle    =  -2.71      156  |   -2.16 3048 |   -0.55 2157 |  -14.32 2572 |  Manhattan
2866  Cristen Carter            =  -2.71      273  |   -1.82 2920 |   -0.89 2477 |  -20.88 2860 |  Penn St.
2867  Dylande Innocent          =  -2.71      145  |   -0.79 2282 |   -1.92 2994 |  -25.07 2998 |  Presbyterian
2868  Taziya Harris             =  -2.71      194  |   -1.40 2688 |   -1.31 2756 |  -26.28 3030 |  Alabama A&M
2869  Maya Anderson             =  -2.71      261  |   -1.81 2916 |   -0.90 2493 |  -12.13 2464 |  Detroit Mercy
2870  Shun'teria Anumele        =  -2.71      144  |   -1.79 2908 |   -0.92 2507 |  -29.31 3090 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Isys Dunphy               =  -2.72      139  |   -1.58 2785 |   -1.15 2654 |  -24.80 2991 |  Central Conn. St.
2872  Grace Okih                =  -2.73      177  |   -1.02 2440 |   -1.71 2926 |  -26.45 3036 |  Wright St.
2873  Aaliyah Broadus           =  -2.74      175  |   -1.69 2851 |   -1.05 2596 |  -10.66 2357 |  Wichita St.
2874  Zala Srot                 =  -2.74      239  |   -1.52 2763 |   -1.22 2707 |   -9.02 2249 |  Fordham
2875  London Gamble             =  -2.75      251  |   -1.95 2969 |   -0.80 2394 |  -19.62 2815 |  UC Riverside
2876  Maria Kealy               =  -2.75      274  |   -0.35 1894 |   -2.40 3110 |  -13.17 2514 |  Quinnipiac
2877  Krystal Haddock           =  -2.76      227  |   -1.91 2956 |   -0.85 2436 |  -22.31 2910 |  Presbyterian
2878  Shaniyah McCarthy         =  -2.76      152  |   -0.58 2106 |   -2.18 3062 |  -27.32 3056 |  Florida A&M
2879  Kaelyn Flowers            =  -2.76      360  |   -0.69 2195 |   -2.07 3035 |  -15.67 2634 |  Kennesaw St.
2880  Liana Salamone            =  -2.76      343  |   -1.67 2838 |   -1.09 2625 |  -16.99 2693 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Bella Edwards             =  -2.76      115  |   -1.01 2430 |   -1.75 2936 |  -20.43 2844 |  Kansas City
2882  Raven LeXander            =  -2.77      183  |   -1.98 2981 |   -0.79 2386 |  -22.05 2899 |  Stetson
2883  Mercy Lasu                =  -2.78      145  |   -1.67 2837 |   -1.11 2633 |  -33.99 3140 |  Morgan St.
2884  Jahzara Leamon            =  -2.78      157  |   -1.79 2910 |   -0.99 2552 |  -34.51 3146 |  Morgan St.
2885  Breayah Jefferson         =  -2.78      163  |   -1.34 2656 |   -1.44 2815 |  -30.02 3098 |  Morehead St.
2886  Lila Posthuma             =  -2.80      275  |   -0.59 2116 |   -2.21 3073 |   -9.75 2286 |  Bradley
2887  Sydney Pettis             =  -2.81      120  |   -1.76 2894 |   -1.05 2599 |  -41.93 3186 |  Texas Southern
2888  Naima Diawara             =  -2.81      309  |   -1.21 2594 |   -1.59 2883 |   -9.92 2298 |  Detroit Mercy
2889  Anaja Hall                =  -2.81      118  |   -2.09 3020 |   -0.72 2306 |  -47.30 3195 |  Southern U.
2890  Ana Zesati                =  -2.81      201  |   -1.17 2560 |   -1.64 2898 |  -14.53 2585 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Aaliyah Baldwin           =  -2.81      350  |   -2.06 3015 |   -0.75 2340 |  -17.99 2734 |  Georgia St.
2892  Tocarra Johnson           =  -2.81      146  |   -1.99 2982 |   -0.82 2411 |  -16.69 2680 |  Winthrop
2893  Neta Mayshar              =  -2.82      138  |   -1.52 2768 |   -1.29 2748 |  -10.77 2362 |  Vermont
2894  Corynne Hauser            =  -2.82      156  |   -0.98 2402 |   -1.84 2972 |  -18.63 2760 |  Kent St.
2895  Dariasia Pitts            =  -2.82      231  |   -2.34 3088 |   -0.48 2099 |  -19.95 2832 |  UNC Asheville
2896  Carlota Rey Martinez      =  -2.82      156  |   -1.89 2949 |   -0.93 2509 |  -15.21 2617 |  Bradley
2897  Alexiz Graise             =  -2.83      114  |   -2.04 3007 |   -0.79 2378 |  -35.05 3150 |  Morgan St.
2898  Jadaya Branch             =  -2.83      367  |   -1.16 2552 |   -1.67 2912 |  -23.83 2957 |  LSU New Orleans
2899  Ebony Taylor-Smith        =  -2.84      269  |   -0.60 2125 |   -2.24 3082 |  -19.91 2829 |  Long Beach St.
2900  Jasmine Felton            =  -2.84      459  |   -0.83 2308 |   -2.01 3013 |  -16.77 2684 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Kambili Nelson            =  -2.84      168  |   -1.51 2755 |   -1.33 2765 |  -27.91 3066 |  Mississippi Val.
2902  Lillian Merow             =  -2.85      145  |   -0.63 2149 |   -2.22 3075 |  -30.59 3101 |  Southeastern La.
2903  Riley Rismiller           =  -2.86      258  |   -1.07 2487 |   -1.79 2948 |  -22.17 2904 |  Kent St.
2904  Aloni Oliver              =  -2.86      159  |   -0.64 2156 |   -2.22 3077 |  -24.61 2980 |  CSU Bakersfield
2905  Mireia Mustaros           =  -2.88      362  |   -1.52 2764 |   -1.36 2776 |  -23.74 2954 |  Evansville
2906  Amber Howard              =  -2.88      255  |   -1.28 2629 |   -1.59 2882 |  -23.18 2934 |  Coppin St.
2907  Aretha Linger             =  -2.89      275  |   -1.35 2658 |   -1.54 2857 |  -20.80 2856 |  Presbyterian
2908  Peyton Wohlford           =  -2.89      179  |   -1.37 2668 |   -1.52 2854 |  -22.25 2907 |  Wyoming
2909  Grace Lanier              =  -2.89      425  |   -1.00 2422 |   -1.89 2987 |  -16.75 2682 |  Georgia St.
2910  Lily Ba                   =  -2.89      108  |   -1.74 2884 |   -1.15 2658 |  -21.30 2872 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Anja Bukvic               =  -2.90      171  |   -1.04 2463 |   -1.85 2979 |  -10.54 2350 |  Northeastern
2912  Kayla Lindsey             =  -2.90      284  |   -2.13 3033 |   -0.76 2359 |  -15.47 2628 |  ULM
2913  Emilie Sorensen           =  -2.90      383  |   -1.97 2976 |   -0.93 2512 |  -11.16 2407 |  NIU
2914  Oliwia Pelka              =  -2.91      302  |   -1.03 2446 |   -1.88 2984 |  -15.75 2635 |  Eastern Mich.
2915  Aliza Murray              =  -2.92      190  |   -2.46 3110 |   -0.46 2078 |  -26.83 3046 |  UMES
2916  Londyn Walker             =  -2.92      276  |   -2.49 3116 |   -0.43 2039 |  -17.15 2704 |  Alabama St.
2917  Ella Pelletier            =  -2.92      378  |   -1.21 2593 |   -1.71 2927 |  -21.96 2894 |  Stonehill
2918  Dallas Pierce             =  -2.92      106  |   -1.93 2960 |   -0.99 2550 |  -33.40 3133 |  Delaware St.
2919  Haley Poser               =  -2.92      285  |   -1.09 2499 |   -1.83 2968 |  -16.23 2664 |  Lafayette
2920  Kristen Kelly             =  -2.93      412  |   -1.49 2746 |   -1.44 2818 |  -22.05 2898 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Hailey Buckman            =  -2.95      376  |   -0.86 2323 |   -2.09 3039 |  -20.54 2848 |  Southeast Mo. St.
2922  Savannah Davis            =  -2.95      413  |   -0.36 1915 |   -2.58 3136 |   -8.46 2222 |  Tennessee Tech
2923  Dekyra Mitchell           =  -2.95      189  |   -1.16 2555 |   -1.78 2947 |  -39.92 3181 |  Alcorn
2924  Gianna Ericksen           =  -2.95      253  |   -1.71 2865 |   -1.24 2721 |  -29.73 3094 |  LSU New Orleans
2925  Kendal Moxey              =  -2.96      311  |   -0.56 2089 |   -2.40 3109 |  -19.74 2822 |  Le Moyne
2926  Da'Naya Ross              =  -2.96      389  |   -0.05 1614 |   -2.91 3170 |  -24.37 2971 |  Grambling
2927  Caroline Eaglin           =  -2.96      225  |   -2.06 3014 |   -0.90 2499 |  -26.45 3038 |  Northern Ky.
2928  Indiya Bowen              =  -2.96      369  |   -1.15 2545 |   -1.82 2962 |  -17.53 2716 |  Ark.-Pine Bluff
2929  Erin Henry                =  -2.96      314  |   -2.15 3042 |   -0.81 2401 |  -16.28 2666 |  ULM
2930  Morgan Boyd               =  -2.97      166  |   -0.26 1804 |   -2.71 3152 |  -21.95 2893 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Mireia Jurado             =  -2.97      234  |   -1.24 2607 |   -1.73 2933 |  -14.67 2598 |  Loyola Chicago
2932  Nyah Hardy                =  -2.97      167  |   -1.96 2974 |   -1.01 2566 |  -24.58 2977 |  Eastern Ill.
2933  Mikayla Taborn            =  -2.98      188  |   -2.22 3069 |   -0.75 2346 |  -22.37 2911 |  Campbell
2934  Alexis Swillis            =  -2.98      340  |   -1.47 2734 |   -1.51 2848 |  -13.30 2522 |  Nevada
2935  Keanna Coburn             =  -2.98      176  |   -1.69 2849 |   -1.29 2744 |  -28.57 3082 |  Mississippi Val.
2936  Ashley Buragas            =  -2.99      310  |   -2.01 2997 |   -0.98 2544 |  -18.94 2782 |  Le Moyne
2937  Armanda Sindalawa         =  -3.00      280  |   -2.09 3021 |   -0.90 2500 |   -8.32 2215 |  UTEP
2938  Raegan Starks             =  -3.00      318  |   -1.45 2719 |   -1.55 2864 |  -18.58 2755 |  Tennessee St.
2939  Braelynn Barnett          =  -3.00      140  |   -1.79 2911 |   -1.21 2699 |  -12.74 2497 |  San Diego
2940  Alecia Doyle              =  -3.00      268  |   -2.13 3027 |   -0.88 2468 |  -12.53 2483 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Dru Carlton               =  -3.00      348  |   +0.19 1390 |   -3.19 3186 |  -26.46 3039 |  Morgan St.
2942  Giselle Dogan             =  -3.01      142  |   -1.19 2581 |   -1.82 2963 |  -19.35 2804 |  SIUE
2943  Lily Espelet              =  -3.01      310  |   -0.89 2346 |   -2.13 3047 |  -18.98 2784 |  UT Martin
2944  Nikki Stanic              =  -3.01      227  |   -1.17 2558 |   -1.85 2975 |  -17.58 2718 |  Houston Christian
2945  Tyler Jones               =  -3.03      246  |   -1.46 2721 |   -1.57 2874 |  -25.56 3013 |  UT Martin
2946  Julieta Ceja              =  -3.03      449  |   -3.16 3174 |   +0.13 1492 |  -17.53 2717 |  South Alabama
2947  Camryn Golston            =  -3.03      360  |   -0.55 2085 |   -2.48 3121 |  -19.45 2808 |  South Alabama
2948  Mariah Jones              =  -3.03      183  |   -1.12 2529 |   -1.91 2992 |  -31.75 3116 |  Delaware St.
2949  Kendall Dykstra           =  -3.04      235  |   -0.82 2299 |   -2.22 3076 |  -19.30 2801 |  Utah Tech
2950  Olivia Smith              =  -3.05      422  |   -0.81 2290 |   -2.24 3081 |  -18.56 2753 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Noemi Arvai               =  -3.05      297  |   -1.63 2812 |   -1.42 2800 |  -22.43 2913 |  Long Beach St.
2952  Regan Juenemann           =  -3.06      104  |   -1.91 2955 |   -1.15 2660 |  -30.19 3099 |  Omaha
2953  Selenay Tanik             =  -3.06      354  |   -0.87 2331 |   -2.19 3065 |  -23.24 2937 |  Charleston So.
2954  Lakresha Edwards          =  -3.07      376  |   -2.17 3050 |   -0.90 2491 |   -3.00 1765 |  Fordham
2955  Sara Basaran              =  -3.08      325  |   -1.30 2635 |   -1.78 2945 |  -24.88 2994 |  Northern Ky.
2956  Jamaria Freeman           =  -3.09      324  |   -2.28 3078 |   -0.81 2400 |  -17.73 2723 |  UNC Asheville
2957  Kayla Martin              =  -3.10      273  |   -2.72 3144 |   -0.38 1983 |  -22.76 2923 |  Gardner-Webb
2958  Yazmin Edwards            =  -3.10      174  |   -2.71 3142 |   -0.39 1998 |  -13.49 2529 |  UMass Lowell
2959  Kailey Kalet              =  -3.11      213  |   -1.00 2425 |   -2.10 3042 |  -14.25 2570 |  Loyola Maryland
2960  Solene Jackson            =  -3.11      177  |   -2.03 3004 |   -1.08 2619 |  -16.61 2679 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Simone Lewis              =  -3.11      161  |   -2.46 3109 |   -0.65 2247 |  -18.74 2773 |  Holy Cross
2962  Lanae Riley               =  -3.11      330  |   -0.62 2143 |   -2.49 3123 |  -22.22 2906 |  Morehead St.
2963  Sophia Georgiades         =  -3.11      349  |   -1.68 2847 |   -1.43 2808 |  -10.34 2338 |  Boston U.
2964  Elena Bertrand            =  -3.12      206  |   -2.41 3099 |   -0.71 2300 |  -18.20 2742 |  Lipscomb
2965  Molly Masingale           =  -3.13      287  |   -1.75 2893 |   -1.37 2785 |  -14.10 2559 |  Wofford
2966  Nisaa Muhammad            =  -3.13      214  |   -2.67 3136 |   -0.46 2085 |  -10.89 2378 |  UT Arlington
2967  Keelie Kronberger         =  -3.13      289  |   -0.99 2414 |   -2.14 3051 |  -17.50 2714 |  Oral Roberts
2968  Abby Price                =  -3.13      249  |   -1.71 2862 |   -1.42 2804 |  -19.88 2827 |  Maine
2969  Mya Mayberry              =  -3.14      144  |   -1.36 2667 |   -1.78 2944 |  -21.48 2877 |  North Florida
2970  Mazzy O'Brien             =  -3.14      233  |   -1.99 2988 |   -1.15 2659 |  -24.72 2987 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Eryn McKinzie             =  -3.15      289  |   -1.68 2845 |   -1.47 2830 |  -24.20 2968 |  Southeastern La.
2972  Megan Sias                =  -3.15      304  |   -1.04 2457 |   -2.11 3043 |  -26.64 3042 |  Stonehill
2973  Merit Innocent            =  -3.15      348  |   -1.07 2483 |   -2.08 3036 |  -26.87 3047 |  Morgan St.
2974  Eli Clark                 =  -3.17      367  |   -1.71 2864 |   -1.45 2823 |  -18.62 2759 |  Le Moyne
2975  Yar Manyiel               =  -3.17      179  |   -2.66 3134 |   -0.51 2126 |  -24.15 2964 |  Southeast Mo. St.
2976  Stella Sgro               =  -3.18      151  |   -2.14 3036 |   -1.04 2591 |  -38.34 3174 |  Wagner
2977  Kaylynn Janes             =  -3.18      191  |   -2.99 3165 |   -0.19 1818 |  -19.82 2825 |  UNI
2978  Amaya Shaw                =  -3.18      253  |   -1.35 2661 |   -1.83 2970 |  -21.28 2871 |  UNC Asheville
2979  Kayla Sullivan            =  -3.18      152  |   -1.56 2782 |   -1.62 2891 |  -23.73 2953 |  Kennesaw St.
2980  Paula Acin                =  -3.19      168  |   -3.03 3168 |   -0.16 1783 |  -11.62 2438 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Daniella Matus            =  -3.20      165  |   -1.17 2561 |   -2.04 3023 |  -17.90 2732 |  Delaware
2982  Olivia Vick               =  -3.21      207  |   -0.03 1595 |   -3.17 3184 |  -24.60 2978 |  Merrimack
2983  Laura Ring                =  -3.21      288  |   -1.19 2577 |   -2.02 3018 |  -10.05 2310 |  Manhattan
2984  Madison Bush-Lewis        =  -3.23      348  |   -3.51 3192 |   +0.29 1313 |  -10.71 2360 |  Winthrop
2985  Breana Delaney            =  -3.23      304  |   -2.04 3006 |   -1.19 2686 |  -24.42 2973 |  Stonehill
2986  Nicora Patrick            =  -3.23      164  |   -1.81 2914 |   -1.42 2801 |  -23.88 2959 |  Central Conn. St.
2987  Shania Nichols            =  -3.23      182  |   -1.42 2707 |   -1.81 2961 |  -18.64 2763 |  Kennesaw St.
2988  Ella Wedin                =  -3.24      204  |   -1.78 2902 |   -1.46 2827 |  -22.49 2916 |  Saint Mary's (CA)
2989  Maya McCorkle             =  -3.24      371  |   -2.40 3097 |   -0.84 2428 |  -26.90 3050 |  Delaware St.
2990  Natalie Barnes            =  -3.25      265  |   -1.48 2741 |   -1.77 2941 |  -16.13 2658 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  JADORE.HAYES.HAYES        =  -3.29      319  |   -1.09 2496 |   -2.20 3069 |  -14.72 2602 |  South Carolina St.
2992  Olivia Alvarez            =  -3.29      421  |   -2.02 2999 |   -1.27 2734 |  -13.79 2543 |  Maine
2993  Talia Harris              =  -3.29      342  |   -1.11 2516 |   -2.18 3061 |  -22.15 2903 |  Kent St.
2994  Aliyah Collins            =  -3.29      361  |   -1.01 2437 |   -2.28 3093 |  -21.83 2891 |  Southeastern La.
2995  Lena Most                 =  -3.30      135  |   -0.91 2359 |   -2.39 3108 |  -28.33 3075 |  Cal Poly
2996  Iva Medugorac             =  -3.30      367  |   -1.81 2915 |   -1.49 2841 |  -24.05 2963 |  Charleston So.
2997  Phoena Dadson             =  -3.31      137  |   -1.84 2926 |   -1.47 2834 |  -32.09 3121 |  Stonehill
2998  Naiya Carney              =  -3.31      248  |   -3.23 3180 |   -0.08 1709 |  -22.94 2929 |  A&M-Corpus Christi
2999  Zaria Hurston             =  -3.31      246  |   -2.21 3065 |   -1.11 2632 |  -38.96 3178 |  Southern U.
3000  Joy Osigwe                =  -3.32      135  |   -1.17 2563 |   -2.15 3055 |  -20.97 2864 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Ebere Egbirika            =  -3.32      216  |   -1.67 2835 |   -1.66 2906 |  -24.62 2981 |  Saint Peter's
3002  Kate Allard               =  -3.33      376  |   -0.55 2082 |   -2.78 3161 |   -9.90 2296 |  Boston U.
3003  Kenadi Banks              =  -3.33      138  |   -1.38 2680 |   -1.95 3003 |  -42.87 3188 |  N.C. Central
3004  Janiya Murphy             =  -3.34      181  |   -1.89 2948 |   -1.44 2820 |  -34.14 3141 |  Prairie View
3005  Molly Corcoran            =  -3.34      114  |   -0.85 2320 |   -2.49 3122 |  -25.27 3002 |  Colgate
3006  Ava Sollenne              =  -3.34      212  |   -0.93 2369 |   -2.42 3114 |  -15.85 2641 |  Quinnipiac
3007  Karmen McDuffie           =  -3.35      106  |   -1.76 2898 |   -1.58 2878 |  -40.17 3182 |  Mount St. Mary's
3008  Laila Hankerson           =  -3.35      241  |   -2.15 3041 |   -1.20 2690 |  -16.46 2671 |  Colgate
3009  Clara Glad                =  -3.37      442  |   -2.00 2991 |   -1.37 2782 |  -19.24 2797 |  Eastern Ill.
3010  Laynee Torres-Kahapea     =  -3.38      345  |   -1.36 2665 |   -2.02 3019 |  -21.79 2887 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Praise Matthews           =  -3.39      147  |   -2.38 3096 |   -1.01 2570 |  -28.55 3079 |  Le Moyne
3012  Corniya Clay              =  -3.40      253  |   -1.71 2858 |   -1.69 2919 |  -14.84 2607 |  Canisius
3013  Kendal Robinson           =  -3.40      200  |   -1.51 2757 |   -1.90 2989 |  -10.34 2337 |  Wichita St.
3014  Briana Young              =  -3.40      220  |   -1.87 2940 |   -1.54 2856 |  -15.38 2624 |  Buffalo
3015  Natalie Huff              =  -3.41      315  |   -1.27 2625 |   -2.14 3052 |  -23.20 2935 |  Southeastern La.
3016  Bailey Burns              =  -3.42      190  |   -2.43 3103 |   -0.98 2548 |  -43.60 3193 |  Texas Southern
3017  Emma Dasovich             =  -3.42      268  |   -1.64 2813 |   -1.79 2951 |  -24.16 2966 |  Northern Ariz.
3018  Kennedy Coles             =  -3.45      188  |   -1.88 2943 |   -1.57 2875 |  -28.39 3078 |  Niagara
3019  Chloe Sisco               =  -3.46      229  |   -2.22 3068 |   -1.23 2716 |  -26.23 3028 |  Chicago St.
3020  Ahmani Klabunde           =  -3.47      271  |   -0.76 2248 |   -2.71 3153 |  -14.53 2584 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Nyaluak Dak               =  -3.49      194  |   -1.24 2610 |   -2.25 3084 |  -22.60 2919 |  Omaha
3022  Olivia Austin             =  -3.50      303  |   -3.08 3170 |   -0.42 2031 |  -12.66 2490 |  Dartmouth
3023  Mimi Lazarevic            =  -3.51      143  |   -0.47 1999 |   -3.04 3177 |  -28.60 3083 |  UT Martin
3024  Nahia Esnaola             =  -3.51      193  |   -1.67 2841 |   -1.83 2971 |  -36.53 3159 |  Wagner
3025  Sophie Chard Peloquin     =  -3.51      123  |   -0.92 2362 |   -2.60 3137 |  -32.89 3128 |  UT Martin
3026  Rylan Buschell            =  -3.52      257  |   -2.94 3161 |   -0.58 2188 |  -28.55 3080 |  Central Mich.
3027  Annika Corcoran           =  -3.52      193  |   -2.76 3149 |   -0.76 2363 |  -13.74 2540 |  Cleveland St.
3028  Nina Višnjevac            =  -3.52      212  |   -0.38 1927 |   -3.15 3181 |  -19.25 2798 |  American
3029  Ava Smith                 =  -3.53      303  |   -1.73 2875 |   -1.80 2958 |  -17.59 2719 |  Utah Tech
3030  Maren McKenna             =  -3.54      119  |   -2.17 3049 |   -1.37 2783 |  -21.81 2889 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Zoe Newland               =  -3.55      320  |   -1.90 2950 |   -1.65 2901 |  -22.25 2908 |  Southeast Mo. St.
3032  Marianah Achol            =  -3.55      266  |   -1.90 2953 |   -1.65 2903 |  -37.52 3168 |  Texas Southern
3033  Taylor Donaldson          =  -3.55      309  |   -1.39 2684 |   -2.17 3059 |  -20.61 2850 |  Wyoming
3034  Jade Brown                =  -3.56      245  |   -3.26 3185 |   -0.30 1913 |  -19.67 2818 |  Omaha
3035  Asia Keels                =  -3.58      365  |   -2.13 3031 |   -1.44 2819 |  -23.52 2943 |  Norfolk St.
3036  Cassidy Gladney           =  -3.58      281  |   -1.59 2793 |   -1.99 3010 |  -22.93 2928 |  Jackson St.
3037  Izabella Asp              =  -3.58      174  |   -0.95 2383 |   -2.63 3146 |  -14.69 2600 |  UMass Lowell
3038  Amy Pateman               =  -3.59      124  |   -1.74 2877 |   -1.85 2976 |  -30.86 3104 |  UC Riverside
3039  Danaeja Romero- Ah Sam    =  -3.60      286  |   -1.34 2651 |   -2.26 3088 |  -24.56 2976 |  Georgia St.
3040  Katarina Veljovic         =  -3.60      274  |   -1.96 2971 |   -1.65 2899 |  -26.70 3043 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Cadence Johnson           =  -3.61      159  |   -2.44 3106 |   -1.17 2669 |  -21.72 2884 |  UAlbany
3042  Payton Miller             =  -3.61      357  |   -2.11 3025 |   -1.50 2843 |  -19.12 2791 |  Northwestern St.
3043  Kristen Johnson           =  -3.62      236  |   -1.55 2777 |   -2.06 3033 |  -22.69 2922 |  Florida A&M
3044  Michaela Bogans           =  -3.62      327  |   -3.18 3179 |   -0.44 2060 |  -34.35 3145 |  Texas Southern
3045  Ella Meabon               =  -3.62      307  |   -2.45 3107 |   -1.18 2675 |  -14.48 2581 |  Colgate
3046  Dessirae Ulmer            =  -3.64      158  |   -1.99 2987 |   -1.64 2897 |  -29.90 3096 |  Cal Poly
3047  Vanessa Wimberly          =  -3.64      294  |   -1.98 2980 |   -1.66 2909 |  -23.82 2955 |  Alabama A&M
3048  Dezuray McGill            =  -3.64      232  |   -2.14 3035 |   -1.50 2845 |  -16.21 2663 |  North Florida
3049  Triniti Ralston           =  -3.64      285  |   -2.34 3087 |   -1.30 2751 |  -26.61 3040 |  Bellarmine
3050  Janae Tyler               =  -3.64      177  |   -1.55 2774 |   -2.10 3041 |  -27.96 3069 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Janessa Williams          =  -3.65      342  |   -1.71 2860 |   -1.94 3000 |  -17.11 2702 |  LIU
3052  Caitlin Lord              =  -3.65      107  |   -2.19 3057 |   -1.46 2829 |  -37.08 3166 |  A&M-Corpus Christi
3053  Kailyn Berry              =  -3.66      279  |   -1.64 2814 |   -2.02 3020 |  -22.63 2921 |  Long Beach St.
3054  DeAvion Wilson            =  -3.67      343  |   -1.74 2882 |   -1.92 2996 |  -33.49 3134 |  Texas Southern
3055  Lamaria Estridge          =  -3.67      270  |   -1.33 2648 |   -2.34 3101 |  -21.78 2886 |  Saint Peter's
3056  Sidney Skrobot            =  -3.68      147  |   -3.16 3175 |   -0.52 2133 |  -26.18 3026 |  Western Ill.
3057  Faye Williams             =  -3.69      253  |   -2.61 3130 |   -1.08 2617 |  -26.13 3023 |  Southeast Mo. St.
3058  Ixana Winters             =  -3.70      390  |   -1.64 2820 |   -2.05 3029 |  -25.55 3012 |  Mississippi Val.
3059  Sana'a Garrett            =  -3.71      305  |   -1.50 2750 |   -2.21 3074 |  -24.64 2983 |  Norfolk St.
3060  Sierra Chambers           =  -3.71      385  |   -1.84 2924 |   -1.88 2985 |  -12.07 2461 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Sophia Zufelt             =  -3.74      287  |   -1.55 2775 |   -2.19 3063 |  -18.80 2777 |  Utah Tech
3062  Alana Shields             =  -3.75      199  |   -1.69 2850 |   -2.06 3031 |  -37.70 3172 |  Prairie View
3063  Lauren Nelson             =  -3.75      222  |   -1.74 2880 |   -2.01 3014 |  -42.58 3187 |  Alcorn
3064  Jaida Helm                =  -3.75      281  |   -1.19 2582 |   -2.56 3132 |  -30.25 3100 |  Delaware St.
3065  Demya Porter              =  -3.76      219  |   -2.25 3076 |   -1.50 2844 |  -37.60 3171 |  Southern U.
3066  Reese Roggenburk          =  -3.77      262  |   -2.65 3133 |   -1.12 2643 |  -26.42 3033 |  Stonehill
3067  Mackenzie Joseph          =  -3.77      169  |   -2.09 3022 |   -1.68 2914 |  -34.22 3144 |  LSU New Orleans
3068  Keona McGee               =  -3.79      421  |   -1.10 2508 |   -2.68 3150 |  -23.26 2938 |  Chicago St.
3069  TRINITY.BUTLER            =  -3.79      272  |   -2.23 3070 |   -1.56 2867 |  -16.03 2653 |  South Carolina St.
3070  Sophia Ross               =  -3.79      146  |   -2.57 3127 |   -1.22 2705 |  -27.83 3065 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Persais Williams          =  -3.80      235  |   -2.43 3105 |   -1.36 2779 |  -25.08 2999 |  Florida A&M
3072  Jamie Kent                =  -3.80      405  |   -1.44 2718 |   -2.36 3104 |  -22.79 2925 |  Merrimack
3073  Gaia Castelli             =  -3.81      261  |   -1.65 2824 |   -2.16 3056 |  -27.46 3059 |  Northern Ky.
3074  Princess Anderson         =  -3.81      346  |   -2.15 3040 |   -1.65 2904 |  -27.50 3060 |  Grambling
3075  Nihoa Dunn                =  -3.85      314  |   -0.66 2175 |   -3.19 3185 |  -23.82 2956 |  Portland St.
3076  Annarose Tyre             =  -3.85      440  |   -1.10 2507 |   -2.75 3157 |  -12.62 2487 |  West Florida
3077  Maja Dilen                =  -3.87      240  |   -1.61 2798 |   -2.26 3087 |  -24.67 2985 |  Wright St.
3078  Jailynn Clayton           =  -3.87      303  |   -2.96 3162 |   -0.92 2503 |  -24.96 2995 |  UMES
3079  Noelle Hubert             =  -3.88      364  |   -2.43 3104 |   -1.45 2821 |  -25.61 3014 |  Northern Ky.
3080  Kati Ollilainen           =  -3.89      346  |   -3.13 3173 |   -0.76 2348 |  -19.23 2795 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Sarah Hurley              =  -3.89      251  |   -1.69 2852 |   -2.20 3070 |  -13.69 2536 |  Cleveland St.
3082  Lucia Chico Fernandez     =  -3.91      128  |   -1.73 2870 |   -2.19 3064 |  -36.45 3155 |  Long Beach St.
3083  Jade Campbell             =  -3.93      146  |   -2.01 2993 |   -1.93 2998 |  -38.77 3177 |  Niagara
3084  Aunyai' Deere             =  -3.94      318  |   -1.90 2952 |   -2.04 3025 |  -24.60 2979 |  Chicago St.
3085  Bray'ana Miles            =  -3.94      495  |   -2.51 3120 |   -1.43 2811 |  -23.53 2944 |  Coppin St.
3086  Mia Smith                 =  -3.96      175  |   -1.87 2942 |   -2.08 3037 |  -28.05 3071 |  Lipscomb
3087  Lenora Nkangwen           =  -3.97      204  |   -2.84 3154 |   -1.13 2646 |  -31.78 3117 |  Mount St. Mary's
3088  Kiyla Fowler              =  -3.97      233  |   -1.43 2712 |   -2.54 3130 |  -28.33 3076 |  Mount St. Mary's
3089  Favour Anyaele            =  -4.00      313  |   -3.24 3182 |   -0.76 2351 |  -21.26 2870 |  Stetson
3090  Alana Powell              =  -4.00      433  |   -2.48 3112 |   -1.52 2853 |  -22.58 2918 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Marina Artero             =  -4.00      462  |   -2.47 3111 |   -1.53 2855 |  -23.96 2962 |  Evansville
3092  Dejah Morris              =  -4.01      219  |   -1.86 2939 |   -2.14 3053 |  -37.57 3169 |  Texas Southern
3093  Tacko Sy                  =  -4.04      144  |   -1.85 2932 |   -2.19 3066 |  -40.55 3183 |  Bellarmine
3094  Blessing Teamer           =  -4.05      179  |   -2.25 3075 |   -1.79 2953 |  -34.62 3147 |  Little Rock
3095  Leigha Acoff              =  -4.05      211  |   -1.65 2823 |   -2.41 3111 |  -33.22 3129 |  Bellarmine
3096  Jordan Jackson            =  -4.06      385  |   -0.56 2095 |   -3.49 3194 |  -18.01 2736 |  Houston Christian
3097  Terren Coffil             =  -4.06      387  |   -1.01 2429 |   -3.05 3178 |  -20.70 2855 |  South Alabama
3098  Amanda Baumgarte          =  -4.07      355  |   -2.36 3091 |   -1.71 2923 |  -11.32 2415 |  Manhattan
3099  Asia Wilson               =  -4.08      339  |   -1.39 2686 |   -2.68 3151 |  -14.08 2557 |  Buffalo
3100  Madison Holden            =  -4.08      350  |   -0.74 2230 |   -3.35 3192 |  -26.03 3020 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Samari Taylor             =  -4.10      372  |   -1.85 2935 |   -2.25 3085 |  -27.01 3051 |  Coppin St.
3102  Hillary Offing            =  -4.11      199  |   -1.73 2872 |   -2.38 3107 |  -20.34 2840 |  Valparaiso
3103  Payton Futch              =  -4.13      204  |   -2.16 3044 |   -1.97 3007 |  -26.64 3041 |  Little Rock
3104  Violeta Rojas             =  -4.13      279  |   -2.31 3080 |   -1.82 2965 |  -27.12 3053 |  Niagara
3105  Addison Melton            =  -4.13      365  |   -1.39 2682 |   -2.75 3156 |  -20.69 2853 |  Tennessee St.
3106  Makayla Legette           =  -4.14      361  |   -2.71 3140 |   -1.43 2809 |  -26.07 3021 |  Gardner-Webb
3107  LaNicia Parker            =  -4.14      326  |   -1.78 2899 |   -2.36 3105 |  -20.97 2865 |  UNC Asheville
3108  Aaliyah Youngblood        =  -4.14      411  |   -0.25 1796 |   -3.89 3199 |   -9.53 2277 |  Indiana St.
3109  Tajenae Gooden            =  -4.15      350  |   -0.50 2024 |   -3.65 3197 |  -31.16 3106 |  LSU New Orleans
3110  Rosie Akot                =  -4.15      164  |   -3.23 3181 |   -0.92 2505 |  -31.65 3114 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Micah Cooper              =  -4.16      240  |   -1.12 2528 |   -3.04 3176 |  -32.70 3127 |  Southeastern La.
3112  Leekaya Burke Perryman    =  -4.19      137  |   -1.64 2818 |   -2.54 3131 |  -35.35 3151 |  Omaha
3113  Mariam Alowonle           =  -4.19      159  |   -2.05 3011 |   -2.14 3050 |  -43.37 3192 |  Grambling
3114  Katie Leonard             =  -4.24      291  |   -1.97 2978 |   -2.27 3091 |  -15.94 2647 |  Cornell
3115  Jaela Smith               =  -4.25      233  |   -2.33 3083 |   -1.92 2997 |  -42.91 3189 |  Alcorn
3116  Becca Milon               =  -4.26      289  |   -2.06 3016 |   -2.19 3068 |  -23.38 2941 |  Northwestern St.
3117  Layla Mapp                =  -4.26      125  |   -1.73 2874 |   -2.53 3129 |  -46.10 3194 |  Wagner
3118  Sylia Vigka               =  -4.28      105  |   -2.12 3026 |   -2.16 3057 |  -50.17 3199 |  Wagner
3119  Valentina Saric           =  -4.28      369  |   -3.56 3193 |   -0.72 2312 |  -24.29 2969 |  Mount St. Mary's
3120  Taryn Thompson            =  -4.28      241  |   -2.57 3126 |   -1.72 2928 |  -31.80 3118 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Gabrielle Edo             =  -4.29      241  |   -2.83 3153 |   -1.46 2828 |  -33.96 3139 |  LSU New Orleans
3122  Coumba Keita              =  -4.34      224  |   -3.71 3198 |   -0.63 2228 |  -31.63 3113 |  Bellarmine
3123  Sille-Liis Mölder         =  -4.35      253  |   -2.21 3066 |   -2.14 3049 |  -23.73 2952 |  A&M-Corpus Christi
3124  Jazlyn Johnson            =  -4.36      127  |   -1.75 2889 |   -2.61 3142 |  -49.85 3198 |  Alcorn
3125  Janai Jordan              =  -4.38      345  |   -2.52 3121 |   -1.86 2981 |  -15.54 2631 |  West Florida
3126  Nseije Ortiz              =  -4.39      277  |   -3.12 3171 |   -1.28 2740 |  -20.88 2859 |  CSU Bakersfield
3127  Abigail Shoff             =  -4.42      332  |   -2.20 3060 |   -2.22 3078 |  -20.29 2838 |  Saint Mary's (CA)
3128  Rhian Comery              =  -4.42      401  |   -0.26 1810 |   -4.16 3203 |  -27.11 3052 |  LSU New Orleans
3129  Jah'Nae Stevens           =  -4.42      145  |   -1.82 2919 |   -2.60 3140 |  -32.52 3125 |  Central Conn. St.
3130  Johari Hall               =  -4.42      156  |   -1.58 2789 |   -2.84 3163 |  -31.52 3111 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  CHASE.THOMAS              =  -4.43      534  |   -2.34 3089 |   -2.09 3038 |  -12.59 2485 |  South Carolina St.
3132  Zara Sestan               =  -4.43      403  |   -3.63 3195 |   -0.80 2393 |  -26.36 3032 |  Charleston So.
3133  Jada Landers              =  -4.43      209  |   -2.86 3156 |   -1.57 2876 |  -38.75 3176 |  Texas Southern
3134  Chrishunti Walker         =  -4.45      139  |   -2.71 3141 |   -1.74 2934 |  -52.30 3202 |  Alcorn
3135  Dacarra Ward              =  -4.48      278  |   -2.13 3030 |   -2.35 3103 |  -25.29 3003 |  Southeast Mo. St.
3136  Valentina Vrcan           =  -4.50      323  |   -1.99 2986 |   -2.50 3126 |  -20.81 2857 |  Central Conn. St.
3137  Dzenifera Rieksta         =  -4.52      244  |   -2.10 3023 |   -2.42 3115 |  -31.74 3115 |  Northern Ky.
3138  Agatha Agba               =  -4.56      191  |   -2.43 3101 |   -2.13 3048 |  -39.65 3179 |  Wagner
3139  Courtney Swider           =  -4.58      179  |   -2.13 3032 |   -2.45 3117 |  -25.50 3009 |  Wofford
3140  Avani Tella               =  -4.61      273  |   -3.59 3194 |   -1.02 2577 |  -13.76 2541 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Talia Zurinskas           =  -4.62      118  |   -1.85 2934 |   -2.76 3160 |  -36.61 3160 |  Lafayette
3142  Olivia Borsutzki          =  -4.63      324  |   -2.78 3151 |   -1.85 2978 |  -27.82 3064 |  Merrimack
3143  Alaina Nettles            =  -4.63      133  |   -1.79 2907 |   -2.84 3164 |  -43.22 3190 |  Charleston So.
3144  Eboni Clay                =  -4.64      444  |   -3.66 3196 |   -0.99 2549 |  -27.33 3057 |  N.C. Central
3145  Niah Rhodes               =  -4.65      317  |   -0.72 2217 |   -3.93 3200 |  -23.11 2933 |  Florida A&M
3146  Asha Walker               =  -4.65      172  |   -2.53 3124 |   -2.12 3046 |  -31.85 3120 |  A&M-Corpus Christi
3147  Genesis Schneeberg        =  -4.66      303  |   -2.29 3079 |   -2.37 3106 |  -23.59 2947 |  Campbell
3148  Zainab Olalekan           =  -4.67      192  |   -1.78 2903 |   -2.88 3167 |  -19.23 2796 |  UTEP
3149  Taylor Crawford           =  -4.68      150  |   -1.73 2871 |   -2.96 3174 |  -37.60 3170 |  Mississippi Val.
3150  Sophie Locatelli          =  -4.71      448  |   -3.03 3169 |   -1.68 2913 |  -19.21 2793 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Alisha Nunley             =  -4.72      226  |   -3.34 3189 |   -1.38 2787 |  -43.28 3191 |  Southern U.
3152  Delaney Cooper            =  -4.75      205  |   -2.56 3125 |   -2.19 3067 |  -33.30 3130 |  Coppin St.
3153  Chloe Crawford            =  -4.75      206  |   -2.15 3038 |   -2.61 3141 |  -36.46 3156 |  N.C. Central
3154  Mahogany Cottingham       =  -4.76      280  |   -3.86 3200 |   -0.90 2495 |  -32.59 3126 |  Delaware St.
3155  Kayce Hyman               =  -4.78      293  |   -2.76 3147 |   -2.02 3016 |  -29.73 3093 |  Bellarmine
3156  Amira Ofunniyin           =  -4.78      228  |   -2.76 3146 |   -2.03 3022 |  -32.14 3122 |  Gardner-Webb
3157  Jordan Brooks             =  -4.79      247  |   -2.33 3084 |   -2.46 3118 |  -30.77 3103 |  Gardner-Webb
3158  Diamond Fields            =  -4.79      188  |   -2.68 3137 |   -2.11 3044 |  -15.26 2620 |  St. Bonaventure
3159  Jayla Cornelius           =  -4.79      322  |   -2.16 3047 |   -2.63 3143 |  -37.37 3167 |  Texas Southern
3160  Bryana Block              =  -4.79      441  |   -3.32 3188 |   -1.47 2836 |  -28.10 3073 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Kaylie Carr               =  -4.80      261  |   -2.49 3114 |   -2.31 3098 |  -35.92 3153 |  Prairie View
3162  Jayden Scott              =  -4.81      422  |   -1.65 2825 |   -3.16 3182 |  -23.37 2940 |  Evansville
3163  Jailenn Green             =  -4.86      231  |   -2.23 3073 |   -2.63 3145 |  -33.69 3136 |  Central Mich.
3164  Gabby Sweeney             =  -4.89      218  |   -2.80 3152 |   -2.09 3040 |  -14.00 2552 |  Rider
3165  Emerson Thompson          =  -4.91      295  |   -2.64 3132 |   -2.27 3089 |  -23.86 2958 |  Campbell
3166  Destinie Gordon           =  -4.92      407  |   -2.50 3117 |   -2.42 3113 |  -27.21 3055 |  LSU New Orleans
3167  Rylee Sagester            =  -4.94      336  |   -1.60 2796 |   -3.34 3190 |  -24.49 2974 |  Wright St.
3168  Shiriah Harris            =  -4.94      253  |   -3.16 3177 |   -1.78 2946 |  -31.25 3108 |  Gardner-Webb
3169  Mihjae Hayes              =  -4.95      470  |   -1.75 2891 |   -3.20 3187 |  -28.56 3081 |  Morgan St.
3170  Saray White               =  -5.02      171  |   -2.23 3072 |   -2.79 3162 |  -24.99 2996 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jacque Giron              =  -5.02      213  |   -3.25 3183 |   -1.77 2943 |  -40.66 3184 |  Prairie View
3172  Ja'la Douglas             =  -5.04      340  |   -2.38 3095 |   -2.66 3147 |  -30.95 3105 |  Mississippi Val.
3173  Jada Johnson              =  -5.12      121  |   -1.56 2780 |   -3.55 3195 |  -51.12 3201 |  Wagner
3174  Sierra Patricio           =  -5.13      316  |   -2.85 3155 |   -2.28 3092 |  -25.13 3000 |  Saint Peter's
3175  Telynn Lee-Rose           =  -5.15      380  |   -2.92 3159 |   -2.23 3079 |  -29.07 3088 |  Mississippi Val.
3176  Iva Cholakoska            =  -5.17      240  |   -2.50 3118 |   -2.67 3148 |  -34.15 3142 |  Charleston So.
3177  Skye Pepp                 =  -5.18      383  |   -3.18 3178 |   -2.00 3012 |  -29.98 3097 |  Delaware St.
3178  Sophia Edwin              =  -5.19      462  |   -3.02 3167 |   -2.17 3060 |  -26.45 3037 |  LSU New Orleans
3179  Joi Williams              =  -5.20      366  |   -3.30 3187 |   -1.90 2990 |  -25.99 3018 |  Merrimack
3180  Sydnei Marshall           =  -5.23      400  |   -1.88 2945 |   -3.34 3191 |  -29.48 3092 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Sofia Ekh                 =  -5.44      387  |   -3.12 3172 |   -2.31 3097 |  -28.06 3072 |  Charleston So.
3182  Grace Strickland          =  -5.44      286  |   -2.96 3163 |   -2.48 3120 |  -39.70 3180 |  Texas Southern
3183  Victoria Morris           =  -5.55      544  |   -2.92 3157 |   -2.63 3144 |  -26.45 3035 |  N.C. Central
3184  Alyssa Febres             =  -5.57      277  |   -2.48 3113 |   -3.08 3180 |  -26.89 3049 |  Presbyterian
3185  Alivia Landy              =  -5.57      279  |   -4.61 3201 |   -0.96 2531 |  -37.75 3173 |  Wagner
3186  Jalyn Moore               =  -5.58      366  |   -2.70 3139 |   -2.88 3166 |  -26.13 3024 |  Niagara
3187  Lauren Cummings           =  -5.76      240  |   -2.42 3100 |   -3.34 3189 |  -36.70 3161 |  Charleston So.
3188  Eva Andrews               =  -5.81      347  |   -2.16 3046 |   -3.65 3196 |  -28.33 3077 |  Mount St. Mary's
3189  Fatime Seck               =  -5.82      111  |   -1.97 2977 |   -3.85 3198 |  -62.94 3203 |  Alcorn
3190  Joyce Mulumba             =  -5.90      270  |   -3.02 3166 |   -2.89 3168 |  -37.05 3164 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Jada Morgan               =  -5.95      213  |   -2.97 3164 |   -2.98 3175 |  -49.06 3196 |  Alcorn
3192  Sami Mancini              =  -6.12      242  |   -1.99 2985 |   -4.13 3202 |  -33.72 3137 |  Utah St.
3193  Skylah Kemp               =  -6.14      282  |   -2.13 3029 |   -4.01 3201 |  -36.35 3154 |  Delaware St.
3194  Mia Carter                =  -6.16      277  |   -3.29 3186 |   -2.87 3165 |  -31.20 3107 |  Chicago St.
3195  Jisca Bila                =  -6.16      222  |   -2.73 3145 |   -3.44 3193 |  -38.58 3175 |  Niagara
3196  Kenya Ramsey              =  -6.17      169  |   -3.49 3191 |   -2.68 3149 |  -49.66 3197 |  Morgan St.
3197  Chardae Rumph             =  -6.21      275  |   -3.26 3184 |   -2.95 3173 |  -37.08 3165 |  Morgan St.
3198  Jillian Dingler           =  -6.22      442  |   -3.70 3197 |   -2.52 3128 |  -21.76 2885 |  Central Conn. St.
3199  Shrouq Amer               =  -6.34      374  |   -3.44 3190 |   -2.90 3169 |  -33.85 3138 |  N.C. Central
3200  Janna Dauer               =  -6.43      166  |   -3.71 3199 |   -2.72 3154 |  -50.77 3200 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Kaiden Kreinhagen         =  -6.47      503  |   -3.16 3176 |   -3.32 3188 |  -26.09 3022 |  Evansville
3202  Lana Beslic               =  -7.24      292  |   -4.64 3202 |   -2.60 3138 |  -41.44 3185 |  Wagner
3203  Marisa Gant               =  -7.35      355  |   -4.77 3203 |   -2.58 3135 |  -31.50 3110 |  Chicago St.
```
