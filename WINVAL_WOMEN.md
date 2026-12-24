# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-23. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 23 Wednesday, 2216 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.26      480  |   +6.08    5 |   +4.18    5 |  +49.17    3 |  LSU
   2  Jada Williams             =  +9.90      472  |   +5.39   10 |   +4.51    2 |  +48.96    4 |  LSU
   3  JuJu Watkins              =  +9.19      473  |   +4.44   33 |   +4.75    1 |  +30.31  113 |  Southern California
   4  Olivia Olson              =  +9.00      378  |   +5.19   14 |   +3.81   13 |  +43.92   13 |  Michigan
   5  Aubrey Galvan             =  +8.83      447  |   +6.09    4 |   +2.74   88 |  +37.18   43 |  Vanderbilt
   6  Ajsa Sivka                =  +8.82      348  |   +5.13   15 |   +3.69   17 |  +42.27   22 |  Kentucky
   7  Tessa Johnson             =  +8.81      443  |   +6.33    1 |   +2.48  122 |  +32.31   87 |  South Carolina
   8  Syla Swords               =  +8.71      387  |   +5.04   17 |   +3.67   18 |  +42.81   18 |  Michigan
   9  Saniyah Hall              =  +8.43      415  |   +4.53   28 |   +3.90   11 |  +32.06   90 |  Southern California
  10  Jayda Clark               =  +8.42      407  |   +5.06   16 |   +3.37   29 |  +38.39   36 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.34      356  |   +6.23    2 |   +2.12  207 |  +41.54   25 |  Texas
  12  Grace Knox                =  +8.31      370  |   +4.26   42 |   +4.06    8 |  +51.67    1 |  LSU
  13  Te'Yala Delfosse          =  +8.25      369  |   +4.85   20 |   +3.40   26 |  +42.57   20 |  Michigan
  14  Zamareya Jones            =  +8.23      418  |   +5.21   13 |   +3.03   51 |  +34.77   61 |  Louisville
  15  Jenica Lewis              =  +7.97      405  |   +5.68    8 |   +2.29  157 |  +24.76  217 |  Notre Dame
  16  Joyce Edwards             =  +7.87      386  |   +5.89    7 |   +1.97  253 |  +33.13   78 |  South Carolina
  17  Tajianna Roberts          =  +7.83      456  |   +4.89   19 |   +2.94   58 |  +32.64   85 |  Louisville
  18  Sarah Strong              =  +7.78      494  |   +4.44   34 |   +3.34   33 |  +15.47  487 |  UConn
  19  Yuting Deng               =  +7.75      375  |   +6.21    3 |   +1.54  397 |  +28.75  142 |  Oklahoma St.
  20  Madison Booker            =  +7.66      461  |   +4.96   18 |   +2.70   94 |  +34.64   65 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallas Loughridge         =  +7.59      305  |   +5.33   11 |   +2.26  165 |  +44.12   10 |  Michigan
  22  Mikayla Blakes            =  +7.54      465  |   +4.31   38 |   +3.23   40 |  +34.20   70 |  Vanderbilt
  23  Agot Makeer               =  +7.51      386  |   +5.91    6 |   +1.60  380 |  +30.14  116 |  South Carolina
  24  Kendall Dudley            =  +7.48      330  |   +4.58   27 |   +2.90   61 |  +43.00   17 |  Michigan
  25  Jerzy Robinson            =  +7.22      307  |   +4.25   43 |   +2.97   55 |  +34.56   67 |  South Carolina
  26  Chloe Kitts               =  +7.16      325  |   +3.78   63 |   +3.37   27 |  +32.83   81 |  South Carolina
  27  Gabby Minus               =  +7.14      345  |   +4.21   44 |   +2.93   60 |  +34.95   60 |  Tennessee
  28  Bryanna Preston           =  +7.13      356  |   +4.78   23 |   +2.35  143 |  +35.49   55 |  Texas
  29  Donovyn Hunter            =  +7.04      402  |   +3.55   85 |   +3.49   25 |  +21.29  305 |  UCLA
  30  Clara Strack              =  +7.02      310  |   +3.46   90 |   +3.56   23 |  +41.85   23 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Imari Berry               =  +6.99      380  |   +4.60   26 |   +2.38  135 |  +36.13   48 |  Louisville
  32  Avery Howell              =  +6.97      358  |   +4.76   24 |   +2.21  177 |  +33.54   74 |  Washington
  33  Jaloni Cambridge          =  +6.92      431  |   +5.26   12 |   +1.66  364 |  +26.17  194 |  Ohio St.
  34  Gal Raviv                 =  +6.91      501  |   +3.67   78 |   +3.25   38 |  +24.38  228 |  Miami (FL)
  35  Jadyn Wooten              =  +6.91      429  |   +4.51   29 |   +2.40  128 |  +32.76   82 |  TCU
  36  Hannah Hidalgo            =  +6.88      490  |   +4.79   22 |   +2.09  213 |  +22.09  286 |  Notre Dame
  37  Jovana Popovic            =  +6.87      495  |   +3.99   58 |   +2.89   65 |  +13.59  564 |  UConn
  38  Kennedy Smith             =  +6.79      433  |   +3.74   69 |   +3.05   49 |  +28.07  152 |  Southern California
  39  Laci Steele               =  +6.78      279  |   +2.39  248 |   +4.39    3 |  +33.02   80 |  Wisconsin
  40  Elif Istanbulluoglu       =  +6.74      327  |   +2.88  156 |   +3.85   12 |  +35.93   50 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  MiLaysia Fulwiley         =  +6.72      343  |   +3.43   94 |   +3.29   35 |  +46.34    6 |  LSU
  42  Samyha Suffren            =  +6.66      375  |   +4.01   53 |   +2.65  102 |  +30.57  108 |  Virginia Tech
  43  Grace Grocholski          =  +6.66      403  |   +3.70   71 |   +2.95   56 |  +29.76  124 |  Minnesota
  44  Jazzy Davidson            =  +6.62      459  |   +4.35   36 |   +2.27  163 |  +28.08  151 |  Southern California
  45  Kathy-Emma Otto           =  +6.61      263  |   +3.01  138 |   +3.59   22 |  +35.53   54 |  Michigan St.
  46  Tianna Thompson           =  +6.55      340  |   +4.16   45 |   +2.39  131 |  +35.47   56 |  Baylor
  47  Gretchen Dolan            =  +6.49      327  |   +4.16   46 |   +2.33  147 |  +41.77   24 |  Illinois
  48  Riley Nelson              =  +6.47      272  |   +2.37  258 |   +4.10    7 |  +20.24  338 |  Duke
  49  Destiny Jackson           =  +6.46      266  |   +3.67   77 |   +2.79   80 |  +47.22    5 |  Illinois
  50  Kate Koval                =  +6.44      366  |   +4.03   51 |   +2.41  127 |  +31.82   93 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  LeeLee Bell               =  +6.40      388  |   +3.15  123 |   +3.25   39 |  +28.87  141 |  Oklahoma
  52  Berry Wallace             =  +6.32      296  |   +5.52    9 |   +0.80  880 |  +40.66   27 |  Illinois
  53  Addy Nyemchek             =  +6.30      396  |   +4.04   49 |   +2.26  164 |  +25.70  204 |  Indiana
  54  Sayvia Sellers            =  +6.29      352  |   +4.48   31 |   +1.81  302 |  +33.02   79 |  Washington
  55  Britt Prince              =  +6.28      335  |   +3.68   76 |   +2.60  106 |  +34.98   59 |  Nebraska
  56  Sienna Betts              =  +6.25      356  |   +2.29  277 |   +3.96    9 |  +20.98  317 |  UCLA
  57  Liv McGill                =  +6.22      367  |   +4.29   41 |   +1.92  270 |  +27.03  174 |  Oklahoma St.
  58  Alana Obianozie           =  +6.18      336  |   +2.95  148 |   +3.23   41 |  +25.82  201 |  Louisiana Tech
  59  Kaylene Smikle            =  +6.17      411  |   +3.99   56 |   +2.18  185 |  +30.11  117 |  Tennessee
  60  ZaKiyah Johnson           =  +6.16      360  |   +3.46   89 |   +2.70   96 |  +49.30    2 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Tilda Trygger             =  +6.13      308  |   +3.44   93 |   +2.69   97 |  +34.59   66 |  Washington
  62  Diana Collins             =  +6.13      312  |   +2.50  232 |   +3.63   20 |  +38.59   33 |  Kentucky
  63  Mackenly Randolph         =  +6.10      306  |   +4.81   21 |   +1.29  528 |  +33.88   72 |  Louisville
  64  Trinity Turner            =  +6.05      420  |   +4.45   32 |   +1.60  382 |  +29.05  139 |  Baylor
  65  Milou van Vliet           =  +6.00      238  |   +3.62   82 |   +2.38  136 |  +26.83  175 |  Fairfield
  66  Anovia Sheals             =  +5.97      473  |   +3.23  113 |   +2.75   86 |  +13.33  576 |  George Mason
  67  Alayna West               =  +5.94      400  |   +3.25  110 |   +2.70   95 |  +32.60   86 |  Alabama
  68  Sahara Williams           =  +5.94      431  |   +3.13  126 |   +2.81   76 |  +27.71  159 |  Oklahoma
  69  KK Arnold                 =  +5.92      427  |   +3.23  112 |   +2.69   99 |  +14.43  528 |  UConn
  70  Amarachi Kimpson          =  +5.90      445  |   +3.11  131 |   +2.79   81 |  +24.50  225 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Clara Bielefeld           =  +5.89      285  |   +2.35  265 |   +3.54   24 |  +36.35   46 |  TCU
  72  Taylor Stremlow           =  +5.88      277  |   +4.00   55 |   +1.88  286 |  +28.69  143 |  Iowa
  73  Zya Vann                  =  +5.87      335  |   +3.42   95 |   +2.45  126 |  +35.06   58 |  Texas
  74  Aaliyah Crump             =  +5.82      309  |   +2.82  168 |   +3.00   52 |  +16.47  458 |  Duke
  75  Ashlynn Shade             =  +5.80      433  |   +4.50   30 |   +1.31  517 |  +13.96  551 |  UConn
  76  Chazadi Wright            =  +5.79      420  |   +3.41   97 |   +2.37  138 |  +23.88  240 |  Iowa
  77  Jordyn Jackson            =  +5.79      244  |   +3.69   73 |   +2.10  212 |  +31.71   96 |  Maryland
  78  Jacy Abii                 =  +5.78      405  |   +3.44   92 |   +2.34  146 |  +22.62  272 |  Notre Dame
  79  Leila Wells               =  +5.78      397  |   +3.01  140 |   +2.77   83 |  +28.35  147 |  Virginia Tech
  80  Monique Bobongie          =  +5.75      333  |   +2.87  159 |   +2.88   67 |  +31.62   98 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Addi Mack                 =  +5.70      365  |   +2.96  147 |   +2.75   87 |  +23.89  239 |  Maryland
  82  Amiah Hargrove            =  +5.69      250  |   +1.57  505 |   +4.12    6 |  +38.48   34 |  Nebraska
  83  Brooklyn Stewart          =  +5.68      328  |   +3.18  121 |   +2.51  114 |  +31.01  103 |  Oklahoma
  84  Kennedy Blair             =  +5.67      387  |   +3.56   84 |   +2.11  208 |  +29.30  134 |  Michigan St.
  85  Jada Eads                 =  +5.67      365  |   +3.17  122 |   +2.49  119 |  +27.53  164 |  Tennessee
  86  Allison Weidner           =  +5.66      236  |   +2.93  152 |   +2.73   89 |  +39.09   32 |  Nebraska
  87  Kylee Kitts               =  +5.63      358  |   +3.88   61 |   +1.75  329 |  +26.81  176 |  Ohio St.
  88  Alicia Tournebize         =  +5.61      166  |   +2.34  270 |   +3.27   36 |  +44.31    8 |  South Carolina
  89  Natalie Potts             =  +5.60      257  |   +3.77   64 |   +1.83  299 |  +37.45   42 |  Nebraska
  90  Taissa Queiroz            =  +5.59      289  |   +2.39  250 |   +3.21   45 |  +24.59  221 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tara Daye                 =  +5.57      425  |   +3.77   66 |   +1.80  305 |  +26.65  178 |  Rutgers
  92  Kate Harpring             =  +5.52      399  |   +3.28  107 |   +2.24  171 |  +18.02  412 |  North Carolina
  93  Uche Izoje                =  +5.52      376  |   +2.71  189 |   +2.80   77 |  +20.21  340 |  Syracuse
  94  Ahnay Adams               =  +5.48      433  |   +3.14  125 |   +2.34  145 |  +24.42  226 |  Miami (FL)
  95  Zahirah Walton            =  +5.47      376  |   +2.79  174 |   +2.68  101 |  +20.07  343 |  West Virginia
  96  McKenna Woliczko          =  +5.46      335  |   +4.65   25 |   +0.81  871 |  +27.39  169 |  Iowa
  97  Emely Rodriguez           =  +5.45      313  |   +1.71  449 |   +3.74   14 |  +20.81  322 |  Syracuse
  98  Amari Whiting             =  +5.43      321  |   +1.80  420 |   +3.63   21 |  +26.27  191 |  Iowa
  99  Fadima Tall               =  +5.42      409  |   +3.96   59 |   +1.46  441 |  +12.31  613 |  Princeton
 100  Asia Boone                =  +5.40      330  |   +3.11  130 |   +2.29  158 |  +36.66   45 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Natalie Kussow            =  +5.39      395  |   +4.34   37 |   +1.05  683 |  +28.47  145 |  Minnesota
 102  Laila Reynolds            =  +5.37      329  |   +2.00  361 |   +3.37   28 |  +42.33   21 |  LSU
 103  Sophia Vital              =  +5.34      424  |   +3.03  136 |   +2.31  152 |  +19.75  349 |  Rhode Island
 104  Ava Heiden                =  +5.32      316  |   +1.99  365 |   +3.33   34 |  +26.77  177 |  Iowa
 105  Maddie Webber             =  +5.31      300  |   +3.30  105 |   +2.01  243 |  +39.54   31 |  Illinois
 106  Tamar Singer              =  +5.30      507  |   +1.60  496 |   +3.70   16 |  +25.73  203 |  Butler
 107  Devin Coppinger           =  +5.28      357  |   +4.00   54 |   +1.27  538 |  +30.72  106 |  Washington
 108  Talaysia Cooper           =  +5.27      366  |   +1.55  519 |   +3.71   15 |  +24.74  218 |  Ole Miss
 109  Jordan Lee                =  +5.24      427  |   +2.84  165 |   +2.40  129 |  +27.55  162 |  South Carolina
 110  Zakiya Stephenson         =  +5.23      413  |   +2.34  269 |   +2.89   63 |  +17.58  423 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Favour Nwaedozi           =  +5.21      341  |   +3.40   99 |   +1.81  303 |  +26.30  187 |  Mississippi St.
 112  Ashlyn Watkins            =  +5.18      288  |   +2.35  260 |   +2.82   74 |  +30.37  112 |  South Carolina
 113  Toby Fournier             =  +5.17      271  |   +2.24  286 |   +2.93   59 |  +16.21  466 |  Duke
 114  Libby Fandel              =  +5.15      459  |   +3.48   87 |   +1.67  361 |  +11.51  645 |  Kansas
 115  Lena Girardi              =  +5.14      393  |   +2.85  163 |   +2.29  161 |  +18.65  391 |  Utah
 116  McKinna Brackens          =  +5.14      421  |   +3.64   80 |   +1.50  423 |  +24.40  227 |  Arizona St.
 117  Theryn Hallock            =  +5.12      277  |   +2.48  235 |   +2.64  103 |  +31.79   94 |  Michigan St.
 118  Courtney Ogden            =  +5.11      246  |   +1.46  565 |   +3.66   19 |  +40.60   28 |  Michigan
 119  Jade Tillman              =  +5.09      269  |   +3.10  133 |   +2.00  249 |  +28.09  150 |  Ole Miss
 120  Gia Cooke                 =  +5.09      408  |   +3.77   65 |   +1.32  504 |  +19.01  373 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Solè Williams             =  +5.09      384  |   +3.69   74 |   +1.40  464 |  +18.64  392 |  Florida St.
 122  Laila Hull                =  +5.08      264  |   +2.78  176 |   +2.30  155 |  +24.57  223 |  North Carolina
 123  Daniela Abies             =  +5.08      399  |   +3.39  100 |   +1.69  356 |  +21.46  299 |  St. John's (NY)
 124  Shaila Nde                =  +5.04      427  |   +2.65  197 |   +2.39  133 |  +19.18  364 |  Kansas St.
 125  Lanie Grant               =  +5.04      375  |   +3.99   57 |   +1.05  682 |  +29.32  131 |  TCU
 126  Maya Makalusky            =  +5.02      324  |   +3.02  137 |   +2.00  247 |  +27.67  160 |  Indiana
 127  Lizzy Spaight             =  +5.01      164  |   +2.83  166 |   +2.17  187 |  +44.08   11 |  Texas
 128  Jessica Dimaro            =  +5.00      260  |   +2.05  346 |   +2.95   57 |  +30.45  110 |  Virginia Tech
 129  Kailey Woolston           =  +4.99      411  |   +2.84  164 |   +2.15  202 |  +20.80  323 |  BYU
 130  Jessie-May Hall           =  +4.98      304  |   +4.29   40 |   +0.68  980 |  +29.95  121 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Guyton            =  +4.94      304  |   +4.36   35 |   +0.58 1055 |  +37.78   41 |  Illinois
 132  Aaliyah Chavez            =  +4.94      390  |   +2.23  288 |   +2.71   92 |  +22.11  282 |  Oklahoma
 133  Sara Sambolic             =  +4.92      200  |   +2.75  182 |   +2.17  188 |  +35.89   51 |  Michigan St.
 134  Naomi White               =  +4.92      372  |   +2.90  155 |   +2.02  241 |  +26.06  199 |  Tennessee
 135  Blanca Quinonez           =  +4.92      349  |   +1.87  400 |   +3.04   50 |  +13.69  559 |  UConn
 136  Claire Johnson            =  +4.90      363  |   +2.96  146 |   +1.94  262 |  +19.40  357 |  Murray St.
 137  Me'Arah O'Neal            =  +4.87      294  |   +2.12  322 |   +2.76   85 |  +38.44   35 |  Kentucky
 138  KK Bransford              =  +4.87      352  |   +2.37  255 |   +2.50  116 |  +18.35  403 |  UCLA
 139  Karlee White              =  +4.85      386  |   +3.63   81 |   +1.21  571 |   +8.30  817 |  Harvard
 140  Audi Crooks               =  +4.80      368  |   +2.94  150 |   +1.86  293 |  +24.22  229 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taliyah Henderson         =  +4.80      334  |   +1.95  378 |   +2.85   68 |  +21.23  308 |  Clemson
 142  Kate Sears                =  +4.79      352  |   +3.10  132 |   +1.69  352 |  +27.97  153 |  Virginia Tech
 143  Kennedy Simpson           =  +4.78      249  |   +2.61  207 |   +2.18  186 |  +29.51  128 |  Tulane
 144  Lety Vasconcelos          =  +4.78      205  |   +1.56  514 |   +3.22   42 |  +45.28    7 |  Illinois
 145  Jasmine Brown-Hagger      =  +4.76      296  |   +1.96  372 |   +2.79   79 |  +39.55   30 |  Illinois
 146  Madison Francis           =  +4.71      373  |   +3.82   62 |   +0.89  808 |  +23.68  246 |  Mississippi St.
 147  Kennedie Shuler           =  +4.69      393  |   +2.73  187 |   +1.96  257 |  +10.00  719 |  Oregon St.
 148  Ava Watson                =  +4.67      399  |   +2.52  228 |   +2.16  197 |  +22.57  273 |  Ohio St.
 149  Clara Silva               =  +4.66      376  |   +2.63  200 |   +2.03  239 |  +29.54  127 |  TCU
 150  Diawna Carter-Hartley     =  +4.65      293  |   +2.74  184 |   +1.91  279 |  +13.14  584 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Naomi Jones               =  +4.65      310  |   +3.06  135 |   +1.59  383 |  +30.20  114 |  Alabama
 152  Mia Woolfolk              =  +4.60      359  |   +2.39  246 |   +2.21  178 |  +32.24   88 |  Vanderbilt
 153  Gisella Maul              =  +4.58      354  |   +2.69  193 |   +1.89  284 |  +20.88  320 |  California
 154  Savannah Swords           =  +4.57      291  |   +3.22  114 |   +1.35  491 |  +33.67   73 |  Kentucky
 155  Skye Belker               =  +4.53      402  |   +1.65  475 |   +2.88   66 |  +11.59  642 |  Princeton
 156  Mia Pauldo                =  +4.53      509  |   +3.39  101 |   +1.14  623 |  +22.73  268 |  Rutgers
 157  Alex-Anne Bessette        =  +4.52      241  |   +3.25  108 |   +1.27  535 |  +23.07  261 |  Iowa St.
 158  Sara Okeke                =  +4.50      315  |   +4.12   47 |   +0.38 1224 |  +30.17  115 |  Southern California
 159  Rashunda Jones            =  +4.50      433  |   +2.59  209 |   +1.91  280 |  +23.12  257 |  Arizona St.
 160  Bri McDaniel              =  +4.47      286  |   +2.00  360 |   +2.47  123 |  +19.69  351 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Aniya Trent               =  +4.46      344  |   +2.59  208 |   +1.86  292 |  +27.55  163 |  Virginia Tech
 162  Tzoana Tampakou           =  +4.45      260  |   +1.96  371 |   +2.48  120 |  +23.11  259 |  Kansas St.
 163  Ashley Sofilkanich        =  +4.44      206  |   +2.05  344 |   +2.40  130 |  +43.10   16 |  Michigan
 164  Gina Garcia               =  +4.44      432  |   +3.06  134 |   +1.37  481 |  +18.17  407 |  Kansas St.
 165  Gianna Corbitt            =  +4.43      325  |   +1.83  411 |   +2.60  108 |  +24.02  234 |  Miami (FL)
 166  Aaliyah Moore             =  +4.43      283  |   +2.35  266 |   +2.08  216 |  +26.16  195 |  Tennessee
 167  Anna Minaeva              =  +4.40      237  |   +2.17  310 |   +2.24  173 |  +43.30   15 |  LSU
 168  Desiree Wooten            =  +4.40      485  |   +2.52  223 |   +1.88  287 |  +12.55  608 |  NC State
 169  Autumn Fleary             =  +4.39      281  |   +2.47  236 |   +1.92  276 |  +14.44  527 |  Duke
 170  Kennedy Fauntleroy        =  +4.38      386  |   +2.99  142 |   +1.40  466 |  +24.03  233 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Reese Beaty               =  +4.38      397  |   +2.92  154 |   +1.46  437 |  +22.50  275 |  Mississippi St.
 172  Judit Valero              =  +4.37      406  |   +1.02  780 |   +3.35   32 |  +26.53  181 |  Butler
 173  Brooklyn Meyer            =  +4.37      327  |   +3.65   79 |   +0.71  959 |   +6.97  918 |  South Dakota St.
 174  Jess-Mine Zodia           =  +4.35      281  |   +2.10  329 |   +2.25  168 |  +24.94  214 |  Miami (FL)
 175  Mykelle Richards          =  +4.34      215  |   +1.35  614 |   +2.99   53 |  +35.34   57 |  Alabama
 176  Hannah Chicken            =  +4.34      335  |   +2.52  226 |   +1.82  301 |  +17.90  413 |  Illinois St.
 177  Madison Morson            =  +4.32      340  |   +0.97  807 |   +3.36   31 |  +23.40  253 |  Arizona St.
 178  Cassie Gallagher          =  +4.32      427  |   +2.53  219 |   +1.79  312 |   +9.76  736 |  Marshall
 179  Tori Oehrlein             =  +4.32      254  |   +3.90   60 |   +0.42 1191 |  +30.38  111 |  Minnesota
 180  Ayla McDowell             =  +4.30      115  |   +2.16  311 |   +2.14  204 |  +44.07   12 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Shay Bollin               =  +4.30      238  |   +2.26  281 |   +2.05  234 |  +29.41  129 |  Wisconsin
 182  Timea Gardiner            =  +4.30      324  |   +2.62  203 |   +1.68  358 |  +19.23  363 |  UCLA
 183  Nunu Agara                =  +4.29      330  |   +1.41  595 |   +2.89   64 |  +21.21  309 |  Maryland
 184  Meredith Venner           =  +4.28      262  |   +2.77  178 |   +1.52  409 |  +31.33  101 |  Pittsburgh
 185  Isimenme Ozzy-Momodu      =  +4.26      242  |   +2.87  158 |   +1.39  468 |  +29.90  122 |  Oklahoma
 186  Kymora Johnson            =  +4.25      489  |   +4.03   50 |   +0.22 1386 |  +10.22  706 |  Virginia
 187  Chyra Evans               =  +4.25      337  |   +2.20  295 |   +2.06  230 |  +18.74  387 |  Utah
 188  Jada Richard              =  +4.24      406  |   +2.08  333 |   +2.16  193 |  +21.72  291 |  Ole Miss
 189  Ari Long                  =  +4.24      455  |   +2.51  230 |   +1.73  335 |  +14.77  511 |  Oregon
 190  Ryann Bennett             =  +4.24      249  |   +3.72   70 |   +0.52 1105 |  +27.79  156 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Logan Nissley             =  +4.24      186  |   +3.12  127 |   +1.12  643 |  +33.15   77 |  Nebraska
 192  Madison St. Rose          =  +4.22      424  |   +4.31   39 |   -0.09 1731 |  +19.47  355 |  Notre Dame
 193  Ayanna-Sarai Darrington   =  +4.22      219  |   +1.67  461 |   +2.55  113 |  +29.25  136 |  Arizona St.
 194  Delaney Thomas            =  +4.21      265  |   +2.14  317 |   +2.08  218 |  +14.36  532 |  Duke
 195  Kennedy Cambridge         =  +4.21      413  |   +0.86  893 |   +3.36   30 |  +21.69  292 |  Ohio St.
 196  Kennedy Klick             =  +4.21      208  |   +3.21  118 |   +1.00  713 |  +31.91   92 |  Minnesota
 197  Amori Jarrett             =  +4.21      272  |   +2.01  357 |   +2.20  179 |  +22.11  283 |  Rhode Island
 198  Taylor Feldman            =  +4.19      158  |   +2.12  321 |   +2.07  222 |  +25.55  207 |  High Point
 199  Avary Cain                =  +4.19      418  |   +2.96  145 |   +1.23  561 |  +15.61  482 |  Oregon
 200  Chloe Briggs              =  +4.17      385  |   +2.00  359 |   +2.17  189 |  +11.37  652 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Hilke Feldrappe           =  +4.17      391  |   +1.44  570 |   +2.73   90 |   +9.53  748 |  Columbia
 202  Brihanna Crittendon       =  +4.17      218  |   +0.96  816 |   +3.21   44 |  +34.71   63 |  Texas
 203  Taryn Barbot              =  +4.16      460  |   +2.82  169 |   +1.34  499 |  +24.09  231 |  Pittsburgh
 204  Brinley Cannon            =  +4.15      349  |   +2.35  261 |   +1.80  306 |  +20.88  319 |  BYU
 205  Tianna Chambers           =  +4.14      375  |   +1.64  479 |   +2.50  117 |  +29.31  132 |  Alabama
 206  Kristina Ouimette         =  +4.13      318  |   +3.29  106 |   +0.84  848 |  +12.57  606 |  Green Bay
 207  Melissa Guillet           =  +4.12      301  |   +3.56   83 |   +0.56 1081 |  +23.94  235 |  Mississippi St.
 208  Qadence Samuels           =  +4.12      452  |   +2.63  202 |   +1.49  428 |  +11.86  632 |  NC State
 209  Brooke Moore              =  +4.11      258  |   +1.73  438 |   +2.37  139 |  +25.68  205 |  St. John's (NY)
 210  Jordan Marshall           =  +4.09      366  |   +1.33  634 |   +2.76   84 |  +20.74  324 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Meredith Mayes            =  +4.08      175  |   +2.58  212 |   +1.50  419 |  +24.70  219 |  Abilene Christian
 212  Lili Krasovec             =  +4.06      358  |   +1.48  552 |   +2.58  110 |  +27.05  172 |  Butler
 213  Malia Samuels             =  +4.06      394  |   +1.90  390 |   +2.16  194 |  +22.43  278 |  Indiana
 214  Caliyah DeVillasee        =  +4.06      426  |   +2.65  198 |   +1.41  461 |   +9.03  779 |  Cincinnati
 215  Jordan Speiser            =  +4.06      381  |   +2.44  242 |   +1.62  375 |  +23.62  247 |  Oklahoma
 216  Elsa Lemmilä              =  +4.06      336  |   +1.43  576 |   +2.63  104 |  +23.40  254 |  Ohio St.
 217  Stailee Heard             =  +4.06      436  |   +2.98  143 |   +1.07  664 |  +20.93  318 |  Oklahoma St.
 218  Mackenzie Nelson          =  +4.05      413  |   -0.13 1691 |   +4.18    4 |  +18.25  406 |  Clemson
 219  Khamil Pierre             =  +4.04      460  |   +3.47   88 |   +0.58 1067 |  +12.20  618 |  NC State
 220  Bella Hines               =  +4.03      287  |   +1.96  373 |   +2.07  221 |  +32.18   89 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Claire O'Connor           =  +4.03      209  |   +2.56  217 |   +1.47  436 |  +21.49  298 |  Colorado
 222  Olivia Vukosa             =  +4.02      231  |   +0.75  963 |   +3.27   37 |  +15.41  492 |  UConn
 223  Mara Braun                =  +4.01      403  |   +3.19  120 |   +0.82  864 |  +25.82  202 |  Minnesota
 224  Meghan Andersen           =  +4.01      406  |   +2.69  191 |   +1.32  506 |  +15.29  495 |  Fairfield
 225  Fliss Henderson           =  +4.01      359  |   +2.38  254 |   +1.63  374 |   +7.95  848 |  Columbia
 226  Jhai Johnson              =  +3.99      245  |   +2.63  201 |   +1.36  489 |  +35.88   52 |  Vanderbilt
 227  Shawnee Nordstrom         =  +3.97      381  |   +2.52  227 |   +1.46  440 |  +11.62  639 |  LMU (CA)
 228  Carys Baker               =  +3.97      329  |   +1.91  386 |   +2.06  229 |  +31.47   99 |  Louisville
 229  Nevaeh Foster             =  +3.97      391  |   +1.67  462 |   +2.29  156 |  +13.99  550 |  UIC
 230  Alisa Williams            =  +3.96      228  |   +2.17  308 |   +1.79  311 |  +27.49  166 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Olivia Hutcherson         =  +3.95      373  |   +1.59  498 |   +2.36  141 |   +9.92  723 |  Princeton
 232  Ny'Ceara Pryor            =  +3.95      469  |   +2.19  296 |   +1.75  326 |  +18.88  379 |  St. John's (NY)
 233  Adaline Sheplee           =  +3.95      326  |   +3.15  124 |   +0.80  885 |  +22.11  284 |  Wisconsin
 234  Giselle Janowski          =  +3.94      228  |   +1.63  481 |   +2.31  153 |  +27.30  170 |  Wisconsin
 235  Ace Austin                =  +3.93      529  |   +3.34  103 |   +0.59 1052 |  +25.59  206 |  Alabama
 236  Fatmata Janneh            =  +3.92      342  |   +2.87  160 |   +1.06  675 |  +26.51  182 |  Tennessee
 237  Fatou Diakite             =  +3.91      338  |   +3.24  111 |   +0.68  986 |  +17.16  443 |  South Fla.
 238  Johnea Donahue            =  +3.90      427  |   +3.76   67 |   +0.14 1477 |   +9.82  732 |  Georgetown
 239  Alexia Weaver             =  +3.87      387  |   +2.35  267 |   +1.52  406 |  +18.62  393 |  Louisiana Tech
 240  Sienna Harvey             =  +3.87      407  |   +1.73  439 |   +2.13  205 |  +15.77  478 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Evalyse Cole              =  +3.86      314  |   +1.03  777 |   +2.83   72 |   +9.44  754 |  Toledo
 242  Laia Conesa               =  +3.85      341  |   +2.83  167 |   +1.02  695 |  +17.51  427 |  Utah
 243  Julia Scott               =  +3.85      220  |   +2.39  249 |   +1.46  438 |  +23.48  251 |  Clemson
 244  Lainie Douglas            =  +3.85      364  |   +2.94  149 |   +0.90  795 |  +12.14  620 |  Missouri St.
 245  Nevaeh Jackson            =  +3.85      465  |   +1.60  497 |   +2.25  170 |  +24.60  220 |  Butler
 246  Lola Lampley              =  +3.84      210  |   +1.74  437 |   +2.10  211 |  +42.78   19 |  LSU
 247  Tanja Valancic            =  +3.83      391  |   +2.45  240 |   +1.38  476 |   +2.44 1289 |  Washington St.
 248  Maddi Stewart             =  +3.82      170  |   +1.00  792 |   +2.82   73 |  +38.36   37 |  Nebraska
 249  Milan Brown               =  +3.81      377  |   +0.60 1080 |   +3.22   43 |  +18.66  389 |  Georgia
 250  Skye Owen                 =  +3.81      283  |   +2.19  297 |   +1.61  377 |  +24.57  224 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Adriana Díaz              =  +3.79      198  |   +3.69   72 |   +0.10 1522 |  +26.51  184 |  Ohio St.
 252  Divine Tumba              =  +3.79      219  |   +1.62  488 |   +2.17  190 |  +22.57  274 |  West Virginia
 253  Ambrosia Cole             =  +3.79      428  |   +1.46  561 |   +2.33  149 |  +14.01  549 |  Texas Tech
 254  Kayla Nelms               =  +3.78      215  |   +3.45   91 |   +0.34 1267 |  +29.96  120 |  Baylor
 255  Mary Moses Amaniyo        =  +3.78      297  |   +1.30  648 |   +2.48  121 |   +9.81  734 |  UTEP
 256  Elodie Lutbert            =  +3.78      371  |   +2.56  214 |   +1.21  573 |  +13.60  563 |  Houston
 257  Rhyan Mogel               =  +3.78      317  |   +1.52  529 |   +2.25  169 |  +13.70  558 |  Portland
 258  Rylie Theuerkauf          =  +3.76      296  |   +2.06  342 |   +1.70  347 |  +27.43  167 |  Tennessee
 259  Aliyahna Morris           =  +3.76      363  |   +2.53  222 |   +1.24  559 |  +10.46  696 |  Arizona
 260  Ashlyn Koupal             =  +3.76      235  |   +2.69  192 |   +1.07  666 |  +32.05   91 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Addison Harris            =  +3.76      234  |   -0.19 1751 |   +3.95   10 |  +11.06  661 |  Montana St.
 262  Kennadi Williams          =  +3.76      231  |   +0.91  847 |   +2.85   69 |  +33.30   76 |  Nebraska
 263  Mecailin Marshall         =  +3.75      299  |   +2.34  271 |   +1.41  460 |  +15.90  477 |  Colorado
 264  Adeang Ring               =  +3.74      211  |   +1.82  417 |   +1.93  267 |  +16.38  462 |  Virginia
 265  Edina Strausz             =  +3.74      337  |   +1.29  655 |   +2.45  125 |  +21.13  310 |  Tulane
 266  Ariyana Cradle            =  +3.73      221  |   +1.84  410 |   +1.89  285 |  +31.26  102 |  Louisville
 267  Savannah Catalon          =  +3.72      463  |   +1.37  609 |   +2.35  144 |   +5.77 1012 |  Seton Hall
 268  Camille Williams          =  +3.71      128  |   +2.86  161 |   +0.85  834 |  +44.30    9 |  TCU
 269  Taryn Sides               =  +3.68      491  |   +0.70 1012 |   +2.98   54 |  +15.98  474 |  Kansas St.
 270  Trinity Jones             =  +3.66      297  |   +0.93  835 |   +2.73   91 |  +20.36  335 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Emilee Skinner            =  +3.64      219  |   +2.28  278 |   +1.36  485 |  +13.24  581 |  Duke
 272  Lola Donez                =  +3.62      323  |   +1.30  649 |   +2.32  151 |  +18.71  388 |  Fresno St.
 273  Madison O'Connor          =  +3.60      177  |   +0.51 1149 |   +3.10   48 |  +15.00  503 |  Montana St.
 274  Camdyn Nelson             =  +3.60      469  |   +2.70  190 |   +0.90  798 |   +8.71  799 |  Northwestern
 275  Marta Llompart            =  +3.58      440  |   +2.01  358 |   +1.57  392 |  +11.80  634 |  Houston
 276  Jamison Philip            =  +3.57      219  |   +0.75  968 |   +2.82   75 |  +13.07  589 |  Montana St.
 277  Justine Loubens           =  +3.57      108  |   +1.80  423 |   +1.77  318 |  +40.45   29 |  South Carolina
 278  Jill Jekot                =  +3.57      313  |   +2.06  341 |   +1.50  418 |   +4.31 1136 |  Saint Joseph's
 279  Nya Smith                 =  +3.56      422  |   +1.78  428 |   +1.78  316 |  +18.81  383 |  Georgia
 280  Kennedy Sanders           =  +3.56      312  |   +2.37  257 |   +1.19  588 |  +15.42  490 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Oluchi Okananwa           =  +3.56      324  |   +2.94  151 |   +0.62 1038 |  +18.84  382 |  Maryland
 282  Taliah Scott              =  +3.55      418  |   +2.99  141 |   +0.56 1086 |  +25.35  210 |  Baylor
 283  Brooke Quarles-Daniels    =  +3.55      123  |   +1.48  551 |   +2.07  224 |  +35.83   53 |  South Carolina
 284  Moriah Murray             =  +3.55      406  |   +3.21  116 |   +0.34 1264 |  +17.03  449 |  Florida
 285  Saniyah King              =  +3.54      362  |   +0.74  972 |   +2.80   78 |   +8.67  800 |  Seton Hall
 286  Jaylah Lampley            =  +3.52      397  |   +2.09  331 |   +1.43  454 |  +23.89  238 |  Rutgers
 287  Gracie Merkle             =  +3.50      250  |   +2.57  213 |   +0.93  762 |  +29.30  133 |  Minnesota
 288  Arianna Roberson          =  +3.50      240  |   +2.23  289 |   +1.27  539 |  +11.35  654 |  Duke
 289  Lucia Yenes               =  +3.49      304  |   +2.85  162 |   +0.64 1012 |  +12.33  612 |  San Francisco
 290  Sophie Burrows            =  +3.49      285  |   +3.55   86 |   -0.05 1681 |  +19.82  348 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Zoe Best                  =  +3.49      329  |   +1.57  507 |   +1.92  273 |   +5.89 1004 |  Charlotte
 292  Janeya Grant              =  +3.49      369  |   +1.41  591 |   +2.08  220 |  +19.69  350 |  St. John's (NY)
 293  Trista Fayta              =  +3.49      386  |   +2.17  307 |   +1.32  508 |  +14.92  506 |  Illinois St.
 294  Kenzie Hare               =  +3.48      412  |   +2.22  292 |   +1.26  544 |  +21.25  307 |  Indiana
 295  Savannah Henderson        =  +3.47      326  |   +2.76  179 |   +0.71  960 |  +18.54  397 |  Florida St.
 296  Martina Borrellas         =  +3.46      327  |   +2.68  194 |   +0.78  893 |  +19.02  372 |  Rhode Island
 297  McKenna Johnson           =  +3.46      302  |   +2.49  233 |   +0.97  740 |  +11.66  638 |  Green Bay
 298  Cearah Parchment          =  +3.46      166  |   +2.62  205 |   +0.84  842 |  +38.26   38 |  Illinois
 299  Marya Boiko               =  +3.46      146  |   +1.41  590 |   +2.05  233 |  +35.97   49 |  Maryland
 300  Taylor Barbot             =  +3.45      414  |   +2.40  244 |   +1.05  680 |  +23.88  241 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Rachael Okokoh            =  +3.45      203  |   +0.31 1299 |   +3.14   46 |  +29.19  137 |  Ole Miss
 302  Delanie Hill              =  +3.44      382  |   +2.47  237 |   +0.97  739 |  +17.46  431 |  Rhode Island
 303  Madison Greene            =  +3.43      275  |   +1.32  638 |   +2.11  209 |  +30.99  104 |  Vanderbilt
 304  Saniya Jackson            =  +3.40      438  |   +1.56  516 |   +1.85  295 |  +24.20  230 |  Butler
 305  Ja'Mia Harris             =  +3.40      365  |   +1.68  458 |   +1.73  340 |  +11.42  651 |  Auburn
 306  Rusne Augustinaite        =  +3.40      264  |   +1.31  641 |   +2.08  215 |  +21.64  294 |  Clemson
 307  Shannon Dowell            =  +3.40      353  |   +1.23  681 |   +2.17  192 |  +17.74  418 |  California
 308  Ellie Muller              =  +3.39      286  |   +3.21  117 |   +0.18 1430 |  +17.65  420 |  Missouri
 309  Kiyomi McMiller           =  +3.38      283  |   +1.73  440 |   +1.65  367 |  +12.62  601 |  Florida
 310  Dora Toman                =  +3.38      338  |   +2.20  294 |   +1.18  597 |  +18.86  381 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Brynn McGaughy            =  +3.38      309  |   +2.38  251 |   +0.99  722 |  +29.40  130 |  Washington
 312  Khyala Ngodu              =  +3.37      324  |   +2.05  343 |   +1.32  509 |  +17.60  421 |  West Virginia
 313  Anaya Hardy               =  +3.36      370  |   +1.72  446 |   +1.65  368 |  +18.49  400 |  Notre Dame
 314  Stefanie Ingram           =  +3.36      433  |   +3.19  119 |   +0.17 1443 |  +14.15  542 |  South Fla.
 315  Rylee Little              =  +3.34      251  |   +2.10  327 |   +1.24  558 |  +20.82  321 |  Utah
 316  Aiyana Mitchell           =  +3.33      260  |   +1.46  563 |   +1.87  289 |  +31.67   97 |  Vanderbilt
 317  Reese Ross                =  +3.33      361  |   +2.44  241 |   +0.88  815 |  +27.18  171 |  Baylor
 318  Lay Fantroy               =  +3.32      395  |   +1.10  741 |   +2.22  175 |  +20.58  331 |  Texas St.
 319  Emilee Fox                =  +3.32      338  |   +3.68   75 |   -0.37 1976 |   +5.12 1069 |  South Dakota St.
 320  Ky'She Lunan              =  +3.31      378  |   +1.41  594 |   +1.90  281 |  +14.03  547 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Cali Smallwood            =  +3.31      213  |   +2.64  199 |   +0.67  990 |  +25.31  211 |  Mississippi St.
 322  Talexa Weeter             =  +3.30      184  |   +1.51  537 |   +1.80  308 |  +27.60  161 |  Oklahoma St.
 323  Filipa Barros             =  +3.30      391  |   +2.35  262 |   +0.95  752 |  +15.29  496 |  Utah
 324  Sofia Ceppellotti         =  +3.29      409  |   +2.47  238 |   +0.83  857 |  +21.09  312 |  Texas St.
 325  Olivia Jones              =  +3.29      408  |   +2.39  247 |   +0.90  794 |   +6.98  916 |  Harvard
 326  Nene Ndiaye               =  +3.28      411  |   +2.72  188 |   +0.56 1079 |  +20.66  327 |  Oklahoma St.
 327  Jocelyn Faison            =  +3.27      213  |   +1.24  675 |   +2.03  235 |  +23.90  237 |  Iowa
 328  Taliyah Parker            =  +3.25      243  |   +0.69 1016 |   +2.56  111 |  +22.67  270 |  Florida
 329  Katie Fiso                =  +3.25      528  |   +4.02   52 |   -0.77 2365 |  +12.18  619 |  Oregon
 330  Kimora Fields             =  +3.25      230  |   +2.13  318 |   +1.12  639 |  +21.35  302 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nikki Kerstein            =  +3.24      194  |   +1.72  448 |   +1.53  403 |  +29.64  125 |  Wisconsin
 332  Brianna McDermott         =  +3.24      262  |   +1.77  430 |   +1.48  434 |   +4.44 1123 |  Holy Cross
 333  Lara Somfai               =  +3.23      342  |   +1.82  419 |   +1.42  459 |  +28.43  146 |  TCU
 334  Jailyn Banks              =  +3.21      307  |   +1.15  721 |   +2.06  227 |  +19.26  361 |  Georgia
 335  Aneisha Scott             =  +3.19      450  |   +3.11  129 |   +0.08 1541 |  +14.41  530 |  Richmond
 336  Katie Vasecka             =  +3.19      335  |   +2.17  305 |   +1.01  708 |   +4.17 1141 |  South Dakota St.
 337  Addison Baxter            =  +3.19      349  |   +1.64  478 |   +1.55  396 |   +9.70  740 |  Miami (OH)
 338  Reniya Kelly              =  +3.19      368  |   +1.92  385 |   +1.27  537 |  +13.78  556 |  North Carolina
 339  Leah Macy                 =  +3.17      461  |   +1.82  414 |   +1.35  492 |  +16.93  450 |  Notre Dame
 340  Zennia Thomas             =  +3.17      291  |   +2.35  264 |   +0.83  860 |  +26.60  180 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Prasayus Notoa            =  +3.17      334  |   +1.80  421 |   +1.37  482 |  +19.28  360 |  BYU
 342  Aryss Macktoon            =  +3.17      182  |   +1.38  605 |   +1.78  315 |  +26.20  192 |  Mississippi St.
 343  Ruby Whitehorn            =  +3.16      412  |   +1.68  459 |   +1.49  429 |  +21.45  300 |  Arizona St.
 344  Dakota Howard             =  +3.16      286  |   +0.87  876 |   +2.29  159 |  +21.32  303 |  Georgia
 345  Allison Heathcock         =  +3.15      373  |   +1.48  553 |   +1.67  360 |   +4.22 1137 |  Creighton
 346  Meeyah Green              =  +3.15      185  |   +2.17  309 |   +0.98  733 |  +26.07  198 |  Clemson
 347  Emma Troxell              =  +3.14      209  |   +2.07  335 |   +1.07  668 |  +20.63  329 |  Abilene Christian
 348  Arisa Ihara               =  +3.13      393  |   +2.75  183 |   +0.39 1223 |  +15.46  488 |  Richmond
 349  Reychel Douglas           =  +3.13      185  |   +1.06  758 |   +2.07  223 |  +22.81  266 |  Rice
 350  Ksenija Scepanovic        =  +3.13      377  |   +1.19  703 |   +1.94  259 |   +8.17  825 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Chloe Sotell              =  +3.12      144  |   +1.84  407 |   +1.28  534 |  +37.14   44 |  Maryland
 352  Mekhia Chase              =  +3.12      354  |   +2.56  216 |   +0.56 1084 |  +17.29  439 |  Fresno St.
 353  Addy Brown                =  +3.11      295  |   +1.97  370 |   +1.15  616 |  +15.27  498 |  UCLA
 354  Jess Ross                 =  +3.11      291  |   +1.90  392 |   +1.21  576 |   +6.86  928 |  Massachusetts
 355  Marley Washenitz          =  +3.10      240  |   +2.74  186 |   +0.36 1243 |   +6.96  920 |  UNLV
 356  Kaleo Anderson            =  +3.10      270  |   +1.04  771 |   +2.05  231 |  +25.11  212 |  Virginia Tech
 357  Kassie Ingram             =  +3.09      340  |   +1.32  636 |   +1.77  320 |  +10.09  715 |  Marshall
 358  Payton Hull               =  +3.09      271  |   +1.63  483 |   +1.46  439 |  +17.86  414 |  Abilene Christian
 359  Rainey Welson             =  +3.08      229  |   +1.22  687 |   +1.86  294 |  +20.09  342 |  Maryland
 360  Olivia Hamlin             =  +3.08      417  |   +2.77  177 |   +0.31 1294 |  +18.09  409 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Erin Woodson              =  +3.08      215  |   +2.25  283 |   +0.83  858 |  +17.52  426 |  Abilene Christian
 362  Ehis Etute                =  +3.07      453  |   +3.33  104 |   -0.25 1887 |  +13.33  574 |  Oregon
 363  Nevaeh Thomas             =  +3.07      378  |   +2.15  315 |   +0.92  765 |  +14.81  509 |  Illinois St.
 364  Leah Harmon               =  +3.06      298  |   +2.29  276 |   +0.77  908 |  +27.52  165 |  Minnesota
 365  Maysen Hill               =  +3.06      295  |   +2.00  362 |   +1.06  672 |  +28.11  148 |  Pittsburgh
 366  Mataya Gayle              =  +3.05      376  |   +2.79  173 |   +0.26 1345 |   +9.74  737 |  Penn
 367  Addison Deal              =  +3.05      337  |   +3.22  115 |   -0.17 1802 |  +21.26  306 |  Wisconsin
 368  Lourdes Da Silva Costa    =  +3.05      393  |   +1.25  671 |   +1.79  310 |  +10.84  674 |  George Mason
 369  Madalena Amaro            =  +3.04      360  |   +0.86  891 |   +2.19  182 |  +12.12  622 |  Monmouth
 370  Tori Schlagel             =  +3.04      329  |   +2.37  259 |   +0.68  985 |   +8.66  801 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Bralyah Miller            =  +3.04      143  |   +2.16  312 |   +0.88  821 |  +14.19  540 |  North Texas
 372  Gabby White               =  +3.04      290  |   +2.27  279 |   +0.77  912 |  +18.58  396 |  North Carolina
 373  Lilyana Fontcha           =  +3.03      234  |   +0.34 1274 |   +2.69   98 |  +16.46  459 |  New Mexico St.
 374  Anya McKenzie             =  +3.02      219  |   +1.56  511 |   +1.46  442 |  +14.12  546 |  New Hampshire
 375  Kierra Morrow             =  +3.02      281  |   +0.63 1057 |   +2.39  134 |   +9.37  762 |  Elon
 376  Ellie Brueggemann         =  +3.02      231  |   +3.76   68 |   -0.74 2332 |  +21.32  304 |  Oklahoma St.
 377  Kendall Puryear           =  +3.02      330  |   +1.43  578 |   +1.59  384 |  +13.47  570 |  South Fla.
 378  Vernell Atamah            =  +3.02      212  |   +1.72  447 |   +1.30  524 |  +36.26   47 |  Vanderbilt
 379  Keira Lindemans           =  +3.01      163  |   +2.37  256 |   +0.64 1018 |  +12.27  615 |  Oregon St.
 380  Syvannah Dawson           =  +3.01      294  |   +2.07  340 |   +0.94  757 |  +20.61  330 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Emma Risch                =  +3.00      300  |   +1.89  396 |   +1.12  644 |  +16.15  469 |  Florida St.
 382  Jade Weathersby           =  +3.00      205  |   +1.53  527 |   +1.48  433 |  +13.33  575 |  Florida
 383  Katie Collins             =  +3.00      380  |   +2.10  324 |   +0.90  800 |   +9.69  741 |  Penn
 384  Jaecy Eggers              =  +3.00      351  |   +3.12  128 |   -0.12 1754 |   +9.82  733 |  Eastern Wash.
 385  Tjasa Turnsek             =  +3.00      350  |   +1.24  677 |   +1.76  323 |  +14.91  507 |  Iowa St.
 386  Bonnie Deas               =  +2.98      219  |   +1.02  782 |   +1.97  256 |  +23.92  236 |  UCLA
 387  Ines Noguero              =  +2.97      336  |   +1.79  424 |   +1.18  596 |   +5.56 1030 |  Georgia Tech
 388  Albina Syla               =  +2.97      268  |   +1.93  382 |   +1.04  689 |  +21.72  290 |  California
 389  Keziah Lofton             =  +2.96      113  |   +0.96  812 |   +2.00  248 |  +43.38   14 |  Oklahoma
 390  Grace McCallop            =  +2.96      199  |   +0.85  899 |   +2.11  210 |  +21.61  295 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Emma Broliron             =  +2.96      175  |   +1.31  642 |   +1.65  369 |  +27.95  154 |  Michigan St.
 392  Leah Philpotts            =  +2.95      262  |   +0.11 1454 |   +2.84   71 |  +10.09  714 |  Stony Brook
 393  Leia Edwards              =  +2.95      233  |   +2.10  325 |   +0.85  833 |   +5.63 1025 |  Lehigh
 394  Tatum Greene              =  +2.95      349  |   +0.91  845 |   +2.03  236 |  +16.31  463 |  Florida St.
 395  Elisa Mevius              =  +2.95      408  |   +2.52  225 |   +0.43 1181 |   +8.91  785 |  Green Bay
 396  Khady Leye                =  +2.95      382  |   +3.41   98 |   -0.46 2077 |  +10.90  667 |  NC State
 397  Grace Oliver              =  +2.94      319  |   +2.10  326 |   +0.84  843 |   +7.04  903 |  Boston College
 398  Ahrray Young              =  +2.94      278  |   +1.00  789 |   +1.93  263 |   +9.24  767 |  UC Irvine
 399  Jordin Blackmon           =  +2.93      306  |   +1.24  676 |   +1.69  353 |  +18.94  376 |  Rice
 400  Gigi Bower                =  +2.93      164  |   +1.48  547 |   +1.44  445 |  +11.31  655 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Riley Makalusky           =  +2.93      215  |   +1.53  526 |   +1.40  465 |  +26.48  185 |  Tennessee
 402  Kelsey Joens              =  +2.92      404  |   +2.02  355 |   +0.90  792 |   +1.58 1360 |  Villanova
 403  Emily Fisher              =  +2.92      185  |   +1.04  769 |   +1.88  288 |  +30.06  119 |  Nebraska
 404  Anete Adler               =  +2.91      107  |   +1.80  422 |   +1.12  646 |  +27.05  173 |  Colorado
 405  Alyssa Latham             =  +2.91      281  |   +1.84  406 |   +1.07  667 |  +24.07  232 |  Virginia Tech
 406  Maddy Skorupski           =  +2.91      433  |   +2.82  170 |   +0.09 1532 |   +8.49  811 |  Green Bay
 407  Kaety L'Amoreaux          =  +2.91      468  |   +2.38  253 |   +0.53 1101 |  +13.08  588 |  Fairfield
 408  Achol Akot                =  +2.90      270  |   +1.56  513 |   +1.34  496 |  +14.70  514 |  North Carolina
 409  Júlia Garcia Roig         =  +2.90      341  |   +0.84  908 |   +2.06  228 |   +8.06  840 |  Drexel
 410  Ayanna Franks             =  +2.89      359  |   +1.87  401 |   +1.02  699 |   +6.12  990 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Amayah Garcia             =  +2.89      247  |   +1.97  369 |   +0.92  771 |  +27.75  157 |  Washington
 412  Vivian Iwuchukwu          =  +2.89      387  |   +2.66  196 |   +0.23 1380 |  +15.75  480 |  Florida
 413  Macie Arzner              =  +2.88      231  |   +1.19  704 |   +1.70  350 |  +26.13  196 |  Pittsburgh
 414  Caitlin Kramer            =  +2.88      440  |   +1.37  610 |   +1.51  410 |  +14.38  531 |  Colorado St.
 415  Mya Babbitt               =  +2.88      301  |   +2.19  299 |   +0.69  977 |  +17.33  436 |  Iowa St.
 416  Isi Etute                 =  +2.88      268  |   +1.86  403 |   +1.02  697 |  +28.10  149 |  Texas
 417  Lainey Spear              =  +2.88      285  |   +1.68  457 |   +1.20  583 |  +12.99  592 |  Portland
 418  Halli Poock               =  +2.88      450  |   +4.12   48 |   -1.24 2731 |  +13.35  572 |  Murray St.
 419  Keanna Salave'a           =  +2.87      281  |   +1.18  705 |   +1.69  355 |  +16.86  451 |  Idaho
 420  Rhema Collins             =  +2.86      272  |   +1.74  436 |   +1.11  647 |  +13.31  578 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Alicia Courthiau          =  +2.86      321  |   +2.39  245 |   +0.46 1152 |  +19.14  367 |  Wisconsin
 422  Ady Ketterhagen           =  +2.85      113  |   +0.79  943 |   +2.06  226 |  +19.23  362 |  Green Bay
 423  Shayla Smith              =  +2.85      390  |   +1.51  534 |   +1.34  498 |   +5.50 1036 |  Temple
 424  Pania Davis               =  +2.84      131  |   +1.94  381 |   +0.90  796 |  +34.76   62 |  Southern California
 425  Sa'Mya Wyatt              =  +2.84      362  |   +1.95  376 |   +0.89  805 |  +19.42  356 |  St. John's (NY)
 426  Taylee Chirrick           =  +2.84      309  |   +0.37 1252 |   +2.47  124 |   +6.88  927 |  Montana St.
 427  Blessing Adebanjo         =  +2.83      231  |   +0.23 1359 |   +2.60  107 |  +22.10  285 |  Georgia
 428  Ashanti Fox               =  +2.83      400  |   +2.04  350 |   +0.80  884 |   +6.65  943 |  Elon
 429  Jana Sallman              =  +2.82      242  |   +1.55  520 |   +1.27  536 |  +11.05  662 |  Grand Canyon
 430  Aga Makurat               =  +2.81      408  |   +1.67  460 |   +1.14  627 |  +14.32  534 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Hope Hassmann             =  +2.80      349  |   +2.53  220 |   +0.27 1332 |  +14.68  515 |  Idaho
 432  Eva Hamlil                =  +2.79      224  |   +1.42  586 |   +1.37  480 |  +16.14  470 |  New Mexico St.
 433  Nuria Jurjo               =  +2.79      294  |   +1.26  665 |   +1.53  402 |  +12.04  625 |  Miami (OH)
 434  Tateyoina Harris          =  +2.79      323  |   +1.39  599 |   +1.39  467 |   +3.04 1235 |  Coastal Carolina
 435  Macie Phifer              =  +2.79      284  |   +1.06  759 |   +1.73  339 |  +19.18  365 |  Mississippi St.
 436  Mariah Clayton            =  +2.79      281  |   +1.64  480 |   +1.15  612 |  +14.47  524 |  Southern Miss.
 437  Kalysta Martin            =  +2.78      253  |   +1.32  635 |   +1.45  443 |   +7.20  888 |  North Texas
 438  Edie Clarke               =  +2.78      301  |   +0.52 1142 |   +2.26  166 |  +14.47  523 |  Clemson
 439  Brooke Carlson            =  +2.77      211  |   +1.35  616 |   +1.42  458 |  +29.03  140 |  Washington
 440  Ashley Knox               =  +2.76      144  |   +2.62  204 |   +0.14 1470 |  +18.65  390 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Danyella Mporokoso        =  +2.76      332  |   +3.25  109 |   -0.48 2105 |  +15.28  497 |  Illinois St.
 442  EJ Bender                 =  +2.76      216  |   +2.80  172 |   -0.03 1655 |   +5.59 1026 |  Villanova
 443  GiGi Battle               =  +2.76      197  |   +2.18  304 |   +0.58 1060 |  +26.40  186 |  Indiana
 444  Lulu Twidale              =  +2.76      429  |   +2.32  273 |   +0.44 1175 |  +16.25  465 |  California
 445  Addison Bjorn             =  +2.76      226  |   +2.80  171 |   -0.05 1674 |  +30.93  105 |  Texas
 446  Molly Lavin               =  +2.75      262  |   +1.33  631 |   +1.42  457 |  +10.18  708 |  Drexel
 447  Raina Tomasicka           =  +2.75      323  |   +0.52 1135 |   +2.22  176 |  +13.78  555 |  New Mexico St.
 448  Bree Robinson             =  +2.74      458  |   +0.87  882 |   +1.87  290 |  +12.41  609 |  James Madison
 449  Louann Battiston          =  +2.74      441  |   +0.03 1531 |   +2.70   93 |  +14.92  505 |  Rice
 450  Deniya Prawl              =  +2.74      164  |   +0.39 1239 |   +2.35  142 |  +29.84  123 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Erica Gribble             =  +2.73      101  |   +1.90  393 |   +0.83  852 |  +29.29  135 |  Virginia
 452  Mady Cartwright           =  +2.72      360  |   +1.58  500 |   +1.14  621 |  +17.81  415 |  Tulsa
 453  Macie Mays                =  +2.72      325  |   +1.14  726 |   +1.58  385 |  +10.88  668 |  Missouri St.
 454  Shania James              =  +2.72      394  |   +1.15  723 |   +1.57  391 |  +10.12  713 |  SMU
 455  Makayla Presser-Palmer    =  +2.72      323  |   +0.94  827 |   +1.78  317 |   +9.89  725 |  Arizona
 456  Mia Moore                 =  +2.71      393  |   +1.35  621 |   +1.36  486 |  +15.53  485 |  Clemson
 457  Libby Hutton              =  +2.71      369  |   +2.88  157 |   -0.16 1796 |   +8.14  828 |  Boise St.
 458  Sydney Benally            =  +2.71      370  |   +1.72  443 |   +0.99  724 |  +18.79  385 |  BYU
 459  Kylie Torrence            =  +2.70      323  |   +0.54 1122 |   +2.16  199 |  +27.79  155 |  Alabama
 460  Clare Coyle               =  +2.70      407  |   +1.02  781 |   +1.68  357 |  +10.70  686 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Mary-Anna Asare           =  +2.69      452  |   +2.34  268 |   +0.35 1254 |   +7.45  874 |  Virginia
 462  Jacey Boesel              =  +2.68      255  |   +1.56  512 |   +1.12  641 |  +16.14  471 |  Idaho
 463  Zoe Borter                =  +2.68      309  |   +0.92  844 |   +1.76  321 |  +10.29  704 |  UC Santa Barbara
 464  Grace Ezebilo             =  +2.68      445  |   +0.98  804 |   +1.69  354 |   +8.56  809 |  SMU
 465  Marie Outlay              =  +2.67      353  |   +0.49 1160 |   +2.18  184 |   +1.59 1357 |  Detroit Mercy
 466  Aaliyah Roberson          =  +2.66      373  |   +3.01  139 |   -0.35 1960 |  +26.29  188 |  Alabama
 467  Ruby Perkins              =  +2.66      391  |   +0.54 1121 |   +2.12  206 |  +16.75  454 |  California
 468  Breanna Williams          =  +2.66      227  |   +2.75  181 |   -0.09 1730 |  +14.26  538 |  Arizona
 469  Ally Sweeney              =  +2.66      481  |   +2.52  224 |   +0.14 1474 |  +13.21  583 |  Richmond
 470  Maddyn Greenway           =  +2.64      193  |   +1.34  625 |   +1.30  523 |  +34.70   64 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Maya Foz                  =  +2.63      298  |   +1.61  495 |   +1.02  693 |   +8.85  790 |  Grand Canyon
 472  Tiara Thompson            =  +2.63      222  |   +0.30 1305 |   +2.33  148 |  +17.29  438 |  UNCW
 473  Bergan Kinnebrew          =  +2.63      274  |   +1.33  633 |   +1.30  522 |   +2.67 1267 |  UNLV
 474  Lily Zeinstra             =  +2.63      466  |   +1.54  521 |   +1.09  657 |   +0.01 1506 |  FGCU
 475  Sophie Swanson            =  +2.61      395  |   +2.04  349 |   +0.57 1069 |   +9.37  761 |  Dayton
 476  Callin Hake               =  +2.58      326  |   +1.71  450 |   +0.87  825 |  +18.62  394 |  Oklahoma St.
 477  Taylor Barnes             =  +2.58      416  |   +1.56  509 |   +1.01  710 |  +16.15  468 |  California
 478  Zawadi Ogot               =  +2.58      265  |   +1.14  724 |   +1.44  450 |  +18.06  411 |  Fresno St.
 479  Nylah Wilson              =  +2.57      222  |   +1.28  656 |   +1.29  530 |  +18.17  408 |  West Virginia
 480  Sara Caetano              =  +2.57      302  |   +1.74  435 |   +0.83  859 |   +5.11 1070 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Paige Kohler              =  +2.57      272  |   +0.58 1093 |   +1.99  252 |  +14.15  544 |  Fairfield
 482  Vittoria Blasigh          =  +2.57      520  |   +2.16  313 |   +0.41 1206 |  +10.14  712 |  UCF
 483  Mafalda Monteiro          =  +2.56      255  |   +0.74  973 |   +1.82  300 |   +7.45  873 |  Bowling Green
 484  Queen Ikhiuwu             =  +2.56      223  |   +0.75  966 |   +1.81  304 |  +20.31  337 |  Rhode Island
 485  Ines Goryanova            =  +2.56      173  |   +2.03  354 |   +0.53 1097 |  +34.56   68 |  Baylor
 486  Maggie Mendelson          =  +2.55      307  |   +0.62 1063 |   +1.93  265 |   +9.08  776 |  Pepperdine
 487  Nyla Brooks               =  +2.55      449  |   +2.25  284 |   +0.30 1301 |  +13.09  587 |  North Carolina
 488  Tayla Thomas              =  +2.55      237  |   +2.20  293 |   +0.35 1255 |  +26.51  183 |  Minnesota
 489  Journey Houston           =  +2.55      244  |   +2.17  306 |   +0.38 1229 |  +20.33  336 |  Iowa
 490  Caya Smith                =  +2.53      332  |   +1.61  492 |   +0.92  766 |  +25.98  200 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Daniah Trammell           =  +2.52      236  |   +0.85  897 |   +1.67  362 |  +16.19  467 |  Arkansas
 492  Meghan Schultz            =  +2.52      232  |   +0.60 1078 |   +1.92  274 |  +12.30  614 |  Green Bay
 493  Jacy Weisbrod             =  +2.52      179  |   +1.99  364 |   +0.53 1100 |  +24.88  216 |  Butler
 494  Mary Ashley Stevenson     =  +2.51      354  |   +1.01  785 |   +1.50  421 |   +7.24  885 |  Columbia
 495  Asha Sra                  =  +2.51      217  |   -0.11 1664 |   +2.62  105 |  +22.66  271 |  Tulane
 496  Kierra Merchant           =  +2.51      244  |   +0.64 1051 |   +1.86  291 |   +2.39 1296 |  UTSA
 497  Heather Baymon            =  +2.50      351  |   +2.14  316 |   +0.37 1240 |   +1.48 1371 |  Northern Colo.
 498  Izzy Sullivan             =  +2.50      189  |   +1.46  564 |   +1.04  686 |   +2.92 1243 |  Nevada
 499  Dionna Gray               =  +2.49      223  |   -0.41 1959 |   +2.90   62 |  +14.44  526 |  Arizona
 500  Kendall Bennett           =  +2.49      435  |   +1.79  427 |   +0.70  968 |   +1.04 1408 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Divine Bourrage           =  +2.48      171  |   +1.50  542 |   +0.98  728 |  +38.05   39 |  Illinois
 502  Brittani Wells            =  +2.48      397  |   +1.47  558 |   +1.01  707 |  +17.08  446 |  Louisiana Tech
 503  Jasia Ross                =  +2.48      224  |   +0.43 1202 |   +2.05  232 |   +9.35  763 |  Austin Peay
 504  Alicia Newell             =  +2.48      374  |   +1.46  566 |   +1.02  698 |   +6.55  950 |  George Washington
 505  Alexia Bujold             =  +2.48      430  |   +1.54  522 |   +0.94  758 |   +2.03 1319 |  UAlbany
 506  Josephine Fontana         =  +2.48      336  |   +1.56  517 |   +0.92  769 |  +16.01  473 |  Richmond
 507  Jaya McClure              =  +2.48      107  |   +0.72  985 |   +1.75  325 |  +17.47  430 |  Miami (OH)
 508  Aurora Sørbye             =  +2.47      388  |   +2.92  153 |   -0.45 2071 |  +10.32  703 |  Wake Forest
 509  Crystal Henderson         =  +2.47      473  |   +1.20  696 |   +1.27  541 |  +18.76  386 |  Texas St.
 510  Halle Vice                =  +2.46      145  |   +0.53 1130 |   +1.93  264 |  +17.18  442 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Skylar Forbes             =  +2.46      366  |   +2.35  263 |   +0.12 1501 |  +15.29  494 |  West Virginia
 512  Aniah Smith               =  +2.46      220  |   +2.76  180 |   -0.30 1923 |   -0.37 1538 |  Jacksonville
 513  Saniyah Craig             =  +2.46      376  |   +1.85  405 |   +0.60 1044 |   +4.81 1098 |  Temple
 514  TaTianna Stovall          =  +2.45      279  |   +1.68  456 |   +0.77  914 |  +10.86  671 |  Chattanooga
 515  Tiffany Barbosa           =  +2.44      178  |   +2.26  280 |   +0.19 1427 |  +14.57  522 |  Portland
 516  Lily Carmody              =  +2.44      455  |   +1.78  429 |   +0.66  998 |   +7.92  850 |  Northwestern
 517  Sitaya Fagan              =  +2.43      213  |   +1.65  476 |   +0.78  894 |  +26.28  190 |  Southern California
 518  Riley Weiss               =  +2.43      438  |   +2.51  229 |   -0.08 1716 |   +6.15  987 |  Columbia
 519  Carter McCray             =  +2.43      144  |   +1.79  425 |   +0.64 1016 |  +30.08  118 |  Michigan St.
 520  Destiny Thomas            =  +2.42      187  |   +2.78  175 |   -0.36 1970 |  +20.53  333 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Alexa Kinas               =  +2.41      419  |   +0.70 1008 |   +1.72  342 |  +17.06  447 |  Tulsa
 522  Kylie Buckley             =  +2.41      237  |   +1.26  669 |   +1.16  608 |  +10.73  684 |  St. Bonaventure
 523  Kambree Taylor            =  +2.41      284  |   +0.91  846 |   +1.50  422 |  +18.26  405 |  BYU
 524  Jillian Huerter           =  +2.41      312  |   +2.30  275 |   +0.11 1508 |  +12.96  593 |  Fairfield
 525  Lucía Martínez López      =  +2.40      203  |   +1.06  755 |   +1.33  502 |  +13.54  566 |  Miami (OH)
 526  Mailien Rolf              =  +2.40      362  |   +1.22  685 |   +1.18  598 |   +9.48  751 |  SMU
 527  Lauren Olsen              =  +2.39      356  |   +2.61  206 |   -0.22 1854 |   +8.18  824 |  California Baptist
 528  Knisha Godfrey            =  +2.39      234  |   +1.26  668 |   +1.13  629 |  +24.88  215 |  Ole Miss
 529  Jaida Civil               =  +2.39      326  |   +1.36  611 |   +1.03  692 |  +20.67  326 |  Ole Miss
 530  Jaeden Pratt              =  +2.39      275  |   +1.11  736 |   +1.28  533 |  +15.95  476 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Nadia Moore               =  +2.39      395  |   +1.40  598 |   +0.99  725 |   +8.08  836 |  Duquesne
 532  Blanca Thomas             =  +2.38      208  |   +0.93  831 |   +1.45  444 |  +17.04  448 |  North Carolina
 533  Alisha Peavy              =  +2.38      312  |   +1.30  650 |   +1.08  661 |  +17.43  432 |  Tulsa
 534  Mya Pauldo                =  +2.37      279  |   +0.19 1385 |   +2.19  181 |  +22.46  276 |  Rutgers
 535  Jordan Hunter             =  +2.37      324  |   +1.05  765 |   +1.32  503 |   +6.98  917 |  Memphis
 536  S'Mya Nichols             =  +2.37      399  |   +1.44  572 |   +0.94  759 |   +8.33  815 |  Kansas
 537  Candy Edokpaigbe          =  +2.37      424  |   +0.54 1124 |   +1.83  298 |   +8.13  829 |  San Francisco
 538  Grace Kingery             =  +2.37      437  |   +0.99  801 |   +1.39  473 |   -2.14 1696 |  Ball St.
 539  Milena Lund               =  +2.37      223  |   +2.25  282 |   +0.12 1498 |   +8.62  804 |  UMass Lowell
 540  Lauryn Madsen             =  +2.37      293  |   +1.08  747 |   +1.29  531 |   +7.04  902 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Kaylah Turner             =  +2.36      402  |   +2.38  252 |   -0.02 1643 |   +3.89 1166 |  Temple
 542  Meadow Roland             =  +2.36      249  |   +1.10  739 |   +1.25  553 |   +2.54 1280 |  UNLV
 543  Jianna Morris             =  +2.35      417  |   +2.74  185 |   -0.38 1998 |  +11.49  647 |  Arkansas
 544  Trynce Taylor             =  +2.34      256  |   +0.04 1527 |   +2.31  154 |  +16.28  464 |  James Madison
 545  Jana El Alfy              =  +2.34      168  |   +1.00  796 |   +1.34  494 |  +15.10  501 |  UConn
 546  McKenzie Mathurin         =  +2.33      442  |   +3.38  102 |   -1.04 2611 |  +11.60  640 |  Missouri
 547  Maya Anderson             =  +2.33      138  |   +0.36 1262 |   +1.97  254 |  +27.41  168 |  Ole Miss
 548  Amor Harris               =  +2.33      206  |   +1.16  718 |   +1.17  600 |  +10.88  669 |  George Washington
 549  Cassidy Geddes            =  +2.32      289  |   +0.04 1519 |   +2.28  162 |   +7.99  843 |  William & Mary
 550  Rachel Thatcher           =  +2.32      376  |   +1.61  491 |   +0.72  955 |   +8.82  794 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Ashlinn James             =  +2.32      166  |   +1.43  575 |   +0.89  814 |  +26.29  189 |  Indiana
 552  Danielle Osho             =  +2.32      324  |   +1.20  693 |   +1.12  645 |   +9.81  735 |  Auburn
 553  Saniya Burks              =  +2.32      419  |   +1.47  556 |   +0.85  841 |  +18.98  375 |  Texas St.
 554  Jessica Peterson          =  +2.29      337  |   +0.46 1178 |   +1.83  296 |   +9.64  743 |  Auburn
 555  Johanna Potter            =  +2.29      233  |   +0.06 1493 |   +2.23  174 |   +9.31  765 |  Stony Brook
 556  Kate Novik                =  +2.29      316  |   +0.60 1082 |   +1.69  351 |  +14.43  529 |  South Fla.
 557  Riley Grohman             =  +2.28      228  |   +1.33  629 |   +0.94  753 |  +15.96  475 |  Abilene Christian
 558  Tatum West                =  +2.28      316  |   +1.23  683 |   +1.05  678 |   +0.90 1419 |  Northern Colo.
 559  Julia Coleman             =  +2.28      377  |   +2.03  351 |   +0.25 1360 |  +11.72  637 |  UIC
 560  Peyton Gerdes             =  +2.28      396  |   +1.06  762 |   +1.22  565 |   +9.44  755 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Brooke Coffey             =  +2.28      133  |   +0.31 1298 |   +1.97  255 |  +37.90   40 |  Alabama
 562  LA Sneed                  =  +2.27      218  |   +2.02  356 |   +0.25 1351 |  +25.49  208 |  Oklahoma St.
 563  Marley Bell               =  +2.27      182  |   +1.76  432 |   +0.51 1111 |   +6.50  953 |  Bethune-Cookman
 564  Alexis Bordas             =  +2.25      121  |   +0.81  928 |   +1.44  449 |  +29.19  138 |  West Virginia
 565  Mackenzie Pettinelli      =  +2.25      295  |   +1.26  663 |   +0.98  734 |   +9.22  768 |  St. Bonaventure
 566  Edessa Noyan              =  +2.24      152  |   +2.24  287 |   +0.01 1609 |  +31.35  100 |  Nebraska
 567  Blair Baugus              =  +2.24      483  |   +0.60 1074 |   +1.64  371 |   +3.45 1205 |  Middle Tenn.
 568  Destiny Agubata           =  +2.24      491  |   +1.84  409 |   +0.40 1209 |   +6.69  937 |  Georgetown
 569  Ciara Byars               =  +2.24      102  |   +1.19  702 |   +1.05  679 |  +40.80   26 |  Michigan
 570  Tyreona Sibley            =  +2.23      229  |   +1.22  688 |   +1.02  704 |  +19.64  352 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  McKenna Murphy            =  +2.23      377  |   +1.83  413 |   +0.41 1203 |  +14.03  548 |  Colorado St.
 572  Thalia Shepard            =  +2.23      278  |   +0.17 1399 |   +2.07  225 |   +3.68 1185 |  Towson
 573  Delaney Gibb              =  +2.23      325  |   +1.83  412 |   +0.40 1213 |  +17.13  444 |  BYU
 574  Anna Shreeve              =  +2.23      257  |   -0.55 2081 |   +2.78   82 |   +7.24  886 |  Utah Valley
 575  Jayda Brown               =  +2.23      283  |   +0.14 1422 |   +2.09  214 |  +20.99  316 |  Tulane
 576  Ella Johnson              =  +2.23      208  |   -0.87 2344 |   +3.10   47 |   +7.67  866 |  Montana St.
 577  Julianna LaMendola        =  +2.22      322  |   +1.70  453 |   +0.53 1099 |   +8.91  786 |  Miami (OH)
 578  Anna Liepina              =  +2.22      173  |   +1.16  715 |   +1.06  671 |  +25.40  209 |  Miami (FL)
 579  Samantha Voll             =  +2.22      278  |   +1.32  639 |   +0.90  790 |   +3.16 1228 |  St. Thomas (MN)
 580  Sintija Aukštikalnytė     =  +2.22      225  |   +2.19  298 |   +0.03 1594 |  +14.78  510 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  JBionna Robinson          =  +2.22      120  |   +0.04 1528 |   +2.18  183 |  +17.49  429 |  Georgetown
 582  Sa'Myah Smith             =  +2.22      292  |   +1.62  487 |   +0.60 1048 |  +22.80  267 |  Oklahoma
 583  Kennedy Austin            =  +2.21      270  |   +1.45  568 |   +0.76  922 |   +9.69  742 |  UMBC
 584  Marisa Frost              =  +2.21      355  |   +2.51  231 |   -0.29 1920 |   +1.87 1331 |  North Dakota St.
 585  Eva Ruse                  =  +2.21      391  |   +2.03  353 |   +0.18 1432 |   +6.13  989 |  San Diego
 586  Logyn Greer               =  +2.21      321  |   +1.15  722 |   +1.06  673 |  +12.83  595 |  Colorado
 587  Maya Hernandez            =  +2.20      356  |   +1.45  569 |   +0.75  928 |   +8.58  806 |  LMU (CA)
 588  Ebele Mbagwu              =  +2.19      105  |   +1.08  746 |   +1.11  650 |  +11.78  635 |  Montana St.
 589  Cristina Parrella         =  +2.19      140  |   +0.57 1105 |   +1.62  376 |  +13.65  560 |  Princeton
 590  Divine Dibula             =  +2.19      252  |   +1.48  546 |   +0.70  967 |   +9.72  738 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Brooke Walker             =  +2.18      156  |   +1.39  603 |   +0.80  881 |  +20.11  341 |  Colorado
 592  Charnelle Hoof            =  +2.18      283  |   +0.01 1546 |   +2.17  191 |   +2.84 1253 |  Nicholls
 593  Latazia Williamson        =  +2.17      291  |   +1.20  694 |   +0.97  736 |   +7.79  859 |  South Dakota
 594  Emily McDonald            =  +2.17      206  |   +1.76  431 |   +0.41 1205 |  +31.73   95 |  Kentucky
 595  MacKenzie Givens          =  +2.17      343  |   +1.52  530 |   +0.65 1005 |   +6.30  970 |  Marquette
 596  Amandine Amorich          =  +2.16      201  |   +0.14 1429 |   +2.03  240 |   +3.65 1188 |  Loyola Maryland
 597  Gabby Spink               =  +2.16      270  |   +0.61 1069 |   +1.55  394 |   +6.21  982 |  Saint Louis
 598  Emily McElmurry           =  +2.15      315  |   +1.66  472 |   +0.49 1124 |   +9.41  758 |  Eastern Wash.
 599  Trystan James             =  +2.15      286  |   +2.56  215 |   -0.41 2031 |   +2.35 1298 |  UNLV
 600  Brooklynn Renn            =  +2.15      264  |   +1.25  673 |   +0.90  797 |  +10.64  690 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ja'Quoia Jones-Brown      =  +2.15      292  |   +1.87  399 |   +0.28 1325 |  +15.41  491 |  James Madison
 602  Ines Garcia Monje         =  +2.15      230  |   +0.72  992 |   +1.43  451 |   +8.49  812 |  Davidson
 603  Kyra Bruyndoncx           =  +2.15      374  |   +1.40  597 |   +0.75  933 |   +3.72 1181 |  Davidson
 604  Kayla Cooper              =  +2.15      447  |   +1.99  366 |   +0.16 1450 |   +8.07  837 |  Southern Ill.
 605  Mallory Heyer             =  +2.14      357  |   +2.16  314 |   -0.02 1644 |  +13.32  577 |  Oregon
 606  Olivia Anderson           =  +2.14      179  |   +0.59 1087 |   +1.54  399 |  +13.34  573 |  UC Santa Barbara
 607  Lilli Onnela              =  +2.13      330  |   +0.80  935 |   +1.33  501 |   +2.06 1317 |  Davidson
 608  Brooke Zartman            =  +2.13      173  |   -0.02 1582 |   +2.16  201 |  +17.50  428 |  Miami (OH)
 609  Aina Cargol               =  +2.12      441  |   +0.78  945 |   +1.33  500 |   +8.01  841 |  San Francisco
 610  Aaliyah Blanchard         =  +2.11      425  |   +0.86  895 |   +1.26  548 |   +3.01 1236 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Tahys Da Silva            =  +2.11      300  |   +0.68 1020 |   +1.43  456 |  +13.05  590 |  Texas Tech
 612  Alancia Ramsey            =  +2.10      290  |   +1.48  554 |   +0.63 1025 |  +22.18  280 |  Pittsburgh
 613  Mariam Traore             =  +2.10      167  |   +2.18  301 |   -0.08 1712 |  +21.84  288 |  BYU
 614  Olivia Johnston           =  +2.10      246  |   +0.16 1406 |   +1.94  260 |   +3.93 1163 |  Lehigh
 615  Jasmine Bascoe            =  +2.10      503  |   +2.04  347 |   +0.06 1564 |   +0.00 1507 |  Villanova
 616  Aniah Alexis              =  +2.10      417  |   +0.18 1391 |   +1.92  275 |  +14.46  525 |  Rice
 617  Kendall Alexander         =  +2.10      158  |   -0.59 2110 |   +2.68  100 |   -3.04 1775 |  N.C. Central
 618  Heidi Williams            =  +2.09      347  |   +1.06  761 |   +1.04  688 |   +7.73  863 |  UMBC
 619  Olivia Jones              =  +2.09      363  |   +1.25  672 |   +0.83  851 |  +26.64  179 |  Vanderbilt
 620  Nastja Claessens          =  +2.08      480  |   +0.15 1412 |   +1.92  271 |  +13.96  552 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Baylee Lowder             =  +2.06      179  |   +1.29  653 |   +0.77  911 |   +4.22 1138 |  Coastal Carolina
 622  Key Roseby                =  +2.06      424  |   +2.10  328 |   -0.04 1656 |  +10.84  677 |  UCF
 623  Alana Reddy               =  +2.06      245  |   +0.16 1403 |   +1.89  283 |   +2.35 1299 |  Lehigh
 624  Laura Vilcinskas          =  +2.06      142  |   +1.70  454 |   +0.36 1249 |  +32.66   83 |  TCU
 625  Hannah Linthacum          =  +2.06      277  |   +1.48  548 |   +0.57 1068 |  +10.91  665 |  Missouri St.
 626  Clarence Djuela           =  +2.06      106  |   +0.57 1106 |   +1.49  430 |  +20.66  328 |  Georgetown
 627  Sophie Glancey            =  +2.06      369  |   +2.31  274 |   -0.26 1892 |   +2.60 1275 |  Santa Clara
 628  Katie Reed                =  +2.06      197  |   +1.72  444 |   +0.34 1269 |  +19.63  353 |  Murray St.
 629  Dee Alexander             =  +2.05      263  |   +1.94  380 |   +0.11 1507 |   +8.94  784 |  Cincinnati
 630  Chrysta Narcisse          =  +2.05      353  |   -0.03 1587 |   +2.08  217 |  +10.49  694 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Martina Anyango           =  +2.05      250  |   +1.34  623 |   +0.71  965 |  +13.76  557 |  Texas Tech
 632  Mya Moore                 =  +2.05      390  |   +0.92  843 |   +1.14  626 |   +2.33 1300 |  Creighton
 633  Caitlin Staley            =  +2.05      137  |   +1.21  691 |   +0.84  844 |  +34.09   71 |  Alabama
 634  McKynnlie Dalan           =  +2.05      194  |   +1.32  637 |   +0.73  944 |   +9.07  778 |  Gonzaga
 635  Koko Akridge              =  +2.05      358  |   -0.03 1590 |   +2.08  219 |   +7.60  869 |  Sacramento St.
 636  Taylor Henderson          =  +2.05      431  |   +1.94  379 |   +0.10 1516 |   +7.24  884 |  Purdue
 637  Haven Ford                =  +2.05      406  |   +2.97  144 |   -0.92 2515 |  +12.57  607 |  Murray St.
 638  Lauren Whittaker          =  +2.04      352  |   +0.94  825 |   +1.10  652 |   +3.99 1155 |  Gonzaga
 639  Sarah Owona               =  +2.03      346  |   +0.89  862 |   +1.14  619 |   +9.41  759 |  Chattanooga
 640  Amiya Joyner              =  +2.03      192  |   +1.70  455 |   +0.33 1271 |  +28.63  144 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Alyse Aby                 =  +2.02      236  |   +0.01 1547 |   +2.01  244 |  +10.21  707 |  Eastern Wash.
 642  Leah Brooks               =  +2.02      201  |   +0.82  921 |   +1.20  580 |  +30.57  109 |  Alabama
 643  Amy Terrian               =  +2.01      245  |   +0.34 1271 |   +1.67  363 |  +23.02  262 |  Michigan St.
 644  Ella Uriarte              =  +2.01      340  |   +0.93  836 |   +1.08  663 |  +13.48  568 |  Idaho
 645  Amber Tretter             =  +2.01      290  |   +1.06  754 |   +0.94  756 |   +9.85  730 |  Miami (OH)
 646  Sarah Taub                =  +2.00      156  |   -0.28 1840 |   +2.29  160 |   +2.60 1274 |  McNeese
 647  Maggie Warpus             =  +2.00      238  |   +0.80  932 |   +1.19  585 |   +8.19  823 |  Oregon St.
 648  Natasa Tausova            =  +1.99      258  |   +2.07  338 |   -0.08 1709 |  +10.02  718 |  San Francisco
 649  Kendall Carruthers        =  +1.99      273  |   +0.95  818 |   +1.04  687 |   +5.66 1020 |  Toledo
 650  Hailey Adams              =  +1.99      417  |   -0.25 1797 |   +2.24  172 |  +13.64  562 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Alexis Black              =  +1.98      109  |   +0.56 1118 |   +1.43  455 |  +20.23  339 |  Fordham
 652  JaNyla Bush               =  +1.97      294  |   +0.26 1334 |   +1.72  343 |   +8.34  814 |  Missouri St.
 653  Tutu Clayton              =  +1.97      402  |   +1.19  699 |   +0.78  899 |  +10.44  700 |  UIC
 654  Lilly Williams            =  +1.97      122  |   +1.00  790 |   +0.96  746 |  +29.64  126 |  Michigan St.
 655  Ivana Krajina             =  +1.96      105  |   +0.33 1285 |   +1.63  373 |  +21.05  315 |  LMU (CA)
 656  Laniah Wills              =  +1.96      210  |   +2.22  290 |   -0.26 1897 |  +21.61  296 |  Butler
 657  Nyadieng Yiech            =  +1.96      372  |   +1.61  493 |   +0.35 1253 |   +6.18  985 |  Grand Canyon
 658  Gabby Grantham-Medley     =  +1.96      338  |   +1.91  387 |   +0.04 1583 |   +6.13  988 |  Duquesne
 659  Alyssa Sand               =  +1.95      302  |   +0.75  960 |   +1.20  578 |   +2.43 1290 |  St. Thomas (MN)
 660  Gina Davorija             =  +1.95      413  |   +3.42   96 |   -1.47 2845 |   +6.56  948 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Imani Lester              =  +1.95      211  |   +0.30 1302 |   +1.64  370 |  +21.77  289 |  Rutgers
 662  LaNae' Corbett            =  +1.94      269  |   -0.56 2089 |   +2.50  118 |   +8.09  834 |  Elon
 663  Quanirah Montague         =  +1.94      237  |   +0.56 1117 |   +1.38  475 |   +9.09  775 |  Auburn
 664  Stella Szabo              =  +1.94      295  |   +2.12  320 |   -0.18 1824 |   +1.55 1364 |  Pacific
 665  Averie Lower              =  +1.94      190  |   +1.57  504 |   +0.37 1241 |  +23.43  252 |  Arizona St.
 666  Juliann Woodard           =  +1.93      461  |   +0.78  944 |   +1.15  613 |   +7.73  864 |  High Point
 667  McKayla Hosley            =  +1.93      209  |   +1.41  592 |   +0.52 1104 |   +1.72 1345 |  Longwood
 668  Avery Wagner              =  +1.93      357  |   +0.41 1224 |   +1.53  405 |   +3.49 1201 |  Purdue Fort Wayne
 669  Natassja Kolff            =  +1.93      100  |   +0.29 1308 |   +1.64  372 |  +32.65   84 |  Rutgers
 670  Kinley Asp                =  +1.93      420  |   +1.50  541 |   +0.43 1184 |   +3.84 1171 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Natalia Martinez          =  +1.93      450  |   +0.87  879 |   +1.05  677 |   +5.90 1003 |  San Diego St.
 672  Allie Turner              =  +1.93      418  |   +0.70 1004 |   +1.23  560 |   +3.48 1203 |  Gonzaga
 673  Maya Braxton-Young        =  +1.92      331  |   +0.88  870 |   +1.04  685 |   +7.91  852 |  New Hampshire
 674  Chloe Spreen              =  +1.92      161  |   +0.66 1033 |   +1.26  547 |  +13.02  591 |  Illinois St.
 675  Opal Bird                 =  +1.92      386  |   +0.84  903 |   +1.08  662 |   +7.16  892 |  Wake Forest
 676  Shelley Duchemin          =  +1.92      211  |   +0.13 1442 |   +1.80  309 |   +3.21 1226 |  Seattle U
 677  Rebecca Donnelly          =  +1.92      342  |   +1.91  388 |   +0.01 1612 |   +2.13 1310 |  UC Davis
 678  Zoe Brooks                =  +1.92      337  |   +1.15  719 |   +0.76  921 |   +9.18  771 |  NC State
 679  Erin Martin               =  +1.92      112  |   -0.10 1647 |   +2.02  242 |   -6.76 2091 |  Tennessee St.
 680  Natalya Hodge             =  +1.92      295  |   +0.43 1204 |   +1.49  426 |  +13.88  553 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  La'Nya Foster             =  +1.91      347  |   +2.41  243 |   -0.49 2110 |   +7.03  908 |  Georgia Tech
 682  Tyi Skinner               =  +1.91      304  |   +0.90  859 |   +1.01  706 |  +14.82  508 |  Syracuse
 683  Alyssa Jackson            =  +1.91      254  |   +1.17  707 |   +0.74  938 |   +9.47  752 |  San Diego St.
 684  BO.FROST                  =  +1.91      116  |   +0.88  873 |   +1.03  691 |  +19.07  370 |  Georgetown
 685  Kyndal Walker             =  +1.91      218  |   +0.75  964 |   +1.16  609 |   +0.14 1495 |  Georgia Tech
 686  Bella Flemings            =  +1.90      274  |   +0.35 1268 |   +1.55  393 |   +7.16  891 |  Duke
 687  Kayleigh Heckel           =  +1.90      166  |   +1.42  581 |   +0.47 1142 |   +9.86  729 |  UConn
 688  Caitlyn Kramer            =  +1.90      299  |   +1.02  778 |   +0.87  824 |   +2.65 1272 |  Brown
 689  Abigail Wright            =  +1.89      373  |   +0.90  860 |   +1.00  719 |   +4.65 1108 |  Harvard
 690  Yohana Fami               =  +1.89      207  |   -0.48 2023 |   +2.38  137 |  +20.67  325 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Camryn Runner             =  +1.89      427  |   +1.61  494 |   +0.28 1316 |  +12.60  603 |  Colorado St.
 692  Dyani Ananiev             =  +1.89      316  |   +1.73  441 |   +0.16 1454 |   +7.92  849 |  Portland
 693  Miriley Simon             =  +1.88      275  |   +1.16  714 |   +0.72  949 |   +3.25 1223 |  North Dakota St.
 694  Ella Weaver               =  +1.88      337  |   +0.37 1253 |   +1.51  413 |   +5.68 1018 |  Toledo
 695  Aubrey Shaw               =  +1.88      186  |   +0.12 1449 |   +1.76  322 |   +8.87  789 |  Harvard
 696  Taylor Wilson             =  +1.88      292  |   +0.57 1103 |   +1.30  519 |   +4.90 1091 |  Army West Point
 697  Michaela Fairwell         =  +1.87      154  |   +1.90  394 |   -0.02 1645 |  +12.78  596 |  UC San Diego
 698  Gift Ezekiel              =  +1.87      137  |   +1.28  657 |   +0.59 1049 |  +23.08  260 |  Iowa St.
 699  Natalie Wetzel            =  +1.87      230  |   +1.88  398 |   -0.01 1638 |  +23.19  256 |  Miami (FL)
 700  Dally Moreno              =  +1.86      170  |   +1.04  773 |   +0.82  862 |   +5.47 1040 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Ashley Redd               =  +1.86      234  |   -0.34 1897 |   +2.20  180 |   +3.12 1231 |  Binghamton
 702  Lauren Jacobs             =  +1.85      198  |   +0.93  834 |   +0.92  767 |  +22.83  265 |  Ole Miss
 703  Lea Bartelme              =  +1.85      270  |   +0.71  993 |   +1.14  624 |  +15.60  483 |  Maryland
 704  Hannah Wickstrom          =  +1.85      483  |   +1.89  395 |   -0.04 1664 |   +7.05  901 |  Purdue
 705  Amaya Stewart             =  +1.85      293  |   +1.67  467 |   +0.18 1431 |  +14.67  516 |  Rhode Island
 706  Tabitha Betson            =  +1.85      194  |   +0.88  875 |   +0.97  738 |  +27.71  158 |  Michigan St.
 707  Izzie Harms               =  +1.85      173  |   +0.12 1447 |   +1.72  341 |  +13.52  567 |  Boise St.
 708  Lara Alonso               =  +1.85      260  |   +0.06 1502 |   +1.79  313 |   +6.74  934 |  Oregon St.
 709  Kennedy Henry             =  +1.84      487  |   +2.46  239 |   -0.62 2226 |   -0.40 1544 |  Villanova
 710  Ana Pinheiro              =  +1.84      290  |   +0.66 1038 |   +1.18  595 |  +14.70  513 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ja'Kahla Craft            =  +1.84      438  |   +0.72  991 |   +1.12  636 |   +4.35 1130 |  Seton Hall
 712  Whitley Rogers            =  +1.84      311  |   +1.98  368 |   -0.14 1776 |  +10.40  702 |  Arkansas
 713  Florence Dallow           =  +1.84      251  |   +1.42  582 |   +0.41 1196 |  +11.30  656 |  Portland
 714  Lilly Taulelei            =  +1.84      228  |   +0.88  871 |   +0.96  749 |  +17.31  437 |  Rice
 715  Amber Bullard             =  +1.83      269  |   +0.72  984 |   +1.11  648 |   +8.82  793 |  Cincinnati
 716  Zania Socka-Nguemen       =  +1.83      290  |   +0.81  927 |   +1.02  702 |  +19.85  346 |  Indiana
 717  Kate Hollifield           =  +1.83      296  |   +1.31  645 |   +0.52 1106 |  +10.18  709 |  Western Caro.
 718  Jalynn Bristow            =  +1.82      398  |   +0.44 1196 |   +1.38  474 |  +10.62  691 |  Texas Tech
 719  Esmeralda Enriquez        =  +1.82      414  |   +1.29  651 |   +0.53 1098 |  +10.42  701 |  Houston
 720  Sophia Gregory            =  +1.82      276  |   -0.17 1724 |   +1.99  251 |   -0.65 1565 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Chelby Jordan             =  +1.82      393  |   +1.35  613 |   +0.46 1155 |   -5.67 2013 |  Belmont
 722  Raegan McCowan            =  +1.81      440  |   +2.66  195 |   -0.85 2445 |   +8.55  810 |  Houston
 723  Sharni Reisinger          =  +1.81      346  |   +0.41 1223 |   +1.40  462 |   +5.47 1039 |  Davidson
 724  Erica Moon                =  +1.81      339  |   +0.58 1094 |   +1.22  564 |   +4.75 1102 |  Georgia Tech
 725  Alyssa Berry              =  +1.80      215  |   +1.46  559 |   +0.34 1266 |   +5.96 1000 |  Purdue Fort Wayne
 726  Dionne Madjo              =  +1.80      261  |   +1.23  684 |   +0.57 1070 |   +9.89  726 |  San Diego St.
 727  Keiara Curtis             =  +1.80      224  |   +1.67  469 |   +0.13 1484 |   +1.71 1346 |  New Mexico
 728  Neleigh Gessert           =  +1.80      294  |   +1.29  654 |   +0.51 1110 |   +2.90 1244 |  Creighton
 729  Shannon Blacher           =  +1.80      304  |   +0.21 1369 |   +1.58  386 |   -2.52 1728 |  Southern Ind.
 730  Grace Ndubueze            =  +1.79      128  |   +0.06 1497 |   +1.73  338 |  +23.11  258 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Lana McCarthy             =  +1.79      246  |   +1.27  660 |   +0.52 1107 |  +15.45  489 |  Fairfield
 732  Lydia Ledford             =  +1.79      264  |   +0.42 1214 |   +1.37  484 |  +10.03  717 |  Chattanooga
 733  Sarah Rambus              =  +1.78      321  |   +1.00  793 |   +0.78  892 |  +14.21  539 |  Syracuse
 734  Elli Guiney               =  +1.78      401  |   +0.23 1353 |   +1.55  395 |   +5.46 1042 |  Pepperdine
 735  Laylah Reese              =  +1.78      289  |   +0.02 1545 |   +1.76  324 |   -0.04 1511 |  Central Ark.
 736  Niamya Holloway           =  +1.77      310  |   +0.03 1537 |   +1.74  332 |   +2.61 1273 |  Creighton
 737  Addison Carr              =  +1.77      161  |   +0.38 1245 |   +1.39  469 |  +22.88  264 |  Texas St.
 738  Caitlyn Martin            =  +1.77      201  |   -0.15 1702 |   +1.91  277 |  +13.58  565 |  Fordham
 739  Grace Slaughter           =  +1.77      482  |   +2.53  221 |   -0.76 2352 |   +9.92  724 |  Missouri
 740  Kayla King                =  +1.76      180  |   +0.83  915 |   +0.93  760 |  +14.62  517 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Grace Galbavy             =  +1.76      273  |   -0.83 2317 |   +2.59  109 |   +9.52  750 |  Wake Forest
 742  Dani Carnegie             =  +1.76      340  |   +1.26  666 |   +0.50 1120 |  +19.34  358 |  Iowa
 743  Fiona Madigan             =  +1.76      120  |   +0.56 1113 |   +1.20  581 |   +3.34 1214 |  NIU
 744  Skylar Jones              =  +1.75      252  |   +1.99  367 |   -0.23 1871 |  +21.13  311 |  Baylor
 745  Kathy Kersaint            =  +1.75      334  |   +0.49 1163 |   +1.26  545 |   +8.74  798 |  Monmouth
 746  Aimee Michel              =  +1.75      392  |   +1.39  601 |   +0.36 1247 |   +9.89  727 |  New Mexico St.
 747  Adrianna Gonzalez         =  +1.75      392  |   +1.54  523 |   +0.21 1400 |   +4.46 1122 |  Iona
 748  Dani Ceseretti            =  +1.74      372  |   +1.82  415 |   -0.08 1717 |   +1.18 1394 |  Villanova
 749  Mimi Thiero               =  +1.73      107  |   +0.62 1061 |   +1.10  651 |  +30.66  107 |  Maryland
 750  Rhian Stokes              =  +1.73      163  |   -0.43 1981 |   +2.16  196 |   +3.66 1186 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Elyn Bowers               =  +1.72      364  |   +1.90  389 |   -0.18 1822 |   +8.00  842 |  Eastern Wash.
 752  Gina Nikola Pirjak        =  +1.72      297  |   +0.15 1417 |   +1.57  390 |  +17.40  433 |  Tulsa
 753  Lilah Moore               =  +1.72      227  |   +0.04 1518 |   +1.68  359 |   +1.62 1354 |  Northern Colo.
 754  Alyssa Ervin              =  +1.72      403  |   +1.29  652 |   +0.43 1182 |   +9.40  760 |  Furman
 755  Serenity Lancaster        =  +1.72      112  |   +1.46  560 |   +0.25 1354 |  +22.15  281 |  St. John's (NY)
 756  Gracie Grzesk             =  +1.71      203  |   +2.04  348 |   -0.32 1943 |   +9.08  777 |  Green Bay
 757  Teryn Gardner             =  +1.71      344  |   +2.59  210 |   -0.88 2478 |   +3.64 1190 |  Gonzaga
 758  Vanessa McManus           =  +1.70      190  |   +1.38  606 |   +0.32 1282 |  +10.67  687 |  Monmouth
 759  Alonya Waldon             =  +1.70      184  |   +2.05  345 |   -0.35 1955 |   +2.21 1305 |  North Florida
 760  Manuella Alves            =  +1.70      195  |   +0.90  853 |   +0.80  886 |  +34.47   69 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Natalia Chavez            =  +1.70      165  |   +1.51  533 |   +0.19 1425 |  +15.75  479 |  Abilene Christian
 762  Kylee Fox                 =  +1.70      341  |   +2.22  291 |   -0.53 2139 |   +2.82 1256 |  Santa Clara
 763  Rieyan DeSouze            =  +1.69      253  |   +0.88  869 |   +0.81  869 |  +12.71  598 |  Texas A&M
 764  Olivia Leung              =  +1.69      424  |   +0.94  824 |   +0.75  929 |   +7.45  872 |  Dayton
 765  NYA.ROBERTSON             =  +1.69      226  |   +1.47  557 |   +0.22 1387 |  +23.77  244 |  Tennessee
 766  Inia Jones                =  +1.69      262  |   +2.07  336 |   -0.38 2001 |   +5.07 1077 |  Bradley
 767  Theresa Hagans            =  +1.69      502  |   +0.15 1419 |   +1.54  398 |   +7.12  895 |  SMU
 768  Adriana Robles            =  +1.69      318  |   -0.24 1786 |   +1.93  266 |   -0.78 1577 |  UTSA
 769  Tootie Lockett            =  +1.68      273  |   +1.07  751 |   +0.60 1046 |  +17.20  441 |  Mississippi St.
 770  Emma Briggs               =  +1.67      363  |   +0.16 1409 |   +1.51  412 |  +10.97  664 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Ashna Tambe               =  +1.67      101  |   +1.03  775 |   +0.64 1013 |  +14.17  541 |  Penn
 772  Harmonie Ware             =  +1.66      195  |   +0.40 1226 |   +1.26  549 |  +18.07  410 |  Georgia
 773  Evelina Otto              =  +1.66      201  |   +1.07  753 |   +0.59 1050 |  +13.85  554 |  Utah
 774  Morgan Stewart            =  +1.66      319  |   +1.61  489 |   +0.04 1581 |  +13.28  579 |  Florida St.
 775  Mya Johnson               =  +1.65      106  |   +0.87  881 |   +0.78  903 |  +11.58  644 |  Bethune-Cookman
 776  Jordana Codio             =  +1.65      252  |   -0.26 1810 |   +1.91  278 |  +17.76  417 |  Georgia
 777  Zara Russell              =  +1.65      205  |   +1.31  643 |   +0.34 1270 |  +15.32  493 |  California
 778  Emilija Dakic             =  +1.64      140  |   +0.74  974 |   +0.91  786 |  +21.07  314 |  Iowa St.
 779  Lala Woods                =  +1.64      171  |   +1.32  640 |   +0.32 1281 |   +6.98  915 |  Maine
 780  Aniss Tagayi              =  +1.64      305  |   +1.23  680 |   +0.41 1204 |   -1.57 1646 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Jasmyn Cooper-Derba       =  +1.64      466  |   +2.33  272 |   -0.70 2286 |   +6.27  973 |  Northwestern
 782  Taija Sta. Maria          =  +1.63      341  |   +0.33 1281 |   +1.30  518 |   +6.38  963 |  Pepperdine
 783  Ainaya Williams           =  +1.63      245  |   +0.14 1431 |   +1.49  427 |   +7.02  911 |  Memphis
 784  Teigh Yeast               =  +1.62      401  |   +0.13 1437 |   +1.49  424 |   +2.17 1308 |  Robert Morris
 785  Deb Okechukwu             =  +1.62      108  |   +0.95  817 |   +0.67  991 |  +14.31  535 |  Stony Brook
 786  Brianne Bailey            =  +1.62      144  |   +0.80  937 |   +0.82  866 |   +4.89 1092 |  Montana St.
 787  Maya Aguilar              =  +1.61      245  |   +0.73  982 |   +0.89  812 |   -4.14 1870 |  Mercyhurst
 788  Mahli Abdouch             =  +1.61      315  |   +0.87  883 |   +0.74  935 |   +0.64 1449 |  South Dakota St.
 789  Alyssa Koerkenmeier       =  +1.61      281  |   -0.33 1886 |   +1.94  261 |   +6.75  933 |  Saint Louis
 790  Journee Hampton           =  +1.61      297  |   +0.32 1291 |   +1.29  529 |   +2.86 1249 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Harissoum Coulibaly       =  +1.60      261  |   +0.67 1025 |   +0.93  764 |  +19.54  354 |  Tennessee
 792  Jadyn Atchison            =  +1.60      246  |   +1.66  474 |   -0.06 1691 |   -1.13 1610 |  App State
 793  Safi Kolliegbo            =  +1.59      312  |   +0.85  901 |   +0.75  930 |   +1.78 1341 |  Delaware
 794  Bryn Martin               =  +1.59      131  |   +0.86  892 |   +0.73  941 |  +22.70  269 |  Ohio St.
 795  Cyanne Coe                =  +1.59      232  |   -0.37 1923 |   +1.96  258 |  +10.87  670 |  Fairfield
 796  Somto Okafor              =  +1.59      148  |   +0.51 1148 |   +1.08  659 |   +9.16  773 |  UCLA
 797  Allie Ziebell             =  +1.59      200  |   +1.53  528 |   +0.06 1560 |  +12.38  611 |  UConn
 798  Taliyah Logwood           =  +1.59      224  |   +1.24  674 |   +0.34 1259 |   +5.67 1019 |  Temple
 799  Shailyn Pinkney           =  +1.58      143  |   -0.08 1627 |   +1.66  365 |   +9.56  746 |  Seton Hall
 800  Brooke Bender             =  +1.58      140  |   +1.03  774 |   +0.55 1087 |   +6.89  926 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Trinity Moore             =  +1.58      342  |   +0.75  967 |   +0.83  853 |  +11.15  658 |  James Madison
 802  Natalie Picton            =  +1.58      359  |   -0.00 1560 |   +1.58  387 |   +6.95  921 |  Sacramento St.
 803  Rachel Wirts              =  +1.58      111  |   +0.41 1220 |   +1.17  602 |   +6.30  969 |  Villanova
 804  Aubrey Beckham            =  +1.58      306  |   -0.68 2189 |   +2.25  167 |  +16.79  452 |  Georgia
 805  Sinai Douglas             =  +1.58      229  |   +1.44  574 |   +0.14 1472 |   -1.63 1650 |  FGCU
 806  Jenessa Cotton            =  +1.57      142  |   -0.13 1683 |   +1.70  349 |  +11.50  646 |  Sacramento St.
 807  Mackenzie Shivers         =  +1.57      127  |   +0.70 1011 |   +0.87  823 |  +14.62  519 |  Oregon St.
 808  Jaelynn Housey            =  +1.57      336  |   +0.65 1048 |   +0.92  773 |   +2.10 1313 |  Fla. Atlantic
 809  Phoenix Stotijn           =  +1.57      309  |   +0.05 1515 |   +1.52  407 |   +8.94  783 |  Auburn
 810  Michelle Ugwah            =  +1.56      225  |   -0.19 1750 |   +1.75  327 |   +8.15  826 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Gabby Casey               =  +1.56      362  |   +1.51  538 |   +0.05 1573 |   -0.36 1536 |  Saint Joseph's
 812  Laura Williams            =  +1.55      222  |   -0.37 1930 |   +1.93  269 |  +19.85  347 |  Southern California
 813  Bella Toomey              =  +1.54      122  |   +0.03 1535 |   +1.51  411 |  +19.11  368 |  UNCW
 814  Lamiracle Lebon           =  +1.54      219  |   +0.57 1101 |   +0.97  743 |   +3.62 1192 |  Pacific
 815  Lani Smallwood            =  +1.54      123  |   +0.52 1141 |   +1.02  703 |  +23.02  263 |  Mississippi St.
 816  Aniya Hooker              =  +1.53      344  |   +1.67  463 |   -0.14 1775 |   +2.67 1268 |  Santa Clara
 817  Kendall Hendrix           =  +1.53      301  |   +0.37 1257 |   +1.16  604 |   -2.26 1705 |  Loyola Chicago
 818  Daejah Richmond           =  +1.53      337  |   +0.28 1315 |   +1.24  557 |   +7.48  870 |  Memphis
 819  Anyla Herbert             =  +1.52      348  |   +1.07  752 |   +0.45 1161 |   +4.01 1153 |  Iona
 820  Kaylinn Bethea            =  +1.50      242  |   +1.93  383 |   -0.43 2047 |   +1.14 1400 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Landon Forbes             =  +1.50      220  |   +0.92  840 |   +0.58 1059 |  +10.28  705 |  Missouri St.
 822  Emmy Ersdala              =  +1.50      102  |   +0.45 1183 |   +1.05  681 |   +9.19  770 |  UC Davis
 823  Anala Nelson              =  +1.50      319  |   +0.38 1244 |   +1.12  638 |   +7.07  898 |  ETSU
 824  Neenah George             =  +1.50      304  |   +1.66  471 |   -0.17 1801 |   -1.56 1644 |  Northern Colo.
 825  Anne Bair                 =  +1.49      332  |   +1.56  508 |   -0.07 1705 |   +5.78 1011 |  George Washington
 826  Praise Egharevba          =  +1.49      153  |   +0.19 1383 |   +1.30  521 |   +5.09 1072 |  UTSA
 827  Louis Volker              =  +1.49      444  |   +1.28  659 |   +0.22 1390 |   +6.21  981 |  DePaul
 828  Alayna Rocco              =  +1.49      174  |   +0.49 1164 |   +1.00  714 |   +7.40  878 |  Harvard
 829  Kam Herring               =  +1.49      132  |   +1.35  620 |   +0.14 1473 |  +13.09  586 |  Marquette
 830  Lucile Jerome             =  +1.49      455  |   +2.18  302 |   -0.69 2283 |   +3.08 1234 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  London Weaver             =  +1.49      215  |   +0.26 1332 |   +1.22  562 |  +11.10  660 |  Chattanooga
 832  Mary Hollensteiner        =  +1.48      196  |   +0.24 1350 |   +1.24  556 |   +8.11  832 |  Harvard
 833  Daniela López             =  +1.48      322  |   -0.12 1670 |   +1.60  381 |   +5.86 1007 |  ETSU
 834  Hila Karsh                =  +1.48      214  |   +1.01  788 |   +0.47 1143 |   +6.25  975 |  Xavier
 835  Daniele Paunksnyte        =  +1.48      417  |   +1.48  550 |   -0.00 1625 |   +3.89 1164 |  Boston College
 836  Joy Egbuna                =  +1.48      112  |   +1.01  784 |   +0.46 1154 |  +21.64  293 |  Florida St.
 837  Amirah Anderson           =  +1.48      405  |   +1.99  363 |   -0.52 2131 |  +23.86  243 |  Alabama
 838  Ella Wigal                =  +1.47      222  |   -1.03 2468 |   +2.50  115 |   -1.48 1638 |  Winthrop
 839  Hannah Kohn               =  +1.47      405  |   +2.10  330 |   -0.62 2228 |  +11.89  629 |  South Fla.
 840  Delilah Soltys            =  +1.47      319  |   +0.28 1323 |   +1.19  587 |  +10.76  681 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Savannah Curry            =  +1.46      250  |   +0.62 1065 |   +0.85  836 |  +13.38  571 |  South Fla.
 842  Solenne Olenga            =  +1.46      259  |   +0.66 1036 |   +0.80  876 |   +0.94 1413 |  Lamar University
 843  Alaina Williams           =  +1.46      246  |   +0.85  902 |   +0.62 1036 |   +8.87  787 |  UMBC
 844  Gia Vukona                =  +1.46      142  |   +0.57 1099 |   +0.89  813 |   +5.53 1032 |  Idaho St.
 845  Jamisyn Stinson           =  +1.46      251  |   +2.07  334 |   -0.61 2218 |   -0.78 1578 |  North Florida
 846  Ava Uhrich                =  +1.46      412  |   +1.01  783 |   +0.44 1166 |   -0.82 1584 |  Southern Utah
 847  Kloe Froebe               =  +1.46      429  |   +1.63  484 |   -0.17 1808 |  +12.63  600 |  Colorado St.
 848  Jelena Bulajic            =  +1.46      399  |   +1.55  518 |   -0.10 1734 |   +7.91  851 |  Purdue
 849  Jasleen Green             =  +1.46      335  |   +2.59  211 |   -1.13 2664 |   +7.03  909 |  Arizona
 850  Joanie Quinn              =  +1.45      324  |   +0.44 1195 |   +1.01  711 |   -1.71 1662 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Jyah LoVett               =  +1.45      292  |   +0.63 1058 |   +0.82  861 |   +4.42 1124 |  Toledo
 852  Kaniya Boyd               =  +1.45      370  |   +0.33 1280 |   +1.12  637 |   +6.90  925 |  Texas A&M
 853  Kailyn Fields             =  +1.45      287  |   +0.77  950 |   +0.68  983 |   -2.09 1692 |  Radford
 854  Khia Miller               =  +1.45      484  |   +1.11  737 |   +0.34 1261 |   +6.29  971 |  Georgetown
 855  Vivien Nejašmić           =  +1.45      289  |   -0.59 2113 |   +2.03  238 |   +0.50 1459 |  La Salle
 856  Dymonique Maxie           =  +1.44      289  |   +0.82  924 |   +0.62 1030 |   +4.49 1120 |  UC San Diego
 857  Idara Udo                 =  +1.44      290  |   -0.14 1700 |   +1.58  388 |   -1.35 1624 |  UTSA
 858  Brooklynn Haywood         =  +1.43      311  |   +0.87  878 |   +0.56 1083 |  +10.58  692 |  Oregon
 859  Ashlyn Rean               =  +1.43      318  |   +0.42 1210 |   +1.01  709 |  +14.57  521 |  Fresno St.
 860  Camryn Tade               =  +1.43      337  |   +1.16  716 |   +0.27 1334 |   +3.94 1161 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Magdalena Winter          =  +1.43      287  |   -0.31 1867 |   +1.74  333 |  +10.79  679 |  UIC
 862  Kamie Ellis               =  +1.42      191  |   +1.50  539 |   -0.08 1715 |   +4.55 1112 |  Ohio
 863  Lucia France              =  +1.42      189  |   +1.00  795 |   +0.42 1187 |   +9.03  780 |  ETSU
 864  Ariel Little              =  +1.42      293  |   +0.65 1045 |   +0.77  915 |   +6.16  986 |  Stony Brook
 865  Sofia Munoz               =  +1.42      184  |   +1.08  748 |   +0.34 1265 |   +9.13  774 |  Georgia Tech
 866  Nicole Ogun               =  +1.41      349  |   +0.60 1084 |   +0.82  865 |   -7.15 2117 |  Utah St.
 867  Kyla Abraham              =  +1.41      137  |   +0.23 1361 |   +1.19  591 |  +26.20  193 |  Baylor
 868  Eva Agba                  =  +1.41      270  |   +0.45 1182 |   +0.96  750 |  +11.37  653 |  New Mexico St.
 869  Savi Mi                   =  +1.41      190  |   +1.57  503 |   -0.16 1795 |  +10.14  711 |  San Francisco
 870  Desrae Kyles              =  +1.41      225  |   +0.61 1066 |   +0.80  887 |  +17.54  425 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Ella Bobe                 =  +1.41      173  |   +1.31  644 |   +0.10 1525 |   -2.83 1759 |  Southern Ind.
 872  McKinley Willardson       =  +1.40      233  |   -0.75 2250 |   +2.16  198 |   +7.78  860 |  California Baptist
 873  Zoey Ward                 =  +1.40      530  |   +2.07  339 |   -0.67 2262 |   +3.85 1168 |  DePaul
 874  Malia Ruud                =  +1.40      283  |   +0.06 1501 |   +1.34  497 |   -1.10 1606 |  Washington St.
 875  Emily Eadie               =  +1.40      222  |   +0.69 1015 |   +0.71  964 |   +6.58  946 |  Princeton
 876  Kamora Pruitt             =  +1.40      255  |   -0.11 1658 |   +1.51  414 |   +9.18  772 |  NC State
 877  Stephanie Okechukwu       =  +1.40      209  |   +0.31 1296 |   +1.08  658 |  +14.13  545 |  Texas Tech
 878  Elena Alvarez Castellanos =  +1.39      349  |   +0.41 1217 |   +0.98  735 |   +3.70 1183 |  Davidson
 879  Jada Kendrick             =  +1.39      231  |   -1.45 2733 |   +2.84   70 |   +2.57 1279 |  Howard
 880  Mariyah Noel              =  +1.39      234  |   -1.00 2441 |   +2.39  132 |   +7.09  896 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Kinley Lewis              =  +1.39      184  |   +0.08 1483 |   +1.31  515 |  +11.60  641 |  James Madison
 882  Karrington Asp            =  +1.38      319  |   +1.19  698 |   +0.19 1419 |   +0.34 1473 |  North Dakota St.
 883  Nicole Torresani          =  +1.38      408  |   +0.22 1365 |   +1.16  606 |   +7.27  882 |  VCU
 884  Keslyn Secrist            =  +1.38      386  |   +2.18  303 |   -0.80 2393 |  +11.89  630 |  Murray St.
 885  Hayleigh Breland          =  +1.38      435  |   +1.35  619 |   +0.02 1597 |   +7.81  858 |  Southern Miss.
 886  Julia Dalan               =  +1.38      250  |   +0.43 1198 |   +0.94  755 |  +11.20  657 |  Portland
 887  Ava Schmidt               =  +1.38      109  |   +0.75  962 |   +0.62 1029 |  +16.40  461 |  Santa Clara
 888  Chloe Dix                 =  +1.37      154  |   +0.91  852 |   +0.47 1148 |   +7.06  900 |  Columbia
 889  Shadasia Brackens         =  +1.37      284  |   +0.90  856 |   +0.47 1145 |   -2.65 1739 |  Old Dominion
 890  Ashley Singhateh          =  +1.37      430  |   +1.28  658 |   +0.09 1533 |   -2.14 1697 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Paloma Garcia Rosado      =  +1.37      248  |   -0.12 1678 |   +1.49  425 |   +4.09 1150 |  Hofstra
 892  AVERY.HURST               =  +1.37      351  |   +1.49  545 |   -0.12 1756 |   -5.37 1992 |  Kansas City
 893  Stella Lockhart           =  +1.37      181  |   +0.45 1185 |   +0.92  778 |   +6.80  929 |  Georgetown
 894  Abbey Schreacke           =  +1.37      196  |   +1.48  549 |   -0.11 1751 |  +12.26  616 |  Missouri
 895  Nasi Simmons              =  +1.36      188  |   +0.52 1137 |   +0.83  850 |   +7.41  876 |  Columbia
 896  Payton Muma               =  +1.36      218  |   +1.34  627 |   +0.02 1598 |   -7.79 2171 |  Wyoming
 897  J'Niya Weaver             =  +1.36      179  |   +1.26  667 |   +0.10 1521 |   -0.88 1590 |  Jacksonville
 898  Candace Kpetikou          =  +1.36      352  |   +0.99  799 |   +0.37 1238 |  +10.84  676 |  UCF
 899  Lauren Johnson            =  +1.36      271  |   -0.07 1624 |   +1.43  452 |   +3.01 1237 |  Utah Valley
 900  Shakira Gresham           =  +1.35      227  |   -0.01 1561 |   +1.36  487 |   -1.74 1664 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Aima Ofunrein             =  +1.35      268  |   +1.17  708 |   +0.18 1435 |   +2.60 1277 |  Brown
 902  Eris Lester               =  +1.35      173  |   +1.88  397 |   -0.53 2143 |  +10.90  666 |  Virginia
 903  Sylvie Jackson            =  +1.35      138  |   -0.43 1982 |   +1.78  314 |   +8.25  820 |  Davidson
 904  Adja Kane                 =  +1.35      398  |   +0.87  877 |   +0.47 1141 |   +8.14  827 |  SMU
 905  London Caldwell           =  +1.35      170  |   +0.89  866 |   +0.46 1156 |   +4.16 1147 |  Delaware
 906  Natalie Fox               =  +1.35      232  |   -0.17 1727 |   +1.52  408 |   +6.67  940 |  William & Mary
 907  Reyleigh Hess             =  +1.34      279  |   +1.33  632 |   +0.02 1602 |   +8.26  819 |  California Baptist
 908  Tessa Grady               =  +1.34      308  |   +1.57  502 |   -0.23 1870 |   +1.87 1332 |  Coastal Carolina
 909  Reganne Reardon           =  +1.34      234  |   +1.22  686 |   +0.12 1497 |   +4.17 1144 |  Army West Point
 910  Anastasija Veljovic       =  +1.34      314  |   -0.82 2306 |   +2.16  200 |   +6.23  979 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Antonicia Moultrie        =  +1.33      224  |   +0.65 1042 |   +0.68  979 |   +1.26 1386 |  Ohio
 912  Alicia Mitchell           =  +1.33      117  |   +1.08  749 |   +0.26 1343 |  +11.59  643 |  Columbia
 913  GiGi Gamble               =  +1.33      380  |   +1.45  567 |   -0.12 1753 |   +7.97  845 |  Monmouth
 914  Theresa Biladi            =  +1.33      328  |   +0.72  990 |   +0.61 1039 |   -3.78 1837 |  FDU
 915  Chinenye Odenigbo         =  +1.33      280  |   +0.94  826 |   +0.39 1219 |   +5.83 1008 |  Massachusetts
 916  Clare Valentine           =  +1.32      280  |   -0.60 2129 |   +1.93  268 |   +2.88 1245 |  Idaho St.
 917  Brooke McLeod             =  +1.32      318  |   +0.01 1550 |   +1.31  516 |   +7.95  847 |  Dayton
 918  Caterina Piatti           =  +1.32      369  |   +1.75  434 |   -0.43 2051 |   +7.15  893 |  Virginia
 919  Ja'naya Meyers            =  +1.32      225  |   +2.12  323 |   -0.80 2388 |  -16.14 2660 |  Morgan St.
 920  Alice Veilleux            =  +1.32      408  |   +1.52  531 |   -0.20 1838 |   -1.35 1625 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Emma Schoen               =  +1.32      171  |   +1.11  738 |   +0.21 1397 |  +14.94  504 |  Richmond
 922  Karisma Flores            =  +1.31      215  |   +0.33 1284 |   +0.98  730 |   +8.25  821 |  UC Santa Barbara
 923  Lynn Peters               =  +1.31      134  |   +0.72  986 |   +0.59 1051 |   +2.71 1263 |  Liberty
 924  Jordan Wood               =  +1.31      117  |   +0.67 1029 |   +0.64 1009 |   +9.87  728 |  Duke
 925  Jovi Lefotu               =  +1.31      257  |   -0.42 1972 |   +1.73  337 |   -2.23 1701 |  Hawaii
 926  Karina Bystry             =  +1.31      242  |   +0.44 1192 |   +0.86  828 |  +19.16  366 |  Butler
 927  Marissa Gingrich          =  +1.30      114  |   -0.04 1595 |   +1.34  495 |  +15.51  486 |  NJIT
 928  Maggie Hutka              =  +1.30      250  |   +0.50 1156 |   +0.80  879 |   +2.88 1248 |  Idaho St.
 929  Sahnya Jah                =  +1.30      213  |   +0.21 1376 |   +1.09  655 |   +5.29 1055 |  Cincinnati
 930  Vivian Onugha             =  +1.30      236  |   +0.20 1379 |   +1.10  653 |   +1.30 1382 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jada Maples               =  +1.30      114  |   +1.04  770 |   +0.25 1355 |  +18.92  377 |  Missouri
 932  Mable Doumbia             =  +1.29      229  |   -0.02 1570 |   +1.31  513 |   +7.40  877 |  FIU
 933  Xamiya Walton             =  +1.29      283  |   +1.50  540 |   -0.21 1849 |   +7.04  905 |  Northwestern
 934  Oshauna Holland           =  +1.29      341  |   +2.12  319 |   -0.84 2437 |   +6.32  967 |  Wake Forest
 935  Lydia Chatira             =  +1.28      399  |   +1.23  678 |   +0.05 1571 |   +3.81 1172 |  Harvard
 936  Maggie Taylor             =  +1.28      161  |   +0.70 1000 |   +0.58 1064 |   +2.60 1276 |  Drake
 937  Hillary Dawson            =  +1.28      209  |   +0.92  842 |   +0.36 1245 |  +17.79  416 |  Louisiana Tech
 938  Noa Morro                 =  +1.28      175  |   -0.43 1980 |   +1.71  346 |  +33.35   75 |  LSU
 939  Ella Riggs                =  +1.27      228  |   +0.34 1270 |   +0.93  763 |   -8.85 2236 |  Oakland
 940  Kaliyah Sain              =  +1.27      328  |   +1.00  791 |   +0.26 1341 |   -5.60 2008 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Loghan Johnson            =  +1.27      171  |   +0.53 1131 |   +0.74  939 |  +12.72  597 |  UNCW
 942  Brooke Fatupaito          =  +1.27      112  |   -0.17 1732 |   +1.44  448 |   +5.20 1061 |  Montana St.
 943  Allison Kaminski          =  +1.26      105  |   +1.43  577 |   -0.17 1805 |   -4.44 1905 |  FDU
 944  Zyanna Walker             =  +1.26      338  |   -0.05 1606 |   +1.31  512 |  +10.85  672 |  Colorado
 945  Mia Mancini               =  +1.26      362  |   +0.44 1193 |   +0.81  870 |   +7.87  855 |  Bryant
 946  Jaleesa Molina            =  +1.25      232  |   -0.32 1879 |   +1.57  389 |  +11.73  636 |  Syracuse
 947  Kobe Johnson              =  +1.25      126  |   +0.69 1018 |   +0.56 1082 |   +4.18 1139 |  UTEP
 948  Kristen McMillan          =  +1.25      282  |   -0.02 1574 |   +1.27  542 |   +1.86 1333 |  Indiana St.
 949  Kate Clarke               =  +1.25      497  |   +0.75  958 |   +0.49 1123 |   +4.51 1116 |  DePaul
 950  Breona Hurd               =  +1.25      393  |   +1.42  585 |   -0.18 1816 |   +7.04  906 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jaliya Davis              =  +1.24      420  |   +1.70  451 |   -0.47 2089 |   +7.27  883 |  Kansas
 952  Katie Donovan             =  +1.23      276  |   +0.08 1480 |   +1.15  610 |   +1.37 1377 |  Davidson
 953  Regan Williams            =  +1.22      144  |   +0.53 1128 |   +0.68  981 |   +8.12  830 |  Kansas
 954  Elisha Dykstra            =  +1.21      207  |   -0.04 1593 |   +1.25  554 |   -0.92 1592 |  Lindenwood
 955  Nile Muguira Orbe         =  +1.21      187  |   +0.36 1261 |   +0.85  837 |   +1.90 1324 |  Western Mich.
 956  Kejia Ran                 =  +1.21      254  |   +1.41  588 |   -0.20 1841 |   +5.41 1045 |  Xavier
 957  Saroiya Ajomale           =  +1.21      361  |   +1.52  532 |   -0.31 1931 |   +0.44 1466 |  Indiana St.
 958  Sophie Hawkinson          =  +1.21      273  |   +0.78  947 |   +0.43 1179 |   +0.47 1462 |  North Dakota St.
 959  Fanta Kone                =  +1.21      269  |   -0.50 2040 |   +1.71  345 |   +1.44 1372 |  Sam Houston
 960  Ava Andrews               =  +1.21      269  |   +0.71  994 |   +0.49 1127 |   +0.25 1481 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Zoli Khalil               =  +1.20      264  |   +0.70 1007 |   +0.51 1115 |   +0.91 1418 |  Towson
 962  Orlagh Gormley            =  +1.20      465  |   +0.98  802 |   +0.21 1394 |   -4.86 1945 |  Providence
 963  Ashleigh Battle           =  +1.20      200  |   -0.28 1841 |   +1.48  431 |   -7.42 2136 |  Charleston So.
 964  Sanaa Tripp               =  +1.19      183  |   -0.34 1900 |   +1.54  400 |  +17.59  422 |  St. John's (NY)
 965  Hodaya Kabada             =  +1.19      127  |   +0.80  931 |   +0.39 1221 |   +3.26 1221 |  CSUN
 966  Ava Leroux                =  +1.19      236  |   +1.35  622 |   -0.15 1787 |   +3.24 1224 |  Robert Morris
 967  E'Marriha Johnson         =  +1.19      203  |   +1.85  404 |   -0.66 2260 |  +14.35  533 |  Louisiana Tech
 968  Raevin Washington         =  +1.19      276  |   +1.38  607 |   -0.19 1829 |   +6.51  952 |  Duquesne
 969  Myanna Hatchette          =  +1.19      382  |   +0.13 1434 |   +1.06  674 |   +4.77 1101 |  Siena
 970  Lauryn Swann              =  +1.19      164  |   -0.12 1675 |   +1.31  514 |  +26.11  197 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Destinee Hooks            =  +1.19      366  |   +0.65 1043 |   +0.53 1095 |  +10.08  716 |  Texas Tech
 972  Taylor Young              =  +1.19      379  |   +1.39  602 |   -0.20 1840 |   +3.95 1159 |  Oregon St.
 973  Stella Mavuanga           =  +1.18      186  |   +0.27 1325 |   +0.91  784 |   +6.69  938 |  Xavier
 974  Emma Blair                =  +1.18      206  |   +0.18 1389 |   +1.00  718 |   +5.19 1063 |  USC Upstate
 975  De'Naya Rippey            =  +1.18      272  |   +1.63  482 |   -0.45 2075 |   +7.04  904 |  Duquesne
 976  Ella Brow                 =  +1.18      139  |   +1.34  626 |   -0.16 1794 |  +16.68  455 |  Baylor
 977  Darrionna Howard          =  +1.17      215  |   +0.86  888 |   +0.30 1297 |   -2.01 1685 |  N.C. A&T
 978  Emily Robinson            =  +1.16      465  |   +1.43  579 |   -0.27 1902 |   +9.42  756 |  Arkansas
 979  Kira Reynolds             =  +1.16      192  |   +0.14 1430 |   +1.02  700 |  +14.29  537 |  Colorado
 980  Addie Biel                =  +1.16      217  |   +1.36  612 |   -0.20 1837 |   +0.10 1498 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jocelyne Grier            =  +1.15      488  |   +0.83  918 |   +0.33 1279 |   +3.31 1216 |  Boston College
 982  Kyiah Prestridge          =  +1.15      281  |   +1.58  501 |   -0.43 2054 |  +11.46  649 |  Arkansas
 983  Lizzy Gruber              =  +1.15      322  |   +1.41  587 |   -0.26 1893 |   -3.99 1858 |  Maine
 984  Carleigh Wenzel           =  +1.15      197  |   +0.25 1345 |   +0.90  793 |  +23.56  250 |  Virginia Tech
 985  Sina Höllerl              =  +1.15      189  |   +0.79  942 |   +0.36 1246 |  +24.58  222 |  Oklahoma
 986  Brooke Wilson             =  +1.15      267  |   -0.14 1695 |   +1.28  532 |   +4.41 1125 |  Army West Point
 987  Gabriella Kelley          =  +1.14      127  |   +0.67 1028 |   +0.47 1140 |   +9.53  749 |  Penn
 988  Adama Badjie Coly         =  +1.14      206  |   +0.73  977 |   +0.41 1201 |   +7.01  912 |  FIU
 989  Kaylea Lacey              =  +1.14      316  |   +0.84  905 |   +0.30 1307 |   +2.00 1322 |  Wichita St.
 990  Brynna Pukis              =  +1.14      241  |   -0.07 1620 |   +1.21  574 |  +12.62  602 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Abby Tuttle               =  +1.13      322  |   +0.90  854 |   +0.23 1374 |   -7.26 2128 |  UNI
 992  Savannah Stricker         =  +1.13      146  |   +0.13 1436 |   +1.01  712 |   +0.82 1427 |  New Mexico
 993  Mackenzie Chatfield       =  +1.13      482  |   +0.58 1097 |   +0.56 1085 |   -2.56 1731 |  Washington St.
 994  Talayah Walker            =  +1.13      429  |   +1.41  589 |   -0.28 1907 |   +2.70 1265 |  Georgia Tech
 995  Jocelyn Land              =  +1.13      227  |   +1.23  679 |   -0.10 1736 |   -2.80 1754 |  Montana
 996  Reagan Hurst              =  +1.13      253  |   +1.06  757 |   +0.07 1552 |   +6.08  994 |  Massachusetts
 997  Raiane Dos Santos         =  +1.13      188  |   +0.88  872 |   +0.25 1353 |   +4.93 1089 |  Stony Brook
 998  Tish Blackwood            =  +1.13      206  |   -0.18 1747 |   +1.32  510 |   +8.06  839 |  Austin Peay
 999  Raven Preston             =  +1.13      196  |   +0.94  829 |   +0.19 1415 |   -0.17 1518 |  App State
1000  Tamia Watkins             =  +1.13      312  |   +0.24 1351 |   +0.89  811 |   +3.36 1211 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Nevaeh Caffey             =  +1.13      494  |   +1.62  486 |   -0.50 2111 |   +8.56  808 |  Missouri
1002  Destiny Bynum-Johnson     =  +1.13      346  |   +1.00  797 |   +0.13 1485 |   -2.18 1699 |  Howard
1003  Jeriyah Baines            =  +1.13      100  |   +0.64 1055 |   +0.49 1130 |   +0.68 1444 |  East Texas A&M
1004  Esther Rodellar           =  +1.12      213  |   +0.42 1213 |   +0.71  966 |   +0.69 1442 |  Sam Houston
1005  Ramiyah Byrd              =  +1.12      114  |   +0.76  955 |   +0.36 1244 |  +14.62  518 |  Wake Forest
1006  Mariah Cross              =  +1.12      222  |   +0.91  851 |   +0.21 1395 |   +3.60 1194 |  Temple
1007  Elina Aarnisalo           =  +1.12      264  |   +1.51  536 |   -0.39 2003 |   +5.52 1033 |  UCLA
1008  Angelica Velez            =  +1.12      206  |   +0.72  987 |   +0.40 1210 |  +14.29  536 |  Syracuse
1009  Amaya Williams            =  +1.11      163  |   +0.27 1329 |   +0.85  840 |  +20.55  332 |  Arizona St.
1010  Avery Watkins             =  +1.11      133  |   +0.26 1335 |   +0.85  835 |  +19.00  374 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kiera Pemberton           =  +1.11      338  |   +1.01  787 |   +0.10 1523 |   +5.32 1053 |  San Diego
1012  Gianna Smith              =  +1.10      120  |   +1.17  711 |   -0.07 1698 |  +14.58  520 |  Colorado St.
1013  Gabby Robinson            =  +1.10      103  |   +0.33 1283 |   +0.77  907 |   +0.93 1416 |  Cal Poly
1014  Layla-J Cameron           =  +1.10      145  |   +0.87  885 |   +0.23 1376 |   +1.74 1343 |  Central Ark.
1015  Bri Robinson              =  +1.10      220  |   +0.11 1457 |   +0.99  721 |   +8.87  788 |  South Dakota
1016  Macy Spencer              =  +1.10      436  |   -0.28 1832 |   +1.38  478 |   +6.32  965 |  VCU
1017  Kyla Bryant               =  +1.10      293  |   +0.56 1110 |   +0.53 1096 |   +2.77 1260 |  Ga. Southern
1018  Camila De Pool            =  +1.10      115  |   +0.19 1387 |   +0.91  785 |   +2.82 1255 |  Col. of Charleston
1019  Sara Mangan               =  +1.09      326  |   +1.95  377 |   -0.86 2456 |   +6.03  995 |  Portland
1020  Emmah McAmis              =  +1.09      323  |   +1.16  717 |   -0.07 1700 |   +5.43 1044 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Summer Yancy              =  +1.09      360  |   +0.62 1062 |   +0.47 1149 |   +5.52 1034 |  George Mason
1022  Marta Moscarella          =  +1.09      183  |   +2.08  332 |   -0.99 2562 |   +7.89  854 |  Xavier
1023  Fiona Hastick             =  +1.09      307  |   +0.42 1205 |   +0.66  996 |   +3.30 1217 |  Army West Point
1024  Kortney Doman             =  +1.08      407  |   +0.39 1234 |   +0.69  973 |   -0.97 1598 |  Southern Utah
1025  Giana Hoddinott           =  +1.08      205  |   +0.32 1289 |   +0.77  919 |   +6.32  966 |  Rider
1026  Tierney Madigan           =  +1.08      315  |   +1.70  452 |   -0.62 2229 |   -3.21 1792 |  Milwaukee
1027  Kate Amelotte             =  +1.08      221  |   -0.36 1919 |   +1.44  447 |   +0.52 1457 |  Creighton
1028  Meri Kanerva              =  +1.08      464  |   +0.10 1471 |   +0.98  731 |   +2.85 1250 |  Xavier
1029  Doneelah Washington       =  +1.08      290  |   +0.33 1277 |   +0.74  934 |  +19.29  359 |  Ole Miss
1030  Ines Bettencourt          =  +1.08      363  |   -0.06 1612 |   +1.13  628 |   +1.89 1328 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Grace McDonough           =  +1.07      311  |   +1.21  690 |   -0.13 1768 |  +10.82  678 |  James Madison
1032  Yasmeen Schmidt           =  +1.06      199  |   +0.80  938 |   +0.27 1336 |   +8.24  822 |  Grand Canyon
1033  Ally Hollifield           =  +1.06      319  |   +0.07 1489 |   +0.99  723 |   +7.62  868 |  Western Caro.
1034  Samirah Mamoudou          =  +1.06      215  |   +1.67  468 |   -0.61 2206 |   -4.10 1865 |  Jacksonville
1035  Ivy Brown                 =  +1.05      277  |   +0.39 1235 |   +0.66  995 |  +13.64  561 |  Fresno St.
1036  Tessa Liggio              =  +1.05      320  |   +1.42  584 |   -0.37 1982 |   -0.17 1517 |  Bucknell
1037  Molly Rullo               =  +1.05      344  |   +0.90  858 |   +0.15 1459 |   +4.17 1143 |  Drexel
1038  Mia Broom                 =  +1.05      420  |   +1.09  744 |   -0.04 1668 |   +4.51 1117 |  Columbia
1039  Ella Trinkaus             =  +1.05      204  |   +0.15 1414 |   +0.89  804 |   +5.27 1058 |  St. Bonaventure
1040  Emma Haan                 =  +1.05      340  |   +1.96  375 |   -0.91 2504 |   +2.94 1240 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Kyla Hollier              =  +1.04      114  |   +0.15 1415 |   +0.89  810 |  +14.15  543 |  Colorado St.
1042  Yakiya Milton             =  +1.04      118  |   +0.60 1081 |   +0.44 1167 |  +15.14  500 |  Clemson
1043  Tiara Bellamy             =  +1.04      271  |   +0.66 1034 |   +0.38 1227 |   +6.78  930 |  UMBC
1044  Leah Keyes                =  +1.04      104  |   -0.17 1726 |   +1.21  575 |  +16.02  472 |  UNCW
1045  Lyriq Mastin              =  +1.03      217  |   -0.05 1601 |   +1.08  660 |   +3.34 1213 |  Tennessee Tech
1046  Maia Jones                =  +1.03      339  |   +2.55  218 |   -1.52 2868 |   +1.16 1396 |  Santa Clara
1047  Rose Simpson              =  +1.02      210  |   +0.97  805 |   +0.05 1575 |   +1.32 1381 |  UNC Greensboro
1048  Carmaya Bowman            =  +1.02      178  |   +0.11 1459 |   +0.92  774 |   -3.27 1795 |  Mercyhurst
1049  Gracyn Lovette            =  +1.02      377  |   +0.38 1247 |   +0.65 1006 |   -1.42 1632 |  Lehigh
1050  Shay Ijiwoye              =  +1.02      484  |   +0.89  865 |   +0.13 1478 |   -5.63 2012 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Bailey Flavell            =  +1.02      367  |   +0.86  894 |   +0.16 1451 |   -3.90 1849 |  Hawaii
1052  Heloisa Carrera           =  +1.02      305  |   +0.81  930 |   +0.21 1399 |  +18.43  401 |  Arizona St.
1053  Talia Maxwell             =  +1.02      260  |   +1.67  465 |   -0.65 2250 |   +0.78 1431 |  Cal St. Fullerton
1054  Laine McGurk              =  +1.02      342  |   +0.03 1538 |   +0.99  726 |   +4.33 1134 |  Drexel
1055  Naylee Cortes             =  +1.01      195  |   +0.12 1450 |   +0.90  803 |  +12.20  617 |  UNCW
1056  CJ Latta                  =  +1.01      225  |   +1.61  490 |   -0.60 2201 |   +5.15 1065 |  Boise St.
1057  Brooke Nichelson          =  +1.01      176  |   +0.50 1157 |   +0.51 1108 |   +8.11  833 |  Eastern Ky.
1058  Ava Zediker               =  +1.01      453  |   +1.47  555 |   -0.47 2086 |   +0.10 1499 |  Creighton
1059  Alexis Cortez             =  +1.01      367  |   +0.94  830 |   +0.07 1549 |   +2.11 1312 |  Air Force
1060  Malia Lenz                =  +1.00      104  |   +0.83  912 |   +0.17 1444 |  +11.89  631 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Maryn Archer              =  +1.00      101  |   +0.08 1478 |   +0.91  782 |  +11.83  633 |  Colorado St.
1062  Winner Bartholomew        =  +1.00      293  |   +0.41 1221 |   +0.59 1053 |   +7.06  899 |  Georgetown
1063  Monet Dance               =  +0.99      225  |   +0.29 1314 |   +0.71  962 |   +5.54 1031 |  William & Mary
1064  Elise Horne               =  +0.99      130  |   +0.84  910 |   +0.16 1456 |   -6.08 2049 |  UTRGV
1065  Chelsea Bishop            =  +0.99      209  |   +1.03  776 |   -0.04 1657 |   +1.58 1361 |  UT Arlington
1066  Pinja Paananen            =  +0.99      101  |   +0.30 1307 |   +0.69  975 |  +10.65  689 |  Sacramento St.
1067  Jade Jones                =  +0.99      301  |   -0.75 2252 |   +1.74  330 |   +6.92  923 |  Cincinnati
1068  Amari Worsham             =  +0.99      108  |   -0.23 1775 |   +1.21  570 |   +0.51 1458 |  Liberty
1069  Jessica Petrie            =  +0.98      188  |   +0.36 1264 |   +0.63 1027 |  +15.65  481 |  Indiana
1070  Allie Daniels             =  +0.98      258  |   +2.07  337 |   -1.09 2638 |  -12.22 2467 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Addison Rhodes            =  +0.98      266  |   +1.35  617 |   -0.37 1989 |  +11.02  663 |  Fairfield
1072  Jing Xuan Zheng           =  +0.98      394  |   -0.41 1953 |   +1.39  472 |  -10.21 2325 |  Tennessee St.
1073  Olivia Olson              =  +0.98      393  |   +0.28 1320 |   +0.70  969 |   +5.64 1022 |  Marshall
1074  Krista Lukasevica         =  +0.98      183  |   -0.27 1817 |   +1.24  555 |   +3.36 1210 |  UTEP
1075  Destiny Thomas            =  +0.98      253  |   +0.80  933 |   +0.17 1439 |   +5.06 1079 |  Memphis
1076  Kayl Petersen             =  +0.97      344  |   +0.65 1040 |   +0.32 1285 |   +4.32 1135 |  Marquette
1077  Marta Fernandez           =  +0.97      239  |   +1.12  733 |   -0.14 1779 |   +6.20  983 |  Cincinnati
1078  Kaylyn Buchanon           =  +0.97      109  |   +0.69 1014 |   +0.28 1322 |   +5.28 1057 |  Western Mich.
1079  Paulina Hernandez         =  +0.97      260  |   +0.43 1201 |   +0.54 1090 |   -2.47 1723 |  Youngstown St.
1080  Avery Sussex              =  +0.97      377  |   +0.37 1256 |   +0.60 1045 |   +0.03 1503 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Amina Gray                =  +0.97      431  |   +0.14 1424 |   +0.83  855 |   +0.73 1435 |  Arkansas St.
1082  Dora Kastl                =  +0.97      224  |   +1.20  695 |   -0.23 1866 |   +6.43  958 |  Yale
1083  Raina McGowens            =  +0.97      347  |   +0.42 1206 |   +0.54 1092 |   +8.83  792 |  Furman
1084  Amelia Pfeiffer           =  +0.96      151  |   +0.40 1229 |   +0.56 1080 |   +6.25  976 |  Tennessee Tech
1085  Alannah Nerocker          =  +0.96      258  |   -1.60 2803 |   +2.56  112 |   +0.43 1468 |  Bethune-Cookman
1086  Kennedy Holman            =  +0.96      147  |   -0.74 2238 |   +1.70  348 |  +12.60  604 |  Oregon
1087  Asani Ceaser              =  +0.95      217  |   +0.83  916 |   +0.12 1493 |   +3.15 1229 |  Harvard
1088  Savanna Creal             =  +0.95      261  |   +0.94  820 |   +0.01 1608 |   +3.85 1169 |  Vermont
1089  Chikae Desdunes           =  +0.95      195  |   +0.05 1510 |   +0.90  801 |  +18.90  378 |  Rutgers
1090  Jazmyne Jackson           =  +0.95      348  |   +1.72  442 |   -0.77 2367 |   -0.64 1564 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Krystal Arnason           =  +0.95      254  |   +0.03 1529 |   +0.92  779 |   +2.53 1281 |  Idaho St.
1092  Abigail Casper            =  +0.95      192  |   +0.47 1172 |   +0.48 1135 |   -0.23 1525 |  Holy Cross
1093  Asha Nightingale          =  +0.95      208  |   +0.13 1432 |   +0.82  868 |   +4.73 1106 |  Davidson
1094  Paris Gilmore             =  +0.95      184  |   +0.96  813 |   -0.01 1635 |   +8.26  818 |  Marshall
1095  Jovana Jevtovic           =  +0.95      137  |   +0.91  848 |   +0.04 1589 |  +16.62  457 |  California
1096  Athena Tomlinson          =  +0.95      474  |   +0.17 1396 |   +0.77  905 |   +3.28 1218 |  Boston College
1097  Jessica Ajayi             =  +0.94      135  |   +0.84  909 |   +0.10 1515 |   +7.98  844 |  San Diego
1098  Kynnedi Davis             =  +0.94      349  |   +0.88  874 |   +0.06 1556 |   +6.40  961 |  Southern Ill.
1099  Jayda McNabb              =  +0.94      391  |   +0.49 1161 |   +0.45 1163 |   +2.06 1316 |  Air Force
1100  Emma Leon                 =  +0.94      140  |   +0.71  997 |   +0.23 1377 |   -0.75 1575 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Madison Naro              =  +0.93      294  |   +0.26 1336 |   +0.67  988 |   +6.56  947 |  UC Santa Barbara
1102  Kailyn Gilbert            =  +0.93      465  |   -0.23 1776 |   +1.16  607 |   +8.95  782 |  Texas A&M
1103  Meredith Tippner          =  +0.93      338  |   -0.26 1806 |   +1.19  590 |   +7.00  913 |  High Point
1104  Mia Kalich                =  +0.93      295  |   +0.50 1155 |   +0.43 1183 |   -0.53 1553 |  Youngstown St.
1105  Erica Carr                =  +0.92      276  |   +0.80  934 |   +0.12 1495 |   -8.98 2243 |  Northwestern St.
1106  Keira Scott               =  +0.92      223  |   -0.27 1825 |   +1.19  586 |  +15.09  502 |  Syracuse
1107  Amiyah Buchanan           =  +0.92      217  |   +0.66 1032 |   +0.26 1348 |   -4.48 1914 |  Southern Ind.
1108  Eleonora Villa            =  +0.92      384  |   -0.28 1831 |   +1.20  584 |   -2.95 1768 |  Washington St.
1109  Hadley Thul               =  +0.92      306  |   +1.53  525 |   -0.61 2217 |   -0.77 1576 |  South Dakota St.
1110  Olivia Ostoni             =  +0.92      227  |   -0.23 1772 |   +1.14  618 |   -0.64 1563 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Kennedy Harris            =  +0.92      265  |   -0.00 1559 |   +0.92  775 |  +13.28  580 |  West Virginia
1112  Ja'Kyah Smith             =  +0.91      298  |   -0.28 1839 |   +1.19  589 |  +17.34  435 |  Tulane
1113  KaMyra Barber             =  +0.91      230  |   +0.28 1316 |   +0.62 1028 |   +4.51 1118 |  North Texas
1114  Caia Rose                 =  +0.90      214  |   -0.01 1567 |   +0.92  777 |  +18.80  384 |  Wisconsin
1115  Kendall Perry             =  +0.90      119  |   -0.04 1596 |   +0.94  754 |  +12.10  624 |  Georgetown
1116  Millie Pearson            =  +0.90      128  |   +0.63 1060 |   +0.28 1323 |   -8.78 2232 |  Morehead St.
1117  Laia Crespin Pastor       =  +0.90      348  |   +1.07  750 |   -0.17 1807 |   +5.73 1014 |  VCU
1118  Courtenay Lee             =  +0.90      110  |   -0.24 1784 |   +1.13  630 |   -9.38 2272 |  Southeast Mo. St.
1119  Carletta Bennett          =  +0.90      344  |   +0.84  911 |   +0.06 1562 |   -0.50 1549 |  Binghamton
1120  Ivona Djikanovic          =  +0.89      329  |   +0.96  814 |   -0.07 1697 |   +5.34 1051 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Jasmyn Lott               =  +0.89      341  |   +1.19  697 |   -0.30 1925 |   -1.46 1635 |  UNLV
1122  Maliyah Meeks             =  +0.89      163  |   +0.76  952 |   +0.12 1494 |   -2.82 1758 |  Troy
1123  Aurelie Vanderstraeten    =  +0.89      236  |   +0.28 1317 |   +0.60 1043 |   +0.22 1486 |  Bowling Green
1124  Filippa Tilliander        =  +0.89      151  |   -0.85 2334 |   +1.74  331 |  +10.47  695 |  Oregon
1125  Elisabeth Aegisdottir     =  +0.89      224  |   +0.67 1030 |   +0.22 1389 |   -3.17 1788 |  Liberty
1126  Kaelyn Hamilton           =  +0.89      341  |   +1.56  515 |   -0.67 2266 |   +7.30  881 |  Houston
1127  Princess Okafor Nweze     =  +0.88      173  |   +0.39 1238 |   +0.50 1118 |   -0.53 1554 |  CSUN
1128  Helen Holley              =  +0.88      208  |   +0.45 1187 |   +0.43 1176 |   -3.84 1843 |  Ball St.
1129  Laterria Green            =  +0.88      103  |   +0.09 1476 |   +0.79  890 |   +1.42 1375 |  Longwood
1130  Helena Danielewicz        =  +0.88      250  |   +0.91  850 |   -0.03 1653 |   +7.45  875 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Kadidia Toure             =  +0.88      133  |   +1.19  701 |   -0.31 1934 |  +21.08  313 |  Wisconsin
1132  Greta Ramon               =  +0.88      184  |   -0.27 1828 |   +1.15  611 |   +0.60 1451 |  North Ala.
1133  Evyn Carrier              =  +0.87      190  |   +1.38  604 |   -0.52 2129 |   +9.95  721 |  UIC
1134  Tamya Smith               =  +0.86      238  |   +1.79  426 |   -0.92 2514 |   +3.84 1170 |  Memphis
1135  Piper Engelby             =  +0.86      330  |   -0.36 1914 |   +1.22  568 |   +6.26  974 |  NJIT
1136  Evie Bruce                =  +0.86      150  |   +0.73  976 |   +0.13 1489 |  +10.85  673 |  Chattanooga
1137  Ava Card                  =  +0.86      236  |   +0.65 1050 |   +0.21 1401 |   +9.46  753 |  Chattanooga
1138  Shamira Morton            =  +0.86      177  |   +0.93  837 |   -0.07 1706 |   +3.50 1200 |  Seton Hall
1139  Sophia Askew-Goncalves    =  +0.85      115  |   +0.73  981 |   +0.12 1492 |  -10.99 2388 |  Grambling
1140  Kirston Verhulst          =  +0.85      377  |   +0.70 1005 |   +0.15 1461 |   -0.20 1522 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Denza Allen               =  +0.85      287  |   +1.11  734 |   -0.27 1898 |   -6.81 2095 |  Valparaiso
1142  Kaemyn Bekemeier          =  +0.85      422  |   -0.66 2178 |   +1.50  417 |   +5.63 1024 |  Missouri St.
1143  Bailey Tabeling           =  +0.84      288  |   +0.76  956 |   +0.08 1540 |   -0.96 1596 |  Ohio
1144  Gerda Raulusaityte        =  +0.84      273  |   +0.41 1222 |   +0.43 1177 |   +5.11 1071 |  Arizona
1145  Shariah Gailes            =  +0.84      265  |   +0.94  821 |   -0.10 1738 |   -0.97 1597 |  Canisius
1146  Cerina Rolle              =  +0.84      422  |   +0.93  838 |   -0.09 1725 |   -1.81 1671 |  FGCU
1147  Ajong Lual                =  +0.84      100  |   -0.02 1575 |   +0.86  830 |   +9.32  764 |  Sacramento St.
1148  Beautiful Waheed          =  +0.83      250  |   -0.44 1984 |   +1.27  540 |   +9.70  739 |  Arkansas
1149  Taya Ellis                =  +0.83      246  |   -0.29 1847 |   +1.12  635 |  +18.54  398 |  Butler
1150  Danae Powell              =  +0.83      332  |   -1.33 2671 |   +2.16  195 |   +6.02  996 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Marina Radocaj            =  +0.83      175  |   -0.32 1874 |   +1.15  614 |   +1.50 1366 |  Pacific
1152  Ellie McDermid            =  +0.83      445  |   -0.68 2187 |   +1.51  416 |   -1.28 1620 |  Bradley
1153  Casey Harter              =  +0.83      494  |   +2.24  285 |   -1.42 2817 |   +4.37 1128 |  Northwestern
1154  Lilli Barnes              =  +0.83      347  |   +1.06  760 |   -0.23 1869 |   -3.56 1822 |  Ball St.
1155  Nataliyah Gray            =  +0.83      223  |   +0.10 1462 |   +0.72  948 |  +14.74  512 |  Tulane
1156  Cail Jahnke               =  +0.83      109  |   -0.18 1735 |   +1.00  716 |  +18.33  404 |  Colorado
1157  Bailey Hape               =  +0.83      161  |   -0.05 1610 |   +0.88  820 |   -3.74 1831 |  Samford
1158  Aurora Almón              =  +0.83      126  |   -0.16 1714 |   +0.98  732 |  +15.60  484 |  Florida
1159  Mya Kone                  =  +0.82      428  |   -0.71 2218 |   +1.53  401 |   +0.67 1445 |  Middle Tenn.
1160  Makena Christian          =  +0.81      179  |   +0.81  929 |   +0.00 1614 |  +23.86  242 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Hilary Behrens            =  +0.81      129  |   +1.82  416 |   -1.01 2576 |   +0.64 1448 |  South Dakota St.
1162  Pien Steenbergen          =  +0.81      209  |   -0.70 2205 |   +1.51  415 |   +8.09  835 |  Texas A&M
1163  Ashleigh Connor           =  +0.81      352  |   +0.50 1152 |   +0.30 1295 |  +10.44  699 |  Iowa St.
1164  Erin Condron              =  +0.80      313  |   +0.17 1394 |   +0.63 1021 |   +0.94 1414 |  UC San Diego
1165  Yu Han Lin                =  +0.80      359  |   +0.82  923 |   -0.01 1639 |   +2.50 1284 |  Marquette
1166  Lexi Carlsen              =  +0.80      285  |   +1.19  700 |   -0.39 2006 |   -0.43 1546 |  Drake
1167  Awa Fane                  =  +0.80      173  |   -0.63 2148 |   +1.43  453 |   +5.46 1041 |  Stony Brook
1168  Ann Zachariah             =  +0.80      272  |   +0.83  917 |   -0.03 1651 |   +8.66  802 |  VCU
1169  Zoe Shaw                  =  +0.80      120  |   +0.54 1123 |   +0.26 1349 |  +13.24  582 |  UC Santa Barbara
1170  Evelyn McKnight           =  +0.80      290  |   +0.47 1174 |   +0.33 1272 |   -1.70 1661 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Ritorya Tamilo            =  +0.79      316  |   -0.13 1682 |   +0.92  770 |   -4.22 1881 |  Hawaii
1172  Deborah Davenport         =  +0.79      152  |   -1.01 2450 |   +1.80  307 |  +18.38  402 |  Arizona St.
1173  Gabbie Grooms             =  +0.79      303  |   +0.03 1533 |   +0.75  925 |   +8.62  803 |  Chattanooga
1174  Angelina Nice             =  +0.78      334  |   -1.22 2606 |   +2.00  246 |   -6.26 2058 |  Radford
1175  Macey Fegan               =  +0.78      333  |   +1.10  740 |   -0.32 1937 |   -6.14 2052 |  Akron
1176  Amanda Muse               =  +0.78      119  |   +0.54 1126 |   +0.25 1359 |  +17.24  440 |  UCLA
1177  Stella Sakalas            =  +0.78      116  |   +0.99  800 |   -0.21 1848 |  +18.88  380 |  BYU
1178  Crislyn Rose              =  +0.78      458  |   +1.67  464 |   -0.89 2485 |   +0.32 1476 |  Arkansas St.
1179  Yahmani McKayle           =  +0.78      410  |   +0.12 1443 |   +0.65 1002 |   +2.14 1309 |  Massachusetts
1180  Anna Foley                =  +0.78      244  |   +0.83  913 |   -0.06 1689 |   -0.16 1516 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Sharnecce Currie-Jelks    =  +0.77      390  |   +1.59  499 |   -0.82 2409 |  +10.16  710 |  Murray St.
1182  Juliana Rodger            =  +0.77      199  |   +1.41  593 |   -0.63 2235 |   -2.81 1755 |  Morehead St.
1183  Reagan Jackson            =  +0.77      237  |   -0.13 1681 |   +0.90  799 |   +5.15 1066 |  Cincinnati
1184  Brilee Price              =  +0.77      198  |   -0.45 1993 |   +1.22  567 |   +4.99 1084 |  Austin Peay
1185  Angela Williams           =  +0.77      281  |   +0.30 1304 |   +0.47 1147 |   +5.35 1050 |  UMBC
1186  Seleh Harmon              =  +0.77      307  |   +1.17  709 |   -0.41 2025 |   +4.98 1086 |  Pepperdine
1187  Kyra Anderson             =  +0.77      300  |   +0.75  969 |   +0.02 1601 |  +16.78  453 |  Texas St.
1188  Cori Allen                =  +0.77      260  |   +0.84  906 |   -0.08 1708 |   +7.02  910 |  Dayton
1189  Emerie Bohanon            =  +0.76      138  |   +0.82  922 |   -0.06 1685 |   +4.54 1115 |  Central Ark.
1190  Samara Morrow             =  +0.76      175  |   +1.38  608 |   -0.61 2216 |  +13.48  569 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Rylie Hite                =  +0.76      234  |   +0.84  907 |   -0.08 1721 |   -0.11 1512 |  East Carolina
1192  Brianna Mead              =  +0.75      277  |   +1.09  742 |   -0.34 1949 |   -3.29 1797 |  North Florida
1193  Alli Robertson            =  +0.75      113  |   +0.97  806 |   -0.22 1858 |   -0.72 1573 |  Southern Ind.
1194  Aili Tanke                =  +0.75      383  |   +0.40 1225 |   +0.35 1256 |   -5.88 2031 |  Nevada
1195  Sophia Loden              =  +0.75      297  |   +1.12  732 |   -0.37 1981 |   -4.96 1954 |  Southern Ind.
1196  Trinity Rowe              =  +0.74      331  |   +1.43  580 |   -0.68 2276 |   -0.37 1537 |  Western Ky.
1197  Kearra Jones              =  +0.74      248  |   -0.39 1944 |   +1.13  631 |   -0.44 1547 |  Howard
1198  Reese Zemitis             =  +0.74      351  |   +1.17  713 |   -0.43 2048 |   -1.12 1609 |  Bucknell
1199  Princess Moody            =  +0.74      417  |   -1.59 2798 |   +2.32  150 |   -4.70 1937 |  Providence
1200  Layla Hays                =  +0.73      107  |   -0.40 1945 |   +1.13  632 |  +22.46  277 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Maddy Potts               =  +0.73      215  |   -0.11 1661 |   +0.84  847 |   -2.41 1716 |  Saint Joseph's
1202  Jordyn DeVaughn           =  +0.72      302  |   +0.63 1059 |   +0.10 1527 |   +2.80 1258 |  Air Force
1203  Amya Moody                =  +0.72      117  |   +0.59 1089 |   +0.13 1482 |   -0.39 1542 |  CSUN
1204  Tristan Rickenbacker      =  +0.72      170  |   +0.51 1145 |   +0.21 1403 |   +0.34 1472 |  East Carolina
1205  Olivia Fleming            =  +0.72      301  |   -0.05 1605 |   +0.77  916 |   -1.08 1605 |  Lehigh
1206  Zachara Perkins           =  +0.72      429  |   +0.93  832 |   -0.22 1859 |  +16.67  456 |  Rutgers
1207  Jaelynn Scott             =  +0.71      104  |   -0.03 1589 |   +0.74  936 |  +20.37  334 |  Tulsa
1208  Aolani Woldai             =  +0.71      267  |   -0.81 2301 |   +1.53  404 |   +3.56 1198 |  UTEP
1209  Julia Karpell             =  +0.71      202  |   +0.52 1144 |   +0.20 1412 |   +5.80 1010 |  Rider
1210  Kaylee Yarbrough          =  +0.71      294  |   +0.48 1170 |   +0.23 1373 |   -5.21 1975 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Maren Westin              =  +0.70      126  |   +0.21 1375 |   +0.50 1117 |   +7.76  861 |  Green Bay
1212  Believe Tshibangu         =  +0.70      207  |   +0.25 1342 |   +0.45 1162 |   -6.15 2053 |  Eastern Mich.
1213  Angela Carroll            =  +0.69      261  |   +0.89  864 |   -0.20 1834 |   +1.71 1347 |  Arkansas St.
1214  Lia Anderson              =  +0.69      147  |   +0.12 1445 |   +0.57 1074 |   +5.13 1067 |  Ga. Southern
1215  Sofia Alonso              =  +0.69      383  |   +2.49  234 |   -1.80 2962 |   +5.94 1002 |  California Baptist
1216  Vanessa Harris            =  +0.69      403  |   +0.68 1022 |   +0.01 1607 |  +11.47  648 |  Florida
1217  Angelina Hodgens          =  +0.68      112  |   -0.42 1968 |   +1.10  654 |   -6.65 2084 |  Sacred Heart
1218  Sumayah Sugapong          =  +0.67      375  |   +0.78  946 |   -0.11 1741 |   +6.24  978 |  Arizona
1219  Felicia Jacobs            =  +0.67      208  |   -1.16 2563 |   +1.83  297 |   +3.89 1165 |  Hofstra
1220  Jaeda Murphy              =  +0.67      319  |   -0.02 1579 |   +0.69  972 |   -3.42 1811 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Eva Levingston            =  +0.67      220  |   +0.85  900 |   -0.17 1810 |   -1.66 1654 |  Robert Morris
1222  Samantha Serrano          =  +0.67      214  |   -0.25 1796 |   +0.92  768 |   -0.80 1581 |  East Texas A&M
1223  Carmen Morales Romero     =  +0.67      243  |   +1.15  720 |   -0.48 2106 |   +8.12  831 |  Southern Ill.
1224  Jocelyn Schiller          =  +0.67      323  |   +0.76  957 |   -0.09 1729 |   -0.35 1534 |  North Dakota St.
1225  Jayla McClinton           =  +0.67      225  |   +1.39  600 |   -0.72 2304 |   -1.24 1618 |  SIUE
1226  Emma Zuccon               =  +0.66      220  |   +0.71  998 |   -0.05 1677 |   -4.48 1913 |  UAlbany
1227  Soma Okolo                =  +0.66      125  |   +0.85  898 |   -0.20 1830 |  +21.42  301 |  Miami (FL)
1228  Kennedy Umeh              =  +0.66      144  |   -0.17 1733 |   +0.83  854 |   -5.62 2010 |  Stanford
1229  Sammie Wagner             =  +0.65      293  |   +1.49  544 |   -0.83 2428 |   +2.74 1261 |  San Diego
1230  Olivia Moore              =  +0.65      231  |   +0.94  823 |   -0.29 1918 |  -10.90 2374 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Francesca Baldassarre     =  +0.65      128  |   +0.23 1360 |   +0.42 1185 |  +23.77  245 |  Virginia Tech
1232  Amourie Porter            =  +0.65      328  |   +0.64 1056 |   +0.01 1605 |   +8.81  796 |  South Fla.
1233  Jania Akins               =  +0.65      138  |   -0.08 1626 |   +0.72  951 |   -2.26 1706 |  Canisius
1234  Daisia Mitchell           =  +0.64      268  |   -1.39 2704 |   +2.03  237 |   -2.22 1700 |  App State
1235  PATIENCE JOHN             =  +0.63      123  |   +0.21 1377 |   +0.43 1180 |  -12.07 2460 |  UMES
1236  Luna Ueda                 =  +0.63      398  |   -0.12 1679 |   +0.75  926 |   +3.98 1156 |  Eastern Ky.
1237  Samira Khalil             =  +0.63      122  |   +1.90  391 |   -1.27 2750 |   +3.28 1219 |  Elon
1238  Larissa Hubbard           =  +0.62      143  |   -1.37 2692 |   +1.99  250 |   +5.07 1076 |  Lamar University
1239  Tina Njike                =  +0.62      320  |   -0.02 1578 |   +0.64 1011 |   +5.22 1059 |  Penn
1240  Mahliya Wilson            =  +0.62      106  |   +0.21 1372 |   +0.41 1198 |   +1.08 1405 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jasmine Timmerson         =  +0.62      190  |   -0.30 1859 |   +0.92  780 |   +3.96 1158 |  Davidson
1242  Madisyn Jordan            =  +0.62      183  |   -0.49 2028 |   +1.11  649 |   +6.67  939 |  Wake Forest
1243  Kimmie Hicks              =  +0.61      162  |   +0.54 1125 |   +0.08 1547 |  +10.45  698 |  UNCW
1244  Avory DeCoite             =  +0.61      122  |   +0.14 1423 |   +0.47 1150 |   -0.83 1585 |  Montana
1245  Ilse de Vries             =  +0.61      178  |   +0.37 1255 |   +0.24 1365 |   -3.33 1802 |  Stanford
1246  Elizabeth Gentry          =  +0.61      285  |   -1.31 2662 |   +1.92  272 |   +1.43 1374 |  Utah Valley
1247  Morgan Hawkins            =  +0.61      222  |   +0.39 1233 |   +0.21 1391 |  -12.55 2484 |  Northern Ariz.
1248  Charlotte Tuhy            =  +0.61      134  |   +0.47 1171 |   +0.13 1486 |   -3.12 1782 |  Stanford
1249  Sarah Miller              =  +0.60      210  |   -0.47 2008 |   +1.07  665 |   +3.74 1178 |  UC Irvine
1250  Zuri Ransom               =  +0.60      272  |   -0.17 1731 |   +0.78  901 |   +0.28 1480 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Lauren Bailey             =  +0.60      166  |   -0.87 2343 |   +1.47  435 |  +11.97  627 |  Furman
1252  Zoe Stewart               =  +0.60      474  |   +0.86  890 |   -0.26 1889 |   -2.00 1684 |  Howard
1253  Whitney Hart              =  +0.60      260  |   +0.47 1173 |   +0.13 1481 |   +5.68 1017 |  Southern Miss.
1254  Kylie Ray                 =  +0.59      467  |   +0.92  841 |   -0.33 1944 |   +2.43 1291 |  San Diego
1255  Madison Howard            =  +0.59      210  |   +1.40  596 |   -0.81 2400 |   +8.41  813 |  Syracuse
1256  Belle Ratliff             =  +0.59      228  |   +0.10 1466 |   +0.50 1121 |   -4.37 1899 |  North Florida
1257  Emilie Bessell            =  +0.59      320  |   +0.50 1153 |   +0.09 1537 |   +3.48 1204 |  Davidson
1258  Karolina Padilla          =  +0.59      227  |   -0.62 2143 |   +1.21  577 |   -5.41 1999 |  Denver
1259  Shy Hawkins               =  +0.58      112  |   -0.77 2271 |   +1.36  488 |  +17.13  445 |  Syracuse
1260  Marta Forsline            =  +0.58      334  |   +0.45 1191 |   +0.14 1475 |   -1.15 1612 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Kaitlin Cassidy           =  +0.58      191  |   +0.31 1300 |   +0.27 1333 |   -2.30 1709 |  SIUE
1262  Reagan Wilson             =  +0.58      185  |   +0.79  941 |   -0.22 1857 |   +3.64 1189 |  Toledo
1263  Kylee Hunt                =  +0.57      355  |   -0.60 2126 |   +1.17  599 |   -6.65 2083 |  ULM
1264  Makayla Jackson           =  +0.57      420  |   -0.49 2027 |   +1.06  669 |   -3.37 1806 |  Detroit Mercy
1265  Mary-Kate Tshibuabua      =  +0.57      294  |   +1.09  743 |   -0.52 2132 |   +6.00  997 |  George Mason
1266  Isaline Alexander         =  +0.57      142  |   +0.58 1095 |   -0.01 1633 |  +23.37  255 |  Michigan St.
1267  Mallory Miller            =  +0.57      150  |   +0.74  971 |   -0.17 1811 |  +19.96  344 |  Florida
1268  Bailey Barnhard           =  +0.57      370  |   +0.38 1242 |   +0.19 1422 |   +3.74 1179 |  San Diego St.
1269  Claudia Acin              =  +0.57      164  |   +2.03  352 |   -1.47 2843 |   -3.16 1787 |  Liberty
1270  Chauncey Andersen         =  +0.57      196  |   -0.34 1901 |   +0.91  783 |   +7.48  871 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Cambree Blackham          =  +0.56      325  |   -0.56 2090 |   +1.12  640 |   -0.15 1514 |  Utah Valley
1272  Olivia Kulyk              =  +0.56      239  |   -0.41 1960 |   +0.97  742 |   +4.91 1090 |  Fordham
1273  Emma Lizotte              =  +0.56      124  |   -0.25 1794 |   +0.81  875 |   +0.56 1454 |  Holy Cross
1274  Teagan Erickson           =  +0.56      141  |   +0.32 1288 |   +0.24 1368 |   +0.28 1479 |  Montana St.
1275  Akeelah Lafleur           =  +0.55      125  |   -0.21 1763 |   +0.77  920 |   +3.38 1207 |  Towson
1276  Naomy Zonzon-Huyghe       =  +0.55      192  |   -1.06 2487 |   +1.61  378 |   +5.17 1064 |  UC Santa Barbara
1277  Gabby Reynolds            =  +0.55      362  |   +1.12  731 |   -0.57 2184 |   +3.88 1167 |  George Washington
1278  Hanna Medina Kajevic      =  +0.55      201  |   -1.82 2929 |   +2.37  140 |   +3.37 1208 |  Cleveland St.
1279  Isabella Wesley           =  +0.54      294  |   +0.38 1246 |   +0.17 1446 |   +0.03 1504 |  Brown
1280  Ayala Oren                =  +0.54      435  |   +0.17 1400 |   +0.37 1236 |   +4.80 1099 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jacklynn Hosier           =  +0.54      327  |   +1.26  664 |   -0.72 2310 |   +2.69 1266 |  Vermont
1282  Francesca Schiro          =  +0.53      363  |   +0.48 1165 |   +0.05 1576 |   +0.20 1490 |  Siena
1283  Olivia O'Meally           =  +0.53      123  |   -0.69 2201 |   +1.22  563 |   +6.49  956 |  NJIT
1284  Jordan Barnes             =  +0.53      111  |   +0.56 1116 |   -0.02 1648 |   +4.38 1127 |  Rider
1285  Carrington Jones          =  +0.53      320  |   +0.75  970 |   -0.21 1853 |  -14.24 2565 |  Southeast Mo. St.
1286  Milana Nenadic            =  +0.53      108  |   +1.05  763 |   -0.52 2133 |   +0.72 1438 |  Seattle U
1287  Addisen Mastriano         =  +0.53      107  |   +0.15 1420 |   +0.38 1225 |   -5.51 2003 |  Detroit Mercy
1288  Danika Galea              =  +0.53      106  |   +0.08 1482 |   +0.45 1164 |   -3.15 1785 |  Utah St.
1289  Eleecia Carter            =  +0.52      291  |   +1.05  764 |   -0.53 2142 |   +5.09 1073 |  UAB
1290  Alli Zajac                =  +0.52      186  |   +1.56  510 |   -1.04 2608 |   -7.08 2112 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Terrayah McCoy            =  +0.52      250  |   +1.23  682 |   -0.71 2292 |   -3.81 1839 |  East Texas A&M
1292  Natalie Ramsey            =  +0.52      124  |   +0.09 1472 |   +0.42 1186 |   +5.88 1005 |  South Dakota
1293  Indiah Hutchinson         =  +0.52      107  |   +0.53 1133 |   -0.01 1632 |   -0.71 1570 |  Howard
1294  Ari Woodard               =  +0.52      311  |   +0.72  988 |   -0.20 1839 |   +1.61 1356 |  Seton Hall
1295  Luisa Vydrova             =  +0.52      300  |   -0.37 1925 |   +0.89  809 |   +4.60 1110 |  Yale
1296  Grace Booth               =  +0.52      318  |   +1.05  766 |   -0.53 2146 |   +2.95 1239 |  USC Upstate
1297  Brittany Harshaw          =  +0.52      386  |   +0.98  803 |   -0.47 2088 |   +7.68  865 |  Kansas
1298  Janae Kent                =  +0.51      313  |   +0.60 1079 |   -0.08 1723 |   +5.06 1078 |  Texas A&M
1299  Miyah Verse               =  +0.51      372  |   +0.24 1349 |   +0.27 1328 |   +7.09  897 |  Texas A&M
1300  Alden Yergey              =  +0.50      192  |   +0.79  940 |   -0.29 1919 |   +7.97  846 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Eve Alexander             =  +0.50      181  |   -0.30 1863 |   +0.81  874 |   -0.89 1591 |  FGCU
1302  Erin Rodgers              =  +0.50      265  |   +0.76  953 |   -0.26 1895 |   +0.63 1450 |  Fla. Atlantic
1303  Nia Scott                 =  +0.50      339  |   -0.27 1822 |   +0.77  910 |   +6.94  922 |  Bryant
1304  Grace Hintz               =  +0.50      258  |   +1.35  615 |   -0.86 2454 |   +0.17 1493 |  Weber St.
1305  Lev Feiman                =  +0.50      259  |   -0.18 1738 |   +0.68  982 |   +3.59 1195 |  UC San Diego
1306  Mikayla Werner            =  +0.49      312  |   -1.01 2445 |   +1.50  420 |   -0.87 1588 |  St. Thomas (MN)
1307  Journee Harris            =  +0.49      102  |   +0.15 1418 |   +0.34 1258 |   -5.22 1978 |  Southeast Mo. St.
1308  Carmen Richardson         =  +0.49      290  |   -1.17 2569 |   +1.66  366 |   +4.55 1113 |  ETSU
1309  Aicha Bah                 =  +0.49      290  |   +0.37 1259 |   +0.12 1491 |   -3.09 1776 |  Washington St.
1310  Grace Mbugua              =  +0.49      143  |   +0.22 1364 |   +0.27 1335 |  +23.56  249 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  KK Brodie                 =  +0.49      269  |   -0.23 1779 |   +0.72  954 |   -7.60 2155 |  Belmont
1312  Caroline Mullins          =  +0.49      307  |   +0.96  810 |   -0.48 2098 |   -2.48 1725 |  Coastal Carolina
1313  Jada Gay                  =  +0.49      237  |   -0.24 1787 |   +0.73  947 |   +7.17  890 |  Southern Miss.
1314  Breauna Ware              =  +0.49      387  |   +0.34 1272 |   +0.15 1466 |   +4.18 1140 |  Wake Forest
1315  Marta Guilera             =  +0.49      246  |   -0.39 1941 |   +0.88  822 |   -2.82 1756 |  Winthrop
1316  Maja Uranker              =  +0.48      112  |   +0.42 1207 |   +0.06 1561 |  +22.29  279 |  Miami (FL)
1317  Gabriela Escorial Ferrero =  +0.48      186  |   +0.45 1189 |   +0.03 1591 |   +2.53 1283 |  Seattle U
1318  Janessa Kelley            =  +0.48      178  |   -0.14 1701 |   +0.62 1033 |  -14.04 2555 |  Alabama A&M
1319  Gabby Wilke               =  +0.48      236  |   -0.34 1895 |   +0.82  867 |   -4.35 1894 |  Loyola Chicago
1320  Francie Morris            =  +0.47      279  |   +0.34 1273 |   +0.13 1480 |   -5.04 1960 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Anjanae Richardson        =  +0.47      316  |   +0.93  833 |   -0.46 2085 |   +2.92 1242 |  Memphis
1322  Jordan Ode                =  +0.47      385  |   +1.17  710 |   -0.70 2291 |   +0.83 1426 |  Georgia Tech
1323  Tahira Muhammad           =  +0.47      183  |   +0.54 1127 |   -0.07 1704 |   +0.79 1430 |  Dartmouth
1324  Ofir Parpara              =  +0.46      121  |   +0.22 1368 |   +0.25 1356 |   -2.25 1704 |  Akron
1325  Dominique Nesland         =  +0.46      257  |   +1.66  470 |   -1.20 2705 |   -5.14 1968 |  Montana
1326  E'Zaria Adams             =  +0.46      235  |   +1.93  384 |   -1.46 2840 |   -3.94 1853 |  IU Indy
1327  Channah Gannon            =  +0.46      185  |   -0.54 2073 |   +1.00  717 |   -6.26 2059 |  Southern Ind.
1328  Jayci Rath                =  +0.46      215  |   -0.26 1802 |   +0.72  956 |   +0.77 1432 |  St. Thomas (MN)
1329  Cora Horvath              =  +0.46      297  |   +0.41 1215 |   +0.04 1582 |   -1.68 1657 |  East Texas A&M
1330  Mauriana Hashemian-Orr    =  +0.46      107  |   -0.34 1896 |   +0.79  888 |   +8.81  795 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Brooklyn Hall             =  +0.45      297  |   +0.52 1140 |   -0.07 1699 |   +3.76 1177 |  Marquette
1332  Alyvia McCorkle           =  +0.45      300  |   +0.72  989 |   -0.27 1900 |   +4.54 1114 |  Houston
1333  Diann Jackson             =  +0.45      198  |   +0.57 1104 |   -0.12 1761 |   -5.69 2015 |  Buffalo
1334  Sophia Mindermann         =  +0.45      319  |   +0.51 1147 |   -0.06 1694 |   -1.95 1678 |  Pacific
1335  Kamryn Doty               =  +0.45      311  |   -0.35 1906 |   +0.80  882 |   +2.67 1269 |  Elon
1336  Alisha Murray             =  +0.44      206  |   -0.85 2333 |   +1.29  527 |  -13.81 2545 |  Alabama A&M
1337  Destiny Whitaker          =  +0.44      125  |   +0.60 1072 |   -0.16 1797 |   +1.91 1323 |  UIW
1338  Jayla Hearp               =  +0.44      307  |   +0.61 1068 |   -0.17 1806 |   +0.68 1443 |  East Carolina
1339  Gabby Mundy               =  +0.44      180  |   +0.48 1169 |   -0.04 1663 |   -0.67 1568 |  Wofford
1340  N'na Konate               =  +0.44      171  |   +0.16 1408 |   +0.28 1320 |   +5.76 1013 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Aubrey Hishaw             =  +0.44      218  |   -0.78 2273 |   +1.21  572 |   -7.06 2109 |  Oral Roberts
1342  Savannah Scott            =  +0.44      141  |   +0.57 1107 |   -0.13 1766 |   +6.76  931 |  Auburn
1343  Emmie Streams-Stevens     =  +0.44      258  |   +0.84  904 |   -0.41 2030 |   -8.67 2228 |  Maine
1344  Jacei Denley              =  +0.44      320  |   -0.35 1902 |   +0.78  895 |   -1.03 1602 |  Lamar University
1345  Nila Giraud               =  +0.44      145  |   +0.32 1293 |   +0.12 1499 |   +5.50 1037 |  Siena
1346  Ashley Chea               =  +0.43      383  |   +1.72  445 |   -1.28 2755 |   +4.50 1119 |  Princeton
1347  Tannika Leger-Walker      =  +0.43      112  |   +0.12 1452 |   +0.32 1288 |  -11.15 2402 |  Omaha
1348  Olivia Rodrigues          =  +0.43      294  |   +0.16 1407 |   +0.27 1330 |   -4.73 1940 |  Providence
1349  Caroline Dotsey           =  +0.43      311  |   +0.02 1544 |   +0.41 1197 |   +1.73 1344 |  Massachusetts
1350  Chloe Emanga              =  +0.43      106  |   -1.05 2484 |   +1.48  432 |  +10.78  680 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Hailee Swain              =  +0.42      396  |   +0.21 1370 |   +0.21 1393 |   -3.60 1824 |  Stanford
1352  Molly Ladwig              =  +0.42      229  |   -0.57 2103 |   +1.00  720 |   +9.42  757 |  Arizona
1353  Keiara Gregory            =  +0.42      112  |   -0.71 2222 |   +1.14  625 |   +3.78 1176 |  Bethune-Cookman
1354  Damara Allen              =  +0.42      246  |   -0.36 1917 |   +0.78  898 |   -2.58 1732 |  UTSA
1355  Ines Zounia               =  +0.42      123  |   +0.70 1002 |   -0.28 1913 |   +3.24 1225 |  Grand Canyon
1356  Khloe Ford                =  +0.41      343  |   +1.42  583 |   -1.01 2579 |   +6.97  919 |  Missouri
1357  Tatum Woodson             =  +0.41      261  |   -0.57 2102 |   +0.98  729 |   -8.03 2189 |  Belmont
1358  Maayan Cohen              =  +0.41      285  |   +0.82  925 |   -0.40 2023 |   +3.36 1209 |  Middle Tenn.
1359  Alexica Murphy            =  +0.41      265  |   +1.05  767 |   -0.64 2240 |   -3.53 1821 |  South Carolina St.
1360  Bella Hasan               =  +0.41      208  |   +0.49 1159 |   -0.08 1722 |   -1.23 1617 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Mikayla Johnson           =  +0.41      168  |   +0.61 1071 |   -0.20 1836 |  +10.46  697 |  UCF
1362  Addy Horsley              =  +0.41      199  |   +0.57 1108 |   -0.16 1788 |   -4.26 1883 |  Utah St.
1363  Melicia Nelson            =  +0.41      206  |   -0.17 1730 |   +0.58 1058 |   -1.83 1672 |  Southern Utah
1364  Madison Roman             =  +0.41      387  |   +0.23 1357 |   +0.18 1436 |   +0.07 1500 |  UAlbany
1365  Claire Fraser             =  +0.41      337  |   +1.14  725 |   -0.73 2319 |   +1.44 1373 |  Seattle U
1366  Mikaia Litza              =  +0.40      547  |   +1.66  473 |   -1.26 2747 |   +3.13 1230 |  DePaul
1367  Mary Amoateng             =  +0.40      472  |   +0.23 1363 |   +0.18 1433 |   +5.37 1048 |  George Mason
1368  Zy Thompson               =  +0.40      191  |   +0.12 1451 |   +0.28 1314 |   +1.22 1391 |  McNeese
1369  Shorna Preston            =  +0.40      115  |   -1.21 2595 |   +1.60  379 |   +5.98  999 |  FIU
1370  Wilma Tuomi               =  +0.39      324  |   -0.37 1927 |   +0.77  917 |   +2.98 1238 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Viki Matulevicius         =  +0.39      152  |   +0.29 1311 |   +0.10 1514 |   +0.21 1487 |  Towson
1372  Alexandra Eschmeyer       =  +0.39      381  |   +0.06 1492 |   +0.33 1273 |   -6.11 2050 |  Stanford
1373  Maria Burliga             =  +0.39      318  |   -0.06 1616 |   +0.46 1158 |   +6.49  955 |  San Francisco
1374  Amit Arieli               =  +0.39      201  |   +0.82  920 |   -0.43 2053 |   -7.97 2183 |  Campbell
1375  Marisa Chapman            =  +0.39      292  |   -1.01 2449 |   +1.40  463 |   +4.17 1142 |  Yale
1376  Anaiah Jenkins            =  +0.39      159  |   +0.19 1382 |   +0.20 1408 |   -6.02 2039 |  Radford
1377  Blayke Brackens           =  +0.39      180  |   -0.83 2319 |   +1.22  569 |   -1.22 1616 |  East Texas A&M
1378  Anna Kunzwiler            =  +0.39      226  |   -0.10 1654 |   +0.49 1128 |   -1.56 1643 |  Bucknell
1379  Cate MacDonald            =  +0.39      334  |   +0.75  961 |   -0.37 1977 |   -1.78 1669 |  Dartmouth
1380  Ava Raymond               =  +0.39      253  |   +0.38 1250 |   +0.01 1606 |   +0.94 1415 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Mary Carden               =  +0.38      112  |   -0.10 1651 |   +0.49 1132 |   +1.35 1378 |  Cincinnati
1382  Mia Moore                 =  +0.38      260  |   -0.96 2412 |   +1.34  493 |   -3.19 1791 |  Queens (NC)
1383  Ava Miles                 =  +0.38      143  |   +0.73  980 |   -0.35 1961 |  +24.94  213 |  Nebraska
1384  Abbie Boutilier           =  +0.38      264  |   -1.77 2901 |   +2.15  203 |  -12.89 2505 |  Eastern Ill.
1385  Dakota Nap                =  +0.38      209  |   -0.40 1947 |   +0.78  902 |   +0.97 1412 |  Weber St.
1386  Ni'Kiah Chesterfield      =  +0.38      255  |   +1.02  779 |   -0.65 2246 |   +6.11  991 |  Marshall
1387  Peyton White              =  +0.38      127  |   -0.30 1856 |   +0.67  989 |   +0.77 1433 |  Towson
1388  Kayla Greyvensteyn        =  +0.37      102  |   +1.04  772 |   -0.67 2263 |   -4.69 1934 |  American
1389  Deja Evans                =  +0.37      294  |   +0.28 1321 |   +0.10 1524 |   -2.09 1691 |  Saint Joseph's
1390  Aubrie Kierscht           =  +0.37      216  |   -0.46 2004 |   +0.84  849 |   +5.00 1083 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Avery Waddington          =  +0.37      282  |   +0.79  939 |   -0.42 2042 |   -6.53 2077 |  Montana
1392  Lizzie Holder             =  +0.37      234  |   +0.18 1390 |   +0.19 1421 |   -8.61 2225 |  Navy
1393  Jaidyn Gunter             =  +0.36      145  |   -0.60 2130 |   +0.96  745 |   +6.18  984 |  Cincinnati
1394  Jailynn Brill             =  +0.36      279  |   -0.15 1706 |   +0.51 1113 |   -2.04 1689 |  East Texas A&M
1395  Kate Wernli               =  +0.36      231  |   +0.40 1230 |   -0.04 1666 |   -3.21 1793 |  New Mexico
1396  Maeva GAUFFRENET          =  +0.36      203  |   +0.41 1218 |   -0.06 1688 |   +1.11 1403 |  Idaho St.
1397  Emmy Stout                =  +0.35      283  |   -0.34 1899 |   +0.70  971 |   -4.66 1931 |  Liberty
1398  Ava Sawi                  =  +0.35      199  |   -0.46 2000 |   +0.80  878 |   +8.60  805 |  Furman
1399  Kaylah Thornton           =  +0.35      205  |   -0.27 1829 |   +0.62 1031 |   -9.66 2284 |  Akron
1400  Anna Gooden               =  +0.34      309  |   +0.96  815 |   -0.62 2220 |   +6.47  957 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Caitlin Frost             =  +0.34      252  |   +0.57 1109 |   -0.22 1861 |   +2.85 1251 |  Stony Brook
1402  Jorey Buwalda             =  +0.34      180  |   +0.52 1143 |   -0.17 1814 |   +3.79 1173 |  Green Bay
1403  Cortney Howell            =  +0.34      173  |   -0.10 1648 |   +0.44 1171 |   -3.37 1805 |  Manhattan
1404  Frances Ulysse            =  +0.34      252  |   +1.09  745 |   -0.75 2343 |   -0.61 1560 |  Delaware
1405  Meghan Gentile            =  +0.34      326  |   +0.70 1003 |   -0.36 1973 |   +0.80 1428 |  West Ga.
1406  Ella Ryan                 =  +0.33      144  |   -0.33 1891 |   +0.67  993 |  +18.51  399 |  Arizona St.
1407  Shelby Bowman             =  +0.33      212  |   +0.11 1455 |   +0.22 1385 |   -5.60 2009 |  Western Ill.
1408  Georgia Simonsen          =  +0.33      280  |   -0.84 2327 |   +1.17  601 |   -6.69 2086 |  Radford
1409  Ada Toribio               =  +0.33      419  |   +0.16 1410 |   +0.17 1441 |   +6.36  964 |  VCU
1410  Peris Smith               =  +0.33      182  |   -0.02 1573 |   +0.34 1262 |   -8.48 2216 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Caroline Lyles            =  +0.32      257  |   -0.45 1991 |   +0.77  909 |   -4.56 1919 |  Tarleton St.
1412  Madison Lepley            =  +0.32      149  |   -0.59 2114 |   +0.91  781 |   -1.49 1639 |  Purdue Fort Wayne
1413  Kenley McCarn             =  +0.32      400  |   +0.27 1324 |   +0.05 1577 |   -8.30 2206 |  Belmont
1414  Shay Shippen              =  +0.32      206  |   +0.73  978 |   -0.41 2033 |   -5.62 2011 |  Montana
1415  Kaitlyn Duhon             =  +0.32      289  |   +1.13  728 |   -0.81 2406 |   +3.72 1180 |  Auburn
1416  Tyonna Bailey             =  +0.32      465  |   +0.59 1085 |   -0.28 1908 |   +1.90 1327 |  Saint Louis
1417  Jahda Denis               =  +0.31      476  |   +1.64  477 |   -1.33 2777 |   +1.59 1359 |  Saint Louis
1418  Mia James                 =  +0.31      265  |   -0.01 1562 |   +0.32 1286 |   -4.43 1904 |  Col. of Charleston
1419  Josie Gilvin              =  +0.31      263  |   +0.10 1464 |   +0.21 1396 |   -1.58 1647 |  Western Ky.
1420  Ari Mercado               =  +0.31      135  |   -0.52 2057 |   +0.83  856 |   +3.11 1232 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Charish Thompson          =  +0.31      231  |   -0.86 2340 |   +1.17  603 |   +1.04 1407 |  Charlotte
1422  Jenna Villa               =  +0.31      373  |   +0.48 1168 |   -0.18 1817 |   +2.53 1282 |  Oregon St.
1423  Markayla Holland          =  +0.30      418  |   -0.33 1888 |   +0.63 1019 |   -0.29 1530 |  Ga. Southern
1424  Yanniah Boyd              =  +0.30      403  |   +0.83  914 |   -0.53 2144 |   -2.44 1719 |  Binghamton
1425  Zeryhia Aokuso            =  +0.30      255  |   +0.70 1006 |   -0.40 2017 |   +1.24 1388 |  Gonzaga
1426  Ariella Henigan           =  +0.30      386  |   -0.21 1761 |   +0.51 1112 |   -3.39 1808 |  Howard
1427  Myka Perry                =  +0.29      297  |   -0.24 1790 |   +0.54 1094 |   -3.86 1845 |  SFA
1428  Teagan Mallegni           =  +0.29      313  |   +0.26 1340 |   +0.04 1585 |  +15.15  499 |  Wisconsin
1429  Madison Eddings           =  +0.29      170  |   -0.27 1826 |   +0.57 1076 |  -10.41 2342 |  Jackson St.
1430  Vienna Murray             =  +0.29      111  |   +0.51 1151 |   -0.21 1851 |  +23.59  248 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Rezia Castillo            =  +0.29      316  |   -0.59 2118 |   +0.88  819 |   -2.66 1740 |  East Texas A&M
1432  Miriam Diala              =  +0.29      128  |   +1.11  735 |   -0.82 2411 |   +1.87 1330 |  Toledo
1433  Channing Williams         =  +0.28      229  |   -0.48 2017 |   +0.77  918 |  -18.13 2749 |  Delaware St.
1434  Elyse MacDonough          =  +0.28      322  |   -0.21 1764 |   +0.50 1119 |   +4.16 1146 |  St. Bonaventure
1435  Brooke Suttle             =  +0.28      368  |   +0.65 1046 |   -0.37 1980 |   +5.01 1082 |  Penn
1436  Julia Leach               =  +0.28      253  |   -1.11 2534 |   +1.39  470 |   +1.11 1404 |  Air Force
1437  NaTallia Urlacher         =  +0.28      251  |   -0.57 2104 |   +0.85  832 |   -9.41 2273 |  Saint Mary's (CA)
1438  Madison Huhn              =  +0.28      116  |   +0.65 1049 |   -0.37 1984 |  -12.60 2487 |  UTRGV
1439  JaKayla Thompson          =  +0.28      247  |   -1.62 2811 |   +1.90  282 |   -5.04 1961 |  Liberty
1440  Rayna Williams            =  +0.28      256  |   -1.47 2749 |   +1.75  328 |  -11.39 2416 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Alana Rouser              =  +0.27      175  |   +0.11 1456 |   +0.17 1445 |   +0.20 1488 |  Charlotte
1442  Mary Carter               =  +0.27      429  |   +0.81  926 |   -0.55 2159 |   +5.02 1081 |  Wake Forest
1443  Nuria Mucongo             =  +0.26      160  |   -0.71 2219 |   +0.97  737 |  -10.96 2383 |  ULM
1444  Kayla Jones               =  +0.26      340  |   +0.26 1337 |   +0.00 1618 |   +5.08 1075 |  LMU (CA)
1445  Jaidyn Harper             =  +0.26      132  |   -0.01 1564 |   +0.26 1340 |   +5.28 1056 |  ETSU
1446  Isabel Joao               =  +0.25      321  |   -0.93 2381 |   +1.18  594 |   +1.35 1379 |  UTEP
1447  Aniyah Ruddock            =  +0.25      286  |   +0.64 1054 |   -0.39 2005 |   +0.44 1465 |  Arkansas St.
1448  Amiya Moses               =  +0.25      229  |   -0.50 2033 |   +0.75  932 |   -4.19 1875 |  La Salle
1449  Anisa Akinola             =  +0.25      272  |   -1.76 2898 |   +2.00  245 |   -1.76 1667 |  Queens (NC)
1450  Jordyn Hollawell          =  +0.24      102  |   -0.57 2099 |   +0.81  872 |   -5.18 1972 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Shakara McCline           =  +0.24      257  |   -0.22 1767 |   +0.46 1153 |   +5.99  998 |  Southern Ill.
1452  Rebecca Osei-Owusu        =  +0.24      316  |   +0.27 1328 |   -0.03 1649 |   -7.13 2114 |  FDU
1453  Angel Jones               =  +0.24      313  |   -1.02 2459 |   +1.26  546 |   +1.62 1353 |  Hofstra
1454  Jada Hunter               =  +0.24      291  |   -1.08 2500 |   +1.31  511 |  +10.50  693 |  Fresno St.
1455  Jalayah Ingram            =  +0.24      192  |   +1.21  689 |   -0.97 2549 |   +9.62  744 |  Texas Tech
1456  Eva Wilkerson             =  +0.24      260  |   -0.56 2088 |   +0.79  889 |   -0.39 1541 |  Towson
1457  Caitie Gingras            =  +0.23      152  |   -0.16 1717 |   +0.40 1214 |   +4.73 1105 |  Eastern Wash.
1458  Kamille Brown             =  +0.23      269  |   +0.91  849 |   -0.68 2272 |   -1.64 1651 |  Western Ky.
1459  Sienna Wolfe              =  +0.23      179  |   +0.70  999 |   -0.47 2093 |   -5.15 1969 |  Wofford
1460  Isabella Casey            =  +0.23      233  |   +0.96  809 |   -0.74 2325 |   +0.70 1439 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Sydney Mobley             =  +0.22      196  |   -0.09 1639 |   +0.31 1292 |  +16.44  460 |  Ohio St.
1462  Holland Harris            =  +0.22      148  |   -0.52 2055 |   +0.74  937 |  +12.10  623 |  Clemson
1463  Alexis Leyva              =  +0.22      355  |   -1.04 2471 |   +1.25  550 |   -1.67 1656 |  Wichita St.
1464  Morgan Sieper             =  +0.22      320  |   +0.01 1548 |   +0.20 1404 |   -2.00 1682 |  Tennessee Tech
1465  Isabella Miljkovic        =  +0.21      114  |   +0.38 1251 |   -0.16 1793 |   +0.77 1434 |  Western Mich.
1466  Whitney Stafford          =  +0.21      342  |   +0.45 1184 |   -0.24 1873 |  -11.93 2452 |  Kent St.
1467  Timberlynn Yeast          =  +0.21      103  |   +0.66 1039 |   -0.45 2064 |   +2.31 1301 |  Robert Morris
1468  Simone Pelish             =  +0.21      267  |   +0.99  798 |   -0.78 2369 |   -0.60 1559 |  Villanova
1469  Chaney Spencer            =  +0.21      222  |   +0.02 1543 |   +0.19 1423 |  +10.84  675 |  Texas A&M
1470  Kassidy Thompson          =  +0.21      245  |   -0.57 2100 |   +0.77  904 |   +4.86 1095 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Olivia Brown              =  +0.20      312  |   +0.60 1083 |   -0.39 2012 |  -15.00 2611 |  Wright St.
1472  Ruke Ogbevire             =  +0.20      119  |   +0.27 1326 |   -0.07 1707 |   -1.49 1640 |  Sam Houston
1473  Mia Hammonds              =  +0.20      296  |   -0.93 2383 |   +1.13  633 |   -3.95 1855 |  UTSA
1474  Spela Brecelj             =  +0.20      310  |   +0.23 1355 |   -0.04 1658 |   +6.08  993 |  California Baptist
1475  Jahzara Green             =  +0.19       99  |   -0.83 2313 |   +1.02  701 |   -4.57 1923 |  Saint Joseph's
1476  Ramiah Augurson           =  +0.19      258  |   -1.25 2632 |   +1.44  446 |   +6.59  945 |  Southern Miss.
1477  Sania Richardson          =  +0.19      326  |   -0.38 1937 |   +0.57 1072 |   +4.84 1096 |  Auburn
1478  Julia Wilson              =  +0.19      120  |   +1.30  646 |   -1.12 2654 |   +4.34 1133 |  Gonzaga
1479  J'Adore Young             =  +0.18      404  |   +0.68 1021 |   -0.50 2113 |   -6.19 2055 |  Providence
1480  Brecken Snotherly         =  +0.18      453  |   +0.41 1216 |   -0.23 1867 |   +5.58 1028 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Morgan Maldonado          =  +0.18      321  |   +0.82  919 |   -0.64 2243 |   +5.12 1068 |  Boise St.
1482  Maggie Cavanaugh          =  +0.18      408  |   -0.51 2046 |   +0.69  976 |   +3.94 1160 |  New Hampshire
1483  Jada Kennedy              =  +0.18      167  |   +1.50  543 |   -1.32 2775 |   +7.15  894 |  Portland
1484  Aliyah Duval              =  +0.17      182  |   +0.08 1479 |   +0.09 1535 |  -10.62 2352 |  Oral Roberts
1485  Aleah Snead               =  +0.17      299  |   +0.15 1421 |   +0.03 1596 |   -1.92 1675 |  Saint Joseph's
1486  Joy Madison-Key           =  +0.17      294  |   -0.61 2138 |   +0.78  900 |  +11.45  650 |  Louisiana Tech
1487  Imani Daniel              =  +0.16      326  |   +0.23 1358 |   -0.07 1703 |   -1.88 1673 |  Louisiana
1488  Jorah Eppley              =  +0.16      325  |   +0.95  819 |   -0.78 2377 |  -12.16 2465 |  Stetson
1489  Elizabeth Archer          =  +0.16      186  |   +0.86  896 |   -0.69 2285 |   -7.39 2135 |  American
1490  Isla Juffermans           =  +0.16      257  |   -0.03 1585 |   +0.19 1426 |   -4.45 1908 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Taia McMechan             =  +0.16      216  |   +0.07 1491 |   +0.09 1528 |   -1.02 1600 |  Sacred Heart
1492  Mar'Cyah Willis           =  +0.16      136  |   +0.16 1404 |   -0.00 1623 |   -4.26 1884 |  Sam Houston
1493  Amaya Redd                =  +0.16      232  |   -0.97 2415 |   +1.13  634 |   +1.90 1326 |  Tennessee Tech
1494  Kameryn Dorsey            =  +0.16      259  |   -0.32 1882 |   +0.48 1136 |   -0.79 1579 |  Binghamton
1495  Rubi Gray                 =  +0.16      283  |   -0.98 2425 |   +1.14  620 |  +11.91  628 |  Fresno St.
1496  Torin Rogers              =  +0.15      299  |   -0.59 2115 |   +0.75  931 |   -5.18 1973 |  App State
1497  Mari Miller               =  +0.15      102  |   -0.40 1949 |   +0.55 1088 |   +4.98 1085 |  UAB
1498  Emma Zuniga               =  +0.15      278  |   +1.13  729 |   -0.98 2550 |  -14.41 2575 |  Portland St.
1499  Paula Tirado              =  +0.15      116  |   -0.33 1890 |   +0.48 1134 |   +6.30  968 |  San Francisco
1500  Aliyah Green              =  +0.15      156  |   -0.42 1974 |   +0.57 1071 |   -8.65 2227 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Chloe Oliver              =  +0.14      304  |   +1.53  524 |   -1.39 2805 |   -0.32 1533 |  Cleveland St.
1502  KLEIGHONNA.GRABLE         =  +0.14      131  |   -1.25 2631 |   +1.39  471 |   -7.00 2106 |  South Carolina St.
1503  Maria Messling            =  +0.14      214  |   +0.06 1507 |   +0.08 1543 |   -4.80 1944 |  Western Ill.
1504  Jayla Constant            =  +0.13      308  |   -0.02 1580 |   +0.16 1457 |   -3.41 1810 |  UNLV
1505  Ciniya Moore              =  +0.13      287  |   +0.96  811 |   -0.83 2427 |   +4.35 1131 |  Yale
1506  Amani Jenkins             =  +0.13      107  |   -0.53 2069 |   +0.66  997 |  +19.89  345 |  Virginia Tech
1507  Charia Smith              =  +0.13      420  |   +1.44  573 |   -1.31 2771 |   -1.04 1603 |  Bradley
1508  Aliya McIver              =  +0.13      324  |   -0.45 1995 |   +0.58 1063 |   +1.56 1362 |  Rider
1509  Aroa Mangas               =  +0.12      124  |   -0.36 1916 |   +0.49 1133 |   -9.28 2263 |  South Alabama
1510  Mackenzie Wright-Rawls    =  +0.12      258  |   -0.76 2255 |   +0.88  818 |   +5.21 1060 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Kimora Jenkins            =  +0.12      105  |   +0.17 1392 |   -0.05 1679 |   -2.91 1766 |  Mercer
1512  Cherie Spencer            =  +0.12      302  |   -0.40 1951 |   +0.52 1103 |   +2.26 1304 |  North Texas
1513  Kennedy Langham           =  +0.12      229  |   -1.13 2553 |   +1.25  552 |   -0.81 1583 |  Southern Miss.
1514  Kyndal Graham             =  +0.12      211  |   -0.15 1709 |   +0.27 1331 |   +2.18 1306 |  North Texas
1515  Oralye Kiefer             =  +0.12      292  |   -0.22 1769 |   +0.34 1260 |   -3.16 1786 |  Sacred Heart
1516  Aspen Caldwell            =  +0.12      381  |   -0.16 1721 |   +0.28 1318 |   +0.14 1496 |  Idaho St.
1517  Ada Anamekwe              =  +0.12      233  |   -0.68 2194 |   +0.80  883 |   +0.54 1456 |  Mercer
1518  Bailey Timmons            =  +0.11      278  |   -0.37 1929 |   +0.49 1131 |   -1.93 1676 |  Louisiana
1519  Hannah Robbins            =  +0.11      264  |   -0.08 1630 |   +0.19 1417 |   -0.52 1552 |  Weber St.
1520  Ema Rychtecka             =  +0.11      203  |   +0.86  889 |   -0.75 2337 |   -1.59 1649 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Lexi Sepulveda            =  +0.11      251  |   +0.64 1053 |   -0.53 2140 |   -5.27 1982 |  Southern Ind.
1522  Mya Nicholson             =  +0.11      251  |   -0.73 2234 |   +0.84  845 |   -8.36 2212 |  UNI
1523  Ally Timm                 =  +0.11      455  |   +0.70 1001 |   -0.60 2200 |   +3.25 1222 |  DePaul
1524  Aniyah Riddell            =  +0.10      134  |   +0.51 1146 |   -0.41 2028 |   +8.07  838 |  Idaho
1525  Kya Smith                 =  +0.10      297  |   -0.18 1736 |   +0.28 1319 |   +1.64 1351 |  Army West Point
1526  My'Asia Young             =  +0.10      226  |   -0.10 1656 |   +0.20 1406 |   +6.65  942 |  Western Caro.
1527  Jayden McBride            =  +0.10      201  |   +0.58 1096 |   -0.48 2100 |   -3.94 1854 |  App State
1528  Vera Söderblom            =  +0.10      209  |   -0.14 1697 |   +0.24 1370 |   +1.62 1355 |  USC Upstate
1529  Kate Holmquist            =  +0.10      125  |   -0.76 2257 |   +0.86  829 |   -5.29 1984 |  Montana
1530  Elli Porter               =  +0.09      104  |   -0.15 1707 |   +0.24 1361 |   -7.50 2142 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Olivia Downs              =  +0.09      281  |   -0.20 1755 |   +0.30 1303 |   +3.19 1227 |  South Dakota
1532  Tayla Barros              =  +0.09      213  |   -0.94 2393 |   +1.03  690 |   -6.40 2067 |  Troy
1533  Nohealani Stores          =  +0.09      117  |   -0.87 2342 |   +0.96  748 |   +5.43 1043 |  UC Irvine
1534  Faith McCallop            =  +0.09      186  |   +0.06 1500 |   +0.03 1592 |   -2.15 1698 |  Central Ark.
1535  Jaety Mandaquit           =  +0.09      153  |   -0.21 1762 |   +0.30 1300 |   +3.69 1184 |  Sacramento St.
1536  Khloe Miller              =  +0.09      195  |   -0.23 1783 |   +0.32 1284 |   -1.31 1622 |  Temple
1537  Taelar Felton             =  +0.08      156  |   -0.10 1652 |   +0.19 1428 |  -26.17 3034 |  Southern U.
1538  TeSani Green              =  +0.08      125  |   +0.17 1401 |   -0.08 1720 |   -1.39 1629 |  Lamar University
1539  Ava Persichetti           =  +0.08      411  |   +1.25  670 |   -1.17 2684 |   +9.84  731 |  Richmond
1540  Taylor Spencer            =  +0.08      138  |   +0.59 1088 |   -0.51 2120 |   -1.03 1601 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Izzy Pugh                 =  +0.08      251  |   +0.67 1026 |   -0.59 2196 |   -4.50 1917 |  Milwaukee
1542  Jami Hill                 =  +0.08      209  |   +0.89  863 |   -0.81 2399 |  +18.60  395 |  Pittsburgh
1543  Delaney White             =  +0.08      223  |   -0.77 2270 |   +0.85  831 |   +2.72 1262 |  UC Irvine
1544  Taja Bennett              =  +0.08      145  |   +0.20 1378 |   -0.13 1765 |   +0.15 1494 |  SFA
1545  Kamari Sims               =  +0.08      280  |   +0.96  808 |   -0.89 2480 |   +3.27 1220 |  George Washington
1546  Paula Lopez               =  +0.08      469  |   -0.07 1619 |   +0.15 1464 |   -3.27 1796 |  Detroit Mercy
1547  Maria Konstantinidou      =  +0.07      122  |   -0.16 1711 |   +0.23 1382 |   +2.42 1292 |  San Diego St.
1548  Katie Diao                =  +0.07      148  |   +0.40 1232 |   -0.33 1946 |   +3.66 1187 |  Yale
1549  Brianna Hill              =  +0.07      186  |   -0.63 2150 |   +0.70  970 |  -19.77 2832 |  Chicago St.
1550  Xiao Zhang                =  +0.07      183  |   +0.01 1551 |   +0.06 1565 |   +9.61  745 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Quinn Vice                =  +0.07      306  |   +0.22 1366 |   -0.15 1782 |   -3.86 1844 |  Drake
1552  Apostolia Zormpala        =  +0.06      120  |   +0.89  861 |   -0.83 2425 |   -3.51 1818 |  UTEP
1553  Jaeda Wilson              =  +0.06      246  |   -0.23 1782 |   +0.30 1304 |   +2.40 1293 |  George Washington
1554  Khadee Hession            =  +0.05      296  |   -0.11 1660 |   +0.16 1449 |  +13.09  585 |  Tulane
1555  Morgan Trigueiro          =  +0.05      194  |   -0.33 1884 |   +0.38 1231 |   -0.85 1586 |  Southern Utah
1556  Kobi Barnes               =  +0.05      264  |   +1.05  768 |   -1.00 2566 |   +0.89 1423 |  West Ga.
1557  Mari Milton               =  +0.05      422  |   -0.07 1618 |   +0.12 1502 |   -1.32 1623 |  Wichita St.
1558  Macie Taylor              =  +0.05      403  |   +0.60 1076 |   -0.56 2166 |   -0.43 1545 |  Cleveland St.
1559  Mahogany Chandler-Roberts =  +0.05      496  |   +1.57  506 |   -1.52 2866 |   +6.60  944 |  UCF
1560  Keyarah Rainey            =  +0.05      125  |   +0.77  949 |   -0.73 2313 |   +1.20 1392 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Kayla Mount               =  +0.04      229  |   +0.87  886 |   -0.82 2415 |   +4.02 1152 |  Western Caro.
1562  Arly Zapata               =  +0.04      177  |   -0.23 1780 |   +0.28 1324 |  -16.06 2654 |  Coppin St.
1563  Jim'Miyah Branton         =  +0.04      305  |   -0.47 2007 |   +0.51 1114 |   +1.26 1385 |  Austin Peay
1564  Sam Wills                 =  +0.04      115  |   +0.08 1485 |   -0.04 1667 |   -2.79 1753 |  Harvard
1565  Geren Hawthorne           =  +0.04      107  |   -0.35 1909 |   +0.39 1218 |   -9.50 2278 |  Jacksonville
1566  Kylie Diaz                =  +0.04      234  |   -0.31 1865 |   +0.35 1257 |   -1.11 1607 |  UMass Lowell
1567  Tiana Thompson            =  +0.03      316  |   -0.21 1756 |   +0.24 1364 |   -4.19 1876 |  La Salle
1568  Morgan Matthews           =  +0.03      274  |   -0.13 1684 |   +0.16 1455 |   +0.73 1436 |  Northeastern
1569  Adora Nwude               =  +0.03      232  |   -0.27 1818 |   +0.30 1302 |   +4.39 1126 |  Wake Forest
1570  Colleen Besachio          =  +0.03      202  |   +0.04 1525 |   -0.01 1634 |   +1.78 1340 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Briana Rivera             =  +0.03      341  |   +0.06 1505 |   -0.03 1652 |   -6.80 2094 |  Samford
1572  Brynn Lusby               =  +0.03      152  |   -0.12 1680 |   +0.15 1462 |   -2.66 1741 |  North Ala.
1573  Cloe Vecina               =  +0.03      352  |   +0.71  995 |   -0.69 2278 |   +3.98 1157 |  Yale
1574  Anna Habra                =  +0.02      290  |   -0.87 2346 |   +0.90  802 |   -9.30 2267 |  Eastern Mich.
1575  Yirsy Quéliz              =  +0.02      302  |   -0.34 1893 |   +0.36 1248 |   +0.49 1460 |  Northeastern
1576  Danni Scully              =  +0.02      165  |   +0.90  857 |   -0.88 2473 |   -0.31 1532 |  Ohio
1577  Kiera Healy               =  +0.02      100  |   -0.66 2175 |   +0.68  987 |   +6.43  959 |  Eastern Ky.
1578  Liz Freihofer             =  +0.02      440  |   -0.38 1936 |   +0.40 1211 |   +2.77 1259 |  Eastern Ky.
1579  Isobel Bunyan             =  +0.02      133  |   -1.00 2439 |   +1.02  705 |   -1.04 1604 |  Montana St.
1580  Savannah White            =  +0.02      314  |   -0.22 1770 |   +0.24 1363 |  -12.29 2470 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Atlee Vanesko             =  +0.02      136  |   +0.59 1090 |   -0.57 2185 |  +19.07  369 |  Ohio St.
1582  Desireck Nieves           =  +0.01      352  |   -0.47 2006 |   +0.48 1138 |  -13.15 2516 |  Stetson
1583  Jala Wilson               =  +0.01      244  |   -0.61 2132 |   +0.62 1035 |   +0.69 1441 |  Mercer
1584  Ma'Riya Vincent           =  +0.01      338  |   -0.19 1749 |   +0.19 1413 |   -0.61 1561 |  Wichita St.
1585  Deborah Ogayemi           =  +0.00      276  |   -1.18 2578 |   +1.18  593 |   -1.67 1655 |  Sam Houston
1586  Sophia LeGoullon          =  +0.00      123  |   -0.62 2142 |   +0.62 1032 |   +2.07 1315 |  William & Mary
1587  Sofia Vitucci             =  -0.00      366  |   +1.76  433 |   -1.76 2952 |   -4.31 1889 |  Canisius
1588  Maya Layton               =  -0.00      249  |   -1.38 2702 |   +1.38  477 |  -18.63 2772 |  Northern Ky.
1589  Anna Wypych               =  -0.01      131  |   +0.23 1354 |   -0.24 1876 |  +17.68  419 |  Michigan St.
1590  Eva Bradshaw              =  -0.01      128  |   +0.31 1295 |   -0.32 1940 |   -6.00 2036 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Lucia Sotelo Miguez       =  -0.01      131  |   -0.79 2280 |   +0.77  906 |   +1.12 1402 |  VCU
1592  Myah Hazelton             =  -0.01      166  |   -1.07 2496 |   +1.06  676 |  +11.99  626 |  Rice
1593  Laura Silva               =  -0.01      308  |   -1.08 2506 |   +1.06  670 |   -4.94 1951 |  Winthrop
1594  Tamar Bargal              =  -0.02      136  |   -0.12 1673 |   +0.10 1517 |   -3.65 1828 |  San Jose St.
1595  Aryelle Stevens           =  -0.02      215  |   +0.62 1064 |   -0.64 2237 |  -11.48 2423 |  Georgia St.
1596  Rosalie Esser             =  -0.02      158  |   -0.04 1594 |   +0.02 1600 |   +3.93 1162 |  San Diego
1597  Zhen Craft                =  -0.02      159  |   +0.10 1461 |   -0.12 1762 |  +21.99  287 |  Tennessee
1598  Martina Boba              =  -0.02      284  |   -0.41 1956 |   +0.39 1222 |   +5.72 1016 |  Bryant
1599  Celeste Harper            =  -0.02      231  |   -0.11 1665 |   +0.09 1531 |   -3.74 1832 |  Manhattan
1600  Justice Tramble           =  -0.03      234  |   +0.87  880 |   -0.90 2495 |   +1.25 1387 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Karsyn Norman             =  -0.03      414  |   +0.56 1112 |   -0.59 2194 |   -7.19 2121 |  Ball St.
1602  Dany Diaz                 =  -0.03      247  |   -0.93 2390 |   +0.91  789 |   +5.38 1047 |  Siena
1603  Komari Booker             =  -0.03      105  |   +0.65 1047 |   -0.68 2275 |   -3.51 1819 |  NIU
1604  Jailah Pelly              =  -0.03      339  |   +0.44 1197 |   -0.47 2095 |  -10.82 2361 |  Ark.-Pine Bluff
1605  Myriam Traore             =  -0.04      238  |   -0.51 2042 |   +0.47 1146 |   -0.23 1524 |  Robert Morris
1606  Sienna Dauer              =  -0.04      220  |   -0.55 2085 |   +0.51 1109 |   +8.84  791 |  UNCW
1607  Reagan Bender             =  -0.04      127  |   +0.00 1553 |   -0.04 1672 |  +17.57  424 |  Louisville
1608  Mia Galbraith             =  -0.04      263  |   +0.58 1098 |   -0.62 2223 |   -4.41 1902 |  Northern Colo.
1609  Dorja Zaja                =  -0.04      131  |   -0.48 2022 |   +0.44 1169 |  +12.13  621 |  Wisconsin
1610  Dayana Mendes             =  -0.04      196  |   +0.48 1167 |   -0.52 2137 |  +17.35  434 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Mya Wardle                =  -0.04      485  |   -1.31 2657 |   +1.27  543 |   -2.69 1745 |  Bradley
1612  Zaviyana Madison          =  -0.04      222  |   -0.09 1641 |   +0.05 1579 |   -2.68 1744 |  UIW
1613  Quinn Boettinger          =  -0.04      215  |   -0.14 1696 |   +0.09 1529 |   -7.84 2177 |  Navy
1614  Ariadna Termis            =  -0.04      304  |   +0.26 1338 |   -0.30 1926 |   -0.55 1557 |  Georgia Tech
1615  Aisha Dabo                =  -0.04      160  |   -0.26 1805 |   +0.21 1392 |   +1.41 1376 |  Drexel
1616  Zynaye Henry              =  -0.04      105  |   -0.45 1994 |   +0.40 1207 |   -5.27 1983 |  La Salle
1617  Lucia Navarro             =  -0.05      155  |   -0.52 2059 |   +0.47 1144 |   -7.51 2143 |  Tarleton St.
1618  Maren Schmotzer           =  -0.05      194  |   -1.14 2558 |   +1.09  656 |   -8.04 2190 |  UNI
1619  Payton Dulin              =  -0.05      252  |   +1.20  692 |   -1.26 2746 |   -6.04 2042 |  Quinnipiac
1620  Claudia Fiel              =  -0.05      303  |   -0.51 2045 |   +0.45 1159 |   +3.71 1182 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Jada Williams             =  -0.06      193  |   +0.32 1290 |   -0.37 1990 |   -7.90 2180 |  Milwaukee
1622  Sara Schmerbach           =  -0.06      187  |   +0.51 1150 |   -0.57 2181 |   -3.00 1772 |  Santa Clara
1623  Taliah Cornish            =  -0.06      107  |   +0.06 1494 |   -0.13 1763 |   +0.66 1447 |  Charlotte
1624  Nayli Padilla             =  -0.06      292  |   +0.10 1470 |   -0.16 1792 |   +2.31 1302 |  San Diego St.
1625  Justice Zimmerman         =  -0.07      128  |   -0.72 2226 |   +0.65 1004 |   +6.11  992 |  Western Caro.
1626  Mia Bergstrom             =  -0.07      402  |   +0.35 1266 |   -0.42 2043 |   +0.80 1429 |  Saint Louis
1627  Sadie Sin                 =  -0.07      304  |   +1.17  712 |   -1.24 2729 |   +2.12 1311 |  UC San Diego
1628  Emani Bennett             =  -0.07      446  |   +1.12  730 |   -1.19 2704 |   -7.33 2131 |  Kansas City
1629  Cora Olsen                =  -0.07      227  |   -1.38 2696 |   +1.30  520 |   -8.10 2196 |  Omaha
1630  Karina Gordon             =  -0.07      294  |   -0.17 1729 |   +0.10 1526 |   -2.60 1735 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Georgi Buzzetti           =  -0.08      125  |   +0.37 1254 |   -0.45 2065 |   -6.03 2041 |  North Florida
1632  Carsyn Swaney             =  -0.08      170  |   -0.30 1862 |   +0.22 1383 |   -3.45 1815 |  Middle Tenn.
1633  Megan Hollingsworth       =  -0.08      356  |   -0.28 1837 |   +0.20 1410 |   +0.88 1424 |  Boston College
1634  Naya Ojukwu               =  -0.08      159  |   -0.08 1629 |   -0.00 1622 |   +9.97  720 |  California
1635  Klarissa Goode            =  -0.08      146  |   +0.94  828 |   -1.02 2594 |   -3.91 1850 |  Binghamton
1636  D'Myjah Bolds             =  -0.09      422  |   +1.84  408 |   -1.93 3007 |   +1.14 1401 |  Saint Louis
1637  Nicole Steiner            =  -0.09      189  |   -0.08 1631 |   -0.00 1626 |   +4.59 1111 |  UC Santa Barbara
1638  Julia Corsentino          =  -0.09      244  |   +0.01 1549 |   -0.10 1737 |   -4.36 1898 |  Marist
1639  Madilyn Dogs              =  -0.09      272  |   -1.04 2478 |   +0.95  751 |   +3.39 1206 |  NJIT
1640  Brooke Winchester         =  -0.09      231  |   -0.21 1757 |   +0.12 1503 |   -5.44 2000 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Lanaijha Johnson          =  -0.09      205  |   -0.51 2049 |   +0.42 1188 |   -2.99 1771 |  Sam Houston
1642  Kanija Daniel             =  -0.10      296  |   +0.17 1395 |   -0.27 1903 |  +12.87  594 |  Tulane
1643  Sanai Tyler               =  -0.10      139  |   -0.81 2293 |   +0.71  961 |   +5.19 1062 |  Monmouth
1644  Evelyn Martyn             =  -0.10      124  |   +0.36 1263 |   -0.46 2076 |   +0.32 1475 |  Pepperdine
1645  Miyah Brown               =  -0.10      373  |   +0.25 1347 |   -0.34 1954 |   +7.89  853 |  UIC
1646  Alanna Benoit             =  -0.10      159  |   -0.66 2180 |   +0.56 1078 |   -5.87 2030 |  Quinnipiac
1647  Jamila Ray                =  -0.10      170  |   -0.02 1577 |   -0.08 1713 |   -3.83 1840 |  Western Ky.
1648  Emma Deste                =  -0.10      135  |   -1.06 2492 |   +0.96  747 |  -11.16 2404 |  North Ala.
1649  Macie Brown               =  -0.10      106  |   -0.33 1889 |   +0.23 1381 |   -5.10 1965 |  Utah St.
1650  Kaelyn Carroll            =  -0.10      100  |   -0.70 2211 |   +0.60 1047 |  +21.59  297 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Ava Gugliuzza             =  -0.11      374  |   +0.48 1166 |   -0.59 2197 |   -3.48 1817 |  SIUE
1652  Johanna Flores            =  -0.11      182  |   -0.18 1739 |   +0.07 1553 |   -3.43 1812 |  Iona
1653  Amy Kurkowski             =  -0.12      300  |   -0.35 1911 |   +0.24 1369 |   -3.11 1781 |  North Ala.
1654  Lina Falk                 =  -0.12      357  |   -0.31 1864 |   +0.19 1416 |   +2.84 1252 |  Pepperdine
1655  Jordan Jones              =  -0.12      145  |   -0.70 2212 |   +0.58 1057 |   +5.94 1001 |  Florida
1656  Maya Woodson              =  -0.12      212  |   -0.85 2332 |   +0.73  946 |   -3.44 1813 |  Hampton
1657  Stanislava Kabernick      =  -0.13      105  |   -0.08 1625 |   -0.05 1678 |   -0.17 1519 |  Middle Tenn.
1658  Tierney Kelsey            =  -0.13      315  |   +0.89  868 |   -1.01 2584 |   +2.88 1247 |  Memphis
1659  Tanyuel Welch             =  -0.13      290  |   +1.27  661 |   -1.40 2807 |   +5.34 1052 |  Missouri
1660  Olivia Stephens           =  -0.13      142  |   -0.16 1715 |   +0.03 1593 |   -0.86 1587 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Salma Khedr               =  -0.13      317  |   -0.89 2358 |   +0.76  923 |   +6.42  960 |  UIC
1662  Malia Tharpe              =  -0.13      203  |   +0.39 1237 |   -0.52 2134 |   +4.80 1100 |  FIU
1663  Kiyoko Proctor            =  -0.13      378  |   -0.72 2223 |   +0.58 1061 |   -3.63 1826 |  SIUE
1664  Sydney Bass               =  -0.14      254  |   -0.77 2269 |   +0.64 1017 |   -4.90 1947 |  Loyola Maryland
1665  Maya Linton               =  -0.14      134  |   -0.27 1819 |   +0.13 1488 |   -4.29 1886 |  UTSA
1666  Elyse Mitchell            =  -0.14      206  |   -0.45 1998 |   +0.32 1290 |  -10.41 2341 |  CSU Bakersfield
1667  Cate Carlson              =  -0.14      300  |   -0.49 2025 |   +0.35 1252 |   -7.65 2161 |  Radford
1668  Amy Jakpa                 =  -0.14      166  |   -0.72 2224 |   +0.58 1065 |   -5.97 2034 |  UNC Greensboro
1669  Claudia Clement Marsan    =  -0.14      123  |   +0.77  951 |   -0.91 2509 |   -3.32 1800 |  Marist
1670  Ariana Meriedy            =  -0.14      207  |   +0.13 1441 |   -0.27 1899 |   -1.58 1648 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Arianna Jackson           =  -0.14      330  |   -0.55 2086 |   +0.41 1200 |   +7.38  879 |  Iowa St.
1672  Brenna Burk               =  -0.14      268  |   -0.50 2035 |   +0.36 1250 |  -11.41 2417 |  Little Rock
1673  CJ Wilson                 =  -0.15      314  |   -0.37 1921 |   +0.22 1388 |  -10.22 2327 |  South Alabama
1674  Nevaeh Parrish            =  -0.15      161  |   -0.27 1815 |   +0.12 1500 |   +4.73 1104 |  Eastern Wash.
1675  Maya Thompson             =  -0.15      163  |   +1.82  418 |   -1.97 3018 |   -5.36 1991 |  New Mexico
1676  Sarah Deng                =  -0.15      233  |   -0.86 2341 |   +0.71  957 |   +1.48 1370 |  LMU (CA)
1677  Ericka Huggins            =  -0.15      158  |   +0.68 1019 |   -0.83 2433 |   -1.27 1619 |  Northern Colo.
1678  Peyton Jones              =  -0.15      266  |   -0.41 1957 |   +0.26 1344 |   +7.74  862 |  Utah
1679  Tkiyah Nelson             =  -0.15      412  |   +0.49 1162 |   -0.65 2245 |   +4.89 1093 |  Southern Ill.
1680  Allyson Ferguson          =  -0.16      182  |   -0.96 2414 |   +0.81  873 |   -2.23 1702 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Olivia Klanac             =  -0.16      354  |   +1.86  402 |   -2.02 3030 |   -3.39 1807 |  Coastal Carolina
1682  Kyndall Hunter            =  -0.16      450  |   +0.60 1077 |   -0.77 2357 |   +5.51 1035 |  Purdue
1683  Tristen Taylor            =  -0.16      354  |   -0.05 1607 |   -0.11 1745 |   +0.25 1482 |  Temple
1684  Braxcynn Baker            =  -0.16      388  |   -0.31 1866 |   +0.15 1465 |   +4.01 1154 |  Southern Ill.
1685  Ashlynn Brooke            =  -0.16      278  |   +0.26 1339 |   -0.42 2041 |   -5.85 2027 |  NIU
1686  Jordan Thomas             =  -0.17      174  |   +0.04 1526 |   -0.21 1847 |  +12.41  610 |  Georgia
1687  Hilary Fuller             =  -0.17      130  |   -0.65 2168 |   +0.48 1137 |   +7.35  880 |  Oregon
1688  Sara Lewis                =  -0.17      360  |   +0.38 1249 |   -0.55 2158 |   +2.71 1264 |  George Washington
1689  Norah Gessert             =  -0.17      239  |   +0.17 1398 |   -0.34 1951 |   -1.39 1631 |  Creighton
1690  Jasmine Nivar             =  -0.18      199  |   -0.13 1692 |   -0.05 1675 |   +5.38 1046 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Tatum Boettjer            =  -0.18      108  |   +0.05 1509 |   -0.23 1872 |   -1.91 1674 |  Western Ky.
1692  Sophie Sene               =  -0.18      187  |   -0.41 1958 |   +0.23 1375 |   +8.31  816 |  Colorado St.
1693  Jana Vesic                =  -0.18      104  |   -0.25 1795 |   +0.07 1554 |   +6.24  977 |  New Mexico St.
1694  Jasmynne Gibson           =  -0.18      227  |   +0.15 1411 |   -0.34 1948 |   +9.01  781 |  UCF
1695  Camri Hobbs               =  -0.18      201  |   +0.22 1367 |   -0.40 2016 |   +4.67 1107 |  Western Caro.
1696  Claire Sheppard           =  -0.19      208  |   -0.19 1753 |   +0.01 1611 |   -4.38 1900 |  South Dakota St.
1697  Bella Pucci               =  -0.19      457  |   -0.53 2066 |   +0.34 1263 |   -2.71 1748 |  Binghamton
1698  Sofia Wilson              =  -0.19      328  |   -0.05 1608 |   -0.13 1769 |   -6.94 2104 |  Mercyhurst
1699  Jadeah Marshall           =  -0.19      126  |   -0.15 1704 |   -0.04 1665 |   -6.34 2064 |  Buffalo
1700  Julianna Almeida          =  -0.19      342  |   +1.63  485 |   -1.82 2972 |   -8.18 2200 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Maja Rohkohl              =  -0.19      173  |   -0.18 1745 |   -0.01 1628 |   +4.16 1145 |  Duquesne
1702  Diamond Watters           =  -0.19      160  |   +0.66 1035 |   -0.85 2450 |   -1.57 1645 |  Towson
1703  Sydney Huber              =  -0.19      318  |   +1.96  374 |   -2.15 3060 |   +9.26  766 |  Murray St.
1704  Abby Krzewinski           =  -0.20      186  |   -1.19 2589 |   +0.99  727 |   -2.13 1695 |  North Dakota St.
1705  Chloe Mann                =  -0.20      305  |   -0.34 1892 |   +0.13 1479 |   +1.27 1384 |  Grand Canyon
1706  Kennedy Younkin           =  -0.20      231  |   -1.46 2737 |   +1.25  551 |  -18.06 2748 |  Northern Ky.
1707  Ave Odegard               =  -0.20      152  |   +0.14 1426 |   -0.35 1958 |  -11.21 2406 |  Saint Mary's (CA)
1708  Jada Graves               =  -0.21      203  |   -1.13 2546 |   +0.92  772 |   -4.35 1895 |  Lamar University
1709  Jazzy Wilkerson           =  -0.21      246  |   -0.94 2396 |   +0.73  940 |   -1.51 1641 |  Idaho St.
1710  Mariah Sain               =  -0.21      316  |   -0.83 2314 |   +0.62 1034 |   -0.54 1555 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jordin Richardson         =  -0.21      166  |   -0.62 2145 |   +0.41 1192 |   -9.38 2271 |  Radford
1712  Hayven Smith              =  -0.21      254  |   +0.71  996 |   -0.92 2511 |   -2.82 1757 |  Western Ky.
1713  Alexis Eberz              =  -0.21      226  |   +0.87  887 |   -1.07 2627 |   -1.79 1670 |  Villanova
1714  Toni Smith                =  -0.21      113  |   +0.37 1258 |   -0.58 2190 |   -7.54 2146 |  American
1715  Maya Kovacic              =  -0.21      109  |   -0.27 1814 |   +0.05 1570 |   -3.40 1809 |  St. Thomas (MN)
1716  Emilia Coleman            =  -0.22      266  |   -0.86 2339 |   +0.64 1010 |   -5.82 2026 |  La Salle
1717  Abby Jegede               =  -0.23      258  |   -1.09 2513 |   +0.86  827 |   -4.21 1878 |  Col. of Charleston
1718  Audreonia Benson          =  -0.23      222  |   -1.25 2629 |   +1.02  696 |   -2.31 1711 |  Arkansas St.
1719  Caylee Simpson            =  -0.23      189  |   -0.88 2353 |   +0.66 1000 |  -11.61 2433 |  Alabama St.
1720  Ellie Richardson          =  -0.23      259  |   +0.40 1228 |   -0.63 2233 |   +5.08 1074 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Haeli Tart                =  -0.23      147  |   -0.96 2411 |   +0.73  942 |   +2.47 1285 |  Southern Ill.
1722  Rory Conboy               =  -0.23      140  |   -0.08 1632 |   -0.15 1781 |   -5.48 2002 |  SIUE
1723  Destiny Robinson          =  -0.23      177  |   -0.10 1649 |   -0.14 1770 |   -0.18 1521 |  Toledo
1724  Kiara Croskey             =  -0.24      297  |   -1.02 2456 |   +0.78  897 |   +1.48 1369 |  Austin Peay
1725  Arynn Finley              =  -0.24      230  |   -1.44 2724 |   +1.20  582 |   +0.59 1452 |  Arizona
1726  Alex Newson               =  -0.24      297  |   +0.31 1294 |   -0.55 2165 |  +10.72  685 |  Rhode Island
1727  ZaRihanna Rudolph         =  -0.24      225  |   +0.73  979 |   -0.97 2548 |   -6.79 2093 |  Jacksonville
1728  Claudia Lazaro            =  -0.25      266  |   -0.35 1908 |   +0.11 1512 |   -8.82 2234 |  New Haven
1729  Evelyn Shane              =  -0.25      319  |   +1.34  628 |   -1.59 2892 |   -0.38 1539 |  Saint Louis
1730  Salese Blow               =  -0.25      123  |   +0.30 1306 |   -0.55 2160 |   +6.90  924 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Veronaye Charlton         =  -0.25      275  |   -0.34 1898 |   +0.09 1538 |   -1.18 1613 |  Austin Peay
1732  Marya Hudgins             =  -0.25      126  |   -0.57 2101 |   +0.32 1289 |  +12.57  605 |  West Virginia
1733  Zaniah Zellous            =  -0.26      165  |   -0.45 1992 |   +0.19 1418 |   +0.89 1422 |  East Carolina
1734  Melissa Odom              =  -0.26      172  |   -0.05 1603 |   -0.21 1846 |   +6.50  954 |  Florida St.
1735  Paige Engels              =  -0.26      174  |   -0.18 1737 |   -0.08 1719 |   -6.87 2097 |  Cornell
1736  Janie Bachmann            =  -0.26      339  |   -0.28 1833 |   +0.02 1604 |   -5.71 2017 |  Holy Cross
1737  Nora Ezike                =  -0.26      352  |   +0.21 1371 |   -0.47 2091 |   -7.76 2169 |  Stanford
1738  Amiyah Reynolds           =  -0.26      192  |   -0.36 1918 |   +0.10 1520 |   -3.83 1842 |  UT Arlington
1739  Taylor Rietveld           =  -0.26      137  |   +0.25 1341 |   -0.52 2130 |   -4.29 1887 |  North Texas
1740  Caitlyn Jones             =  -0.26      511  |   +0.92  839 |   -1.19 2698 |   +6.40  962 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Alexis Hess               =  -0.26      163  |   -0.81 2300 |   +0.55 1089 |   +3.54 1199 |  Sacramento St.
1742  Lydia Cajuste             =  -0.27      210  |   +0.16 1405 |   -0.43 2046 |   -3.45 1816 |  SFA
1743  Jada Cook                 =  -0.27      203  |   +0.10 1465 |   -0.36 1975 |   -0.35 1535 |  Stony Brook
1744  Tiani Ellison             =  -0.27      191  |   -0.02 1584 |   -0.24 1879 |   -3.59 1823 |  Central Ark.
1745  Jessie Joaquim            =  -0.27      305  |   -0.67 2184 |   +0.40 1208 |   -6.70 2087 |  Akron
1746  Dani Guedet               =  -0.27      315  |   -0.13 1687 |   -0.14 1777 |   -9.54 2279 |  Valparaiso
1747  Haven Joseph              =  -0.27      185  |   -0.76 2258 |   +0.49 1126 |  -13.70 2539 |  Oral Roberts
1748  Ella Mahaffey             =  -0.27      250  |   +0.05 1508 |   -0.33 1945 |   -7.58 2149 |  Colgate
1749  Elizabeth Lavoie          =  -0.27      193  |   -0.12 1667 |   -0.16 1790 |   +1.00 1411 |  New Hampshire
1750  Sophie Nascimento         =  -0.27      320  |   -0.37 1922 |   +0.09 1530 |   -5.56 2004 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Audrey Annee              =  -0.28      108  |   -0.45 1997 |   +0.18 1434 |   +0.69 1440 |  Army West Point
1752  Lili Harrison             =  -0.28      139  |   -0.93 2379 |   +0.65 1003 |   -2.86 1762 |  Wichita St.
1753  Rita Gomes                =  -0.28      116  |   +0.67 1027 |   -0.95 2527 |   -7.55 2148 |  Milwaukee
1754  Katie Fox                 =  -0.28      176  |   -0.56 2094 |   +0.29 1313 |   -4.40 1901 |  SFA
1755  Alexandra Eldredge        =  -0.28      148  |   -1.63 2823 |   +1.35  490 |   +0.37 1470 |  Dartmouth
1756  Laila Abdurraqib          =  -0.28      248  |   +0.36 1265 |   -0.64 2239 |   -5.85 2029 |  New Mexico
1757  Doyinsola Modesayor Lijir =  -0.28      263  |   +1.46  562 |   -1.74 2943 |   +1.59 1358 |  DePaul
1758  Kiaya Davis               =  -0.28      197  |   +0.28 1318 |   -0.57 2177 |  -11.55 2428 |  Campbell
1759  Rita Nazario              =  -0.28      228  |   -0.23 1778 |   -0.06 1684 |   -5.45 2001 |  CSUN
1760  Casey Vyverman            =  -0.29      199  |   -1.04 2473 |   +0.75  927 |   -0.61 1562 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Caydence Hadley           =  -0.29      354  |   +0.64 1052 |   -0.93 2519 |   +2.36 1297 |  Siena
1762  Emma Najjuma              =  -0.29      176  |   +0.14 1428 |   -0.43 2050 |   -2.55 1729 |  Santa Clara
1763  Alondra Lizama            =  -0.29      147  |   +0.60 1075 |   -0.89 2486 |  -12.50 2482 |  Northern Ariz.
1764  Nyla McFadden             =  -0.29      213  |   -0.21 1759 |   -0.08 1714 |   +7.03  907 |  UCF
1765  Leah Crosby               =  -0.29      386  |   -0.52 2060 |   +0.24 1371 |   -8.19 2201 |  FDU
1766  Cha Gardner               =  -0.29      203  |   -0.70 2210 |   +0.41 1195 |   -4.79 1943 |  SFA
1767  Kayanna Cox               =  -0.29      273  |   +0.46 1177 |   -0.75 2339 |   -2.40 1714 |  UIW
1768  Izzy McPherson            =  -0.29      361  |   -1.21 2598 |   +0.92  776 |   +6.23  980 |  Chattanooga
1769  Cyriah Griffin            =  -0.29      246  |   -0.92 2373 |   +0.63 1022 |   +4.04 1151 |  VCU
1770  Averi Aaron               =  -0.29      315  |   -0.50 2039 |   +0.21 1402 |   +4.83 1097 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Lanelle Wright            =  -0.30      208  |   +0.15 1416 |   -0.45 2072 |   +1.14 1399 |  Grand Canyon
1772  Gracie Gallegos           =  -0.30      308  |   -0.75 2245 |   +0.44 1170 |   +1.82 1338 |  UC Irvine
1773  Danielle Cameron          =  -0.30      328  |   +0.06 1504 |   -0.36 1974 |   -3.14 1784 |  Youngstown St.
1774  Angeliki Ziaka            =  -0.31      346  |   -0.75 2248 |   +0.44 1172 |   -2.40 1715 |  UC Davis
1775  Alexandra Cummins         =  -0.31      302  |   +0.29 1310 |   -0.60 2203 |   +0.17 1492 |  UC San Diego
1776  Nalyce Dudley             =  -0.31      330  |   -1.50 2758 |   +1.18  592 |   -5.38 1995 |  Sacred Heart
1777  Jestiny Dixon             =  -0.31      230  |   -2.02 3005 |   +1.71  344 |  -29.29 3093 |  Southern U.
1778  Stephie Salumu            =  -0.32      278  |   -1.01 2447 |   +0.69  974 |  -13.17 2518 |  Northwestern St.
1779  Mary Copple               =  -0.32      116  |   -1.52 2767 |   +1.20  579 |   -7.15 2119 |  Canisius
1780  Eanae Dagons              =  -0.32      350  |   -0.61 2133 |   +0.29 1312 |   -4.71 1938 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Katelyn Field             =  -0.32      124  |   +0.06 1499 |   -0.38 1997 |   +3.58 1197 |  Oregon St.
1782  Rosa Smith                =  -0.32      280  |   -0.93 2387 |   +0.61 1042 |   +0.89 1421 |  UC San Diego
1783  Alayna Kraus              =  -0.33      204  |   -0.21 1758 |   -0.12 1755 |   +1.78 1339 |  San Diego St.
1784  Angel Wilkinson           =  -0.33      225  |   -1.70 2861 |   +1.37  483 |  -13.19 2519 |  Grambling
1785  Kirsten Lewis-Williams    =  -0.33      373  |   -0.39 1942 |   +0.06 1558 |   +1.77 1342 |  Eastern Ky.
1786  Kat Righeimer             =  -0.33      164  |   +2.18  300 |   -2.51 3131 |   +1.49 1368 |  Northwestern
1787  Olivia Medford            =  -0.33      229  |   -0.50 2031 |   +0.17 1442 |   -6.05 2046 |  Tarleton St.
1788  Camryn Collins            =  -0.33      271  |   +0.32 1292 |   -0.64 2244 |   -0.28 1529 |  Northeastern
1789  Quinn Eubank              =  -0.33      373  |   -0.53 2062 |   +0.20 1409 |   -8.72 2231 |  Belmont
1790  Neso Anisiobi             =  -0.33      227  |   -0.05 1599 |   -0.28 1912 |  -13.62 2534 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Heidur Karlsdottir        =  -0.33      171  |   +0.28 1319 |   -0.61 2208 |  +10.75  683 |  Colorado St.
1792  Emma Hart                 =  -0.33      210  |   -0.75 2244 |   +0.42 1189 |  -11.74 2441 |  Denver
1793  Cheyanne Kemp             =  -0.33      196  |   -0.01 1566 |   -0.32 1939 |   -1.75 1666 |  Central Ark.
1794  Zoe Shanahan              =  -0.33      156  |   -0.09 1643 |   -0.24 1874 |   +1.83 1336 |  Pepperdine
1795  Anja Ekstrom              =  -0.33      169  |   +1.01  786 |   -1.34 2785 |   -8.04 2191 |  McNeese
1796  Nya Burns                 =  -0.33      299  |   -0.77 2264 |   +0.44 1174 |   +0.24 1485 |  UAB
1797  Alanna Neale              =  -0.34      345  |   +0.52 1138 |   -0.86 2457 |   -0.31 1531 |  Seattle U
1798  Osadebamwen Igbinedion Om =  -0.34      270  |   -0.84 2326 |   +0.50 1116 |  -10.03 2309 |  Valparaiso
1799  Britiya Curtis            =  -0.34      296  |   -0.63 2153 |   +0.30 1306 |   -2.76 1749 |  Nicholls
1800  Jaida Mcdonald            =  -0.34      166  |   -1.05 2486 |   +0.71  958 |  -11.49 2424 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Alli Carlson              =  -0.34      291  |   -1.66 2835 |   +1.32  505 |   -1.69 1659 |  Western Mich.
1802  Ava Locklear              =  -0.34      328  |   -1.12 2543 |   +0.78  896 |   +3.78 1175 |  NJIT
1803  Milee Smith               =  -0.34      222  |   -0.10 1644 |   -0.25 1880 |   +7.86  856 |  Dayton
1804  Magda Freire              =  -0.34      206  |   +0.29 1312 |   -0.63 2234 |   -6.74 2090 |  Dartmouth
1805  Josie Agnew               =  -0.34      316  |   -0.98 2423 |   +0.64 1015 |   +2.57 1278 |  California Baptist
1806  Malaya Jones              =  -0.35      385  |   -1.08 2503 |   +0.73  943 |   -2.55 1730 |  Louisiana
1807  Madison Fitzgibbon        =  -0.35      293  |   +0.42 1209 |   -0.77 2358 |   -5.75 2020 |  Milwaukee
1808  Kali Barrett              =  -0.35      112  |   -1.24 2622 |   +0.89  806 |   +0.56 1455 |  Cincinnati
1809  Va'Nyah Otey              =  -0.35      224  |   -0.46 2003 |   +0.11 1509 |  -13.36 2526 |  Central Conn. St.
1810  Emilia Dannebauer         =  -0.35      118  |   -0.13 1686 |   -0.23 1865 |   +1.32 1380 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Haley Walker              =  -0.36      138  |   +0.30 1303 |   -0.66 2258 |   +0.92 1417 |  Fla. Atlantic
1812  Yana Karamfilova          =  -0.36      192  |   -0.15 1703 |   -0.21 1850 |   -5.40 1998 |  Pacific
1813  Jade Clack                =  -0.36      296  |   +0.00 1555 |   -0.36 1972 |  +12.65  599 |  Tulsa
1814  Drew Jordon               =  -0.36      166  |   -1.51 2762 |   +1.15  617 |   -6.74 2089 |  New Mexico
1815  Colleen Phiri             =  -0.36      344  |   -1.24 2626 |   +0.88  817 |   -5.12 1967 |  Holy Cross
1816  Emily Bratton             =  -0.36      271  |   +0.06 1498 |   -0.43 2045 |   +2.28 1303 |  Marshall
1817  Destiny Lewis             =  -0.37      112  |   -0.51 2043 |   +0.14 1471 |  -24.64 2993 |  Grambling
1818  Otaifo Esenabhalu         =  -0.37      238  |   -0.94 2397 |   +0.58 1066 |   +1.15 1397 |  North Texas
1819  Amelia Hobson             =  -0.37      344  |   +0.77  948 |   -1.14 2670 |   -4.64 1928 |  FGCU
1820  Colleena Bryant           =  -0.37      185  |   +1.27  662 |   -1.63 2907 |   -6.66 2085 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Madison Ohm               =  -0.37      354  |   -0.02 1581 |   -0.34 1953 |   -5.40 1997 |  Marist
1822  Kayla Cleaveland          =  -0.37      413  |   -0.81 2295 |   +0.44 1173 |   -0.87 1589 |  Ga. Southern
1823  Clearia Peterson          =  -0.37      188  |   -0.63 2151 |   +0.26 1342 |   +0.04 1501 |  Austin Peay
1824  Sydney White              =  -0.37      261  |   -0.29 1848 |   -0.08 1718 |   -1.39 1630 |  Weber St.
1825  Destini Craig             =  -0.37      329  |   +0.65 1041 |   -1.02 2598 |   -5.07 1964 |  IU Indy
1826  LaReesha Cawthorn         =  -0.37      242  |   +0.21 1374 |   -0.58 2192 |   -4.44 1906 |  Tennessee Tech
1827  Lea Vukic                 =  -0.37      268  |   -1.26 2635 |   +0.88  816 |   +3.79 1174 |  Yale
1828  SaBreya Monsanto          =  -0.37      160  |   -1.24 2625 |   +0.87  826 |   -1.35 1626 |  ETSU
1829  Lianna Baxter             =  -0.38      164  |   -0.70 2209 |   +0.33 1280 |   -4.02 1859 |  Oakland
1830  Lily Graves               =  -0.38      177  |   -1.02 2457 |   +0.65 1008 |   -8.14 2198 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Ebbony Wilson             =  -0.38      109  |   +0.13 1439 |   -0.50 2114 |   +9.21  769 |  UNCW
1832  Naia Tanuvasa             =  -0.38      229  |   -0.61 2135 |   +0.23 1379 |   -0.38 1540 |  Utah Valley
1833  Shirel Nahum              =  -0.38      272  |   +0.19 1386 |   -0.57 2180 |   +2.02 1321 |  UC Irvine
1834  Justine Mouyokolo         =  -0.38      176  |   -0.23 1774 |   -0.15 1786 |   +5.73 1015 |  New Mexico St.
1835  Chloe Escanillas          =  -0.38      231  |   -0.03 1588 |   -0.36 1966 |   -4.57 1922 |  Marist
1836  Kaleigh Thompson          =  -0.39      194  |   +0.37 1260 |   -0.75 2341 |   +9.53  747 |  Louisiana Tech
1837  Izzy Adams                =  -0.39      320  |   -0.39 1939 |   -0.00 1620 |   +5.31 1054 |  Bryant
1838  Alex Pirog                =  -0.39      218  |   -0.97 2416 |   +0.58 1062 |   -5.78 2024 |  Northern Colo.
1839  Jada Leonard              =  -0.39      222  |   -0.69 2202 |   +0.30 1299 |   -4.66 1930 |  Youngstown St.
1840  Emma Pique                =  -0.39      176  |   -1.71 2871 |   +1.32  507 |  +10.67  688 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Noelle Anthon             =  -0.39      110  |   -0.54 2074 |   +0.15 1467 |   +7.21  887 |  Marquette
1842  Evangelia Paulk           =  -0.39      128  |   +0.46 1179 |   -0.85 2451 |   +8.75  797 |  Iowa St.
1843  Chloe Gannon              =  -0.39      245  |   +0.45 1188 |   -0.84 2441 |   -7.64 2159 |  Southern Ind.
1844  Elizabeth Abiara          =  -0.40      172  |   +0.45 1190 |   -0.85 2442 |   +3.34 1212 |  Sacramento St.
1845  Leyocha Marigney          =  -0.40      180  |   -1.08 2501 |   +0.68  984 |   -0.49 1548 |  Marshall
1846  Kya Hurt                  =  -0.40      137  |   +0.69 1013 |   -1.10 2640 |   +6.76  932 |  UCF
1847  Joniyah Bland-Fitzpatrick =  -0.40      306  |   +0.33 1279 |   -0.73 2320 |   -1.47 1636 |  Bowling Green
1848  Ny'Keria Flowers          =  -0.40      202  |   -0.82 2305 |   +0.42 1190 |   -9.88 2293 |  Alabama St.
1849  Rayne Wright              =  -0.40      213  |   +1.13  727 |   -1.53 2869 |   +6.73  936 |  Richmond
1850  Rachael Chilicki          =  -0.41      220  |   +0.04 1524 |   -0.45 2066 |  -19.27 2807 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Pahlyss Hokianga          =  -0.41      207  |   +0.43 1203 |   -0.84 2434 |   +3.49 1202 |  Portland
1852  Ellery Minch              =  -0.41      127  |   +0.05 1511 |   -0.46 2082 |   -5.33 1987 |  Western Ky.
1853  Linda Amaning             =  -0.42      173  |   -0.74 2240 |   +0.33 1278 |   -4.13 1868 |  Central Ark.
1854  Aubree Hupp               =  -0.42      318  |   +0.06 1495 |   -0.48 2101 |   -5.39 1996 |  Canisius
1855  Catherine Gilwee          =  -0.42      347  |   +1.51  535 |   -1.93 3009 |   +0.45 1463 |  Vermont
1856  Aiyanna Perkins           =  -0.42      317  |   -1.04 2470 |   +0.62 1037 |   -0.40 1543 |  Massachusetts
1857  Precious Omoshola         =  -0.42      204  |   -0.50 2034 |   +0.08 1545 |   +1.90 1325 |  Fordham
1858  Ongolea Afu               =  -0.42      218  |   +1.00  794 |   -1.42 2818 |   +0.20 1489 |  West Ga.
1859  McKenna Johnson           =  -0.42      124  |   -1.33 2670 |   +0.91  788 |   -4.33 1891 |  North Dakota St.
1860  Kamryn Corporan           =  -0.43      314  |   +0.38 1241 |   -0.81 2398 |   -5.34 1989 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Janyah Bohanon            =  -0.43      376  |   +0.40 1231 |   -0.83 2418 |  -14.44 2577 |  Eastern Ill.
1862  Delainey Miller           =  -0.43      304  |   +0.08 1486 |   -0.50 2116 |   -2.38 1713 |  Santa Clara
1863  Celena Grant              =  -0.43      248  |   +0.14 1425 |   -0.57 2182 |   -7.43 2139 |  Canisius
1864  Jenna Twedt               =  -0.43      264  |   +0.75  959 |   -1.18 2695 |  -11.09 2397 |  UNI
1865  Sienna Papanastasiou-Thom =  -0.43      279  |   +0.87  884 |   -1.30 2768 |   -0.00 1508 |  Vermont
1866  Katarina Knezevic         =  -0.43      113  |   -0.16 1720 |   -0.27 1905 |   +6.55  949 |  VCU
1867  Avery Mier                =  -0.44      114  |   -1.12 2541 |   +0.69  978 |   -5.11 1966 |  Central Ark.
1868  Chelsy Singleton          =  -0.44      215  |   -0.58 2109 |   +0.14 1469 |  -11.22 2407 |  A&M-Corpus Christi
1869  Eva DeChent               =  -0.45      358  |   -0.13 1690 |   -0.32 1936 |   +2.44 1287 |  San Diego St.
1870  Paris Lauro               =  -0.45      148  |   +0.70 1009 |   -1.14 2671 |   -2.44 1718 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Grace Sundback            =  -0.45      176  |   -0.59 2119 |   +0.14 1468 |   +1.02 1409 |  Siena
1872  Kylie Marshall            =  -0.45      210  |   -1.11 2531 |   +0.66  999 |   +5.36 1049 |  Southern Miss.
1873  Kayte-Madison Bjornstad   =  -0.45      271  |   +0.10 1467 |   -0.55 2161 |   -8.22 2203 |  Samford
1874  Aoibhe Gormley            =  -0.46      146  |   +0.05 1512 |   -0.51 2117 |   -4.19 1877 |  Boston U.
1875  Morgan Borgstadt          =  -0.46      266  |   -2.19 3054 |   +1.74  334 |   -4.36 1897 |  UIW
1876  Hannah Coons              =  -0.46      210  |   +0.59 1086 |   -1.05 2615 |  -10.85 2367 |  Oral Roberts
1877  Ofek Talker               =  -0.46      129  |   +0.33 1286 |   -0.79 2384 |   +5.64 1021 |  DePaul
1878  Laura Hauge               =  -0.46      233  |   +0.12 1453 |   -0.58 2189 |   -3.31 1799 |  St. Thomas (MN)
1879  Taliah Lee                =  -0.46      226  |   +0.00 1554 |   -0.46 2084 |  -10.62 2353 |  Lipscomb
1880  Kinley Paterson           =  -0.46      187  |   +0.27 1327 |   -0.73 2322 |   +1.17 1395 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Joya Crawford             =  -0.46      276  |   +0.38 1240 |   -0.85 2447 |   +1.87 1329 |  Cincinnati
1882  Avery Gordon              =  -0.46      215  |   +0.01 1552 |   -0.47 2094 |   +4.12 1148 |  Purdue
1883  Stacy Chovino             =  -0.47      291  |   -0.37 1926 |   -0.09 1733 |   +5.63 1023 |  New Mexico St.
1884  Skylar Durley             =  -0.47      250  |   +0.03 1532 |   -0.50 2115 |  -13.46 2529 |  Penn St.
1885  Merceius Mili             =  -0.47      105  |   -0.09 1642 |   -0.38 1996 |  -16.61 2685 |  Wyoming
1886  Skyla Tuthill             =  -0.48      360  |   -0.32 1881 |   -0.15 1785 |   -3.30 1798 |  Fla. Atlantic
1887  Logan Luebbers Palmer     =  -0.48      237  |   -0.22 1766 |   -0.26 1891 |   -8.87 2237 |  Radford
1888  Trinity Massenberg        =  -0.48      218  |   -0.11 1659 |   -0.37 1983 |   +1.86 1334 |  George Mason
1889  Alaina Dadzie             =  -0.48      122  |   +0.76  954 |   -1.24 2736 |   -2.62 1738 |  Bucknell
1890  Madison Hurta             =  -0.48      148  |   +0.73  975 |   -1.21 2712 |   -4.86 1946 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Emilie Brzoňová           =  -0.48      144  |   -0.32 1880 |   -0.16 1791 |   +0.04 1502 |  Virginia
1892  Naomi Benson              =  -0.48      136  |   -0.44 1988 |   -0.04 1660 |   +2.39 1295 |  Cincinnati
1893  Karris Allen              =  -0.48      347  |   +0.53 1134 |   -1.01 2575 |  -14.09 2559 |  Southeast Mo. St.
1894  Mason Quinn               =  -0.49      301  |   +0.59 1091 |   -1.07 2625 |   +1.20 1393 |  Boise St.
1895  Anaya Harris              =  -0.49      168  |   +0.08 1484 |   -0.57 2178 |   -2.69 1747 |  Marshall
1896  Makayla Johnson           =  -0.49      249  |   -1.39 2709 |   +0.91  787 |   +1.28 1383 |  George Mason
1897  Gianna Angiolet           =  -0.49      284  |   -0.12 1672 |   -0.37 1985 |  -12.42 2476 |  UTRGV
1898  Olivia Tredrea            =  -0.50      179  |   -0.29 1852 |   -0.20 1842 |   -2.30 1707 |  North Ala.
1899  Aina Grane Torres         =  -0.50      196  |   -1.13 2545 |   +0.63 1024 |   -6.58 2081 |  Boston U.
1900  Grecia Ferrer Leal        =  -0.50      377  |   -2.23 3063 |   +1.73  336 |   +1.70 1348 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Inés Sotelo Míguez        =  -0.50      439  |   -0.26 1808 |   -0.24 1878 |   -7.85 2178 |  Stanford
1902  Maria Sánchez Pitarch     =  -0.51      336  |   +0.03 1534 |   -0.54 2151 |   -6.39 2066 |  Canisius
1903  Mia Gaines                =  -0.51      138  |   -0.88 2351 |   +0.37 1235 |   +0.84 1425 |  Southern Ill.
1904  Shaneka Campbell          =  -0.51      116  |   +0.61 1067 |   -1.12 2659 |   +2.44 1288 |  Richmond
1905  Peyton Hill               =  -0.51      381  |   +0.80  936 |   -1.31 2769 |  -10.86 2368 |  Eastern Mich.
1906  Maya Chocano              =  -0.51      163  |   -0.63 2152 |   +0.12 1496 |   -2.24 1703 |  Arkansas St.
1907  Karis Finley              =  -0.51      215  |   -0.78 2275 |   +0.27 1338 |   -3.10 1778 |  Drake
1908  Summah Hanson             =  -0.52      195  |   -1.09 2512 |   +0.57 1075 |   +1.53 1365 |  UC Irvine
1909  Jalei Pillow              =  -0.52      321  |   +1.34  624 |   -1.87 2990 |   -5.72 2019 |  FGCU
1910  Unique Horton             =  -0.52      312  |   -0.41 1963 |   -0.11 1743 |   -2.97 1769 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Ruth Banjoko              =  -0.53      234  |   +0.19 1381 |   -0.72 2305 |  -13.07 2514 |  Ark.-Pine Bluff
1912  N'Kiyah Burge             =  -0.53      163  |   +0.04 1520 |   -0.57 2183 |   -4.69 1935 |  UIW
1913  Amelia Raidaveta          =  -0.53      104  |   -0.22 1771 |   -0.31 1929 |   -6.23 2056 |  Nevada
1914  Gracyn Gilliard           =  -0.53      162  |   -0.30 1854 |   -0.24 1875 |  -16.08 2656 |  Stanford
1915  Jasmine Davis             =  -0.53      302  |   -0.43 1977 |   -0.11 1740 |  -13.90 2551 |  Ark.-Pine Bluff
1916  Emerald Parker            =  -0.53      330  |   -0.99 2434 |   +0.46 1157 |   +7.19  889 |  Texas A&M
1917  Kendall Barnes            =  -0.53      130  |   -0.35 1910 |   -0.18 1821 |   -6.51 2076 |  Milwaukee
1918  Mary Gibbons              =  -0.53      311  |   -0.42 1970 |   -0.11 1746 |  -10.08 2315 |  Navy
1919  Taylor Derkack            =  -0.54      172  |   -0.09 1638 |   -0.45 2070 |   -1.70 1660 |  Massachusetts
1920  Ella Wickstrom            =  -0.54      238  |   -0.36 1920 |   -0.17 1812 |   -7.88 2179 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Lorena Awou               =  -0.54      128  |   +0.03 1536 |   -0.57 2186 |  +19.03  371 |  Baylor
1922  Maeva Fotsa               =  -0.54      126  |   -0.33 1883 |   -0.22 1860 |   -7.64 2160 |  Robert Morris
1923  Camille Wiley             =  -0.55      118  |   -0.94 2394 |   +0.40 1215 |  -24.17 2977 |  LIU
1924  Bolanle Yussuf            =  -0.55      109  |   -0.92 2374 |   +0.38 1230 |  +11.14  659 |  BYU
1925  Brynn Smith               =  -0.55      153  |   +0.13 1435 |   -0.68 2270 |   +5.48 1038 |  Portland
1926  Ashley Garner             =  -0.55      278  |   -0.48 2019 |   -0.07 1696 |   +0.02 1505 |  UAB
1927  Taryn Campbell            =  -0.55      288  |   +0.50 1154 |   -1.05 2614 |  -12.88 2503 |  Central Conn. St.
1928  Grace Carstensen          =  -0.55      122  |   -1.48 2754 |   +0.93  761 |   -8.02 2187 |  Fla. Atlantic
1929  Olivia McGhee             =  -0.55      189  |   -0.47 2014 |   -0.08 1711 |   +4.10 1149 |  Virginia
1930  Raven Sims                =  -0.55      232  |   +1.18  706 |   -1.73 2937 |  -13.42 2528 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Grace Koepke              =  -0.55      170  |   -0.73 2231 |   +0.18 1437 |  -11.56 2429 |  American
1932  Taylah Murtagh            =  -0.55      255  |   -0.80 2290 |   +0.25 1358 |   -7.24 2127 |  Manhattan
1933  Kate Schat                =  -0.55      228  |   +0.33 1282 |   -0.88 2479 |   -2.99 1770 |  Santa Clara
1934  Brooke Murrell            =  -0.56      298  |   -0.47 2009 |   -0.09 1726 |   -9.97 2301 |  Denver
1935  Laura Molnárová           =  -0.56      122  |   +0.17 1393 |   -0.73 2317 |  -18.56 2767 |  LIU
1936  Destinee Salgado          =  -0.56      142  |   +0.10 1469 |   -0.65 2254 |   -1.75 1665 |  Charlotte
1937  Avery Cooper              =  -0.56      124  |   +0.21 1373 |   -0.77 2361 |   -5.59 2006 |  Creighton
1938  Keelie O'Hollaren         =  -0.56      383  |   -0.52 2052 |   -0.04 1669 |   -0.58 1558 |  Air Force
1939  Abbey Vallance            =  -0.56      193  |   -2.33 3088 |   +1.77  319 |   -4.47 1911 |  St. Thomas (MN)
1940  Malvina Haziri            =  -0.56      237  |   -0.31 1871 |   -0.25 1882 |   -5.98 2035 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Inieye Oruh               =  -0.56      180  |   -1.53 2770 |   +0.97  744 |   +0.30 1478 |  Seton Hall
1942  Maiesha Washington        =  -0.57      216  |   -1.79 2912 |   +1.22  566 |   +0.19 1491 |  Missouri St.
1943  Diamond Hunter            =  -0.57      114  |   -1.21 2600 |   +0.64 1014 |  -31.56 3120 |  Southern U.
1944  Nevaeh Scott              =  -0.57      361  |   -0.27 1820 |   -0.30 1927 |   -8.99 2244 |  ULM
1945  Akilah Shelton            =  -0.57      281  |   -1.46 2739 |   +0.89  807 |   -2.61 1737 |  Bethune-Cookman
1946  Crystal Hardy             =  -0.58      121  |   -1.31 2658 |   +0.73  945 |   -8.96 2240 |  N.C. A&T
1947  Anna Stromberg            =  -0.58      196  |   -0.35 1912 |   -0.22 1863 |   -9.97 2300 |  NIU
1948  Promise Njoku             =  -0.58      154  |   -1.63 2814 |   +1.05  684 |   +5.56 1029 |  UNCW
1949  Erin Sellers              =  -0.59      158  |   -0.40 1946 |   -0.19 1827 |   -4.67 1933 |  Seattle U
1950  Tessa Towers              =  -0.59      291  |   +0.33 1276 |   -0.92 2512 |   -6.95 2105 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Shaena Brew               =  -0.59      323  |   +0.56 1114 |   -1.15 2674 |   -9.87 2292 |  Akron
1952  NiYonna Asbelle           =  -0.59      351  |   -0.53 2061 |   -0.06 1695 |  -13.62 2535 |  UNC Asheville
1953  Mallory McQuietor         =  -0.59      286  |   +0.42 1208 |   -1.01 2577 |   -9.84 2291 |  Denver
1954  Sydnie Rodriguez          =  -0.59      306  |   -0.22 1768 |   -0.37 1978 |   -7.63 2156 |  San Jose St.
1955  Hope Counts               =  -0.59      257  |   -0.05 1609 |   -0.54 2150 |  -11.08 2394 |  Lipscomb
1956  Zaniyah Williams          =  -0.59      107  |   -0.38 1933 |   -0.22 1856 |   -1.97 1680 |  Auburn
1957  Indya Davis               =  -0.60      276  |   -1.18 2577 |   +0.58 1054 |  -19.58 2822 |  Central Mich.
1958  SAMIAH.PUCKETT            =  -0.60      100  |   -0.43 1983 |   -0.16 1798 |  -10.67 2355 |  South Carolina St.
1959  Kyraha Parnell            =  -0.60      138  |   -0.04 1592 |   -0.56 2176 |   +4.36 1129 |  Furman
1960  Brianna Byars             =  -0.60      540  |   +0.26 1331 |   -0.86 2463 |   +1.82 1337 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Liv Collins               =  -0.60      124  |   -0.41 1952 |   -0.20 1832 |  -17.04 2709 |  Portland St.
1962  Chloe Vasquez             =  -0.61      409  |   -0.71 2214 |   +0.10 1519 |   +0.47 1461 |  Iona
1963  Ashlynn Chlarson          =  -0.61      166  |   -0.47 2012 |   -0.14 1772 |   +1.22 1389 |  Grand Canyon
1964  Grace Foster              =  -0.61      261  |   +0.10 1463 |   -0.71 2296 |   +1.85 1335 |  Boise St.
1965  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.30 1860 |   -0.31 1935 |   +7.83  857 |  Idaho
1966  Sophie Lentfer            =  -0.61      236  |   -0.88 2350 |   +0.27 1337 |   -3.32 1801 |  UC Davis
1967  Nina Horvath              =  -0.61      156  |   -1.03 2464 |   +0.41 1194 |   -4.63 1927 |  East Texas A&M
1968  Rachel Kaus               =  -0.61      295  |   -0.23 1773 |   -0.39 2004 |   -6.47 2072 |  Cornell
1969  Zanai Barnett-Gay         =  -0.62      333  |   -0.16 1712 |   -0.47 2087 |   -5.96 2033 |  Navy
1970  Breaunna Ward             =  -0.62      156  |   -1.34 2675 |   +0.72  952 |   -1.19 1615 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Amaya Williams            =  -0.62      187  |   -0.06 1615 |   -0.56 2172 |   -2.78 1751 |  UT Arlington
1972  A'Maya Holton             =  -0.62      252  |   -0.23 1781 |   -0.39 2009 |   -6.56 2080 |  UIW
1973  Harisa Mehmedovic         =  -0.62       99  |   -1.00 2437 |   +0.37 1237 |  -16.16 2664 |  UC Riverside
1974  MG Talle                  =  -0.63      333  |   -0.42 1973 |   -0.20 1843 |   +4.48 1121 |  Dayton
1975  Aiyanna Culver            =  -0.63      119  |   +0.33 1278 |   -0.96 2541 |   -7.42 2137 |  ULM
1976  Stephany Goncalves        =  -0.63      221  |   -0.67 2183 |   +0.04 1586 |   -6.49 2074 |  Tarleton St.
1977  Jade Rucker               =  -0.63      237  |   -1.75 2895 |   +1.12  642 |   +0.25 1483 |  Austin Peay
1978  Juju Leroux               =  -0.63      322  |   -0.26 1809 |   -0.37 1986 |   -3.34 1804 |  Fla. Atlantic
1979  Carla Viegas              =  -0.63      403  |   +0.23 1362 |   -0.86 2460 |   +1.69 1350 |  Duquesne
1980  Katka Sediva              =  -0.64      147  |   -0.69 2200 |   +0.05 1574 |   +2.08 1314 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Nia Chima                 =  -0.64      286  |   -0.68 2192 |   +0.04 1587 |   -0.72 1572 |  UMass Lowell
1982  Amaya Harris              =  -0.65      354  |   -0.52 2058 |   -0.13 1764 |  -15.50 2635 |  N.C. Central
1983  Kennedy Hall              =  -0.65      146  |   -0.00 1556 |   -0.65 2248 |   -3.93 1852 |  Hampton
1984  Aina Perez Mesquida       =  -0.65      245  |   -0.98 2420 |   +0.33 1275 |   +0.31 1477 |  Rider
1985  Lola Bond                 =  -0.65      104  |   +0.07 1490 |   -0.72 2299 |   -4.23 1882 |  Western Ky.
1986  Gwendlyn McGrew           =  -0.65      309  |   +0.56 1119 |   -1.21 2708 |   -3.44 1814 |  UIW
1987  Jada Mills                =  -0.66      157  |   -0.96 2408 |   +0.30 1298 |  -16.52 2677 |  Saint Peter's
1988  Yves Cox                  =  -0.66      152  |   -0.24 1789 |   -0.41 2035 |   -9.07 2248 |  N.C. A&T
1989  MADDIE.LEACH              =  -0.66      198  |   -0.13 1688 |   -0.53 2141 |   +6.74  935 |  James Madison
1990  Madison Williams          =  -0.66      193  |   +0.43 1200 |   -1.09 2634 |   -4.69 1936 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sidney Quinn              =  -0.66      104  |   -0.50 2030 |   -0.17 1800 |  -10.95 2381 |  Navy
1992  Kenleigh Woods            =  -0.67      311  |   -0.66 2177 |   -0.01 1630 |   -0.65 1566 |  Eastern Ky.
1993  Preslee Hartsock          =  -0.67      292  |   -0.14 1694 |   -0.53 2148 |  -11.05 2391 |  Oral Roberts
1994  Silvia Gonzalez           =  -0.67      334  |   -0.09 1640 |   -0.58 2193 |   -0.79 1580 |  Cleveland St.
1995  Hayden Hearst             =  -0.68      126  |   +0.29 1309 |   -0.97 2546 |  +10.76  682 |  Texas St.
1996  Fatima Ibrahim            =  -0.68      143  |   +0.15 1413 |   -0.83 2429 |   +4.88 1094 |  Dayton
1997  Liv Yergensen             =  -0.68      221  |   -1.49 2755 |   +0.80  877 |   -4.07 1862 |  Pacific
1998  Jelena Savic              =  -0.68      213  |   -0.92 2371 |   +0.23 1372 |   +3.08 1233 |  Sacramento St.
1999  Fernanda Ovalle           =  -0.68      347  |   -0.26 1807 |   -0.42 2044 |  -10.61 2351 |  Eastern Mich.
2000  Delaney Arredondo         =  -0.69      165  |   -0.96 2409 |   +0.27 1329 |   -7.49 2141 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  MD Ntambue                =  -0.69      408  |   -1.41 2716 |   +0.72  950 |   -8.43 2214 |  Loyola Chicago
2002  Mia Gestosani             =  -0.69      337  |   -1.41 2717 |   +0.72  953 |   +3.60 1193 |  NJIT
2003  Anja Djukic               =  -0.70      265  |   -0.68 2188 |   -0.02 1640 |   -5.58 2005 |  Coastal Carolina
2004  Sierra Carson             =  -0.70      170  |   -1.19 2588 |   +0.49 1129 |   -1.37 1628 |  Dartmouth
2005  Denver Carlton            =  -0.70      210  |   -0.59 2116 |   -0.11 1742 |   +0.66 1446 |  William & Mary
2006  Cristina Jones            =  -0.70      390  |   +0.52 1136 |   -1.23 2723 |   -0.52 1551 |  Seattle U
2007  Marley Long               =  -0.70      183  |   -0.33 1885 |   -0.38 1995 |   -1.12 1608 |  William & Mary
2008  Ava Marr                  =  -0.70      295  |   +0.04 1523 |   -0.74 2333 |   +9.95  722 |  Fresno St.
2009  Chloe Chard Peloquin      =  -0.71      142  |   -0.61 2134 |   -0.10 1735 |  -19.84 2835 |  UT Martin
2010  Grace O'Gara              =  -0.71      422  |   +0.53 1132 |   -1.24 2728 |   -0.03 1510 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Micaela Carter            =  -0.72      423  |   +0.46 1175 |   -1.18 2696 |   -8.49 2217 |  Kansas City
2012  Idaysia Mercer            =  -0.72      226  |   -0.47 2005 |   -0.26 1888 |   -6.28 2060 |  Longwood
2013  Kam'Ren Rhodes            =  -0.72      144  |   +0.23 1356 |   -0.95 2531 |  -11.00 2390 |  Akron
2014  Ryiah Wilson              =  -0.72      199  |   -1.57 2788 |   +0.85  839 |   -8.00 2185 |  Winthrop
2015  MELONEY.THAMES            =  -0.72      324  |   -0.32 1872 |   -0.41 2026 |   +3.63 1191 |  Southern Miss.
2016  Brooklin Dailey           =  -0.72      347  |   -0.68 2191 |   -0.04 1671 |   -3.26 1794 |  Drake
2017  Mylea Monahan             =  -0.73      377  |   -0.99 2432 |   +0.27 1339 |   -3.69 1830 |  Drake
2018  Mya Zaccagnini            =  -0.73      203  |   +0.67 1031 |   -1.39 2804 |   -5.05 1962 |  Iona
2019  Saniya Jackson            =  -0.73      340  |   +1.44  571 |   -2.17 3065 |   -8.06 2194 |  Troy
2020  D'Asia Thomas-Harris      =  -0.73      257  |   -0.89 2357 |   +0.15 1458 |   +6.27  972 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Maeve McErlane            =  -0.74      111  |   -0.99 2433 |   +0.26 1347 |   +5.82 1009 |  Colorado
2022  Anika Hyland              =  -0.74      158  |   -1.11 2532 |   +0.37 1233 |   -8.02 2186 |  SFA
2023  Milagros Morell           =  -0.74      243  |   +0.07 1488 |   -0.81 2401 |  -10.90 2373 |  Oakland
2024  Yaiza Paredes Diaz        =  -0.74      152  |   -1.11 2536 |   +0.37 1234 |   +3.58 1196 |  Southern Ill.
2025  Amaya Lacy                =  -0.74      103  |   -0.80 2289 |   +0.06 1563 |   -5.37 1993 |  Wichita St.
2026  Mirembe Twehamye Montanan =  -0.74      303  |   +0.75  965 |   -1.49 2853 |  -14.37 2571 |  Utah St.
2027  Keandra Koorits           =  -0.74      201  |   +0.06 1496 |   -0.81 2396 |   +0.58 1453 |  Pepperdine
2028  Miya Giles-Jones          =  -0.74      215  |   -0.71 2215 |   -0.04 1659 |  -13.72 2541 |  Florida A&M
2029  Layla Gold                =  -0.75      258  |   -0.77 2272 |   +0.03 1595 |  -12.78 2499 |  Oakland
2030  Aniya Hubbard             =  -0.75      364  |   -0.12 1674 |   -0.63 2231 |   -7.24 2125 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jocelyn Tate              =  -0.75      222  |   -1.03 2469 |   +0.28 1317 |  -29.75 3102 |  Southern U.
2032  Da'Brya Clark             =  -0.75      235  |   -0.71 2221 |   -0.04 1661 |   -2.47 1724 |  Charlotte
2033  Mahaila Harrison          =  -0.76      359  |   -0.08 1628 |   -0.68 2271 |   -7.60 2154 |  Nevada
2034  Audrey Shindelar          =  -0.76      263  |   +0.52 1139 |   -1.28 2753 |   -5.17 1971 |  South Dakota St.
2035  Callie Levin              =  -0.76      348  |   +0.90  855 |   -1.66 2913 |  -10.81 2358 |  UNI
2036  Leyla Minor               =  -0.76      253  |   -0.56 2092 |   -0.20 1831 |   -4.56 1921 |  UNC Greensboro
2037  Denver Anderson           =  -0.76      271  |   -0.59 2112 |   -0.18 1820 |   -5.02 1957 |  Southern Utah
2038  Gabriella Morales         =  -0.77      120  |   -0.35 1907 |   -0.41 2034 |  -10.36 2340 |  Jacksonville St.
2039  Tiarna Chambers-Desmond   =  -0.77      159  |   -0.71 2216 |   -0.06 1692 |   -5.34 1990 |  UNC Greensboro
2040  Antil Snoddy              =  -0.77      198  |   +0.08 1481 |   -0.85 2443 |   +1.56 1363 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Maxine Sutisna            =  -0.77      126  |   -0.07 1623 |   -0.70 2288 |   -4.72 1939 |  Cal St. Fullerton
2042  Cire Worley               =  -0.77      390  |   -0.66 2173 |   -0.11 1749 |  -16.13 2659 |  Norfolk St.
2043  Chanel Ndi                =  -0.77      133  |   -0.42 1964 |   -0.36 1968 |   -9.08 2251 |  Col. of Charleston
2044  Braylee Winfrey           =  -0.78      301  |   +0.05 1514 |   -0.83 2421 |   -6.13 2051 |  SFA
2045  Elizaveta Filchagina      =  -0.78      120  |   -0.32 1877 |   -0.46 2080 |   -9.33 2268 |  Washington St.
2046  Ava Thomas                =  -0.78      244  |   +0.09 1473 |   -0.88 2471 |   -7.28 2130 |  Quinnipiac
2047  Amiyah Donaldson          =  -0.78      161  |   -1.79 2910 |   +1.00  715 |   -3.98 1857 |  Hampton
2048  Mallory Heise             =  -0.79      105  |   -1.94 2973 |   +1.16  605 |   -4.65 1929 |  St. Bonaventure
2049  Laila Tull                =  -0.79      177  |   -0.82 2309 |   +0.03 1590 |  -17.35 2719 |  Gardner-Webb
2050  Xai Whitfield             =  -0.79      325  |   -0.25 1798 |   -0.53 2147 |   -2.95 1767 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Cristina Sánchez Cerqueir =  -0.79      261  |   -1.93 2966 |   +1.14  622 |   -9.92 2298 |  San Jose St.
2052  Jordyn Dyer               =  -0.79      298  |   -0.39 1938 |   -0.40 2024 |   -4.47 1912 |  Pacific
2053  Mearah Whitehead          =  -0.79      343  |   +0.34 1269 |   -1.14 2666 |   -9.08 2250 |  Wofford
2054  Denika Lightbourne        =  -0.79      342  |   -0.02 1576 |   -0.78 2368 |   -5.30 1985 |  FGCU
2055  Maddie Fitzpatrick        =  -0.80      414  |   -0.68 2193 |   -0.11 1750 |   -8.94 2238 |  Maine
2056  Ineivi Plata              =  -0.80      209  |   -0.25 1800 |   -0.54 2156 |  -17.70 2730 |  Saint Peter's
2057  Jenna Hopp                =  -0.80      197  |   -0.29 1849 |   -0.51 2126 |   -0.67 1569 |  South Dakota
2058  Madison Austin            =  -0.81      146  |   +0.19 1384 |   -1.00 2568 |   +2.46 1286 |  Illinois St.
2059  Sa'lah Hemingway          =  -0.81      281  |   +0.04 1521 |   -0.85 2449 |   -5.30 1986 |  Howard
2060  Kenaya Klintman           =  -0.81      352  |   -0.50 2038 |   -0.31 1930 |  -12.82 2501 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Camille Nesmith           =  -0.81      162  |   -1.10 2524 |   +0.29 1310 |   +4.74 1103 |  SMU
2062  Karma Wynn                =  -0.81      236  |   -0.43 1978 |   -0.38 2002 |  -12.41 2475 |  Northwestern St.
2063  Jorynn Ross               =  -0.81      141  |   -0.42 1967 |   -0.39 2013 |   +2.66 1271 |  Houston
2064  Drew Alexander            =  -0.82      113  |   -0.15 1708 |   -0.67 2265 |  -12.75 2496 |  N.C. A&T
2065  Zeynep Ozel               =  -0.83      350  |   -0.25 1792 |   -0.58 2191 |   -3.88 1847 |  Dartmouth
2066  Mia Davis                 =  -0.83      300  |   +0.34 1275 |   -1.16 2682 |   -8.27 2204 |  Old Dominion
2067  Eunicia Salgado           =  -0.83      358  |   -0.12 1671 |   -0.72 2297 |   +1.15 1398 |  Boston College
2068  Tyja Beans                =  -0.83      149  |   +0.12 1448 |   -0.95 2532 |   -9.21 2258 |  Col. of Charleston
2069  Sa'Mahn Johnson           =  -0.84      296  |   -0.12 1668 |   -0.72 2302 |   -8.60 2223 |  NIU
2070  Dylan Philip              =  -0.84      149  |   -0.89 2360 |   +0.05 1569 |   -7.55 2147 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Kennedi Alexander         =  -0.84      293  |   +0.07 1487 |   -0.91 2510 |   -5.02 1959 |  Lamar University
2072  Sophia Pearl              =  -0.84      365  |   +0.17 1397 |   -1.01 2586 |   +5.58 1027 |  Furman
2073  Janna Vogelaar            =  -0.85      310  |   -0.27 1823 |   -0.57 2187 |   -6.04 2044 |  Col. of Charleston
2074  Lori Zlatoper             =  -0.85      102  |   -1.18 2581 |   +0.34 1268 |  -16.78 2691 |  A&M-Corpus Christi
2075  ReRe Jennings             =  -0.85      104  |   -0.06 1617 |   -0.79 2378 |   -7.43 2140 |  Ohio
2076  Autumn McCall             =  -0.85      224  |   -0.85 2329 |   -0.01 1629 |   -5.16 1970 |  St. Thomas (MN)
2077  Shakirah Edwards          =  -0.85      302  |   -1.10 2526 |   +0.25 1357 |   -8.06 2195 |  Troy
2078  Finley van Bree           =  -0.86      168  |   -0.83 2321 |   -0.03 1650 |   +0.45 1464 |  Western Caro.
2079  Carla Ramirez             =  -0.86      374  |   -1.30 2651 |   +0.44 1168 |  -10.02 2306 |  New Haven
2080  Christina Liggio          =  -0.86      168  |   -1.12 2540 |   +0.26 1346 |   -8.28 2205 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Valencia Fontenelle-Posso =  -0.87      252  |   -0.60 2123 |   -0.27 1901 |  -13.56 2531 |  McNeese
2082  Mame Kane                 =  -0.87      163  |   -1.11 2537 |   +0.24 1362 |  -28.15 3081 |  Texas Southern
2083  Ari Turla                 =  -0.87      104  |   +0.09 1474 |   -0.96 2542 |  -11.12 2399 |  FGCU
2084  April Edwards             =  -0.87      222  |   -0.57 2097 |   -0.31 1928 |   -4.26 1885 |  Howard
2085  Faith Carson              =  -0.87      100  |   -0.83 2324 |   -0.04 1662 |   -6.53 2078 |  UT Arlington
2086  Parris Parham             =  -0.87      365  |   -0.83 2315 |   -0.05 1676 |   -0.15 1513 |  West Ga.
2087  Kourtney Grossman         =  -0.88      284  |   -0.84 2325 |   -0.04 1670 |   +4.61 1109 |  Eastern Wash.
2088  Somah Kamara              =  -0.88      386  |   -0.50 2036 |   -0.38 1994 |  -13.37 2527 |  Tennessee St.
2089  Aidan Langley             =  -0.88      244  |   -0.79 2284 |   -0.09 1727 |   -7.37 2134 |  Loyola Maryland
2090  Abigail Holtman           =  -0.88      320  |   -0.82 2304 |   -0.07 1701 |   -0.81 1582 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Anaya Karriem             =  -0.88      184  |   -0.76 2259 |   -0.12 1758 |   -9.55 2280 |  N.C. A&T
2092  Carol Silva               =  -0.89      298  |   -0.35 1904 |   -0.54 2149 |   -2.32 1712 |  Bowling Green
2093  Alex Brown                =  -0.89      160  |   -1.10 2522 |   +0.21 1398 |   -2.12 1694 |  Stony Brook
2094  Amani Williams            =  -0.89      118  |   -1.02 2455 |   +0.13 1490 |  -14.14 2562 |  ULM
2095  Skyler Walker             =  -0.89      191  |   -1.12 2542 |   +0.23 1378 |  -20.13 2842 |  Stonehill
2096  Nikola Zdenkova           =  -0.89      129  |   -0.16 1719 |   -0.73 2321 |  -16.97 2704 |  Saint Peter's
2097  Cristina Osazuwa          =  -0.89      174  |   -0.66 2176 |   -0.24 1877 |   +4.96 1087 |  Kansas St.
2098  Monajah Ford              =  -0.89      433  |   -1.74 2891 |   +0.85  838 |   -6.91 2100 |  South Carolina St.
2099  Johlana Tatum             =  -0.90      166  |   -1.31 2652 |   +0.41 1202 |  -20.17 2845 |  Grambling
2100  Rania Curry               =  -0.90      161  |   -0.53 2064 |   -0.37 1991 |   -9.78 2288 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Gabby Scott               =  -0.90      124  |   +0.40 1227 |   -1.30 2767 |   -4.45 1907 |  UMBC
2102  Carolina Williams         =  -0.90      268  |   -1.19 2590 |   +0.29 1311 |   +2.88 1246 |  New Hampshire
2103  Mariyah Brown             =  -0.91      120  |   -0.07 1621 |   -0.83 2432 |  -17.04 2708 |  Jacksonville
2104  Mya Hamilton              =  -0.91      193  |   -0.30 1855 |   -0.61 2213 |   -7.59 2151 |  Winthrop
2105  Nuria Ausaverri           =  -0.91      114  |   -0.32 1875 |   -0.59 2195 |   -0.27 1527 |  Boston College
2106  Esther Kursite            =  -0.91      217  |   -0.89 2354 |   -0.02 1646 |  -14.50 2582 |  South Alabama
2107  Daria Shishkina           =  -0.91      379  |   -0.74 2239 |   -0.17 1803 |   -4.18 1874 |  UAlbany
2108  Gianna Nichols            =  -0.92      360  |   +0.11 1458 |   -1.02 2595 |  -14.69 2598 |  Le Moyne
2109  Ava Markowski             =  -0.92      283  |   -0.05 1604 |   -0.87 2466 |  -11.80 2445 |  Omaha
2110  Emilie Beggs              =  -0.92      100  |   +0.38 1243 |   -1.30 2765 |   +0.41 1469 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Trinity Vance             =  -0.92      271  |   +0.24 1352 |   -1.16 2681 |   -6.33 2063 |  Old Dominion
2112  Kyra Perkins              =  -0.92      268  |   +0.31 1297 |   -1.23 2726 |   -1.65 1653 |  Ga. Southern
2113  Emma Bryant               =  -0.92      118  |   -2.07 3019 |   +1.15  615 |   -4.58 1924 |  Idaho St.
2114  Jamiria Jones             =  -0.92      314  |   -1.11 2529 |   +0.19 1429 |   -2.04 1687 |  Ga. Southern
2115  Grace O'Sullivan          =  -0.92      318  |   +0.38 1248 |   -1.30 2766 |   +1.63 1352 |  Princeton
2116  Zoe Richardson            =  -0.92      149  |   -1.70 2859 |   +0.77  913 |   -3.64 1827 |  USC Upstate
2117  Lilah Turnbull            =  -0.93      226  |   -1.90 2952 |   +0.97  741 |  -21.41 2883 |  Central Mich.
2118  Leah West                 =  -0.93      102  |   +0.57 1100 |   -1.50 2856 |  -16.90 2698 |  Belmont
2119  Trinity Jones             =  -0.93      147  |   -0.04 1591 |   -0.89 2489 |   -2.89 1765 |  Cornell
2120  Danielle Bennett          =  -0.93      158  |   -0.50 2037 |   -0.43 2055 |   -4.18 1873 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Samari Bankhead           =  -0.93      279  |   +1.67  466 |   -2.60 3148 |   -2.47 1722 |  Seton Hall
2122  Mackenzie Blackford       =  -0.94      316  |   -0.55 2083 |   -0.39 2007 |   -3.78 1838 |  Robert Morris
2123  Jaidyn Elam               =  -0.94      122  |   -0.94 2392 |   -0.01 1627 |   -4.56 1920 |  Arkansas St.
2124  KP Parr                   =  -0.94       99  |   -0.39 1943 |   -0.55 2164 |  -31.32 3118 |  Northwestern St.
2125  Mya Moore                 =  -0.95      164  |   -0.95 2402 |   -0.00 1621 |   -3.62 1825 |  Xavier
2126  Alexis Riggs              =  -0.95      140  |   -0.70 2204 |   -0.25 1886 |   -4.46 1910 |  VCU
2127  Olivia DiFranco           =  -0.95      100  |   -2.33 3085 |   +1.38  479 |   -5.80 2025 |  St. Bonaventure
2128  Celaine Ricco             =  -0.95      127  |   -1.01 2444 |   +0.06 1566 |   +8.57  807 |  Syracuse
2129  Natalia Hall-Rosa         =  -0.96      111  |   +0.26 1333 |   -1.22 2722 |   -2.89 1764 |  Boston College
2130  Lilly Thomas              =  -0.96      299  |   +1.35  618 |   -2.32 3107 |   -8.84 2235 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Nora Arozena              =  -0.96      129  |   -0.95 2406 |   -0.01 1631 |   -3.90 1848 |  Boston College
2132  Sira Diarra               =  -0.96      104  |   -1.01 2442 |   +0.04 1584 |   -6.02 2040 |  Robert Morris
2133  Jayleen Jones             =  -0.96      304  |   +0.10 1468 |   -1.06 2622 |  -19.28 2808 |  Coppin St.
2134  Petra Bozan               =  -0.97      351  |   +0.05 1513 |   -1.01 2589 |  -14.53 2583 |  Penn St.
2135  Camryn O'Neil             =  -0.97      225  |   -0.68 2190 |   -0.29 1917 |  -15.24 2621 |  Jackson St.
2136  Taylor Smith              =  -0.97      324  |   -0.14 1699 |   -0.83 2419 |   -2.00 1683 |  Gonzaga
2137  Angelina Pelayo           =  -0.97      170  |   -0.64 2156 |   -0.34 1950 |  -11.24 2409 |  Wofford
2138  Fantasia James            =  -0.98      217  |   -1.23 2615 |   +0.25 1350 |   -3.02 1773 |  FIU
2139  Maria Serrano             =  -0.98      225  |   -1.38 2699 |   +0.40 1212 |  -22.39 2920 |  Evansville
2140  Peyton Bradley            =  -0.98      303  |   +0.50 1158 |   -1.47 2847 |   -0.65 1567 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Taylor Ross               =  -0.99      207  |   +0.29 1313 |   -1.27 2752 |   -7.51 2145 |  UTSA
2142  Victoria Rivera           =  -0.99      212  |   -1.40 2712 |   +0.41 1199 |  -10.95 2382 |  Pacific
2143  Jovana Spasovski          =  -0.99      179  |   -0.93 2388 |   -0.06 1687 |   -9.24 2260 |  Tarleton St.
2144  Christa Ramos             =  -0.99      101  |   -0.74 2241 |   -0.25 1881 |  -17.76 2733 |  Central Conn. St.
2145  Maleyni Tolliver          =  -0.99      214  |   -0.53 2065 |   -0.46 2081 |  -11.69 2436 |  San Jose St.
2146  Dagny Slomack             =  -0.99      192  |   -0.31 1870 |   -0.68 2268 |   +2.83 1254 |  UMBC
2147  Karissa Antoine           =  -0.99      274  |   -0.51 2048 |   -0.48 2097 |   +0.44 1467 |  Siena
2148  Ella Corry                =  -0.99      319  |   +0.13 1438 |   -1.12 2657 |   -9.05 2246 |  Buffalo
2149  Carly Sweazie             =  -0.99      119  |   -0.54 2075 |   -0.45 2074 |   -2.85 1761 |  NJIT
2150  Kennedy Lee               =  -0.99      214  |   -1.27 2638 |   +0.27 1327 |   -0.52 1550 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Khloe Lemon               =  -0.99      279  |   -0.61 2136 |   -0.38 2000 |   +2.67 1270 |  High Point
2152  Brooklyn Vaughn           =  -1.00      365  |   +0.12 1444 |   -1.12 2655 |   -8.34 2210 |  Loyola Chicago
2153  Justine Henry             =  -1.00      409  |   -0.10 1655 |   -0.89 2488 |   -6.46 2071 |  Marist
2154  Genevive Wedemeyer        =  -1.00      261  |   -0.62 2144 |   -0.38 1993 |   +2.82 1257 |  Bryant
2155  Nevaeh Wingate            =  -1.00      211  |   -2.30 3080 |   +1.30  526 |  -11.88 2448 |  NIU
2156  Jalyn Brown               =  -1.01      253  |   +0.72  983 |   -1.73 2940 |   -2.60 1733 |  UT Arlington
2157  Madison Bob               =  -1.01      255  |   -0.05 1602 |   -0.96 2538 |   +0.35 1471 |  George Mason
2158  Talasia Thomas            =  -1.01      186  |   -0.88 2349 |   -0.13 1767 |  -10.45 2344 |  Kansas City
2159  Madyson Elliott           =  -1.01      191  |   -0.18 1741 |   -0.83 2431 |  -11.53 2426 |  Kennesaw St.
2160  Mya Jones                 =  -1.01      231  |   +0.02 1542 |   -1.03 2606 |   -1.44 1633 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Ta'Niyah Davis            =  -1.02      152  |   +0.06 1503 |   -1.08 2628 |   -7.15 2118 |  Arkansas St.
2162  Ali'a Matavao             =  -1.02      128  |   -1.84 2933 |   +0.82  863 |   -3.67 1829 |  LMU (CA)
2163  T'yana Todd               =  -1.02      299  |   +0.25 1346 |   -1.26 2749 |   +0.72 1437 |  Grand Canyon
2164  Taryn Bond                =  -1.02      172  |   -1.17 2568 |   +0.15 1463 |  -11.15 2401 |  Hawaii
2165  Dylan Swindle             =  -1.02      325  |   +0.30 1301 |   -1.32 2776 |   -4.42 1903 |  Cal St. Fullerton
2166  Gentry Baldwin            =  -1.02      417  |   -0.00 1558 |   -1.02 2591 |  -12.67 2492 |  Oral Roberts
2167  Maria Anais Rodriguez     =  -1.02      274  |   -1.22 2612 |   +0.20 1407 |   -2.88 1763 |  Xavier
2168  Peyton Hoblock            =  -1.02      187  |   -1.02 2460 |   +0.00 1617 |   -5.33 1988 |  Dartmouth
2169  LAKIARA ALEXANDER         =  -1.02      327  |   -0.01 1568 |   -1.01 2580 |  -13.69 2537 |  Tennessee St.
2170  Cam Ward                  =  -1.03      279  |   +0.53 1129 |   -1.56 2878 |   -7.58 2150 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Makenzie Luehring         =  -1.03      336  |   -0.16 1718 |   -0.87 2465 |  -12.13 2464 |  Oakland
2172  Asianae Nicholson         =  -1.03      207  |   -1.10 2516 |   +0.06 1559 |  -23.55 2953 |  Alabama A&M
2173  Reese Downey              =  -1.04      419  |   -2.06 3015 |   +1.02  694 |   -9.18 2256 |  FDU
2174  Kennedy Herrig            =  -1.04      137  |   -0.09 1635 |   -0.96 2534 |  -12.88 2504 |  Western Ill.
2175  Ema Karim                 =  -1.05      269  |   -0.18 1742 |   -0.87 2464 |   -0.15 1515 |  Hofstra
2176  Ava Renninger             =  -1.05      124  |   +0.70 1010 |   -1.74 2944 |   -5.71 2016 |  Towson
2177  Kaylani Polk              =  -1.05      195  |   -0.25 1793 |   -0.80 2391 |  -15.98 2649 |  UC Riverside
2178  Tatiana Collazo           =  -1.05      186  |   -1.68 2846 |   +0.63 1026 |   -4.78 1942 |  UTEP
2179  Hildur Gunnsteinsdóttir   =  -1.05      258  |   -0.44 1987 |   -0.61 2211 |   -6.90 2099 |  Boston U.
2180  Jade Crook                =  -1.05      239  |   -0.32 1878 |   -0.73 2316 |   +6.66  941 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Tegan Young               =  -1.05      180  |   -0.86 2336 |   -0.20 1833 |   -7.78 2170 |  UC Davis
2182  Eve Blagrove              =  -1.05      237  |   -0.30 1858 |   -0.76 2349 |  -10.87 2369 |  San Jose St.
2183  Makayla Roberson          =  -1.06      310  |   +0.05 1516 |   -1.10 2647 |   -9.29 2266 |  Samford
2184  Aaryn Battle              =  -1.06      279  |   -1.71 2876 |   +0.66 1001 |   -6.42 2070 |  Hampton
2185  Jazlyn Powell             =  -1.06      147  |   -0.69 2199 |   -0.37 1987 |  -12.11 2462 |  Lindenwood
2186  Joi Williams              =  -1.06      381  |   -0.16 1723 |   -0.90 2490 |   -6.48 2073 |  App State
2187  Zoey Rixter               =  -1.06      231  |   -1.31 2667 |   +0.25 1352 |   -6.08 2048 |  Hampton
2188  Jesstynie Scott           =  -1.06      308  |   -0.86 2337 |   -0.20 1844 |   -7.23 2124 |  Longwood
2189  Kayla Washington          =  -1.06      142  |   +0.44 1194 |   -1.50 2858 |  -12.33 2472 |  Longwood
2190  Helena Keane              =  -1.06      142  |   -1.06 2493 |   +0.00 1616 |   -0.20 1523 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Lisa Thompson             =  -1.07      212  |   -0.28 1835 |   -0.79 2382 |  -16.52 2676 |  Utah St.
2192  Ella Kreuzer              =  -1.07      254  |   -0.18 1740 |   -0.89 2483 |   -5.95 2032 |  Bucknell
2193  Karis Thomas              =  -1.07      296  |   -0.36 1915 |   -0.71 2295 |   -2.66 1743 |  Purdue Fort Wayne
2194  Aminata Sowe              =  -1.08      346  |   -0.59 2121 |   -0.48 2104 |   -4.46 1909 |  Louisiana
2195  Anilys Rolon              =  -1.08      245  |   -0.83 2318 |   -0.25 1884 |   -7.07 2111 |  Col. of Charleston
2196  Sanyiah Littlejohn        =  -1.08      142  |   -0.28 1836 |   -0.80 2390 |  -11.27 2412 |  Delaware
2197  Jasmine Mckay             =  -1.08      280  |   -0.77 2261 |   -0.31 1933 |  -12.98 2508 |  New Haven
2198  Lexi Carnegie             =  -1.08      195  |   -0.18 1746 |   -0.90 2491 |   +2.02 1320 |  Monmouth
2199  Vanessa Sepulveda         =  -1.08      186  |   -0.93 2384 |   -0.15 1783 |  -12.92 2507 |  Old Dominion
2200  Justus Fitzgerald         =  -1.08      124  |   -1.10 2518 |   +0.02 1603 |   -9.28 2264 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Jakyra Jackson            =  -1.08      309  |   -0.04 1597 |   -1.04 2609 |  -14.10 2560 |  Ark.-Pine Bluff
2202  Kiyah Lewis               =  -1.08      150  |   -0.10 1657 |   -0.98 2551 |   -4.10 1866 |  Ga. Southern
2203  Anna McCarn               =  -1.08      193  |   -1.46 2738 |   +0.38 1228 |  -12.37 2473 |  Lindenwood
2204  Erica Hall                =  -1.09      296  |   +0.56 1115 |   -1.64 2910 |   -9.97 2302 |  Mercyhurst
2205  Kiarra McElrath           =  -1.09      314  |   -1.72 2880 |   +0.63 1023 |   -5.22 1976 |  Hampton
2206  Kailey Starks             =  -1.09      297  |   -0.16 1710 |   -0.93 2524 |   -3.97 1856 |  Western Mich.
2207  Tess Wiczek               =  -1.09      277  |   +0.66 1037 |   -1.75 2947 |  -11.58 2431 |  Lipscomb
2208  Erica King                =  -1.09      285  |   -0.66 2179 |   -0.43 2056 |   -6.00 2037 |  Youngstown St.
2209  Olivia Flynn              =  -1.09      253  |   +0.02 1540 |   -1.11 2652 |   -6.92 2102 |  IU Indy
2210  Maddie Heiss              =  -1.09      349  |   -0.17 1725 |   -0.92 2516 |  -10.16 2321 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Rylee Bess                =  -1.09      351  |   -1.70 2866 |   +0.61 1041 |   +2.93 1241 |  High Point
2212  Nika Lokica               =  -1.10      399  |   +0.60 1073 |   -1.70 2928 |   -2.30 1710 |  Purdue Fort Wayne
2213  Alena Fusetti             =  -1.10      240  |   -0.54 2079 |   -0.56 2167 |   -8.31 2207 |  Mercyhurst
2214  Kendall Lacoste           =  -1.10      156  |   -0.82 2310 |   -0.28 1906 |  -12.69 2493 |  West Florida
2215  Aniya Palmer              =  -1.10      165  |   -1.77 2902 |   +0.67  992 |  -16.42 2672 |  Alabama A&M
2216  Niylia Wilkins            =  -1.10      216  |   -0.31 1868 |   -0.79 2381 |  -18.75 2784 |  Norfolk St.
2217  Molly Mescall             =  -1.10      181  |   -2.01 2999 |   +0.90  791 |   -7.69 2163 |  Canisius
2218  Brooklyn Fely             =  -1.10      335  |   -0.10 1653 |   -1.00 2569 |   -5.72 2018 |  Southern Utah
2219  Ophir Weintraub           =  -1.11      198  |   -1.90 2954 |   +0.78  891 |  -15.83 2642 |  FDU
2220  Addison Godby             =  -1.11      260  |   -1.96 2980 |   +0.84  846 |  -15.63 2640 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Ashari Cassell            =  -1.12      224  |   -0.66 2174 |   -0.46 2079 |   -6.81 2096 |  Cal St. Fullerton
2222  Shanaii Gamble            =  -1.12      320  |   -0.83 2323 |   -0.29 1916 |  -20.47 2853 |  Coppin St.
2223  Savanna Jones             =  -1.12      193  |   -0.65 2160 |   -0.47 2096 |   +0.90 1420 |  Seton Hall
2224  Gloria Tony               =  -1.13      251  |   -0.77 2268 |   -0.35 1963 |   -5.85 2028 |  UNC Greensboro
2225  Shyla Montgomery          =  -1.13      433  |   -1.13 2552 |   +0.00 1615 |   -4.16 1872 |  UAlbany
2226  Arionna Patterson         =  -1.13      212  |   -0.18 1744 |   -0.95 2528 |   -9.16 2254 |  Louisiana
2227  Mya Skoff                 =  -1.13      402  |   +0.12 1446 |   -1.25 2744 |   -9.58 2282 |  Omaha
2228  Jana Falsdottir           =  -1.14      310  |   -0.72 2227 |   -0.42 2038 |   -5.19 1974 |  Cal St. Fullerton
2229  Faith Acker               =  -1.14      174  |   -0.24 1788 |   -0.90 2492 |   -8.58 2222 |  SFA
2230  Jayda Queeley             =  -1.14      109  |   -0.70 2207 |   -0.44 2061 |   -2.46 1720 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Lucy Aherne               =  -1.14      162  |   -0.48 2020 |   -0.66 2256 |  -15.20 2618 |  Saint Mary's (CA)
2232  Jordan Meulemans          =  -1.14      350  |   -0.12 1669 |   -1.02 2597 |   -4.22 1880 |  Marquette
2233  Rebecca Moors             =  -1.14      274  |   -0.21 1760 |   -0.93 2522 |   -8.63 2226 |  Hawaii
2234  Kendall Scott             =  -1.15      148  |   -0.27 1812 |   -0.88 2476 |  -15.49 2634 |  Delaware
2235  Nadia Bernard             =  -1.15      174  |   -0.79 2281 |   -0.36 1969 |   -8.51 2218 |  CSUN
2236  Kira-May Filemu           =  -1.15      251  |   -0.64 2155 |   -0.52 2127 |   -7.21 2123 |  CSUN
2237  Sydney-James Desroches    =  -1.15      282  |   -1.24 2623 |   +0.09 1534 |   -0.55 1556 |  ETSU
2238  Makiah Asidanya           =  -1.15      133  |   -1.13 2550 |   -0.02 1647 |   -4.06 1861 |  UC Irvine
2239  Savannah McGowan          =  -1.15      151  |   -0.43 1976 |   -0.73 2311 |   -9.22 2259 |  St. Thomas (MN)
2240  Taliah Martin             =  -1.15      132  |   -0.39 1940 |   -0.76 2356 |  -13.20 2520 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Hannah Griffin            =  -1.16      377  |   -0.40 1950 |   -0.75 2345 |   -6.78 2092 |  Holy Cross
2242  Kirstine Munk             =  -1.16      229  |   -1.22 2611 |   +0.06 1557 |  -18.48 2760 |  Portland St.
2243  Audia Young               =  -1.16      114  |   +0.02 1541 |   -1.18 2693 |   -8.97 2242 |  Charlotte
2244  Kaylen Reed               =  -1.16      358  |   -0.02 1572 |   -1.15 2676 |   -8.52 2220 |  Western Ill.
2245  Breah Franks              =  -1.16      130  |   -0.81 2297 |   -0.35 1965 |  -11.26 2410 |  Queens (NC)
2246  Talia Kemp                =  -1.17      289  |   -0.80 2291 |   -0.36 1971 |  -16.21 2666 |  Little Rock
2247  Ni'Rah Clark              =  -1.17      168  |   -0.73 2233 |   -0.43 2058 |  -11.09 2396 |  Eastern Mich.
2248  Chrishawn Coleman         =  -1.17      356  |   -0.52 2053 |   -0.65 2252 |   -9.94 2299 |  Kansas City
2249  Kaila Francis             =  -1.17      139  |   -1.53 2768 |   +0.35 1251 |  -11.92 2450 |  Colgate
2250  Ugne Sirtautaite          =  -1.17      253  |   -0.83 2316 |   -0.35 1956 |   -2.69 1746 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Mayla Ham                 =  -1.17      102  |   -0.29 1850 |   -0.88 2477 |   -4.34 1893 |  Bethune-Cookman
2252  Lauren Gerken             =  -1.18      370  |   -0.18 1734 |   -1.00 2571 |   -1.76 1668 |  Bowling Green
2253  Amina Traore              =  -1.18      336  |   -0.53 2070 |   -0.65 2247 |   -1.14 1611 |  Marquette
2254  Asia Patin                =  -1.18      147  |   -1.81 2923 |   +0.63 1020 |   -7.13 2116 |  Coastal Carolina
2255  Deena Holmes              =  -1.18      110  |   -0.43 1975 |   -0.76 2348 |  -24.86 3000 |  Southeastern La.
2256  Monica Williams           =  -1.18      231  |   -1.83 2930 |   +0.65 1007 |   -5.76 2021 |  Ohio
2257  Amber Scalia              =  -1.18      238  |   -0.71 2213 |   -0.48 2099 |   +2.17 1307 |  Miami (OH)
2258  Roge'Ne' Hillard          =  -1.19      132  |   -1.34 2677 |   +0.16 1453 |  -16.16 2663 |  ULM
2259  Nevaeh Lucious            =  -1.19      232  |   -1.22 2609 |   +0.04 1588 |   -0.74 1574 |  Missouri St.
2260  Rose Azmoudeh             =  -1.19      298  |   -0.20 1754 |   -0.99 2557 |   -7.51 2144 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Tatum Brown               =  -1.19      223  |   +0.03 1530 |   -1.23 2724 |   -9.16 2253 |  Jacksonville
2262  Clara Koulibaly           =  -1.19      146  |   -0.68 2197 |   -0.51 2122 |   -5.77 2022 |  Wichita St.
2263  Lara Langermann           =  -1.20      451  |   -0.60 2127 |   -0.59 2198 |   -4.31 1890 |  UAlbany
2264  JoJo Nworie               =  -1.20      232  |   -0.79 2285 |   -0.40 2022 |  -10.29 2332 |  Pacific
2265  Kristian Hieskill         =  -1.20      142  |   -0.51 2044 |   -0.69 2281 |  -13.07 2513 |  Tarleton St.
2266  Emory Klatt               =  -1.20      254  |   +0.19 1380 |   -1.39 2806 |  -14.12 2561 |  Kent St.
2267  Chloe Parker              =  -1.20      173  |   -0.79 2282 |   -0.41 2032 |   -4.21 1879 |  Air Force
2268  Karsen Marshall           =  -1.20      220  |   -1.37 2694 |   +0.17 1440 |   -3.87 1846 |  Indiana St.
2269  Kaylyn Lelie              =  -1.20      156  |   -1.16 2561 |   -0.04 1673 |  -23.62 2958 |  Bellarmine
2270  Faith Walker              =  -1.20      200  |   -0.22 1765 |   -0.99 2561 |   -9.19 2257 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Enjulina Gonzalez         =  -1.21      354  |   +0.35 1267 |   -1.56 2876 |  -15.54 2637 |  Penn St.
2272  Maya Robinson             =  -1.21      112  |   -0.92 2375 |   -0.28 1915 |  -13.00 2510 |  Winthrop
2273  Ayianna Johnson           =  -1.21      161  |   -0.38 1934 |   -0.83 2430 |   +4.34 1132 |  Arkansas
2274  Micah O'Dell              =  -1.21      370  |   -1.38 2697 |   +0.16 1447 |   -2.51 1727 |  Mercer
2275  Alyssa Bartlett           =  -1.22      182  |   -1.46 2735 |   +0.24 1367 |   -3.83 1841 |  South Dakota
2276  Norah Moo                 =  -1.22      289  |   -0.49 2024 |   -0.73 2315 |   -6.32 2062 |  UNLV
2277  Camiah Muldrow            =  -1.22      128  |   +0.46 1176 |   -1.68 2923 |  -10.95 2380 |  App State
2278  Jaida Redwine             =  -1.22      319  |   -1.83 2932 |   +0.61 1040 |  -14.39 2572 |  South Alabama
2279  Molly O'Riordan           =  -1.22      317  |   -0.79 2286 |   -0.43 2052 |   +1.22 1390 |  Dayton
2280  Maddie Vejsicky           =  -1.23      288  |   -0.07 1622 |   -1.15 2679 |  -12.41 2474 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Hannah Moss               =  -1.23      201  |   -0.19 1752 |   -1.04 2607 |   +1.01 1410 |  Western Caro.
2282  Elle Blatchford           =  -1.23      251  |   -0.02 1571 |   -1.21 2715 |   -8.36 2213 |  North Florida
2283  Keshia Vitalicio          =  -1.23      113  |   -0.49 2026 |   -0.74 2329 |   -7.21 2122 |  Lehigh
2284  Aikaterini Sotiria Yfanto =  -1.23      108  |   -1.06 2488 |   -0.18 1815 |  -24.76 2996 |  Georgia St.
2285  Paris Santacaterina       =  -1.23      173  |   -1.78 2905 |   +0.54 1091 |   -9.09 2252 |  Central Ark.
2286  Samaria Taylor            =  -1.24      116  |   -1.06 2491 |   -0.17 1813 |  -28.98 3091 |  Morehead St.
2287  Keira Hudson              =  -1.24      236  |   -1.56 2784 |   +0.32 1283 |   -2.09 1690 |  USC Upstate
2288  Tracey Bershers           =  -1.24      225  |   +0.05 1517 |   -1.29 2758 |  -11.92 2451 |  Kennesaw St.
2289  Jarahle Daniels           =  -1.25      299  |   -1.92 2963 |   +0.67  994 |   -2.60 1736 |  Bethune-Cookman
2290  Kodee Williams-Sefo       =  -1.25      162  |   -1.16 2566 |   -0.09 1724 |   -2.03 1686 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Zamyra Goode              =  -1.25      130  |   -0.42 1971 |   -0.83 2417 |   -6.59 2082 |  North Ala.
2292  Nykira Arrington          =  -1.25      160  |   -1.08 2508 |   -0.17 1804 |  -10.81 2360 |  Queens (NC)
2293  Alena Cofield             =  -1.25      159  |   -0.18 1743 |   -1.07 2623 |   -4.61 1926 |  Rider
2294  Jasmine Jordan            =  -1.25      129  |   -0.43 1979 |   -0.82 2414 |   -8.05 2193 |  Arkansas St.
2295  Sravya Janapati           =  -1.25      154  |   -0.35 1903 |   -0.91 2500 |   -7.34 2132 |  Brown
2296  Giselle Eke               =  -1.26      126  |   -0.17 1728 |   -1.09 2636 |  -15.53 2636 |  West Florida
2297  Zahra King                =  -1.26      344  |   -1.37 2691 |   +0.11 1511 |   +2.39 1294 |  SMU
2298  Elauni Bennett            =  -1.26      326  |   -0.28 1844 |   -0.98 2553 |  -10.52 2347 |  Kansas City
2299  Dahni Suggs               =  -1.26      137  |   -1.42 2721 |   +0.16 1452 |  -19.37 2814 |  Norfolk St.
2300  Na-kyah Williams          =  -1.26      253  |   -1.45 2734 |   +0.19 1420 |  -14.20 2564 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Meghan Murray             =  -1.27      259  |   +0.94  822 |   -2.21 3079 |   -2.77 1750 |  Robert Morris
2302  Isabella Ragone           =  -1.27      140  |   +0.14 1427 |   -1.41 2813 |   +6.53  951 |  Notre Dame
2303  Alanah Pooler             =  -1.27      249  |   -1.13 2549 |   -0.14 1774 |  -13.23 2522 |  Alabama St.
2304  Madison Davis             =  -1.27      307  |   -0.11 1662 |   -1.16 2680 |   -7.75 2167 |  Western Ill.
2305  Nevaeh Williams           =  -1.27      190  |   -1.45 2731 |   +0.18 1438 |  -20.89 2867 |  Central Mich.
2306  Tabi Clark                =  -1.28      166  |   -1.64 2826 |   +0.36 1242 |   -5.22 1977 |  Utah Valley
2307  Tuana Coskun              =  -1.28      331  |   -1.01 2451 |   -0.26 1896 |   -2.46 1721 |  East Carolina
2308  Kelian Cedano             =  -1.28      253  |   -0.38 1932 |   -0.90 2497 |   -3.18 1789 |  Hofstra
2309  Rylie Whitehair           =  -1.28      151  |   +0.03 1539 |   -1.31 2770 |  -18.27 2753 |  UTRGV
2310  Elizabeth Johnson         =  -1.28      204  |   -1.52 2766 |   +0.24 1366 |  -14.61 2592 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Ar'Jayla Elder            =  -1.28      105  |   -0.65 2163 |   -0.64 2236 |  -18.50 2763 |  Old Dominion
2312  Erica Finney              =  -1.28      224  |   +1.06  756 |   -2.35 3114 |   -1.94 1677 |  LMU (CA)
2313  Reagan Sipla              =  -1.29      340  |   -0.65 2167 |   -0.64 2241 |   -7.75 2165 |  IU Indy
2314  Chania Price              =  -1.29      289  |   -0.81 2296 |   -0.48 2103 |   -0.93 1593 |  North Texas
2315  Desi Taylor               =  -1.29      224  |   -0.89 2361 |   -0.40 2014 |  -19.51 2820 |  UMES
2316  Anna Hamilton             =  -1.29      317  |   -0.68 2198 |   -0.61 2207 |  -20.90 2868 |  Northern Ky.
2317  Diana Szakolczi           =  -1.29      262  |   -0.53 2063 |   -0.77 2363 |  -19.79 2833 |  Southeastern La.
2318  Riley Stack               =  -1.30      326  |   +1.30  647 |   -2.60 3146 |  -10.18 2322 |  Old Dominion
2319  Autumn Simon              =  -1.30      133  |   -1.68 2852 |   +0.39 1220 |  -25.38 3011 |  Delaware St.
2320  Asa Wolfram               =  -1.30      177  |   -0.75 2253 |   -0.54 2154 |   -4.08 1864 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Ify Nwaobi                =  -1.30      271  |   -1.12 2544 |   -0.18 1819 |   -8.04 2192 |  Liberty
2322  Torri James               =  -1.30      266  |   +0.13 1440 |   -1.43 2820 |   -4.66 1932 |  Western Ky.
2323  Grace Nelson              =  -1.30      206  |   -0.93 2391 |   -0.37 1979 |   +2.04 1318 |  Illinois St.
2324  Alex Covill               =  -1.30      267  |   -0.48 2018 |   -0.82 2412 |   -7.67 2162 |  Washington St.
2325  Sydne Tolbert             =  -1.31      383  |   -0.13 1685 |   -1.18 2690 |   -1.53 1642 |  West Ga.
2326  Sophie Elzina René        =  -1.31      104  |   -0.54 2076 |   -0.77 2364 |  -13.89 2550 |  Binghamton
2327  Norah Clark               =  -1.32      331  |   -0.90 2362 |   -0.42 2039 |  -15.14 2615 |  Wyoming
2328  Maraja Pass               =  -1.32      190  |   -0.14 1698 |   -1.18 2688 |  -11.71 2438 |  N.C. A&T
2329  Audrey Shields            =  -1.32      153  |   -0.54 2071 |   -0.79 2380 |  -10.02 2307 |  Providence
2330  Mariah Knight             =  -1.32      212  |   -0.54 2077 |   -0.78 2374 |  -17.68 2729 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Yonta Vaughn              =  -1.32      283  |   -0.28 1842 |   -1.04 2610 |  -29.37 3095 |  Morgan St.
2332  Kitali Youmans            =  -1.33      154  |   -1.05 2481 |   -0.28 1909 |  -18.20 2751 |  Chicago St.
2333  Kamrah Banks              =  -1.33      133  |   -1.51 2764 |   +0.19 1424 |  -21.16 2874 |  Penn St.
2334  Liz Murphy                =  -1.33      131  |   -0.48 2015 |   -0.85 2453 |   -7.24 2126 |  UT Arlington
2335  Michaela Hodge            =  -1.33      106  |   -0.57 2098 |   -0.76 2355 |   -7.60 2153 |  Hofstra
2336  Presly Samz               =  -1.34      188  |   -1.36 2682 |   +0.02 1599 |  -14.63 2593 |  Lipscomb
2337  Kailah Correa             =  -1.34      143  |   -1.47 2742 |   +0.13 1483 |   -1.64 1652 |  Monmouth
2338  Amany Lopez               =  -1.34      166  |   -2.09 3024 |   +0.76  924 |  -15.22 2620 |  UNC Asheville
2339  Savannah Robinson-Holmes  =  -1.34      184  |   -1.64 2825 |   +0.29 1308 |   -6.04 2043 |  UNC Greensboro
2340  Rylie Beers               =  -1.35      141  |   -1.29 2647 |   -0.06 1693 |  -15.28 2625 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Madison Ruff              =  -1.35      314  |   -1.40 2710 |   +0.05 1580 |   -7.83 2176 |  Winthrop
2342  Alejandra Rioja           =  -1.35      202  |   +0.42 1212 |   -1.77 2955 |  -19.65 2825 |  Niagara
2343  Fabiana Poindujour        =  -1.36      300  |   -0.92 2377 |   -0.44 2059 |  -10.12 2317 |  LIU
2344  Tasha Chudy               =  -1.37      184  |   +0.46 1180 |   -1.83 2975 |  -16.78 2693 |  Lafayette
2345  Klea Kaci                 =  -1.37      167  |   -0.95 2407 |   -0.42 2040 |   -4.61 1925 |  Wichita St.
2346  Josefine Enander          =  -1.37      258  |   -0.93 2389 |   -0.44 2063 |   -6.92 2101 |  McNeese
2347  Tiauna King               =  -1.38      264  |   -0.51 2050 |   -0.86 2462 |   -7.90 2181 |  Troy
2348  Monica Marsh              =  -1.38      104  |   -0.49 2029 |   -0.89 2481 |  -12.66 2489 |  Arkansas St.
2349  Kennedy Moore             =  -1.38      156  |   -0.41 1961 |   -0.97 2545 |  -14.66 2595 |  Montana
2350  Saoirse Smart             =  -1.38      138  |   -0.70 2208 |   -0.68 2274 |  -19.10 2796 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Zia-Daye Anderson         =  -1.38      365  |   +0.42 1211 |   -1.80 2963 |   +0.12 1497 |  Boise St.
2352  Mylee Guinn               =  -1.38      145  |   -1.50 2759 |   +0.12 1504 |   +7.00  914 |  Rice
2353  Jasmine Perry             =  -1.38      272  |   +0.24 1348 |   -1.63 2905 |  -10.88 2370 |  Loyola Chicago
2354  Angela Mirkovic           =  -1.39      103  |   -0.03 1586 |   -1.36 2793 |  -21.83 2899 |  UT Martin
2355  Kendall Eddy              =  -1.39      370  |   -0.65 2172 |   -0.73 2323 |   -6.93 2103 |  Holy Cross
2356  Violet McNece             =  -1.39      338  |   -1.13 2548 |   -0.26 1894 |  -10.06 2313 |  Lindenwood
2357  Carys Roy                 =  -1.39      209  |   -0.81 2302 |   -0.58 2188 |  -16.67 2687 |  Saint Peter's
2358  Siena Guttadauro          =  -1.39      215  |   +0.65 1044 |   -2.04 3035 |   -6.50 2075 |  Weber St.
2359  Katie Duncan              =  -1.40      227  |   +0.17 1402 |   -1.56 2879 |   -9.44 2275 |  New Mexico
2360  Clarke Jackson            =  -1.40      275  |   -0.73 2232 |   -0.67 2261 |   -7.05 2108 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Milly Sharp               =  -1.40      169  |   -0.74 2242 |   -0.66 2255 |   -0.95 1594 |  Boise St.
2362  Giselle Grant             =  -1.40      168  |   -1.94 2972 |   +0.54 1093 |   -5.77 2023 |  Iona
2363  Lexi Castator             =  -1.40      267  |   -0.42 1966 |   -0.98 2554 |   -1.28 1621 |  USC Upstate
2364  Megan Campbell            =  -1.40      194  |   +1.33  630 |   -2.74 3163 |  -16.94 2702 |  Wright St.
2365  Angela Le Faou            =  -1.40      250  |   -0.65 2171 |   -0.75 2342 |  -11.82 2446 |  Loyola Chicago
2366  Madison Watts             =  -1.41      293  |   -0.63 2147 |   -0.78 2373 |  -17.85 2741 |  Northern Ariz.
2367  Mani Piljevic             =  -1.41      293  |   -0.05 1600 |   -1.36 2792 |   -4.76 1941 |  Fla. Atlantic
2368  Kaiya Rain Tucker         =  -1.41      391  |   -0.90 2365 |   -0.51 2123 |   +0.25 1484 |  Siena
2369  Maia Rhay                 =  -1.41      148  |   -0.80 2288 |   -0.62 2222 |  -11.37 2415 |  Utah Tech
2370  Laura Martinez            =  -1.41      272  |   +0.25 1343 |   -1.66 2916 |  -12.67 2490 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Zyriah Price              =  -1.41      158  |   -0.56 2096 |   -0.85 2444 |  -10.82 2362 |  Hawaii
2372  Constanza Aravena         =  -1.41      203  |   -1.28 2643 |   -0.14 1773 |  -12.55 2485 |  Valparaiso
2373  Kayla Lee                 =  -1.42      133  |   -0.40 1948 |   -1.02 2593 |   -9.29 2265 |  Bethune-Cookman
2374  Keke Butler               =  -1.42      237  |   -1.05 2482 |   -0.38 1992 |   -7.10 2113 |  Fla. Atlantic
2375  Ellie Taylor              =  -1.42      190  |   -0.31 1869 |   -1.11 2651 |  -14.53 2584 |  Utah Tech
2376  Noelia Mourino            =  -1.43      167  |   -1.18 2574 |   -0.25 1885 |   -1.98 1681 |  San Francisco
2377  Jordanna Schrecker        =  -1.43      269  |   -1.88 2949 |   +0.45 1160 |   -9.26 2261 |  Sacred Heart
2378  Shelcie LeBlanc           =  -1.43      208  |   -0.75 2246 |   -0.68 2273 |   -4.50 1916 |  Nicholls
2379  Cici Hernandez            =  -1.43      336  |   -0.09 1637 |   -1.34 2784 |   -7.69 2164 |  Mercyhurst
2380  Hana Abdel Aal            =  -1.43      225  |   -0.60 2124 |   -0.83 2423 |  -22.61 2932 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Alanna Tatum              =  -1.43      147  |   -1.27 2639 |   -0.17 1799 |   -6.04 2045 |  ETSU
2382  Paula Pique               =  -1.44      432  |   -0.88 2352 |   -0.56 2174 |   -2.30 1708 |  Cleveland St.
2383  Kimora Smith              =  -1.45      129  |   -1.11 2538 |   -0.33 1947 |  -15.91 2646 |  South Carolina St.
2384  Jessica Borders           =  -1.45      102  |   -0.65 2166 |   -0.80 2386 |  -21.21 2876 |  UTRGV
2385  Aysia Hinton              =  -1.45      361  |   -0.47 2010 |   -0.98 2552 |  -18.49 2761 |  N.C. Central
2386  Kali Fortson              =  -1.45      115  |   -2.75 3154 |   +1.30  525 |  -12.55 2483 |  Bradley
2387  Lana Korićanac            =  -1.46      165  |   -1.10 2527 |   -0.35 1962 |  -16.58 2682 |  Eastern Ill.
2388  Lauren Wright             =  -1.46      196  |   -1.05 2483 |   -0.41 2029 |  -10.98 2387 |  American
2389  Meg Lucas                 =  -1.46      371  |   -0.55 2087 |   -0.90 2496 |  -10.05 2312 |  Buffalo
2390  Takeira Ramey             =  -1.46      187  |   -1.61 2808 |   +0.15 1460 |  -11.96 2454 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Mya Alston                =  -1.46      212  |   -0.45 1989 |   -1.01 2587 |   -9.27 2262 |  Quinnipiac
2392  Lexi Primus               =  -1.46      305  |   -0.37 1931 |   -1.09 2637 |  -13.36 2525 |  Lipscomb
2393  Tali Fa'i                 =  -1.47      132  |   -1.36 2690 |   -0.10 1739 |   -2.78 1752 |  Sacramento St.
2394  Brenna Rucker             =  -1.47      370  |   -1.55 2780 |   +0.08 1542 |  -10.35 2339 |  Lindenwood
2395  Elise Hill                =  -1.48      208  |   -1.95 2979 |   +0.48 1139 |   -1.95 1679 |  SMU
2396  Ally Pape                 =  -1.48      166  |   -1.43 2722 |   -0.05 1680 |  -10.84 2365 |  Cornell
2397  Isa Grant                 =  -1.48      143  |   +0.41 1219 |   -1.89 2998 |  -14.81 2603 |  Navy
2398  Voldie Basana             =  -1.48      156  |   -1.46 2740 |   -0.02 1641 |  -12.22 2468 |  Providence
2399  Anna Bassett              =  -1.48      225  |   -1.31 2656 |   -0.18 1818 |   -6.30 2061 |  UC Davis
2400  Anna Becker               =  -1.49      376  |   -0.95 2401 |   -0.54 2152 |   -4.99 1955 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Tianna Knighton           =  -1.49      134  |   -0.01 1563 |   -1.48 2850 |  -24.78 2997 |  Northern Ariz.
2402  Shiloh Kalenga            =  -1.49      287  |   +0.13 1433 |   -1.62 2903 |  -11.97 2455 |  Kansas City
2403  Mildred Dibua             =  -1.49      310  |   -1.16 2567 |   -0.32 1942 |   -2.50 1726 |  East Carolina
2404  Lexi Blue                 =  -1.49      304  |   -0.65 2162 |   -0.84 2440 |   +1.05 1406 |  Northwestern
2405  Claudia Crespo Sanchez    =  -1.49      161  |   -1.10 2519 |   -0.39 2008 |  -25.44 3013 |  Merrimack
2406  Kaylin Jackson            =  -1.49      205  |   -1.82 2926 |   +0.33 1276 |   -0.98 1599 |  SMU
2407  Gia Powell                =  -1.49      312  |   -1.21 2602 |   -0.28 1910 |   -5.37 1994 |  Brown
2408  Sarah Baker               =  -1.49      223  |   -1.15 2559 |   -0.35 1957 |   -7.59 2152 |  Youngstown St.
2409  Aubrey Cook               =  -1.50      113  |   -1.70 2860 |   +0.20 1411 |  -19.36 2812 |  Utah Tech
2410  Kendall Mosley            =  -1.50      116  |   -1.36 2687 |   -0.14 1778 |   -7.63 2157 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Averie Harding            =  -1.50      173  |   -0.16 1722 |   -1.34 2783 |   -2.85 1760 |  New Hampshire
2412  Courtney Smith            =  -1.51      210  |   -0.41 1954 |   -1.10 2642 |  -18.74 2781 |  Morehead St.
2413  Olivia Young              =  -1.51      407  |   -1.39 2703 |   -0.12 1757 |   -4.05 1860 |  Brown
2414  Macy Wike                 =  -1.51      131  |   +0.25 1344 |   -1.76 2953 |   -4.93 1950 |  USC Upstate
2415  Karson Martin             =  -1.51      417  |   -0.32 1876 |   -1.19 2701 |   -4.30 1888 |  Tennessee Tech
2416  Payton Montgomery         =  -1.51      108  |   -0.65 2165 |   -0.86 2461 |  -10.88 2371 |  Pacific
2417  Emma Kirby                =  -1.51      300  |   -2.04 3008 |   +0.53 1102 |   -6.89 2098 |  Sacred Heart
2418  Shaine Parker             =  -1.51      216  |   -1.95 2974 |   +0.43 1178 |  -20.48 2855 |  Southeastern La.
2419  Molly Driscoll            =  -1.52      293  |   -0.74 2235 |   -0.78 2372 |  -11.12 2398 |  American
2420  Isis Johnson-Musah        =  -1.52      220  |   -1.17 2571 |   -0.35 1959 |   -5.68 2014 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Madison Ayers             =  -1.52      279  |   -0.50 2032 |   -1.02 2596 |  -16.60 2684 |  Southeast Mo. St.
2422  Eszter Turi               =  -1.52      134  |   -0.64 2158 |   -0.88 2472 |  -26.48 3047 |  Saint Peter's
2423  Mia Nicastro              =  -1.52      331  |   -0.33 1887 |   -1.19 2700 |   -9.00 2245 |  Western Ill.
2424  Tia Bryant                =  -1.52      137  |   -0.92 2372 |   -0.60 2205 |  -24.03 2975 |  Gardner-Webb
2425  Lucy Hood                 =  -1.53      152  |   -0.41 1955 |   -1.12 2656 |   -3.11 1780 |  ETSU
2426  Mecca Alexander           =  -1.53      124  |   -0.90 2367 |   -0.62 2227 |  -22.51 2928 |  Cal Poly
2427  Kamryn Grant              =  -1.53      258  |   -1.07 2497 |   -0.46 2078 |  -16.94 2701 |  Florida A&M
2428  Skyla Mastronardi         =  -1.53      154  |   -0.81 2294 |   -0.72 2309 |   -3.51 1820 |  William & Mary
2429  Cherish Haywood           =  -1.53      272  |   -1.42 2718 |   -0.11 1748 |  -10.20 2324 |  Radford
2430  Katie Criswell            =  -1.54      218  |   -0.77 2265 |   -0.77 2362 |  -12.98 2509 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Zhen Verburgt             =  -1.54      282  |   -1.08 2502 |   -0.46 2083 |  -10.03 2308 |  Ball St.
2432  Emma Heaney               =  -1.54      135  |   -1.54 2771 |   -0.00 1624 |  -12.48 2480 |  Lafayette
2433  Hailey Jackson            =  -1.54      365  |   -0.01 1565 |   -1.53 2870 |   -0.71 1571 |  UAB
2434  Maci Rhoades              =  -1.54      172  |   -0.93 2378 |   -0.62 2224 |  -15.32 2628 |  Valparaiso
2435  Comari Mitchell           =  -1.55      175  |   -2.13 3036 |   +0.58 1056 |   -2.66 1742 |  Hofstra
2436  Makayla Minshall          =  -1.55      241  |   -0.71 2217 |   -0.84 2438 |  -12.47 2478 |  Queens (NC)
2437  Allison Schwertner        =  -1.55      274  |   -0.82 2303 |   -0.73 2318 |   -7.99 2184 |  Boston U.
2438  Jessica Woods             =  -1.55      410  |   -0.58 2108 |   -0.96 2543 |  -15.84 2644 |  Campbell
2439  Riley Milausnic           =  -1.55      116  |   -1.65 2833 |   +0.10 1518 |  -18.39 2757 |  UNC Asheville
2440  Tea Cleante               =  -1.55      192  |   -1.93 2967 |   +0.38 1226 |   +5.04 1080 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Monet Witherspoon         =  -1.55      100  |   -1.10 2521 |   -0.45 2073 |  -11.27 2411 |  Brown
2442  Mathis Dritz              =  -1.55      104  |   -0.90 2368 |   -0.65 2249 |   -9.99 2303 |  Columbia
2443  Amber Furch               =  -1.56      186  |   -0.73 2230 |   -0.83 2420 |  -18.40 2758 |  Long Beach St.
2444  Sophi Hutchison           =  -1.56      142  |   -1.67 2843 |   +0.11 1513 |  -10.28 2331 |  La Salle
2445  Abby Duchscherer          =  -1.56      120  |   -0.45 1999 |   -1.11 2649 |  -19.11 2798 |  North Dakota
2446  Sophie Buzzard            =  -1.56      298  |   -0.37 1928 |   -1.19 2699 |   -1.19 1614 |  Seattle U
2447  Maddie Moody              =  -1.57      248  |   -0.00 1557 |   -1.57 2882 |   -2.60 1734 |  Marshall
2448  Rachel Griffin            =  -1.58      177  |   -1.95 2977 |   +0.37 1232 |  -17.05 2710 |  Alabama St.
2449  Mya Cotto                 =  -1.58      312  |   -1.54 2776 |   -0.03 1654 |  -16.57 2680 |  Little Rock
2450  Ava Black                 =  -1.58      338  |   -0.93 2382 |   -0.65 2251 |  -15.29 2626 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Mydrea Moore              =  -1.58      287  |   -1.39 2705 |   -0.19 1828 |  -14.58 2590 |  CSU Bakersfield
2452  Kasey Bretones            =  -1.58      328  |   -0.24 1791 |   -1.34 2781 |   -7.42 2138 |  Marist
2453  Lena Walz                 =  -1.58      321  |   -1.44 2727 |   -0.14 1780 |   -8.52 2219 |  Mercyhurst
2454  Stephanie Utomi           =  -1.59      326  |   -1.48 2751 |   -0.11 1744 |   -7.06 2110 |  Detroit Mercy
2455  Elle Snyder               =  -1.59      303  |   -1.91 2961 |   +0.33 1277 |   -9.07 2249 |  Quinnipiac
2456  Avril Smith               =  -1.59      304  |   +0.04 1522 |   -1.63 2906 |  -12.26 2469 |  Omaha
2457  Alahnna Simpson           =  -1.59      259  |   -0.87 2345 |   -0.72 2301 |  -18.57 2769 |  Eastern Ill.
2458  Grace Lesko               =  -1.59      110  |   -1.66 2839 |   +0.07 1550 |  -11.85 2447 |  Coastal Carolina
2459  Viktoria Ranisavljevic    =  -1.60      275  |   -1.04 2474 |   -0.56 2171 |   -3.02 1774 |  UAB
2460  Raimi McCrary             =  -1.60      119  |   -0.36 1913 |   -1.25 2738 |   -0.02 1509 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Evelini Smith             =  -1.60      176  |   +0.57 1102 |   -2.18 3072 |   -4.10 1867 |  Oregon St.
2462  Emily VanTimmeren         =  -1.61      219  |   -1.21 2603 |   -0.39 2011 |   -7.13 2115 |  Western Mich.
2463  Kimora Berry              =  -1.61      173  |   -0.92 2376 |   -0.69 2279 |  -17.77 2734 |  Niagara
2464  Teriyah McFadden          =  -1.61      316  |   -2.00 2997 |   +0.39 1216 |  -14.45 2578 |  LIU
2465  Addison Klosterbuer       =  -1.62      174  |   -0.99 2426 |   -0.63 2232 |  -14.89 2608 |  North Dakota
2466  Marckalia Celestine       =  -1.62      181  |   -1.67 2842 |   +0.05 1572 |   -3.75 1833 |  North Ala.
2467  Audrey Chen               =  -1.62      211  |   -0.54 2078 |   -1.08 2630 |  -10.54 2348 |  Cornell
2468  Haya Abdel Aal            =  -1.62      122  |   -1.44 2726 |   -0.18 1823 |  -28.63 3090 |  Bellarmine
2469  Amiyah Ferguson           =  -1.62      253  |   -1.75 2896 |   +0.13 1487 |   -3.18 1790 |  Bethune-Cookman
2470  Hailee Brennen            =  -1.62      100  |   -0.70 2206 |   -0.93 2518 |  -12.64 2488 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jasmine Matthews          =  -1.62      250  |   +0.18 1388 |   -1.81 2966 |   -5.60 2007 |  Nicholls
2472  Madison Carlton           =  -1.63      227  |   -0.23 1777 |   -1.41 2809 |   -0.18 1520 |  Houston
2473  Emily Monson              =  -1.64      309  |   -0.26 1803 |   -1.38 2801 |   -8.03 2188 |  Jacksonville St.
2474  Brenae Jones-Grant        =  -1.64      261  |   -1.58 2793 |   -0.06 1686 |   -9.91 2294 |  Queens (NC)
2475  Keileen Thompson-Edwards  =  -1.64      131  |   -1.97 2981 |   +0.33 1274 |  -31.26 3117 |  N.C. Central
2476  Halle Dolliver            =  -1.64      361  |   -0.46 2002 |   -1.18 2694 |  -12.21 2466 |  Omaha
2477  Elana Weisman             =  -1.65      331  |   -1.08 2510 |   -0.56 2175 |   -6.06 2047 |  Bucknell
2478  Jayla Williams            =  -1.65      162  |   -1.87 2947 |   +0.22 1384 |   -9.33 2269 |  Creighton
2479  Jolie Bonderer            =  -1.65      210  |   -1.81 2922 |   +0.16 1448 |  -20.25 2846 |  Southeast Mo. St.
2480  Kamryn McLaurin           =  -1.65      241  |   -1.70 2862 |   +0.05 1578 |  -18.90 2788 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Devyn Quigley             =  -1.65      389  |   +0.59 1092 |   -2.24 3091 |  -16.87 2695 |  Penn St.
2482  Carla Baguda              =  -1.65      140  |   -1.21 2596 |   -0.45 2068 |  -16.58 2681 |  Samford
2483  Ralee Bare                =  -1.65      100  |   -1.71 2873 |   +0.06 1567 |  -21.42 2884 |  Radford
2484  Payton Rechlicz           =  -1.65      379  |   -0.64 2159 |   -1.01 2581 |   -7.93 2182 |  Milwaukee
2485  Evelyn Freeman            =  -1.66      176  |   -0.42 1965 |   -1.24 2735 |  -10.74 2357 |  Tennessee Tech
2486  Laryn Scott               =  -1.66      264  |   -0.82 2311 |   -0.84 2436 |   -5.24 1980 |  Nicholls
2487  Carrington Davis          =  -1.66      118  |   -1.25 2628 |   -0.41 2036 |  -11.73 2439 |  UC Davis
2488  Amerie Flowers            =  -1.66      245  |   -0.47 2011 |   -1.19 2703 |  -10.00 2305 |  Indiana St.
2489  Olivia Owens              =  -1.67      314  |   -0.79 2278 |   -0.88 2475 |   -1.69 1658 |  San Diego
2490  Taniya Lawson             =  -1.67      240  |   -1.59 2800 |   -0.08 1710 |  -32.44 3129 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Kendal Brueggen           =  -1.67      233  |   -0.30 1861 |   -1.37 2795 |   -2.10 1693 |  Missouri St.
2492  London Harvey             =  -1.67      212  |   -1.47 2746 |   -0.20 1835 |  -10.07 2314 |  Longwood
2493  Carley Hamilton           =  -1.68      153  |   -0.29 1853 |   -1.38 2802 |  -18.85 2787 |  McNeese
2494  Paulina Reichenauer       =  -1.68      117  |   -1.06 2490 |   -0.62 2221 |  -15.45 2632 |  Queens (NC)
2495  Mikaylah Manley           =  -1.68      139  |   -0.60 2128 |   -1.08 2629 |  -11.62 2434 |  Louisiana
2496  Elise Jaeger              =  -1.68      324  |   -0.26 1811 |   -1.42 2815 |  -12.80 2500 |  UNI
2497  Juliana Aragon            =  -1.68      344  |   +0.56 1111 |   -2.24 3093 |   -5.24 1979 |  Cal St. Fullerton
2498  Rosalie Mercille          =  -1.68      396  |   +0.09 1475 |   -1.78 2956 |  -10.26 2330 |  Loyola Chicago
2499  Keiryn McGuff             =  -1.69      137  |   -0.78 2274 |   -0.91 2505 |   -4.14 1871 |  San Francisco
2500  Jermesha Frierson         =  -1.69      361  |   -1.41 2715 |   -0.28 1914 |   -3.76 1834 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Avary Brewer              =  -1.69      133  |   -1.18 2582 |   -0.51 2121 |  -16.51 2675 |  Samford
2502  Nal'La Bennett            =  -1.69      324  |   -2.01 3000 |   +0.31 1293 |   -8.95 2239 |  Longwood
2503  Mylee Stiefel             =  -1.70      166  |   -1.13 2554 |   -0.56 2173 |  -14.93 2609 |  Western Ill.
2504  Danijela Kujovic          =  -1.70      200  |   -0.68 2186 |   -1.02 2592 |  -18.49 2762 |  Long Beach St.
2505  Destiny Macharia          =  -1.70      129  |   -0.53 2067 |   -1.17 2685 |   +5.87 1006 |  Butler
2506  LeAire Nicks              =  -1.70      178  |   -1.57 2786 |   -0.14 1771 |  -20.68 2861 |  Norfolk St.
2507  Bailey Breen              =  -1.71      133  |   -1.31 2654 |   -0.40 2021 |  -21.34 2882 |  Maine
2508  Kaylee Ward               =  -1.71      198  |   -0.28 1830 |   -1.43 2822 |  -16.53 2678 |  Oral Roberts
2509  Kendall Sneed             =  -1.71      301  |   -1.10 2523 |   -0.61 2210 |   -3.77 1835 |  East Carolina
2510  Mackenzie Mori            =  -1.71      104  |   -1.23 2614 |   -0.49 2107 |  -21.81 2897 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Anya George               =  -1.72      309  |   -1.79 2914 |   +0.07 1548 |  -21.54 2889 |  Coppin St.
2512  Jasmine Fearne            =  -1.72      199  |   -0.06 1614 |   -1.66 2915 |  -17.87 2742 |  Wright St.
2513  Ryann Jennings            =  -1.72      307  |   -0.13 1693 |   -1.59 2893 |   -7.28 2129 |  Lehigh
2514  Elliott Jessup            =  -1.73      185  |   -1.30 2649 |   -0.43 2049 |  -15.25 2622 |  Alabama St.
2515  Pearson McVay             =  -1.73      114  |   -1.71 2878 |   -0.01 1637 |  -22.20 2911 |  Little Rock
2516  Allison Clarke            =  -1.73      350  |   +0.10 1460 |   -1.84 2977 |   +0.34 1474 |  LMU (CA)
2517  Maria Mejia               =  -1.74      153  |   -0.98 2422 |   -0.75 2346 |  -19.70 2827 |  UC Riverside
2518  ADENA.WEBSTER             =  -1.74      517  |   -1.17 2570 |   -0.57 2179 |   -9.71 2286 |  South Carolina St.
2519  Hayden Kaut               =  -1.74      125  |   +0.09 1477 |   -1.82 2974 |  -14.03 2554 |  Montana
2520  Eva Love                  =  -1.74      181  |   -1.46 2736 |   -0.28 1911 |   -4.94 1952 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Jizelle James             =  -1.74      189  |   -2.18 3050 |   +0.45 1165 |  -16.00 2650 |  Norfolk St.
2522  Page Greenburg            =  -1.74      175  |   -0.77 2266 |   -0.97 2547 |   -8.11 2197 |  Robert Morris
2523  Irene Asensio Mañosa      =  -1.74      175  |   -0.89 2359 |   -0.85 2452 |   -9.83 2290 |  Ohio
2524  Maddison Krug             =  -1.75      144  |   -1.07 2498 |   -0.67 2267 |  -17.76 2732 |  Lafayette
2525  Maddie Kiper              =  -1.75      113  |   -2.24 3066 |   +0.49 1125 |  -22.42 2921 |  Kent St.
2526  Kimora Hughes             =  -1.75      227  |   -2.04 3009 |   +0.29 1309 |  -10.14 2319 |  Troy
2527  Nicole Melious            =  -1.75      405  |   +0.69 1017 |   -2.44 3126 |   -0.27 1528 |  Siena
2528  Sidni Middleton           =  -1.75      298  |   -0.67 2182 |   -1.09 2633 |  -16.07 2655 |  UT Martin
2529  Dylan Mogel               =  -1.75      108  |   -0.80 2287 |   -0.96 2537 |   -6.24 2057 |  Seattle U
2530  Teyahna Bond              =  -1.76      193  |   -0.62 2141 |   -1.14 2668 |  -14.47 2579 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Inés Monteagudo           =  -1.76      166  |   +0.06 1506 |   -1.81 2970 |  -12.00 2458 |  Boston U.
2532  Yasmyn Palmer             =  -1.76      308  |   -0.42 1969 |   -1.34 2782 |  -15.87 2645 |  Ark.-Pine Bluff
2533  Teaira Kelley             =  -1.76      367  |   -0.71 2220 |   -1.05 2613 |  -13.78 2543 |  New Haven
2534  Charlotte Adams-Lopez     =  -1.77      356  |   -0.55 2082 |   -1.22 2717 |   -5.26 1981 |  Brown
2535  Sophie Alexander          =  -1.77      109  |   -1.71 2874 |   -0.06 1682 |   -9.05 2247 |  Bowling Green
2536  Adlee Blacklock           =  -1.77      380  |   -0.76 2256 |   -1.01 2582 |  -10.15 2320 |  San Jose St.
2537  Liv Blomkvist             =  -1.77      220  |   -1.06 2489 |   -0.71 2294 |  -17.14 2712 |  Wyoming
2538  Azalia Hoover             =  -1.77      114  |   -0.56 2093 |   -1.21 2710 |  -29.38 3096 |  Grambling
2539  Caroline Thiel            =  -1.77      109  |   -1.21 2604 |   -0.56 2170 |  -10.92 2377 |  Charlotte
2540  Ari Mason                 =  -1.78      194  |   -1.04 2475 |   -0.74 2324 |  -19.98 2841 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ella Averill              =  -1.78      187  |   -1.26 2637 |   -0.52 2128 |   -5.05 1963 |  Fordham
2542  Karen Nimo                =  -1.78      369  |   -1.28 2642 |   -0.51 2119 |  -21.07 2871 |  Coppin St.
2543  Tahjae Hawes              =  -1.78      184  |   -0.05 1611 |   -1.73 2938 |   -8.44 2215 |  Bethune-Cookman
2544  Nalah Smith               =  -1.78      206  |   -1.66 2836 |   -0.12 1759 |  -10.05 2311 |  Brown
2545  Kyra Webb                 =  -1.79      194  |   -1.98 2985 |   +0.19 1414 |  -10.25 2329 |  Hawaii
2546  Mimi Moon                 =  -1.79      119  |   -0.91 2369 |   -0.88 2470 |  -11.13 2400 |  Cal St. Fullerton
2547  Teresa Kiewiet            =  -1.79      170  |   -1.63 2819 |   -0.16 1789 |  -15.17 2617 |  Lafayette
2548  Shariah Baynes            =  -1.79      269  |   -1.31 2659 |   -0.48 2102 |   -2.04 1688 |  UMBC
2549  Gracie Kelsey             =  -1.79      250  |   +0.55 1120 |   -2.34 3113 |   -9.59 2283 |  New Mexico
2550  Jana Nogues               =  -1.79      413  |   -0.95 2405 |   -0.84 2439 |  -11.80 2442 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Taler Thornton            =  -1.79      255  |   -1.67 2844 |   -0.12 1760 |  -16.45 2673 |  Jackson St.
2552  Olivia Smith              =  -1.79      376  |   -1.32 2669 |   -0.47 2090 |   -8.97 2241 |  IU Indy
2553  Laura Di Stefano          =  -1.80      161  |   -1.91 2960 |   +0.11 1506 |   +7.62  867 |  Tulsa
2554  Erika Mace                =  -1.80      392  |   -0.87 2347 |   -0.92 2517 |   -9.99 2304 |  San Jose St.
2555  Anyra Wilson              =  -1.80      367  |   -1.08 2509 |   -0.72 2300 |   -4.91 1948 |  Nicholls
2556  Sophia Rampulla           =  -1.80      125  |   -0.72 2225 |   -1.09 2635 |  -15.84 2643 |  Milwaukee
2557  Kateri Poole              =  -1.81      194  |   -1.11 2530 |   -0.70 2287 |   +3.32 1215 |  Arkansas
2558  Simran Williams           =  -1.81      162  |   -1.08 2504 |   -0.73 2314 |  -31.64 3122 |  Morgan St.
2559  Mikayla Parks             =  -1.81      292  |   -0.27 1813 |   -1.55 2875 |   +4.95 1088 |  Kansas St.
2560  Bria Watkins              =  -1.82      299  |   -1.13 2555 |   -0.69 2282 |   -1.47 1637 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Samiya Jones              =  -1.83      169  |   -1.07 2494 |   -0.76 2351 |  -14.05 2556 |  Belmont
2562  Olivia Shaughnessy        =  -1.83      181  |   -2.54 3128 |   +0.71  963 |  -10.30 2334 |  Loyola Maryland
2563  Acacia Hayes              =  -1.83      218  |   -1.50 2761 |   -0.32 1941 |  -22.46 2924 |  Utah St.
2564  Senoj Jones               =  -1.83      314  |   -1.64 2829 |   -0.18 1825 |  -16.11 2658 |  Little Rock
2565  Joi Johnson               =  -1.83      150  |   -0.98 2418 |   -0.86 2455 |  -19.72 2829 |  Jackson St.
2566  Rayne Durant              =  -1.84      311  |   -0.85 2331 |   -0.99 2558 |   -7.83 2174 |  Howard
2567  Leila Nunez               =  -1.84      372  |   -1.32 2668 |   -0.52 2136 |  -13.09 2515 |  LIU
2568  Tyla Heard                =  -1.84      353  |   -1.12 2539 |   -0.72 2306 |  -11.06 2392 |  Akron
2569  Achol Agok                =  -1.84      322  |   -2.41 3101 |   +0.57 1077 |   -3.34 1803 |  UMass Lowell
2570  Alyssa Bowen              =  -1.84      143  |   -0.60 2125 |   -1.24 2733 |  -19.56 2821 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Jadyn Fife                =  -1.84      204  |   -0.44 1985 |   -1.41 2810 |   -9.49 2277 |  East Texas A&M
2572  Zoe Guice                 =  -1.85      240  |   -0.59 2120 |   -1.25 2742 |  -18.43 2759 |  Eastern Mich.
2573  Emmanuelle Kaldjob        =  -1.85      185  |   -0.94 2398 |   -0.91 2502 |  -24.44 2985 |  Chicago St.
2574  Tyler Edwards             =  -1.85      225  |   -0.94 2399 |   -0.91 2501 |  -10.51 2346 |  Loyola Maryland
2575  Alli Harness              =  -1.85      132  |   -1.66 2838 |   -0.19 1826 |  -11.23 2408 |  Western Mich.
2576  Olivia Grgicevich Lassey  =  -1.85      302  |   -0.63 2149 |   -1.23 2725 |   -9.80 2289 |  Manhattan
2577  Deborah Orianegbena       =  -1.85      318  |   -0.04 1598 |   -1.81 2969 |  -16.02 2651 |  South Alabama
2578  Atreonia Garner           =  -1.86      110  |   -1.63 2816 |   -0.23 1868 |  -22.12 2909 |  Little Rock
2579  Reneyia Pickering         =  -1.86      250  |   -0.10 1645 |   -1.76 2954 |  -13.58 2532 |  Lafayette
2580  Hannah Wallace            =  -1.86      177  |   -1.86 2943 |   +0.00 1619 |  -10.29 2333 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Maddie Rice               =  -1.86      303  |   -0.02 1583 |   -1.84 2978 |   -1.71 1663 |  UMass Lowell
2582  Ebba Zalamans             =  -1.86      218  |   -0.41 1962 |   -1.45 2831 |  -15.27 2624 |  West Florida
2583  Maggie Hartwig            =  -1.87      122  |   -0.52 2051 |   -1.36 2789 |  -15.07 2613 |  South Dakota St.
2584  Paris Bass                =  -1.87      140  |   -2.34 3091 |   +0.47 1151 |  -22.23 2915 |  Chicago St.
2585  Kayden Clark              =  -1.87      250  |   -0.77 2262 |   -1.10 2646 |  -17.36 2721 |  Le Moyne
2586  Millie Perry              =  -1.88      164  |   -0.09 1636 |   -1.79 2961 |   -6.41 2069 |  Rider
2587  Hailey Smith              =  -1.88      281  |   -1.35 2678 |   -0.53 2145 |  -12.75 2498 |  IU Indy
2588  MORGAN.COCHRAN            =  -1.88      184  |   -2.16 3043 |   +0.27 1326 |  -14.97 2610 |  South Carolina St.
2589  Shaila Forman             =  -1.88      298  |   -0.64 2154 |   -1.25 2740 |   -9.41 2274 |  Lamar University
2590  Ana Conde                 =  -1.89      197  |   -1.10 2517 |   -0.79 2383 |  -15.97 2648 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Kyaija Stewart            =  -1.89      173  |   -1.26 2634 |   -0.64 2238 |  -18.99 2793 |  Presbyterian
2592  Avery Knapp               =  -1.89      126  |   -0.76 2260 |   -1.13 2662 |  -24.98 3002 |  Cal Poly
2593  Asiah Baxter              =  -1.89      230  |   -0.93 2386 |   -0.96 2540 |   -8.18 2199 |  Ohio
2594  Lea Nadolny               =  -1.90      304  |   -2.26 3071 |   +0.37 1239 |  -14.00 2553 |  ULM
2595  Feryal Defne Atli         =  -1.90      264  |   +0.68 1024 |   -2.58 3143 |  -10.89 2372 |  App State
2596  Jada Bates                =  -1.90      257  |   -0.75 2249 |   -1.15 2677 |  -11.71 2437 |  N.C. A&T
2597  Jarius Powers             =  -1.90      264  |   -1.52 2765 |   -0.38 1999 |  -11.53 2425 |  Lindenwood
2598  Tyana Walker              =  -1.90      340  |   -0.74 2236 |   -1.17 2683 |   +1.50 1367 |  Elon
2599  Rhianna Battles           =  -1.91      171  |   -1.36 2683 |   -0.55 2163 |  -17.82 2739 |  Jackson St.
2600  Ashantay Noble            =  -1.91      235  |   -1.85 2941 |   -0.06 1683 |  -13.60 2533 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Janette Aarnio            =  -1.91      427  |   +0.43 1199 |   -2.34 3111 |  -16.19 2665 |  UTRGV
2602  Amijah Price              =  -1.91      300  |   -0.47 2013 |   -1.44 2827 |   -7.83 2175 |  Louisiana
2603  Rissi Smith               =  -1.91      116  |   -0.16 1716 |   -1.75 2950 |  -25.55 3017 |  Stonehill
2604  Paige Lofing              =  -1.91      239  |   -0.06 1613 |   -1.85 2987 |  -12.69 2494 |  Montana
2605  Ashley Childers           =  -1.92      204  |   -0.67 2185 |   -1.24 2732 |  -10.95 2379 |  Cornell
2606  Mason Borcherding         =  -1.92      179  |   -0.46 2001 |   -1.46 2839 |   -3.13 1783 |  Boise St.
2607  Dianna Blake              =  -1.92      230  |   -1.69 2858 |   -0.23 1864 |  -26.09 3029 |  N.C. Central
2608  Nia Coleman               =  -1.92      354  |   -0.54 2080 |   -1.38 2800 |  -12.00 2457 |  West Florida
2609  Valerie Norwood           =  -1.92      135  |   -2.00 2996 |   +0.08 1546 |  -14.27 2568 |  New Mexico
2610  Sara Barhoum              =  -1.93      268  |   -0.82 2307 |   -1.11 2650 |  -20.64 2860 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Danyelle London           =  -1.93      131  |   -1.37 2695 |   -0.56 2168 |   -1.37 1627 |  UIC
2612  Lily Deng Lual            =  -1.93      108  |   -1.63 2821 |   -0.30 1924 |  -33.56 3141 |  Niagara
2613  Kennedy Horton            =  -1.93      177  |   -0.72 2228 |   -1.21 2713 |  -21.97 2902 |  UT Martin
2614  Yolanda Floyd             =  -1.94      269  |   -0.52 2056 |   -1.42 2816 |  -17.32 2718 |  Presbyterian
2615  Kayla Stidham             =  -1.94      138  |   -1.13 2547 |   -0.81 2404 |   -6.55 2079 |  Bowling Green
2616  Cece McNair               =  -1.94      182  |   -0.59 2111 |   -1.35 2788 |  -12.70 2495 |  Milwaukee
2617  Madison Johnson           =  -1.95      250  |   -2.09 3021 |   +0.14 1476 |  -18.54 2766 |  CSU Bakersfield
2618  Ciona Wells               =  -1.95      199  |   -1.74 2890 |   -0.21 1852 |  -15.41 2630 |  North Dakota
2619  Audrey Bhesania           =  -1.96      211  |   -1.36 2689 |   -0.59 2199 |  -16.11 2657 |  Saint Mary's (CA)
2620  Kelsey Langston           =  -1.96      248  |   -2.27 3074 |   +0.32 1287 |  -12.03 2459 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Lexi Salazar              =  -1.96      221  |   -0.28 1838 |   -1.68 2921 |  -11.44 2419 |  American
2622  Victoria Baker            =  -1.96      412  |   -0.29 1846 |   -1.68 2919 |  -11.99 2456 |  Denver
2623  Ne'vaeh Buntley           =  -1.96      247  |   -0.65 2161 |   -1.32 2774 |  -17.21 2714 |  Jackson St.
2624  Lauren Walker             =  -1.97      157  |   -0.98 2421 |   -0.99 2559 |  -16.89 2696 |  UNI
2625  Susan Fahnbulleh          =  -1.97      254  |   -1.19 2585 |   -0.78 2371 |  -21.98 2903 |  Southeastern La.
2626  Cece Bonner               =  -1.97      313  |   -0.12 1677 |   -1.85 2983 |  -13.97 2552 |  Oakland
2627  Ana Oliveira Dias         =  -1.97      274  |   -0.84 2328 |   -1.13 2663 |  -15.60 2639 |  Georgia St.
2628  Cameron McNamara          =  -1.97      297  |   -1.31 2664 |   -0.66 2257 |   +1.69 1349 |  Bryant
2629  Draya Wacker              =  -1.98      111  |   -0.34 1894 |   -1.64 2909 |  -11.56 2430 |  Weber St.
2630  Summer Faleafa            =  -1.98      271  |   -1.68 2851 |   -0.30 1922 |  -12.67 2491 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Hana Predojevic           =  -1.98      372  |   +0.28 1322 |   -2.26 3097 |  -17.52 2725 |  Campbell
2632  Miracle Akpotayobo        =  -1.98      111  |   -1.18 2580 |   -0.80 2392 |  -27.54 3070 |  Alabama A&M
2633  Kiara Williams            =  -1.99      257  |   -1.11 2528 |   -0.88 2474 |   -9.71 2285 |  La Salle
2634  Alma Rashelbach           =  -1.99      141  |   -2.38 3096 |   +0.39 1217 |  -27.57 3072 |  Northern Ky.
2635  Dalayja Hurt-Floyd        =  -1.99      186  |   -1.98 2983 |   -0.01 1636 |  -36.52 3163 |  Southern U.
2636  Adriana Blazquez          =  -1.99      336  |   -0.78 2277 |   -1.21 2709 |   -6.73 2088 |  SIUE
2637  Matilde Motta             =  -2.01      201  |   -1.65 2832 |   -0.36 1967 |  -15.38 2629 |  McNeese
2638  Saniah Tyler              =  -2.01      225  |   -1.91 2962 |   -0.09 1732 |  -14.41 2574 |  Lindenwood
2639  Kyara Champagne           =  -2.01      211  |   -0.26 1804 |   -1.75 2948 |  -26.46 3043 |  Chicago St.
2640  Erin Edmonds              =  -2.01      297  |   -1.31 2660 |   -0.70 2290 |   -0.24 1526 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jayden Terry              =  -2.01      332  |   +0.45 1186 |   -2.46 3128 |  -18.67 2778 |  Wright St.
2642  Ava Stoller               =  -2.01      444  |   -1.40 2713 |   -0.61 2209 |  -17.00 2706 |  Eastern Ill.
2643  Kambili Nelson            =  -2.02      156  |   -1.16 2560 |   -0.86 2459 |  -23.80 2965 |  Mississippi Val.
2644  Hannah Richardson         =  -2.02      154  |   -0.29 1851 |   -1.73 2936 |  -19.20 2800 |  Lipscomb
2645  Arlisha Boston            =  -2.02      125  |   -1.62 2810 |   -0.40 2020 |  -13.64 2536 |  Hampton
2646  Chloe Donnell             =  -2.02      242  |   -1.00 2435 |   -1.03 2603 |  -22.12 2910 |  Northwestern St.
2647  Malohni Warren            =  -2.03      189  |   -1.00 2436 |   -1.03 2604 |  -17.24 2716 |  CSU Bakersfield
2648  Jade Hamilton-Gill        =  -2.03      197  |   -0.93 2385 |   -1.10 2641 |  -26.83 3053 |  Chicago St.
2649  Anna Lassan               =  -2.03      147  |   -1.04 2472 |   -0.99 2563 |  -14.25 2566 |  Detroit Mercy
2650  Ava Miller                =  -2.03      120  |   -2.60 3136 |   +0.57 1073 |   -8.35 2211 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Laia Monclova             =  -2.03      412  |   -1.28 2641 |   -0.76 2350 |  -12.47 2477 |  Denver
2652  Ryan Oldaker              =  -2.03      251  |   -1.71 2875 |   -0.32 1938 |   -9.91 2296 |  Marist
2653  Kayla Lorenz              =  -2.03      273  |   -0.90 2366 |   -1.13 2665 |  -11.80 2443 |  San Jose St.
2654  Kamryn Kitchen            =  -2.04      346  |   -0.28 1843 |   -1.75 2949 |   -6.36 2065 |  Coastal Carolina
2655  Breasia Coit              =  -2.04      114  |   -0.90 2363 |   -1.14 2672 |  -24.18 2978 |  Florida A&M
2656  Aeris Macon               =  -2.04      215  |   -0.99 2428 |   -1.06 2617 |  -23.35 2948 |  Grambling
2657  Kelyn Johnson             =  -2.04      162  |   -0.94 2395 |   -1.10 2645 |  -23.27 2946 |  Evansville
2658  NyAsia McKelvey           =  -2.05      279  |   -2.16 3042 |   +0.11 1510 |  -16.86 2694 |  Central Conn. St.
2659  Ava Lamonica              =  -2.05      412  |   -1.64 2827 |   -0.41 2027 |  -10.96 2385 |  Buffalo
2660  Lilly Amor                =  -2.05      328  |   +0.89  867 |   -2.94 3180 |   -2.43 1717 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Charlese McClendon        =  -2.05      225  |   -1.51 2763 |   -0.54 2153 |  -15.97 2647 |  Alabama St.
2662  Kailani Lindsey           =  -2.06      232  |   -0.76 2254 |   -1.30 2764 |   -3.77 1836 |  Eastern Ky.
2663  Konstantina Mantziori     =  -2.07      292  |   -1.01 2446 |   -1.06 2620 |  -11.96 2453 |  Lindenwood
2664  Amaya Robinson            =  -2.07      184  |   +0.68 1023 |   -2.75 3164 |   -7.82 2173 |  Duquesne
2665  Laniah Davis              =  -2.07      163  |   -1.24 2624 |   -0.83 2424 |  -14.34 2570 |  NIU
2666  McKayla Miller            =  -2.08      361  |   -0.96 2410 |   -1.12 2653 |  -14.28 2569 |  Lipscomb
2667  Meioshe Mason             =  -2.08      215  |   -1.07 2495 |   -1.01 2588 |  -19.39 2815 |  Eastern Ill.
2668  Dasia Hyams               =  -2.08      380  |   -0.75 2247 |   -1.34 2780 |  -16.15 2661 |  Houston Christian
2669  Olivia Johnson            =  -2.10      150  |   -2.40 3100 |   +0.30 1305 |  -18.73 2780 |  UNC Asheville
2670  Abby Eller                =  -2.10      120  |   -1.76 2900 |   -0.34 1952 |  -21.24 2878 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Olivia Vick               =  -2.11      176  |   +0.46 1181 |   -2.56 3139 |  -21.34 2881 |  Merrimack
2672  Haylie Adamski            =  -2.11      310  |   -1.33 2672 |   -0.78 2370 |  -14.66 2594 |  Lafayette
2673  Graecyn Parahi            =  -2.12      246  |   -1.40 2711 |   -0.72 2307 |  -17.79 2736 |  UC Riverside
2674  Kailee Beaudion-Foliaki   =  -2.12      216  |   -0.44 1986 |   -1.68 2922 |   -6.01 2038 |  Northeastern
2675  Anna Rodgers              =  -2.13      263  |   -1.98 2984 |   -0.15 1784 |  -23.57 2955 |  Bellarmine
2676  Kaliya Perry              =  -2.13      292  |   -1.23 2620 |   -0.90 2494 |  -21.05 2870 |  UMES
2677  ALEX.CROUSE               =  -2.13      239  |   -1.05 2485 |   -1.08 2631 |  -10.82 2363 |  SFA
2678  Mya Crawford              =  -2.13      315  |   -1.10 2525 |   -1.03 2605 |   -9.45 2276 |  Drake
2679  Kristina Rakotobe         =  -2.13      210  |   -1.35 2679 |   -0.78 2375 |   -8.57 2221 |  UNC Greensboro
2680  Megan Rullo               =  -2.14      100  |   -1.45 2730 |   -0.69 2284 |  -10.99 2389 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Maya Zilbershlag          =  -2.14      164  |   -1.18 2573 |   -0.97 2544 |   -4.33 1892 |  Purdue
2682  Tylissa Henderson         =  -2.15      268  |   -0.64 2157 |   -1.51 2859 |  -23.00 2940 |  Grambling
2683  Ashanti Dias              =  -2.15      229  |   -0.88 2348 |   -1.27 2751 |  -19.23 2801 |  Long Beach St.
2684  Morane Dossou             =  -2.15      250  |   -0.28 1834 |   -1.87 2992 |   -7.02 2107 |  UT Arlington
2685  Riley Stoker              =  -2.15      133  |   -0.19 1748 |   -1.97 3019 |  -13.82 2546 |  App State
2686  Niveya Henley             =  -2.16      233  |   -0.10 1650 |   -2.06 3039 |  -17.89 2743 |  Saint Mary's (CA)
2687  Frode Flos van der Schans =  -2.16      146  |   -2.05 3011 |   -0.12 1752 |  -10.13 2318 |  FIU
2688  Madisyn Moore-Nicholson   =  -2.17      171  |   -1.38 2700 |   -0.79 2379 |  -14.58 2591 |  American
2689  Stella Allison            =  -2.17      341  |   -2.22 3058 |   +0.05 1568 |  -18.02 2746 |  Northwestern St.
2690  Falon Bedke               =  -2.17      123  |   -2.58 3133 |   +0.41 1193 |   -4.96 1953 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Katie Ledden              =  -2.17      100  |   -1.72 2884 |   -0.45 2067 |  -19.45 2818 |  Sacred Heart
2692  Makylah Moore             =  -2.17      300  |   -0.32 1873 |   -1.86 2989 |  -20.29 2848 |  UMES
2693  Maddy Rendall             =  -2.18      128  |   -0.12 1676 |   -2.05 3038 |  -15.58 2638 |  West Florida
2694  Hannah Smith              =  -2.18      340  |   -0.12 1666 |   -2.06 3040 |  -11.46 2422 |  Troy
2695  Missy Nuku                =  -2.18      262  |   -2.67 3147 |   +0.49 1122 |  -10.42 2343 |  Sacred Heart
2696  Riley Rismiller           =  -2.18      241  |   -0.48 2021 |   -1.70 2925 |  -19.04 2794 |  Kent St.
2697  Payton Dunbar             =  -2.18      243  |   -0.16 1713 |   -2.02 3031 |  -10.97 2386 |  Providence
2698  Riley Talbert             =  -2.18      317  |   -0.53 2068 |   -1.65 2911 |  -14.83 2605 |  Kennesaw St.
2699  Madison Butcher           =  -2.18      137  |   -1.57 2789 |   -0.61 2212 |  -24.21 2979 |  Cal Poly
2700  Meja Jägerskog            =  -2.19      126  |   -0.29 1845 |   -1.91 3001 |   -8.60 2224 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jawelle Daquin            =  -2.19      161  |   -2.02 3003 |   -0.17 1809 |  -28.63 3089 |  Central Mich.
2702  Laura Vera Ramirez        =  -2.19      352  |   -1.23 2619 |   -0.96 2535 |  -11.73 2440 |  New Haven
2703  Genesis Harris            =  -2.20      231  |   -2.28 3077 |   +0.08 1544 |  -20.60 2858 |  Tennessee St.
2704  Nicole Willardson         =  -2.20      236  |   -1.03 2467 |   -1.18 2686 |   -7.35 2133 |  Weber St.
2705  Noa Lopez Tallon          =  -2.21      261  |   -1.38 2701 |   -0.83 2426 |   -8.80 2233 |  UAlbany
2706  Jayda Maves               =  -2.21      262  |   -1.74 2892 |   -0.47 2092 |  -14.66 2596 |  North Dakota
2707  Alia Cordone              =  -2.22      101  |   -2.00 2993 |   -0.22 1862 |  -10.20 2323 |  New Hampshire
2708  Dakota Alston             =  -2.22      135  |   -1.82 2925 |   -0.40 2019 |  -31.05 3113 |  Morgan St.
2709  Emmanuelle Broude         =  -2.22      166  |   -1.47 2748 |   -0.75 2335 |  -17.22 2715 |  Wofford
2710  Kate McGinnis             =  -2.22      195  |   -0.35 1905 |   -1.87 2991 |  -14.40 2573 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kyra Taylor               =  -2.23      151  |   -1.68 2847 |   -0.55 2162 |  -14.77 2602 |  Winthrop
2712  Maya Summerville          =  -2.23      142  |   -1.50 2760 |   -0.73 2312 |  -10.91 2375 |  Northeastern
2713  Kiera Neal                =  -2.24      160  |   -1.24 2621 |   -1.00 2572 |  -10.50 2345 |  Bethune-Cookman
2714  Finley Kennedy            =  -2.24      321  |   -1.23 2617 |   -1.01 2578 |  -13.88 2549 |  West Florida
2715  Carley Voce               =  -2.24      116  |   -1.41 2714 |   -0.84 2435 |  -25.39 3012 |  Lafayette
2716  Azjah Reeves              =  -2.24      251  |   -1.00 2438 |   -1.25 2739 |  -19.11 2797 |  Presbyterian
2717  Erin Maguire              =  -2.25      243  |   -0.30 1857 |   -1.95 3014 |  -19.47 2819 |  UTRGV
2718  Brooke Paquette           =  -2.25      337  |   -1.43 2723 |   -0.81 2408 |  -22.48 2925 |  Stonehill
2719  Evelyn Tounkara           =  -2.25      357  |   -0.81 2298 |   -1.44 2828 |  -15.44 2631 |  Saint Mary's (CA)
2720  Fleur Gamal               =  -2.25      205  |   -1.60 2804 |   -0.65 2253 |  -15.05 2612 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kylie Morris              =  -2.26      176  |   -1.04 2479 |   -1.21 2714 |  -18.24 2752 |  LIU
2722  Sumayah McIntosh          =  -2.27      146  |   -2.33 3087 |   +0.07 1555 |  -24.36 2984 |  Alabama A&M
2723  Chasity Wilson            =  -2.27      195  |   -1.39 2706 |   -0.88 2469 |  -25.51 3016 |  UMES
2724  Maliyah Lofton            =  -2.27      261  |   -1.76 2899 |   -0.51 2124 |   -5.02 1958 |  Mercer
2725  Nyodie Guerard            =  -2.28      363  |   -2.35 3092 |   +0.07 1551 |  -21.53 2888 |  Mount St. Mary's
2726  Iriona Gravley            =  -2.28      171  |   -1.02 2461 |   -1.26 2745 |  -22.01 2904 |  FDU
2727  Carla Subirats            =  -2.28      253  |   -2.60 3134 |   +0.31 1291 |   -8.21 2202 |  UMass Lowell
2728  Kyera Thornsbury          =  -2.28      310  |   -0.25 1799 |   -2.03 3034 |   -9.56 2281 |  Jacksonville St.
2729  Kimora Fagan              =  -2.29      131  |   -0.73 2229 |   -1.56 2877 |  -16.34 2669 |  Kansas City
2730  Na'Kayjah Holman          =  -2.29      120  |   -0.80 2292 |   -1.49 2852 |  -22.22 2913 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Leah Bullard              =  -2.29      210  |   -1.63 2815 |   -0.67 2264 |  -18.99 2792 |  Northern Ariz.
2732  Carlotta Cocuzza          =  -2.30      183  |   -1.22 2610 |   -1.07 2626 |  -11.80 2444 |  CSUN
2733  Aaliyah Smith             =  -2.30      342  |   -0.01 1569 |   -2.29 3103 |  -17.36 2720 |  Northern Ariz.
2734  Alexis Davis              =  -2.30      262  |   -1.37 2693 |   -0.93 2521 |  -19.71 2828 |  Norfolk St.
2735  Mariah Reed-Jones         =  -2.30      224  |   -1.56 2781 |   -0.75 2334 |  -24.23 2981 |  Mississippi Val.
2736  Ana Milanovic             =  -2.30      166  |   -1.61 2805 |   -0.70 2289 |   -8.34 2209 |  LMU (CA)
2737  Dalanna Carter            =  -2.31      362  |   -0.67 2181 |   -1.64 2908 |  -11.45 2420 |  Old Dominion
2738  Paris Locke               =  -2.31      268  |   -1.48 2750 |   -0.83 2422 |  -11.46 2421 |  N.C. A&T
2739  India McMahon             =  -2.31      127  |   -1.08 2507 |   -1.23 2727 |  -18.64 2775 |  Northwestern St.
2740  Karly Fischer             =  -2.32      244  |   -2.10 3026 |   -0.22 1855 |  -11.55 2427 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Claire Gregwer            =  -2.32      437  |   -0.75 2243 |   -1.57 2881 |   -3.93 1851 |  Purdue Fort Wayne
2742  Ysabella Von Seipler      =  -2.32      169  |   -1.02 2462 |   -1.29 2761 |  -24.61 2991 |  Cal Poly
2743  Dresha Moore              =  -2.32      314  |   -1.44 2728 |   -0.87 2468 |  -16.91 2700 |  CSU Bakersfield
2744  Shayla Cordis             =  -2.32      156  |   -0.99 2427 |   -1.33 2779 |  -23.62 2957 |  Northern Ariz.
2745  Zoe Mesuch                =  -2.32      433  |   +0.26 1330 |   -2.58 3144 |  -10.81 2359 |  Navy
2746  Chelsea Dike              =  -2.33      112  |   -1.59 2801 |   -0.74 2328 |  -15.48 2633 |  East Carolina
2747  Mariah Hardy              =  -2.33      206  |   -1.69 2857 |   -0.64 2242 |  -11.27 2413 |  Bucknell
2748  Heidi Smith               =  -2.33      348  |   -1.72 2879 |   -0.61 2219 |  -16.40 2671 |  Morehead St.
2749  Jesslynn Jalomo           =  -2.33      191  |   -1.08 2505 |   -1.25 2743 |  -16.58 2683 |  UTRGV
2750  Jayci Allen               =  -2.33      359  |   -0.96 2413 |   -1.37 2796 |   -7.64 2158 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kayla Lindsey             =  -2.33      262  |   -1.78 2904 |   -0.56 2169 |  -13.88 2548 |  ULM
2752  Sydney Postell            =  -2.34      162  |   -1.55 2779 |   -0.78 2376 |  -22.44 2923 |  Le Moyne
2753  Charlotte Abraham         =  -2.34      404  |   -1.45 2732 |   -0.89 2482 |   -7.79 2172 |  Washington St.
2754  Sumer Lee                 =  -2.34      232  |   -1.44 2725 |   -0.91 2499 |  -18.51 2764 |  Cal Poly
2755  Molly Joyce               =  -2.34      348  |   -1.36 2684 |   -0.98 2555 |   -1.46 1634 |  South Dakota
2756  Nevaeh Dickman            =  -2.34      468  |   -1.25 2630 |   -1.09 2639 |  -17.25 2717 |  Eastern Ill.
2757  Natalia Williams          =  -2.35      204  |   -0.15 1705 |   -2.20 3077 |  -12.32 2471 |  Indiana St.
2758  Taylor Barner             =  -2.35      246  |   -1.11 2533 |   -1.24 2734 |  -11.34 2414 |  Providence
2759  McKenna Hoyt              =  -2.35      103  |   -1.21 2601 |   -1.15 2673 |  -21.58 2890 |  Longwood
2760  Peyton Olufson            =  -2.35      116  |   -0.77 2267 |   -1.58 2887 |  -10.34 2336 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Wesleigh Fergsuon         =  -2.36      172  |   -0.51 2047 |   -1.85 2984 |  -22.51 2929 |  Mount St. Mary's
2762  Kylani Rookstool          =  -2.36      433  |   -0.10 1646 |   -2.26 3099 |  -16.15 2662 |  Utah St.
2763  Jessica Wangolo           =  -2.36      161  |   -1.14 2556 |   -1.22 2721 |  -22.07 2908 |  Le Moyne
2764  Hannah Fields             =  -2.37      323  |   -1.63 2817 |   -0.74 2326 |  -17.51 2722 |  Houston Christian
2765  Savannah Davis            =  -2.37      378  |   -0.11 1663 |   -2.25 3095 |   -6.40 2068 |  Tennessee Tech
2766  Avari Berry               =  -2.37      427  |   -0.65 2170 |   -1.71 2933 |  -10.83 2364 |  McNeese
2767  Angie Smith               =  -2.37      267  |   -2.49 3120 |   +0.11 1505 |  -16.37 2670 |  Oakland
2768  Kayla Solomon             =  -2.37      352  |   -1.93 2968 |   -0.44 2062 |   -5.02 1956 |  UMass Lowell
2769  Liz Udeze                 =  -2.37      151  |   -0.13 1689 |   -2.24 3092 |  -16.90 2699 |  Hawaii
2770  Jameela James             =  -2.38      147  |   -1.28 2645 |   -1.10 2644 |  -11.68 2435 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Ryan Davis                =  -2.38      214  |   -1.28 2646 |   -1.10 2643 |  -14.82 2604 |  Queens (NC)
2772  Maria Kealy               =  -2.39      249  |   -0.27 1816 |   -2.12 3049 |  -11.92 2449 |  Quinnipiac
2773  Cadence Dykstra           =  -2.39      277  |   -2.34 3089 |   -0.06 1690 |  -14.55 2588 |  Lindenwood
2774  Olivia Poulivaati         =  -2.39      296  |   -0.89 2356 |   -1.51 2860 |  -13.22 2521 |  Nevada
2775  Jailyn Williams           =  -2.39      351  |   -1.71 2868 |   -0.69 2280 |   -4.93 1949 |  Ga. Southern
2776  Dylan Tse                 =  -2.40      119  |   -2.15 3040 |   -0.25 1883 |  -23.25 2945 |  UC Riverside
2777  Alexa Hocevar             =  -2.40      371  |   -1.22 2605 |   -1.18 2692 |   -4.48 1915 |  Cleveland St.
2778  Simone Pugh-Greaves       =  -2.40      100  |   -2.33 3086 |   -0.07 1702 |  -24.59 2989 |  New Haven
2779  Summer Henderson          =  -2.40      104  |   -1.91 2957 |   -0.49 2109 |  -21.69 2893 |  Winthrop
2780  Laura Frances Willis      =  -2.40      250  |   -1.60 2802 |   -0.80 2394 |  -18.98 2790 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Jaida Cameron             =  -2.40      186  |   -1.11 2535 |   -1.29 2759 |  -23.40 2950 |  UMES
2782  Myla Benton               =  -2.40      175  |   -1.18 2583 |   -1.22 2719 |  -10.22 2326 |  Temple
2783  Lily Esparza              =  -2.40      142  |   -1.22 2608 |   -1.18 2691 |  -21.62 2891 |  Denver
2784  Laia Izquierdo Altimira   =  -2.41      225  |   -1.87 2946 |   -0.54 2155 |  -10.92 2376 |  Manhattan
2785  Meegan Fahy               =  -2.41      337  |   -0.97 2417 |   -1.44 2825 |   -4.52 1918 |  Purdue Fort Wayne
2786  Sara Menendez             =  -2.41      117  |   -0.83 2320 |   -1.58 2888 |  -25.14 3007 |  Gardner-Webb
2787  Zoie Lofton               =  -2.42      103  |   -1.57 2785 |   -0.85 2448 |  -31.22 3116 |  Stetson
2788  Amanda Ajobiewe           =  -2.42      310  |   -1.21 2597 |   -1.22 2716 |   -0.95 1595 |  Georgetown
2789  Imani Warren              =  -2.42      286  |   -1.74 2888 |   -0.69 2277 |   -4.13 1869 |  UTEP
2790  Sophia Priestley          =  -2.43      155  |   -1.61 2806 |   -0.82 2410 |  -31.82 3126 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Dekyra Mitchell           =  -2.43      160  |   -1.14 2557 |   -1.29 2760 |  -34.03 3147 |  Alcorn
2792  Chazlyn Dettor            =  -2.43      240  |   -0.81 2299 |   -1.62 2902 |  -18.73 2779 |  UTRGV
2793  Amarah Streiff            =  -2.43      257  |   -1.03 2465 |   -1.41 2812 |  -13.15 2517 |  Colgate
2794  Ana Zesati                =  -2.44      201  |   -0.99 2430 |   -1.45 2829 |  -14.54 2586 |  Manhattan
2795  Savannah Stoker           =  -2.44      323  |   +0.61 1070 |   -3.05 3185 |  -14.84 2606 |  Utah Tech
2796  Mia Jordan                =  -2.44      202  |   -2.00 2994 |   -0.45 2069 |  -10.93 2378 |  Fla. Atlantic
2797  Claudia Marina Gonzalez   =  -2.45      241  |   -1.31 2663 |   -1.14 2667 |  -22.80 2937 |  Merrimack
2798  Julia Hall                =  -2.45      315  |   -1.09 2514 |   -1.36 2791 |  -10.55 2350 |  IU Indy
2799  Ane Valle                 =  -2.45      332  |   -2.43 3109 |   -0.02 1642 |  -10.12 2316 |  FDU
2800  Ndeye Sokhna Konteye      =  -2.46      107  |   -1.69 2853 |   -0.77 2366 |  -18.33 2754 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Aaliyah Gayles            =  -2.46      322  |   -0.58 2105 |   -1.89 2996 |  -19.45 2817 |  Utah St.
2802  Aaliyah Grant             =  -2.47      256  |   -1.84 2935 |   -0.63 2230 |  -26.14 3033 |  N.C. Central
2803  Sol Depetris              =  -2.48      199  |   -0.52 2054 |   -1.96 3017 |  -11.09 2395 |  Bowling Green
2804  Anna Campanelli           =  -2.48      228  |   -1.59 2799 |   -0.90 2493 |  -20.17 2844 |  Kent St.
2805  Gemma Wichmann            =  -2.49      208  |   -1.74 2889 |   -0.75 2336 |  -14.70 2600 |  Loyola Chicago
2806  Hedda Hakanson            =  -2.49      135  |   -1.53 2769 |   -0.96 2536 |  -11.07 2393 |  UMass Lowell
2807  Avery Simmons             =  -2.49      132  |   -0.89 2355 |   -1.61 2900 |  -17.91 2744 |  Loyola Maryland
2808  Kamora Morgan             =  -2.49      273  |   -1.02 2454 |   -1.48 2849 |  -21.48 2885 |  Morehead St.
2809  Bojana Radnjic            =  -2.50      260  |   -2.24 3065 |   -0.26 1890 |   -6.17 2054 |  Idaho St.
2810  Kensley Feltner           =  -2.50      413  |   -0.61 2131 |   -1.89 2999 |  -18.18 2750 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Tanavia Turpin            =  -2.50      322  |   -2.19 3053 |   -0.31 1932 |  -13.71 2540 |  New Haven
2812  Arissa Jenkins            =  -2.50       99  |   -1.21 2599 |   -1.30 2762 |  -23.51 2951 |  Kennesaw St.
2813  Celina Vilcinskas         =  -2.51      220  |   -2.16 3044 |   -0.35 1964 |  -27.41 3067 |  Charleston So.
2814  Olivia Austin             =  -2.51      269  |   -2.60 3137 |   +0.09 1536 |   -9.36 2270 |  Dartmouth
2815  Kaitlyn Adams             =  -2.51      277  |   -1.75 2897 |   -0.76 2354 |  -33.51 3139 |  Texas Southern
2816  Jordyn Coleman            =  -2.52      119  |   -1.39 2707 |   -1.12 2660 |  -20.47 2854 |  Delaware
2817  Tyra Robinson             =  -2.52      173  |   -1.85 2938 |   -0.68 2269 |  -13.02 2511 |  SIUE
2818  Kamryn Wilson             =  -2.53      316  |   -0.95 2400 |   -1.58 2889 |   -7.76 2168 |  Lamar University
2819  Keanna Coburn             =  -2.53      160  |   -1.47 2745 |   -1.06 2619 |  -26.06 3027 |  Mississippi Val.
2820  Kate Donovan              =  -2.53      217  |   -1.54 2774 |   -0.99 2564 |   -4.07 1863 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  London Harris             =  -2.54      167  |   -1.48 2752 |   -1.06 2618 |  -17.63 2728 |  North Dakota
2822  Taylor Swanson            =  -2.54      221  |   -2.62 3139 |   +0.08 1539 |  -20.28 2847 |  UC Riverside
2823  CC Quigley                =  -2.54      123  |   -2.15 3039 |   -0.39 2010 |  -21.67 2892 |  Lipscomb
2824  Kalise Hill               =  -2.54      278  |   -0.61 2137 |   -1.93 3008 |  -22.64 2933 |  UMES
2825  MADDIE.PENNEY             =  -2.54      307  |   -1.49 2756 |   -1.05 2616 |  -18.59 2771 |  UT Martin
2826  Kylah Silver              =  -2.54      252  |   -2.55 3130 |   +0.01 1610 |  -10.04 2310 |  Providence
2827  Sini Luukkonen            =  -2.55      343  |   -0.56 2095 |   -1.98 3021 |  -16.89 2697 |  Kent St.
2828  Teniesha Clarke           =  -2.55      219  |   -1.05 2480 |   -1.50 2855 |  -15.30 2627 |  Akron
2829  Olivia Hilliard           =  -2.55      211  |   -1.19 2592 |   -1.36 2790 |   -7.75 2166 |  East Carolina
2830  Venla Ulander             =  -2.55      249  |   -2.03 3007 |   -0.52 2135 |  -10.84 2366 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Remy Hearn                =  -2.56      195  |   -1.71 2870 |   -0.85 2446 |  -26.72 3051 |  Houston Christian
2832  Summer Davis              =  -2.56      315  |   -1.81 2920 |   -0.75 2338 |  -23.66 2959 |  Central Mich.
2833  Kailee Bransford          =  -2.56      169  |   -1.69 2855 |   -0.87 2467 |  -19.30 2810 |  Akron
2834  Natiah Nelson             =  -2.56      248  |   -1.65 2834 |   -0.91 2508 |   -7.18 2120 |  Toledo
2835  Avery Kelley              =  -2.57      353  |   -0.85 2335 |   -1.71 2932 |  -19.89 2837 |  Evansville
2836  Anise Geiger              =  -2.57      188  |   -0.08 1634 |   -2.48 3129 |  -34.23 3150 |  Delaware St.
2837  Amaris Timmons            =  -2.57      123  |   -1.58 2794 |   -0.99 2560 |  -14.14 2563 |  Purdue Fort Wayne
2838  Kyla Hayes                =  -2.57      269  |   -0.27 1824 |   -2.30 3105 |   -3.11 1779 |  St. Bonaventure
2839  Lina Fimbo                =  -2.58      318  |   -1.18 2576 |   -1.40 2808 |  -19.61 2823 |  UTRGV
2840  Ophelia Powell            =  -2.59      117  |   -0.98 2424 |   -1.60 2897 |  -24.82 2999 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Kayten Donley             =  -2.59      450  |   -0.38 1935 |   -2.21 3080 |  -14.57 2589 |  Oral Roberts
2842  Teagan Colvin             =  -2.60      377  |   -1.18 2575 |   -1.42 2819 |  -20.70 2863 |  Portland St.
2843  Sydney Piekny             =  -2.60      231  |   -0.79 2283 |   -1.81 2965 |  -17.12 2711 |  North Dakota
2844  Kailani Merrell           =  -2.60      147  |   -1.98 2987 |   -0.62 2225 |   -8.72 2230 |  George Mason
2845  Nandinkhusel Nyamjav      =  -2.61      352  |   +0.33 1287 |   -2.93 3178 |  -18.65 2776 |  Tennessee St.
2846  Kellyn Hunter             =  -2.61      185  |   -1.42 2720 |   -1.19 2702 |  -25.33 3010 |  Bellarmine
2847  Candela Garcia-Escribano  =  -2.61      398  |   -2.62 3138 |   +0.00 1613 |  -17.77 2735 |  Stetson
2848  Taylor Johnson            =  -2.62      149  |   -1.66 2837 |   -0.96 2533 |  -28.03 3076 |  Central Mich.
2849  Mireia Mustaros           =  -2.62      340  |   -1.61 2807 |   -1.02 2590 |  -22.83 2938 |  Evansville
2850  Janavia Gage              =  -2.63      154  |   -2.11 3030 |   -0.51 2125 |  -12.91 2506 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Marley Jeffers            =  -2.63      236  |   -2.91 3164 |   +0.28 1321 |  -26.71 3050 |  UMES
2852  Deniya Thornton           =  -2.63      248  |   -2.36 3094 |   -0.27 1904 |  -35.43 3156 |  Southern U.
2853  Peyton Dincher            =  -2.63      133  |   -1.63 2820 |   -1.00 2570 |  -27.56 3071 |  Le Moyne
2854  Layke Fields              =  -2.64      170  |   -2.92 3166 |   +0.28 1315 |  -13.06 2512 |  Mercyhurst
2855  Dru Carlton               =  -2.64      336  |   +0.39 1236 |   -3.03 3183 |  -25.97 3025 |  Morgan St.
2856  Tre'Miyah Berry           =  -2.66      174  |   -1.48 2753 |   -1.18 2687 |  -21.48 2886 |  UNC Asheville
2857  Avery Blue                =  -2.66      145  |   -2.05 3012 |   -0.61 2214 |  -36.74 3167 |  Wagner
2858  Delora Pricop             =  -2.66      117  |   -0.69 2203 |   -1.97 3020 |  -34.70 3153 |  Northwestern St.
2859  Tove Caesar               =  -2.66      313  |   -0.61 2139 |   -2.05 3037 |  -17.80 2737 |  Houston Christian
2860  Tyra Taylor               =  -2.66      283  |   -1.26 2633 |   -1.41 2811 |  -18.36 2756 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Maryan Eniafe             =  -2.67       99  |   -1.71 2869 |   -0.96 2539 |  -22.04 2905 |  Colgate
2862  Kyori Lloyd               =  -2.67      131  |   -1.92 2964 |   -0.75 2344 |  -25.55 3018 |  UC Riverside
2863  Kenedie Haruna            =  -2.67      243  |   -1.10 2515 |   -1.58 2884 |  -19.92 2838 |  Niagara
2864  Anistan Leu               =  -2.67      217  |   -2.18 3048 |   -0.50 2112 |  -18.74 2782 |  Omaha
2865  Sidney Smith              =  -2.68      179  |   -0.51 2041 |   -2.17 3067 |  -11.59 2432 |  Elon
2866  Nisaa Muhammad            =  -2.68      179  |   -2.25 3067 |   -0.43 2057 |  -10.96 2384 |  UT Arlington
2867  Kyleigh Brown             =  -2.69      393  |   -0.26 1801 |   -2.43 3124 |  -20.38 2849 |  Portland St.
2868  Yasmine Djibril           =  -2.69      316  |   -2.14 3038 |   -0.55 2157 |  -11.15 2403 |  Canisius
2869  Grace Okih                =  -2.69      177  |   -0.99 2429 |   -1.70 2929 |  -26.46 3044 |  Wright St.
2870  Savannah Rowland          =  -2.69      171  |   -1.95 2978 |   -0.74 2330 |  -33.33 3137 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Dylande Innocent          =  -2.70      145  |   -0.78 2276 |   -1.91 3004 |  -25.08 3005 |  Presbyterian
2872  Ava Sollenne              =  -2.70      185  |   -0.68 2195 |   -2.02 3029 |  -14.07 2557 |  Quinnipiac
2873  Isys Dunphy               =  -2.71      139  |   -1.57 2787 |   -1.14 2669 |  -24.81 2998 |  Central Conn. St.
2874  Yasmeen Brightwell        =  -2.71      139  |   -0.98 2419 |   -1.73 2941 |  -26.45 3041 |  Presbyterian
2875  Alexa Washington          =  -2.71      283  |   -1.78 2906 |   -0.94 2526 |  -10.24 2328 |  North Florida
2876  Lihi Azouri               =  -2.71      211  |   -0.45 1996 |   -2.26 3098 |  -19.23 2802 |  Saint Mary's (CA)
2877  Safiyah Sugapong          =  -2.71      105  |   -2.00 2995 |   -0.72 2298 |  -25.71 3023 |  Denver
2878  Maya Anderson             =  -2.71      261  |   -1.80 2919 |   -0.91 2506 |  -12.13 2463 |  Detroit Mercy
2879  Shun'teria Anumele        =  -2.72      144  |   -1.79 2909 |   -0.93 2520 |  -29.32 3094 |  Alabama A&M
2880  Cristen Carter            =  -2.72      246  |   -1.91 2959 |   -0.81 2405 |  -22.07 2907 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Kara Bartels              =  -2.72      235  |   -2.32 3084 |   -0.40 2015 |  -26.21 3036 |  Central Mich.
2882  Taziya Harris             =  -2.72      194  |   -1.39 2708 |   -1.33 2778 |  -26.29 3038 |  Alabama A&M
2883  London Gamble             =  -2.73      251  |   -1.94 2970 |   -0.79 2385 |  -19.63 2824 |  UC Riverside
2884  Aaliyah Broadus           =  -2.73      175  |   -1.69 2854 |   -1.05 2612 |  -10.66 2354 |  Wichita St.
2885  Leah Middleton            =  -2.75      442  |   -1.02 2463 |   -1.72 2935 |  -10.32 2335 |  NIU
2886  Raven LeXander            =  -2.75      183  |   -2.01 3001 |   -0.74 2331 |  -22.06 2906 |  Stetson
2887  Bella Edwards             =  -2.76      115  |   -1.00 2440 |   -1.76 2951 |  -20.44 2851 |  Kansas City
2888  Arene Iyekekpolor         =  -2.76      153  |   -1.16 2562 |   -1.60 2899 |  -35.57 3157 |  Alcorn
2889  Cassidy Gladney           =  -2.76      253  |   -1.17 2572 |   -1.59 2894 |  -19.29 2809 |  Jackson St.
2890  Krystal Haddock           =  -2.77      227  |   -1.95 2976 |   -0.82 2413 |  -22.32 2918 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Anaja Hall                =  -2.78      117  |   -2.06 3014 |   -0.72 2303 |  -47.32 3203 |  Southern U.
2892  Sydney Pettis             =  -2.78      121  |   -1.85 2939 |   -0.93 2523 |  -41.74 3193 |  Texas Southern
2893  Shaniyah McCarthy         =  -2.78      152  |   -0.60 2122 |   -2.19 3074 |  -27.33 3065 |  Florida A&M
2894  Naima Diawara             =  -2.79      309  |   -1.19 2584 |   -1.60 2898 |   -9.92 2297 |  Detroit Mercy
2895  Madeline Gibbs            =  -2.80      185  |   -1.54 2772 |   -1.26 2748 |   -4.35 1896 |  Eastern Wash.
2896  Mya Mayberry              =  -2.80      133  |   -1.28 2644 |   -1.52 2867 |  -21.23 2877 |  North Florida
2897  Liana Salamone            =  -2.80      343  |   -1.68 2849 |   -1.12 2658 |  -17.00 2705 |  Central Conn. St.
2898  Lila Posthuma             =  -2.81      275  |   -0.58 2106 |   -2.23 3087 |   -9.75 2287 |  Bradley
2899  Ebony Taylor-Smith        =  -2.81      269  |   -0.59 2117 |   -2.22 3083 |  -19.75 2831 |  Long Beach St.
2900  Tocarra Johnson           =  -2.81      146  |   -1.98 2988 |   -0.83 2416 |  -16.70 2688 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Breayah Jefferson         =  -2.82      163  |   -1.36 2686 |   -1.46 2841 |  -30.03 3104 |  Morehead St.
2902  Zala Srot                 =  -2.82      239  |   -1.58 2796 |   -1.24 2730 |   -9.16 2255 |  Fordham
2903  Jasmine Felton            =  -2.83      459  |   -0.83 2322 |   -2.00 3024 |  -16.78 2692 |  Campbell
2904  Jadaya Branch             =  -2.83      366  |   -1.16 2564 |   -1.67 2917 |  -23.84 2969 |  LSU New Orleans
2905  Aaliyah Baldwin           =  -2.83      350  |   -2.07 3017 |   -0.77 2360 |  -18.00 2745 |  Georgia St.
2906  Lillian Merow             =  -2.84      145  |   -0.62 2140 |   -2.22 3085 |  -30.60 3109 |  Southeastern La.
2907  Jahzara Leamon            =  -2.84      146  |   -1.82 2924 |   -1.02 2599 |  -36.27 3160 |  Morgan St.
2908  Dariasia Pitts            =  -2.84      231  |   -2.36 3093 |   -0.49 2108 |  -19.96 2839 |  UNC Asheville
2909  Carlota Rey Martinez      =  -2.85      156  |   -1.90 2956 |   -0.95 2530 |  -15.22 2619 |  Bradley
2910  Aloni Oliver              =  -2.86      159  |   -0.62 2146 |   -2.24 3089 |  -24.62 2992 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Haley Poser               =  -2.87      285  |   -1.08 2511 |   -1.79 2959 |  -16.24 2667 |  Lafayette
2912  Anja Bukvic               =  -2.87      171  |   -1.03 2466 |   -1.84 2982 |  -10.55 2349 |  Northeastern
2913  Corynne Hauser            =  -2.87      156  |   -1.04 2477 |   -1.83 2976 |  -18.63 2774 |  Kent St.
2914  Peyton Wohlford           =  -2.88      179  |   -1.36 2685 |   -1.52 2865 |  -22.26 2916 |  Wyoming
2915  Aretha Linger             =  -2.88      275  |   -1.34 2674 |   -1.54 2871 |  -20.81 2864 |  Presbyterian
2916  Hailey Buckman            =  -2.89      376  |   -0.82 2312 |   -2.07 3043 |  -20.55 2857 |  Southeast Mo. St.
2917  Lily Ba                   =  -2.90      108  |   -1.74 2893 |   -1.15 2678 |  -21.31 2880 |  Wichita St.
2918  Amber Howard              =  -2.90      255  |   -1.30 2650 |   -1.60 2896 |  -23.18 2942 |  Coppin St.
2919  Ebere Egbirika            =  -2.90      191  |   -1.68 2850 |   -1.22 2718 |  -25.69 3022 |  Saint Peter's
2920  Jolie Mantz               =  -2.90      232  |   -2.50 3124 |   -0.40 2018 |  -20.52 2856 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Mireia Jurado             =  -2.91      234  |   -1.20 2593 |   -1.71 2931 |  -14.67 2597 |  Loyola Chicago
2922  Grace Lanier              =  -2.92      425  |   -1.01 2443 |   -1.92 3006 |  -16.75 2689 |  Georgia St.
2923  Londyn Walker             =  -2.94      276  |   -2.50 3123 |   -0.44 2060 |  -17.15 2713 |  Alabama St.
2924  Oliwia Pelka              =  -2.94      302  |   -1.04 2476 |   -1.89 3000 |  -15.75 2641 |  Eastern Mich.
2925  Dallas Pierce             =  -2.95      106  |   -1.94 2971 |   -1.01 2583 |  -33.42 3138 |  Delaware St.
2926  Kendal Moxey              =  -2.95      311  |   -0.55 2084 |   -2.40 3117 |  -19.75 2830 |  Le Moyne
2927  Jayla Koser               =  -2.95      316  |   -2.15 3041 |   -0.80 2395 |  -24.53 2987 |  Mount St. Mary's
2928  Da'Naya Ross              =  -2.96      389  |   -0.08 1633 |   -2.87 3172 |  -24.34 2983 |  Grambling
2929  Morgan Boyd               =  -2.96      166  |   -0.24 1785 |   -2.72 3160 |  -21.96 2901 |  McNeese
2930  Emilie Sorensen           =  -2.96      383  |   -1.93 2969 |   -1.03 2601 |  -11.17 2405 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Caroline Eaglin           =  -2.96      225  |   -2.06 3016 |   -0.90 2498 |  -26.46 3046 |  Northern Ky.
2932  Gianna Ericksen           =  -2.97      253  |   -1.71 2877 |   -1.25 2741 |  -29.75 3101 |  LSU New Orleans
2933  Nyah Hardy                =  -2.97      167  |   -1.98 2982 |   -1.00 2565 |  -24.59 2990 |  Eastern Ill.
2934  Ruzgar Christina Boyle    =  -2.98      136  |   -2.12 3031 |   -0.86 2458 |  -18.53 2765 |  Manhattan
2935  Alecia Doyle              =  -2.98      269  |   -2.18 3049 |   -0.80 2389 |  -12.48 2479 |  NIU
2936  Alexis Swillis            =  -2.98      340  |   -1.47 2747 |   -1.51 2863 |  -13.31 2523 |  Nevada
2937  Mikayla Taborn            =  -2.99      188  |   -2.22 3061 |   -0.76 2353 |  -22.38 2919 |  Campbell
2938  Ashley Buragas            =  -3.00      309  |   -2.01 3002 |   -0.98 2556 |  -18.95 2789 |  Le Moyne
2939  Armanda Sindalawa         =  -3.00      279  |   -2.09 3023 |   -0.91 2503 |   -8.33 2208 |  UTEP
2940  Lily Espelet              =  -3.00      310  |   -0.86 2338 |   -2.14 3053 |  -18.99 2791 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Raegan Starks             =  -3.00      318  |   -1.42 2719 |   -1.58 2885 |  -18.58 2770 |  Tennessee St.
2942  Braelynn Barnett          =  -3.01      140  |   -1.79 2916 |   -1.21 2711 |  -12.75 2497 |  San Diego
2943  Giselle Dogan             =  -3.01      142  |   -1.19 2591 |   -1.82 2971 |  -19.36 2813 |  SIUE
2944  Nikki Stanic              =  -3.01      227  |   -1.16 2565 |   -1.85 2986 |  -17.59 2726 |  Houston Christian
2945  Kaelyn Flowers            =  -3.02      326  |   -1.02 2458 |   -1.99 3022 |  -15.13 2614 |  Kennesaw St.
2946  Dessirae Ulmer            =  -3.02      137  |   -1.54 2775 |   -1.48 2851 |  -29.49 3097 |  Cal Poly
2947  Mercy Lasu                =  -3.03      123  |   -1.92 2965 |   -1.11 2648 |  -38.86 3184 |  Morgan St.
2948  Selenay Tanik             =  -3.03      355  |   -0.90 2364 |   -2.13 3051 |  -23.22 2944 |  Charleston So.
2949  Kendall Dykstra           =  -3.03      234  |   -0.82 2308 |   -2.22 3082 |  -19.31 2811 |  Utah Tech
2950  Mariah Jones              =  -3.04      183  |   -1.13 2551 |   -1.91 3002 |  -31.76 3125 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Indiya Bowen              =  -3.04      369  |   -1.20 2594 |   -1.84 2980 |  -17.51 2723 |  Ark.-Pine Bluff
2952  Allia von Schlegell       =  -3.04      410  |   -0.95 2404 |   -2.09 3045 |  -13.32 2524 |  Valparaiso
2953  Regan Juenemann           =  -3.04      104  |   -1.90 2955 |   -1.15 2675 |  -30.21 3105 |  Omaha
2954  Kayla Hopson              =  -3.05      298  |   -1.31 2653 |   -1.74 2945 |  -12.84 2502 |  Quinnipiac
2955  Kristen Kelly             =  -3.05      382  |   -1.47 2743 |   -1.58 2891 |  -22.20 2912 |  Merrimack
2956  Olivia Smith              =  -3.06      422  |   -0.79 2279 |   -2.27 3101 |  -18.57 2768 |  UT Martin
2957  Tyler Jones               =  -3.07      246  |   -1.47 2744 |   -1.60 2895 |  -25.57 3020 |  UT Martin
2958  Yazmin Edwards            =  -3.07      174  |   -2.70 3150 |   -0.37 1988 |  -13.50 2530 |  UMass Lowell
2959  Noemi Arvai               =  -3.08      297  |   -1.63 2813 |   -1.45 2833 |  -22.43 2922 |  Long Beach St.
2960  Solene Jackson            =  -3.08      177  |   -2.02 3004 |   -1.06 2621 |  -16.61 2686 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Erin Henry                =  -3.08      314  |   -2.08 3020 |   -1.01 2574 |  -16.28 2668 |  ULM
2962  Sara Basaran              =  -3.10      325  |   -1.31 2655 |   -1.79 2960 |  -24.89 3001 |  Northern Ky.
2963  Jamaria Freeman           =  -3.10      323  |   -2.29 3078 |   -0.81 2397 |  -17.73 2731 |  UNC Asheville
2964  Molly Masingale           =  -3.11      288  |   -1.80 2917 |   -1.31 2773 |  -14.08 2558 |  Wofford
2965  Simone Lewis              =  -3.11      161  |   -2.45 3114 |   -0.66 2259 |  -18.75 2783 |  Holy Cross
2966  Camryn Golston            =  -3.11      321  |   -0.58 2107 |   -2.53 3134 |  -19.40 2816 |  South Alabama
2967  Kailey Kalet              =  -3.13      213  |   -1.01 2452 |   -2.11 3048 |  -14.26 2567 |  Loyola Maryland
2968  Asia Keels                =  -3.13      326  |   -1.82 2927 |   -1.31 2772 |  -21.49 2887 |  Norfolk St.
2969  Abby Price                =  -3.13      249  |   -1.70 2864 |   -1.44 2823 |  -19.89 2836 |  Maine
2970  Keelie Kronberger         =  -3.14      289  |   -0.99 2431 |   -2.14 3055 |  -17.51 2724 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Lakresha Edwards          =  -3.14      376  |   -2.22 3057 |   -0.92 2513 |   -3.09 1777 |  Fordham
2972  Eli Clark                 =  -3.16      367  |   -1.70 2865 |   -1.45 2836 |  -18.63 2773 |  Le Moyne
2973  Sophia Georgiades         =  -3.16      349  |   -1.71 2872 |   -1.45 2830 |  -10.35 2338 |  Boston U.
2974  Eryn McKinzie             =  -3.16      288  |   -1.68 2848 |   -1.47 2848 |  -24.21 2980 |  Southeastern La.
2975  Merit Innocent            =  -3.16      348  |   -1.25 2627 |   -1.92 3005 |  -26.88 3054 |  Morgan St.
2976  Paula Acin                =  -3.16      168  |   -3.05 3176 |   -0.11 1747 |  -11.42 2418 |  FIU
2977  Yar Manyiel               =  -3.17      179  |   -2.67 3146 |   -0.51 2118 |  -24.16 2976 |  Southeast Mo. St.
2978  Amaya Shaw                =  -3.17      253  |   -1.36 2688 |   -1.81 2967 |  -21.29 2879 |  UNC Asheville
2979  Aunyai' Deere             =  -3.18      304  |   -1.23 2613 |   -1.95 3015 |  -23.77 2963 |  Chicago St.
2980  Elena Bertrand            =  -3.18      206  |   -2.44 3110 |   -0.74 2327 |  -18.35 2755 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Lanae Riley               =  -3.18      330  |   -0.65 2164 |   -2.53 3135 |  -22.23 2914 |  Morehead St.
2982  Daniella Matus            =  -3.18      165  |   -1.18 2579 |   -2.00 3026 |  -17.84 2740 |  Delaware
2983  Shania Nichols            =  -3.18      182  |   -1.34 2673 |   -1.85 2985 |  -18.65 2777 |  Kennesaw St.
2984  Maya McCorkle             =  -3.19      371  |   -2.38 3095 |   -0.81 2407 |  -26.91 3057 |  Delaware St.
2985  Madison Bush-Lewis        =  -3.19      348  |   -3.49 3196 |   +0.30 1296 |  -10.71 2356 |  Winthrop
2986  Sydney Thomas             =  -3.20      100  |   -0.92 2370 |   -2.28 3102 |  -43.79 3199 |  Prairie View
2987  Stella Sgro               =  -3.20      151  |   -2.13 3037 |   -1.07 2624 |  -38.35 3179 |  Wagner
2988  Nicora Patrick            =  -3.20      164  |   -1.79 2913 |   -1.41 2814 |  -23.89 2971 |  Central Conn. St.
2989  Kaylynn Janes             =  -3.21      191  |   -3.00 3173 |   -0.21 1845 |  -19.83 2834 |  UNI
2990  Alexiz Graise             =  -3.21      106  |   -2.41 3102 |   -0.80 2387 |  -38.75 3182 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Kayla Sullivan            =  -3.21      149  |   -1.47 2741 |   -1.75 2946 |  -23.98 2972 |  Kennesaw St.
2992  Aliza Murray              =  -3.23      156  |   -2.42 3106 |   -0.81 2402 |  -30.31 3108 |  UMES
2993  Ella Wedin                =  -3.24      204  |   -1.79 2911 |   -1.45 2837 |  -22.50 2927 |  Saint Mary's (CA)
2994  Ella Pelletier            =  -3.24      347  |   -1.29 2648 |   -1.95 3016 |  -24.00 2973 |  Stonehill
2995  Natalie Barnes            =  -3.24      246  |   -1.63 2824 |   -1.61 2901 |  -16.77 2690 |  Samford
2996  Kenadi Banks              =  -3.28      138  |   -1.34 2676 |   -1.93 3010 |  -42.54 3194 |  N.C. Central
2997  Reese Roggenburk          =  -3.28      250  |   -2.39 3099 |   -0.89 2484 |  -26.25 3037 |  Stonehill
2998  Iva Medugorac             =  -3.28      368  |   -1.83 2931 |   -1.45 2834 |  -24.02 2974 |  Charleston So.
2999  Olivia Alvarez            =  -3.29      421  |   -2.01 2998 |   -1.28 2754 |  -13.80 2544 |  Maine
3000  JADORE.HAYES.HAYES        =  -3.30      319  |   -1.07 2499 |   -2.22 3086 |  -14.73 2601 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Aliyah Collins            =  -3.30      361  |   -1.01 2448 |   -2.29 3104 |  -21.84 2900 |  Southeastern La.
3002  Kate Allard               =  -3.30      375  |   -0.54 2072 |   -2.77 3165 |   -9.91 2295 |  Boston U.
3003  Neta Mayshar              =  -3.31      121  |   -1.85 2937 |   -1.47 2844 |  -16.54 2679 |  Vermont
3004  Naiya Carney              =  -3.32      248  |   -3.24 3187 |   -0.09 1728 |  -22.95 2939 |  A&M-Corpus Christi
3005  Laila Hankerson           =  -3.33      241  |   -2.12 3034 |   -1.20 2707 |  -16.47 2674 |  Colgate
3006  Jailynn Clayton           =  -3.33      288  |   -2.62 3141 |   -0.71 2293 |  -23.82 2966 |  UMES
3007  Zaria Hurston             =  -3.33      246  |   -2.21 3056 |   -1.13 2661 |  -38.97 3185 |  Southern U.
3008  Molly Corcoran            =  -3.34      114  |   -0.85 2330 |   -2.49 3130 |  -25.28 3008 |  Colgate
3009  Janiya Murphy             =  -3.34      181  |   -1.89 2951 |   -1.45 2832 |  -34.15 3148 |  Prairie View
3010  Julieta Ceja              =  -3.36      411  |   -3.57 3198 |   +0.20 1405 |  -17.80 2738 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Clara Glad                =  -3.37      441  |   -1.99 2992 |   -1.38 2797 |  -19.25 2805 |  Eastern Ill.
3012  Lenora Nkangwen           =  -3.38      196  |   -2.62 3140 |   -0.75 2347 |  -30.62 3110 |  Mount St. Mary's
3013  Karmen McDuffie           =  -3.38      105  |   -1.71 2867 |   -1.67 2918 |  -40.84 3191 |  Mount St. Mary's
3014  Laynee Torres-Kahapea     =  -3.38      345  |   -1.35 2680 |   -2.03 3033 |  -21.80 2896 |  Portland St.
3015  Praise Matthews           =  -3.40      147  |   -2.39 3098 |   -1.00 2573 |  -28.56 3085 |  Le Moyne
3016  Hillary Offing            =  -3.40      181  |   -1.58 2792 |   -1.82 2973 |  -19.96 2840 |  Valparaiso
3017  Joy Osigwe                =  -3.40      136  |   -1.23 2616 |   -2.17 3066 |  -21.20 2875 |  Fordham
3018  Kendal Robinson           =  -3.41      200  |   -1.49 2757 |   -1.91 3003 |  -10.34 2337 |  Wichita St.
3019  Kennedy Coles             =  -3.41      188  |   -1.84 2936 |   -1.57 2880 |  -28.40 3082 |  Niagara
3020  Makayla Legette           =  -3.42      329  |   -2.47 3118 |   -0.95 2529 |  -21.11 2873 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Katie Leonard             =  -3.43      259  |   -1.62 2809 |   -1.81 2968 |  -14.54 2587 |  Cornell
3022  Corniya Clay              =  -3.43      253  |   -1.73 2885 |   -1.70 2927 |  -14.84 2607 |  Canisius
3023  Natalie Huff              =  -3.43      315  |   -1.27 2640 |   -2.16 3061 |  -23.21 2943 |  Southeastern La.
3024  Chloe Sisco               =  -3.44      214  |   -2.42 3105 |   -1.03 2600 |  -27.57 3073 |  Chicago St.
3025  Nyaluak Dak               =  -3.46      194  |   -1.22 2607 |   -2.24 3090 |  -22.61 2931 |  Omaha
3026  Phoena Dadson             =  -3.46      124  |   -1.99 2990 |   -1.47 2846 |  -35.08 3154 |  Stonehill
3027  Emma Dasovich             =  -3.47      268  |   -1.67 2841 |   -1.80 2964 |  -24.29 2982 |  Northern Ariz.
3028  Bailey Burns              =  -3.47      190  |   -2.44 3111 |   -1.03 2602 |  -43.74 3198 |  Texas Southern
3029  Ahmani Klabunde           =  -3.49      271  |   -0.75 2251 |   -2.74 3162 |  -14.54 2585 |  Queens (NC)
3030  Mimi Lazarevic            =  -3.49      143  |   -0.45 1990 |   -3.05 3184 |  -28.61 3088 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Nahia Esnaola             =  -3.51      193  |   -1.63 2822 |   -1.87 2993 |  -36.54 3164 |  Wagner
3032  Julia Webster             =  -3.51      269  |   -2.27 3072 |   -1.24 2737 |  -27.10 3061 |  Stonehill
3033  Annika Corcoran           =  -3.51      193  |   -2.75 3153 |   -0.77 2359 |  -13.75 2542 |  Cleveland St.
3034  Sophie Chard Peloquin     =  -3.52      123  |   -0.93 2380 |   -2.59 3145 |  -32.90 3133 |  UT Martin
3035  Kayla Martin              =  -3.52      273  |   -2.80 3158 |   -0.72 2308 |  -22.77 2936 |  Gardner-Webb
3036  Nina Višnjevac            =  -3.52      212  |   -0.37 1924 |   -3.15 3188 |  -19.26 2806 |  American
3037  Zoe Newland               =  -3.53      320  |   -1.88 2948 |   -1.66 2912 |  -22.26 2917 |  Southeast Mo. St.
3038  Ava Smith                 =  -3.53      302  |   -1.75 2894 |   -1.78 2958 |  -17.60 2727 |  Utah Tech
3039  Maren McKenna             =  -3.54      119  |   -2.17 3046 |   -1.38 2798 |  -21.82 2898 |  Utah Valley
3040  Megan Sias                =  -3.54      270  |   -1.31 2661 |   -2.23 3088 |  -29.69 3099 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jade Brown                =  -3.54      245  |   -3.25 3189 |   -0.29 1921 |  -19.67 2826 |  Omaha
3042  Taylor Donaldson          =  -3.55      309  |   -1.38 2698 |   -2.17 3069 |  -20.62 2859 |  Wyoming
3043  Ella Meabon               =  -3.56      307  |   -2.38 3097 |   -1.18 2689 |  -14.48 2581 |  Colgate
3044  Lena Most                 =  -3.57      122  |   -0.68 2196 |   -2.88 3174 |  -31.13 3114 |  Cal Poly
3045  Rylan Buschell            =  -3.57      257  |   -2.97 3171 |   -0.60 2202 |  -28.56 3086 |  Central Mich.
3046  Amy Pateman               =  -3.59      124  |   -1.74 2887 |   -1.85 2988 |  -30.88 3111 |  UC Riverside
3047  Izabella Asp              =  -3.59      173  |   -0.95 2403 |   -2.65 3154 |  -14.69 2599 |  UMass Lowell
3048  Cadence Johnson           =  -3.60      159  |   -2.41 3103 |   -1.19 2697 |  -21.73 2894 |  UAlbany
3049  Payton Miller             =  -3.61      357  |   -2.11 3028 |   -1.50 2857 |  -19.13 2799 |  Northwestern St.
3050  Marianah Achol            =  -3.61      265  |   -1.90 2953 |   -1.72 2934 |  -37.54 3172 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Triniti Ralston           =  -3.62      285  |   -2.34 3090 |   -1.29 2757 |  -26.62 3048 |  Bellarmine
3052  Talia Harris              =  -3.62      312  |   -1.19 2586 |   -2.44 3125 |  -21.08 2872 |  Kent St.
3053  Janae Tyler               =  -3.62      177  |   -1.58 2790 |   -2.05 3036 |  -27.97 3075 |  Kent St.
3054  Katarina Veljovic         =  -3.63      274  |   -1.95 2975 |   -1.68 2920 |  -26.71 3049 |  Niagara
3055  Kailyn Berry              =  -3.63      279  |   -1.63 2818 |   -2.00 3025 |  -22.49 2926 |  Long Beach St.
3056  Danaeja Romero- Ah Sam    =  -3.63      286  |   -1.31 2665 |   -2.32 3109 |  -24.57 2988 |  Georgia St.
3057  Dezuray McGill            =  -3.64      225  |   -2.25 3068 |   -1.38 2803 |  -16.06 2653 |  North Florida
3058  Caitlin Lord              =  -3.65      107  |   -2.19 3052 |   -1.46 2842 |  -37.10 3168 |  A&M-Corpus Christi
3059  Janessa Williams          =  -3.65      343  |   -1.78 2907 |   -1.87 2994 |  -16.95 2703 |  LIU
3060  Jaela Smith               =  -3.65      192  |   -2.23 3062 |   -1.43 2821 |  -37.55 3173 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Vanessa Wimberly          =  -3.66      294  |   -1.98 2986 |   -1.68 2924 |  -23.82 2967 |  Alabama A&M
3062  Kristen Johnson           =  -3.67      236  |   -1.58 2797 |   -2.08 3044 |  -22.70 2934 |  Florida A&M
3063  Sidney Skrobot            =  -3.67      147  |   -3.15 3184 |   -0.53 2138 |  -26.19 3035 |  Western Ill.
3064  Michaela Bogans           =  -3.67      328  |   -3.26 3190 |   -0.41 2037 |  -34.25 3152 |  Texas Southern
3065  Faye Williams             =  -3.68      253  |   -2.60 3135 |   -1.08 2632 |  -26.14 3031 |  Southeast Mo. St.
3066  Breana Delaney            =  -3.70      284  |   -2.19 3051 |   -1.51 2864 |  -26.97 3058 |  Stonehill
3067  Jaida Helm                =  -3.73      281  |   -1.19 2587 |   -2.54 3137 |  -30.26 3106 |  Delaware St.
3068  Sierra Chambers           =  -3.73      385  |   -1.84 2934 |   -1.89 2997 |  -12.07 2461 |  Nevada
3069  DeAvion Wilson            =  -3.73      344  |   -1.79 2915 |   -1.93 3011 |  -33.53 3140 |  Texas Southern
3070  Sophia Zufelt             =  -3.74      287  |   -1.56 2783 |   -2.18 3070 |  -18.81 2785 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Alana Shields             =  -3.75      199  |   -1.69 2856 |   -2.06 3041 |  -37.71 3175 |  Prairie View
3072  Asia Wilson               =  -3.76      325  |   -1.23 2618 |   -2.53 3133 |  -14.47 2580 |  Buffalo
3073  Briana Young              =  -3.76      198  |   -2.22 3059 |   -1.54 2872 |  -19.07 2795 |  Buffalo
3074  Demya Porter              =  -3.77      219  |   -2.26 3070 |   -1.51 2862 |  -37.61 3174 |  Southern U.
3075  Payton Futch              =  -3.77      188  |   -2.27 3075 |   -1.50 2854 |  -23.57 2954 |  Little Rock
3076  Mackenzie Joseph          =  -3.79      169  |   -2.09 3022 |   -1.70 2926 |  -34.23 3151 |  LSU New Orleans
3077  Princess Anderson         =  -3.79      346  |   -2.17 3047 |   -1.62 2904 |  -27.47 3068 |  Grambling
3078  Sophia Ross               =  -3.79      146  |   -2.57 3132 |   -1.22 2720 |  -27.84 3074 |  UNC Asheville
3079  TRINITY.BUTLER            =  -3.80      272  |   -2.22 3060 |   -1.58 2886 |  -16.04 2652 |  South Carolina St.
3080  Gaia Castelli             =  -3.83      261  |   -1.67 2845 |   -2.15 3059 |  -27.47 3069 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Persais Williams          =  -3.83      235  |   -2.45 3113 |   -1.38 2799 |  -25.09 3006 |  Florida A&M
3082  Maja Dilen                =  -3.84      240  |   -1.58 2795 |   -2.26 3096 |  -24.68 2995 |  Wright St.
3083  Laura Ring                =  -3.84      258  |   -1.70 2863 |   -2.14 3054 |  -13.84 2547 |  Manhattan
3084  Nihoa Dunn                =  -3.85      314  |   -0.65 2169 |   -3.20 3191 |  -23.83 2968 |  Portland St.
3085  Kiyla Fowler              =  -3.86      225  |   -1.55 2777 |   -2.32 3108 |  -28.54 3084 |  Mount St. Mary's
3086  Kati Ollilainen           =  -3.87      346  |   -3.12 3182 |   -0.75 2340 |  -19.23 2803 |  Wyoming
3087  Sarah Hurley              =  -3.89      251  |   -1.67 2840 |   -2.22 3084 |  -13.69 2538 |  Cleveland St.
3088  Noelle Hubert             =  -3.89      364  |   -2.45 3112 |   -1.44 2826 |  -25.62 3021 |  Northern Ky.
3089  Amira Ofunniyin           =  -3.91      207  |   -2.46 3115 |   -1.45 2835 |  -25.82 3024 |  Gardner-Webb
3090  Lamaria Estridge          =  -3.91      245  |   -1.31 2666 |   -2.60 3147 |  -23.74 2962 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Jade Campbell             =  -3.92      146  |   -1.99 2989 |   -1.94 3012 |  -38.78 3183 |  Niagara
3092  Lucia Chico Fernandez     =  -3.92      128  |   -1.72 2882 |   -2.20 3076 |  -36.46 3162 |  Long Beach St.
3093  Aaliyah Youngblood        =  -3.95      390  |   -0.27 1821 |   -3.68 3204 |   -8.70 2229 |  Indiana St.
3094  Favour Anyaele            =  -3.95      282  |   -3.34 3192 |   -0.61 2215 |  -22.74 2935 |  Stetson
3095  Bray'ana Miles            =  -3.96      495  |   -2.53 3127 |   -1.44 2824 |  -23.54 2952 |  Coppin St.
3096  Blessing Teamer           =  -3.99      162  |   -2.42 3107 |   -1.57 2883 |  -33.20 3134 |  Little Rock
3097  Mia Smith                 =  -4.02      175  |   -1.88 2950 |   -2.14 3052 |  -28.07 3077 |  Lipscomb
3098  Chrishunti Walker         =  -4.02      116  |   -2.51 3126 |   -1.51 2861 |  -47.43 3204 |  Alcorn
3099  Taryn Thompson            =  -4.02      210  |   -2.68 3148 |   -1.35 2787 |  -27.06 3060 |  Gardner-Webb
3100  Lauren Nelson             =  -4.04      190  |   -1.86 2945 |   -2.17 3068 |  -39.65 3187 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ixana Winters             =  -4.05      357  |   -2.16 3045 |   -1.89 2995 |  -25.08 3004 |  Mississippi Val.
3102  Marina Artero             =  -4.05      436  |   -2.70 3151 |   -1.35 2786 |  -23.67 2960 |  Evansville
3103  Tacko Sy                  =  -4.05      144  |   -1.86 2944 |   -2.19 3073 |  -40.56 3189 |  Bellarmine
3104  Dejah Morris              =  -4.05      219  |   -1.91 2958 |   -2.15 3057 |  -37.49 3171 |  Texas Southern
3105  Leigha Acoff              =  -4.05      211  |   -1.65 2830 |   -2.41 3118 |  -33.24 3135 |  Bellarmine
3106  Terren Coffil             =  -4.06      359  |   -1.26 2636 |   -2.80 3169 |  -20.42 2850 |  South Alabama
3107  Jazlyn Johnson            =  -4.06      119  |   -1.64 2828 |   -2.42 3119 |  -47.10 3202 |  Alcorn
3108  Jordan Jackson            =  -4.06      384  |   -0.56 2091 |   -3.50 3200 |  -18.02 2747 |  Houston Christian
3109  Jamie Kent                =  -4.08      374  |   -1.65 2831 |   -2.43 3123 |  -23.34 2947 |  Merrimack
3110  Madison Holden            =  -4.08      351  |   -0.77 2263 |   -3.31 3196 |  -26.00 3026 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Samari Taylor             =  -4.10      372  |   -1.85 2940 |   -2.25 3094 |  -27.02 3059 |  Coppin St.
3112  Mazzy O'Brien             =  -4.11      213  |   -2.81 3160 |   -1.30 2763 |  -29.11 3092 |  Chicago St.
3113  Tajenae Gooden            =  -4.12      350  |   -0.48 2016 |   -3.64 3203 |  -31.17 3115 |  LSU New Orleans
3114  Violeta Rojas             =  -4.14      279  |   -2.30 3081 |   -1.84 2979 |  -27.13 3063 |  Niagara
3115  Micah Cooper              =  -4.15      240  |   -1.10 2520 |   -3.05 3186 |  -32.72 3132 |  Southeastern La.
3116  Leekaya Burke Perryman    =  -4.16      137  |   -1.62 2812 |   -2.53 3136 |  -35.36 3155 |  Omaha
3117  Addison Melton            =  -4.16      365  |   -1.35 2681 |   -2.81 3170 |  -20.70 2862 |  Tennessee St.
3118  Rosie Akot                =  -4.16      164  |   -3.23 3186 |   -0.93 2525 |  -31.67 3123 |  Long Beach St.
3119  Sana'a Garrett            =  -4.16      305  |   -1.74 2886 |   -2.43 3122 |  -24.65 2994 |  Norfolk St.
3120  LaNicia Parker            =  -4.18      326  |   -1.80 2918 |   -2.38 3116 |  -20.97 2869 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Annarose Tyre             =  -4.18      400  |   -1.02 2453 |   -3.17 3190 |  -15.16 2616 |  West Florida
3122  Keona McGee               =  -4.20      383  |   -1.56 2782 |   -2.64 3153 |  -25.45 3014 |  Chicago St.
3123  Alana Powell              =  -4.21      399  |   -2.66 3145 |   -1.54 2873 |  -23.79 2964 |  Mount St. Mary's
3124  Mariam Alowonle           =  -4.23      159  |   -2.07 3018 |   -2.16 3062 |  -43.39 3197 |  Grambling
3125  Becca Milon               =  -4.26      288  |   -2.06 3013 |   -2.20 3078 |  -23.39 2949 |  Northwestern St.
3126  Sylia Vigka               =  -4.26      105  |   -2.12 3032 |   -2.15 3058 |  -50.19 3205 |  Wagner
3127  Gabrielle Edo             =  -4.27      241  |   -2.81 3159 |   -1.46 2838 |  -33.97 3146 |  LSU New Orleans
3128  Layla Mapp                =  -4.28      124  |   -1.72 2881 |   -2.57 3141 |  -46.11 3201 |  Wagner
3129  Coumba Keita              =  -4.29      224  |   -3.69 3202 |   -0.60 2204 |  -31.64 3121 |  Bellarmine
3130  Shiriah Harris            =  -4.33      227  |   -2.75 3155 |   -1.58 2890 |  -26.41 3040 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Nseije Ortiz              =  -4.37      276  |   -3.08 3179 |   -1.28 2756 |  -20.88 2866 |  CSU Bakersfield
3132  Johari Hall               =  -4.37      156  |   -1.58 2791 |   -2.80 3168 |  -31.53 3119 |  Lafayette
3133  Zara Sestan               =  -4.39      403  |   -3.58 3199 |   -0.81 2403 |  -26.38 3039 |  Charleston So.
3134  Sille-Liis Mölder         =  -4.40      253  |   -2.26 3069 |   -2.14 3056 |  -23.74 2961 |  A&M-Corpus Christi
3135  Jada Landers              =  -4.41      209  |   -2.87 3162 |   -1.55 2874 |  -38.66 3181 |  Texas Southern
3136  CHASE.THOMAS              =  -4.43      534  |   -2.32 3083 |   -2.11 3046 |  -12.59 2486 |  South Carolina St.
3137  Dacarra Ward              =  -4.45      278  |   -2.11 3029 |   -2.34 3112 |  -25.30 3009 |  Southeast Mo. St.
3138  Jah'Nae Stevens           =  -4.45      145  |   -1.82 2928 |   -2.63 3151 |  -32.53 3130 |  Central Conn. St.
3139  Avani Tella               =  -4.45      246  |   -3.54 3197 |   -0.91 2507 |  -12.50 2481 |  Mercer
3140  Rhian Comery              =  -4.46      401  |   -0.27 1827 |   -4.18 3208 |  -27.12 3062 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Abigail Shoff             =  -4.49      332  |   -2.28 3076 |   -2.21 3081 |  -20.45 2852 |  Saint Mary's (CA)
3142  Jordan Brooks             =  -4.51      225  |   -2.49 3122 |   -2.02 3028 |  -26.90 3056 |  Gardner-Webb
3143  Olivia Borsutzki          =  -4.51      294  |   -2.77 3157 |   -1.74 2942 |  -28.11 3079 |  Merrimack
3144  Dzenifera Rieksta         =  -4.53      244  |   -2.11 3027 |   -2.42 3121 |  -31.75 3124 |  Northern Ky.
3145  Courtney Swider           =  -4.57      179  |   -2.12 3033 |   -2.45 3127 |  -25.51 3015 |  Wofford
3146  Agatha Agba               =  -4.58      191  |   -2.41 3104 |   -2.17 3064 |  -39.66 3188 |  Wagner
3147  Taylor Crawford           =  -4.59      138  |   -1.72 2883 |   -2.87 3171 |  -37.10 3169 |  Mississippi Val.
3148  Valentina Vrcan           =  -4.59      323  |   -2.03 3006 |   -2.57 3142 |  -20.82 2865 |  Central Conn. St.
3149  Amanda Baumgarte          =  -4.61      326  |   -2.66 3143 |   -1.95 3013 |  -14.43 2576 |  Manhattan
3150  Alaina Nettles            =  -4.65      133  |   -1.77 2903 |   -2.88 3173 |  -43.23 3195 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Talia Zurinskas           =  -4.65      118  |   -1.86 2942 |   -2.79 3167 |  -36.62 3165 |  Lafayette
3152  Genesis Schneeberg        =  -4.66      303  |   -2.29 3079 |   -2.37 3115 |  -23.60 2956 |  Campbell
3153  Valentina Saric           =  -4.67      340  |   -3.47 3194 |   -1.20 2706 |  -26.07 3028 |  Mount St. Mary's
3154  Sophie Locatelli          =  -4.67      415  |   -2.96 3170 |   -1.71 2930 |  -20.16 2843 |  Stetson
3155  Zainab Olalekan           =  -4.67      192  |   -1.78 2908 |   -2.89 3175 |  -19.24 2804 |  UTEP
3156  Asha Walker               =  -4.67      171  |   -2.55 3129 |   -2.13 3050 |  -31.86 3127 |  A&M-Corpus Christi
3157  Eboni Clay                =  -4.68      444  |   -3.67 3200 |   -1.01 2585 |  -27.34 3066 |  N.C. Central
3158  Alisha Nunley             =  -4.68      226  |   -3.32 3191 |   -1.36 2794 |  -43.30 3196 |  Southern U.
3159  Niah Rhodes               =  -4.68      317  |   -0.74 2237 |   -3.95 3205 |  -23.11 2941 |  Florida A&M
3160  Chloe Crawford            =  -4.69      206  |   -2.13 3035 |   -2.56 3140 |  -36.25 3159 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jayden Scott              =  -4.71      398  |   -1.45 2729 |   -3.27 3195 |  -22.59 2930 |  Evansville
3162  Mahogany Cottingham       =  -4.74      280  |   -3.85 3205 |   -0.89 2487 |  -32.60 3131 |  Delaware St.
3163  Delaney Cooper            =  -4.76      205  |   -2.57 3131 |   -2.19 3075 |  -33.31 3136 |  Coppin St.
3164  Kayce Hyman               =  -4.77      293  |   -2.75 3156 |   -2.01 3027 |  -29.74 3100 |  Bellarmine
3165  Diamond Fields            =  -4.77      188  |   -2.66 3144 |   -2.11 3047 |  -15.27 2623 |  St. Bonaventure
3166  Telynn Lee-Rose           =  -4.79      360  |   -2.95 3169 |   -1.84 2981 |  -28.12 3080 |  Mississippi Val.
3167  Kaylie Carr               =  -4.81      261  |   -2.49 3121 |   -2.32 3110 |  -35.93 3158 |  Prairie View
3168  Jayla Cornelius           =  -4.83      322  |   -2.21 3055 |   -2.62 3150 |  -37.40 3170 |  Texas Southern
3169  Rylee Sagester            =  -4.85      336  |   -1.54 2773 |   -3.32 3197 |  -24.50 2986 |  Wright St.
3170  Janai Jordan              =  -4.90      313  |   -2.83 3161 |   -2.07 3042 |  -18.82 2786 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Emerson Thompson          =  -4.90      295  |   -2.64 3142 |   -2.26 3100 |  -23.87 2970 |  Campbell
3172  Jailenn Green             =  -4.92      231  |   -2.27 3073 |   -2.65 3157 |  -33.70 3143 |  Central Mich.
3173  Destinie Gordon           =  -4.93      407  |   -2.51 3125 |   -2.42 3120 |  -27.22 3064 |  LSU New Orleans
3174  Saray White               =  -5.02      171  |   -2.24 3064 |   -2.78 3166 |  -25.00 3003 |  CSUN
3175  Jacque Giron              =  -5.03      213  |   -3.25 3188 |   -1.78 2957 |  -40.67 3190 |  Prairie View
3176  Joi Williams              =  -5.09      339  |   -3.36 3193 |   -1.73 2939 |  -26.14 3030 |  Merrimack
3177  Ja'la Douglas             =  -5.10      318  |   -2.46 3116 |   -2.64 3152 |  -31.02 3112 |  Mississippi Val.
3178  Sierra Patricio           =  -5.10      286  |   -2.93 3168 |   -2.17 3063 |  -26.77 3052 |  Saint Peter's
3179  Gabby Sweeney             =  -5.10      205  |   -3.08 3178 |   -2.02 3032 |  -17.00 2707 |  Rider
3180  Jada Johnson              =  -5.11      121  |   -1.55 2778 |   -3.56 3201 |  -51.14 3207 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Iva Cholakoska            =  -5.12      239  |   -2.46 3117 |   -2.66 3158 |  -34.16 3149 |  Charleston So.
3182  Skye Pepp                 =  -5.15      383  |   -3.15 3185 |   -2.00 3023 |  -30.00 3103 |  Delaware St.
3183  Sophia Edwin              =  -5.21      462  |   -3.03 3174 |   -2.18 3071 |  -26.46 3045 |  LSU New Orleans
3184  Bryana Block              =  -5.33      412  |   -3.67 3201 |   -1.66 2914 |  -28.46 3083 |  Mississippi Val.
3185  Mihjae Hayes              =  -5.39      435  |   -2.04 3010 |   -3.35 3198 |  -30.27 3107 |  Morgan St.
3186  Sydnei Marshall           =  -5.40      383  |   -1.81 2921 |   -3.59 3202 |  -29.50 3098 |  Mississippi Val.
3187  Sofia Ekh                 =  -5.44      387  |   -3.12 3183 |   -2.31 3106 |  -28.07 3078 |  Charleston So.
3188  Grace Strickland          =  -5.52      286  |   -2.99 3172 |   -2.53 3132 |  -39.64 3186 |  Texas Southern
3189  Eva Andrews               =  -5.53      328  |   -2.32 3082 |   -3.21 3192 |  -28.60 3087 |  Mount St. Mary's
3190  Alyssa Febres             =  -5.56      277  |   -2.48 3119 |   -3.08 3187 |  -26.90 3055 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Alivia Landy              =  -5.58      279  |   -4.58 3206 |   -1.00 2567 |  -37.76 3176 |  Wagner
3192  Victoria Morris           =  -5.58      544  |   -2.92 3165 |   -2.66 3159 |  -26.46 3042 |  N.C. Central
3193  Jalyn Moore               =  -5.60      366  |   -2.69 3149 |   -2.91 3177 |  -26.14 3032 |  Niagara
3194  Lauren Cummings           =  -5.68      241  |   -2.43 3108 |   -3.25 3194 |  -36.63 3166 |  Charleston So.
3195  Kenya Ramsey              =  -5.76      150  |   -3.11 3181 |   -2.65 3156 |  -51.87 3208 |  Morgan St.
3196  Jada Morgan               =  -5.78      178  |   -2.87 3163 |   -2.91 3176 |  -45.76 3200 |  Alcorn
3197  Chardae Rumph             =  -5.93      250  |   -2.93 3167 |   -3.01 3182 |  -38.12 3177 |  Morgan St.
3198  Skylah Kemp               =  -6.09      281  |   -2.10 3025 |   -3.99 3206 |  -36.37 3161 |  Delaware St.
3199  Mia Carter                =  -6.09      266  |   -3.09 3180 |   -3.00 3181 |  -32.24 3128 |  Chicago St.
3200  Sami Mancini              =  -6.12      242  |   -1.99 2991 |   -4.13 3207 |  -33.73 3144 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Jisca Bila                =  -6.18      222  |   -2.72 3152 |   -3.46 3199 |  -38.60 3180 |  Niagara
3202  Joyce Mulumba             =  -6.23      254  |   -3.06 3177 |   -3.17 3189 |  -38.12 3178 |  Mississippi Val.
3203  Jillian Dingler           =  -6.26      442  |   -3.71 3204 |   -2.55 3138 |  -21.77 2895 |  Central Conn. St.
3204  Kaiden Kreinhagen         =  -6.27      473  |   -3.05 3175 |   -3.22 3193 |  -25.56 3019 |  Evansville
3205  Shrouq Amer               =  -6.40      373  |   -3.47 3195 |   -2.93 3179 |  -33.86 3145 |  N.C. Central
3206  Janna Dauer               =  -6.42      166  |   -3.69 3203 |   -2.73 3161 |  -50.79 3206 |  Wagner
3207  Lana Beslic               =  -7.26      292  |   -4.61 3207 |   -2.65 3155 |  -41.46 3192 |  Wagner
3208  Marisa Gant               =  -7.30      322  |   -4.70 3208 |   -2.61 3149 |  -33.59 3142 |  Chicago St.
```
