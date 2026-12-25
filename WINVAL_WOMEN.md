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
   1  Mikaylah Williams         = +10.41      480  |   +6.22    3 |   +4.18    5 |  +49.46    2 |  LSU
   2  Jada Williams             = +10.05      472  |   +5.54    9 |   +4.51    2 |  +49.27    4 |  LSU
   3  JuJu Watkins              =  +9.19      472  |   +4.46   32 |   +4.73    1 |  +30.34  113 |  Southern California
   4  Olivia Olson              =  +9.00      378  |   +5.19   14 |   +3.81   13 |  +43.91   13 |  Michigan
   5  Aubrey Galvan             =  +8.86      447  |   +6.10    5 |   +2.76   86 |  +37.28   43 |  Vanderbilt
   6  Ajsa Sivka                =  +8.82      348  |   +5.13   15 |   +3.69   16 |  +42.26   20 |  Kentucky
   7  Tessa Johnson             =  +8.81      443  |   +6.33    1 |   +2.48  120 |  +32.31   88 |  South Carolina
   8  Syla Swords               =  +8.71      387  |   +5.04   17 |   +3.67   18 |  +42.80   18 |  Michigan
   9  Saniyah Hall              =  +8.43      414  |   +4.55   28 |   +3.88   11 |  +32.09   90 |  Southern California
  10  Jayda Clark               =  +8.42      407  |   +5.05   16 |   +3.37   29 |  +38.38   36 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.34      356  |   +6.23    2 |   +2.12  207 |  +41.53   25 |  Texas
  12  Zamareya Jones            =  +8.26      418  |   +5.20   13 |   +3.06   49 |  +34.76   61 |  Louisville
  13  Te'Yala Delfosse          =  +8.25      369  |   +4.84   20 |   +3.41   26 |  +42.56   19 |  Michigan
  14  Grace Knox                =  +8.23      370  |   +4.17   44 |   +4.06    8 |  +51.66    1 |  LSU
  15  Jenica Lewis              =  +7.97      405  |   +5.67    8 |   +2.30  158 |  +24.75  218 |  Notre Dame
  16  Joyce Edwards             =  +7.87      386  |   +5.89    7 |   +1.98  252 |  +33.13   78 |  South Carolina
  17  Tajianna Roberts          =  +7.81      456  |   +4.88   19 |   +2.92   60 |  +32.57   86 |  Louisville
  18  Sarah Strong              =  +7.78      494  |   +4.44   34 |   +3.34   32 |  +15.47  487 |  UConn
  19  Yuting Deng               =  +7.75      375  |   +6.21    4 |   +1.55  396 |  +28.74  142 |  Oklahoma St.
  20  Madison Booker            =  +7.66      461  |   +4.95   18 |   +2.71   94 |  +34.63   66 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallas Loughridge         =  +7.59      305  |   +5.33   11 |   +2.26  164 |  +44.11   10 |  Michigan
  22  Mikayla Blakes            =  +7.57      465  |   +4.33   38 |   +3.25   39 |  +34.29   70 |  Vanderbilt
  23  Agot Makeer               =  +7.51      386  |   +5.91    6 |   +1.60  381 |  +30.13  116 |  South Carolina
  24  Kendall Dudley            =  +7.48      330  |   +4.57   27 |   +2.91   61 |  +42.99   17 |  Michigan
  25  Jerzy Robinson            =  +7.22      307  |   +4.25   42 |   +2.97   56 |  +34.55   67 |  South Carolina
  26  Chloe Kitts               =  +7.15      325  |   +3.78   63 |   +3.37   27 |  +32.82   81 |  South Carolina
  27  Gabby Minus               =  +7.14      345  |   +4.21   43 |   +2.93   59 |  +34.94   60 |  Tennessee
  28  Bryanna Preston           =  +7.13      356  |   +4.78   23 |   +2.35  143 |  +35.49   55 |  Texas
  29  Donovyn Hunter            =  +7.05      402  |   +3.55   85 |   +3.50   25 |  +21.31  305 |  UCLA
  30  Clara Strack              =  +7.02      310  |   +3.46   91 |   +3.56   23 |  +41.84   23 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Avery Howell              =  +6.97      357  |   +4.78   24 |   +2.20  180 |  +33.58   74 |  Washington
  32  Imari Berry               =  +6.96      380  |   +4.60   26 |   +2.36  140 |  +36.04   48 |  Louisville
  33  Jaloni Cambridge          =  +6.92      431  |   +5.26   12 |   +1.66  363 |  +26.16  195 |  Ohio St.
  34  Gal Raviv                 =  +6.91      501  |   +3.66   79 |   +3.25   38 |  +24.38  228 |  Miami (FL)
  35  Jadyn Wooten              =  +6.91      429  |   +4.51   29 |   +2.40  128 |  +32.75   82 |  TCU
  36  Hannah Hidalgo            =  +6.88      491  |   +4.79   22 |   +2.10  214 |  +22.08  286 |  Notre Dame
  37  Jovana Popovic            =  +6.88      495  |   +3.98   58 |   +2.89   62 |  +13.59  564 |  UConn
  38  MiLaysia Fulwiley         =  +6.87      343  |   +3.58   83 |   +3.29   35 |  +46.77    6 |  LSU
  39  Kennedy Smith             =  +6.79      433  |   +3.76   67 |   +3.03   51 |  +28.10  151 |  Southern California
  40  Laci Steele               =  +6.78      279  |   +2.39  252 |   +4.39    3 |  +33.01   80 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Elif Istanbulluoglu       =  +6.75      327  |   +2.88  157 |   +3.87   12 |  +35.92   50 |  Louisville
  42  Samyha Suffren            =  +6.66      375  |   +4.00   54 |   +2.66  102 |  +30.57  108 |  Virginia Tech
  43  Grace Grocholski          =  +6.65      403  |   +3.67   76 |   +2.98   55 |  +29.75  124 |  Minnesota
  44  Jazzy Davidson            =  +6.62      458  |   +4.37   36 |   +2.25  169 |  +28.10  149 |  Southern California
  45  Kathy-Emma Otto           =  +6.60      263  |   +3.01  138 |   +3.59   22 |  +35.52   54 |  Michigan St.
  46  Tianna Thompson           =  +6.55      341  |   +4.16   45 |   +2.40  130 |  +35.47   56 |  Baylor
  47  Gretchen Dolan            =  +6.49      327  |   +4.15   46 |   +2.34  147 |  +41.76   24 |  Illinois
  48  Riley Nelson              =  +6.47      273  |   +2.37  256 |   +4.11    7 |  +20.24  337 |  Duke
  49  Destiny Jackson           =  +6.46      266  |   +3.67   78 |   +2.79   80 |  +47.21    5 |  Illinois
  50  Kate Koval                =  +6.44      366  |   +4.02   51 |   +2.42  127 |  +31.81   94 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  LeeLee Bell               =  +6.41      387  |   +3.18  121 |   +3.23   40 |  +28.90  141 |  Oklahoma
  52  Berry Wallace             =  +6.32      296  |   +5.52   10 |   +0.80  876 |  +40.65   27 |  Illinois
  53  Addy Nyemchek             =  +6.30      396  |   +4.03   49 |   +2.27  163 |  +25.70  204 |  Indiana
  54  Sayvia Sellers            =  +6.28      352  |   +4.49   31 |   +1.79  310 |  +33.07   79 |  Washington
  55  Britt Prince              =  +6.28      336  |   +3.67   77 |   +2.61  105 |  +34.97   59 |  Nebraska
  56  Sienna Betts              =  +6.26      355  |   +2.30  276 |   +3.96    9 |  +21.01  317 |  UCLA
  57  Liv McGill                =  +6.22      367  |   +4.29   41 |   +1.93  266 |  +27.02  174 |  Oklahoma St.
  58  Kaylene Smikle            =  +6.17      411  |   +3.98   56 |   +2.18  184 |  +30.10  117 |  Tennessee
  59  Alana Obianozie           =  +6.16      336  |   +2.93  152 |   +3.23   41 |  +25.82  201 |  Louisiana Tech
  60  Tilda Trygger             =  +6.13      307  |   +3.46   90 |   +2.67  101 |  +34.65   65 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Diana Collins             =  +6.13      312  |   +2.50  232 |   +3.64   20 |  +38.58   33 |  Kentucky
  62  ZaKiyah Johnson           =  +6.08      360  |   +3.38  100 |   +2.70   96 |  +49.29    3 |  LSU
  63  Mackenly Randolph         =  +6.07      306  |   +4.81   21 |   +1.26  544 |  +33.77   72 |  Louisville
  64  Trinity Turner            =  +6.05      420  |   +4.45   33 |   +1.60  380 |  +29.04  138 |  Baylor
  65  Milou van Vliet           =  +6.00      238  |   +3.62   82 |   +2.38  135 |  +26.82  175 |  Fairfield
  66  Anovia Sheals             =  +5.97      473  |   +3.22  114 |   +2.75   88 |  +13.33  575 |  George Mason
  67  Sahara Williams           =  +5.96      431  |   +3.17  123 |   +2.79   79 |  +27.73  158 |  Oklahoma
  68  Alayna West               =  +5.94      400  |   +3.24  111 |   +2.70   95 |  +32.60   85 |  Alabama
  69  KK Arnold                 =  +5.93      427  |   +3.23  113 |   +2.70   97 |  +14.43  528 |  UConn
  70  Amarachi Kimpson          =  +5.89      445  |   +3.10  131 |   +2.79   81 |  +24.49  224 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Clara Bielefeld           =  +5.89      285  |   +2.34  264 |   +3.54   24 |  +36.34   46 |  TCU
  72  Taylor Stremlow           =  +5.88      277  |   +3.99   55 |   +1.88  285 |  +28.68  143 |  Iowa
  73  Zya Vann                  =  +5.87      336  |   +3.42   94 |   +2.45  126 |  +35.05   58 |  Texas
  74  Aaliyah Crump             =  +5.82      309  |   +2.82  168 |   +3.00   52 |  +16.47  458 |  Duke
  75  Ashlynn Shade             =  +5.80      433  |   +4.50   30 |   +1.31  515 |  +13.96  550 |  UConn
  76  Chazadi Wright            =  +5.79      421  |   +3.41   96 |   +2.38  136 |  +23.88  241 |  Iowa
  77  Jordyn Jackson            =  +5.79      244  |   +3.69   72 |   +2.10  212 |  +31.70   97 |  Maryland
  78  Jacy Abii                 =  +5.78      405  |   +3.44   93 |   +2.34  145 |  +22.62  272 |  Notre Dame
  79  Leila Wells               =  +5.78      397  |   +3.00  140 |   +2.77   83 |  +28.34  147 |  Virginia Tech
  80  Monique Bobongie          =  +5.75      333  |   +2.87  159 |   +2.88   66 |  +31.61   98 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Brooklyn Stewart          =  +5.70      328  |   +3.21  117 |   +2.49  118 |  +31.05  103 |  Oklahoma
  82  Addi Mack                 =  +5.70      365  |   +2.95  147 |   +2.75   87 |  +23.88  240 |  Maryland
  83  Amiah Hargrove            =  +5.69      250  |   +1.56  506 |   +4.12    6 |  +38.47   34 |  Nebraska
  84  Kennedy Blair             =  +5.67      387  |   +3.55   86 |   +2.11  208 |  +29.29  134 |  Michigan St.
  85  Jada Eads                 =  +5.67      365  |   +3.17  122 |   +2.49  117 |  +27.53  164 |  Tennessee
  86  Allison Weidner           =  +5.66      236  |   +2.93  153 |   +2.73   89 |  +39.08   32 |  Nebraska
  87  Taissa Queiroz            =  +5.64      289  |   +2.43  244 |   +3.21   44 |  +24.74  219 |  North Carolina
  88  Kylee Kitts               =  +5.63      358  |   +3.88   61 |   +1.75  328 |  +26.80  176 |  Ohio St.
  89  Alicia Tournebize         =  +5.60      166  |   +2.34  271 |   +3.27   36 |  +44.30    8 |  South Carolina
  90  Natalie Potts             =  +5.60      257  |   +3.77   64 |   +1.83  299 |  +37.44   42 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tara Daye                 =  +5.56      425  |   +3.75   68 |   +1.81  301 |  +26.65  179 |  Rutgers
  92  Uche Izoje                =  +5.52      376  |   +2.71  190 |   +2.81   76 |  +20.21  339 |  Syracuse
  93  Kate Harpring             =  +5.51      399  |   +3.26  108 |   +2.25  167 |  +18.02  412 |  North Carolina
  94  Ahnay Adams               =  +5.48      433  |   +3.14  126 |   +2.34  146 |  +24.41  227 |  Miami (FL)
  95  Zahirah Walton            =  +5.47      376  |   +2.79  175 |   +2.68  100 |  +20.06  342 |  West Virginia
  96  McKenna Woliczko          =  +5.46      335  |   +4.65   25 |   +0.81  868 |  +27.38  169 |  Iowa
  97  Emely Rodriguez           =  +5.45      313  |   +1.71  446 |   +3.74   14 |  +20.80  323 |  Syracuse
  98  Amari Whiting             =  +5.43      321  |   +1.80  418 |   +3.63   21 |  +26.27  191 |  Iowa
  99  Fadima Tall               =  +5.42      409  |   +3.96   59 |   +1.46  438 |  +12.31  613 |  Princeton
 100  Natalie Kussow            =  +5.40      394  |   +4.39   35 |   +1.02  706 |  +28.50  144 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Asia Boone                =  +5.40      330  |   +3.11  130 |   +2.29  159 |  +36.66   45 |  Kentucky
 102  Sophia Vital              =  +5.34      424  |   +3.03  136 |   +2.31  152 |  +19.75  348 |  Rhode Island
 103  Ava Heiden                =  +5.32      316  |   +1.98  364 |   +3.33   34 |  +26.76  177 |  Iowa
 104  Maddie Webber             =  +5.31      300  |   +3.29  105 |   +2.02  243 |  +39.53   31 |  Illinois
 105  Tamar Singer              =  +5.30      507  |   +1.60  493 |   +3.70   15 |  +25.72  203 |  Butler
 106  Devin Coppinger           =  +5.27      356  |   +4.02   52 |   +1.25  551 |  +30.76  106 |  Washington
 107  Talaysia Cooper           =  +5.27      365  |   +1.58  503 |   +3.69   17 |  +24.77  217 |  Ole Miss
 108  Jordan Lee                =  +5.24      427  |   +2.83  165 |   +2.40  129 |  +27.55  162 |  South Carolina
 109  Zakiya Stephenson         =  +5.23      413  |   +2.34  268 |   +2.89   64 |  +17.57  423 |  James Madison
 110  Favour Nwaedozi           =  +5.21      341  |   +3.40   98 |   +1.81  302 |  +26.30  187 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ashlyn Watkins            =  +5.18      288  |   +2.35  261 |   +2.83   72 |  +30.36  112 |  South Carolina
 112  Toby Fournier             =  +5.18      271  |   +2.24  286 |   +2.94   58 |  +16.21  466 |  Duke
 113  Laila Reynolds            =  +5.17      329  |   +1.80  419 |   +3.37   28 |  +41.86   22 |  LSU
 114  Libby Fandel              =  +5.15      459  |   +3.48   88 |   +1.67  359 |  +11.51  646 |  Kansas
 115  McKinna Brackens          =  +5.14      420  |   +3.65   80 |   +1.48  430 |  +24.43  226 |  Arizona St.
 116  Lena Girardi              =  +5.13      393  |   +2.85  163 |   +2.29  161 |  +18.64  393 |  Utah
 117  Laila Hull                =  +5.12      264  |   +2.82  169 |   +2.31  154 |  +24.73  220 |  North Carolina
 118  Theryn Hallock            =  +5.12      277  |   +2.48  234 |   +2.64  103 |  +31.78   95 |  Michigan St.
 119  Courtney Ogden            =  +5.11      246  |   +1.46  568 |   +3.66   19 |  +40.59   28 |  Michigan
 120  Solè Williams             =  +5.11      384  |   +3.69   73 |   +1.42  459 |  +18.63  394 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jade Tillman              =  +5.10      269  |   +3.13  127 |   +1.97  255 |  +28.14  148 |  Ole Miss
 122  Gia Cooke                 =  +5.09      409  |   +3.76   65 |   +1.32  501 |  +19.01  373 |  West Virginia
 123  Daniela Abies             =  +5.08      399  |   +3.39   99 |   +1.69  356 |  +21.45  300 |  St. John's (NY)
 124  Shaila Nde                =  +5.04      427  |   +2.65  197 |   +2.39  133 |  +19.18  364 |  Kansas St.
 125  Lanie Grant               =  +5.03      375  |   +3.98   57 |   +1.05  681 |  +29.31  131 |  TCU
 126  Maya Makalusky            =  +5.02      324  |   +3.02  137 |   +2.00  247 |  +27.66  160 |  Indiana
 127  Lizzy Spaight             =  +5.01      164  |   +2.83  166 |   +2.18  186 |  +44.07   11 |  Texas
 128  Jessica Dimaro            =  +4.99      260  |   +2.04  346 |   +2.95   57 |  +30.44  110 |  Virginia Tech
 129  Kailey Woolston           =  +4.98      411  |   +2.84  164 |   +2.15  201 |  +20.79  324 |  BYU
 130  Jessie-May Hall           =  +4.97      304  |   +4.29   40 |   +0.68  980 |  +29.94  121 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Guyton            =  +4.94      304  |   +4.36   37 |   +0.59 1055 |  +37.77   41 |  Illinois
 132  Aaliyah Chavez            =  +4.93      390  |   +2.21  294 |   +2.72   92 |  +22.11  282 |  Oklahoma
 133  Sara Sambolic             =  +4.92      200  |   +2.75  184 |   +2.17  189 |  +35.89   51 |  Michigan St.
 134  Blanca Quinonez           =  +4.92      349  |   +1.87  398 |   +3.05   50 |  +13.69  559 |  UConn
 135  Naomi White               =  +4.92      372  |   +2.90  155 |   +2.02  242 |  +26.05  199 |  Tennessee
 136  Claire Johnson            =  +4.90      363  |   +2.96  146 |   +1.94  260 |  +19.39  357 |  Murray St.
 137  KK Bransford              =  +4.90      351  |   +2.44  242 |   +2.46  125 |  +18.40  402 |  UCLA
 138  Me'Arah O'Neal            =  +4.87      294  |   +2.12  321 |   +2.76   85 |  +38.44   35 |  Kentucky
 139  Karlee White              =  +4.85      385  |   +3.68   75 |   +1.17  600 |   +8.32  817 |  Harvard
 140  Audi Crooks               =  +4.80      368  |   +2.94  149 |   +1.86  293 |  +24.22  229 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taliyah Henderson         =  +4.80      334  |   +1.98  365 |   +2.82   75 |  +21.26  306 |  Clemson
 142  Kennedy Simpson           =  +4.80      248  |   +2.65  199 |   +2.15  199 |  +29.57  127 |  Tulane
 143  Kate Sears                =  +4.79      352  |   +3.09  132 |   +1.70  351 |  +27.97  153 |  Virginia Tech
 144  Lety Vasconcelos          =  +4.78      205  |   +1.56  515 |   +3.22   42 |  +45.26    7 |  Illinois
 145  Jasmine Brown-Hagger      =  +4.76      296  |   +1.96  369 |   +2.80   78 |  +39.54   30 |  Illinois
 146  Madison Francis           =  +4.71      373  |   +3.82   62 |   +0.89  804 |  +23.68  246 |  Mississippi St.
 147  Kennedie Shuler           =  +4.69      392  |   +2.76  181 |   +1.94  261 |  +10.01  719 |  Oregon St.
 148  Ava Watson                =  +4.67      400  |   +2.51  226 |   +2.16  195 |  +22.57  273 |  Ohio St.
 149  Clara Silva               =  +4.66      376  |   +2.63  202 |   +2.03  240 |  +29.54  128 |  TCU
 150  Naomi Jones               =  +4.65      310  |   +3.05  135 |   +1.59  382 |  +30.20  114 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Diawna Carter-Hartley     =  +4.65      294  |   +2.73  186 |   +1.91  275 |  +13.14  584 |  Xavier
 152  Mia Woolfolk              =  +4.64      359  |   +2.42  246 |   +2.22  177 |  +32.36   87 |  Vanderbilt
 153  Gisella Maul              =  +4.59      353  |   +2.71  189 |   +1.87  289 |  +20.91  320 |  California
 154  Savannah Swords           =  +4.57      291  |   +3.21  115 |   +1.36  488 |  +33.66   73 |  Kentucky
 155  Skye Belker               =  +4.53      402  |   +1.65  471 |   +2.88   65 |  +11.58  642 |  Princeton
 156  Alex-Anne Bessette        =  +4.52      241  |   +3.25  110 |   +1.27  533 |  +23.07  261 |  Iowa St.
 157  Mia Pauldo                =  +4.52      510  |   +3.36  102 |   +1.15  610 |  +22.73  268 |  Rutgers
 158  Sara Okeke                =  +4.50      315  |   +4.09   48 |   +0.41 1203 |  +30.17  115 |  Southern California
 159  Rashunda Jones            =  +4.49      432  |   +2.60  208 |   +1.89  282 |  +23.15  257 |  Arizona St.
 160  Bri McDaniel              =  +4.47      287  |   +2.00  360 |   +2.47  123 |  +19.68  350 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Aniya Trent               =  +4.46      344  |   +2.59  209 |   +1.86  295 |  +27.54  163 |  Virginia Tech
 162  Tzoana Tampakou           =  +4.45      261  |   +1.96  368 |   +2.48  121 |  +23.10  259 |  Kansas St.
 163  Ashley Sofilkanich        =  +4.44      207  |   +2.05  343 |   +2.40  131 |  +43.08   16 |  Michigan
 164  Gina Garcia               =  +4.44      432  |   +3.06  134 |   +1.37  481 |  +18.17  407 |  Kansas St.
 165  Anna Minaeva              =  +4.43      237  |   +2.19  296 |   +2.24  172 |  +43.29   15 |  LSU
 166  Gianna Corbitt            =  +4.43      325  |   +1.83  410 |   +2.60  107 |  +24.02  234 |  Miami (FL)
 167  Aaliyah Moore             =  +4.43      283  |   +2.34  267 |   +2.08  216 |  +26.15  196 |  Tennessee
 168  Desiree Wooten            =  +4.41      485  |   +2.52  223 |   +1.89  283 |  +12.55  607 |  NC State
 169  Autumn Fleary             =  +4.39      281  |   +2.47  235 |   +1.92  270 |  +14.44  527 |  Duke
 170  Kennedy Fauntleroy        =  +4.38      386  |   +2.98  142 |   +1.40  467 |  +24.02  233 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Reese Beaty               =  +4.38      397  |   +2.91  154 |   +1.47  436 |  +22.49  276 |  Mississippi St.
 172  Judit Valero              =  +4.37      406  |   +1.02  780 |   +3.35   31 |  +26.52  182 |  Butler
 173  Brooklyn Meyer            =  +4.36      327  |   +3.65   81 |   +0.72  955 |   +6.97  916 |  South Dakota St.
 174  Jess-Mine Zodia           =  +4.35      281  |   +2.09  332 |   +2.26  165 |  +24.93  215 |  Miami (FL)
 175  Mykelle Richards          =  +4.34      215  |   +1.35  614 |   +2.99   53 |  +35.34   57 |  Alabama
 176  Hannah Chicken            =  +4.34      335  |   +2.53  219 |   +1.80  305 |  +17.92  413 |  Illinois St.
 177  Tori Oehrlein             =  +4.33      254  |   +3.94   60 |   +0.39 1221 |  +30.44  111 |  Minnesota
 178  Madison Morson            =  +4.32      340  |   +0.99  803 |   +3.34   33 |  +23.43  252 |  Arizona St.
 179  Cassie Gallagher          =  +4.32      427  |   +2.53  220 |   +1.79  312 |   +9.76  735 |  Marshall
 180  Timea Gardiner            =  +4.31      324  |   +2.64  201 |   +1.67  361 |  +19.25  362 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ayla McDowell             =  +4.30      115  |   +2.16  312 |   +2.14  203 |  +44.06   12 |  South Carolina
 182  Shay Bollin               =  +4.30      238  |   +2.25  282 |   +2.05  233 |  +29.40  130 |  Wisconsin
 183  Nunu Agara                =  +4.29      330  |   +1.40  597 |   +2.89   63 |  +21.21  309 |  Maryland
 184  Meredith Venner           =  +4.28      262  |   +2.76  182 |   +1.52  408 |  +31.32  101 |  Pittsburgh
 185  Isimenme Ozzy-Momodu      =  +4.26      242  |   +2.86  161 |   +1.40  466 |  +29.89  122 |  Oklahoma
 186  Kymora Johnson            =  +4.25      489  |   +4.03   50 |   +0.23 1381 |  +10.21  706 |  Virginia
 187  Jordan Marshall           =  +4.25      367  |   +1.48  547 |   +2.77   84 |  +21.06  315 |  Louisiana Tech
 188  Jada Richard              =  +4.25      405  |   +2.11  322 |   +2.14  204 |  +21.74  291 |  Ole Miss
 189  Chyra Evans               =  +4.25      337  |   +2.19  297 |   +2.06  229 |  +18.74  387 |  Utah
 190  Ryann Bennett             =  +4.24      249  |   +3.70   70 |   +0.54 1092 |  +27.78  156 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Ari Long                  =  +4.24      455  |   +2.50  230 |   +1.74  334 |  +14.76  512 |  Oregon
 192  Logan Nissley             =  +4.24      186  |   +3.12  128 |   +1.12  638 |  +33.14   77 |  Nebraska
 193  Madison St. Rose          =  +4.22      424  |   +4.31   39 |   -0.09 1725 |  +19.46  355 |  Notre Dame
 194  Kennedy Klick             =  +4.22      208  |   +3.25  109 |   +0.97  737 |  +31.99   92 |  Minnesota
 195  Delaney Thomas            =  +4.21      265  |   +2.13  317 |   +2.08  219 |  +14.35  532 |  Duke
 196  Kennedy Cambridge         =  +4.21      414  |   +0.86  897 |   +3.36   30 |  +21.69  292 |  Ohio St.
 197  Amori Jarrett             =  +4.21      272  |   +2.01  357 |   +2.20  179 |  +22.11  283 |  Rhode Island
 198  Taylor Feldman            =  +4.20      158  |   +2.12  319 |   +2.07  224 |  +25.54  207 |  High Point
 199  Avary Cain                =  +4.19      418  |   +2.96  145 |   +1.23  560 |  +15.61  482 |  Oregon
 200  Hilke Feldrappe           =  +4.17      391  |   +1.44  573 |   +2.73   90 |   +9.53  750 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Chloe Briggs              =  +4.17      384  |   +2.02  354 |   +2.15  200 |  +11.39  652 |  California Baptist
 202  Brihanna Crittendon       =  +4.17      218  |   +0.96  817 |   +3.21   45 |  +34.70   63 |  Texas
 203  Taryn Barbot              =  +4.16      460  |   +2.81  171 |   +1.35  490 |  +24.08  231 |  Pittsburgh
 204  Brinley Cannon            =  +4.15      349  |   +2.35  262 |   +1.80  306 |  +20.88  321 |  BYU
 205  Tianna Chambers           =  +4.13      376  |   +1.63  478 |   +2.50  115 |  +29.31  132 |  Alabama
 206  Kristina Ouimette         =  +4.13      318  |   +3.29  106 |   +0.84  849 |  +12.57  605 |  Green Bay
 207  Ayanna-Sarai Darrington   =  +4.13      218  |   +1.61  487 |   +2.52  113 |  +28.96  140 |  Arizona St.
 208  Qadence Samuels           =  +4.12      452  |   +2.63  204 |   +1.50  423 |  +11.86  632 |  NC State
 209  Melissa Guillet           =  +4.12      301  |   +3.56   84 |   +0.56 1078 |  +23.93  236 |  Mississippi St.
 210  Brooke Moore              =  +4.11      258  |   +1.73  436 |   +2.37  138 |  +25.67  205 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Meredith Mayes            =  +4.08      175  |   +2.58  211 |   +1.50  419 |  +24.70  221 |  Abilene Christian
 212  Lili Krasovec             =  +4.06      358  |   +1.48  554 |   +2.59  109 |  +27.05  172 |  Butler
 213  Malia Samuels             =  +4.06      394  |   +1.90  389 |   +2.16  191 |  +22.43  278 |  Indiana
 214  Caliyah DeVillasee        =  +4.06      426  |   +2.65  198 |   +1.41  461 |   +9.03  778 |  Cincinnati
 215  Elsa Lemmilä              =  +4.06      336  |   +1.43  579 |   +2.63  104 |  +23.39  254 |  Ohio St.
 216  Stailee Heard             =  +4.06      436  |   +2.98  143 |   +1.08  662 |  +20.92  319 |  Oklahoma St.
 217  Mackenzie Nelson          =  +4.05      413  |   -0.16 1714 |   +4.21    4 |  +18.24  406 |  Clemson
 218  Jordan Speiser            =  +4.05      381  |   +2.42  245 |   +1.63  374 |  +23.61  247 |  Oklahoma
 219  Khamil Pierre             =  +4.05      460  |   +3.46   89 |   +0.58 1059 |  +12.19  619 |  NC State
 220  Bella Hines               =  +4.03      287  |   +1.96  371 |   +2.07  221 |  +32.17   89 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Claire O'Connor           =  +4.03      209  |   +2.56  216 |   +1.47  435 |  +21.49  298 |  Colorado
 222  Olivia Vukosa             =  +4.02      231  |   +0.75  963 |   +3.27   37 |  +15.40  492 |  UConn
 223  Meghan Andersen           =  +4.01      406  |   +2.69  191 |   +1.32  506 |  +15.29  496 |  Fairfield
 224  Fliss Henderson           =  +4.01      359  |   +2.38  255 |   +1.63  372 |   +7.94  846 |  Columbia
 225  Mara Braun                =  +4.00      403  |   +3.16  124 |   +0.84  845 |  +25.81  202 |  Minnesota
 226  Shawnee Nordstrom         =  +3.97      381  |   +2.51  227 |   +1.46  440 |  +11.62  639 |  LMU (CA)
 227  Nevaeh Foster             =  +3.97      391  |   +1.67  460 |   +2.30  157 |  +13.99  549 |  UIC
 228  Alisa Williams            =  +3.96      228  |   +2.17  311 |   +1.79  311 |  +27.49  166 |  Indiana
 229  Olivia Hutcherson         =  +3.95      373  |   +1.59  497 |   +2.36  139 |   +9.92  723 |  Princeton
 230  Adaline Sheplee           =  +3.95      326  |   +3.15  125 |   +0.80  882 |  +22.10  284 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ny'Ceara Pryor            =  +3.94      469  |   +2.19  300 |   +1.76  324 |  +18.88  379 |  St. John's (NY)
 232  Giselle Janowski          =  +3.94      228  |   +1.63  481 |   +2.31  153 |  +27.30  170 |  Wisconsin
 233  Carys Baker               =  +3.94      329  |   +1.91  384 |   +2.03  239 |  +31.37   99 |  Louisville
 234  Jhai Johnson              =  +3.94      245  |   +2.61  207 |   +1.32  502 |  +35.76   53 |  Vanderbilt
 235  Ace Austin                =  +3.92      529  |   +3.33  103 |   +0.59 1052 |  +25.58  206 |  Alabama
 236  Fatmata Janneh            =  +3.92      342  |   +2.87  160 |   +1.06  672 |  +26.50  183 |  Tennessee
 237  Fatou Diakite             =  +3.91      338  |   +3.23  112 |   +0.68  986 |  +17.15  442 |  South Fla.
 238  Sienna Harvey             =  +3.86      407  |   +1.73  437 |   +2.13  205 |  +15.77  478 |  Iowa St.
 239  Johnea Donahue            =  +3.86      427  |   +3.74   69 |   +0.12 1501 |   +9.73  737 |  Georgetown
 240  Alexia Weaver             =  +3.86      387  |   +2.33  273 |   +1.53  406 |  +18.62  395 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Evalyse Cole              =  +3.86      315  |   +1.02  778 |   +2.83   71 |   +9.44  755 |  Toledo
 242  Laia Conesa               =  +3.85      341  |   +2.83  167 |   +1.03  694 |  +17.50  427 |  Utah
 243  Julia Scott               =  +3.85      220  |   +2.38  254 |   +1.47  434 |  +23.48  251 |  Clemson
 244  Lainie Douglas            =  +3.85      364  |   +2.94  151 |   +0.91  791 |  +12.14  621 |  Missouri St.
 245  Nevaeh Jackson            =  +3.85      465  |   +1.60  494 |   +2.25  170 |  +24.59  223 |  Butler
 246  Maddi Stewart             =  +3.82      170  |   +1.00  794 |   +2.83   74 |  +38.35   37 |  Nebraska
 247  Tanja Valancic            =  +3.82      391  |   +2.47  237 |   +1.35  491 |   +2.44 1287 |  Washington St.
 248  Milan Brown               =  +3.81      377  |   +0.60 1082 |   +3.22   43 |  +18.66  391 |  Georgia
 249  Adriana Díaz              =  +3.79      198  |   +3.69   71 |   +0.10 1521 |  +26.50  184 |  Ohio St.
 250  Ambrosia Cole             =  +3.79      428  |   +1.46  564 |   +2.33  149 |  +14.01  548 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Divine Tumba              =  +3.78      219  |   +1.61  488 |   +2.17  188 |  +22.56  274 |  West Virginia
 252  Kayla Nelms               =  +3.78      215  |   +3.45   92 |   +0.34 1265 |  +29.95  120 |  Baylor
 253  Mary Moses Amaniyo        =  +3.78      297  |   +1.29  650 |   +2.49  119 |   +9.81  732 |  UTEP
 254  Elodie Lutbert            =  +3.78      371  |   +2.56  213 |   +1.21  573 |  +13.60  563 |  Houston
 255  Rhyan Mogel               =  +3.77      317  |   +1.52  534 |   +2.25  168 |  +13.70  558 |  Portland
 256  Skye Owen                 =  +3.77      283  |   +2.19  298 |   +1.58  387 |  +24.46  225 |  Florida
 257  Rylie Theuerkauf          =  +3.76      296  |   +2.06  342 |   +1.71  346 |  +27.43  167 |  Tennessee
 258  Addison Harris            =  +3.76      234  |   -0.19 1751 |   +3.95   10 |  +11.06  662 |  Montana St.
 259  Ashlyn Koupal             =  +3.76      235  |   +2.69  192 |   +1.07  663 |  +32.05   91 |  Nebraska
 260  Kennadi Williams          =  +3.76      231  |   +0.91  846 |   +2.85   68 |  +33.29   76 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Mecailin Marshall         =  +3.75      299  |   +2.33  272 |   +1.41  462 |  +15.90  477 |  Colorado
 262  Adeang Ring               =  +3.74      212  |   +1.82  415 |   +1.93  267 |  +16.38  462 |  Virginia
 263  Ariyana Cradle            =  +3.74      221  |   +1.83  408 |   +1.90  279 |  +31.25  102 |  Louisville
 264  Edina Strausz             =  +3.73      337  |   +1.27  663 |   +2.47  124 |  +21.13  310 |  Tulane
 265  Aliyahna Morris           =  +3.73      363  |   +2.50  229 |   +1.23  563 |  +10.36  702 |  Arizona
 266  Savannah Catalon          =  +3.72      463  |   +1.37  610 |   +2.35  144 |   +5.76 1013 |  Seton Hall
 267  Camille Williams          =  +3.71      128  |   +2.86  162 |   +0.85  834 |  +44.29    9 |  TCU
 268  Taryn Sides               =  +3.68      491  |   +0.69 1008 |   +2.98   54 |  +15.98  475 |  Kansas St.
 269  Trinity Jones             =  +3.66      297  |   +0.93  831 |   +2.73   91 |  +20.36  334 |  Maryland
 270  Emilee Skinner            =  +3.64      219  |   +2.28  278 |   +1.37  483 |  +13.24  579 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Lola Lampley              =  +3.63      210  |   +1.53  525 |   +2.10  211 |  +42.04   21 |  LSU
 272  Lola Donez                =  +3.62      323  |   +1.30  648 |   +2.32  151 |  +18.70  389 |  Fresno St.
 273  Madison O'Connor          =  +3.60      177  |   +0.51 1147 |   +3.10   48 |  +15.00  503 |  Montana St.
 274  Camdyn Nelson             =  +3.59      469  |   +2.65  196 |   +0.94  759 |   +8.71  799 |  Northwestern
 275  Marta Llompart            =  +3.58      440  |   +2.00  358 |   +1.58  390 |  +11.80  634 |  Houston
 276  Jamison Philip            =  +3.57      219  |   +0.75  968 |   +2.83   73 |  +13.06  589 |  Montana St.
 277  Moriah Murray             =  +3.57      407  |   +3.20  119 |   +0.37 1241 |  +17.03  449 |  Florida
 278  Justine Loubens           =  +3.57      108  |   +1.79  424 |   +1.78  316 |  +40.44   29 |  South Carolina
 279  Jill Jekot                =  +3.57      313  |   +2.06  340 |   +1.50  418 |   +4.31 1136 |  Saint Joseph's
 280  Nya Smith                 =  +3.56      422  |   +1.78  428 |   +1.78  315 |  +18.81  383 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Kennedy Sanders           =  +3.56      312  |   +2.37  257 |   +1.19  586 |  +15.42  490 |  Colorado
 282  Oluchi Okananwa           =  +3.56      324  |   +2.94  150 |   +0.62 1034 |  +18.84  382 |  Maryland
 283  Taliah Scott              =  +3.55      418  |   +2.99  141 |   +0.56 1080 |  +25.34  210 |  Baylor
 284  Brooke Quarles-Daniels    =  +3.55      123  |   +1.48  557 |   +2.07  223 |  +35.83   52 |  South Carolina
 285  Saniyah King              =  +3.54      362  |   +0.74  975 |   +2.80   77 |   +8.67  800 |  Seton Hall
 286  Jaylah Lampley            =  +3.52      397  |   +2.08  335 |   +1.44  447 |  +23.88  239 |  Rutgers
 287  Zoe Best                  =  +3.52      329  |   +1.59  495 |   +1.92  269 |   +6.00  997 |  Charlotte
 288  Lucia Yenes               =  +3.50      304  |   +2.88  156 |   +0.61 1037 |  +12.35  612 |  San Francisco
 289  Arianna Roberson          =  +3.50      240  |   +2.22  289 |   +1.27  534 |  +11.35  655 |  Duke
 290  Gracie Merkle             =  +3.49      250  |   +2.55  217 |   +0.95  755 |  +29.29  133 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Janeya Grant              =  +3.49      369  |   +1.41  596 |   +2.08  220 |  +19.68  349 |  St. John's (NY)
 292  Trista Fayta              =  +3.49      386  |   +2.18  302 |   +1.30  519 |  +14.94  505 |  Illinois St.
 293  Kenzie Hare               =  +3.48      412  |   +2.21  292 |   +1.27  540 |  +21.24  308 |  Indiana
 294  Sophie Burrows            =  +3.48      285  |   +3.53   87 |   -0.05 1678 |  +19.82  347 |  North Carolina
 295  Martina Borrellas         =  +3.46      327  |   +2.68  193 |   +0.78  894 |  +19.01  372 |  Rhode Island
 296  McKenna Johnson           =  +3.46      302  |   +2.49  233 |   +0.97  736 |  +11.66  638 |  Green Bay
 297  Cearah Parchment          =  +3.46      166  |   +2.62  206 |   +0.85  842 |  +38.25   38 |  Illinois
 298  Marya Boiko               =  +3.46      146  |   +1.41  593 |   +2.05  232 |  +35.96   49 |  Maryland
 299  Rachael Okokoh            =  +3.46      203  |   +0.35 1274 |   +3.11   46 |  +29.27  136 |  Ole Miss
 300  Taylor Barbot             =  +3.45      414  |   +2.39  250 |   +1.06  673 |  +23.87  242 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Savannah Henderson        =  +3.44      325  |   +2.76  183 |   +0.69  977 |  +18.43  401 |  Florida St.
 302  Delanie Hill              =  +3.44      382  |   +2.47  236 |   +0.97  733 |  +17.45  431 |  Rhode Island
 303  Saniya Jackson            =  +3.40      438  |   +1.55  516 |   +1.85  296 |  +24.19  230 |  Butler
 304  Ja'Mia Harris             =  +3.40      365  |   +1.67  458 |   +1.73  338 |  +11.42  651 |  Auburn
 305  Rusne Augustinaite        =  +3.40      264  |   +1.30  645 |   +2.10  213 |  +21.63  294 |  Clemson
 306  Ellie Muller              =  +3.39      286  |   +3.20  118 |   +0.19 1427 |  +17.64  420 |  Missouri
 307  Shannon Dowell            =  +3.39      353  |   +1.20  693 |   +2.19  182 |  +17.74  418 |  California
 308  Madison Greene            =  +3.38      275  |   +1.30  646 |   +2.08  215 |  +30.88  105 |  Vanderbilt
 309  Aiyana Mitchell           =  +3.38      260  |   +1.49  546 |   +1.88  286 |  +31.84   93 |  Vanderbilt
 310  Dora Toman                =  +3.38      338  |   +2.20  295 |   +1.18  594 |  +18.85  381 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Brynn McGaughy            =  +3.38      308  |   +2.41  247 |   +0.97  740 |  +29.45  129 |  Washington
 312  Anaya Hardy               =  +3.37      370  |   +1.72  443 |   +1.65  366 |  +18.49  400 |  Notre Dame
 313  Khyala Ngodu              =  +3.37      324  |   +2.05  345 |   +1.32  505 |  +17.60  421 |  West Virginia
 314  Stefanie Ingram           =  +3.36      433  |   +3.19  120 |   +0.17 1445 |  +14.15  541 |  South Fla.
 315  Kiyomi McMiller           =  +3.36      283  |   +1.73  438 |   +1.63  373 |  +12.50  608 |  Florida
 316  Rylee Little              =  +3.34      251  |   +2.10  330 |   +1.24  557 |  +20.82  322 |  Utah
 317  Reese Ross                =  +3.33      361  |   +2.44  241 |   +0.89  812 |  +27.18  171 |  Baylor
 318  Lay Fantroy               =  +3.32      395  |   +1.10  739 |   +2.23  174 |  +20.58  330 |  Texas St.
 319  Emilee Fox                =  +3.32      338  |   +3.68   74 |   -0.36 1975 |   +5.12 1070 |  South Dakota St.
 320  Ky'She Lunan              =  +3.31      378  |   +1.40  598 |   +1.91  277 |  +14.03  547 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Cali Smallwood            =  +3.31      214  |   +2.64  200 |   +0.67  989 |  +25.30  211 |  Mississippi St.
 322  Talexa Weeter             =  +3.30      184  |   +1.50  540 |   +1.80  307 |  +27.59  161 |  Oklahoma St.
 323  Sofia Ceppellotti         =  +3.29      409  |   +2.46  238 |   +0.83  856 |  +21.09  312 |  Texas St.
 324  Filipa Barros             =  +3.29      391  |   +2.34  266 |   +0.95  752 |  +15.28  497 |  Utah
 325  Olivia Jones              =  +3.29      407  |   +2.44  243 |   +0.85  831 |   +7.00  913 |  Harvard
 326  Nene Ndiaye               =  +3.28      411  |   +2.72  188 |   +0.57 1076 |  +20.66  327 |  Oklahoma St.
 327  Jocelyn Faison            =  +3.27      214  |   +1.24  677 |   +2.04  236 |  +23.89  238 |  Iowa
 328  Taliyah Parker            =  +3.26      243  |   +0.69 1017 |   +2.58  110 |  +22.67  271 |  Florida
 329  Katie Fiso                =  +3.25      528  |   +4.02   53 |   -0.76 2358 |  +12.18  620 |  Oregon
 330  Kimora Fields             =  +3.25      230  |   +2.17  309 |   +1.08  658 |  +21.40  302 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nikki Kerstein            =  +3.24      194  |   +1.71  445 |   +1.53  403 |  +29.64  125 |  Wisconsin
 332  Brianna McDermott         =  +3.24      262  |   +1.76  431 |   +1.48  431 |   +4.44 1123 |  Holy Cross
 333  Lara Somfai               =  +3.23      342  |   +1.81  416 |   +1.42  460 |  +28.42  146 |  TCU
 334  Jailyn Banks              =  +3.21      307  |   +1.15  721 |   +2.06  227 |  +19.25  361 |  Georgia
 335  Aneisha Scott             =  +3.19      450  |   +3.11  129 |   +0.08 1541 |  +14.40  530 |  Richmond
 336  Katie Vasecka             =  +3.19      336  |   +2.17  308 |   +1.02  705 |   +4.17 1142 |  South Dakota St.
 337  Addison Baxter            =  +3.19      349  |   +1.64  474 |   +1.55  397 |   +9.69  739 |  Miami (OH)
 338  Zennia Thomas             =  +3.19      290  |   +2.39  249 |   +0.80  885 |  +26.64  180 |  Rutgers
 339  Reniya Kelly              =  +3.18      368  |   +1.91  386 |   +1.27  532 |  +13.77  555 |  North Carolina
 340  Leah Macy                 =  +3.18      461  |   +1.82  412 |   +1.36  485 |  +16.92  450 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Prasayus Notoa            =  +3.17      334  |   +1.80  422 |   +1.37  480 |  +19.27  360 |  BYU
 342  Aryss Macktoon            =  +3.17      182  |   +1.38  603 |   +1.78  314 |  +26.19  192 |  Mississippi St.
 343  Ruby Whitehorn            =  +3.16      411  |   +1.69  454 |   +1.47  432 |  +21.47  299 |  Arizona St.
 344  Dakota Howard             =  +3.16      287  |   +0.87  879 |   +2.29  160 |  +21.31  303 |  Georgia
 345  Meeyah Green              =  +3.15      184  |   +2.21  293 |   +0.95  754 |  +26.14  197 |  Clemson
 346  Allison Heathcock         =  +3.15      374  |   +1.48  556 |   +1.67  360 |   +4.22 1137 |  Creighton
 347  Emma Troxell              =  +3.14      209  |   +2.07  337 |   +1.07  665 |  +20.63  328 |  Abilene Christian
 348  Arisa Ihara               =  +3.13      393  |   +2.74  185 |   +0.39 1219 |  +15.45  488 |  Richmond
 349  Reychel Douglas           =  +3.13      185  |   +1.06  760 |   +2.07  222 |  +22.80  266 |  Rice
 350  Ksenija Scepanovic        =  +3.13      377  |   +1.18  705 |   +1.94  258 |   +8.17  825 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Mekhia Chase              =  +3.12      354  |   +2.56  215 |   +0.56 1081 |  +17.29  439 |  Fresno St.
 352  Chloe Sotell              =  +3.12      144  |   +1.84  406 |   +1.28  529 |  +37.13   44 |  Maryland
 353  Jess Ross                 =  +3.11      291  |   +1.90  392 |   +1.21  575 |   +6.85  927 |  Massachusetts
 354  Marley Washenitz          =  +3.10      240  |   +2.73  187 |   +0.36 1243 |   +6.96  918 |  UNLV
 355  Kaleo Anderson            =  +3.10      270  |   +1.04  773 |   +2.06  230 |  +25.11  212 |  Virginia Tech
 356  Kassie Ingram             =  +3.09      340  |   +1.32  635 |   +1.77  318 |  +10.09  715 |  Marshall
 357  Payton Hull               =  +3.09      271  |   +1.63  483 |   +1.46  437 |  +17.86  414 |  Abilene Christian
 358  Rainey Welson             =  +3.08      229  |   +1.22  684 |   +1.86  294 |  +20.09  341 |  Maryland
 359  Gabby White               =  +3.08      290  |   +2.31  275 |   +0.77  909 |  +18.72  388 |  North Carolina
 360  Erin Woodson              =  +3.08      215  |   +2.25  285 |   +0.83  855 |  +17.52  426 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Olivia Hamlin             =  +3.08      418  |   +2.77  178 |   +0.31 1289 |  +18.09  409 |  BYU
 362  Madalena Amaro            =  +3.07      360  |   +0.89  860 |   +2.19  183 |  +12.22  617 |  Monmouth
 363  Addy Brown                =  +3.07      295  |   +1.92  383 |   +1.15  614 |  +15.15  499 |  UCLA
 364  Ehis Etute                =  +3.07      453  |   +3.32  104 |   -0.25 1884 |  +13.33  574 |  Oregon
 365  Nevaeh Thomas             =  +3.07      378  |   +2.16  313 |   +0.91  786 |  +14.82  508 |  Illinois St.
 366  Leah Harmon               =  +3.06      298  |   +2.27  279 |   +0.79  889 |  +27.52  165 |  Minnesota
 367  Maysen Hill               =  +3.06      295  |   +1.99  361 |   +1.06  669 |  +28.10  150 |  Pittsburgh
 368  Mataya Gayle              =  +3.05      376  |   +2.79  174 |   +0.26 1339 |   +9.74  736 |  Penn
 369  Addison Deal              =  +3.05      337  |   +3.21  116 |   -0.16 1799 |  +21.25  307 |  Wisconsin
 370  Lourdes Da Silva Costa    =  +3.04      393  |   +1.25  675 |   +1.80  308 |  +10.84  676 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Tori Schlagel             =  +3.04      329  |   +2.37  258 |   +0.68  985 |   +8.66  801 |  South Dakota
 372  Bralyah Miller            =  +3.04      143  |   +2.15  316 |   +0.89  807 |  +14.18  539 |  North Texas
 373  Lilyana Fontcha           =  +3.03      234  |   +0.33 1281 |   +2.69   98 |  +16.46  459 |  New Mexico St.
 374  Anya McKenzie             =  +3.02      219  |   +1.56  510 |   +1.46  439 |  +14.12  545 |  New Hampshire
 375  Ellie Brueggemann         =  +3.02      231  |   +3.76   66 |   -0.74 2330 |  +21.31  304 |  Oklahoma St.
 376  Kierra Morrow             =  +3.02      281  |   +0.63 1058 |   +2.39  134 |   +9.37  762 |  Elon
 377  Kendall Puryear           =  +3.02      330  |   +1.43  580 |   +1.59  383 |  +13.47  570 |  South Fla.
 378  Vernell Atamah            =  +3.01      212  |   +1.70  449 |   +1.31  517 |  +36.25   47 |  Vanderbilt
 379  Syvannah Dawson           =  +3.00      294  |   +2.06  341 |   +0.94  757 |  +20.61  329 |  St. John's (NY)
 380  Keira Lindemans           =  +3.00      163  |   +2.36  259 |   +0.64 1008 |  +12.27  615 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Katie Collins             =  +3.00      380  |   +2.10  328 |   +0.90  796 |   +9.69  740 |  Penn
 382  Tjasa Turnsek             =  +3.00      350  |   +1.23  678 |   +1.76  321 |  +14.91  507 |  Iowa St.
 383  Gigi Bower                =  +2.99      165  |   +1.55  520 |   +1.44  444 |  +11.55  645 |  Ohio
 384  Keziah Lofton             =  +2.99      113  |   +1.02  781 |   +1.97  253 |  +43.59   14 |  Oklahoma
 385  Bonnie Deas               =  +2.97      218  |   +1.09  740 |   +1.88  287 |  +23.91  237 |  UCLA
 386  Emma Risch                =  +2.97      300  |   +1.89  394 |   +1.09  656 |  +16.03  471 |  Florida St.
 387  Albina Syla               =  +2.97      268  |   +1.96  370 |   +1.02  709 |  +21.75  290 |  California
 388  Ines Noguero              =  +2.97      336  |   +1.79  423 |   +1.18  593 |   +5.56 1031 |  Georgia Tech
 389  Jade Weathersby           =  +2.97      205  |   +1.53  530 |   +1.45  442 |  +13.16  583 |  Florida
 390  Emma Broliron             =  +2.96      175  |   +1.31  639 |   +1.65  367 |  +27.95  154 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Grace McCallop            =  +2.96      199  |   +0.83  916 |   +2.12  206 |  +21.61  295 |  Arkansas
 392  Leia Edwards              =  +2.96      233  |   +2.10  329 |   +0.86  828 |   +5.63 1025 |  Lehigh
 393  Leah Philpotts            =  +2.95      262  |   +0.11 1454 |   +2.84   70 |  +10.09  714 |  Stony Brook
 394  Khady Leye                =  +2.95      382  |   +3.40   97 |   -0.45 2075 |  +10.89  668 |  NC State
 395  Elisa Mevius              =  +2.95      408  |   +2.51  225 |   +0.43 1177 |   +8.91  785 |  Green Bay
 396  Grace Oliver              =  +2.94      319  |   +2.10  327 |   +0.84  847 |   +7.04  905 |  Boston College
 397  Ahrray Young              =  +2.93      278  |   +1.03  775 |   +1.90  278 |   +9.26  767 |  UC Irvine
 398  Jordin Blackmon           =  +2.93      306  |   +1.24  676 |   +1.69  352 |  +18.93  377 |  Rice
 399  Kelsey Joens              =  +2.93      404  |   +2.02  356 |   +0.91  785 |   +1.58 1360 |  Villanova
 400  Riley Makalusky           =  +2.93      215  |   +1.53  531 |   +1.40  465 |  +26.48  185 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Emily Fisher              =  +2.92      185  |   +1.04  771 |   +1.88  288 |  +30.06  119 |  Nebraska
 402  Tatum Greene              =  +2.92      348  |   +0.91  843 |   +2.01  244 |  +16.21  467 |  Florida St.
 403  Alyssa Latham             =  +2.92      281  |   +1.84  404 |   +1.07  664 |  +24.07  232 |  Virginia Tech
 404  Anete Adler               =  +2.91      107  |   +1.80  420 |   +1.12  642 |  +27.04  173 |  Colorado
 405  Maddy Skorupski           =  +2.91      433  |   +2.82  170 |   +0.10 1528 |   +8.49  812 |  Green Bay
 406  Kaety L'Amoreaux          =  +2.91      468  |   +2.38  253 |   +0.53 1104 |  +13.08  588 |  Fairfield
 407  Achol Akot                =  +2.90      270  |   +1.55  519 |   +1.35  492 |  +14.70  514 |  North Carolina
 408  Júlia Garcia Roig         =  +2.90      341  |   +0.84  911 |   +2.06  228 |   +8.06  840 |  Drexel
 409  Jaecy Eggers              =  +2.89      351  |   +3.09  133 |   -0.20 1842 |   +9.59  745 |  Eastern Wash.
 410  Ayanna Franks             =  +2.89      359  |   +1.86  401 |   +1.02  695 |   +6.12  990 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Amayah Garcia             =  +2.89      247  |   +1.95  375 |   +0.94  762 |  +27.74  157 |  Washington
 412  Macie Arzner              =  +2.88      231  |   +1.18  706 |   +1.70  349 |  +26.12  198 |  Pittsburgh
 413  Caitlin Kramer            =  +2.88      440  |   +1.38  607 |   +1.50  420 |  +14.39  531 |  Colorado St.
 414  Mya Babbitt               =  +2.88      301  |   +2.18  301 |   +0.69  973 |  +17.33  436 |  Iowa St.
 415  Isi Etute                 =  +2.88      268  |   +1.85  403 |   +1.02  696 |  +28.09  152 |  Texas
 416  Lainey Spear              =  +2.88      285  |   +1.68  456 |   +1.20  583 |  +12.98  592 |  Portland
 417  Halli Poock               =  +2.87      450  |   +4.11   47 |   -1.24 2732 |  +13.35  572 |  Murray St.
 418  Vivian Iwuchukwu          =  +2.87      387  |   +2.66  195 |   +0.21 1401 |  +15.65  480 |  Florida
 419  Keanna Salave'a           =  +2.87      281  |   +1.17  708 |   +1.69  354 |  +16.85  451 |  Idaho
 420  Alicia Courthiau          =  +2.86      322  |   +2.39  251 |   +0.47 1153 |  +19.13  367 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Rhema Collins             =  +2.86      273  |   +1.74  434 |   +1.12  641 |  +13.31  577 |  Texas Tech
 422  Ady Ketterhagen           =  +2.85      113  |   +0.79  945 |   +2.06  226 |  +19.23  363 |  Green Bay
 423  Pania Davis               =  +2.84      131  |   +1.93  380 |   +0.91  789 |  +34.75   62 |  Southern California
 424  Shayla Smith              =  +2.84      389  |   +1.53  528 |   +1.31  513 |   +5.51 1037 |  Temple
 425  Taylee Chirrick           =  +2.84      309  |   +0.37 1249 |   +2.47  122 |   +6.87  926 |  Montana St.
 426  Sa'Mya Wyatt              =  +2.84      362  |   +1.95  377 |   +0.89  803 |  +19.42  356 |  St. John's (NY)
 427  Blessing Adebanjo         =  +2.83      231  |   +0.23 1356 |   +2.61  106 |  +22.09  285 |  Georgia
 428  Ashanti Fox               =  +2.83      400  |   +2.03  350 |   +0.80  880 |   +6.65  942 |  Elon
 429  Aga Makurat               =  +2.83      408  |   +1.67  459 |   +1.16  605 |  +14.31  533 |  Florida St.
 430  Jana Sallman              =  +2.82      241  |   +1.58  500 |   +1.23  558 |  +11.07  661 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Hope Hassmann             =  +2.80      350  |   +2.53  221 |   +0.27 1322 |  +14.68  515 |  Idaho
 432  Tateyoina Harris          =  +2.79      323  |   +1.39  601 |   +1.40  468 |   +3.04 1235 |  Coastal Carolina
 433  Nuria Jurjo               =  +2.79      294  |   +1.26  667 |   +1.53  405 |  +12.04  625 |  Miami (OH)
 434  Macie Phifer              =  +2.79      284  |   +1.06  761 |   +1.73  336 |  +19.17  365 |  Mississippi St.
 435  Eva Hamlil                =  +2.79      224  |   +1.41  589 |   +1.37  479 |  +16.14  469 |  New Mexico St.
 436  Mariah Clayton            =  +2.78      281  |   +1.63  479 |   +1.15  613 |  +14.46  525 |  Southern Miss.
 437  Edie Clarke               =  +2.78      301  |   +0.56 1114 |   +2.22  175 |  +14.49  524 |  Clemson
 438  Kalysta Martin            =  +2.77      253  |   +1.30  644 |   +1.47  433 |   +7.20  890 |  North Texas
 439  Brooke Carlson            =  +2.77      211  |   +1.34  624 |   +1.43  455 |  +29.03  139 |  Washington
 440  Danyella Mporokoso        =  +2.76      332  |   +3.26  107 |   -0.50 2111 |  +15.31  494 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Lulu Twidale              =  +2.76      429  |   +2.34  269 |   +0.42 1186 |  +16.27  464 |  California
 442  Ashley Knox               =  +2.76      144  |   +2.62  205 |   +0.14 1475 |  +18.65  392 |  Auburn
 443  EJ Bender                 =  +2.76      216  |   +2.79  173 |   -0.03 1657 |   +5.59 1026 |  Villanova
 444  GiGi Battle               =  +2.76      197  |   +2.17  306 |   +0.58 1057 |  +26.39  186 |  Indiana
 445  Addison Bjorn             =  +2.76      226  |   +2.80  172 |   -0.04 1673 |  +30.93  104 |  Texas
 446  Molly Lavin               =  +2.75      262  |   +1.33  632 |   +1.42  458 |  +10.18  708 |  Drexel
 447  Raina Tomasicka           =  +2.75      323  |   +0.52 1135 |   +2.22  176 |  +13.78  554 |  New Mexico St.
 448  Bree Robinson             =  +2.74      458  |   +0.87  885 |   +1.87  290 |  +12.41  609 |  James Madison
 449  Deniya Prawl              =  +2.74      164  |   +0.38 1240 |   +2.36  141 |  +29.84  123 |  Louisville
 450  Louann Battiston          =  +2.74      442  |   +0.03 1532 |   +2.71   93 |  +14.92  506 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Erica Gribble             =  +2.73      101  |   +1.90  391 |   +0.83  853 |  +29.28  135 |  Virginia
 452  Mady Cartwright           =  +2.72      360  |   +1.58  499 |   +1.14  623 |  +17.80  415 |  Tulsa
 453  Macie Mays                =  +2.72      325  |   +1.14  726 |   +1.59  385 |  +10.88  670 |  Missouri St.
 454  Shania James              =  +2.72      394  |   +1.14  724 |   +1.57  391 |  +10.11  713 |  SMU
 455  Libby Hutton              =  +2.71      369  |   +2.87  158 |   -0.16 1794 |   +8.14  827 |  Boise St.
 456  Mia Moore                 =  +2.71      393  |   +1.33  633 |   +1.39  474 |  +15.53  485 |  Clemson
 457  Sydney Benally            =  +2.71      370  |   +1.72  441 |   +0.99  721 |  +18.79  385 |  BYU
 458  Kylie Torrence            =  +2.70      323  |   +0.54 1124 |   +2.16  196 |  +27.78  155 |  Alabama
 459  Clare Coyle               =  +2.70      407  |   +1.01  787 |   +1.69  355 |  +10.70  686 |  Furman
 460  Mary-Anna Asare           =  +2.69      452  |   +2.34  270 |   +0.35 1254 |   +7.45  874 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Makayla Presser-Palmer    =  +2.68      323  |   +0.92  840 |   +1.76  319 |   +9.79  734 |  Arizona
 462  Jacey Boesel              =  +2.68      255  |   +1.56  513 |   +1.12  637 |  +16.14  470 |  Idaho
 463  Zoe Borter                =  +2.68      309  |   +0.91  844 |   +1.76  320 |  +10.29  704 |  UC Santa Barbara
 464  Grace Ezebilo             =  +2.67      445  |   +0.98  805 |   +1.69  353 |   +8.56  810 |  SMU
 465  Marie Outlay              =  +2.67      353  |   +0.49 1161 |   +2.18  185 |   +1.59 1357 |  Detroit Mercy
 466  Ruby Perkins              =  +2.67      390  |   +0.57 1108 |   +2.10  209 |  +16.77  454 |  California
 467  Aaliyah Roberson          =  +2.66      373  |   +3.01  139 |   -0.35 1962 |  +26.28  188 |  Alabama
 468  Ally Sweeney              =  +2.66      482  |   +2.52  224 |   +0.14 1474 |  +13.21  581 |  Richmond
 469  Breanna Williams          =  +2.66      226  |   +2.77  177 |   -0.11 1749 |  +14.29  535 |  Arizona
 470  Maddyn Greenway           =  +2.64      193  |   +1.34  625 |   +1.30  522 |  +34.69   64 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Maya Foz                  =  +2.63      298  |   +1.58  501 |   +1.05  678 |   +8.85  789 |  Grand Canyon
 472  Tiara Thompson            =  +2.63      222  |   +0.30 1308 |   +2.33  148 |  +17.29  438 |  UNCW
 473  Lily Zeinstra             =  +2.63      466  |   +1.54  521 |   +1.09  655 |   +0.01 1505 |  FGCU
 474  Bergan Kinnebrew          =  +2.63      274  |   +1.32  634 |   +1.30  520 |   +2.67 1267 |  UNLV
 475  Sophie Swanson            =  +2.60      395  |   +2.00  359 |   +0.60 1046 |   +9.37  761 |  Dayton
 476  Taylor Barnes             =  +2.58      415  |   +1.58  502 |   +1.00  715 |  +16.17  468 |  California
 477  Callin Hake               =  +2.58      327  |   +1.70  447 |   +0.88  821 |  +18.62  396 |  Oklahoma St.
 478  Zawadi Ogot               =  +2.57      265  |   +1.14  725 |   +1.44  450 |  +18.06  411 |  Fresno St.
 479  Nylah Wilson              =  +2.57      222  |   +1.28  654 |   +1.29  526 |  +18.16  408 |  West Virginia
 480  Sara Caetano              =  +2.57      302  |   +1.74  435 |   +0.83  857 |   +5.11 1071 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Paige Kohler              =  +2.57      272  |   +0.58 1095 |   +1.99  250 |  +14.14  543 |  Fairfield
 482  Vittoria Blasigh          =  +2.57      520  |   +2.16  314 |   +0.41 1204 |  +10.14  712 |  UCF
 483  Tayla Thomas              =  +2.56      236  |   +2.25  283 |   +0.31 1288 |  +26.57  181 |  Minnesota
 484  Mafalda Monteiro          =  +2.56      255  |   +0.74  977 |   +1.82  300 |   +7.45  873 |  Bowling Green
 485  Queen Ikhiuwu             =  +2.56      223  |   +0.75  967 |   +1.81  303 |  +20.31  336 |  Rhode Island
 486  Ines Goryanova            =  +2.55      173  |   +2.02  352 |   +0.53 1100 |  +34.55   68 |  Baylor
 487  Maggie Mendelson          =  +2.55      307  |   +0.62 1065 |   +1.93  263 |   +9.08  775 |  Pepperdine
 488  Journey Houston           =  +2.55      244  |   +2.17  310 |   +0.38 1226 |  +20.33  335 |  Iowa
 489  Nyla Brooks               =  +2.54      449  |   +2.23  288 |   +0.31 1292 |  +13.08  587 |  North Carolina
 490  Asha Sra                  =  +2.53      216  |   -0.07 1624 |   +2.60  108 |  +22.71  269 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Daniah Trammell           =  +2.53      236  |   +0.89  864 |   +1.64  370 |  +16.22  465 |  Arkansas
 492  Dionna Gray               =  +2.52      222  |   -0.35 1907 |   +2.88   67 |  +14.64  517 |  Arizona
 493  Meghan Schultz            =  +2.52      232  |   +0.60 1077 |   +1.92  273 |  +12.29  614 |  Green Bay
 494  Caya Smith                =  +2.52      332  |   +1.58  498 |   +0.94  763 |  +25.97  200 |  Oklahoma
 495  Jacy Weisbrod             =  +2.52      179  |   +1.99  362 |   +0.53 1103 |  +24.87  216 |  Butler
 496  Mary Ashley Stevenson     =  +2.51      355  |   +1.01  784 |   +1.50  421 |   +7.24  886 |  Columbia
 497  Kierra Merchant           =  +2.51      244  |   +0.64 1052 |   +1.87  292 |   +2.38 1296 |  UTSA
 498  Heather Baymon            =  +2.50      351  |   +2.13  318 |   +0.37 1240 |   +1.48 1371 |  Northern Colo.
 499  Izzy Sullivan             =  +2.50      189  |   +1.46  567 |   +1.04  686 |   +2.92 1243 |  Nevada
 500  Kendall Bennett           =  +2.49      435  |   +1.78  427 |   +0.71  964 |   +1.04 1408 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Divine Bourrage           =  +2.48      171  |   +1.50  543 |   +0.99  728 |  +38.04   39 |  Illinois
 502  Jasia Ross                =  +2.48      224  |   +0.43 1204 |   +2.05  231 |   +9.35  763 |  Austin Peay
 503  Josephine Fontana         =  +2.48      336  |   +1.55  518 |   +0.92  770 |  +16.01  473 |  Richmond
 504  Alexia Bujold             =  +2.48      430  |   +1.53  524 |   +0.94  758 |   +2.03 1320 |  UAlbany
 505  Alicia Newell             =  +2.48      373  |   +1.48  550 |   +0.99  718 |   +6.56  947 |  George Washington
 506  Jaya McClure              =  +2.48      107  |   +0.72  986 |   +1.75  326 |  +17.46  430 |  Miami (OH)
 507  Crystal Henderson         =  +2.47      473  |   +1.19  701 |   +1.28  530 |  +18.75  386 |  Texas St.
 508  Skylar Forbes             =  +2.46      367  |   +2.34  265 |   +0.12 1496 |  +15.29  495 |  West Virginia
 509  Aurora Sørbye             =  +2.46      388  |   +2.95  148 |   -0.48 2101 |  +10.33  703 |  Wake Forest
 510  Brittani Wells            =  +2.46      397  |   +1.45  572 |   +1.02  703 |  +17.07  446 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Halle Vice                =  +2.46      145  |   +0.53 1130 |   +1.93  262 |  +17.17  441 |  Marquette
 512  Aniah Smith               =  +2.46      220  |   +2.76  180 |   -0.30 1923 |   -0.37 1538 |  Jacksonville
 513  TaTianna Stovall          =  +2.45      279  |   +1.68  457 |   +0.77  912 |  +10.86  673 |  Chattanooga
 514  Saniyah Craig             =  +2.45      376  |   +1.87  400 |   +0.58 1067 |   +4.82 1099 |  Temple
 515  Tiffany Barbosa           =  +2.44      179  |   +2.26  281 |   +0.19 1429 |  +14.57  523 |  Portland
 516  Lily Carmody              =  +2.44      454  |   +1.80  421 |   +0.64 1012 |   +7.93  847 |  Northwestern
 517  Sitaya Fagan              =  +2.43      213  |   +1.63  480 |   +0.80  884 |  +26.27  190 |  Southern California
 518  Riley Weiss               =  +2.43      438  |   +2.51  228 |   -0.08 1709 |   +6.15  986 |  Columbia
 519  Carter McCray             =  +2.43      144  |   +1.79  425 |   +0.64 1016 |  +30.08  118 |  Michigan St.
 520  Destiny Thomas            =  +2.42      187  |   +2.78  176 |   -0.36 1973 |  +20.53  332 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Alexa Kinas               =  +2.41      419  |   +0.69 1010 |   +1.72  341 |  +17.05  447 |  Tulsa
 522  Kylie Buckley             =  +2.41      237  |   +1.25  671 |   +1.16  607 |  +10.73  684 |  St. Bonaventure
 523  Kambree Taylor            =  +2.41      284  |   +0.91  847 |   +1.50  422 |  +18.26  405 |  BYU
 524  Jillian Huerter           =  +2.40      312  |   +2.29  277 |   +0.11 1505 |  +12.96  593 |  Fairfield
 525  Knisha Godfrey            =  +2.40      234  |   +1.30  649 |   +1.10  647 |  +24.93  213 |  Ole Miss
 526  Lucía Martínez López      =  +2.40      203  |   +1.06  756 |   +1.33  497 |  +13.53  566 |  Miami (OH)
 527  Mailien Rolf              =  +2.39      362  |   +1.22  685 |   +1.18  596 |   +9.48  752 |  SMU
 528  Lauren Olsen              =  +2.39      356  |   +2.63  203 |   -0.24 1878 |   +8.19  823 |  California Baptist
 529  Grace Kingery             =  +2.39      437  |   +1.00  792 |   +1.39  472 |   -2.05 1690 |  Ball St.
 530  Jaeden Pratt              =  +2.39      275  |   +1.13  730 |   +1.26  545 |  +15.98  474 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Nadia Moore               =  +2.39      395  |   +1.39  600 |   +0.99  720 |   +8.08  835 |  Duquesne
 532  Mya Pauldo                =  +2.38      278  |   +0.22 1365 |   +2.16  192 |  +22.50  275 |  Rutgers
 533  Blanca Thomas             =  +2.38      208  |   +0.93  827 |   +1.45  441 |  +17.04  448 |  North Carolina
 534  Jaida Civil               =  +2.38      327  |   +1.33  627 |   +1.05  683 |  +20.66  326 |  Ole Miss
 535  Alisha Peavy              =  +2.38      312  |   +1.30  647 |   +1.08  660 |  +17.42  432 |  Tulsa
 536  Jordan Hunter             =  +2.38      324  |   +1.05  766 |   +1.33  499 |   +6.98  915 |  Memphis
 537  Lauryn Madsen             =  +2.37      293  |   +1.06  759 |   +1.31  511 |   +7.04  903 |  UC Irvine
 538  S'Mya Nichols             =  +2.37      400  |   +1.43  577 |   +0.94  761 |   +8.33  816 |  Kansas
 539  Milena Lund               =  +2.37      223  |   +2.25  284 |   +0.12 1493 |   +8.62  806 |  UMass Lowell
 540  Kaylah Turner             =  +2.37      402  |   +2.35  260 |   +0.01 1604 |   +3.89 1166 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Candy Edokpaigbe          =  +2.37      424  |   +0.50 1154 |   +1.87  291 |   +8.13  828 |  San Francisco
 542  Meadow Roland             =  +2.36      249  |   +1.10  737 |   +1.25  550 |   +2.53 1280 |  UNLV
 543  Jianna Morris             =  +2.36      417  |   +2.76  179 |   -0.41 2026 |  +11.50  647 |  Arkansas
 544  Trynce Taylor             =  +2.34      256  |   +0.04 1527 |   +2.31  155 |  +16.28  463 |  James Madison
 545  Jana El Alfy              =  +2.34      168  |   +1.00  795 |   +1.35  493 |  +15.10  501 |  UConn
 546  Cassidy Geddes            =  +2.34      289  |   +0.04 1522 |   +2.30  156 |   +7.99  843 |  William & Mary
 547  McKenzie Mathurin         =  +2.33      442  |   +3.37  101 |   -1.04 2608 |  +11.60  640 |  Missouri
 548  Maya Anderson             =  +2.33      138  |   +0.35 1270 |   +1.98  251 |  +27.40  168 |  Ole Miss
 549  Amor Harris               =  +2.33      205  |   +1.19  697 |   +1.13  630 |  +10.91  666 |  George Washington
 550  Rachel Thatcher           =  +2.32      376  |   +1.60  492 |   +0.72  954 |   +8.81  793 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Ashlinn James             =  +2.32      166  |   +1.43  575 |   +0.89  813 |  +26.28  189 |  Indiana
 552  Danielle Osho             =  +2.32      324  |   +1.20  692 |   +1.12  639 |   +9.81  733 |  Auburn
 553  Saniya Burks              =  +2.32      419  |   +1.47  561 |   +0.85  837 |  +18.97  375 |  Texas St.
 554  Jessica Peterson          =  +2.29      337  |   +0.46 1177 |   +1.84  297 |   +9.64  741 |  Auburn
 555  Johanna Potter            =  +2.29      233  |   +0.06 1498 |   +2.23  173 |   +9.31  765 |  Stony Brook
 556  Kate Novik                =  +2.29      316  |   +0.59 1085 |   +1.70  350 |  +14.43  529 |  South Fla.
 557  Julia Coleman             =  +2.28      377  |   +2.03  351 |   +0.25 1354 |  +11.71  637 |  UIC
 558  Riley Grohman             =  +2.28      228  |   +1.33  630 |   +0.95  753 |  +15.95  476 |  Abilene Christian
 559  Peyton Gerdes             =  +2.28      396  |   +1.05  764 |   +1.23  561 |   +9.44  756 |  High Point
 560  Tatum West                =  +2.28      316  |   +1.22  683 |   +1.06  674 |   +0.90 1420 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Brooke Coffey             =  +2.28      133  |   +0.31 1303 |   +1.97  254 |  +37.89   40 |  Alabama
 562  LA Sneed                  =  +2.27      218  |   +2.02  355 |   +0.26 1347 |  +25.48  208 |  Oklahoma St.
 563  Marley Bell               =  +2.27      182  |   +1.76  432 |   +0.51 1111 |   +6.50  953 |  Bethune-Cookman
 564  Mackenzie Pettinelli      =  +2.25      295  |   +1.26  666 |   +0.98  730 |   +9.22  768 |  St. Bonaventure
 565  Alexis Bordas             =  +2.25      121  |   +0.81  933 |   +1.44  448 |  +29.18  137 |  West Virginia
 566  Edessa Noyan              =  +2.24      152  |   +2.23  287 |   +0.01 1608 |  +31.34  100 |  Nebraska
 567  Blair Baugus              =  +2.24      483  |   +0.60 1076 |   +1.64  368 |   +3.45 1206 |  Middle Tenn.
 568  Ciara Byars               =  +2.24      102  |   +1.19  704 |   +1.05  679 |  +40.79   26 |  Michigan
 569  Tyreona Sibley            =  +2.23      229  |   +1.21  686 |   +1.02  700 |  +19.63  351 |  Georgia
 570  McKenna Murphy            =  +2.23      376  |   +1.84  405 |   +0.39 1216 |  +14.05  546 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Thalia Shepard            =  +2.23      278  |   +0.16 1405 |   +2.07  225 |   +3.68 1185 |  Towson
 572  Delaney Gibb              =  +2.23      325  |   +1.83  409 |   +0.40 1210 |  +17.13  443 |  BYU
 573  Anna Shreeve              =  +2.23      257  |   -0.55 2083 |   +2.78   82 |   +7.23  887 |  Utah Valley
 574  Ella Johnson              =  +2.23      208  |   -0.87 2344 |   +3.10   47 |   +7.66  865 |  Montana St.
 575  JBionna Robinson          =  +2.23      120  |   +0.04 1526 |   +2.19  181 |  +17.49  429 |  Georgetown
 576  Jayda Brown               =  +2.22      283  |   +0.13 1440 |   +2.10  210 |  +20.98  318 |  Tulane
 577  Julianna LaMendola        =  +2.22      322  |   +1.70  452 |   +0.53 1102 |   +8.91  786 |  Miami (OH)
 578  Anna Liepina              =  +2.22      173  |   +1.16  716 |   +1.06  670 |  +25.39  209 |  Miami (FL)
 579  Samantha Voll             =  +2.22      278  |   +1.32  636 |   +0.91  793 |   +3.16 1229 |  St. Thomas (MN)
 580  Divine Dibula             =  +2.22      252  |   +1.52  535 |   +0.70  966 |   +9.88  727 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Sintija Aukštikalnytė     =  +2.22      225  |   +2.19  299 |   +0.03 1592 |  +14.78  511 |  Virginia
 582  Marisa Frost              =  +2.21      355  |   +2.50  231 |   -0.29 1918 |   +1.87 1331 |  North Dakota St.
 583  Sa'Myah Smith             =  +2.21      292  |   +1.61  491 |   +0.60 1045 |  +22.80  267 |  Oklahoma
 584  Eva Ruse                  =  +2.21      391  |   +2.02  353 |   +0.19 1430 |   +6.13  989 |  San Diego
 585  Logyn Greer               =  +2.21      322  |   +1.14  723 |   +1.06  671 |  +12.83  595 |  Colorado
 586  Destiny Agubata           =  +2.20      491  |   +1.82  411 |   +0.38 1222 |   +6.61  943 |  Georgetown
 587  Maya Hernandez            =  +2.20      357  |   +1.45  571 |   +0.75  925 |   +8.58  807 |  LMU (CA)
 588  Ebele Mbagwu              =  +2.19      105  |   +1.08  746 |   +1.11  646 |  +11.78  635 |  Montana St.
 589  Ines Garcia Monje         =  +2.19      230  |   +0.75  957 |   +1.44  451 |   +8.65  803 |  Davidson
 590  Cristina Parrella         =  +2.19      140  |   +0.57 1107 |   +1.62  375 |  +13.65  560 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Kennedy Austin            =  +2.19      269  |   +1.45  570 |   +0.74  936 |   +9.56  747 |  UMBC
 592  Brooke Walker             =  +2.18      156  |   +1.38  604 |   +0.80  878 |  +20.11  340 |  Colorado
 593  Charnelle Hoof            =  +2.18      283  |   +0.01 1546 |   +2.17  190 |   +2.84 1253 |  Nicholls
 594  Latazia Williamson        =  +2.18      291  |   +1.20  695 |   +0.98  732 |   +7.79  858 |  South Dakota
 595  Emily McElmurry           =  +2.18      315  |   +1.64  473 |   +0.53 1098 |   +9.41  758 |  Eastern Wash.
 596  Emily McDonald            =  +2.17      206  |   +1.76  429 |   +0.41 1205 |  +31.72   96 |  Kentucky
 597  MacKenzie Givens          =  +2.17      343  |   +1.52  533 |   +0.65 1005 |   +6.29  970 |  Marquette
 598  Kyra Bruyndoncx           =  +2.17      374  |   +1.42  584 |   +0.75  930 |   +3.82 1172 |  Davidson
 599  Lilli Onnela              =  +2.16      330  |   +0.82  924 |   +1.34  496 |   +2.17 1308 |  Davidson
 600  Amandine Amorich          =  +2.16      201  |   +0.13 1433 |   +2.03  238 |   +3.65 1188 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Gabby Spink               =  +2.16      270  |   +0.61 1070 |   +1.55  394 |   +6.21  981 |  Saint Louis
 602  Ja'Quoia Jones-Brown      =  +2.15      292  |   +1.87  399 |   +0.28 1319 |  +15.40  491 |  James Madison
 603  Trystan James             =  +2.15      286  |   +2.56  214 |   -0.41 2028 |   +2.35 1298 |  UNLV
 604  Brooklynn Renn            =  +2.15      264  |   +1.25  674 |   +0.90  798 |  +10.64  689 |  Kansas
 605  Kayla Cooper              =  +2.15      447  |   +1.98  366 |   +0.16 1452 |   +8.07  836 |  Southern Ill.
 606  Olivia Anderson           =  +2.13      179  |   +0.59 1087 |   +1.54  399 |  +13.34  573 |  UC Santa Barbara
 607  Mallory Heyer             =  +2.13      357  |   +2.15  315 |   -0.02 1645 |  +13.32  576 |  Oregon
 608  Brooke Zartman            =  +2.13      173  |   -0.02 1580 |   +2.16  198 |  +17.49  428 |  Miami (OH)
 609  Aina Cargol               =  +2.12      441  |   +0.80  934 |   +1.31  510 |   +8.02  841 |  San Francisco
 610  Aaliyah Blanchard         =  +2.11      425  |   +0.86  896 |   +1.26  546 |   +3.01 1236 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Tahys Da Silva            =  +2.11      300  |   +0.68 1021 |   +1.43  456 |  +13.04  590 |  Texas Tech
 612  Alancia Ramsey            =  +2.10      290  |   +1.47  560 |   +0.63 1019 |  +22.17  280 |  Pittsburgh
 613  Jasmine Bascoe            =  +2.10      503  |   +2.04  347 |   +0.06 1559 |   +0.00 1506 |  Villanova
 614  Mariam Traore             =  +2.10      167  |   +2.18  303 |   -0.08 1711 |  +21.83  288 |  BYU
 615  Kendall Alexander         =  +2.10      158  |   -0.59 2109 |   +2.69   99 |   -3.04 1776 |  N.C. Central
 616  Olivia Johnston           =  +2.10      246  |   +0.15 1416 |   +1.95  257 |   +3.93 1162 |  Lehigh
 617  Aniah Alexis              =  +2.10      417  |   +0.18 1393 |   +1.92  272 |  +14.46  526 |  Rice
 618  Nastja Claessens          =  +2.08      480  |   +0.15 1415 |   +1.93  268 |  +13.96  551 |  Kansas St.
 619  Olivia Jones              =  +2.07      362  |   +1.28  659 |   +0.80  881 |  +26.67  178 |  Vanderbilt
 620  Heidi Williams            =  +2.07      347  |   +1.05  762 |   +1.02  704 |   +7.63  866 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Key Roseby                =  +2.06      424  |   +2.09  331 |   -0.03 1656 |  +10.83  678 |  UCF
 622  Baylee Lowder             =  +2.06      179  |   +1.29  651 |   +0.77  911 |   +4.22 1138 |  Coastal Carolina
 623  Laura Vilcinskas          =  +2.06      142  |   +1.70  451 |   +0.36 1250 |  +32.65   83 |  TCU
 624  Hannah Linthacum          =  +2.06      277  |   +1.48  552 |   +0.58 1066 |  +10.91  665 |  Missouri St.
 625  Alana Reddy               =  +2.06      245  |   +0.16 1410 |   +1.90  281 |   +2.35 1299 |  Lehigh
 626  Katie Reed                =  +2.05      197  |   +1.72  442 |   +0.34 1267 |  +19.62  352 |  Murray St.
 627  Chrysta Narcisse          =  +2.05      353  |   -0.03 1589 |   +2.08  217 |  +10.49  694 |  Southern Miss.
 628  Sophie Glancey            =  +2.05      369  |   +2.31  274 |   -0.26 1889 |   +2.60 1276 |  Santa Clara
 629  Dee Alexander             =  +2.05      263  |   +1.94  379 |   +0.11 1502 |   +8.94  783 |  Cincinnati
 630  Martina Anyango           =  +2.05      250  |   +1.34  622 |   +0.71  961 |  +13.76  557 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Mya Moore                 =  +2.05      390  |   +0.91  842 |   +1.14  627 |   +2.33 1300 |  Creighton
 632  Caitlin Staley            =  +2.05      137  |   +1.21  689 |   +0.84  844 |  +34.08   71 |  Alabama
 633  McKynnlie Dalan           =  +2.05      194  |   +1.32  637 |   +0.73  942 |   +9.06  777 |  Gonzaga
 634  Koko Akridge              =  +2.05      358  |   -0.03 1594 |   +2.08  218 |   +7.60  869 |  Sacramento St.
 635  Taylor Henderson          =  +2.05      431  |   +1.94  378 |   +0.11 1510 |   +7.24  885 |  Purdue
 636  Haven Ford                =  +2.04      406  |   +2.97  144 |   -0.92 2516 |  +12.57  606 |  Murray St.
 637  Alyse Aby                 =  +2.04      236  |   -0.00 1552 |   +2.04  234 |  +10.21  707 |  Eastern Wash.
 638  Lauren Whittaker          =  +2.04      353  |   +0.94  826 |   +1.11  644 |   +3.99 1155 |  Gonzaga
 639  Sarah Owona               =  +2.03      346  |   +0.89  861 |   +1.14  619 |   +9.40  759 |  Chattanooga
 640  Leah Brooks               =  +2.02      201  |   +0.82  927 |   +1.20  582 |  +30.56  109 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Amy Terrian               =  +2.01      245  |   +0.34 1280 |   +1.67  362 |  +23.01  262 |  Michigan St.
 642  Amber Tretter             =  +2.00      290  |   +1.06  754 |   +0.94  760 |   +9.84  730 |  Miami (OH)
 643  Ella Uriarte              =  +2.00      340  |   +0.93  834 |   +1.08  661 |  +13.48  568 |  Idaho
 644  Sarah Taub                =  +2.00      156  |   -0.28 1842 |   +2.29  162 |   +2.60 1275 |  McNeese
 645  Maggie Warpus             =  +2.00      238  |   +0.79  944 |   +1.21  577 |   +8.19  824 |  Oregon St.
 646  Natasa Tausova            =  +1.99      258  |   +2.11  324 |   -0.11 1745 |  +10.04  717 |  San Francisco
 647  Amiya Joyner              =  +1.99      191  |   +1.70  453 |   +0.30 1299 |  +28.46  145 |  Louisville
 648  Kendall Carruthers        =  +1.99      273  |   +0.95  819 |   +1.04  685 |   +5.66 1020 |  Toledo
 649  Hailey Adams              =  +1.99      417  |   -0.25 1803 |   +2.24  171 |  +13.64  562 |  Rice
 650  Alexis Black              =  +1.98      109  |   +0.55 1120 |   +1.43  457 |  +20.23  338 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  JaNyla Bush               =  +1.97      294  |   +0.26 1342 |   +1.72  342 |   +8.34  814 |  Missouri St.
 652  Tutu Clayton              =  +1.97      402  |   +1.19  700 |   +0.78  896 |  +10.44  699 |  UIC
 653  Lilly Williams            =  +1.97      122  |   +1.00  790 |   +0.96  747 |  +29.64  126 |  Michigan St.
 654  Laniah Wills              =  +1.96      210  |   +2.22  290 |   -0.26 1898 |  +21.60  296 |  Butler
 655  Ivana Krajina             =  +1.96      105  |   +0.33 1284 |   +1.63  371 |  +21.05  316 |  LMU (CA)
 656  Imani Lester              =  +1.96      210  |   +0.34 1275 |   +1.61  376 |  +21.82  289 |  Rutgers
 657  Gabby Grantham-Medley     =  +1.95      338  |   +1.91  385 |   +0.04 1579 |   +6.13  988 |  Duquesne
 658  Alyssa Sand               =  +1.95      302  |   +0.75  965 |   +1.21  580 |   +2.43 1290 |  St. Thomas (MN)
 659  Nyadieng Yiech            =  +1.95      371  |   +1.64  477 |   +0.32 1283 |   +6.18  984 |  Grand Canyon
 660  Gina Davorija             =  +1.95      413  |   +3.42   95 |   -1.46 2841 |   +6.55  949 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  McKayla Hosley            =  +1.95      209  |   +1.41  594 |   +0.54 1091 |   +1.72 1344 |  Longwood
 662  LaNae' Corbett            =  +1.94      269  |   -0.56 2090 |   +2.50  116 |   +8.09  833 |  Elon
 663  Quanirah Montague         =  +1.94      237  |   +0.55 1117 |   +1.38  475 |   +9.09  774 |  Auburn
 664  Stella Szabo              =  +1.94      295  |   +2.12  320 |   -0.18 1822 |   +1.55 1364 |  Pacific
 665  Averie Lower              =  +1.94      190  |   +1.56  508 |   +0.38 1228 |  +23.43  253 |  Arizona St.
 666  Juliann Woodard           =  +1.93      461  |   +0.78  946 |   +1.16  609 |   +7.73  863 |  High Point
 667  Avery Wagner              =  +1.93      357  |   +0.40 1224 |   +1.53  407 |   +3.49 1202 |  Purdue Fort Wayne
 668  Kinley Asp                =  +1.93      420  |   +1.50  542 |   +0.43 1179 |   +3.83 1171 |  Marquette
 669  Natalia Martinez          =  +1.93      450  |   +0.87  881 |   +1.06  676 |   +5.90 1004 |  San Diego St.
 670  Allie Turner              =  +1.93      418  |   +0.69 1009 |   +1.23  559 |   +3.48 1204 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Natassja Kolff            =  +1.93      100  |   +0.29 1317 |   +1.64  369 |  +32.64   84 |  Rutgers
 672  Opal Bird                 =  +1.92      386  |   +0.82  923 |   +1.10  649 |   +7.16  893 |  Wake Forest
 673  Maya Braxton-Young        =  +1.92      331  |   +0.88  870 |   +1.05  684 |   +7.91  851 |  New Hampshire
 674  Chloe Spreen              =  +1.92      161  |   +0.65 1042 |   +1.27  537 |  +13.01  591 |  Illinois St.
 675  Zoe Brooks                =  +1.92      337  |   +1.15  720 |   +0.77  915 |   +9.18  771 |  NC State
 676  Erin Martin               =  +1.92      112  |   -0.10 1655 |   +2.02  241 |   -6.76 2091 |  Tennessee St.
 677  Shelley Duchemin          =  +1.92      211  |   +0.12 1443 |   +1.80  309 |   +3.21 1226 |  Seattle U
 678  Rebecca Donnelly          =  +1.92      343  |   +1.91  387 |   +0.01 1606 |   +2.13 1312 |  UC Davis
 679  BO.FROST                  =  +1.92      116  |   +0.88  873 |   +1.04  687 |  +19.07  370 |  Georgetown
 680  Natalya Hodge             =  +1.92      295  |   +0.42 1207 |   +1.49  427 |  +13.87  552 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  La'Nya Foster             =  +1.91      347  |   +2.40  248 |   -0.49 2107 |   +7.02  909 |  Georgia Tech
 682  Alyssa Jackson            =  +1.91      254  |   +1.17  710 |   +0.74  934 |   +9.47  753 |  San Diego St.
 683  Tyi Skinner               =  +1.91      304  |   +0.89  856 |   +1.02  708 |  +14.82  509 |  Syracuse
 684  Kyndal Walker             =  +1.91      218  |   +0.75  961 |   +1.16  608 |   +0.14 1493 |  Georgia Tech
 685  Caitlyn Kramer            =  +1.90      299  |   +1.05  763 |   +0.85  839 |   +2.65 1272 |  Brown
 686  Bella Flemings            =  +1.90      274  |   +0.35 1271 |   +1.55  393 |   +7.16  892 |  Duke
 687  Kayleigh Heckel           =  +1.90      166  |   +1.42  582 |   +0.48 1141 |   +9.86  729 |  UConn
 688  Abigail Wright            =  +1.89      373  |   +0.89  862 |   +1.00  712 |   +4.66 1108 |  Harvard
 689  Clarence Djuela           =  +1.89      106  |   +0.40 1230 |   +1.49  425 |  +19.56  353 |  Georgetown
 690  Yohana Fami               =  +1.89      207  |   -0.49 2027 |   +2.38  137 |  +20.67  325 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Camryn Runner             =  +1.89      426  |   +1.62  486 |   +0.27 1329 |  +12.62  601 |  Colorado St.
 692  Dyani Ananiev             =  +1.89      316  |   +1.73  439 |   +0.16 1453 |   +7.92  848 |  Portland
 693  Miriley Simon             =  +1.88      275  |   +1.16  717 |   +0.72  948 |   +3.25 1223 |  North Dakota St.
 694  Ella Weaver               =  +1.88      337  |   +0.37 1250 |   +1.51  413 |   +5.68 1018 |  Toledo
 695  Aubrey Shaw               =  +1.88      185  |   +0.20 1384 |   +1.68  358 |   +8.90  787 |  Harvard
 696  Taylor Wilson             =  +1.88      291  |   +0.60 1080 |   +1.28  528 |   +4.90 1093 |  Army West Point
 697  Michaela Fairwell         =  +1.87      154  |   +1.90  390 |   -0.02 1647 |  +12.78  596 |  UC San Diego
 698  Gift Ezekiel              =  +1.87      137  |   +1.28  657 |   +0.59 1047 |  +23.07  260 |  Iowa St.
 699  Natalie Wetzel            =  +1.87      230  |   +1.88  396 |   -0.01 1637 |  +23.19  256 |  Miami (FL)
 700  Ashley Redd               =  +1.86      234  |   -0.34 1899 |   +2.20  178 |   +3.12 1231 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Lea Bartelme              =  +1.85      270  |   +0.71  996 |   +1.14  626 |  +15.60  483 |  Maryland
 702  Hannah Wickstrom          =  +1.85      483  |   +1.89  393 |   -0.04 1665 |   +7.05  901 |  Purdue
 703  Lauren Jacobs             =  +1.85      198  |   +0.92  839 |   +0.93  767 |  +22.82  265 |  Ole Miss
 704  Amaya Stewart             =  +1.85      294  |   +1.66  464 |   +0.18 1433 |  +14.67  516 |  Rhode Island
 705  Kennedy Henry             =  +1.85      487  |   +2.46  239 |   -0.61 2223 |   -0.40 1544 |  Villanova
 706  Tabitha Betson            =  +1.85      194  |   +0.88  877 |   +0.97  734 |  +27.70  159 |  Michigan St.
 707  Izzie Harms               =  +1.85      173  |   +0.12 1444 |   +1.72  339 |  +13.52  567 |  Boise St.
 708  Lara Alonso               =  +1.85      259  |   +0.09 1478 |   +1.76  325 |   +6.75  933 |  Oregon St.
 709  Sharni Reisinger          =  +1.84      346  |   +0.43 1200 |   +1.41  463 |   +5.58 1028 |  Davidson
 710  Ja'Kahla Craft            =  +1.84      438  |   +0.72  994 |   +1.12  634 |   +4.35 1130 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ana Pinheiro              =  +1.84      290  |   +0.65 1040 |   +1.18  592 |  +14.70  513 |  Idaho
 712  Lilly Taulelei            =  +1.84      228  |   +0.87  878 |   +0.96  748 |  +17.30  437 |  Rice
 713  Florence Dallow           =  +1.84      251  |   +1.42  583 |   +0.41 1200 |  +11.29  656 |  Portland
 714  Whitley Rogers            =  +1.83      311  |   +1.95  373 |   -0.12 1753 |  +10.39  701 |  Arkansas
 715  Amber Bullard             =  +1.83      269  |   +0.72  988 |   +1.11  643 |   +8.82  792 |  Cincinnati
 716  Zania Socka-Nguemen       =  +1.83      290  |   +0.81  932 |   +1.02  697 |  +19.85  346 |  Indiana
 717  Kate Hollifield           =  +1.83      296  |   +1.30  641 |   +0.53 1106 |  +10.17  709 |  Western Caro.
 718  Jalynn Bristow            =  +1.82      398  |   +0.44 1196 |   +1.39  473 |  +10.62  690 |  Texas Tech
 719  Esmeralda Enriquez        =  +1.82      414  |   +1.29  652 |   +0.53 1099 |  +10.42  700 |  Houston
 720  Sophia Gregory            =  +1.82      276  |   -0.17 1725 |   +1.99  249 |   -0.65 1565 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Chelby Jordan             =  +1.82      393  |   +1.35  615 |   +0.47 1154 |   -5.67 2014 |  Belmont
 722  Raegan McCowan            =  +1.82      440  |   +2.66  194 |   -0.84 2438 |   +8.54  811 |  Houston
 723  Fiona Madigan             =  +1.81      119  |   +0.60 1081 |   +1.21  574 |   +3.65 1189 |  NIU
 724  Erica Moon                =  +1.81      339  |   +0.58 1096 |   +1.22  565 |   +4.75 1103 |  Georgia Tech
 725  Alyssa Berry              =  +1.80      215  |   +1.46  563 |   +0.34 1264 |   +5.96 1001 |  Purdue Fort Wayne
 726  Dionne Madjo              =  +1.80      261  |   +1.22  682 |   +0.57 1068 |   +9.89  725 |  San Diego St.
 727  Neleigh Gessert           =  +1.80      294  |   +1.29  653 |   +0.51 1110 |   +2.90 1244 |  Creighton
 728  Shannon Blacher           =  +1.80      304  |   +0.21 1373 |   +1.58  386 |   -2.52 1729 |  Southern Ind.
 729  Keiara Curtis             =  +1.79      224  |   +1.66  467 |   +0.14 1482 |   +1.71 1345 |  New Mexico
 730  Grace Ndubueze            =  +1.79      128  |   +0.06 1497 |   +1.73  337 |  +23.11  258 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Lana McCarthy             =  +1.79      247  |   +1.27  662 |   +0.52 1107 |  +15.44  489 |  Fairfield
 732  Lydia Ledford             =  +1.79      264  |   +0.41 1217 |   +1.37  482 |  +10.03  718 |  Chattanooga
 733  Sarah Rambus              =  +1.79      322  |   +1.00  796 |   +0.79  888 |  +14.21  538 |  Syracuse
 734  Elli Guiney               =  +1.78      401  |   +0.23 1354 |   +1.55  395 |   +5.46 1040 |  Pepperdine
 735  Dally Moreno              =  +1.78      170  |   +0.99  799 |   +0.79  892 |   +5.04 1079 |  Howard
 736  Laylah Reese              =  +1.78      289  |   +0.02 1543 |   +1.76  322 |   -0.04 1509 |  Central Ark.
 737  Niamya Holloway           =  +1.77      310  |   +0.03 1534 |   +1.74  332 |   +2.61 1274 |  Creighton
 738  Addison Carr              =  +1.77      161  |   +0.37 1247 |   +1.39  469 |  +22.87  264 |  Texas St.
 739  Grace Slaughter           =  +1.77      482  |   +2.52  222 |   -0.76 2349 |   +9.91  724 |  Missouri
 740  Kayla King                =  +1.76      180  |   +0.83  919 |   +0.93  764 |  +14.62  518 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Grace Galbavy             =  +1.76      273  |   -0.80 2290 |   +2.56  112 |   +9.54  748 |  Wake Forest
 742  Caitlyn Martin            =  +1.76      201  |   -0.16 1711 |   +1.91  274 |  +13.58  565 |  Fordham
 743  Dani Carnegie             =  +1.76      341  |   +1.26  668 |   +0.50 1121 |  +19.34  358 |  Iowa
 744  Skylar Jones              =  +1.75      252  |   +1.98  367 |   -0.23 1863 |  +21.12  311 |  Baylor
 745  Vanessa McManus           =  +1.75      189  |   +1.42  587 |   +0.33 1278 |  +10.88  669 |  Monmouth
 746  Adrianna Gonzalez         =  +1.75      392  |   +1.53  526 |   +0.21 1395 |   +4.46 1122 |  Iona
 747  Aimee Michel              =  +1.74      392  |   +1.38  606 |   +0.36 1244 |   +9.88  726 |  New Mexico St.
 748  Dani Ceseretti            =  +1.74      372  |   +1.82  413 |   -0.08 1714 |   +1.18 1393 |  Villanova
 749  Mimi Thiero               =  +1.73      107  |   +0.62 1064 |   +1.11  645 |  +30.65  107 |  Maryland
 750  Rhian Stokes              =  +1.73      163  |   -0.43 1982 |   +2.16  194 |   +3.66 1186 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Inia Jones                =  +1.72      262  |   +2.11  325 |   -0.38 1999 |   +5.22 1061 |  Bradley
 752  Gina Nikola Pirjak        =  +1.72      297  |   +0.15 1418 |   +1.57  392 |  +17.40  433 |  Tulsa
 753  Alyssa Ervin              =  +1.72      403  |   +1.28  655 |   +0.44 1172 |   +9.39  760 |  Furman
 754  Lilah Moore               =  +1.72      227  |   +0.04 1521 |   +1.68  357 |   +1.62 1354 |  Northern Colo.
 755  Serenity Lancaster        =  +1.72      112  |   +1.46  562 |   +0.25 1349 |  +22.14  281 |  St. John's (NY)
 756  Gracie Grzesk             =  +1.71      203  |   +2.04  348 |   -0.32 1941 |   +9.08  776 |  Green Bay
 757  Kathy Kersaint            =  +1.71      334  |   +0.45 1182 |   +1.26  543 |   +8.74  797 |  Monmouth
 758  Teryn Gardner             =  +1.70      344  |   +2.58  210 |   -0.88 2477 |   +3.64 1191 |  Gonzaga
 759  Olivia Leung              =  +1.70      424  |   +0.97  810 |   +0.74  937 |   +7.46  872 |  Dayton
 760  Alonya Waldon             =  +1.70      184  |   +2.05  344 |   -0.34 1960 |   +2.21 1305 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Manuella Alves            =  +1.70      195  |   +0.90  850 |   +0.80  883 |  +34.46   69 |  Illinois
 762  Natalia Chavez            =  +1.70      165  |   +1.51  538 |   +0.19 1426 |  +15.75  479 |  Abilene Christian
 763  Kylee Fox                 =  +1.70      341  |   +2.22  291 |   -0.52 2139 |   +2.82 1255 |  Santa Clara
 764  NYA.ROBERTSON             =  +1.69      226  |   +1.47  559 |   +0.22 1386 |  +23.77  244 |  Tennessee
 765  Rieyan DeSouze            =  +1.69      253  |   +0.86  892 |   +0.83  858 |  +12.70  598 |  Texas A&M
 766  Theresa Hagans            =  +1.69      503  |   +0.14 1427 |   +1.55  398 |   +7.12  896 |  SMU
 767  Adriana Robles            =  +1.69      318  |   -0.24 1790 |   +1.93  264 |   -0.78 1575 |  UTSA
 768  Tootie Lockett            =  +1.67      273  |   +1.07  752 |   +0.60 1043 |  +17.20  440 |  Mississippi St.
 769  Ashna Tambe               =  +1.67      101  |   +1.02  776 |   +0.64 1013 |  +14.16  540 |  Penn
 770  Emma Briggs               =  +1.66      363  |   +0.15 1419 |   +1.52  410 |  +10.97  664 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Evelina Otto              =  +1.66      201  |   +1.07  753 |   +0.59 1048 |  +13.85  553 |  Utah
 772  Harmonie Ware             =  +1.66      195  |   +0.40 1227 |   +1.26  548 |  +18.06  410 |  Georgia
 773  Jordana Codio             =  +1.65      252  |   -0.26 1814 |   +1.91  276 |  +17.75  417 |  Georgia
 774  Mya Johnson               =  +1.65      106  |   +0.87  884 |   +0.78  907 |  +11.57  644 |  Bethune-Cookman
 775  Emilija Dakic             =  +1.64      140  |   +0.74  976 |   +0.91  790 |  +21.07  314 |  Iowa St.
 776  Zara Russell              =  +1.64      205  |   +1.30  643 |   +0.34 1261 |  +15.31  493 |  California
 777  Lala Woods                =  +1.64      171  |   +1.31  638 |   +0.33 1277 |   +6.98  914 |  Maine
 778  Jasmyn Cooper-Derba       =  +1.64      466  |   +2.35  263 |   -0.71 2297 |   +6.27  972 |  Northwestern
 779  Taija Sta. Maria          =  +1.63      341  |   +0.33 1285 |   +1.31  518 |   +6.37  963 |  Pepperdine
 780  Morgan Stewart            =  +1.63      319  |   +1.61  489 |   +0.02 1601 |  +13.16  582 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Ainaya Williams           =  +1.63      245  |   +0.13 1432 |   +1.49  428 |   +7.02  910 |  Memphis
 782  Teigh Yeast               =  +1.62      401  |   +0.13 1436 |   +1.50  424 |   +2.16 1310 |  Robert Morris
 783  Deb Okechukwu             =  +1.62      108  |   +0.95  818 |   +0.67  992 |  +14.30  534 |  Stony Brook
 784  Elyn Bowers               =  +1.62      364  |   +1.88  397 |   -0.26 1894 |   +7.78  860 |  Eastern Wash.
 785  Aniss Tagayi              =  +1.62      306  |   +1.21  688 |   +0.41 1201 |   -1.57 1645 |  Ball St.
 786  Brianne Bailey            =  +1.62      144  |   +0.80  938 |   +0.82  864 |   +4.89 1094 |  Montana St.
 787  Mahli Abdouch             =  +1.61      315  |   +0.87  887 |   +0.75  931 |   +0.64 1450 |  South Dakota St.
 788  Maya Aguilar              =  +1.61      245  |   +0.72  984 |   +0.89  810 |   -4.14 1871 |  Mercyhurst
 789  Alyssa Koerkenmeier       =  +1.61      281  |   -0.33 1886 |   +1.94  259 |   +6.75  934 |  Saint Louis
 790  Journee Hampton           =  +1.61      297  |   +0.32 1297 |   +1.29  525 |   +2.86 1249 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Harissoum Coulibaly       =  +1.60      261  |   +0.67 1026 |   +0.93  768 |  +19.54  354 |  Tennessee
 792  Jadyn Atchison            =  +1.60      246  |   +1.65  470 |   -0.05 1685 |   -1.13 1610 |  App State
 793  Bryn Martin               =  +1.59      131  |   +0.86  895 |   +0.73  939 |  +22.70  270 |  Ohio St.
 794  Jaelynn Housey            =  +1.59      336  |   +0.67 1027 |   +0.92  774 |   +2.21 1306 |  Fla. Atlantic
 795  Taliyah Logwood           =  +1.59      224  |   +1.23  680 |   +0.36 1249 |   +5.67 1019 |  Temple
 796  Cyanne Coe                =  +1.59      233  |   -0.37 1923 |   +1.96  256 |  +10.86  672 |  Fairfield
 797  Shailyn Pinkney           =  +1.58      143  |   -0.08 1631 |   +1.66  364 |   +9.56  746 |  Seton Hall
 798  Rachel Wirts              =  +1.58      111  |   +0.41 1221 |   +1.18  599 |   +6.30  969 |  Villanova
 799  Safi Kolliegbo            =  +1.58      312  |   +0.87  886 |   +0.72  958 |   +1.78 1338 |  Delaware
 800  Allie Ziebell             =  +1.58      200  |   +1.52  532 |   +0.06 1560 |  +12.38  611 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Trinity Moore             =  +1.58      342  |   +0.75  966 |   +0.83  854 |  +11.15  658 |  James Madison
 802  Sinai Douglas             =  +1.58      229  |   +1.44  574 |   +0.14 1472 |   -1.63 1650 |  FGCU
 803  Brooke Bender             =  +1.58      140  |   +1.03  774 |   +0.55 1085 |   +6.88  925 |  Villanova
 804  Natalie Picton            =  +1.58      359  |   -0.01 1560 |   +1.59  384 |   +6.95  919 |  Sacramento St.
 805  Aubrey Beckham            =  +1.57      306  |   -0.68 2190 |   +2.26  166 |  +16.79  452 |  Georgia
 806  Jenessa Cotton            =  +1.57      142  |   -0.13 1686 |   +1.70  348 |  +11.50  648 |  Sacramento St.
 807  Mackenzie Shivers         =  +1.57      127  |   +0.69 1014 |   +0.88  820 |  +14.61  520 |  Oregon St.
 808  Phoenix Stotijn           =  +1.57      309  |   +0.05 1514 |   +1.52  409 |   +8.94  782 |  Auburn
 809  Gabby Casey               =  +1.56      362  |   +1.50  541 |   +0.05 1570 |   -0.36 1536 |  Saint Joseph's
 810  Laura Williams            =  +1.55      222  |   -0.33 1890 |   +1.89  284 |  +19.90  344 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Somto Okafor              =  +1.54      147  |   +0.49 1163 |   +1.05  677 |   +8.93  784 |  UCLA
 812  Lamiracle Lebon           =  +1.54      219  |   +0.57 1104 |   +0.97  739 |   +3.62 1193 |  Pacific
 813  Bella Toomey              =  +1.54      122  |   +0.03 1535 |   +1.51  412 |  +19.11  368 |  UNCW
 814  Lani Smallwood            =  +1.54      123  |   +0.52 1140 |   +1.02  701 |  +23.01  263 |  Mississippi St.
 815  Michelle Ugwah            =  +1.53      225  |   -0.19 1750 |   +1.72  340 |   +8.01  842 |  Eastern Ky.
 816  Aniya Hooker              =  +1.53      344  |   +1.67  461 |   -0.14 1768 |   +2.67 1268 |  Santa Clara
 817  Kendall Hendrix           =  +1.53      301  |   +0.37 1255 |   +1.16  602 |   -2.26 1704 |  Loyola Chicago
 818  Daejah Richmond           =  +1.53      337  |   +0.28 1318 |   +1.24  556 |   +7.48  870 |  Memphis
 819  Anyla Herbert             =  +1.52      348  |   +1.06  755 |   +0.45 1160 |   +4.01 1153 |  Iona
 820  Kaylinn Bethea            =  +1.50      242  |   +1.93  381 |   -0.42 2047 |   +1.14 1399 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Landon Forbes             =  +1.50      220  |   +0.92  838 |   +0.58 1060 |  +10.27  705 |  Missouri St.
 822  Emmy Ersdala              =  +1.50      102  |   +0.45 1183 |   +1.05  680 |   +9.19  770 |  UC Davis
 823  Anala Nelson              =  +1.50      319  |   +0.38 1243 |   +1.12  633 |   +7.07  899 |  ETSU
 824  Neenah George             =  +1.50      304  |   +1.66  468 |   -0.16 1797 |   -1.56 1643 |  Northern Colo.
 825  Anne Bair                 =  +1.49      332  |   +1.53  527 |   -0.04 1662 |   +5.78 1012 |  George Washington
 826  Praise Egharevba          =  +1.49      153  |   +0.19 1388 |   +1.30  521 |   +5.09 1072 |  UTSA
 827  Louis Volker              =  +1.49      444  |   +1.27  661 |   +0.22 1387 |   +6.21  980 |  DePaul
 828  Alayna Rocco              =  +1.49      174  |   +0.46 1175 |   +1.03  692 |   +7.40  877 |  Harvard
 829  Lucile Jerome             =  +1.49      455  |   +2.18  304 |   -0.69 2284 |   +3.08 1234 |  Xavier
 830  Kam Herring               =  +1.49      132  |   +1.35  618 |   +0.14 1477 |  +13.09  586 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  London Weaver             =  +1.49      215  |   +0.26 1333 |   +1.23  562 |  +11.10  660 |  Chattanooga
 832  Daniela López             =  +1.49      322  |   -0.12 1671 |   +1.60  379 |   +5.86 1007 |  ETSU
 833  Joy Egbuna                =  +1.48      112  |   +1.01  783 |   +0.47 1146 |  +21.63  293 |  Florida St.
 834  Mary Hollensteiner        =  +1.48      196  |   +0.21 1372 |   +1.27  535 |   +8.11  831 |  Harvard
 835  Hila Karsh                =  +1.48      214  |   +1.00  789 |   +0.47 1143 |   +6.25  975 |  Xavier
 836  Kailyn Fields             =  +1.48      287  |   +0.80  939 |   +0.68  983 |   -1.97 1682 |  Radford
 837  Daniele Paunksnyte        =  +1.48      418  |   +1.48  555 |   -0.00 1624 |   +3.89 1164 |  Boston College
 838  Ella Wigal                =  +1.47      222  |   -1.03 2469 |   +2.51  114 |   -1.48 1637 |  Winthrop
 839  Amirah Anderson           =  +1.47      405  |   +1.99  363 |   -0.52 2134 |  +23.85  243 |  Alabama
 840  Khia Miller               =  +1.47      484  |   +1.09  741 |   +0.38 1227 |   +6.29  971 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Hannah Kohn               =  +1.47      405  |   +2.09  333 |   -0.62 2226 |  +11.89  629 |  South Fla.
 842  Delilah Soltys            =  +1.47      319  |   +0.27 1325 |   +1.19  585 |  +10.76  681 |  James Madison
 843  Solenne Olenga            =  +1.46      259  |   +0.66 1038 |   +0.81  871 |   +0.94 1414 |  Lamar University
 844  Savannah Curry            =  +1.46      250  |   +0.61 1069 |   +0.85  835 |  +13.37  571 |  South Fla.
 845  Jamisyn Stinson           =  +1.46      251  |   +2.07  336 |   -0.61 2218 |   -0.78 1577 |  North Florida
 846  Gia Vukona                =  +1.46      142  |   +0.57 1103 |   +0.89  811 |   +5.53 1032 |  Idaho St.
 847  Kaniya Boyd               =  +1.46      369  |   +0.37 1254 |   +1.09  651 |   +6.91  923 |  Texas A&M
 848  Kloe Froebe               =  +1.46      428  |   +1.64  472 |   -0.19 1828 |  +12.64  600 |  Colorado St.
 849  Jelena Bulajic            =  +1.46      400  |   +1.55  517 |   -0.10 1731 |   +7.91  850 |  Purdue
 850  Ava Uhrich                =  +1.46      412  |   +1.01  786 |   +0.45 1164 |   -0.82 1584 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Joanie Quinn              =  +1.45      324  |   +0.44 1194 |   +1.01  710 |   -1.71 1662 |  La Salle
 852  Jyah LoVett               =  +1.45      292  |   +0.63 1059 |   +0.82  859 |   +4.42 1124 |  Toledo
 853  Vivien Nejašmić           =  +1.45      289  |   -0.59 2110 |   +2.03  237 |   +0.50 1459 |  La Salle
 854  Dymonique Maxie           =  +1.44      289  |   +0.81  931 |   +0.63 1025 |   +4.49 1120 |  UC San Diego
 855  Jada Kendrick             =  +1.44      231  |   -1.41 2718 |   +2.85   69 |   +2.71 1263 |  Howard
 856  Idara Udo                 =  +1.44      290  |   -0.14 1698 |   +1.58  389 |   -1.34 1625 |  UTSA
 857  Alaina Williams           =  +1.44      246  |   +0.84  906 |   +0.59 1049 |   +8.73  798 |  UMBC
 858  Ashlyn Rean               =  +1.43      318  |   +0.42 1213 |   +1.02  707 |  +14.57  522 |  Fresno St.
 859  Brooklynn Haywood         =  +1.43      311  |   +0.87  883 |   +0.56 1082 |  +10.58  691 |  Oregon
 860  Camryn Tade               =  +1.43      337  |   +1.18  707 |   +0.25 1352 |   +3.94 1160 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Magdalena Winter          =  +1.43      287  |   -0.31 1870 |   +1.74  330 |  +10.79  680 |  UIC
 862  Jasleen Green             =  +1.43      335  |   +2.57  212 |   -1.14 2672 |   +6.91  922 |  Arizona
 863  Lucia France              =  +1.42      189  |   +1.00  797 |   +0.42 1183 |   +9.03  779 |  ETSU
 864  Elena Alvarez Castellanos =  +1.42      348  |   +0.43 1197 |   +0.99  729 |   +3.80 1174 |  Davidson
 865  Ariel Little              =  +1.42      293  |   +0.65 1047 |   +0.77  910 |   +6.16  985 |  Stony Brook
 866  Kamie Ellis               =  +1.42      191  |   +1.50  544 |   -0.08 1710 |   +4.55 1112 |  Ohio
 867  Sofia Munoz               =  +1.42      184  |   +1.08  748 |   +0.34 1262 |   +9.13  773 |  Georgia Tech
 868  Kyla Abraham              =  +1.41      137  |   +0.22 1359 |   +1.19  588 |  +26.19  193 |  Baylor
 869  Nicole Ogun               =  +1.41      349  |   +0.59 1084 |   +0.82  862 |   -7.15 2118 |  Utah St.
 870  Savi Mi                   =  +1.41      190  |   +1.56  512 |   -0.15 1780 |  +10.14  711 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Eva Agba                  =  +1.41      270  |   +0.45 1187 |   +0.96  749 |  +11.36  654 |  New Mexico St.
 872  Ella Bobe                 =  +1.41      173  |   +1.31  640 |   +0.10 1524 |   -2.83 1759 |  Southern Ind.
 873  Malia Ruud                =  +1.41      283  |   +0.04 1518 |   +1.36  484 |   -1.10 1605 |  Washington St.
 874  Desrae Kyles              =  +1.40      225  |   +0.60 1078 |   +0.81  873 |  +17.54  425 |  Ole Miss
 875  McKinley Willardson       =  +1.40      233  |   -0.77 2266 |   +2.17  187 |   +7.78  859 |  California Baptist
 876  Zoey Ward                 =  +1.40      530  |   +2.06  339 |   -0.66 2259 |   +3.85 1168 |  DePaul
 877  Kamora Pruitt             =  +1.40      255  |   -0.11 1659 |   +1.51  414 |   +9.18  772 |  NC State
 878  Emily Eadie               =  +1.40      222  |   +0.69 1015 |   +0.71  962 |   +6.58  946 |  Princeton
 879  Shadasia Brackens         =  +1.40      284  |   +0.93  832 |   +0.47 1147 |   -2.52 1728 |  Old Dominion
 880  Stephanie Okechukwu       =  +1.40      209  |   +0.31 1302 |   +1.09  657 |  +14.12  544 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Mariyah Noel              =  +1.39      234  |   -1.01 2442 |   +2.40  132 |   +7.09  897 |  Kansas
 882  Kinley Lewis              =  +1.39      184  |   +0.08 1487 |   +1.31  514 |  +11.59  641 |  James Madison
 883  Brooke McLeod             =  +1.38      318  |   +0.10 1466 |   +1.29  527 |   +8.10  832 |  Dayton
 884  Karrington Asp            =  +1.38      319  |   +1.19  698 |   +0.19 1418 |   +0.34 1473 |  North Dakota St.
 885  Stella Lockhart           =  +1.38      181  |   +0.46 1178 |   +0.92  771 |   +6.80  929 |  Georgetown
 886  Nicole Torresani          =  +1.38      408  |   +0.22 1367 |   +1.16  604 |   +7.27  882 |  VCU
 887  Hayleigh Breland          =  +1.38      435  |   +1.35  620 |   +0.03 1594 |   +7.81  857 |  Southern Miss.
 888  Julia Dalan               =  +1.37      250  |   +0.43 1201 |   +0.94  756 |  +11.19  657 |  Portland
 889  Keslyn Secrist            =  +1.37      386  |   +2.17  305 |   -0.80 2395 |  +11.89  630 |  Murray St.
 890  Chloe Dix                 =  +1.37      154  |   +0.91  848 |   +0.47 1149 |   +7.06  900 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Ava Schmidt               =  +1.37      109  |   +0.75  959 |   +0.62 1030 |  +16.40  461 |  Santa Clara
 892  Paloma Garcia Rosado      =  +1.37      248  |   -0.12 1676 |   +1.49  426 |   +4.09 1150 |  Hofstra
 893  Ashley Singhateh          =  +1.37      430  |   +1.28  658 |   +0.09 1531 |   -2.14 1696 |  Indiana St.
 894  Abbey Schreacke           =  +1.37      196  |   +1.48  553 |   -0.11 1747 |  +12.25  616 |  Missouri
 895  GiGi Gamble               =  +1.36      380  |   +1.48  551 |   -0.12 1750 |   +8.07  837 |  Monmouth
 896  Candace Kpetikou          =  +1.36      352  |   +0.99  802 |   +0.38 1231 |  +10.84  677 |  UCF
 897  Nasi Simmons              =  +1.36      188  |   +0.52 1134 |   +0.84  850 |   +7.41  876 |  Columbia
 898  J'Niya Weaver             =  +1.36      179  |   +1.26  669 |   +0.10 1517 |   -0.88 1589 |  Jacksonville
 899  Payton Muma               =  +1.36      218  |   +1.33  628 |   +0.02 1595 |   -7.78 2172 |  Wyoming
 900  Natalie Fox               =  +1.36      232  |   -0.17 1728 |   +1.53  404 |   +6.67  939 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  AVERY.HURST               =  +1.36      350  |   +1.51  537 |   -0.16 1786 |   -5.38 1994 |  Kansas City
 902  Lauren Johnson            =  +1.36      271  |   -0.07 1628 |   +1.43  454 |   +3.01 1237 |  Utah Valley
 903  Aima Ofunrein             =  +1.35      267  |   +1.20  691 |   +0.15 1465 |   +2.60 1277 |  Brown
 904  Eris Lester               =  +1.35      173  |   +1.88  395 |   -0.53 2144 |  +10.90  667 |  Virginia
 905  London Caldwell           =  +1.35      170  |   +0.88  869 |   +0.47 1148 |   +4.15 1147 |  Delaware
 906  Adja Kane                 =  +1.35      398  |   +0.87  882 |   +0.47 1142 |   +8.14  826 |  SMU
 907  Sylvie Jackson            =  +1.34      138  |   -0.44 1986 |   +1.79  313 |   +8.25  820 |  Davidson
 908  Tessa Grady               =  +1.34      308  |   +1.57  504 |   -0.23 1865 |   +1.87 1332 |  Coastal Carolina
 909  Reyleigh Hess             =  +1.34      279  |   +1.36  611 |   -0.01 1640 |   +8.27  818 |  California Baptist
 910  Reganne Reardon           =  +1.34      234  |   +1.25  672 |   +0.09 1535 |   +4.17 1141 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Antonicia Moultrie        =  +1.34      224  |   +0.65 1041 |   +0.69  978 |   +1.26 1385 |  Ohio
 912  Alice Veilleux            =  +1.34      408  |   +1.54  523 |   -0.20 1835 |   -1.26 1620 |  Bradley
 913  Alicia Mitchell           =  +1.33      117  |   +1.08  749 |   +0.26 1340 |  +11.58  643 |  Columbia
 914  Theresa Biladi            =  +1.33      328  |   +0.72  995 |   +0.62 1035 |   -3.78 1837 |  FDU
 915  Chinenye Odenigbo         =  +1.33      280  |   +0.94  824 |   +0.39 1214 |   +5.83 1008 |  Massachusetts
 916  Vivian Onugha             =  +1.33      236  |   +0.22 1362 |   +1.10  648 |   +1.45 1372 |  Fla. Atlantic
 917  Clare Valentine           =  +1.32      280  |   -0.61 2131 |   +1.93  265 |   +2.88 1245 |  Idaho St.
 918  Shakira Gresham           =  +1.32      227  |   -0.01 1561 |   +1.33  500 |   -1.89 1673 |  Longwood
 919  Caterina Piatti           =  +1.32      369  |   +1.74  433 |   -0.43 2049 |   +7.15  894 |  Virginia
 920  Anastasija Veljovic       =  +1.32      315  |   -0.84 2325 |   +2.16  197 |   +6.23  978 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Emma Schoen               =  +1.31      172  |   +1.10  736 |   +0.21 1398 |  +14.94  504 |  Richmond
 922  Karisma Flores            =  +1.31      215  |   +0.33 1287 |   +0.99  727 |   +8.24  822 |  UC Santa Barbara
 923  Jordan Wood               =  +1.31      117  |   +0.66 1032 |   +0.65 1007 |   +9.87  728 |  Duke
 924  Lynn Peters               =  +1.31      134  |   +0.72  987 |   +0.59 1053 |   +2.71 1262 |  Liberty
 925  Karina Bystry             =  +1.31      242  |   +0.44 1191 |   +0.86  826 |  +19.16  366 |  Butler
 926  Jovi Lefotu               =  +1.31      257  |   -0.43 1977 |   +1.73  335 |   -2.22 1700 |  Hawaii
 927  Ja'naya Meyers            =  +1.31      226  |   +2.10  326 |   -0.80 2391 |  -16.14 2660 |  Morgan St.
 928  Marissa Gingrich          =  +1.30      114  |   -0.04 1600 |   +1.34  495 |  +15.51  486 |  NJIT
 929  Maggie Hutka              =  +1.30      250  |   +0.49 1158 |   +0.80  874 |   +2.88 1248 |  Idaho St.
 930  Sahnya Jah                =  +1.30      213  |   +0.21 1377 |   +1.09  652 |   +5.29 1055 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jada Maples               =  +1.30      114  |   +1.04  769 |   +0.25 1350 |  +18.91  378 |  Missouri
 932  Xamiya Walton             =  +1.29      283  |   +1.54  522 |   -0.24 1879 |   +7.05  902 |  Northwestern
 933  Noa Morro                 =  +1.29      175  |   -0.42 1971 |   +1.71  345 |  +33.34   75 |  LSU
 934  Oshauna Holland           =  +1.29      341  |   +2.11  323 |   -0.82 2411 |   +6.32  967 |  Wake Forest
 935  Lydia Chatira             =  +1.28      398  |   +1.28  656 |   +0.00 1614 |   +3.82 1173 |  Harvard
 936  Maggie Taylor             =  +1.28      161  |   +0.70 1001 |   +0.58 1064 |   +2.60 1278 |  Drake
 937  Ella Riggs                =  +1.27      228  |   +0.34 1277 |   +0.93  766 |   -8.85 2237 |  Oakland
 938  Kaliyah Sain              =  +1.27      329  |   +1.00  791 |   +0.26 1333 |   -5.60 2009 |  Maine
 939  Brooke Fatupaito          =  +1.27      112  |   -0.17 1731 |   +1.44  446 |   +5.20 1063 |  Montana St.
 940  Loghan Johnson            =  +1.26      171  |   +0.53 1133 |   +0.74  933 |  +12.72  597 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Hillary Dawson            =  +1.26      209  |   +0.90  851 |   +0.36 1246 |  +17.78  416 |  Louisiana Tech
 942  Allison Kaminski          =  +1.26      105  |   +1.43  578 |   -0.17 1805 |   -4.43 1905 |  FDU
 943  Zyanna Walker             =  +1.26      338  |   -0.05 1606 |   +1.32  509 |  +10.85  674 |  Colorado
 944  Mia Mancini               =  +1.26      362  |   +0.44 1195 |   +0.82  866 |   +7.87  854 |  Bryant
 945  Mable Doumbia             =  +1.26      229  |   -0.02 1571 |   +1.27  536 |   +7.27  883 |  FIU
 946  Jaleesa Molina            =  +1.25      232  |   -0.33 1881 |   +1.58  388 |  +11.73  636 |  Syracuse
 947  Kristen McMillan          =  +1.25      282  |   -0.02 1572 |   +1.27  539 |   +1.86 1333 |  Indiana St.
 948  Kobe Johnson              =  +1.25      126  |   +0.68 1018 |   +0.56 1079 |   +4.18 1139 |  UTEP
 949  Kate Clarke               =  +1.25      497  |   +0.75  964 |   +0.50 1118 |   +4.51 1117 |  DePaul
 950  Breona Hurd               =  +1.25      393  |   +1.42  588 |   -0.17 1811 |   +7.04  907 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jaliya Davis              =  +1.24      420  |   +1.70  448 |   -0.46 2089 |   +7.27  884 |  Kansas
 952  Regan Williams            =  +1.22      144  |   +0.53 1127 |   +0.68  981 |   +8.12  829 |  Kansas
 953  Elisha Dykstra            =  +1.21      207  |   -0.04 1597 |   +1.25  553 |   -0.92 1592 |  Lindenwood
 954  Katie Donovan             =  +1.21      276  |   +0.06 1502 |   +1.15  612 |   +1.37 1377 |  Davidson
 955  Nile Muguira Orbe         =  +1.21      187  |   +0.36 1259 |   +0.85  840 |   +1.90 1326 |  Western Mich.
 956  Sophie Hawkinson          =  +1.21      273  |   +0.78  947 |   +0.43 1176 |   +0.47 1462 |  North Dakota St.
 957  Kejia Ran                 =  +1.21      254  |   +1.41  595 |   -0.20 1837 |   +5.41 1043 |  Xavier
 958  Saroiya Ajomale           =  +1.21      361  |   +1.51  536 |   -0.31 1928 |   +0.44 1466 |  Indiana St.
 959  Fanta Kone                =  +1.21      269  |   -0.51 2042 |   +1.71  344 |   +1.44 1373 |  Sam Houston
 960  Lauryn Swann              =  +1.20      163  |   -0.07 1623 |   +1.27  531 |  +26.19  194 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Zoli Khalil               =  +1.20      264  |   +0.69 1012 |   +0.51 1114 |   +0.91 1419 |  Towson
 962  Ashleigh Battle           =  +1.20      200  |   -0.29 1849 |   +1.49  429 |   -7.42 2136 |  Charleston So.
 963  Orlagh Gormley            =  +1.20      465  |   +0.98  804 |   +0.22 1390 |   -4.85 1945 |  Providence
 964  Ava Andrews               =  +1.19      269  |   +0.74  974 |   +0.45 1157 |   +0.25 1481 |  Delaware
 965  Sanaa Tripp               =  +1.19      183  |   -0.34 1900 |   +1.54  400 |  +17.58  422 |  St. John's (NY)
 966  Ava Leroux                =  +1.19      236  |   +1.35  621 |   -0.15 1783 |   +3.24 1224 |  Robert Morris
 967  Hodaya Kabada             =  +1.19      127  |   +0.80  935 |   +0.39 1217 |   +3.26 1220 |  CSUN
 968  Myanna Hatchette          =  +1.19      382  |   +0.11 1456 |   +1.08  659 |   +4.77 1102 |  Siena
 969  Raevin Washington         =  +1.19      276  |   +1.38  608 |   -0.19 1829 |   +6.51  952 |  Duquesne
 970  Destinee Hooks            =  +1.19      367  |   +0.65 1045 |   +0.54 1094 |  +10.08  716 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Emma Blair                =  +1.18      206  |   +0.22 1363 |   +0.96  745 |   +5.20 1064 |  USC Upstate
 972  Taylor Young              =  +1.18      379  |   +1.35  613 |   -0.17 1807 |   +3.95 1158 |  Oregon St.
 973  Stella Mavuanga           =  +1.18      186  |   +0.27 1327 |   +0.91  783 |   +6.69  938 |  Xavier
 974  Sina Höllerl              =  +1.18      188  |   +0.85  903 |   +0.34 1268 |  +24.65  222 |  Oklahoma
 975  De'Naya Rippey            =  +1.18      272  |   +1.63  482 |   -0.45 2076 |   +7.04  906 |  Duquesne
 976  Ella Brow                 =  +1.18      139  |   +1.34  626 |   -0.16 1792 |  +16.68  455 |  Baylor
 977  Darrionna Howard          =  +1.17      215  |   +0.86  893 |   +0.30 1294 |   -2.01 1687 |  N.C. A&T
 978  Emily Robinson            =  +1.17      465  |   +1.45  569 |   -0.28 1913 |   +9.43  757 |  Arkansas
 979  Kira Reynolds             =  +1.16      192  |   +0.13 1431 |   +1.02  699 |  +14.29  537 |  Colorado
 980  Addie Biel                =  +1.16      217  |   +1.36  612 |   -0.20 1839 |   +0.10 1497 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jocelyne Grier            =  +1.15      488  |   +0.83  922 |   +0.33 1276 |   +3.31 1215 |  Boston College
 982  Lizzy Gruber              =  +1.15      322  |   +1.41  590 |   -0.26 1893 |   -3.99 1859 |  Maine
 983  Kyiah Prestridge          =  +1.15      281  |   +1.57  505 |   -0.42 2037 |  +11.46  649 |  Arkansas
 984  Carleigh Wenzel           =  +1.15      197  |   +0.25 1347 |   +0.90  795 |  +23.55  250 |  Virginia Tech
 985  Brooke Wilson             =  +1.15      267  |   -0.17 1723 |   +1.31  512 |   +4.41 1125 |  Army West Point
 986  Gabriella Kelley          =  +1.14      127  |   +0.66 1033 |   +0.48 1139 |   +9.52  751 |  Penn
 987  Kaylea Lacey              =  +1.14      316  |   +0.84  907 |   +0.30 1298 |   +2.00 1323 |  Wichita St.
 988  Brynna Pukis              =  +1.14      241  |   -0.07 1625 |   +1.21  576 |  +12.61  602 |  Idaho
 989  Abby Tuttle               =  +1.14      322  |   +0.90  852 |   +0.23 1371 |   -7.25 2126 |  UNI
 990  Jocelyn Land              =  +1.13      227  |   +1.23  679 |   -0.10 1734 |   -2.80 1754 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Savannah Stricker         =  +1.13      146  |   +0.13 1437 |   +1.01  711 |   +0.82 1427 |  New Mexico
 992  Talayah Walker            =  +1.13      429  |   +1.41  591 |   -0.28 1906 |   +2.70 1265 |  Georgia Tech
 993  Reagan Hurst              =  +1.13      253  |   +1.06  758 |   +0.07 1550 |   +6.08  994 |  Massachusetts
 994  Tish Blackwood            =  +1.13      206  |   -0.19 1748 |   +1.32  507 |   +8.06  839 |  Austin Peay
 995  Raven Preston             =  +1.13      196  |   +0.93  828 |   +0.20 1413 |   -0.17 1518 |  App State
 996  Raiane Dos Santos         =  +1.13      188  |   +0.88  874 |   +0.25 1348 |   +4.93 1091 |  Stony Brook
 997  Nevaeh Caffey             =  +1.13      494  |   +1.62  485 |   -0.49 2108 |   +8.56  809 |  Missouri
 998  Tamia Watkins             =  +1.13      312  |   +0.24 1351 |   +0.89  808 |   +3.36 1211 |  Elon
 999  Mackenzie Chatfield       =  +1.13      482  |   +0.59 1086 |   +0.54 1096 |   -2.56 1732 |  Washington St.
1000  Jeriyah Baines            =  +1.13      100  |   +0.64 1055 |   +0.49 1129 |   +0.68 1446 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Esther Rodellar           =  +1.12      213  |   +0.42 1214 |   +0.71  963 |   +0.69 1444 |  Sam Houston
1002  Mariah Cross              =  +1.12      222  |   +0.90  854 |   +0.23 1379 |   +3.60 1195 |  Temple
1003  Ramiyah Byrd              =  +1.12      114  |   +0.76  955 |   +0.37 1242 |  +14.62  519 |  Wake Forest
1004  Angelica Velez            =  +1.12      206  |   +0.72  990 |   +0.40 1208 |  +14.29  536 |  Syracuse
1005  Elina Aarnisalo           =  +1.12      264  |   +1.48  549 |   -0.36 1976 |   +5.52 1033 |  UCLA
1006  Amaya Williams            =  +1.11      163  |   +0.26 1337 |   +0.85  832 |  +20.54  331 |  Arizona St.
1007  Winner Bartholomew        =  +1.11      294  |   +0.56 1116 |   +0.56 1084 |   +7.35  879 |  Georgetown
1008  Avery Watkins             =  +1.11      133  |   +0.26 1334 |   +0.85  841 |  +19.00  374 |  Pittsburgh
1009  Heloisa Carrera           =  +1.11      306  |   +0.88  871 |   +0.23 1372 |  +18.69  390 |  Arizona St.
1010  Kiera Pemberton           =  +1.11      338  |   +1.01  788 |   +0.10 1519 |   +5.32 1053 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Gianna Smith              =  +1.10      120  |   +1.16  715 |   -0.06 1692 |  +14.58  521 |  Colorado St.
1012  Macy Spencer              =  +1.10      437  |   -0.28 1835 |   +1.38  476 |   +6.32  965 |  VCU
1013  Layla-J Cameron           =  +1.10      145  |   +0.87  890 |   +0.23 1370 |   +1.74 1342 |  Central Ark.
1014  Bri Robinson              =  +1.10      220  |   +0.11 1459 |   +0.99  717 |   +8.87  788 |  South Dakota
1015  Gabby Robinson            =  +1.10      103  |   +0.32 1292 |   +0.78  899 |   +0.93 1417 |  Cal Poly
1016  Adama Badjie Coly         =  +1.10      206  |   +0.73  981 |   +0.37 1239 |   +6.85  928 |  FIU
1017  Destiny Bynum-Johnson     =  +1.10      346  |   +0.99  798 |   +0.10 1511 |   -2.28 1706 |  Howard
1018  Camila De Pool            =  +1.10      115  |   +0.19 1389 |   +0.91  788 |   +2.82 1254 |  Col. of Charleston
1019  Emmah McAmis              =  +1.09      323  |   +1.16  718 |   -0.06 1698 |   +5.42 1042 |  ETSU
1020  Sara Mangan               =  +1.09      326  |   +1.95  376 |   -0.86 2453 |   +6.02  995 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Summer Yancy              =  +1.09      360  |   +0.62 1063 |   +0.47 1150 |   +5.52 1035 |  George Mason
1022  Marta Moscarella          =  +1.09      183  |   +2.08  334 |   -0.99 2560 |   +7.88  853 |  Xavier
1023  Fiona Hastick             =  +1.09      306  |   +0.45 1185 |   +0.64 1011 |   +3.30 1216 |  Army West Point
1024  Giana Hoddinott           =  +1.08      205  |   +0.32 1290 |   +0.76  920 |   +6.32  966 |  Rider
1025  Kortney Doman             =  +1.08      407  |   +0.39 1236 |   +0.69  971 |   -0.97 1597 |  Southern Utah
1026  Kyla Bryant               =  +1.08      294  |   +0.55 1123 |   +0.53 1097 |   +2.77 1259 |  Ga. Southern
1027  Kate Amelotte             =  +1.08      221  |   -0.36 1920 |   +1.44  445 |   +0.52 1457 |  Creighton
1028  Tierney Madigan           =  +1.08      315  |   +1.70  450 |   -0.62 2227 |   -3.21 1793 |  Milwaukee
1029  Meri Kanerva              =  +1.08      465  |   +0.09 1481 |   +0.99  724 |   +2.85 1250 |  Xavier
1030  Ines Bettencourt          =  +1.08      363  |   -0.06 1613 |   +1.14  625 |   +1.89 1328 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Doneelah Washington       =  +1.07      290  |   +0.31 1299 |   +0.76  921 |  +19.28  359 |  Ole Miss
1032  Grace McDonough           =  +1.07      311  |   +1.21  690 |   -0.13 1765 |  +10.82  679 |  James Madison
1033  Yasmeen Schmidt           =  +1.06      199  |   +0.84  915 |   +0.23 1380 |   +8.25  821 |  Grand Canyon
1034  Ally Hollifield           =  +1.06      319  |   +0.07 1493 |   +0.99  719 |   +7.62  868 |  Western Caro.
1035  Samirah Mamoudou          =  +1.06      215  |   +1.67  462 |   -0.61 2209 |   -4.09 1866 |  Jacksonville
1036  Ivy Brown                 =  +1.06      277  |   +0.39 1234 |   +0.67  995 |  +13.64  561 |  Fresno St.
1037  Tiara Bellamy             =  +1.05      271  |   +0.66 1036 |   +0.40 1211 |   +6.78  930 |  UMBC
1038  Tessa Liggio              =  +1.05      320  |   +1.42  585 |   -0.37 1984 |   -0.17 1517 |  Bucknell
1039  Molly Rullo               =  +1.05      344  |   +0.90  855 |   +0.15 1461 |   +4.17 1144 |  Drexel
1040  Mia Broom                 =  +1.05      420  |   +1.09  743 |   -0.04 1670 |   +4.51 1118 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Emma Haan                 =  +1.05      340  |   +1.95  374 |   -0.91 2503 |   +2.94 1240 |  Vermont
1042  Ella Trinkaus             =  +1.05      204  |   +0.15 1417 |   +0.89  802 |   +5.27 1058 |  St. Bonaventure
1043  Yakiya Milton             =  +1.04      118  |   +0.65 1048 |   +0.40 1212 |  +15.20  498 |  Clemson
1044  Kyla Hollier              =  +1.04      114  |   +0.14 1425 |   +0.90  799 |  +14.15  542 |  Colorado St.
1045  Lyriq Mastin              =  +1.04      216  |   -0.00 1554 |   +1.04  688 |   +3.35 1212 |  Tennessee Tech
1046  Leah Keyes                =  +1.04      104  |   -0.17 1727 |   +1.21  578 |  +16.02  472 |  UNCW
1047  Maia Jones                =  +1.03      339  |   +2.54  218 |   -1.52 2866 |   +1.16 1395 |  Santa Clara
1048  Carmaya Bowman            =  +1.02      178  |   +0.11 1460 |   +0.92  780 |   -3.27 1797 |  Mercyhurst
1049  Rose Simpson              =  +1.02      210  |   +0.97  807 |   +0.05 1573 |   +1.32 1381 |  UNC Greensboro
1050  Gracyn Lovette            =  +1.02      377  |   +0.37 1253 |   +0.65 1001 |   -1.42 1632 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  E'Marriha Johnson         =  +1.02      203  |   +1.68  455 |   -0.66 2257 |  +13.77  556 |  Louisiana Tech
1052  Shay Ijiwoye              =  +1.02      484  |   +0.88  867 |   +0.14 1476 |   -5.63 2013 |  Stanford
1053  Bailey Flavell            =  +1.02      367  |   +0.85  898 |   +0.16 1451 |   -3.90 1849 |  Hawaii
1054  Laine McGurk              =  +1.01      342  |   +0.03 1540 |   +0.99  725 |   +4.33 1134 |  Drexel
1055  Naylee Cortes             =  +1.01      195  |   +0.12 1449 |   +0.90  801 |  +12.19  618 |  UNCW
1056  Talia Maxwell             =  +1.01      260  |   +1.66  466 |   -0.65 2250 |   +0.78 1431 |  Cal St. Fullerton
1057  CJ Latta                  =  +1.01      225  |   +1.61  490 |   -0.60 2201 |   +5.15 1067 |  Boise St.
1058  Ava Zediker               =  +1.01      453  |   +1.47  558 |   -0.46 2088 |   +0.10 1498 |  Creighton
1059  Alexis Cortez             =  +1.01      367  |   +0.93  830 |   +0.08 1544 |   +2.11 1314 |  Air Force
1060  Malia Lenz                =  +1.00      104  |   +0.83  917 |   +0.17 1447 |  +11.89  631 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Maryn Archer              =  +1.00      101  |   +0.07 1490 |   +0.92  769 |  +11.82  633 |  Colorado St.
1062  Elise Horne               =  +0.99      130  |   +0.84  912 |   +0.16 1459 |   -6.08 2049 |  UTRGV
1063  Chelsea Bishop            =  +0.99      209  |   +1.02  779 |   -0.03 1658 |   +1.58 1361 |  UT Arlington
1064  Pinja Paananen            =  +0.99      101  |   +0.30 1309 |   +0.69  974 |  +10.64  688 |  Sacramento St.
1065  Amari Worsham             =  +0.99      108  |   -0.23 1776 |   +1.22  572 |   +0.51 1458 |  Liberty
1066  Jade Jones                =  +0.99      301  |   -0.76 2255 |   +1.74  329 |   +6.91  921 |  Cincinnati
1067  Jessica Petrie            =  +0.98      188  |   +0.36 1263 |   +0.63 1026 |  +15.65  481 |  Indiana
1068  Allie Daniels             =  +0.98      258  |   +2.07  338 |   -1.09 2637 |  -12.21 2467 |  Wright St.
1069  Addison Rhodes            =  +0.98      266  |   +1.35  616 |   -0.37 1992 |  +11.01  663 |  Fairfield
1070  Olivia Olson              =  +0.98      393  |   +0.28 1323 |   +0.70  965 |   +5.63 1022 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Destiny Thomas            =  +0.98      253  |   +0.80  936 |   +0.18 1437 |   +5.06 1077 |  Memphis
1072  Krista Lukasevica         =  +0.98      183  |   -0.27 1822 |   +1.25  554 |   +3.36 1210 |  UTEP
1073  Jing Xuan Zheng           =  +0.98      394  |   -0.38 1937 |   +1.36  486 |  -10.22 2326 |  Tennessee St.
1074  Marta Fernandez           =  +0.97      240  |   +1.11  733 |   -0.14 1775 |   +6.20  982 |  Cincinnati
1075  Brooke Nichelson          =  +0.97      176  |   +0.50 1157 |   +0.48 1140 |   +7.92  849 |  Eastern Ky.
1076  Kayl Petersen             =  +0.97      344  |   +0.65 1043 |   +0.32 1280 |   +4.32 1135 |  Marquette
1077  Kaylyn Buchanon           =  +0.97      109  |   +0.69 1011 |   +0.28 1315 |   +5.27 1057 |  Western Mich.
1078  Paulina Hernandez         =  +0.97      261  |   +0.43 1205 |   +0.55 1089 |   -2.47 1723 |  Youngstown St.
1079  Avery Sussex              =  +0.97      377  |   +0.36 1258 |   +0.61 1040 |   +0.03 1502 |  UC Davis
1080  Dora Kastl                =  +0.97      224  |   +1.20  696 |   -0.23 1861 |   +6.43  958 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Amina Gray                =  +0.97      430  |   +0.17 1400 |   +0.80  879 |   +0.74 1437 |  Arkansas St.
1082  Raina McGowens            =  +0.97      348  |   +0.42 1209 |   +0.55 1088 |   +8.82  791 |  Furman
1083  Amelia Pfeiffer           =  +0.96      151  |   +0.39 1235 |   +0.57 1069 |   +6.25  976 |  Tennessee Tech
1084  Chikae Desdunes           =  +0.96      194  |   +0.09 1473 |   +0.87  824 |  +18.95  376 |  Rutgers
1085  Alannah Nerocker          =  +0.96      259  |   -1.60 2804 |   +2.56  111 |   +0.43 1468 |  Bethune-Cookman
1086  Kennedy Holman            =  +0.96      147  |   -0.74 2239 |   +1.70  347 |  +12.60  603 |  Oregon
1087  Asani Ceaser              =  +0.95      217  |   +0.85  902 |   +0.10 1512 |   +3.16 1228 |  Harvard
1088  Savanna Creal             =  +0.95      261  |   +0.94  821 |   +0.01 1609 |   +3.85 1169 |  Vermont
1089  Paris Gilmore             =  +0.95      184  |   +0.96  814 |   -0.01 1630 |   +8.26  819 |  Marshall
1090  Jazmyne Jackson           =  +0.95      348  |   +1.72  440 |   -0.77 2362 |   -0.64 1564 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Abigail Casper            =  +0.95      192  |   +0.47 1171 |   +0.49 1135 |   -0.23 1525 |  Holy Cross
1092  Monet Dance               =  +0.95      225  |   +0.28 1320 |   +0.67  994 |   +5.40 1044 |  William & Mary
1093  Krystal Arnason           =  +0.95      254  |   +0.03 1531 |   +0.92  781 |   +2.53 1282 |  Idaho St.
1094  Jovana Jevtovic           =  +0.95      137  |   +0.90  849 |   +0.04 1581 |  +16.61  457 |  California
1095  Athena Tomlinson          =  +0.95      474  |   +0.17 1397 |   +0.78  905 |   +3.28 1217 |  Boston College
1096  Jessica Ajayi             =  +0.94      135  |   +0.84  910 |   +0.10 1513 |   +7.98  844 |  San Diego
1097  Kynnedi Davis             =  +0.94      349  |   +0.88  876 |   +0.07 1555 |   +6.40  961 |  Southern Ill.
1098  Asha Nightingale          =  +0.94      208  |   +0.12 1442 |   +0.82  865 |   +4.73 1106 |  Davidson
1099  Jayda McNabb              =  +0.94      391  |   +0.49 1164 |   +0.45 1161 |   +2.06 1318 |  Air Force
1100  Emma Leon                 =  +0.94      140  |   +0.71  999 |   +0.23 1374 |   -0.75 1572 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Kailyn Gilbert            =  +0.94      464  |   -0.20 1756 |   +1.14  624 |   +8.95  781 |  Texas A&M
1102  Madison Naro              =  +0.93      294  |   +0.26 1341 |   +0.68  987 |   +6.55  948 |  UC Santa Barbara
1103  Meredith Tippner          =  +0.93      338  |   -0.26 1815 |   +1.19  584 |   +7.00  911 |  High Point
1104  Ja'Kyah Smith             =  +0.93      297  |   -0.24 1785 |   +1.16  603 |  +17.36  434 |  Tulane
1105  Erica Carr                =  +0.93      276  |   +0.80  937 |   +0.13 1492 |   -8.98 2242 |  Northwestern St.
1106  Mia Kalich                =  +0.93      295  |   +0.50 1155 |   +0.43 1178 |   -0.53 1553 |  Youngstown St.
1107  Eleonora Villa            =  +0.93      384  |   -0.29 1853 |   +1.22  570 |   -2.95 1769 |  Washington St.
1108  Amiyah Buchanan           =  +0.92      217  |   +0.66 1034 |   +0.26 1343 |   -4.48 1914 |  Southern Ind.
1109  Keira Scott               =  +0.92      223  |   -0.27 1826 |   +1.19  587 |  +15.08  502 |  Syracuse
1110  Hadley Thul               =  +0.92      306  |   +1.53  529 |   -0.61 2214 |   -0.77 1574 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Olivia Ostoni             =  +0.92      227  |   -0.23 1773 |   +1.14  622 |   -0.64 1563 |  La Salle
1112  Kennedy Harris            =  +0.91      265  |   -0.01 1559 |   +0.92  776 |  +13.27  578 |  West Virginia
1113  KaMyra Barber             =  +0.91      229  |   +0.32 1291 |   +0.59 1051 |   +4.52 1116 |  North Texas
1114  Kendall Perry             =  +0.91      119  |   -0.04 1596 |   +0.95  751 |  +12.09  624 |  Georgetown
1115  Caia Rose                 =  +0.91      214  |   -0.01 1566 |   +0.92  778 |  +18.80  384 |  Wisconsin
1116  Millie Pearson            =  +0.90      128  |   +0.62 1061 |   +0.28 1316 |   -8.77 2233 |  Morehead St.
1117  Laia Crespin Pastor       =  +0.90      348  |   +1.07  751 |   -0.17 1808 |   +5.73 1014 |  VCU
1118  Courtenay Lee             =  +0.90      110  |   -0.24 1787 |   +1.14  629 |   -9.38 2272 |  Southeast Mo. St.
1119  Carletta Bennett          =  +0.90      344  |   +0.84  914 |   +0.06 1561 |   -0.50 1548 |  Binghamton
1120  Ivona Djikanovic          =  +0.89      329  |   +0.96  815 |   -0.07 1703 |   +5.34 1051 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Jasmyn Lott               =  +0.89      341  |   +1.19  703 |   -0.30 1921 |   -1.46 1634 |  UNLV
1122  Kaelyn Hamilton           =  +0.89      341  |   +1.56  514 |   -0.67 2262 |   +7.30  881 |  Houston
1123  Aurelie Vanderstraeten    =  +0.89      236  |   +0.28 1319 |   +0.61 1041 |   +0.22 1485 |  Bowling Green
1124  Filippa Tilliander        =  +0.89      151  |   -0.85 2333 |   +1.74  331 |  +10.47  695 |  Oregon
1125  Elisabeth Aegisdottir     =  +0.89      224  |   +0.67 1031 |   +0.22 1389 |   -3.17 1788 |  Liberty
1126  Maliyah Meeks             =  +0.88      163  |   +0.76  952 |   +0.12 1494 |   -2.82 1758 |  Troy
1127  Princess Okafor Nweze     =  +0.88      173  |   +0.38 1238 |   +0.50 1120 |   -0.53 1554 |  CSUN
1128  Helena Danielewicz        =  +0.88      250  |   +0.89  859 |   -0.01 1639 |   +7.45  875 |  Wake Forest
1129  Greta Ramon               =  +0.88      184  |   -0.28 1830 |   +1.15  611 |   +0.60 1452 |  North Ala.
1130  Kadidia Toure             =  +0.88      133  |   +1.19  702 |   -0.31 1934 |  +21.07  313 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Helen Holley              =  +0.87      208  |   +0.43 1198 |   +0.44 1173 |   -3.84 1843 |  Ball St.
1132  Evyn Carrier              =  +0.87      190  |   +1.38  605 |   -0.52 2132 |   +9.95  721 |  UIC
1133  Tamya Smith               =  +0.86      238  |   +1.79  426 |   -0.92 2514 |   +3.84 1170 |  Memphis
1134  Piper Engelby             =  +0.86      330  |   -0.36 1919 |   +1.22  568 |   +6.25  974 |  NJIT
1135  Evie Bruce                =  +0.86      150  |   +0.73  979 |   +0.13 1488 |  +10.85  675 |  Chattanooga
1136  Shamira Morton            =  +0.86      177  |   +0.93  833 |   -0.07 1706 |   +3.49 1201 |  Seton Hall
1137  Ava Card                  =  +0.85      236  |   +0.64 1051 |   +0.21 1396 |   +9.46  754 |  Chattanooga
1138  Sophia Askew-Goncalves    =  +0.85      115  |   +0.72  992 |   +0.14 1479 |  -10.99 2389 |  Grambling
1139  Lilli Barnes              =  +0.85      346  |   +1.08  747 |   -0.23 1862 |   -3.45 1816 |  Ball St.
1140  Kirston Verhulst          =  +0.85      377  |   +0.70 1004 |   +0.15 1464 |   -0.20 1522 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Bailey Tabeling           =  +0.85      288  |   +0.76  951 |   +0.09 1539 |   -0.96 1596 |  Ohio
1142  Denza Allen               =  +0.85      287  |   +1.11  734 |   -0.26 1900 |   -6.81 2095 |  Valparaiso
1143  Ellie McDermid            =  +0.85      445  |   -0.66 2178 |   +1.51  416 |   -1.20 1616 |  Bradley
1144  Kaemyn Bekemeier          =  +0.85      423  |   -0.66 2181 |   +1.51  415 |   +5.63 1024 |  Missouri St.
1145  Nataliyah Gray            =  +0.84      222  |   +0.14 1428 |   +0.70  967 |  +14.78  510 |  Tulane
1146  Beautiful Waheed          =  +0.84      249  |   -0.41 1962 |   +1.25  555 |   +9.71  738 |  Arkansas
1147  Cerina Rolle              =  +0.84      423  |   +0.92  835 |   -0.08 1721 |   -1.81 1670 |  FGCU
1148  Ajong Lual                =  +0.84      100  |   -0.02 1574 |   +0.86  829 |   +9.32  764 |  Sacramento St.
1149  Laterria Green            =  +0.84      103  |   +0.09 1480 |   +0.75  928 |   +1.10 1404 |  Longwood
1150  Taya Ellis                =  +0.84      246  |   -0.29 1846 |   +1.12  635 |  +18.53  398 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Marina Radocaj            =  +0.83      175  |   -0.32 1875 |   +1.15  615 |   +1.50 1366 |  Pacific
1152  Aurora Almón              =  +0.83      126  |   -0.16 1715 |   +0.99  722 |  +15.59  484 |  Florida
1153  Danae Powell              =  +0.83      332  |   -1.33 2672 |   +2.16  193 |   +6.02  996 |  LMU (CA)
1154  Casey Harter              =  +0.83      493  |   +2.26  280 |   -1.44 2824 |   +4.38 1127 |  Northwestern
1155  Makena Christian          =  +0.83      179  |   +0.86  894 |   -0.03 1655 |  +23.93  235 |  Minnesota
1156  Bailey Hape               =  +0.82      161  |   -0.06 1609 |   +0.88  818 |   -3.74 1830 |  Samford
1157  Cail Jahnke               =  +0.82      109  |   -0.18 1736 |   +1.00  713 |  +18.32  404 |  Colorado
1158  Mya Kone                  =  +0.82      428  |   -0.71 2216 |   +1.53  401 |   +0.67 1447 |  Middle Tenn.
1159  Angelina Nice             =  +0.81      334  |   -1.19 2593 |   +2.00  245 |   -6.17 2055 |  Radford
1160  Hilary Behrens            =  +0.81      129  |   +1.82  414 |   -1.01 2578 |   +0.64 1449 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Ashleigh Connor           =  +0.81      352  |   +0.50 1152 |   +0.31 1291 |  +10.44  698 |  Iowa St.
1162  Pien Steenbergen          =  +0.81      209  |   -0.71 2214 |   +1.52  411 |   +8.09  834 |  Texas A&M
1163  Gerda Raulusaityte        =  +0.81      273  |   +0.39 1231 |   +0.41 1202 |   +4.98 1086 |  Arizona
1164  Erin Condron              =  +0.80      313  |   +0.17 1399 |   +0.64 1017 |   +0.94 1415 |  UC San Diego
1165  Yu Han Lin                =  +0.80      360  |   +0.81  930 |   -0.01 1636 |   +2.49 1284 |  Marquette
1166  Lexi Carlsen              =  +0.80      285  |   +1.19  699 |   -0.39 2001 |   -0.43 1545 |  Drake
1167  Awa Fane                  =  +0.80      173  |   -0.63 2148 |   +1.43  453 |   +5.46 1039 |  Stony Brook
1168  Ann Zachariah             =  +0.80      272  |   +0.83  920 |   -0.03 1652 |   +8.65  802 |  VCU
1169  Evelyn McKnight           =  +0.80      290  |   +0.46 1172 |   +0.33 1270 |   -1.70 1661 |  Youngstown St.
1170  Zoe Shaw                  =  +0.80      120  |   +0.54 1125 |   +0.26 1345 |  +13.23  580 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Ritorya Tamilo            =  +0.79      316  |   -0.13 1683 |   +0.92  772 |   -4.22 1882 |  Hawaii
1172  Deborah Davenport         =  +0.79      152  |   -1.02 2455 |   +1.80  304 |  +18.38  403 |  Arizona St.
1173  Angela Williams           =  +0.79      281  |   +0.30 1306 |   +0.49 1133 |   +5.35 1050 |  UMBC
1174  Gabbie Grooms             =  +0.78      303  |   +0.03 1536 |   +0.76  923 |   +8.62  805 |  Chattanooga
1175  Crislyn Rose              =  +0.78      458  |   +1.64  476 |   -0.85 2452 |   +0.32 1476 |  Arkansas St.
1176  Macey Fegan               =  +0.78      333  |   +1.10  738 |   -0.32 1936 |   -6.14 2052 |  Akron
1177  Stella Sakalas            =  +0.78      116  |   +0.99  801 |   -0.21 1847 |  +18.87  380 |  BYU
1178  Shariah Gailes            =  +0.78      264  |   +0.88  872 |   -0.10 1736 |   -1.13 1609 |  Canisius
1179  Yahmani McKayle           =  +0.78      410  |   +0.12 1447 |   +0.66  999 |   +2.14 1311 |  Massachusetts
1180  Cori Allen                =  +0.78      260  |   +0.88  868 |   -0.10 1737 |   +7.04  904 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Anna Foley                =  +0.77      244  |   +0.83  918 |   -0.06 1690 |   -0.16 1516 |  Villanova
1182  Reagan Jackson            =  +0.77      237  |   -0.13 1679 |   +0.90  797 |   +5.15 1068 |  Cincinnati
1183  Juliana Rodger            =  +0.77      199  |   +1.41  592 |   -0.63 2237 |   -2.81 1755 |  Morehead St.
1184  Sharnecce Currie-Jelks    =  +0.77      390  |   +1.59  496 |   -0.82 2409 |  +10.16  710 |  Murray St.
1185  Brilee Price              =  +0.77      198  |   -0.45 1996 |   +1.22  566 |   +4.99 1084 |  Austin Peay
1186  Amanda Muse               =  +0.77      118  |   +0.63 1057 |   +0.14 1480 |  +17.11  445 |  UCLA
1187  Kyra Anderson             =  +0.77      300  |   +0.74  970 |   +0.02 1596 |  +16.78  453 |  Texas St.
1188  Seleh Harmon              =  +0.77      307  |   +1.17  711 |   -0.40 2020 |   +4.97 1087 |  Pepperdine
1189  Emerie Bohanon            =  +0.76      138  |   +0.81  929 |   -0.05 1679 |   +4.54 1115 |  Central Ark.
1190  Samara Morrow             =  +0.76      175  |   +1.37  609 |   -0.61 2216 |  +13.48  569 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Rylie Hite                =  +0.76      234  |   +0.84  909 |   -0.08 1719 |   -0.11 1511 |  East Carolina
1192  Brianna Mead              =  +0.76      277  |   +1.09  742 |   -0.33 1949 |   -3.29 1799 |  North Florida
1193  Alli Robertson            =  +0.75      113  |   +0.97  809 |   -0.22 1852 |   -0.72 1570 |  Southern Ind.
1194  Kearra Jones              =  +0.75      248  |   -0.39 1951 |   +1.14  618 |   -0.44 1546 |  Howard
1195  Aili Tanke                =  +0.75      383  |   +0.40 1225 |   +0.35 1255 |   -5.88 2031 |  Nevada
1196  Sophia Loden              =  +0.75      297  |   +1.12  732 |   -0.37 1983 |   -4.96 1954 |  Southern Ind.
1197  Trinity Rowe              =  +0.74      331  |   +1.42  581 |   -0.68 2275 |   -0.37 1537 |  Western Ky.
1198  Princess Moody            =  +0.74      417  |   -1.59 2797 |   +2.33  150 |   -4.70 1938 |  Providence
1199  Lia Anderson              =  +0.74      146  |   +0.17 1398 |   +0.57 1072 |   +5.37 1047 |  Ga. Southern
1200  Reese Zemitis             =  +0.74      351  |   +1.16  714 |   -0.42 2046 |   -1.12 1608 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Layla Hays                =  +0.73      107  |   -0.40 1954 |   +1.13  632 |  +22.46  277 |  Iowa
1202  Maddy Potts               =  +0.73      215  |   -0.11 1662 |   +0.84  848 |   -2.41 1716 |  Saint Joseph's
1203  Jordyn DeVaughn           =  +0.72      302  |   +0.63 1060 |   +0.10 1525 |   +2.80 1257 |  Air Force
1204  Amya Moody                =  +0.72      117  |   +0.59 1091 |   +0.13 1484 |   -0.39 1542 |  CSUN
1205  Tristan Rickenbacker      =  +0.72      170  |   +0.51 1144 |   +0.21 1404 |   +0.34 1472 |  East Carolina
1206  Olivia Fleming            =  +0.72      301  |   -0.06 1612 |   +0.78  901 |   -1.08 1604 |  Lehigh
1207  Zachara Perkins           =  +0.71      430  |   +0.92  837 |   -0.20 1843 |  +16.66  456 |  Rutgers
1208  Jaelynn Scott             =  +0.71      104  |   -0.03 1590 |   +0.74  932 |  +20.37  333 |  Tulsa
1209  Aolani Woldai             =  +0.71      267  |   -0.82 2301 |   +1.53  402 |   +3.56 1199 |  UTEP
1210  Kaylee Yarbrough          =  +0.71      294  |   +0.48 1169 |   +0.24 1367 |   -5.20 1975 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Julia Karpell             =  +0.71      202  |   +0.51 1148 |   +0.20 1408 |   +5.80 1010 |  Rider
1212  Maren Westin              =  +0.71      126  |   +0.20 1381 |   +0.50 1116 |   +7.76  861 |  Green Bay
1213  Believe Tshibangu         =  +0.70      207  |   +0.25 1345 |   +0.45 1162 |   -6.15 2053 |  Eastern Mich.
1214  Angela Carroll            =  +0.70      261  |   +0.88  875 |   -0.18 1821 |   +1.71 1346 |  Arkansas St.
1215  Sofia Alonso              =  +0.69      383  |   +2.45  240 |   -1.76 2953 |   +5.93 1003 |  California Baptist
1216  Olivia Moore              =  +0.68      231  |   +0.97  808 |   -0.29 1916 |  -10.75 2357 |  Northern Ariz.
1217  Angelina Hodgens          =  +0.68      112  |   -0.42 1974 |   +1.10  650 |   -6.65 2084 |  Sacred Heart
1218  Felicia Jacobs            =  +0.67      208  |   -1.16 2565 |   +1.84  298 |   +3.89 1165 |  Hofstra
1219  Eva Levingston            =  +0.67      220  |   +0.85  905 |   -0.17 1813 |   -1.66 1654 |  Robert Morris
1220  Jaeda Murphy              =  +0.67      319  |   -0.02 1582 |   +0.70  970 |   -3.42 1810 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Samantha Serrano          =  +0.67      214  |   -0.25 1799 |   +0.92  773 |   -0.80 1580 |  East Texas A&M
1222  Carmen Morales Romero     =  +0.67      243  |   +1.15  719 |   -0.48 2102 |   +8.12  830 |  Southern Ill.
1223  Jocelyn Schiller          =  +0.67      323  |   +0.75  956 |   -0.09 1726 |   -0.35 1534 |  North Dakota St.
1224  Jayla McClinton           =  +0.67      225  |   +1.38  602 |   -0.72 2303 |   -1.24 1619 |  SIUE
1225  Vanessa Harris            =  +0.67      403  |   +0.67 1024 |   -0.01 1631 |  +11.38  653 |  Florida
1226  Emma Zuccon               =  +0.66      220  |   +0.70 1000 |   -0.05 1675 |   -4.48 1913 |  UAlbany
1227  Kennedy Umeh              =  +0.66      144  |   -0.18 1733 |   +0.83  852 |   -5.61 2011 |  Stanford
1228  Soma Okolo                =  +0.66      125  |   +0.85  900 |   -0.19 1831 |  +21.42  301 |  Miami (FL)
1229  Sammie Wagner             =  +0.65      293  |   +1.48  548 |   -0.83 2426 |   +2.74 1260 |  San Diego
1230  Francesca Baldassarre     =  +0.65      128  |   +0.22 1361 |   +0.43 1181 |  +23.76  245 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Amourie Porter            =  +0.65      329  |   +0.63 1056 |   +0.02 1602 |   +8.81  795 |  South Fla.
1232  Daisia Mitchell           =  +0.65      268  |   -1.39 2708 |   +2.04  235 |   -2.22 1699 |  App State
1233  Jania Akins               =  +0.65      138  |   -0.08 1630 |   +0.72  950 |   -2.26 1705 |  Canisius
1234  Sumayah Sugapong          =  +0.65      374  |   +0.76  954 |   -0.11 1748 |   +6.14  987 |  Arizona
1235  PATIENCE JOHN             =  +0.64      123  |   +0.20 1380 |   +0.44 1170 |  -12.07 2460 |  UMES
1236  Morgan Hawkins            =  +0.64      221  |   +0.42 1210 |   +0.22 1388 |  -12.39 2474 |  Northern Ariz.
1237  Samira Khalil             =  +0.63      122  |   +1.90  388 |   -1.27 2749 |   +3.28 1218 |  Elon
1238  Larissa Hubbard           =  +0.62      143  |   -1.37 2692 |   +1.99  248 |   +5.07 1075 |  Lamar University
1239  Tina Njike                =  +0.62      320  |   -0.02 1578 |   +0.64 1010 |   +5.22 1060 |  Penn
1240  Mahliya Wilson            =  +0.62      106  |   +0.21 1378 |   +0.41 1198 |   +1.08 1406 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jasmine Timmerson         =  +0.61      190  |   -0.30 1864 |   +0.92  779 |   +3.96 1157 |  Davidson
1242  Zoe Stewart               =  +0.61      474  |   +0.85  899 |   -0.24 1875 |   -2.00 1686 |  Howard
1243  Lauren Bailey             =  +0.61      166  |   -0.82 2310 |   +1.44  449 |  +12.01  626 |  Furman
1244  Madisyn Jordan            =  +0.61      182  |   -0.46 1998 |   +1.07  667 |   +6.69  937 |  Wake Forest
1245  Kimmie Hicks              =  +0.61      162  |   +0.54 1126 |   +0.08 1547 |  +10.45  697 |  UNCW
1246  Avory DeCoite             =  +0.61      122  |   +0.14 1426 |   +0.47 1151 |   -0.83 1585 |  Montana
1247  Ilse de Vries             =  +0.61      178  |   +0.37 1252 |   +0.24 1361 |   -3.33 1803 |  Stanford
1248  Luna Ueda                 =  +0.61      398  |   -0.12 1677 |   +0.73  943 |   +3.89 1163 |  Eastern Ky.
1249  Elizabeth Gentry          =  +0.61      285  |   -1.31 2660 |   +1.92  271 |   +1.43 1375 |  Utah Valley
1250  Zuri Ransom               =  +0.61      273  |   -0.17 1732 |   +0.78  900 |   +0.28 1480 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Charlotte Tuhy            =  +0.60      134  |   +0.47 1170 |   +0.13 1486 |   -3.12 1782 |  Stanford
1252  Whitney Hart              =  +0.60      260  |   +0.46 1173 |   +0.13 1483 |   +5.68 1017 |  Southern Miss.
1253  Olivia Kulyk              =  +0.60      239  |   -0.38 1931 |   +0.97  735 |   +5.05 1078 |  Fordham
1254  Belle Ratliff             =  +0.59      228  |   +0.10 1470 |   +0.50 1122 |   -4.37 1897 |  North Florida
1255  Sarah Miller              =  +0.59      209  |   -0.44 1989 |   +1.04  690 |   +3.74 1180 |  UC Irvine
1256  Kylie Ray                 =  +0.59      467  |   +0.91  841 |   -0.32 1942 |   +2.43 1291 |  San Diego
1257  Madison Howard            =  +0.59      210  |   +1.40  599 |   -0.81 2404 |   +8.41  813 |  Syracuse
1258  Karolina Padilla          =  +0.59      227  |   -0.62 2145 |   +1.21  579 |   -5.41 1998 |  Denver
1259  Marta Forsline            =  +0.58      334  |   +0.44 1192 |   +0.14 1478 |   -1.15 1612 |  UC Davis
1260  Shy Hawkins               =  +0.58      112  |   -0.78 2269 |   +1.36  487 |  +17.12  444 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Kaitlin Cassidy           =  +0.58      191  |   +0.30 1304 |   +0.27 1323 |   -2.30 1708 |  SIUE
1262  Reagan Wilson             =  +0.58      185  |   +0.79  942 |   -0.22 1853 |   +3.64 1190 |  Toledo
1263  Mallory Miller            =  +0.58      150  |   +0.74  973 |   -0.17 1802 |  +19.95  343 |  Florida
1264  Emilie Bessell            =  +0.57      320  |   +0.48 1166 |   +0.09 1533 |   +3.48 1205 |  Davidson
1265  Kylee Hunt                =  +0.57      355  |   -0.60 2122 |   +1.18  595 |   -6.65 2083 |  ULM
1266  Makayla Jackson           =  +0.57      420  |   -0.49 2029 |   +1.07  668 |   -3.37 1806 |  Detroit Mercy
1267  Mary-Kate Tshibuabua      =  +0.57      294  |   +1.09  745 |   -0.52 2133 |   +5.99  998 |  George Mason
1268  Isaline Alexander         =  +0.57      142  |   +0.58 1097 |   -0.01 1638 |  +23.36  255 |  Michigan St.
1269  Bailey Barnhard           =  +0.57      370  |   +0.38 1242 |   +0.19 1424 |   +3.73 1181 |  San Diego St.
1270  Claudia Acin              =  +0.57      165  |   +2.03  349 |   -1.46 2842 |   -3.16 1787 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Chauncey Andersen         =  +0.57      196  |   -0.34 1902 |   +0.91  784 |   +7.48  871 |  UC Santa Barbara
1272  Cambree Blackham          =  +0.56      325  |   -0.56 2091 |   +1.12  640 |   -0.15 1514 |  Utah Valley
1273  Emma Lizotte              =  +0.56      125  |   -0.25 1800 |   +0.81  870 |   +0.56 1454 |  Holy Cross
1274  Teagan Erickson           =  +0.56      141  |   +0.32 1294 |   +0.24 1364 |   +0.28 1479 |  Montana St.
1275  Naomy Zonzon-Huyghe       =  +0.55      192  |   -1.06 2487 |   +1.61  377 |   +5.17 1066 |  UC Santa Barbara
1276  Akeelah Lafleur           =  +0.55      125  |   -0.22 1766 |   +0.77  918 |   +3.38 1208 |  Towson
1277  Gabby Reynolds            =  +0.54      361  |   +1.15  722 |   -0.60 2205 |   +3.89 1167 |  George Washington
1278  Ayala Oren                =  +0.54      435  |   +0.16 1404 |   +0.37 1236 |   +4.80 1100 |  Duquesne
1279  Isabella Wesley           =  +0.54      294  |   +0.35 1268 |   +0.19 1432 |   +0.03 1503 |  Brown
1280  Jacklynn Hosier           =  +0.54      327  |   +1.26  670 |   -0.72 2308 |   +2.69 1266 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Olivia O'Meally           =  +0.53      123  |   -0.69 2200 |   +1.23  564 |   +6.49  956 |  NJIT
1282  Francesca Schiro          =  +0.53      363  |   +0.52 1142 |   +0.02 1603 |   +0.20 1487 |  Siena
1283  Jordan Barnes             =  +0.53      111  |   +0.55 1121 |   -0.02 1646 |   +4.37 1128 |  Rider
1284  Carrington Jones          =  +0.53      320  |   +0.74  972 |   -0.21 1849 |  -14.24 2566 |  Southeast Mo. St.
1285  Milana Nenadic            =  +0.53      108  |   +1.05  765 |   -0.52 2138 |   +0.72 1440 |  Seattle U
1286  Addisen Mastriano         =  +0.53      107  |   +0.15 1420 |   +0.38 1223 |   -5.51 2002 |  Detroit Mercy
1287  Indiah Hutchinson         =  +0.53      107  |   +0.53 1131 |   -0.00 1626 |   -0.71 1568 |  Howard
1288  Danika Galea              =  +0.52      106  |   +0.08 1484 |   +0.45 1165 |   -3.14 1785 |  Utah St.
1289  Alli Zajac                =  +0.52      186  |   +1.56  509 |   -1.04 2606 |   -7.08 2112 |  Eastern Mich.
1290  Terrayah McCoy            =  +0.52      250  |   +1.23  681 |   -0.71 2292 |   -3.81 1839 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Natalie Ramsey            =  +0.52      124  |   +0.09 1472 |   +0.42 1182 |   +5.88 1005 |  South Dakota
1292  Ari Woodard               =  +0.52      311  |   +0.72  989 |   -0.20 1838 |   +1.61 1356 |  Seton Hall
1293  Luisa Vydrova             =  +0.52      300  |   -0.37 1927 |   +0.89  805 |   +4.60 1110 |  Yale
1294  Brittany Harshaw          =  +0.52      386  |   +0.98  806 |   -0.46 2090 |   +7.68  864 |  Kansas
1295  Grace Booth               =  +0.52      318  |   +1.02  777 |   -0.51 2125 |   +2.95 1239 |  USC Upstate
1296  Hanna Medina Kajevic      =  +0.51      201  |   -1.84 2933 |   +2.35  142 |   +3.22 1225 |  Cleveland St.
1297  Alden Yergey              =  +0.51      192  |   +0.79  943 |   -0.28 1907 |   +7.97  845 |  UMBC
1298  Janae Kent                =  +0.51      313  |   +0.58 1101 |   -0.06 1699 |   +5.06 1076 |  Texas A&M
1299  Miyah Verse               =  +0.51      372  |   +0.21 1368 |   +0.30 1303 |   +7.09  898 |  Texas A&M
1300  Eve Alexander             =  +0.50      181  |   -0.30 1866 |   +0.81  869 |   -0.89 1590 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Nia Scott                 =  +0.50      339  |   -0.27 1825 |   +0.77  908 |   +6.94  920 |  Bryant
1302  Eleecia Carter            =  +0.50      291  |   +1.05  767 |   -0.55 2164 |   +4.96 1088 |  UAB
1303  Lev Feiman                =  +0.50      259  |   -0.18 1741 |   +0.68  982 |   +3.59 1196 |  UC San Diego
1304  Grace Hintz               =  +0.50      258  |   +1.35  617 |   -0.85 2450 |   +0.17 1491 |  Weber St.
1305  Aicha Bah                 =  +0.49      290  |   +0.35 1272 |   +0.15 1470 |   -3.09 1777 |  Washington St.
1306  Mikayla Werner            =  +0.49      313  |   -1.01 2448 |   +1.50  417 |   -0.87 1588 |  St. Thomas (MN)
1307  Carmen Richardson         =  +0.49      290  |   -1.17 2572 |   +1.66  365 |   +4.54 1113 |  ETSU
1308  Grace Mbugua              =  +0.49      143  |   +0.22 1366 |   +0.27 1325 |  +23.55  249 |  Louisville
1309  Journee Harris            =  +0.49      102  |   +0.14 1421 |   +0.35 1256 |   -5.22 1978 |  Southeast Mo. St.
1310  KK Brodie                 =  +0.49      269  |   -0.23 1782 |   +0.72  951 |   -7.60 2155 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Breauna Ware              =  +0.49      387  |   +0.32 1295 |   +0.17 1442 |   +4.18 1140 |  Wake Forest
1312  Caroline Mullins          =  +0.49      307  |   +0.96  811 |   -0.48 2096 |   -2.48 1725 |  Coastal Carolina
1313  Jada Gay                  =  +0.49      237  |   -0.24 1793 |   +0.73  945 |   +7.17  891 |  Southern Miss.
1314  Marta Guilera             =  +0.49      247  |   -0.39 1949 |   +0.88  819 |   -2.82 1756 |  Winthrop
1315  Maja Uranker              =  +0.48      112  |   +0.42 1208 |   +0.06 1558 |  +22.28  279 |  Miami (FL)
1316  Erin Rodgers              =  +0.48      266  |   +0.74  971 |   -0.26 1899 |   +0.63 1451 |  Fla. Atlantic
1317  Gabriela Escorial Ferrero =  +0.48      186  |   +0.44 1189 |   +0.04 1587 |   +2.53 1283 |  Seattle U
1318  Gabby Wilke               =  +0.48      236  |   -0.34 1898 |   +0.82  863 |   -4.34 1894 |  Loyola Chicago
1319  Janessa Kelley            =  +0.48      179  |   -0.15 1700 |   +0.62 1028 |  -14.03 2555 |  Alabama A&M
1320  Francie Morris            =  +0.47      279  |   +0.34 1279 |   +0.14 1481 |   -5.04 1960 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Anjanae Richardson        =  +0.47      316  |   +0.93  829 |   -0.46 2086 |   +2.92 1242 |  Memphis
1322  Jordan Ode                =  +0.47      385  |   +1.17  712 |   -0.70 2290 |   +0.83 1426 |  Georgia Tech
1323  Tahira Muhammad           =  +0.47      183  |   +0.53 1128 |   -0.07 1704 |   +0.79 1430 |  Dartmouth
1324  Dominique Nesland         =  +0.47      257  |   +1.66  465 |   -1.20 2703 |   -5.14 1968 |  Montana
1325  E'Zaria Adams             =  +0.46      235  |   +1.92  382 |   -1.46 2839 |   -3.94 1854 |  IU Indy
1326  Ofir Parpara              =  +0.46      121  |   +0.21 1371 |   +0.25 1351 |   -2.25 1703 |  Akron
1327  Molly Ladwig              =  +0.46      229  |   -0.51 2041 |   +0.97  742 |   +9.60  744 |  Arizona
1328  Channah Gannon            =  +0.46      185  |   -0.54 2076 |   +1.00  716 |   -6.26 2060 |  Southern Ind.
1329  Jayci Rath                =  +0.46      215  |   -0.26 1809 |   +0.72  953 |   +0.77 1432 |  St. Thomas (MN)
1330  Cora Horvath              =  +0.46      297  |   +0.41 1218 |   +0.05 1577 |   -1.68 1657 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Mauriana Hashemian-Orr    =  +0.45      107  |   -0.34 1895 |   +0.80  886 |   +8.81  794 |  UC Santa Barbara
1332  Brooklyn Hall             =  +0.45      297  |   +0.52 1139 |   -0.07 1702 |   +3.76 1179 |  Marquette
1333  Alyvia McCorkle           =  +0.45      301  |   +0.72  993 |   -0.26 1901 |   +4.54 1114 |  Houston
1334  Sophia Mindermann         =  +0.45      320  |   +0.50 1150 |   -0.06 1691 |   -1.95 1679 |  Pacific
1335  Diann Jackson             =  +0.45      198  |   +0.57 1106 |   -0.12 1756 |   -5.69 2015 |  Buffalo
1336  Kamryn Doty               =  +0.45      311  |   -0.36 1909 |   +0.80  877 |   +2.67 1269 |  Elon
1337  Destiny Whitaker          =  +0.44      125  |   +0.60 1074 |   -0.16 1795 |   +1.91 1324 |  UIW
1338  Jayla Hearp               =  +0.44      308  |   +0.61 1071 |   -0.17 1806 |   +0.68 1445 |  East Carolina
1339  Alisha Murray             =  +0.44      206  |   -0.86 2335 |   +1.30  524 |  -13.80 2546 |  Alabama A&M
1340  Aubrey Hishaw             =  +0.44      219  |   -0.78 2273 |   +1.22  571 |   -7.06 2109 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Savannah Scott            =  +0.44      141  |   +0.57 1109 |   -0.13 1761 |   +6.76  931 |  Auburn
1342  Emmie Streams-Stevens     =  +0.44      258  |   +0.84  908 |   -0.41 2025 |   -8.66 2227 |  Maine
1343  Jacei Denley              =  +0.44      320  |   -0.35 1903 |   +0.79  893 |   -1.03 1601 |  Lamar University
1344  N'na Konate               =  +0.44      170  |   +0.20 1386 |   +0.24 1363 |   +5.78 1011 |  George Washington
1345  Ashley Chea               =  +0.43      383  |   +1.71  444 |   -1.28 2753 |   +4.50 1119 |  Princeton
1346  Tannika Leger-Walker      =  +0.43      112  |   +0.12 1451 |   +0.32 1285 |  -11.15 2403 |  Omaha
1347  Gabby Mundy               =  +0.43      180  |   +0.51 1146 |   -0.08 1708 |   -0.67 1566 |  Wofford
1348  Nila Giraud               =  +0.43      145  |   +0.36 1262 |   +0.07 1548 |   +5.52 1034 |  Siena
1349  Caroline Dotsey           =  +0.43      311  |   +0.01 1544 |   +0.42 1189 |   +1.73 1343 |  Massachusetts
1350  Olivia Rodrigues          =  +0.43      294  |   +0.16 1412 |   +0.27 1326 |   -4.73 1941 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Anaiah Jenkins            =  +0.42      158  |   +0.22 1360 |   +0.20 1407 |   -5.81 2026 |  Radford
1352  Keiara Gregory            =  +0.42      112  |   -0.71 2221 |   +1.14  628 |   +3.78 1178 |  Bethune-Cookman
1353  Damara Allen              =  +0.42      246  |   -0.36 1917 |   +0.78  897 |   -2.58 1733 |  UTSA
1354  Hailee Swain              =  +0.42      397  |   +0.21 1376 |   +0.21 1393 |   -3.60 1823 |  Stanford
1355  Tatum Woodson             =  +0.42      261  |   -0.57 2102 |   +0.99  723 |   -8.03 2189 |  Belmont
1356  Khloe Ford                =  +0.41      343  |   +1.42  586 |   -1.01 2577 |   +6.97  917 |  Missouri
1357  Maayan Cohen              =  +0.41      285  |   +0.82  928 |   -0.40 2019 |   +3.36 1209 |  Middle Tenn.
1358  Ines Zounia               =  +0.41      122  |   +0.75  960 |   -0.34 1952 |   +3.26 1221 |  Grand Canyon
1359  Alexica Murphy            =  +0.41      265  |   +1.05  768 |   -0.63 2236 |   -3.52 1821 |  South Carolina St.
1360  Mikayla Johnson           =  +0.41      168  |   +0.61 1073 |   -0.20 1833 |  +10.46  696 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Bella Hasan               =  +0.41      208  |   +0.49 1160 |   -0.08 1720 |   -1.23 1618 |  Southern Utah
1362  Madison Roman             =  +0.41      387  |   +0.23 1353 |   +0.18 1436 |   +0.07 1499 |  UAlbany
1363  Addy Horsley              =  +0.41      199  |   +0.57 1110 |   -0.16 1788 |   -4.26 1884 |  Utah St.
1364  Melicia Nelson            =  +0.41      206  |   -0.17 1730 |   +0.58 1061 |   -1.82 1671 |  Southern Utah
1365  Claire Fraser             =  +0.41      337  |   +1.13  727 |   -0.73 2316 |   +1.44 1374 |  Seattle U
1366  Mikaia Litza              =  +0.40      548  |   +1.66  469 |   -1.25 2743 |   +3.12 1230 |  DePaul
1367  Mary Amoateng             =  +0.40      472  |   +0.22 1364 |   +0.18 1434 |   +5.37 1048 |  George Mason
1368  Zy Thompson               =  +0.40      191  |   +0.12 1448 |   +0.28 1314 |   +1.21 1389 |  McNeese
1369  Shorna Preston            =  +0.40      115  |   -1.21 2599 |   +1.61  378 |   +5.98 1000 |  FIU
1370  Maria Burliga             =  +0.40      317  |   -0.03 1588 |   +0.42 1185 |   +6.50  954 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Alexandra Eschmeyer       =  +0.40      381  |   +0.06 1500 |   +0.33 1269 |   -6.11 2050 |  Stanford
1372  Amit Arieli               =  +0.39      201  |   +0.82  926 |   -0.43 2050 |   -7.96 2183 |  Campbell
1373  Wilma Tuomi               =  +0.39      324  |   -0.38 1929 |   +0.77  914 |   +2.98 1238 |  Iona
1374  Viki Matulevicius         =  +0.39      152  |   +0.29 1313 |   +0.11 1509 |   +0.21 1486 |  Towson
1375  Marisa Chapman            =  +0.39      292  |   -1.01 2450 |   +1.40  464 |   +4.17 1143 |  Yale
1376  Blayke Brackens           =  +0.39      180  |   -0.83 2318 |   +1.22  569 |   -1.22 1617 |  East Texas A&M
1377  Anna Kunzwiler            =  +0.39      226  |   -0.10 1654 |   +0.49 1125 |   -1.56 1642 |  Bucknell
1378  Cate MacDonald            =  +0.39      334  |   +0.75  962 |   -0.36 1977 |   -1.78 1668 |  Dartmouth
1379  Ava Raymond               =  +0.39      253  |   +0.37 1246 |   +0.01 1605 |   +0.94 1416 |  UT Arlington
1380  Mary Carden               =  +0.39      112  |   -0.10 1652 |   +0.49 1131 |   +1.35 1378 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Mia Moore                 =  +0.38      260  |   -0.96 2417 |   +1.35  494 |   -3.19 1791 |  Queens (NC)
1382  Chloe Emanga              =  +0.38      105  |   -1.05 2484 |   +1.43  452 |  +10.52  692 |  FIU
1383  Ava Miles                 =  +0.38      143  |   +0.73  983 |   -0.35 1963 |  +24.93  214 |  Nebraska
1384  Abbie Boutilier           =  +0.38      264  |   -1.77 2904 |   +2.15  202 |  -12.89 2506 |  Eastern Ill.
1385  Dakota Nap                =  +0.38      209  |   -0.40 1955 |   +0.78  902 |   +0.97 1413 |  Weber St.
1386  Ni'Kiah Chesterfield      =  +0.38      255  |   +1.02  782 |   -0.64 2244 |   +6.11  991 |  Marshall
1387  Deja Evans                =  +0.37      294  |   +0.28 1324 |   +0.10 1523 |   -2.09 1691 |  Saint Joseph's
1388  Peyton White              =  +0.37      127  |   -0.30 1857 |   +0.67  990 |   +0.77 1433 |  Towson
1389  Avery Waddington          =  +0.37      282  |   +0.79  941 |   -0.42 2039 |   -6.52 2077 |  Montana
1390  Kayla Greyvensteyn        =  +0.37      102  |   +1.04  772 |   -0.67 2263 |   -4.69 1935 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Lizzie Holder             =  +0.37      234  |   +0.18 1392 |   +0.19 1421 |   -8.61 2224 |  Navy
1392  Aubrie Kierscht           =  +0.37      216  |   -0.48 2021 |   +0.85  833 |   +4.99 1083 |  USC Upstate
1393  Meghan Gentile            =  +0.36      326  |   +0.70 1002 |   -0.34 1951 |   +0.80 1428 |  West Ga.
1394  Jailynn Brill             =  +0.36      279  |   -0.15 1703 |   +0.51 1113 |   -2.04 1689 |  East Texas A&M
1395  Jaidyn Gunter             =  +0.36      145  |   -0.61 2130 |   +0.96  746 |   +6.18  983 |  Cincinnati
1396  Ava Sawi                  =  +0.36      198  |   -0.41 1968 |   +0.77  913 |   +8.62  804 |  Furman
1397  Kate Wernli               =  +0.35      231  |   +0.39 1232 |   -0.04 1669 |   -3.21 1794 |  New Mexico
1398  Maeva GAUFFRENET          =  +0.35      203  |   +0.41 1220 |   -0.05 1686 |   +1.11 1402 |  Idaho St.
1399  Emmy Stout                =  +0.35      283  |   -0.34 1901 |   +0.70  969 |   -4.66 1932 |  Liberty
1400  Kaylah Thornton           =  +0.35      205  |   -0.27 1827 |   +0.62 1033 |   -9.66 2284 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Caitlin Frost             =  +0.34      252  |   +0.56 1111 |   -0.22 1855 |   +2.85 1251 |  Stony Brook
1402  Anna Gooden               =  +0.34      309  |   +0.96  816 |   -0.61 2220 |   +6.47  957 |  Kansas
1403  Frances Ulysse            =  +0.34      252  |   +1.07  750 |   -0.73 2319 |   -0.61 1560 |  Delaware
1404  Jorey Buwalda             =  +0.34      180  |   +0.52 1143 |   -0.17 1814 |   +3.79 1175 |  Green Bay
1405  Cortney Howell            =  +0.34      173  |   -0.11 1663 |   +0.45 1158 |   -3.37 1805 |  Manhattan
1406  Charish Thompson          =  +0.34      231  |   -0.83 2314 |   +1.17  601 |   +1.19 1392 |  Charlotte
1407  Ella Ryan                 =  +0.34      144  |   -0.34 1891 |   +0.67  988 |  +18.51  399 |  Arizona St.
1408  Shelby Bowman             =  +0.33      212  |   +0.11 1457 |   +0.22 1382 |   -5.60 2010 |  Western Ill.
1409  Ada Toribio               =  +0.33      419  |   +0.16 1413 |   +0.18 1440 |   +6.36  964 |  VCU
1410  Peris Smith               =  +0.33      182  |   -0.02 1570 |   +0.34 1259 |   -8.48 2216 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Kenley McCarn             =  +0.32      400  |   +0.27 1328 |   +0.05 1571 |   -8.30 2206 |  Belmont
1412  Madison Lepley            =  +0.32      149  |   -0.59 2112 |   +0.91  782 |   -1.49 1638 |  Purdue Fort Wayne
1413  Caroline Lyles            =  +0.32      257  |   -0.45 1997 |   +0.78  903 |   -4.56 1918 |  Tarleton St.
1414  Shay Shippen              =  +0.32      206  |   +0.73  980 |   -0.41 2031 |   -5.62 2012 |  Montana
1415  Georgia Simonsen          =  +0.32      280  |   -0.86 2339 |   +1.18  598 |   -6.69 2086 |  Radford
1416  Kaitlyn Duhon             =  +0.32      289  |   +1.13  728 |   -0.81 2407 |   +3.72 1182 |  Auburn
1417  Tyonna Bailey             =  +0.32      465  |   +0.59 1088 |   -0.27 1905 |   +1.90 1327 |  Saint Louis
1418  Jahda Denis               =  +0.31      477  |   +1.64  475 |   -1.33 2774 |   +1.59 1359 |  Saint Louis
1419  Mia James                 =  +0.31      265  |   -0.01 1563 |   +0.32 1279 |   -4.43 1904 |  Col. of Charleston
1420  Ari Mercado               =  +0.31      135  |   -0.52 2058 |   +0.83  851 |   +3.11 1232 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Josie Gilvin              =  +0.31      263  |   +0.10 1469 |   +0.21 1392 |   -1.58 1646 |  Western Ky.
1422  Jenna Villa               =  +0.31      372  |   +0.51 1149 |   -0.20 1840 |   +2.53 1281 |  Oregon St.
1423  Yanniah Boyd              =  +0.30      403  |   +0.83  921 |   -0.53 2141 |   -2.44 1719 |  Binghamton
1424  Zeryhia Aokuso            =  +0.30      255  |   +0.70 1006 |   -0.40 2012 |   +1.24 1387 |  Gonzaga
1425  Teagan Mallegni           =  +0.29      313  |   +0.25 1343 |   +0.04 1583 |  +15.15  500 |  Wisconsin
1426  Myka Perry                =  +0.29      297  |   -0.24 1794 |   +0.54 1093 |   -3.86 1845 |  SFA
1427  Madison Eddings           =  +0.29      170  |   -0.28 1831 |   +0.57 1073 |  -10.41 2342 |  Jackson St.
1428  Rezia Castillo            =  +0.29      316  |   -0.60 2118 |   +0.89  814 |   -2.66 1741 |  East Texas A&M
1429  Vienna Murray             =  +0.29      111  |   +0.50 1156 |   -0.21 1846 |  +23.58  248 |  Oklahoma
1430  Miriam Diala              =  +0.29      128  |   +1.10  735 |   -0.82 2412 |   +1.87 1330 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Channing Williams         =  +0.28      229  |   -0.48 2022 |   +0.77  916 |  -18.12 2749 |  Delaware St.
1432  Elyse MacDonough          =  +0.28      322  |   -0.22 1767 |   +0.50 1117 |   +4.16 1146 |  St. Bonaventure
1433  Brooke Suttle             =  +0.28      368  |   +0.65 1050 |   -0.36 1981 |   +5.00 1082 |  Penn
1434  Markayla Holland          =  +0.28      418  |   -0.36 1913 |   +0.64 1018 |   -0.29 1530 |  Ga. Southern
1435  Julia Leach               =  +0.28      253  |   -1.11 2536 |   +1.39  470 |   +1.11 1403 |  Air Force
1436  Rayna Williams            =  +0.28      256  |   -1.47 2747 |   +1.75  327 |  -11.39 2418 |  A&M-Corpus Christi
1437  Madison Huhn              =  +0.28      116  |   +0.65 1049 |   -0.37 1989 |  -12.59 2487 |  UTRGV
1438  JaKayla Thompson          =  +0.28      247  |   -1.62 2812 |   +1.90  280 |   -5.04 1961 |  Liberty
1439  Alana Rouser              =  +0.27      175  |   +0.10 1468 |   +0.17 1446 |   +0.20 1488 |  Charlotte
1440  Mary Carter               =  +0.26      429  |   +0.84  913 |   -0.57 2185 |   +5.03 1081 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Nuria Mucongo             =  +0.26      160  |   -0.71 2220 |   +0.98  731 |  -10.95 2384 |  ULM
1442  Kayla Jones               =  +0.26      340  |   +0.26 1339 |   +0.00 1620 |   +5.08 1074 |  LMU (CA)
1443  Jaidyn Harper             =  +0.26      132  |   -0.01 1564 |   +0.27 1331 |   +5.28 1056 |  ETSU
1444  Isabel Joao               =  +0.26      321  |   -0.93 2388 |   +1.19  591 |   +1.35 1379 |  UTEP
1445  Ariella Henigan           =  +0.25      387  |   -0.26 1816 |   +0.52 1108 |   -3.48 1817 |  Howard
1446  Amiya Moses               =  +0.25      229  |   -0.50 2037 |   +0.75  926 |   -4.19 1876 |  La Salle
1447  Aniyah Ruddock            =  +0.24      285  |   +0.67 1028 |   -0.42 2045 |   +0.44 1465 |  Arkansas St.
1448  Anisa Akinola             =  +0.24      273  |   -1.76 2901 |   +2.00  246 |   -1.76 1666 |  Queens (NC)
1449  Shakara McCline           =  +0.24      257  |   -0.22 1770 |   +0.46 1155 |   +5.99  999 |  Southern Ill.
1450  Rebecca Osei-Owusu        =  +0.24      316  |   +0.27 1330 |   -0.02 1650 |   -7.13 2115 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Caitie Gingras            =  +0.24      152  |   -0.12 1670 |   +0.36 1251 |   +4.75 1104 |  Eastern Wash.
1452  Jalayah Ingram            =  +0.24      192  |   +1.21  687 |   -0.97 2551 |   +9.62  742 |  Texas Tech
1453  Angel Jones               =  +0.24      313  |   -1.02 2462 |   +1.26  542 |   +1.62 1353 |  Hofstra
1454  Jada Hunter               =  +0.24      291  |   -1.08 2503 |   +1.32  508 |  +10.49  693 |  Fresno St.
1455  Jordyn Hollawell          =  +0.24      102  |   -0.57 2104 |   +0.81  867 |   -5.18 1972 |  American
1456  Kamille Brown             =  +0.23      269  |   +0.91  845 |   -0.67 2269 |   -1.64 1652 |  Western Ky.
1457  Eva Wilkerson             =  +0.23      260  |   -0.56 2092 |   +0.79  887 |   -0.39 1541 |  Towson
1458  Sienna Wolfe              =  +0.23      179  |   +0.69 1016 |   -0.45 2077 |   -5.14 1969 |  Wofford
1459  Isabella Casey            =  +0.23      233  |   +0.96  812 |   -0.73 2325 |   +0.70 1441 |  Bucknell
1460  Sydney Mobley             =  +0.22      196  |   -0.09 1640 |   +0.31 1287 |  +16.44  460 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Holland Harris            =  +0.22      148  |   -0.53 2064 |   +0.75  927 |  +12.10  623 |  Clemson
1462  Alexis Leyva              =  +0.22      355  |   -1.04 2473 |   +1.26  547 |   -1.67 1656 |  Wichita St.
1463  Isabella Miljkovic        =  +0.22      114  |   +0.37 1245 |   -0.16 1791 |   +0.77 1434 |  Western Mich.
1464  Chaney Spencer            =  +0.22      221  |   +0.06 1499 |   +0.15 1462 |  +10.87  671 |  Texas A&M
1465  Whitney Stafford          =  +0.22      343  |   +0.45 1186 |   -0.23 1867 |  -11.93 2452 |  Kent St.
1466  Morgan Sieper             =  +0.22      320  |   +0.00 1549 |   +0.21 1394 |   -1.99 1684 |  Tennessee Tech
1467  NaTallia Urlacher         =  +0.21      250  |   -0.64 2156 |   +0.86  830 |   -9.60 2283 |  Saint Mary's (CA)
1468  Timberlynn Yeast          =  +0.21      103  |   +0.66 1039 |   -0.44 2066 |   +2.31 1301 |  Robert Morris
1469  Simone Pelish             =  +0.21      267  |   +0.99  800 |   -0.78 2370 |   -0.60 1559 |  Villanova
1470  Kassidy Thompson          =  +0.21      245  |   -0.57 2101 |   +0.78  904 |   +4.86 1096 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Olivia Brown              =  +0.20      312  |   +0.59 1083 |   -0.39 2009 |  -15.00 2611 |  Wright St.
1472  Ruke Ogbevire             =  +0.20      119  |   +0.27 1329 |   -0.07 1705 |   -1.49 1639 |  Sam Houston
1473  Mia Hammonds              =  +0.20      296  |   -0.93 2387 |   +1.13  631 |   -3.95 1856 |  UTSA
1474  Jahzara Green             =  +0.19       99  |   -0.83 2312 |   +1.02  698 |   -4.57 1922 |  Saint Joseph's
1475  Spela Brecelj             =  +0.19      309  |   +0.26 1338 |   -0.07 1701 |   +6.09  993 |  California Baptist
1476  Ramiah Augurson           =  +0.19      258  |   -1.26 2631 |   +1.45  443 |   +6.59  945 |  Southern Miss.
1477  Sania Richardson          =  +0.19      326  |   -0.39 1944 |   +0.57 1070 |   +4.84 1097 |  Auburn
1478  Julia Wilson              =  +0.19      120  |   +1.30  642 |   -1.12 2654 |   +4.34 1133 |  Gonzaga
1479  J'Adore Young             =  +0.19      404  |   +0.68 1022 |   -0.49 2109 |   -6.19 2057 |  Providence
1480  Brecken Snotherly         =  +0.18      453  |   +0.41 1223 |   -0.22 1858 |   +5.58 1029 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Maggie Cavanaugh          =  +0.18      408  |   -0.51 2049 |   +0.69  972 |   +3.94 1159 |  New Hampshire
1482  Morgan Maldonado          =  +0.18      321  |   +0.82  925 |   -0.64 2241 |   +5.12 1069 |  Boise St.
1483  Jada Kennedy              =  +0.18      167  |   +1.50  545 |   -1.32 2772 |   +7.15  895 |  Portland
1484  Aliyah Duval              =  +0.17      182  |   +0.08 1485 |   +0.09 1532 |  -10.61 2352 |  Oral Roberts
1485  Aleah Snead               =  +0.17      299  |   +0.14 1423 |   +0.03 1593 |   -1.92 1675 |  Saint Joseph's
1486  Joy Madison-Key           =  +0.17      294  |   -0.61 2135 |   +0.78  898 |  +11.45  650 |  Louisiana Tech
1487  Aroa Mangas               =  +0.17      123  |   -0.32 1876 |   +0.49 1134 |   -9.03 2247 |  South Alabama
1488  Amaya Redd                =  +0.17      231  |   -0.92 2377 |   +1.09  653 |   +1.91 1325 |  Tennessee Tech
1489  Imani Daniel              =  +0.16      326  |   +0.23 1357 |   -0.06 1697 |   -1.88 1672 |  Louisiana
1490  Isla Juffermans           =  +0.16      257  |   -0.03 1586 |   +0.19 1423 |   -4.45 1908 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Chloe Oliver              =  +0.16      304  |   +1.56  511 |   -1.40 2808 |   -0.32 1533 |  Cleveland St.
1492  Mar'Cyah Willis           =  +0.16      136  |   +0.16 1408 |   -0.00 1622 |   -4.26 1885 |  Sam Houston
1493  Jorah Eppley              =  +0.16      325  |   +0.94  820 |   -0.78 2375 |  -12.15 2466 |  Stetson
1494  Taia McMechan             =  +0.16      216  |   +0.06 1496 |   +0.10 1526 |   -1.02 1599 |  Sacred Heart
1495  Rubi Gray                 =  +0.16      283  |   -0.99 2427 |   +1.14  620 |  +11.91  628 |  Fresno St.
1496  Kameryn Dorsey            =  +0.16      259  |   -0.33 1884 |   +0.49 1132 |   -0.79 1578 |  Binghamton
1497  Mari Miller               =  +0.16      102  |   -0.40 1956 |   +0.56 1083 |   +4.98 1085 |  UAB
1498  Elizabeth Archer          =  +0.16      186  |   +0.85  904 |   -0.69 2283 |   -7.39 2135 |  American
1499  Torin Rogers              =  +0.15      299  |   -0.59 2115 |   +0.75  929 |   -5.18 1973 |  App State
1500  Emma Zuniga               =  +0.15      278  |   +1.13  731 |   -0.97 2552 |  -14.41 2574 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Charia Smith              =  +0.15      420  |   +1.46  566 |   -1.31 2769 |   -0.95 1595 |  Bradley
1502  Paula Tirado              =  +0.15      116  |   -0.34 1897 |   +0.49 1126 |   +6.30  968 |  San Francisco
1503  Aliyah Green              =  +0.15      156  |   -0.43 1978 |   +0.57 1071 |   -8.65 2226 |  North Dakota
1504  Maria Messling            =  +0.14      214  |   +0.06 1507 |   +0.08 1542 |   -4.80 1944 |  Western Ill.
1505  KLEIGHONNA.GRABLE         =  +0.14      132  |   -1.25 2630 |   +1.39  471 |   -7.00 2106 |  South Carolina St.
1506  Jayla Constant            =  +0.13      308  |   -0.02 1583 |   +0.16 1457 |   -3.41 1809 |  UNLV
1507  Ciniya Moore              =  +0.13      287  |   +0.96  813 |   -0.83 2427 |   +4.35 1131 |  Yale
1508  Amani Jenkins             =  +0.13      107  |   -0.53 2073 |   +0.66  996 |  +19.88  345 |  Virginia Tech
1509  Cherie Spencer            =  +0.13      301  |   -0.37 1926 |   +0.50 1119 |   +2.26 1304 |  North Texas
1510  Mackenzie Wright-Rawls    =  +0.13      258  |   -0.76 2257 |   +0.88  816 |   +5.21 1062 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Kyndal Graham             =  +0.12      210  |   -0.11 1660 |   +0.24 1365 |   +2.18 1307 |  North Texas
1512  Aliya McIver              =  +0.12      324  |   -0.46 2000 |   +0.58 1063 |   +1.56 1362 |  Rider
1513  Kimora Jenkins            =  +0.12      105  |   +0.17 1395 |   -0.05 1676 |   -2.91 1767 |  Mercer
1514  Kennedy Langham           =  +0.12      229  |   -1.13 2552 |   +1.26  549 |   -0.81 1582 |  Southern Miss.
1515  Oralye Kiefer             =  +0.12      292  |   -0.23 1774 |   +0.34 1260 |   -3.16 1786 |  Sacred Heart
1516  Ada Anamekwe              =  +0.12      233  |   -0.68 2195 |   +0.80  875 |   +0.54 1456 |  Mercer
1517  Aspen Caldwell            =  +0.12      381  |   -0.17 1726 |   +0.29 1311 |   +0.14 1494 |  Idaho St.
1518  Ema Rychtecka             =  +0.12      203  |   +0.85  901 |   -0.73 2324 |   -1.59 1648 |  Delaware
1519  Bailey Timmons            =  +0.11      278  |   -0.38 1930 |   +0.49 1130 |   -1.93 1677 |  Louisiana
1520  Lexi Sepulveda            =  +0.11      251  |   +0.64 1054 |   -0.53 2142 |   -5.26 1982 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Hannah Robbins            =  +0.11      264  |   -0.08 1633 |   +0.19 1417 |   -0.52 1552 |  Weber St.
1522  Mya Nicholson             =  +0.11      251  |   -0.74 2236 |   +0.84  843 |   -8.36 2212 |  UNI
1523  Ally Timm                 =  +0.11      455  |   +0.70 1003 |   -0.59 2197 |   +3.25 1222 |  DePaul
1524  Kya Smith                 =  +0.11      296  |   -0.15 1708 |   +0.26 1341 |   +1.64 1351 |  Army West Point
1525  Aniyah Riddell            =  +0.10      134  |   +0.51 1145 |   -0.41 2027 |   +8.07  838 |  Idaho
1526  My'Asia Young             =  +0.10      226  |   -0.11 1656 |   +0.21 1405 |   +6.65  941 |  Western Caro.
1527  Jayden McBride            =  +0.10      201  |   +0.58 1099 |   -0.48 2100 |   -3.94 1855 |  App State
1528  Vera Söderblom            =  +0.10      209  |   -0.15 1707 |   +0.25 1355 |   +1.62 1355 |  USC Upstate
1529  Kate Holmquist            =  +0.10      125  |   -0.76 2260 |   +0.86  827 |   -5.29 1984 |  Montana
1530  Nohealani Stores          =  +0.09      118  |   -0.87 2347 |   +0.97  741 |   +5.43 1041 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Elli Porter               =  +0.09      104  |   -0.16 1710 |   +0.25 1353 |   -7.50 2142 |  Wofford
1532  Olivia Downs              =  +0.09      282  |   -0.21 1760 |   +0.30 1297 |   +3.19 1227 |  South Dakota
1533  Faith McCallop            =  +0.09      186  |   +0.06 1505 |   +0.03 1589 |   -2.15 1697 |  Central Ark.
1534  Tayla Barros              =  +0.09      213  |   -0.94 2396 |   +1.03  691 |   -6.39 2067 |  Troy
1535  Jaety Mandaquit           =  +0.09      153  |   -0.22 1768 |   +0.30 1293 |   +3.69 1184 |  Sacramento St.
1536  Ava Persichetti           =  +0.08      411  |   +1.25  673 |   -1.17 2683 |   +9.84  731 |  Richmond
1537  Taelar Felton             =  +0.08      156  |   -0.10 1653 |   +0.19 1428 |  -26.16 3033 |  Southern U.
1538  TeSani Green              =  +0.08      125  |   +0.17 1402 |   -0.08 1718 |   -1.39 1629 |  Lamar University
1539  Taylor Spencer            =  +0.08      138  |   +0.59 1089 |   -0.51 2120 |   -1.03 1600 |  Sam Houston
1540  Izzy Pugh                 =  +0.08      251  |   +0.67 1029 |   -0.59 2193 |   -4.50 1916 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Jami Hill                 =  +0.08      209  |   +0.89  863 |   -0.81 2401 |  +18.60  397 |  Pittsburgh
1542  Taja Bennett              =  +0.08      145  |   +0.20 1382 |   -0.12 1758 |   +0.15 1492 |  SFA
1543  Paula Lopez               =  +0.08      469  |   -0.07 1621 |   +0.15 1467 |   -3.27 1798 |  Detroit Mercy
1544  Kamari Sims               =  +0.08      280  |   +0.94  823 |   -0.86 2463 |   +3.27 1219 |  George Washington
1545  Khloe Miller              =  +0.08      194  |   -0.20 1758 |   +0.28 1318 |   -1.31 1623 |  Temple
1546  Delaney White             =  +0.07      222  |   -0.75 2251 |   +0.82  860 |   +2.72 1261 |  UC Irvine
1547  Maria Konstantinidou      =  +0.07      122  |   -0.16 1709 |   +0.23 1378 |   +2.42 1292 |  San Diego St.
1548  Katie Diao                =  +0.07      148  |   +0.39 1233 |   -0.33 1945 |   +3.66 1187 |  Yale
1549  Quinn Vice                =  +0.07      306  |   +0.21 1369 |   -0.15 1778 |   -3.85 1844 |  Drake
1550  Xiao Zhang                =  +0.07      183  |   +0.01 1547 |   +0.06 1565 |   +9.60  743 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Brianna Hill              =  +0.06      186  |   -0.63 2150 |   +0.70  968 |  -19.77 2831 |  Chicago St.
1552  Apostolia Zormpala        =  +0.06      120  |   +0.89  858 |   -0.83 2424 |   -3.50 1819 |  UTEP
1553  Jaeda Wilson              =  +0.06      245  |   -0.20 1759 |   +0.26 1334 |   +2.41 1293 |  George Washington
1554  Liz Freihofer             =  +0.05      440  |   -0.38 1939 |   +0.44 1171 |   +2.77 1258 |  Eastern Ky.
1555  Khadee Hession            =  +0.05      296  |   -0.13 1680 |   +0.18 1438 |  +13.09  585 |  Tulane
1556  Mari Milton               =  +0.05      423  |   -0.07 1620 |   +0.12 1498 |   -1.32 1624 |  Wichita St.
1557  Morgan Trigueiro          =  +0.05      194  |   -0.33 1885 |   +0.38 1229 |   -0.85 1586 |  Southern Utah
1558  Mahogany Chandler-Roberts =  +0.05      496  |   +1.56  507 |   -1.52 2865 |   +6.60  944 |  UCF
1559  Keyarah Rainey            =  +0.05      125  |   +0.77  949 |   -0.73 2314 |   +1.20 1390 |  Towson
1560  Kayla Mount               =  +0.04      229  |   +0.87  888 |   -0.82 2416 |   +4.02 1152 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Arly Zapata               =  +0.04      177  |   -0.23 1783 |   +0.28 1317 |  -16.05 2654 |  Coppin St.
1562  Jim'Miyah Branton         =  +0.04      305  |   -0.47 2011 |   +0.51 1112 |   +1.26 1384 |  Austin Peay
1563  Geren Hawthorne           =  +0.04      107  |   -0.35 1905 |   +0.39 1218 |   -9.49 2277 |  Jacksonville
1564  Sam Wills                 =  +0.04      115  |   +0.06 1501 |   -0.02 1649 |   -2.79 1753 |  Harvard
1565  Kylie Diaz                =  +0.04      234  |   -0.31 1867 |   +0.35 1258 |   -1.11 1606 |  UMass Lowell
1566  Tiana Thompson            =  +0.03      316  |   -0.21 1763 |   +0.24 1360 |   -4.19 1877 |  La Salle
1567  Morgan Matthews           =  +0.03      274  |   -0.13 1682 |   +0.16 1454 |   +0.73 1438 |  Northeastern
1568  Colleen Besachio          =  +0.03      202  |   +0.04 1524 |   -0.01 1634 |   +1.78 1340 |  Rider
1569  Briana Rivera             =  +0.03      341  |   +0.06 1508 |   -0.03 1653 |   -6.80 2094 |  Samford
1570  Macie Taylor              =  +0.03      402  |   +0.62 1066 |   -0.59 2194 |   -0.52 1551 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Adora Nwude               =  +0.03      231  |   -0.24 1784 |   +0.26 1335 |   +4.39 1126 |  Wake Forest
1572  Kiera Healy               =  +0.03      100  |   -0.66 2170 |   +0.68  979 |   +6.43  959 |  Eastern Ky.
1573  Brynn Lusby               =  +0.03      153  |   -0.13 1678 |   +0.15 1463 |   -2.66 1742 |  North Ala.
1574  Cloe Vecina               =  +0.03      352  |   +0.71  997 |   -0.68 2276 |   +3.98 1156 |  Yale
1575  Anna Habra                =  +0.02      290  |   -0.87 2348 |   +0.90  800 |   -9.29 2267 |  Eastern Mich.
1576  Yirsy Quéliz              =  +0.02      302  |   -0.34 1892 |   +0.36 1247 |   +0.49 1460 |  Northeastern
1577  Danni Scully              =  +0.02      165  |   +0.89  857 |   -0.87 2474 |   -0.31 1532 |  Ohio
1578  Isobel Bunyan             =  +0.02      133  |   -1.00 2439 |   +1.02  702 |   -1.04 1602 |  Montana St.
1579  Savannah White            =  +0.02      314  |   -0.23 1771 |   +0.24 1358 |  -12.29 2469 |  Penn St.
1580  Kobi Barnes               =  +0.02      264  |   +1.04  770 |   -1.03 2600 |   +0.74 1436 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Atlee Vanesko             =  +0.02      136  |   +0.59 1092 |   -0.57 2181 |  +19.07  369 |  Ohio St.
1582  Jala Wilson               =  +0.01      244  |   -0.61 2133 |   +0.62 1032 |   +0.69 1443 |  Mercer
1583  Desireck Nieves           =  +0.01      352  |   -0.47 2010 |   +0.48 1137 |  -13.14 2515 |  Stetson
1584  Ma'Riya Vincent           =  +0.01      338  |   -0.19 1749 |   +0.20 1412 |   -0.61 1561 |  Wichita St.
1585  Sofia Vitucci             =  +0.01      367  |   +1.76  430 |   -1.76 2952 |   -4.30 1889 |  Canisius
1586  Sophia LeGoullon          =  +0.01      123  |   -0.62 2144 |   +0.63 1027 |   +2.07 1317 |  William & Mary
1587  Deborah Ogayemi           =  +0.01      276  |   -1.18 2579 |   +1.19  589 |   -1.66 1655 |  Sam Houston
1588  Maya Layton               =  -0.00      249  |   -1.38 2703 |   +1.38  477 |  -18.62 2769 |  Northern Ky.
1589  Karsyn Norman             =  -0.00      414  |   +0.58 1100 |   -0.58 2190 |   -7.10 2114 |  Ball St.
1590  Anna Wypych               =  -0.01      131  |   +0.23 1352 |   -0.24 1873 |  +17.67  419 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Eva Bradshaw              =  -0.01      128  |   +0.31 1300 |   -0.32 1940 |   -6.00 2037 |  Stetson
1592  Lucia Sotelo Miguez       =  -0.01      131  |   -0.79 2279 |   +0.78  906 |   +1.12 1401 |  VCU
1593  Laura Silva               =  -0.01      308  |   -1.08 2507 |   +1.07  666 |   -4.94 1950 |  Winthrop
1594  Myah Hazelton             =  -0.01      166  |   -1.07 2497 |   +1.06  675 |  +11.98  627 |  Rice
1595  Taliah Cornish            =  -0.02      107  |   +0.11 1458 |   -0.12 1759 |   +0.99 1412 |  Charlotte
1596  Aryelle Stevens           =  -0.02      215  |   +0.62 1067 |   -0.63 2233 |  -11.48 2424 |  Georgia St.
1597  Tamar Bargal              =  -0.02      136  |   -0.12 1674 |   +0.10 1515 |   -3.65 1827 |  San Jose St.
1598  Zhen Craft                =  -0.02      159  |   +0.10 1463 |   -0.12 1757 |  +21.98  287 |  Tennessee
1599  Celeste Harper            =  -0.02      230  |   -0.08 1634 |   +0.06 1557 |   -3.74 1832 |  Manhattan
1600  Rosalie Esser             =  -0.02      158  |   -0.04 1599 |   +0.02 1598 |   +3.93 1161 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Martina Boba              =  -0.02      284  |   -0.41 1966 |   +0.39 1215 |   +5.72 1016 |  Bryant
1602  Jailah Pelly              =  -0.02      339  |   +0.41 1219 |   -0.43 2060 |  -10.82 2362 |  Ark.-Pine Bluff
1603  Justice Tramble           =  -0.02      234  |   +0.87  880 |   -0.90 2493 |   +1.25 1386 |  Northeastern
1604  Mya Wardle                =  -0.03      484  |   -1.29 2650 |   +1.27  538 |   -2.62 1740 |  Bradley
1605  Dany Diaz                 =  -0.03      247  |   -0.90 2362 |   +0.87  823 |   +5.39 1045 |  Siena
1606  Nevaeh Parrish            =  -0.03      160  |   -0.23 1778 |   +0.20 1410 |   +5.25 1059 |  Eastern Wash.
1607  Komari Booker             =  -0.03      105  |   +0.64 1053 |   -0.67 2264 |   -3.51 1820 |  NIU
1608  Myriam Traore             =  -0.04      238  |   -0.51 2044 |   +0.47 1145 |   -0.23 1524 |  Robert Morris
1609  Sienna Dauer              =  -0.04      220  |   -0.55 2086 |   +0.51 1109 |   +8.84  790 |  UNCW
1610  Reagan Bender             =  -0.04      127  |   +0.00 1550 |   -0.04 1672 |  +17.56  424 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Dayana Mendes             =  -0.04      196  |   +0.48 1168 |   -0.52 2137 |  +17.35  435 |  Miami (FL)
1612  Mia Galbraith             =  -0.04      263  |   +0.57 1105 |   -0.61 2217 |   -4.41 1901 |  Northern Colo.
1613  Dorja Zaja                =  -0.04      132  |   -0.48 2023 |   +0.44 1167 |  +12.13  622 |  Wisconsin
1614  Zaviyana Madison          =  -0.04      222  |   -0.09 1643 |   +0.05 1575 |   -2.68 1745 |  UIW
1615  Quinn Boettinger          =  -0.04      215  |   -0.14 1697 |   +0.10 1527 |   -7.84 2177 |  Navy
1616  Aisha Dabo                =  -0.04      160  |   -0.26 1806 |   +0.21 1391 |   +1.41 1376 |  Drexel
1617  Zynaye Henry              =  -0.04      105  |   -0.45 1995 |   +0.41 1206 |   -5.27 1983 |  La Salle
1618  Ariadna Termis            =  -0.05      304  |   +0.26 1340 |   -0.30 1925 |   -0.55 1557 |  Georgia Tech
1619  Lucia Navarro             =  -0.05      155  |   -0.53 2060 |   +0.47 1144 |   -7.51 2143 |  Tarleton St.
1620  Maren Schmotzer           =  -0.05      194  |   -1.14 2558 |   +1.09  654 |   -8.03 2190 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Payton Dulin              =  -0.05      252  |   +1.20  694 |   -1.25 2744 |   -6.03 2042 |  Quinnipiac
1622  Claudia Fiel              =  -0.06      303  |   -0.51 2048 |   +0.46 1156 |   +3.71 1183 |  Iona
1623  Jada Williams             =  -0.06      193  |   +0.31 1298 |   -0.37 1991 |   -7.90 2180 |  Milwaukee
1624  Emani Bennett             =  -0.06      446  |   +1.09  744 |   -1.14 2673 |   -7.33 2129 |  Kansas City
1625  Sara Schmerbach           =  -0.06      187  |   +0.50 1151 |   -0.56 2176 |   -3.00 1772 |  Santa Clara
1626  Nayli Padilla             =  -0.06      292  |   +0.09 1474 |   -0.16 1790 |   +2.31 1302 |  San Diego St.
1627  Justice Zimmerman         =  -0.07      128  |   -0.72 2224 |   +0.65 1002 |   +6.11  992 |  Western Caro.
1628  Mia Bergstrom             =  -0.07      402  |   +0.35 1266 |   -0.42 2043 |   +0.80 1429 |  Saint Louis
1629  Sadie Sin                 =  -0.07      304  |   +1.17  713 |   -1.24 2726 |   +2.12 1313 |  UC San Diego
1630  Cora Olsen                =  -0.07      227  |   -1.38 2699 |   +1.31  516 |   -8.10 2196 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Karina Gordon             =  -0.07      294  |   -0.17 1729 |   +0.10 1522 |   -2.60 1736 |  FGCU
1632  Carsyn Swaney             =  -0.08      170  |   -0.30 1862 |   +0.23 1377 |   -3.44 1814 |  Middle Tenn.
1633  Georgi Buzzetti           =  -0.08      125  |   +0.37 1251 |   -0.44 2065 |   -6.03 2041 |  North Florida
1634  Megan Hollingsworth       =  -0.08      356  |   -0.28 1840 |   +0.20 1409 |   +0.88 1424 |  Boston College
1635  Naya Ojukwu               =  -0.08      159  |   -0.09 1642 |   +0.01 1613 |   +9.97  720 |  California
1636  Klarissa Goode            =  -0.08      146  |   +0.94  825 |   -1.02 2593 |   -3.91 1850 |  Binghamton
1637  D'Myjah Bolds             =  -0.09      422  |   +1.84  407 |   -1.92 3006 |   +1.14 1400 |  Saint Louis
1638  Nicole Steiner            =  -0.09      189  |   -0.08 1635 |   -0.00 1625 |   +4.59 1111 |  UC Santa Barbara
1639  Madilyn Dogs              =  -0.09      272  |   -1.05 2483 |   +0.96  750 |   +3.39 1207 |  NJIT
1640  Brooke Winchester         =  -0.09      231  |   -0.21 1762 |   +0.12 1499 |   -5.44 1999 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Lanaijha Johnson          =  -0.09      205  |   -0.51 2050 |   +0.42 1187 |   -2.99 1771 |  Sam Houston
1642  Julia Corsentino          =  -0.09      243  |   +0.04 1520 |   -0.13 1766 |   -4.37 1898 |  Marist
1643  Evelyn Martyn             =  -0.10      124  |   +0.36 1261 |   -0.46 2078 |   +0.32 1475 |  Pepperdine
1644  Miyah Brown               =  -0.10      373  |   +0.24 1349 |   -0.34 1955 |   +7.89  852 |  UIC
1645  Jamila Ray                =  -0.10      170  |   -0.02 1577 |   -0.08 1712 |   -3.83 1840 |  Western Ky.
1646  Alanna Benoit             =  -0.10      160  |   -0.67 2182 |   +0.56 1077 |   -5.87 2030 |  Quinnipiac
1647  Emma Deste                =  -0.10      135  |   -1.07 2495 |   +0.97  744 |  -11.16 2404 |  North Ala.
1648  Kanija Daniel             =  -0.10      296  |   +0.16 1411 |   -0.26 1891 |  +12.86  594 |  Tulane
1649  Macie Brown               =  -0.10      106  |   -0.33 1888 |   +0.23 1376 |   -5.10 1965 |  Utah St.
1650  Kaelyn Carroll            =  -0.10      100  |   -0.71 2211 |   +0.60 1044 |  +21.59  297 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Ava Gugliuzza             =  -0.11      374  |   +0.48 1167 |   -0.59 2192 |   -3.48 1818 |  SIUE
1652  Sanai Tyler               =  -0.11      139  |   -0.82 2300 |   +0.71  960 |   +5.19 1065 |  Monmouth
1653  Jordan Jones              =  -0.11      146  |   -0.70 2209 |   +0.59 1050 |   +5.94 1002 |  Florida
1654  Johanna Flores            =  -0.11      182  |   -0.18 1742 |   +0.07 1551 |   -3.43 1811 |  Iona
1655  Amy Kurkowski             =  -0.11      300  |   -0.36 1914 |   +0.24 1359 |   -3.11 1781 |  North Ala.
1656  Malia Tharpe              =  -0.12      203  |   +0.39 1237 |   -0.50 2116 |   +4.80 1101 |  FIU
1657  Lina Falk                 =  -0.12      357  |   -0.31 1868 |   +0.20 1416 |   +2.84 1252 |  Pepperdine
1658  Ashlynn Brooke            =  -0.12      277  |   +0.32 1289 |   -0.44 2067 |   -5.73 2020 |  NIU
1659  Maya Woodson              =  -0.12      212  |   -0.85 2332 |   +0.73  944 |   -3.44 1812 |  Hampton
1660  Stanislava Kabernick      =  -0.13      105  |   -0.08 1629 |   -0.05 1677 |   -0.17 1519 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Tierney Kelsey            =  -0.13      315  |   +0.88  865 |   -1.01 2584 |   +2.88 1247 |  Memphis
1662  Tanyuel Welch             =  -0.13      290  |   +1.27  664 |   -1.39 2806 |   +5.34 1052 |  Missouri
1663  Salma Khedr               =  -0.13      317  |   -0.89 2359 |   +0.76  919 |   +6.42  960 |  UIC
1664  Olivia Stephens           =  -0.13      142  |   -0.16 1716 |   +0.03 1591 |   -0.86 1587 |  Utah Valley
1665  Kiyoko Proctor            =  -0.13      378  |   -0.72 2223 |   +0.58 1058 |   -3.63 1825 |  SIUE
1666  Claudia Clement Marsan    =  -0.14      123  |   +0.76  950 |   -0.90 2499 |   -3.32 1801 |  Marist
1667  Sydney Bass               =  -0.14      254  |   -0.78 2271 |   +0.64 1015 |   -4.90 1947 |  Loyola Maryland
1668  Ariana Meriedy            =  -0.14      207  |   +0.11 1452 |   -0.25 1887 |   -1.58 1647 |  Temple
1669  Elyse Mitchell            =  -0.14      206  |   -0.46 2002 |   +0.32 1281 |  -10.41 2341 |  CSU Bakersfield
1670  Maya Linton               =  -0.14      134  |   -0.27 1821 |   +0.13 1490 |   -4.29 1886 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Brenna Burk               =  -0.14      268  |   -0.50 2039 |   +0.36 1248 |  -11.40 2419 |  Little Rock
1672  Amy Jakpa                 =  -0.14      166  |   -0.72 2225 |   +0.58 1065 |   -5.97 2035 |  UNC Greensboro
1673  Arianna Jackson           =  -0.14      330  |   -0.56 2087 |   +0.41 1199 |   +7.38  878 |  Iowa St.
1674  Ericka Huggins            =  -0.15      158  |   +0.68 1019 |   -0.83 2429 |   -1.27 1621 |  Northern Colo.
1675  Sarah Deng                =  -0.15      233  |   -0.87 2341 |   +0.72  956 |   +1.48 1370 |  LMU (CA)
1676  Maya Thompson             =  -0.15      163  |   +1.81  417 |   -1.96 3016 |   -5.36 1991 |  New Mexico
1677  Peyton Jones              =  -0.15      266  |   -0.41 1969 |   +0.26 1337 |   +7.74  862 |  Utah
1678  Tkiyah Nelson             =  -0.15      412  |   +0.49 1162 |   -0.64 2243 |   +4.89 1095 |  Southern Ill.
1679  Cate Carlson              =  -0.16      300  |   -0.51 2046 |   +0.35 1253 |   -7.65 2161 |  Radford
1680  CJ Wilson                 =  -0.16      315  |   -0.38 1938 |   +0.22 1384 |  -10.22 2325 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Olivia Klanac             =  -0.16      354  |   +1.86  402 |   -2.02 3028 |   -3.39 1807 |  Coastal Carolina
1682  Allyson Ferguson          =  -0.16      182  |   -0.93 2386 |   +0.77  917 |   -2.23 1701 |  Arkansas St.
1683  Kyndall Hunter            =  -0.16      450  |   +0.60 1079 |   -0.76 2354 |   +5.51 1036 |  Purdue
1684  Braxcynn Baker            =  -0.16      388  |   -0.31 1869 |   +0.15 1468 |   +4.00 1154 |  Southern Ill.
1685  Jasmine Nivar             =  -0.17      200  |   -0.13 1693 |   -0.03 1659 |   +5.38 1046 |  Florida St.
1686  Tristen Taylor            =  -0.17      354  |   -0.03 1592 |   -0.14 1767 |   +0.25 1483 |  Temple
1687  Jordan Thomas             =  -0.17      174  |   +0.04 1525 |   -0.21 1845 |  +12.40  610 |  Georgia
1688  Hilary Fuller             =  -0.17      130  |   -0.65 2167 |   +0.48 1136 |   +7.35  880 |  Oregon
1689  Norah Gessert             =  -0.17      239  |   +0.17 1401 |   -0.34 1953 |   -1.39 1631 |  Creighton
1690  Sara Lewis                =  -0.17      360  |   +0.34 1276 |   -0.52 2135 |   +2.71 1264 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Tatum Boettjer            =  -0.18      108  |   +0.05 1510 |   -0.23 1868 |   -1.91 1674 |  Western Ky.
1692  Sophie Sene               =  -0.18      186  |   -0.38 1932 |   +0.20 1411 |   +8.33  815 |  Colorado St.
1693  Jana Vesic                =  -0.18      104  |   -0.25 1798 |   +0.07 1553 |   +6.24  977 |  New Mexico St.
1694  Camri Hobbs               =  -0.18      201  |   +0.21 1370 |   -0.40 2011 |   +4.67 1107 |  Western Caro.
1695  Jasmynne Gibson           =  -0.18      227  |   +0.15 1414 |   -0.33 1950 |   +9.01  780 |  UCF
1696  Bella Pucci               =  -0.19      457  |   -0.53 2072 |   +0.35 1257 |   -2.71 1748 |  Binghamton
1697  Claire Sheppard           =  -0.19      208  |   -0.19 1754 |   +0.01 1610 |   -4.38 1899 |  South Dakota St.
1698  Jadeah Marshall           =  -0.19      126  |   -0.15 1702 |   -0.04 1668 |   -6.34 2064 |  Buffalo
1699  Sofia Wilson              =  -0.19      329  |   -0.06 1610 |   -0.13 1762 |   -6.94 2105 |  Mercyhurst
1700  Julianna Almeida          =  -0.19      342  |   +1.63  484 |   -1.82 2972 |   -8.18 2201 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Maja Rohkohl              =  -0.19      173  |   -0.19 1746 |   -0.00 1628 |   +4.16 1145 |  Duquesne
1702  Diamond Watters           =  -0.19      160  |   +0.66 1037 |   -0.85 2447 |   -1.57 1644 |  Towson
1703  Sydney Huber              =  -0.19      318  |   +1.96  372 |   -2.15 3059 |   +9.26  766 |  Murray St.
1704  Arynn Finley              =  -0.20      229  |   -1.37 2696 |   +1.18  597 |   +0.75 1435 |  Arizona
1705  Chloe Mann                =  -0.20      306  |   -0.36 1915 |   +0.16 1456 |   +1.27 1383 |  Grand Canyon
1706  Abby Krzewinski           =  -0.20      186  |   -1.19 2591 |   +0.99  726 |   -2.13 1695 |  North Dakota St.
1707  Ave Odegard               =  -0.20      152  |   +0.14 1424 |   -0.34 1958 |  -11.21 2406 |  Saint Mary's (CA)
1708  Kennedy Younkin           =  -0.20      231  |   -1.46 2736 |   +1.25  552 |  -18.06 2748 |  Northern Ky.
1709  Jada Graves               =  -0.21      203  |   -1.13 2543 |   +0.92  777 |   -4.35 1895 |  Lamar University
1710  Jazzy Wilkerson           =  -0.21      246  |   -0.94 2400 |   +0.74  935 |   -1.51 1640 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Hayven Smith              =  -0.21      254  |   +0.71  998 |   -0.91 2509 |   -2.82 1757 |  Western Ky.
1712  Alexis Eberz              =  -0.21      226  |   +0.86  891 |   -1.07 2627 |   -1.79 1669 |  Villanova
1713  Toni Smith                =  -0.21      113  |   +0.36 1257 |   -0.58 2188 |   -7.54 2146 |  American
1714  Maya Kovacic              =  -0.21      109  |   -0.27 1819 |   +0.06 1566 |   -3.40 1808 |  St. Thomas (MN)
1715  Emilia Coleman            =  -0.22      266  |   -0.86 2340 |   +0.64 1009 |   -5.82 2027 |  La Salle
1716  Jordin Richardson         =  -0.22      166  |   -0.64 2152 |   +0.42 1188 |   -9.37 2271 |  Radford
1717  Audreonia Benson          =  -0.22      222  |   -1.26 2635 |   +1.04  689 |   -2.31 1710 |  Arkansas St.
1718  Abby Jegede               =  -0.22      258  |   -1.09 2514 |   +0.87  825 |   -4.21 1879 |  Col. of Charleston
1719  Ellie Richardson          =  -0.23      259  |   +0.40 1228 |   -0.63 2230 |   +5.08 1073 |  Western Caro.
1720  Mariah Sain               =  -0.23      316  |   -0.85 2331 |   +0.62 1029 |   -0.54 1555 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Caylee Simpson            =  -0.23      189  |   -0.88 2353 |   +0.66 1000 |  -11.61 2432 |  Alabama St.
1722  Haeli Tart                =  -0.23      147  |   -0.96 2416 |   +0.73  940 |   +2.47 1285 |  Southern Ill.
1723  Rory Conboy               =  -0.23      140  |   -0.09 1636 |   -0.15 1777 |   -5.47 2001 |  SIUE
1724  Kiara Croskey             =  -0.24      297  |   -1.02 2457 |   +0.78  895 |   +1.48 1369 |  Austin Peay
1725  Destiny Robinson          =  -0.24      177  |   -0.10 1649 |   -0.14 1771 |   -0.18 1521 |  Toledo
1726  Alex Newson               =  -0.24      297  |   +0.31 1301 |   -0.55 2167 |  +10.72  685 |  Rhode Island
1727  ZaRihanna Rudolph         =  -0.24      225  |   +0.73  982 |   -0.97 2549 |   -6.78 2093 |  Jacksonville
1728  Claudia Lazaro            =  -0.25      266  |   -0.35 1906 |   +0.11 1507 |   -8.82 2235 |  New Haven
1729  Melissa Odom              =  -0.25      172  |   -0.05 1603 |   -0.20 1836 |   +6.50  955 |  Florida St.
1730  Evelyn Shane              =  -0.25      319  |   +1.33  629 |   -1.58 2893 |   -0.38 1539 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Veronaye Charlton         =  -0.25      275  |   -0.34 1896 |   +0.09 1536 |   -1.18 1613 |  Austin Peay
1732  Salese Blow               =  -0.25      123  |   +0.29 1311 |   -0.54 2157 |   +6.90  924 |  Texas A&M
1733  Marya Hudgins             =  -0.26      126  |   -0.57 2103 |   +0.32 1282 |  +12.57  604 |  West Virginia
1734  Zaniah Zellous            =  -0.26      165  |   -0.45 1993 |   +0.19 1420 |   +0.89 1423 |  East Carolina
1735  Paige Engels              =  -0.26      174  |   -0.18 1737 |   -0.08 1716 |   -6.87 2098 |  Cornell
1736  Janie Bachmann            =  -0.26      339  |   -0.28 1838 |   +0.02 1599 |   -5.71 2017 |  Holy Cross
1737  Nora Ezike                =  -0.26      352  |   +0.21 1375 |   -0.47 2092 |   -7.76 2170 |  Stanford
1738  Caitlyn Jones             =  -0.26      511  |   +0.92  836 |   -1.18 2696 |   +6.40  962 |  UCF
1739  Amiyah Reynolds           =  -0.26      192  |   -0.36 1921 |   +0.10 1518 |   -3.83 1842 |  UT Arlington
1740  Taylor Rietveld           =  -0.26      137  |   +0.24 1348 |   -0.51 2124 |   -4.29 1887 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Alexis Hess               =  -0.26      163  |   -0.82 2299 |   +0.55 1086 |   +3.54 1200 |  Sacramento St.
1742  Lydia Cajuste             =  -0.27      210  |   +0.16 1409 |   -0.42 2044 |   -3.45 1815 |  SFA
1743  Jada Cook                 =  -0.27      203  |   +0.10 1467 |   -0.36 1980 |   -0.35 1535 |  Stony Brook
1744  Tiani Ellison             =  -0.27      191  |   -0.03 1587 |   -0.24 1876 |   -3.59 1822 |  Central Ark.
1745  Jessie Joaquim            =  -0.27      306  |   -0.67 2184 |   +0.41 1207 |   -6.70 2087 |  Akron
1746  Dani Guedet               =  -0.27      315  |   -0.13 1689 |   -0.14 1774 |   -9.54 2278 |  Valparaiso
1747  Haven Joseph              =  -0.27      186  |   -0.76 2259 |   +0.49 1127 |  -13.70 2539 |  Oral Roberts
1748  Ella Mahaffey             =  -0.27      250  |   +0.05 1509 |   -0.33 1944 |   -7.58 2149 |  Colgate
1749  Elizabeth Lavoie          =  -0.27      193  |   -0.12 1667 |   -0.16 1787 |   +1.00 1411 |  New Hampshire
1750  Sophie Nascimento         =  -0.27      320  |   -0.37 1925 |   +0.10 1530 |   -5.55 2005 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Audrey Annee              =  -0.28      108  |   -0.47 2007 |   +0.19 1422 |   +0.69 1442 |  Army West Point
1752  Lili Harrison             =  -0.28      139  |   -0.93 2384 |   +0.65 1003 |   -2.86 1763 |  Wichita St.
1753  Rita Gomes                =  -0.28      116  |   +0.67 1030 |   -0.94 2527 |   -7.55 2148 |  Milwaukee
1754  Alexandra Eldredge        =  -0.28      148  |   -1.63 2821 |   +1.36  489 |   +0.37 1470 |  Dartmouth
1755  Katie Fox                 =  -0.28      176  |   -0.57 2096 |   +0.29 1309 |   -4.40 1900 |  SFA
1756  Kiaya Davis               =  -0.28      197  |   +0.28 1322 |   -0.56 2171 |  -11.55 2427 |  Campbell
1757  Doyinsola Modesayor Lijir =  -0.28      263  |   +1.46  565 |   -1.74 2943 |   +1.59 1358 |  DePaul
1758  Laila Abdurraqib          =  -0.28      248  |   +0.35 1267 |   -0.63 2234 |   -5.85 2029 |  New Mexico
1759  Caydence Hadley           =  -0.28      355  |   +0.62 1062 |   -0.91 2502 |   +2.36 1297 |  Siena
1760  Casey Vyverman            =  -0.28      199  |   -1.04 2476 |   +0.76  924 |   -0.61 1562 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Rita Nazario              =  -0.29      228  |   -0.23 1781 |   -0.06 1688 |   -5.44 2000 |  CSUN
1762  Emma Najjuma              =  -0.29      176  |   +0.14 1430 |   -0.42 2048 |   -2.55 1730 |  Santa Clara
1763  Cha Gardner               =  -0.29      203  |   -0.70 2208 |   +0.42 1193 |   -4.79 1943 |  SFA
1764  Kayanna Cox               =  -0.29      273  |   +0.46 1176 |   -0.75 2340 |   -2.40 1714 |  UIW
1765  Nyla McFadden             =  -0.29      214  |   -0.21 1764 |   -0.08 1713 |   +7.03  908 |  UCF
1766  Leah Crosby               =  -0.29      386  |   -0.53 2059 |   +0.24 1366 |   -8.18 2202 |  FDU
1767  Izzy McPherson            =  -0.29      361  |   -1.21 2604 |   +0.92  775 |   +6.23  979 |  Chattanooga
1768  Cyriah Griffin            =  -0.29      246  |   -0.93 2381 |   +0.63 1020 |   +4.04 1151 |  VCU
1769  Averi Aaron               =  -0.29      315  |   -0.51 2040 |   +0.21 1400 |   +4.82 1098 |  Purdue
1770  Jaida Mcdonald            =  -0.30      165  |   -1.01 2451 |   +0.72  957 |  -11.29 2413 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Lanelle Wright            =  -0.30      208  |   +0.13 1434 |   -0.43 2059 |   +1.14 1398 |  Grand Canyon
1772  Alondra Lizama            =  -0.30      147  |   +0.58 1094 |   -0.89 2483 |  -12.50 2482 |  Northern Ariz.
1773  Danielle Cameron          =  -0.30      328  |   +0.06 1504 |   -0.36 1978 |   -3.14 1784 |  Youngstown St.
1774  Gracie Gallegos           =  -0.31      307  |   -0.72 2228 |   +0.41 1197 |   +1.82 1337 |  UC Irvine
1775  Angeliki Ziaka            =  -0.31      346  |   -0.75 2252 |   +0.44 1169 |   -2.40 1715 |  UC Davis
1776  Alexandra Cummins         =  -0.31      302  |   +0.29 1314 |   -0.60 2202 |   +0.17 1490 |  UC San Diego
1777  Nalyce Dudley             =  -0.31      330  |   -1.50 2759 |   +1.19  590 |   -5.38 1995 |  Sacred Heart
1778  Jestiny Dixon             =  -0.31      230  |   -2.03 3007 |   +1.72  343 |  -29.28 3094 |  Southern U.
1779  Stephie Salumu            =  -0.32      278  |   -1.01 2446 |   +0.69  975 |  -13.17 2517 |  Northwestern St.
1780  Katelyn Field             =  -0.32      124  |   +0.11 1455 |   -0.43 2055 |   +3.59 1197 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Mary Copple               =  -0.32      116  |   -1.52 2769 |   +1.20  581 |   -7.15 2119 |  Canisius
1782  Eanae Dagons              =  -0.32      350  |   -0.61 2137 |   +0.29 1306 |   -4.71 1939 |  Indiana St.
1783  Quinn Eubank              =  -0.32      373  |   -0.53 2066 |   +0.20 1406 |   -8.72 2230 |  Belmont
1784  Rosa Smith                =  -0.32      280  |   -0.93 2390 |   +0.61 1039 |   +0.89 1422 |  UC San Diego
1785  Alayna Kraus              =  -0.33      204  |   -0.21 1761 |   -0.12 1751 |   +1.78 1339 |  San Diego St.
1786  Kat Righeimer             =  -0.33      164  |   +2.17  307 |   -2.50 3131 |   +1.49 1368 |  Northwestern
1787  Camryn Collins            =  -0.33      271  |   +0.32 1296 |   -0.64 2242 |   -0.28 1529 |  Northeastern
1788  Olivia Medford            =  -0.33      229  |   -0.50 2036 |   +0.17 1441 |   -6.05 2046 |  Tarleton St.
1789  Neso Anisiobi             =  -0.33      227  |   -0.05 1602 |   -0.28 1910 |  -13.61 2534 |  Little Rock
1790  Heidur Karlsdottir        =  -0.33      171  |   +0.27 1331 |   -0.60 2200 |  +10.75  683 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Cheyanne Kemp             =  -0.33      196  |   -0.01 1567 |   -0.32 1937 |   -1.75 1665 |  Central Ark.
1792  Emma Hart                 =  -0.33      210  |   -0.75 2246 |   +0.42 1190 |  -11.74 2441 |  Denver
1793  Angel Wilkinson           =  -0.33      224  |   -1.66 2838 |   +1.33  498 |  -13.22 2521 |  Grambling
1794  Anja Ekstrom              =  -0.33      169  |   +1.01  785 |   -1.34 2783 |   -8.03 2191 |  McNeese
1795  Zoe Shanahan              =  -0.33      156  |   -0.10 1646 |   -0.24 1871 |   +1.83 1336 |  Pepperdine
1796  Osadebamwen Igbinedion Om =  -0.34      270  |   -0.84 2326 |   +0.51 1115 |  -10.03 2309 |  Valparaiso
1797  Alanna Neale              =  -0.34      345  |   +0.52 1138 |   -0.86 2454 |   -0.31 1531 |  Seattle U
1798  Alli Carlson              =  -0.34      291  |   -1.66 2837 |   +1.32  504 |   -1.69 1659 |  Western Mich.
1799  Britiya Curtis            =  -0.34      296  |   -0.63 2151 |   +0.30 1301 |   -2.76 1749 |  Nicholls
1800  Ava Locklear              =  -0.34      328  |   -1.13 2542 |   +0.79  891 |   +3.78 1177 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Magda Freire              =  -0.34      206  |   +0.29 1316 |   -0.63 2231 |   -6.73 2090 |  Dartmouth
1802  Kayla Cleaveland          =  -0.34      413  |   -0.79 2277 |   +0.44 1168 |   -0.79 1579 |  Ga. Southern
1803  Malaya Jones              =  -0.34      385  |   -1.08 2506 |   +0.73  941 |   -2.55 1731 |  Louisiana
1804  Milee Smith               =  -0.35      222  |   -0.11 1661 |   -0.23 1869 |   +7.86  855 |  Dayton
1805  Madison Fitzgibbon        =  -0.35      293  |   +0.42 1211 |   -0.76 2355 |   -5.75 2021 |  Milwaukee
1806  Kali Barrett              =  -0.35      112  |   -1.24 2623 |   +0.89  806 |   +0.56 1455 |  Cincinnati
1807  Josie Agnew               =  -0.35      316  |   -0.95 2408 |   +0.60 1042 |   +2.57 1279 |  California Baptist
1808  Emilia Dannebauer         =  -0.35      118  |   -0.13 1684 |   -0.22 1856 |   +1.32 1380 |  UAB
1809  Kirsten Lewis-Williams    =  -0.35      373  |   -0.39 1948 |   +0.04 1582 |   +1.68 1350 |  Eastern Ky.
1810  Va'Nyah Otey              =  -0.35      224  |   -0.46 2005 |   +0.11 1506 |  -13.36 2526 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Nya Burns                 =  -0.36      299  |   -0.77 2267 |   +0.42 1192 |   +0.12 1495 |  UAB
1812  Madison Ohm               =  -0.36      355  |   -0.05 1604 |   -0.31 1930 |   -5.40 1996 |  Marist
1813  Yana Karamfilova          =  -0.36      193  |   -0.15 1706 |   -0.21 1848 |   -5.40 1997 |  Pacific
1814  Otaifo Esenabhalu         =  -0.36      237  |   -0.91 2369 |   +0.55 1087 |   +1.15 1396 |  North Texas
1815  Jade Clack                =  -0.36      296  |   -0.00 1553 |   -0.36 1974 |  +12.65  599 |  Tulsa
1816  Emily Bratton             =  -0.36      271  |   +0.06 1503 |   -0.42 2041 |   +2.28 1303 |  Marshall
1817  Drew Jordon               =  -0.36      166  |   -1.51 2764 |   +1.15  617 |   -6.73 2089 |  New Mexico
1818  Colleen Phiri             =  -0.36      344  |   -1.25 2627 |   +0.88  815 |   -5.12 1967 |  Holy Cross
1819  Amelia Hobson             =  -0.36      344  |   +0.77  948 |   -1.14 2666 |   -4.64 1929 |  FGCU
1820  Colleena Bryant           =  -0.37      186  |   +1.26  665 |   -1.63 2905 |   -6.66 2085 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Haley Walker              =  -0.37      138  |   +0.29 1310 |   -0.66 2255 |   +0.92 1418 |  Fla. Atlantic
1822  Clearia Peterson          =  -0.37      188  |   -0.63 2149 |   +0.26 1336 |   +0.04 1500 |  Austin Peay
1823  Sydney White              =  -0.37      261  |   -0.29 1847 |   -0.08 1717 |   -1.39 1630 |  Weber St.
1824  Destini Craig             =  -0.37      329  |   +0.65 1044 |   -1.02 2598 |   -5.07 1964 |  IU Indy
1825  LaReesha Cawthorn         =  -0.37      242  |   +0.20 1385 |   -0.57 2182 |   -4.44 1906 |  Tennessee Tech
1826  Lea Vukic                 =  -0.37      268  |   -1.26 2632 |   +0.88  817 |   +3.78 1176 |  Yale
1827  SaBreya Monsanto          =  -0.37      160  |   -1.25 2626 |   +0.87  822 |   -1.35 1626 |  ETSU
1828  Shirel Nahum              =  -0.37      272  |   +0.17 1396 |   -0.54 2158 |   +2.01 1322 |  UC Irvine
1829  Lianna Baxter             =  -0.37      165  |   -0.70 2207 |   +0.33 1273 |   -4.02 1860 |  Oakland
1830  Destiny Lewis             =  -0.37      112  |   -0.46 2004 |   +0.09 1537 |  -24.77 2996 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Lily Graves               =  -0.38      177  |   -1.02 2460 |   +0.65 1006 |   -8.14 2198 |  Southern Ind.
1832  Ebbony Wilson             =  -0.38      109  |   +0.12 1441 |   -0.50 2115 |   +9.21  769 |  UNCW
1833  Chloe Escanillas          =  -0.38      231  |   -0.04 1598 |   -0.34 1954 |   -4.57 1921 |  Marist
1834  Justine Mouyokolo         =  -0.38      176  |   -0.23 1779 |   -0.15 1784 |   +5.73 1015 |  New Mexico St.
1835  Naia Tanuvasa             =  -0.38      229  |   -0.61 2136 |   +0.23 1375 |   -0.38 1540 |  Utah Valley
1836  Precious Omoshola         =  -0.38      204  |   -0.46 2006 |   +0.08 1543 |   +2.07 1316 |  Fordham
1837  Izzy Adams                =  -0.39      320  |   -0.39 1946 |   +0.00 1616 |   +5.31 1054 |  Bryant
1838  Alex Pirog                =  -0.39      218  |   -0.97 2419 |   +0.58 1062 |   -5.78 2024 |  Northern Colo.
1839  Jada Leonard              =  -0.39      222  |   -0.69 2201 |   +0.30 1295 |   -4.65 1931 |  Youngstown St.
1840  Kaleigh Thompson          =  -0.39      194  |   +0.36 1265 |   -0.75 2339 |   +9.53  749 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Emma Pique                =  -0.39      176  |   -1.71 2873 |   +1.32  503 |  +10.66  687 |  Texas St.
1842  Evangelia Paulk           =  -0.39      128  |   +0.46 1179 |   -0.85 2446 |   +8.75  796 |  Iowa St.
1843  Noelle Anthon             =  -0.39      110  |   -0.54 2077 |   +0.15 1469 |   +7.21  888 |  Marquette
1844  Chloe Gannon              =  -0.39      245  |   +0.45 1188 |   -0.84 2435 |   -7.63 2159 |  Southern Ind.
1845  Kya Hurt                  =  -0.40      137  |   +0.69 1013 |   -1.09 2639 |   +6.76  932 |  UCF
1846  Elizabeth Abiara          =  -0.40      172  |   +0.44 1190 |   -0.84 2437 |   +3.34 1213 |  Sacramento St.
1847  Leyocha Marigney          =  -0.40      180  |   -1.08 2504 |   +0.68  984 |   -0.49 1547 |  Marshall
1848  Joniyah Bland-Fitzpatrick =  -0.40      306  |   +0.33 1283 |   -0.73 2317 |   -1.47 1635 |  Bowling Green
1849  Rachael Chilicki          =  -0.40      221  |   +0.03 1533 |   -0.43 2058 |  -19.27 2806 |  Mount St. Mary's
1850  Rayne Wright              =  -0.40      214  |   +1.13  729 |   -1.53 2869 |   +6.73  936 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Ny'Keria Flowers          =  -0.40      202  |   -0.82 2304 |   +0.42 1191 |   -9.88 2294 |  Alabama St.
1852  Ellery Minch              =  -0.41      127  |   +0.05 1512 |   -0.46 2085 |   -5.33 1987 |  Western Ky.
1853  Pahlyss Hokianga          =  -0.41      207  |   +0.42 1206 |   -0.84 2431 |   +3.49 1203 |  Portland
1854  Linda Amaning             =  -0.42      173  |   -0.74 2242 |   +0.33 1275 |   -4.13 1869 |  Central Ark.
1855  Aiyanna Perkins           =  -0.42      317  |   -1.04 2475 |   +0.62 1031 |   -0.40 1543 |  Massachusetts
1856  Catherine Gilwee          =  -0.42      347  |   +1.51  539 |   -1.93 3007 |   +0.45 1463 |  Vermont
1857  McKenna Johnson           =  -0.42      125  |   -1.33 2671 |   +0.91  792 |   -4.33 1891 |  North Dakota St.
1858  Celena Grant              =  -0.43      248  |   +0.14 1422 |   -0.57 2178 |   -7.43 2138 |  Canisius
1859  Delainey Miller           =  -0.43      304  |   +0.07 1489 |   -0.50 2114 |   -2.37 1712 |  Santa Clara
1860  Kamryn Corporan           =  -0.43      315  |   +0.38 1241 |   -0.81 2402 |   -5.34 1989 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Janyah Bohanon            =  -0.43      376  |   +0.40 1229 |   -0.82 2419 |  -14.44 2575 |  Eastern Ill.
1862  Jenna Twedt               =  -0.43      264  |   +0.75  958 |   -1.18 2698 |  -11.09 2398 |  UNI
1863  Sienna Papanastasiou-Thom =  -0.43      279  |   +0.87  889 |   -1.30 2765 |   -0.00 1507 |  Vermont
1864  Katarina Knezevic         =  -0.44      113  |   -0.16 1718 |   -0.27 1903 |   +6.55  950 |  VCU
1865  Avery Mier                =  -0.44      114  |   -1.12 2540 |   +0.69  976 |   -5.11 1966 |  Central Ark.
1866  Chelsy Singleton          =  -0.44      215  |   -0.58 2107 |   +0.15 1471 |  -11.22 2407 |  A&M-Corpus Christi
1867  Eva DeChent               =  -0.45      358  |   -0.13 1691 |   -0.31 1935 |   +2.44 1288 |  San Diego St.
1868  Paris Lauro               =  -0.45      148  |   +0.70 1007 |   -1.14 2669 |   -2.44 1718 |  Weber St.
1869  Logan Luebbers Palmer     =  -0.45      237  |   -0.19 1752 |   -0.26 1890 |   -8.74 2231 |  Radford
1870  Grace Sundback            =  -0.45      176  |   -0.61 2128 |   +0.16 1458 |   +1.02 1409 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Kylie Marshall            =  -0.45      210  |   -1.11 2532 |   +0.66  997 |   +5.36 1049 |  Southern Miss.
1872  Aoibhe Gormley            =  -0.45      146  |   +0.05 1511 |   -0.50 2117 |   -4.19 1878 |  Boston U.
1873  Kayte-Madison Bjornstad   =  -0.45      271  |   +0.09 1471 |   -0.55 2161 |   -8.22 2204 |  Samford
1874  Skyla Tuthill             =  -0.45      360  |   -0.30 1861 |   -0.15 1782 |   -3.20 1792 |  Fla. Atlantic
1875  Ongolea Afu               =  -0.45      218  |   +1.00  793 |   -1.45 2834 |   +0.02 1504 |  West Ga.
1876  Morgan Borgstadt          =  -0.46      266  |   -2.19 3056 |   +1.74  333 |   -4.36 1896 |  UIW
1877  Kinley Paterson           =  -0.46      186  |   +0.32 1293 |   -0.78 2366 |   +1.18 1394 |  USC Upstate
1878  Hannah Coons              =  -0.46      210  |   +0.59 1090 |   -1.05 2613 |  -10.84 2368 |  Oral Roberts
1879  Ofek Talker               =  -0.46      129  |   +0.33 1286 |   -0.79 2382 |   +5.63 1021 |  DePaul
1880  Laura Hauge               =  -0.46      233  |   +0.11 1453 |   -0.57 2187 |   -3.31 1800 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Joya Crawford             =  -0.46      276  |   +0.38 1239 |   -0.85 2441 |   +1.87 1329 |  Cincinnati
1882  Avery Gordon              =  -0.47      215  |   +0.01 1548 |   -0.47 2094 |   +4.12 1148 |  Purdue
1883  Skylar Durley             =  -0.47      250  |   +0.03 1538 |   -0.50 2112 |  -13.46 2529 |  Penn St.
1884  Stacy Chovino             =  -0.47      291  |   -0.38 1934 |   -0.09 1730 |   +5.63 1023 |  New Mexico St.
1885  Merceius Mili             =  -0.47      105  |   -0.10 1647 |   -0.38 1996 |  -16.60 2685 |  Wyoming
1886  Grecia Ferrer Leal        =  -0.48      377  |   -2.23 3064 |   +1.76  323 |   +1.70 1347 |  FIU
1887  Taliah Lee                =  -0.48      226  |   -0.02 1568 |   -0.46 2087 |  -10.62 2353 |  Lipscomb
1888  Alaina Dadzie             =  -0.48      122  |   +0.76  953 |   -1.24 2733 |   -2.62 1739 |  Bucknell
1889  Madison Hurta             =  -0.48      148  |   +0.73  978 |   -1.21 2713 |   -4.86 1946 |  Houston Christian
1890  Aubree Hupp               =  -0.48      318  |   -0.00 1555 |   -0.48 2098 |   -5.53 2004 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Karris Allen              =  -0.48      347  |   +0.52 1136 |   -1.00 2576 |  -14.09 2558 |  Southeast Mo. St.
1892  Naomi Benson              =  -0.48      136  |   -0.44 1991 |   -0.04 1663 |   +2.39 1295 |  Cincinnati
1893  Trinity Massenberg        =  -0.48      219  |   -0.11 1664 |   -0.37 1985 |   +1.86 1334 |  George Mason
1894  Emilie Brzoňová           =  -0.48      144  |   -0.32 1879 |   -0.16 1793 |   +0.04 1501 |  Virginia
1895  Mason Quinn               =  -0.49      301  |   +0.58 1093 |   -1.07 2625 |   +1.20 1391 |  Boise St.
1896  Gianna Angiolet           =  -0.49      284  |   -0.12 1672 |   -0.37 1986 |  -12.42 2477 |  UTRGV
1897  Anaya Harris              =  -0.49      168  |   +0.08 1486 |   -0.57 2177 |   -2.69 1747 |  Marshall
1898  Unique Horton             =  -0.49      312  |   -0.38 1940 |   -0.10 1738 |   -2.86 1762 |  Ga. Southern
1899  Makayla Johnson           =  -0.49      249  |   -1.40 2713 |   +0.91  787 |   +1.28 1382 |  George Mason
1900  Olivia Tredrea            =  -0.50      179  |   -0.29 1852 |   -0.20 1841 |   -2.30 1707 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Aina Grane Torres         =  -0.50      196  |   -1.13 2545 |   +0.63 1024 |   -6.58 2081 |  Boston U.
1902  Maria Sánchez Pitarch     =  -0.50      336  |   +0.04 1528 |   -0.54 2151 |   -6.38 2066 |  Canisius
1903  Inés Sotelo Míguez        =  -0.50      439  |   -0.26 1813 |   -0.24 1872 |   -7.84 2178 |  Stanford
1904  Mia Gaines                =  -0.51      138  |   -0.88 2351 |   +0.37 1235 |   +0.84 1425 |  Southern Ill.
1905  Peyton Hill               =  -0.51      381  |   +0.80  940 |   -1.30 2767 |  -10.85 2369 |  Eastern Mich.
1906  Shaneka Campbell          =  -0.51      116  |   +0.61 1068 |   -1.12 2659 |   +2.44 1289 |  Richmond
1907  Maya Chocano              =  -0.51      163  |   -0.64 2155 |   +0.13 1489 |   -2.24 1702 |  Arkansas St.
1908  Karis Finley              =  -0.52      215  |   -0.79 2275 |   +0.27 1327 |   -3.10 1778 |  Drake
1909  Jalei Pillow              =  -0.52      322  |   +1.34  623 |   -1.86 2989 |   -5.72 2019 |  FGCU
1910  Ruth Banjoko              =  -0.52      234  |   +0.18 1394 |   -0.70 2289 |  -13.06 2514 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Emerald Parker            =  -0.53      330  |   -0.96 2415 |   +0.44 1174 |   +7.20  889 |  Texas A&M
1912  N'Kiyah Burge             =  -0.53      163  |   +0.04 1519 |   -0.57 2179 |   -4.69 1936 |  UIW
1913  Amelia Raidaveta          =  -0.53      104  |   -0.23 1772 |   -0.30 1927 |   -6.23 2058 |  Nevada
1914  Gracyn Gilliard           =  -0.53      162  |   -0.30 1860 |   -0.23 1864 |  -16.08 2656 |  Stanford
1915  Camille Wiley             =  -0.53      118  |   -0.96 2412 |   +0.43 1180 |  -24.16 2978 |  LIU
1916  Summah Hanson             =  -0.53      195  |   -1.06 2489 |   +0.53 1101 |   +1.54 1365 |  UC Irvine
1917  Mary Gibbons              =  -0.53      311  |   -0.42 1975 |   -0.11 1742 |  -10.08 2315 |  Navy
1918  Anna Stromberg            =  -0.53      195  |   -0.28 1839 |   -0.25 1886 |   -9.82 2290 |  NIU
1919  Kendall Barnes            =  -0.54      130  |   -0.36 1911 |   -0.18 1820 |   -6.51 2076 |  Milwaukee
1920  Taylor Derkack            =  -0.54      172  |   -0.09 1641 |   -0.45 2072 |   -1.70 1660 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Ella Wickstrom            =  -0.54      238  |   -0.36 1922 |   -0.17 1815 |   -7.88 2179 |  Buffalo
1922  Jasmine Davis             =  -0.54      301  |   -0.40 1960 |   -0.14 1772 |  -13.93 2551 |  Ark.-Pine Bluff
1923  Maeva Fotsa               =  -0.54      126  |   -0.33 1882 |   -0.22 1854 |   -7.63 2160 |  Robert Morris
1924  Lorena Awou               =  -0.54      128  |   +0.03 1537 |   -0.57 2184 |  +19.02  371 |  Baylor
1925  Bolanle Yussuf            =  -0.55      109  |   -0.92 2376 |   +0.38 1230 |  +11.14  659 |  BYU
1926  Brynn Smith               =  -0.55      153  |   +0.13 1435 |   -0.67 2270 |   +5.48 1038 |  Portland
1927  Taryn Campbell            =  -0.55      288  |   +0.50 1153 |   -1.05 2612 |  -12.88 2504 |  Central Conn. St.
1928  Raven Sims                =  -0.55      233  |   +1.17  709 |   -1.73 2939 |  -13.42 2528 |  UT Martin
1929  Grace Koepke              =  -0.55      170  |   -0.73 2231 |   +0.18 1439 |  -11.56 2428 |  American
1930  Olivia McGhee             =  -0.55      189  |   -0.47 2015 |   -0.08 1715 |   +4.10 1149 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Kate Schat                =  -0.56      228  |   +0.33 1288 |   -0.88 2481 |   -2.99 1770 |  Santa Clara
1932  Brooke Murrell            =  -0.56      298  |   -0.47 2009 |   -0.09 1728 |   -9.97 2301 |  Denver
1933  Grace Carstensen          =  -0.56      122  |   -1.49 2756 |   +0.93  765 |   -8.02 2187 |  Fla. Atlantic
1934  Avery Cooper              =  -0.56      124  |   +0.21 1374 |   -0.77 2359 |   -5.58 2007 |  Creighton
1935  Keelie O'Hollaren         =  -0.56      383  |   -0.52 2055 |   -0.04 1666 |   -0.58 1558 |  Air Force
1936  Abbey Vallance            =  -0.56      193  |   -2.34 3088 |   +1.78  317 |   -4.47 1911 |  St. Thomas (MN)
1937  Tessa Towers              =  -0.56      291  |   +0.36 1264 |   -0.92 2511 |   -6.82 2097 |  Ball St.
1938  Hope Counts               =  -0.56      256  |   -0.03 1585 |   -0.54 2149 |  -10.95 2383 |  Lipscomb
1939  Laura Molnárová           =  -0.56      121  |   +0.20 1383 |   -0.76 2357 |  -18.65 2774 |  LIU
1940  Inieye Oruh               =  -0.56      180  |   -1.53 2773 |   +0.97  743 |   +0.30 1478 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Maiesha Washington        =  -0.57      216  |   -1.79 2914 |   +1.22  567 |   +0.19 1489 |  Missouri St.
1942  Destinee Salgado          =  -0.57      142  |   +0.09 1482 |   -0.65 2251 |   -1.75 1664 |  Charlotte
1943  Diamond Hunter            =  -0.57      114  |   -1.21 2603 |   +0.64 1014 |  -31.55 3121 |  Southern U.
1944  Ashley Garner             =  -0.57      277  |   -0.48 2025 |   -0.09 1724 |   -0.11 1510 |  UAB
1945  Nevaeh Scott              =  -0.57      361  |   -0.27 1823 |   -0.30 1922 |   -8.98 2243 |  ULM
1946  Malvina Haziri            =  -0.57      237  |   -0.28 1841 |   -0.29 1917 |   -5.99 2036 |  Washington St.
1947  Akilah Shelton            =  -0.58      281  |   -1.47 2740 |   +0.89  809 |   -2.61 1738 |  Bethune-Cookman
1948  Crystal Hardy             =  -0.58      121  |   -1.31 2656 |   +0.73  946 |   -8.96 2239 |  N.C. A&T
1949  Promise Njoku             =  -0.58      154  |   -1.63 2813 |   +1.05  682 |   +5.56 1030 |  UNCW
1950  Mallory McQuietor         =  -0.59      286  |   +0.42 1212 |   -1.00 2574 |   -9.84 2292 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Erin Sellers              =  -0.59      158  |   -0.40 1958 |   -0.18 1826 |   -4.67 1934 |  Seattle U
1952  NiYonna Asbelle           =  -0.59      351  |   -0.53 2063 |   -0.06 1695 |  -13.62 2535 |  UNC Asheville
1953  Shaena Brew               =  -0.59      323  |   +0.55 1118 |   -1.14 2670 |   -9.86 2293 |  Akron
1954  Sydnie Rodriguez          =  -0.59      306  |   -0.23 1775 |   -0.37 1982 |   -7.63 2156 |  San Jose St.
1955  Indya Davis               =  -0.59      276  |   -1.18 2577 |   +0.59 1054 |  -19.58 2821 |  Central Mich.
1956  Zaniyah Williams          =  -0.59      107  |   -0.38 1936 |   -0.21 1851 |   -1.97 1681 |  Auburn
1957  Kyraha Parnell            =  -0.60      138  |   -0.05 1601 |   -0.55 2165 |   +4.36 1129 |  Furman
1958  SAMIAH.PUCKETT            =  -0.60      100  |   -0.44 1983 |   -0.16 1800 |  -10.67 2355 |  South Carolina St.
1959  Liv Collins               =  -0.60      124  |   -0.41 1963 |   -0.19 1832 |  -17.04 2708 |  Portland St.
1960  Taylah Murtagh            =  -0.60      255  |   -0.82 2309 |   +0.22 1385 |   -7.38 2134 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Ashlynn Chlarson          =  -0.60      166  |   -0.48 2018 |   -0.13 1760 |   +1.22 1388 |  Grand Canyon
1962  Juju Leroux               =  -0.61      322  |   -0.24 1788 |   -0.37 1987 |   -3.23 1795 |  Fla. Atlantic
1963  Chloe Vasquez             =  -0.61      409  |   -0.71 2217 |   +0.10 1514 |   +0.47 1461 |  Iona
1964  Grace Foster              =  -0.61      261  |   +0.10 1464 |   -0.71 2295 |   +1.85 1335 |  Boise St.
1965  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.30 1858 |   -0.31 1933 |   +7.83  856 |  Idaho
1966  MG Talle                  =  -0.61      332  |   -0.39 1945 |   -0.23 1860 |   +4.49 1121 |  Dayton
1967  Nina Horvath              =  -0.61      156  |   -1.03 2466 |   +0.41 1196 |   -4.63 1927 |  East Texas A&M
1968  Sophie Lentfer            =  -0.61      236  |   -0.88 2352 |   +0.27 1330 |   -3.32 1802 |  UC Davis
1969  Rachel Kaus               =  -0.61      295  |   -0.23 1777 |   -0.39 2000 |   -6.47 2071 |  Cornell
1970  Breaunna Ward             =  -0.62      156  |   -1.34 2676 |   +0.72  949 |   -1.19 1615 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Zanai Barnett-Gay         =  -0.62      333  |   -0.16 1717 |   -0.46 2084 |   -5.95 2033 |  Navy
1972  A'Maya Holton             =  -0.62      252  |   -0.24 1786 |   -0.39 2003 |   -6.55 2080 |  UIW
1973  Amaya Williams            =  -0.62      187  |   -0.06 1614 |   -0.56 2174 |   -2.78 1751 |  UT Arlington
1974  Harisa Mehmedovic         =  -0.63       99  |   -1.00 2436 |   +0.37 1237 |  -16.16 2664 |  UC Riverside
1975  Brianna Byars             =  -0.63      540  |   +0.25 1344 |   -0.88 2480 |   +1.75 1341 |  Georgetown
1976  Aiyanna Culver            =  -0.63      119  |   +0.33 1282 |   -0.96 2540 |   -7.42 2137 |  ULM
1977  Jade Rucker               =  -0.63      237  |   -1.75 2898 |   +1.12  636 |   +0.25 1482 |  Austin Peay
1978  Stephany Goncalves        =  -0.63      221  |   -0.68 2186 |   +0.04 1580 |   -6.49 2074 |  Tarleton St.
1979  Carla Viegas              =  -0.63      403  |   +0.22 1358 |   -0.86 2457 |   +1.69 1349 |  Duquesne
1980  Katka Sediva              =  -0.64      147  |   -0.69 2199 |   +0.05 1572 |   +2.08 1315 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Nia Chima                 =  -0.64      286  |   -0.68 2191 |   +0.04 1586 |   -0.72 1569 |  UMass Lowell
1982  Lola Bond                 =  -0.65      104  |   +0.07 1494 |   -0.72 2299 |   -4.23 1883 |  Western Ky.
1983  Kennedy Hall              =  -0.65      146  |   -0.00 1556 |   -0.65 2245 |   -3.93 1852 |  Hampton
1984  Aina Perez Mesquida       =  -0.65      245  |   -0.98 2425 |   +0.33 1271 |   +0.31 1477 |  Rider
1985  Jada Mills                =  -0.65      156  |   -0.91 2368 |   +0.26 1344 |  -16.58 2681 |  Saint Peter's
1986  Gwendlyn McGrew           =  -0.65      309  |   +0.55 1119 |   -1.21 2709 |   -3.44 1813 |  UIW
1987  MADDIE.LEACH              =  -0.66      198  |   -0.13 1685 |   -0.53 2143 |   +6.74  935 |  James Madison
1988  Yves Cox                  =  -0.66      152  |   -0.24 1792 |   -0.41 2034 |   -9.06 2251 |  N.C. A&T
1989  Madison Williams          =  -0.66      193  |   +0.43 1203 |   -1.08 2632 |   -4.69 1937 |  UIW
1990  Fatima Ibrahim            =  -0.66      143  |   +0.21 1379 |   -0.86 2461 |   +4.90 1092 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sidney Quinn              =  -0.66      104  |   -0.50 2032 |   -0.16 1801 |  -10.95 2380 |  Navy
1992  Preslee Hartsock          =  -0.67      292  |   -0.14 1695 |   -0.53 2147 |  -11.04 2393 |  Oral Roberts
1993  Hayden Hearst             =  -0.68      126  |   +0.29 1312 |   -0.97 2546 |  +10.75  682 |  Texas St.
1994  Liv Yergensen             =  -0.68      221  |   -1.49 2754 |   +0.81  872 |   -4.07 1863 |  Pacific
1995  Fernanda Ovalle           =  -0.68      347  |   -0.26 1810 |   -0.42 2042 |  -10.60 2351 |  Eastern Mich.
1996  Jelena Savic              =  -0.68      214  |   -0.92 2373 |   +0.24 1369 |   +3.08 1233 |  Sacramento St.
1997  MD Ntambue                =  -0.69      409  |   -1.41 2720 |   +0.72  947 |   -8.43 2214 |  Loyola Chicago
1998  Delaney Arredondo         =  -0.69      165  |   -0.96 2414 |   +0.27 1324 |   -7.48 2141 |  Nevada
1999  Denver Carlton            =  -0.69      210  |   -0.59 2116 |   -0.10 1732 |   +0.66 1448 |  William & Mary
2000  Marley Long               =  -0.69      183  |   -0.33 1887 |   -0.36 1979 |   -1.12 1607 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Silvia Gonzalez           =  -0.69      333  |   -0.07 1618 |   -0.63 2229 |   -0.90 1591 |  Cleveland St.
2002  Amaya Harris              =  -0.69      354  |   -0.53 2061 |   -0.17 1804 |  -15.61 2639 |  N.C. Central
2003  Mia Gestosani             =  -0.69      337  |   -1.41 2722 |   +0.72  952 |   +3.60 1194 |  NJIT
2004  Anja Djukic               =  -0.69      265  |   -0.68 2187 |   -0.02 1643 |   -5.58 2006 |  Coastal Carolina
2005  Kenleigh Woods            =  -0.70      310  |   -0.66 2175 |   -0.04 1664 |   -0.76 1573 |  Eastern Ky.
2006  Sierra Carson             =  -0.70      170  |   -1.19 2586 |   +0.49 1128 |   -1.37 1628 |  Dartmouth
2007  Cristina Jones            =  -0.70      390  |   +0.52 1137 |   -1.22 2719 |   -0.52 1550 |  Seattle U
2008  Idaysia Mercer            =  -0.70      226  |   -0.47 2008 |   -0.24 1870 |   -6.28 2061 |  Longwood
2009  Ava Marr                  =  -0.70      295  |   +0.04 1523 |   -0.74 2334 |   +9.95  722 |  Fresno St.
2010  Chloe Chard Peloquin      =  -0.71      142  |   -0.61 2134 |   -0.10 1733 |  -19.83 2834 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Ryiah Wilson              =  -0.72      199  |   -1.57 2789 |   +0.85  838 |   -8.00 2185 |  Winthrop
2012  MELONEY.THAMES            =  -0.72      324  |   -0.32 1874 |   -0.40 2022 |   +3.63 1192 |  Southern Miss.
2013  Kam'Ren Rhodes            =  -0.72      144  |   +0.23 1355 |   -0.95 2531 |  -11.00 2391 |  Akron
2014  Brooklin Dailey           =  -0.72      347  |   -0.68 2192 |   -0.04 1671 |   -3.26 1796 |  Drake
2015  Mylea Monahan             =  -0.73      377  |   -1.00 2433 |   +0.27 1328 |   -3.69 1829 |  Drake
2016  Mya Zaccagnini            =  -0.73      203  |   +0.66 1035 |   -1.39 2804 |   -5.05 1962 |  Iona
2017  Micaela Carter            =  -0.73      422  |   +0.48 1165 |   -1.21 2714 |   -8.50 2218 |  Kansas City
2018  Grace O'Gara              =  -0.73      422  |   +0.53 1132 |   -1.26 2746 |   -0.12 1512 |  West Ga.
2019  Saniya Jackson            =  -0.73      340  |   +1.43  576 |   -2.17 3064 |   -8.05 2194 |  Troy
2020  D'Asia Thomas-Harris      =  -0.73      257  |   -0.91 2367 |   +0.17 1444 |   +6.27  973 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Anika Hyland              =  -0.74      158  |   -1.11 2533 |   +0.37 1234 |   -8.01 2186 |  SFA
2022  Milagros Morell           =  -0.74      243  |   +0.07 1492 |   -0.81 2398 |  -10.89 2374 |  Oakland
2023  Maeve McErlane            =  -0.74      111  |   -0.99 2432 |   +0.26 1342 |   +5.81 1009 |  Colorado
2024  Yaiza Paredes Diaz        =  -0.74      152  |   -1.11 2537 |   +0.37 1233 |   +3.58 1198 |  Southern Ill.
2025  Amaya Lacy                =  -0.74      103  |   -0.80 2289 |   +0.06 1562 |   -5.37 1992 |  Wichita St.
2026  Mirembe Twehamye Montanan =  -0.74      303  |   +0.75  969 |   -1.49 2852 |  -14.36 2570 |  Utah St.
2027  Keandra Koorits           =  -0.74      201  |   +0.06 1495 |   -0.81 2399 |   +0.58 1453 |  Pepperdine
2028  Miya Giles-Jones          =  -0.75      215  |   -0.71 2213 |   -0.04 1661 |  -13.71 2541 |  Florida A&M
2029  Layla Gold                =  -0.75      258  |   -0.78 2272 |   +0.03 1590 |  -12.78 2500 |  Oakland
2030  Jocelyn Tate              =  -0.75      222  |   -1.04 2471 |   +0.29 1310 |  -29.75 3102 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aniya Hubbard             =  -0.75      364  |   -0.12 1675 |   -0.63 2232 |   -7.24 2124 |  Troy
2032  Mahaila Harrison          =  -0.75      360  |   -0.08 1632 |   -0.67 2268 |   -7.60 2154 |  Nevada
2033  Audrey Shindelar          =  -0.75      263  |   +0.52 1141 |   -1.27 2751 |   -5.17 1971 |  South Dakota St.
2034  Callie Levin              =  -0.76      348  |   +0.90  853 |   -1.65 2912 |  -10.80 2359 |  UNI
2035  Leyla Minor               =  -0.76      253  |   -0.57 2098 |   -0.19 1830 |   -4.56 1920 |  UNC Greensboro
2036  Da'Brya Clark             =  -0.76      235  |   -0.73 2230 |   -0.03 1660 |   -2.47 1724 |  Charlotte
2037  Denver Anderson           =  -0.76      271  |   -0.59 2111 |   -0.18 1818 |   -5.02 1957 |  Southern Utah
2038  Gabriella Morales         =  -0.77      120  |   -0.36 1910 |   -0.41 2030 |  -10.35 2340 |  Jacksonville St.
2039  Antil Snoddy              =  -0.77      198  |   +0.08 1488 |   -0.84 2439 |   +1.56 1363 |  Missouri St.
2040  Tiarna Chambers-Desmond   =  -0.77      159  |   -0.71 2218 |   -0.06 1689 |   -5.34 1990 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Cire Worley               =  -0.77      390  |   -0.66 2176 |   -0.11 1743 |  -16.12 2659 |  Norfolk St.
2042  Maxine Sutisna            =  -0.77      126  |   -0.07 1626 |   -0.70 2286 |   -4.72 1940 |  Cal St. Fullerton
2043  Chanel Ndi                =  -0.77      133  |   -0.42 1972 |   -0.36 1970 |   -9.08 2253 |  Col. of Charleston
2044  Braylee Winfrey           =  -0.78      301  |   +0.05 1513 |   -0.83 2421 |   -6.13 2051 |  SFA
2045  Elizaveta Filchagina      =  -0.78      120  |   -0.33 1883 |   -0.45 2074 |   -9.33 2268 |  Washington St.
2046  Amiyah Donaldson          =  -0.78      161  |   -1.79 2912 |   +1.00  714 |   -3.98 1858 |  Hampton
2047  Ava Thomas                =  -0.78      244  |   +0.09 1476 |   -0.87 2472 |   -7.28 2128 |  Quinnipiac
2048  Laila Tull                =  -0.78      177  |   -0.82 2303 |   +0.04 1588 |  -17.34 2720 |  Gardner-Webb
2049  Cristina Sánchez Cerqueir =  -0.79      261  |   -1.93 2966 |   +1.14  621 |   -9.92 2298 |  San Jose St.
2050  Mallory Heise             =  -0.79      105  |   -1.95 2972 |   +1.16  606 |   -4.65 1930 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Xai Whitfield             =  -0.79      325  |   -0.25 1801 |   -0.53 2146 |   -2.95 1768 |  Middle Tenn.
2052  Jordyn Dyer               =  -0.79      298  |   -0.39 1943 |   -0.40 2018 |   -4.47 1912 |  Pacific
2053  Denika Lightbourne        =  -0.79      342  |   -0.02 1573 |   -0.77 2365 |   -5.29 1985 |  FGCU
2054  Mearah Whitehead          =  -0.79      343  |   +0.37 1256 |   -1.16 2680 |   -9.09 2255 |  Wofford
2055  Maddie Fitzpatrick        =  -0.80      414  |   -0.68 2193 |   -0.11 1746 |   -8.93 2238 |  Maine
2056  Ineivi Plata              =  -0.80      209  |   -0.26 1811 |   -0.54 2153 |  -17.69 2730 |  Saint Peter's
2057  Mia Davis                 =  -0.80      300  |   +0.36 1260 |   -1.16 2681 |   -8.14 2199 |  Old Dominion
2058  Jenna Hopp                =  -0.80      197  |   -0.29 1850 |   -0.51 2129 |   -0.67 1567 |  South Dakota
2059  Madison Austin            =  -0.81      146  |   +0.18 1390 |   -0.99 2565 |   +2.46 1286 |  Illinois St.
2060  Sa'lah Hemingway          =  -0.81      281  |   +0.03 1530 |   -0.84 2436 |   -5.30 1986 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Kenaya Klintman           =  -0.81      353  |   -0.51 2045 |   -0.30 1926 |  -12.82 2502 |  Georgia St.
2062  Jorynn Ross               =  -0.81      141  |   -0.42 1973 |   -0.39 2006 |   +2.66 1271 |  Houston
2063  Camille Nesmith           =  -0.81      162  |   -1.10 2526 |   +0.29 1305 |   +4.73 1105 |  SMU
2064  Karma Wynn                =  -0.82      236  |   -0.43 1980 |   -0.39 2002 |  -12.41 2476 |  Northwestern St.
2065  Drew Alexander            =  -0.82      113  |   -0.15 1705 |   -0.67 2266 |  -12.74 2497 |  N.C. A&T
2066  Zeynep Ozel               =  -0.83      350  |   -0.25 1796 |   -0.58 2189 |   -3.88 1847 |  Dartmouth
2067  Tyja Beans                =  -0.83      149  |   +0.12 1450 |   -0.95 2529 |   -9.21 2259 |  Col. of Charleston
2068  Eunicia Salgado           =  -0.83      358  |   -0.12 1673 |   -0.71 2296 |   +1.15 1397 |  Boston College
2069  Dylan Philip              =  -0.84      149  |   -0.89 2358 |   +0.06 1567 |   -7.55 2147 |  Montana St.
2070  Kennedi Alexander         =  -0.84      293  |   +0.07 1491 |   -0.91 2507 |   -5.02 1959 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Sophia Pearl              =  -0.84      365  |   +0.17 1403 |   -1.01 2581 |   +5.58 1027 |  Furman
2072  Parris Parham             =  -0.84      365  |   -0.83 2313 |   -0.02 1642 |   -0.15 1513 |  West Ga.
2073  Janna Vogelaar            =  -0.85      310  |   -0.28 1828 |   -0.57 2180 |   -6.04 2044 |  Col. of Charleston
2074  Lori Zlatoper             =  -0.85      102  |   -1.18 2582 |   +0.34 1266 |  -16.77 2691 |  A&M-Corpus Christi
2075  Autumn McCall             =  -0.85      224  |   -0.85 2330 |   -0.00 1627 |   -5.16 1970 |  St. Thomas (MN)
2076  ReRe Jennings             =  -0.85      104  |   -0.07 1619 |   -0.79 2379 |   -7.43 2139 |  Ohio
2077  Shakirah Edwards          =  -0.86      302  |   -1.11 2528 |   +0.25 1356 |   -8.06 2195 |  Troy
2078  Finley van Bree           =  -0.86      168  |   -0.83 2319 |   -0.03 1651 |   +0.45 1464 |  Western Caro.
2079  Carla Ramirez             =  -0.86      374  |   -1.30 2652 |   +0.45 1166 |  -10.01 2306 |  New Haven
2080  Kourtney Grossman         =  -0.86      283  |   -0.80 2291 |   -0.06 1693 |   +4.62 1109 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Valencia Fontenelle-Posso =  -0.86      252  |   -0.60 2123 |   -0.26 1897 |  -13.56 2531 |  McNeese
2082  Christina Liggio          =  -0.86      168  |   -1.13 2544 |   +0.26 1338 |   -8.28 2205 |  Navy
2083  Ari Turla                 =  -0.87      104  |   +0.09 1475 |   -0.96 2543 |  -11.12 2400 |  FGCU
2084  Faith Carson              =  -0.87      100  |   -0.83 2321 |   -0.04 1667 |   -6.53 2078 |  UT Arlington
2085  Aidan Langley             =  -0.88      244  |   -0.80 2287 |   -0.08 1723 |   -7.37 2133 |  Loyola Maryland
2086  Abigail Holtman           =  -0.88      320  |   -0.82 2305 |   -0.06 1696 |   -0.81 1581 |  Mercer
2087  Somah Kamara              =  -0.88      385  |   -0.48 2017 |   -0.40 2024 |  -13.39 2527 |  Tennessee St.
2088  Anaya Karriem             =  -0.88      184  |   -0.76 2261 |   -0.12 1755 |   -9.55 2279 |  N.C. A&T
2089  Mame Kane                 =  -0.89      162  |   -1.10 2517 |   +0.21 1397 |  -28.24 3081 |  Texas Southern
2090  Carol Silva               =  -0.89      298  |   -0.35 1908 |   -0.53 2148 |   -2.32 1711 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kyra Perkins              =  -0.89      268  |   +0.34 1278 |   -1.23 2723 |   -1.52 1641 |  Ga. Southern
2092  Sa'Mahn Johnson           =  -0.89      295  |   -0.10 1648 |   -0.79 2385 |   -8.74 2232 |  NIU
2093  Amani Williams            =  -0.89      118  |   -1.02 2456 |   +0.13 1491 |  -14.14 2562 |  ULM
2094  Alex Brown                =  -0.89      160  |   -1.10 2523 |   +0.21 1399 |   -2.11 1694 |  Stony Brook
2095  Gabby Scott               =  -0.89      125  |   +0.40 1226 |   -1.29 2761 |   -4.45 1907 |  UMBC
2096  Johlana Tatum             =  -0.89      166  |   -1.32 2666 |   +0.42 1184 |  -20.16 2845 |  Grambling
2097  Cristina Osazuwa          =  -0.89      174  |   -0.66 2171 |   -0.24 1874 |   +4.96 1089 |  Kansas St.
2098  Trinity Vance             =  -0.89      271  |   +0.26 1332 |   -1.16 2679 |   -6.19 2056 |  Old Dominion
2099  Monajah Ford              =  -0.89      433  |   -1.75 2895 |   +0.85  836 |   -6.91 2101 |  South Carolina St.
2100  Jamiria Jones             =  -0.89      314  |   -1.08 2509 |   +0.19 1425 |   -1.93 1676 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Nikola Zdenkova           =  -0.90      129  |   -0.17 1721 |   -0.73 2318 |  -16.96 2703 |  Saint Peter's
2102  Rania Curry               =  -0.90      161  |   -0.53 2065 |   -0.37 1993 |   -9.78 2289 |  N.C. A&T
2103  Carolina Williams         =  -0.90      268  |   -1.19 2590 |   +0.29 1307 |   +2.88 1246 |  New Hampshire
2104  April Edwards             =  -0.90      222  |   -0.57 2100 |   -0.33 1948 |   -4.43 1903 |  Howard
2105  Mariyah Brown             =  -0.90      120  |   -0.07 1622 |   -0.83 2428 |  -17.03 2707 |  Jacksonville
2106  Mya Hamilton              =  -0.90      193  |   -0.30 1855 |   -0.61 2212 |   -7.58 2151 |  Winthrop
2107  Skyler Walker             =  -0.91      191  |   -1.14 2555 |   +0.23 1373 |  -20.12 2842 |  Stonehill
2108  Nuria Ausaverri           =  -0.91      114  |   -0.32 1878 |   -0.59 2191 |   -0.27 1527 |  Boston College
2109  Daria Shishkina           =  -0.91      379  |   -0.75 2244 |   -0.16 1796 |   -4.18 1875 |  UAlbany
2110  Emilie Beggs              =  -0.92       99  |   +0.43 1199 |   -1.35 2785 |   +0.41 1469 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Gianna Nichols            =  -0.92      360  |   +0.10 1461 |   -1.02 2594 |  -14.68 2598 |  Le Moyne
2112  Ava Markowski             =  -0.92      283  |   -0.05 1605 |   -0.87 2466 |  -11.80 2445 |  Omaha
2113  Zoe Richardson            =  -0.92      148  |   -1.66 2836 |   +0.73  938 |   -3.64 1826 |  USC Upstate
2114  Esther Kursite            =  -0.92      217  |   -0.90 2363 |   -0.02 1648 |  -14.50 2580 |  South Alabama
2115  Emma Bryant               =  -0.92      118  |   -2.07 3018 |   +1.15  616 |   -4.58 1923 |  Idaho St.
2116  Grace O'Sullivan          =  -0.92      318  |   +0.37 1244 |   -1.30 2763 |   +1.63 1352 |  Princeton
2117  Leah West                 =  -0.93      102  |   +0.57 1102 |   -1.50 2857 |  -16.89 2698 |  Belmont
2118  Lilah Turnbull            =  -0.93      226  |   -1.90 2953 |   +0.97  738 |  -21.41 2883 |  Central Mich.
2119  Trinity Jones             =  -0.93      147  |   -0.04 1595 |   -0.89 2487 |   -2.89 1766 |  Cornell
2120  Samari Bankhead           =  -0.93      279  |   +1.66  463 |   -2.60 3147 |   -2.47 1722 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Danielle Bennett          =  -0.93      158  |   -0.50 2038 |   -0.43 2052 |   -4.17 1874 |  Nicholls
2122  Jaidyn Elam               =  -0.94      122  |   -0.94 2398 |   +0.00 1615 |   -4.56 1919 |  Arkansas St.
2123  Mackenzie Blackford       =  -0.94      316  |   -0.55 2084 |   -0.39 2004 |   -3.78 1838 |  Robert Morris
2124  KP Parr                   =  -0.94       99  |   -0.39 1950 |   -0.55 2160 |  -31.31 3118 |  Northwestern St.
2125  Mya Moore                 =  -0.95      165  |   -0.95 2405 |   +0.00 1621 |   -3.62 1824 |  Xavier
2126  Celaine Ricco             =  -0.95      127  |   -1.01 2447 |   +0.06 1563 |   +8.57  808 |  Syracuse
2127  Alexis Riggs              =  -0.95      140  |   -0.70 2204 |   -0.25 1885 |   -4.46 1910 |  VCU
2128  Olivia DiFranco           =  -0.95      100  |   -2.33 3085 |   +1.38  478 |   -5.80 2025 |  St. Bonaventure
2129  Natalia Hall-Rosa         =  -0.96      111  |   +0.26 1335 |   -1.22 2718 |   -2.89 1765 |  Boston College
2130  Nora Arozena              =  -0.96      129  |   -0.96 2410 |   -0.01 1629 |   -3.90 1848 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Lilly Thomas              =  -0.96      299  |   +1.35  619 |   -2.31 3107 |   -8.83 2236 |  Quinnipiac
2132  Sira Diarra               =  -0.96      104  |   -1.01 2443 |   +0.04 1585 |   -6.02 2040 |  Robert Morris
2133  Petra Bozan               =  -0.97      351  |   +0.04 1515 |   -1.01 2585 |  -14.52 2581 |  Penn St.
2134  Fantasia James            =  -0.97      217  |   -1.23 2617 |   +0.27 1332 |   -3.01 1774 |  FIU
2135  Camryn O'Neil             =  -0.97      225  |   -0.68 2189 |   -0.28 1915 |  -15.24 2622 |  Jackson St.
2136  Jayleen Jones             =  -0.97      304  |   +0.09 1477 |   -1.06 2617 |  -19.27 2807 |  Coppin St.
2137  Taylor Smith              =  -0.97      324  |   -0.14 1699 |   -0.82 2415 |   -2.00 1685 |  Gonzaga
2138  Angelina Pelayo           =  -0.97      170  |   -0.65 2157 |   -0.32 1943 |  -11.24 2409 |  Wofford
2139  Maria Serrano             =  -0.98      225  |   -1.38 2701 |   +0.40 1209 |  -22.38 2920 |  Evansville
2140  Taylor Ross               =  -0.99      207  |   +0.29 1315 |   -1.27 2750 |   -7.51 2145 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Maleyni Tolliver          =  -0.99      214  |   -0.53 2068 |   -0.46 2080 |  -11.69 2436 |  San Jose St.
2142  Victoria Rivera           =  -0.99      212  |   -1.40 2715 |   +0.41 1195 |  -10.95 2381 |  Pacific
2143  Jovana Spasovski          =  -0.99      179  |   -0.94 2391 |   -0.05 1683 |   -9.24 2261 |  Tarleton St.
2144  Christa Ramos             =  -0.99      101  |   -0.74 2240 |   -0.24 1881 |  -17.76 2735 |  Central Conn. St.
2145  Ella Corry                =  -0.99      319  |   +0.13 1438 |   -1.12 2655 |   -9.05 2248 |  Buffalo
2146  Karissa Antoine           =  -0.99      273  |   -0.48 2019 |   -0.51 2128 |   +0.44 1467 |  Siena
2147  Kennedy Lee               =  -0.99      214  |   -1.27 2637 |   +0.28 1321 |   -0.52 1549 |  San Diego St.
2148  Carly Sweazie             =  -0.99      119  |   -0.54 2078 |   -0.45 2073 |   -2.85 1761 |  NJIT
2149  Brooklyn Vaughn           =  -1.00      365  |   +0.12 1446 |   -1.12 2653 |   -8.34 2210 |  Loyola Chicago
2150  Khloe Lemon               =  -1.00      280  |   -0.62 2141 |   -0.38 1997 |   +2.66 1270 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Genevive Wedemeyer        =  -1.00      261  |   -0.62 2146 |   -0.37 1995 |   +2.82 1256 |  Bryant
2152  Justine Henry             =  -1.00      409  |   -0.09 1637 |   -0.91 2508 |   -6.47 2072 |  Marist
2153  Peyton Bradley            =  -1.00      303  |   +0.49 1159 |   -1.49 2854 |   -0.78 1576 |  UAB
2154  Jalyn Brown               =  -1.00      253  |   +0.72  985 |   -1.73 2937 |   -2.60 1734 |  UT Arlington
2155  Talasia Thomas            =  -1.01      186  |   -0.89 2355 |   -0.12 1754 |  -10.45 2344 |  Kansas City
2156  Madison Bob               =  -1.01      255  |   -0.06 1607 |   -0.96 2532 |   +0.35 1471 |  George Mason
2157  Madyson Elliott           =  -1.01      191  |   -0.18 1739 |   -0.83 2425 |  -11.53 2426 |  Kennesaw St.
2158  Ali'a Matavao             =  -1.02      128  |   -1.84 2931 |   +0.82  861 |   -3.67 1828 |  LMU (CA)
2159  Taryn Bond                =  -1.02      172  |   -1.17 2570 |   +0.15 1466 |  -11.15 2402 |  Hawaii
2160  Dylan Swindle             =  -1.02      325  |   +0.30 1305 |   -1.32 2773 |   -4.42 1902 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  T'yana Todd               =  -1.02      298  |   +0.28 1321 |   -1.30 2764 |   +0.72 1439 |  Grand Canyon
2162  Gentry Baldwin            =  -1.02      417  |   -0.01 1558 |   -1.01 2589 |  -12.67 2492 |  Oral Roberts
2163  Maria Anais Rodriguez     =  -1.02      274  |   -1.23 2613 |   +0.21 1402 |   -2.88 1764 |  Xavier
2164  Dagny Slomack             =  -1.02      192  |   -0.32 1873 |   -0.70 2291 |   +2.64 1273 |  UMBC
2165  Ta'Niyah Davis            =  -1.02      152  |   +0.10 1462 |   -1.12 2660 |   -7.17 2121 |  Arkansas St.
2166  LAKIARA ALEXANDER         =  -1.02      327  |   -0.03 1593 |   -0.99 2562 |  -13.68 2537 |  Tennessee St.
2167  Peyton Hoblock            =  -1.02      187  |   -1.02 2464 |   +0.00 1619 |   -5.33 1988 |  Dartmouth
2168  Cam Ward                  =  -1.03      279  |   +0.53 1129 |   -1.56 2877 |   -7.58 2150 |  Jacksonville St.
2169  Makenzie Luehring         =  -1.03      336  |   -0.17 1719 |   -0.86 2460 |  -12.13 2465 |  Oakland
2170  Asianae Nicholson         =  -1.03      207  |   -1.10 2518 |   +0.07 1554 |  -23.54 2952 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Reese Downey              =  -1.04      419  |   -2.06 3015 |   +1.03  693 |   -9.17 2258 |  FDU
2172  Kennedy Herrig            =  -1.04      137  |   -0.09 1639 |   -0.96 2535 |  -12.88 2505 |  Western Ill.
2173  Mya Jones                 =  -1.05      231  |   +0.02 1542 |   -1.06 2621 |   -1.60 1649 |  West Ga.
2174  Ema Karim                 =  -1.05      269  |   -0.18 1738 |   -0.86 2465 |   -0.15 1515 |  Hofstra
2175  Ava Renninger             =  -1.05      125  |   +0.70 1005 |   -1.74 2945 |   -5.71 2016 |  Towson
2176  Kaylani Polk              =  -1.05      195  |   -0.25 1797 |   -0.80 2392 |  -15.97 2649 |  UC Riverside
2177  Hildur Gunnsteinsdóttir   =  -1.05      258  |   -0.44 1990 |   -0.61 2207 |   -6.90 2100 |  Boston U.
2178  Tatiana Collazo           =  -1.05      186  |   -1.68 2848 |   +0.63 1023 |   -4.78 1942 |  UTEP
2179  Nevaeh Wingate            =  -1.05      211  |   -2.32 3082 |   +1.27  541 |  -12.05 2459 |  NIU
2180  Jade Crook                =  -1.05      239  |   -0.32 1880 |   -0.73 2315 |   +6.65  940 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Kayla Washington          =  -1.05      142  |   +0.44 1193 |   -1.49 2855 |  -12.32 2471 |  Longwood
2182  Eve Blagrove              =  -1.05      237  |   -0.30 1859 |   -0.75 2347 |  -10.87 2370 |  San Jose St.
2183  Tegan Young               =  -1.06      180  |   -0.86 2338 |   -0.20 1834 |   -7.78 2171 |  UC Davis
2184  Makayla Roberson          =  -1.06      310  |   +0.04 1516 |   -1.10 2644 |   -9.29 2266 |  Samford
2185  Jazlyn Powell             =  -1.06      147  |   -0.69 2198 |   -0.37 1988 |  -12.11 2462 |  Lindenwood
2186  Aaryn Battle              =  -1.06      279  |   -1.72 2876 |   +0.66  998 |   -6.41 2070 |  Hampton
2187  Joi Williams              =  -1.06      381  |   -0.17 1724 |   -0.89 2489 |   -6.48 2073 |  App State
2188  Zoey Rixter               =  -1.06      231  |   -1.32 2665 |   +0.26 1346 |   -6.08 2048 |  Hampton
2189  Helena Keane              =  -1.06      142  |   -1.07 2494 |   +0.00 1618 |   -0.20 1523 |  Yale
2190  Tess Wiczek               =  -1.06      277  |   +0.68 1020 |   -1.75 2949 |  -11.45 2421 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Lisa Thompson             =  -1.07      212  |   -0.28 1837 |   -0.79 2381 |  -16.51 2676 |  Utah St.
2192  Ella Kreuzer              =  -1.07      254  |   -0.18 1740 |   -0.89 2484 |   -5.95 2032 |  Bucknell
2193  Karis Thomas              =  -1.07      296  |   -0.36 1916 |   -0.71 2294 |   -2.66 1744 |  Purdue Fort Wayne
2194  Aminata Sowe              =  -1.07      346  |   -0.60 2117 |   -0.48 2099 |   -4.45 1909 |  Louisiana
2195  Anilys Rolon              =  -1.07      245  |   -0.83 2316 |   -0.24 1880 |   -7.07 2111 |  Col. of Charleston
2196  Jasmine Mckay             =  -1.08      280  |   -0.77 2262 |   -0.31 1931 |  -12.98 2508 |  New Haven
2197  Justus Fitzgerald         =  -1.08      125  |   -1.10 2521 |   +0.02 1600 |   -9.28 2264 |  Hampton
2198  Anna McCarn               =  -1.08      193  |   -1.46 2739 |   +0.38 1225 |  -12.37 2473 |  Lindenwood
2199  Erica Hall                =  -1.08      296  |   +0.56 1115 |   -1.64 2908 |   -9.97 2302 |  Mercyhurst
2200  Kiarra McElrath           =  -1.09      315  |   -1.72 2880 |   +0.63 1022 |   -5.21 1976 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Jakyra Jackson            =  -1.09      308  |   -0.02 1576 |   -1.07 2623 |  -14.12 2561 |  Ark.-Pine Bluff
2202  Kailey Starks             =  -1.09      297  |   -0.16 1712 |   -0.93 2522 |   -3.97 1857 |  Western Mich.
2203  Maddie Heiss              =  -1.09      349  |   -0.15 1701 |   -0.94 2525 |  -10.17 2322 |  Wofford
2204  Olivia Flynn              =  -1.09      253  |   +0.02 1541 |   -1.11 2651 |   -6.92 2103 |  IU Indy
2205  Erica King                =  -1.09      285  |   -0.66 2179 |   -0.43 2053 |   -6.00 2038 |  Youngstown St.
2206  Jesstynie Scott           =  -1.09      308  |   -0.86 2336 |   -0.23 1866 |   -7.35 2131 |  Longwood
2207  Kiyah Lewis               =  -1.09      150  |   -0.12 1666 |   -0.97 2553 |   -4.10 1867 |  Ga. Southern
2208  Rylee Bess                =  -1.09      351  |   -1.70 2867 |   +0.61 1038 |   +2.93 1241 |  High Point
2209  Vanessa Sepulveda         =  -1.09      186  |   -0.94 2397 |   -0.15 1781 |  -12.91 2507 |  Old Dominion
2210  Sanyiah Littlejohn        =  -1.09      141  |   -0.24 1795 |   -0.85 2444 |  -11.31 2414 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Nika Lokica               =  -1.10      399  |   +0.60 1075 |   -1.70 2929 |   -2.30 1709 |  Purdue Fort Wayne
2212  Lexi Carnegie             =  -1.10      195  |   -0.20 1755 |   -0.90 2492 |   +2.02 1321 |  Monmouth
2213  Alena Fusetti             =  -1.10      240  |   -0.55 2082 |   -0.55 2166 |   -8.31 2207 |  Mercyhurst
2214  Molly Mescall             =  -1.10      181  |   -2.00 2997 |   +0.91  794 |   -7.69 2163 |  Canisius
2215  Niylia Wilkins            =  -1.10      216  |   -0.31 1872 |   -0.79 2383 |  -18.74 2785 |  Norfolk St.
2216  Aniya Palmer              =  -1.10      165  |   -1.77 2906 |   +0.67  991 |  -16.42 2672 |  Alabama A&M
2217  Brooklyn Fely             =  -1.10      336  |   -0.11 1657 |   -1.00 2569 |   -5.72 2018 |  Southern Utah
2218  Kendall Lacoste           =  -1.11      156  |   -0.84 2322 |   -0.27 1904 |  -12.69 2493 |  West Florida
2219  Ophir Weintraub           =  -1.11      198  |   -1.90 2955 |   +0.79  890 |  -15.82 2642 |  FDU
2220  Addison Godby             =  -1.11      261  |   -1.96 2980 |   +0.84  846 |  -15.63 2640 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Ashari Cassell            =  -1.12      224  |   -0.66 2173 |   -0.46 2083 |   -6.81 2096 |  Cal St. Fullerton
2222  Shanaii Gamble            =  -1.12      320  |   -0.84 2324 |   -0.28 1911 |  -20.47 2854 |  Coppin St.
2223  Savanna Jones             =  -1.12      193  |   -0.65 2158 |   -0.47 2095 |   +0.90 1421 |  Seton Hall
2224  Gloria Tony               =  -1.13      251  |   -0.78 2270 |   -0.35 1965 |   -5.85 2028 |  UNC Greensboro
2225  Shyla Montgomery          =  -1.13      433  |   -1.13 2550 |   +0.01 1611 |   -4.16 1873 |  UAlbany
2226  Arionna Patterson         =  -1.13      212  |   -0.18 1744 |   -0.94 2526 |   -9.15 2257 |  Louisiana
2227  Mya Skoff                 =  -1.13      402  |   +0.12 1445 |   -1.25 2741 |   -9.57 2281 |  Omaha
2228  Jana Falsdottir           =  -1.14      310  |   -0.72 2226 |   -0.42 2036 |   -5.19 1974 |  Cal St. Fullerton
2229  Faith Acker               =  -1.14      174  |   -0.24 1791 |   -0.89 2491 |   -8.58 2222 |  SFA
2230  Jayda Queeley             =  -1.14      109  |   -0.71 2212 |   -0.43 2057 |   -2.46 1720 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Jordan Meulemans          =  -1.14      350  |   -0.12 1668 |   -1.02 2596 |   -4.22 1881 |  Marquette
2232  Lucy Aherne               =  -1.14      162  |   -0.48 2024 |   -0.66 2254 |  -15.20 2619 |  Saint Mary's (CA)
2233  Kendall Scott             =  -1.14      148  |   -0.28 1832 |   -0.86 2462 |  -15.49 2634 |  Delaware
2234  Rebecca Moors             =  -1.14      274  |   -0.21 1765 |   -0.93 2521 |   -8.62 2225 |  Hawaii
2235  Nadia Bernard             =  -1.15      174  |   -0.79 2280 |   -0.36 1971 |   -8.50 2217 |  CSUN
2236  Sydney-James Desroches    =  -1.15      282  |   -1.24 2625 |   +0.10 1529 |   -0.55 1556 |  ETSU
2237  Makiah Asidanya           =  -1.15      133  |   -1.14 2556 |   -0.01 1633 |   -4.06 1862 |  UC Irvine
2238  Taliah Martin             =  -1.15      132  |   -0.39 1947 |   -0.76 2352 |  -13.20 2518 |  Troy
2239  Kira-May Filemu           =  -1.15      251  |   -0.64 2154 |   -0.51 2130 |   -7.21 2123 |  CSUN
2240  Savannah McGowan          =  -1.15      151  |   -0.43 1981 |   -0.72 2309 |   -9.22 2260 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Hannah Griffin            =  -1.16      377  |   -0.41 1961 |   -0.75 2342 |   -6.78 2092 |  Holy Cross
2242  Kirstine Munk             =  -1.16      229  |   -1.22 2608 |   +0.07 1556 |  -18.48 2759 |  Portland St.
2243  Kaylen Reed               =  -1.16      358  |   -0.02 1575 |   -1.14 2668 |   -8.52 2220 |  Western Ill.
2244  Breah Franks              =  -1.16      130  |   -0.81 2295 |   -0.35 1967 |  -11.26 2410 |  Queens (NC)
2245  Ni'Rah Clark              =  -1.16      168  |   -0.73 2234 |   -0.43 2054 |  -11.09 2397 |  Eastern Mich.
2246  Talia Kemp                =  -1.17      289  |   -0.81 2293 |   -0.36 1972 |  -16.21 2666 |  Little Rock
2247  Audia Young               =  -1.17      114  |   +0.01 1545 |   -1.18 2697 |   -8.97 2241 |  Charlotte
2248  Faith Walker              =  -1.17      200  |   -0.18 1743 |   -0.99 2559 |   -9.01 2245 |  Ball St.
2249  Kaila Francis             =  -1.17      139  |   -1.53 2772 |   +0.36 1252 |  -11.91 2450 |  Colgate
2250  Mayla Ham                 =  -1.17      102  |   -0.29 1851 |   -0.88 2482 |   -4.34 1893 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Lauren Gerken             =  -1.18      370  |   -0.18 1735 |   -1.00 2570 |   -1.76 1667 |  Bowling Green
2252  Chrishawn Coleman         =  -1.18      355  |   -0.49 2031 |   -0.68 2278 |   -9.95 2300 |  Kansas City
2253  Deena Holmes              =  -1.18      110  |   -0.43 1979 |   -0.75 2345 |  -24.85 3000 |  Southeastern La.
2254  Amina Traore              =  -1.18      336  |   -0.53 2071 |   -0.65 2247 |   -1.14 1611 |  Marquette
2255  Asia Patin                =  -1.18      147  |   -1.81 2923 |   +0.63 1021 |   -7.13 2117 |  Coastal Carolina
2256  Amber Scalia              =  -1.18      238  |   -0.71 2210 |   -0.48 2097 |   +2.17 1309 |  Miami (OH)
2257  Roge'Ne' Hillard          =  -1.18      132  |   -1.34 2678 |   +0.16 1455 |  -16.15 2663 |  ULM
2258  Nevaeh Lucious            =  -1.19      233  |   -1.23 2614 |   +0.04 1584 |   -0.74 1571 |  Missouri St.
2259  Rose Azmoudeh             =  -1.19      298  |   -0.20 1757 |   -0.98 2557 |   -7.51 2144 |  Boston U.
2260  Ugne Sirtautaite          =  -1.19      253  |   -0.84 2327 |   -0.34 1956 |   -2.69 1746 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Tatum Brown               =  -1.19      223  |   +0.03 1529 |   -1.22 2722 |   -9.15 2256 |  Jacksonville
2262  Clara Koulibaly           =  -1.19      146  |   -0.68 2194 |   -0.51 2123 |   -5.77 2022 |  Wichita St.
2263  Lara Langermann           =  -1.19      451  |   -0.61 2129 |   -0.59 2195 |   -4.30 1890 |  UAlbany
2264  JoJo Nworie               =  -1.20      232  |   -0.80 2286 |   -0.40 2015 |  -10.29 2332 |  Pacific
2265  Kristian Hieskill         =  -1.20      142  |   -0.51 2047 |   -0.69 2280 |  -13.06 2513 |  Tarleton St.
2266  Emory Klatt               =  -1.20      254  |   +0.19 1387 |   -1.39 2805 |  -14.12 2560 |  Kent St.
2267  Karsen Marshall           =  -1.20      220  |   -1.37 2694 |   +0.17 1443 |   -3.87 1846 |  Indiana St.
2268  Chloe Parker              =  -1.20      173  |   -0.79 2284 |   -0.41 2029 |   -4.21 1880 |  Air Force
2269  Kaylyn Lelie              =  -1.20      156  |   -1.16 2564 |   -0.04 1674 |  -23.62 2957 |  Bellarmine
2270  Enjulina Gonzalez         =  -1.20      355  |   +0.35 1273 |   -1.55 2875 |  -15.54 2636 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Maya Robinson             =  -1.21      112  |   -0.92 2378 |   -0.28 1914 |  -13.00 2510 |  Winthrop
2272  Micah O'Dell              =  -1.21      370  |   -1.38 2700 |   +0.17 1448 |   -2.51 1727 |  Mercer
2273  Ayianna Johnson           =  -1.21      161  |   -0.40 1952 |   -0.82 2410 |   +4.34 1132 |  Arkansas
2274  Alyssa Bartlett           =  -1.22      182  |   -1.46 2735 |   +0.24 1362 |   -3.83 1841 |  South Dakota
2275  Norah Moo                 =  -1.22      289  |   -0.49 2028 |   -0.73 2311 |   -6.32 2063 |  UNLV
2276  Camiah Muldrow            =  -1.22      128  |   +0.46 1174 |   -1.68 2924 |  -10.95 2379 |  App State
2277  Maddie Vejsicky           =  -1.23      288  |   -0.07 1627 |   -1.15 2678 |  -12.40 2475 |  Valparaiso
2278  Hannah Moss               =  -1.23      201  |   -0.19 1753 |   -1.03 2604 |   +1.01 1410 |  Western Caro.
2279  Elle Blatchford           =  -1.23      251  |   -0.02 1569 |   -1.21 2711 |   -8.36 2213 |  North Florida
2280  Keshia Vitalicio          =  -1.23      113  |   -0.49 2030 |   -0.74 2327 |   -7.20 2122 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Aikaterini Sotiria Yfanto =  -1.23      108  |   -1.06 2488 |   -0.17 1816 |  -24.75 2995 |  Georgia St.
2282  Paris Santacaterina       =  -1.23      173  |   -1.78 2909 |   +0.55 1090 |   -9.09 2254 |  Central Ark.
2283  Samaria Taylor            =  -1.23      116  |   -1.06 2490 |   -0.17 1809 |  -28.98 3091 |  Morehead St.
2284  Jaida Redwine             =  -1.24      319  |   -1.85 2939 |   +0.61 1036 |  -14.39 2571 |  South Alabama
2285  Keira Hudson              =  -1.24      236  |   -1.52 2770 |   +0.29 1308 |   -2.10 1692 |  USC Upstate
2286  Tracey Bershers           =  -1.24      225  |   +0.04 1517 |   -1.28 2757 |  -11.92 2451 |  Kennesaw St.
2287  Monica Williams           =  -1.24      231  |   -1.89 2951 |   +0.65 1004 |   -5.96 2034 |  Ohio
2288  Kodee Williams-Sefo       =  -1.25      162  |   -1.17 2569 |   -0.08 1722 |   -2.02 1688 |  Xavier
2289  Jarahle Daniels           =  -1.25      299  |   -1.92 2963 |   +0.67  993 |   -2.60 1737 |  Bethune-Cookman
2290  Zamyra Goode              =  -1.25      130  |   -0.43 1976 |   -0.82 2418 |   -6.59 2082 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Jasmine Jordan            =  -1.25      129  |   -0.44 1984 |   -0.82 2408 |   -8.04 2193 |  Arkansas St.
2292  Nykira Arrington          =  -1.25      160  |   -1.08 2511 |   -0.17 1803 |  -10.81 2361 |  Queens (NC)
2293  Alena Cofield             =  -1.25      160  |   -0.18 1745 |   -1.07 2622 |   -4.61 1926 |  Rider
2294  Sravya Janapati           =  -1.26      154  |   -0.36 1918 |   -0.89 2490 |   -7.34 2130 |  Brown
2295  Zahra King                =  -1.26      344  |   -1.37 2693 |   +0.11 1503 |   +2.39 1294 |  SMU
2296  Dahni Suggs               =  -1.26      137  |   -1.43 2724 |   +0.16 1450 |  -19.36 2814 |  Norfolk St.
2297  Na-kyah Williams          =  -1.26      254  |   -1.45 2734 |   +0.19 1419 |  -14.20 2565 |  Central Conn. St.
2298  Giselle Eke               =  -1.26      126  |   -0.18 1734 |   -1.09 2636 |  -15.52 2635 |  West Florida
2299  Madison Davis             =  -1.27      307  |   -0.12 1665 |   -1.15 2676 |   -7.75 2168 |  Western Ill.
2300  Meghan Murray             =  -1.27      259  |   +0.94  822 |   -2.21 3080 |   -2.77 1750 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Nevaeh Williams           =  -1.27      190  |   -1.45 2732 |   +0.18 1435 |  -20.89 2867 |  Central Mich.
2302  Alanah Pooler             =  -1.27      249  |   -1.13 2547 |   -0.14 1773 |  -13.23 2522 |  Alabama St.
2303  Isabella Ragone           =  -1.27      140  |   +0.14 1429 |   -1.41 2812 |   +6.53  951 |  Notre Dame
2304  Elauni Bennett            =  -1.27      326  |   -0.26 1805 |   -1.02 2591 |  -10.53 2347 |  Kansas City
2305  Tuana Coskun              =  -1.28      331  |   -1.02 2453 |   -0.26 1895 |   -2.46 1721 |  East Carolina
2306  Tabi Clark                =  -1.28      166  |   -1.64 2824 |   +0.36 1245 |   -5.22 1977 |  Utah Valley
2307  Kelian Cedano             =  -1.28      253  |   -0.38 1935 |   -0.90 2496 |   -3.18 1789 |  Hofstra
2308  Rylie Whitehair           =  -1.28      151  |   +0.03 1539 |   -1.31 2770 |  -18.27 2753 |  UTRGV
2309  Elizabeth Johnson         =  -1.28      204  |   -1.53 2771 |   +0.24 1357 |  -14.60 2591 |  CSU Bakersfield
2310  Molly O'Riordan           =  -1.28      317  |   -0.87 2345 |   -0.41 2032 |   +1.08 1405 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Erica Finney              =  -1.28      224  |   +1.06  757 |   -2.35 3113 |   -1.94 1678 |  LMU (CA)
2312  Reagan Sipla              =  -1.29      341  |   -0.65 2165 |   -0.64 2239 |   -7.75 2166 |  IU Indy
2313  Ar'Jayla Elder            =  -1.29      105  |   -0.65 2168 |   -0.64 2238 |  -18.50 2761 |  Old Dominion
2314  Chania Price              =  -1.29      289  |   -0.84 2323 |   -0.46 2079 |   -0.93 1593 |  North Texas
2315  Yonta Vaughn              =  -1.29      282  |   -0.25 1802 |   -1.04 2607 |  -29.25 3093 |  Morgan St.
2316  Anna Hamilton             =  -1.29      317  |   -0.69 2197 |   -0.61 2210 |  -20.90 2868 |  Northern Ky.
2317  Alex Covill               =  -1.30      267  |   -0.50 2035 |   -0.80 2390 |   -7.67 2162 |  Washington St.
2318  Asa Wolfram               =  -1.30      177  |   -0.76 2256 |   -0.54 2155 |   -4.08 1865 |  Idaho St.
2319  Torri James               =  -1.30      266  |   +0.13 1439 |   -1.42 2819 |   -4.66 1933 |  Western Ky.
2320  Autumn Simon              =  -1.30      133  |   -1.68 2853 |   +0.39 1220 |  -25.37 3011 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Ify Nwaobi                =  -1.30      271  |   -1.13 2541 |   -0.18 1817 |   -8.04 2192 |  Liberty
2322  Grace Nelson              =  -1.30      206  |   -0.95 2401 |   -0.36 1968 |   +2.04 1319 |  Illinois St.
2323  Presly Samz               =  -1.30      188  |   -1.32 2669 |   +0.02 1597 |  -14.46 2576 |  Lipscomb
2324  Diana Szakolczi           =  -1.30      262  |   -0.53 2067 |   -0.77 2364 |  -19.79 2832 |  Southeastern La.
2325  Sophie Elzina René        =  -1.31      104  |   -0.54 2080 |   -0.77 2360 |  -13.89 2550 |  Binghamton
2326  Maraja Pass               =  -1.31      190  |   -0.14 1696 |   -1.18 2691 |  -11.70 2438 |  N.C. A&T
2327  Norah Clark               =  -1.32      331  |   -0.90 2364 |   -0.41 2035 |  -15.14 2617 |  Wyoming
2328  Audrey Shields            =  -1.32      153  |   -0.54 2074 |   -0.79 2378 |  -10.02 2307 |  Providence
2329  Riley Stack               =  -1.32      326  |   +1.27  660 |   -2.60 3146 |  -10.18 2323 |  Old Dominion
2330  Mariah Knight             =  -1.32      212  |   -0.54 2081 |   -0.78 2372 |  -17.67 2729 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kitali Youmans            =  -1.33      154  |   -1.05 2481 |   -0.28 1908 |  -18.20 2751 |  Chicago St.
2332  Kamrah Banks              =  -1.33      133  |   -1.51 2766 |   +0.19 1431 |  -21.16 2875 |  Penn St.
2333  Liz Murphy                =  -1.33      131  |   -0.48 2016 |   -0.85 2448 |   -7.24 2125 |  UT Arlington
2334  Michaela Hodge            =  -1.33      106  |   -0.57 2097 |   -0.76 2351 |   -7.60 2153 |  Hofstra
2335  Sydne Tolbert             =  -1.33      383  |   -0.13 1687 |   -1.20 2707 |   -1.63 1651 |  West Ga.
2336  Desi Taylor               =  -1.34      224  |   -0.90 2360 |   -0.44 2064 |  -19.69 2826 |  UMES
2337  Fabiana Poindujour        =  -1.34      300  |   -0.92 2371 |   -0.42 2040 |  -10.13 2319 |  LIU
2338  Amany Lopez               =  -1.34      166  |   -2.10 3027 |   +0.76  922 |  -15.22 2621 |  UNC Asheville
2339  Savannah Robinson-Holmes  =  -1.34      184  |   -1.64 2825 |   +0.30 1302 |   -6.04 2043 |  UNC Greensboro
2340  Kailah Correa             =  -1.35      143  |   -1.48 2750 |   +0.13 1485 |   -1.64 1653 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Rylie Beers               =  -1.35      141  |   -1.29 2649 |   -0.06 1694 |  -15.27 2625 |  Belmont
2342  Madison Ruff              =  -1.35      314  |   -1.40 2712 |   +0.05 1574 |   -7.83 2176 |  Winthrop
2343  Alejandra Rioja           =  -1.35      202  |   +0.42 1216 |   -1.77 2955 |  -19.65 2824 |  Niagara
2344  Tiauna King               =  -1.37      264  |   -0.52 2051 |   -0.86 2455 |   -7.90 2181 |  Troy
2345  Tasha Chudy               =  -1.37      184  |   +0.45 1181 |   -1.83 2975 |  -16.77 2693 |  Lafayette
2346  Josefine Enander          =  -1.37      258  |   -0.94 2393 |   -0.44 2062 |   -6.92 2102 |  McNeese
2347  Monica Marsh              =  -1.37      104  |   -0.50 2033 |   -0.88 2476 |  -12.65 2489 |  Arkansas St.
2348  Klea Kaci                 =  -1.37      167  |   -0.96 2411 |   -0.42 2038 |   -4.61 1925 |  Wichita St.
2349  Kennedy Moore             =  -1.38      156  |   -0.41 1967 |   -0.97 2547 |  -14.66 2595 |  Montana
2350  Saoirse Smart             =  -1.38      138  |   -0.70 2206 |   -0.68 2273 |  -19.10 2796 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Mani Piljevic             =  -1.38      293  |   -0.02 1579 |   -1.36 2790 |   -4.64 1928 |  Fla. Atlantic
2352  Madison Watts             =  -1.38      293  |   -0.60 2127 |   -0.78 2368 |  -17.74 2733 |  Northern Ariz.
2353  Mylee Guinn               =  -1.38      145  |   -1.50 2761 |   +0.12 1497 |   +7.00  912 |  Rice
2354  Zia-Daye Anderson         =  -1.38      365  |   +0.42 1215 |   -1.80 2963 |   +0.12 1496 |  Boise St.
2355  Jasmine Perry             =  -1.38      272  |   +0.24 1350 |   -1.62 2903 |  -10.87 2371 |  Loyola Chicago
2356  Angela Mirkovic           =  -1.39      103  |   -0.03 1584 |   -1.36 2792 |  -21.83 2899 |  UT Martin
2357  Kendall Eddy              =  -1.39      370  |   -0.66 2177 |   -0.73 2321 |   -6.93 2104 |  Holy Cross
2358  Violet McNece             =  -1.39      338  |   -1.13 2549 |   -0.26 1892 |  -10.06 2313 |  Lindenwood
2359  Siena Guttadauro          =  -1.39      215  |   +0.65 1046 |   -2.04 3034 |   -6.50 2075 |  Weber St.
2360  Carys Roy                 =  -1.39      209  |   -0.82 2308 |   -0.57 2183 |  -16.66 2687 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Katie Duncan              =  -1.40      227  |   +0.16 1406 |   -1.56 2878 |   -9.44 2274 |  New Mexico
2362  Clarke Jackson            =  -1.40      275  |   -0.73 2235 |   -0.66 2260 |   -7.05 2108 |  Cornell
2363  Milly Sharp               =  -1.40      169  |   -0.74 2243 |   -0.65 2253 |   -0.95 1594 |  Boise St.
2364  Giselle Grant             =  -1.40      168  |   -1.94 2970 |   +0.54 1095 |   -5.77 2023 |  Iona
2365  Lexi Castator             =  -1.40      267  |   -0.44 1988 |   -0.96 2542 |   -1.28 1622 |  USC Upstate
2366  Angela Le Faou            =  -1.40      250  |   -0.66 2172 |   -0.75 2341 |  -11.82 2446 |  Loyola Chicago
2367  Megan Campbell            =  -1.40      194  |   +1.33  631 |   -2.74 3163 |  -16.94 2702 |  Wright St.
2368  Kaiya Rain Tucker         =  -1.41      391  |   -0.92 2374 |   -0.49 2105 |   +0.25 1484 |  Siena
2369  Maia Rhay                 =  -1.41      148  |   -0.80 2288 |   -0.61 2222 |  -11.37 2417 |  Utah Tech
2370  Laura Martinez            =  -1.41      272  |   +0.25 1346 |   -1.66 2916 |  -12.66 2490 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Constanza Aravena         =  -1.41      203  |   -1.28 2641 |   -0.14 1769 |  -12.55 2485 |  Valparaiso
2372  Zyriah Price              =  -1.41      158  |   -0.57 2095 |   -0.85 2442 |  -10.82 2363 |  Hawaii
2373  Ellie Taylor              =  -1.42      190  |   -0.31 1871 |   -1.11 2650 |  -14.53 2582 |  Utah Tech
2374  Kayla Lee                 =  -1.42      133  |   -0.40 1957 |   -1.02 2595 |   -9.29 2265 |  Bethune-Cookman
2375  Noelia Mourino            =  -1.42      167  |   -1.18 2583 |   -0.24 1877 |   -1.98 1683 |  San Francisco
2376  Jordanna Schrecker        =  -1.43      269  |   -1.88 2948 |   +0.45 1159 |   -9.26 2262 |  Sacred Heart
2377  Shelcie LeBlanc           =  -1.43      208  |   -0.75 2247 |   -0.68 2271 |   -4.50 1915 |  Nicholls
2378  Cici Hernandez            =  -1.43      336  |   -0.09 1644 |   -1.34 2779 |   -7.69 2164 |  Mercyhurst
2379  Hana Abdel Aal            =  -1.43      226  |   -0.60 2120 |   -0.83 2422 |  -22.61 2930 |  Bellarmine
2380  Alanna Tatum              =  -1.43      147  |   -1.27 2638 |   -0.16 1798 |   -6.04 2045 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Aysia Hinton              =  -1.43      361  |   -0.47 2012 |   -0.96 2544 |  -18.48 2760 |  N.C. Central
2382  Keke Butler               =  -1.44      237  |   -1.06 2493 |   -0.37 1994 |   -7.09 2113 |  Fla. Atlantic
2383  Jessica Borders           =  -1.45      102  |   -0.65 2164 |   -0.79 2389 |  -21.21 2876 |  UTRGV
2384  Kimora Smith              =  -1.45      129  |   -1.11 2538 |   -0.33 1946 |  -15.90 2646 |  South Carolina St.
2385  Meg Lucas                 =  -1.45      371  |   -0.56 2089 |   -0.90 2494 |  -10.05 2312 |  Buffalo
2386  Lana Korićanac            =  -1.45      165  |   -1.11 2530 |   -0.35 1964 |  -16.58 2682 |  Eastern Ill.
2387  Kali Fortson              =  -1.46      115  |   -2.75 3154 |   +1.30  523 |  -12.54 2484 |  Bradley
2388  Lauren Wright             =  -1.46      196  |   -1.05 2486 |   -0.40 2023 |  -10.98 2388 |  American
2389  Mya Alston                =  -1.46      212  |   -0.45 1992 |   -1.01 2587 |   -9.27 2263 |  Quinnipiac
2390  Paula Pique               =  -1.46      431  |   -0.87 2342 |   -0.59 2199 |   -2.39 1713 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Takeira Ramey             =  -1.46      187  |   -1.62 2808 |   +0.16 1460 |  -11.95 2454 |  Loyola Maryland
2392  Tali Fa'i                 =  -1.47      132  |   -1.37 2689 |   -0.10 1735 |   -2.78 1752 |  Sacramento St.
2393  Brenna Rucker             =  -1.48      370  |   -1.56 2783 |   +0.08 1540 |  -10.35 2339 |  Lindenwood
2394  Elise Hill                =  -1.48      208  |   -1.95 2978 |   +0.48 1138 |   -1.95 1680 |  SMU
2395  Ally Pape                 =  -1.48      166  |   -1.43 2725 |   -0.05 1681 |  -10.83 2366 |  Cornell
2396  Voldie Basana             =  -1.48      156  |   -1.46 2738 |   -0.02 1644 |  -12.22 2468 |  Providence
2397  Lexi Primus               =  -1.48      305  |   -0.40 1953 |   -1.08 2634 |  -13.35 2525 |  Lipscomb
2398  Isa Grant                 =  -1.48      143  |   +0.41 1222 |   -1.89 2997 |  -14.80 2603 |  Navy
2399  Isis Johnson-Musah        =  -1.48      220  |   -1.14 2554 |   -0.34 1961 |   -5.53 2003 |  Charlotte
2400  Anna Bassett              =  -1.48      225  |   -1.31 2659 |   -0.17 1812 |   -6.30 2062 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Anna Becker               =  -1.49      376  |   -0.95 2404 |   -0.54 2152 |   -4.99 1955 |  Drake
2402  Lexi Blue                 =  -1.49      304  |   -0.61 2138 |   -0.87 2473 |   +1.05 1407 |  Northwestern
2403  Mildred Dibua             =  -1.49      310  |   -1.17 2571 |   -0.32 1939 |   -2.50 1726 |  East Carolina
2404  Kaylin Jackson            =  -1.49      205  |   -1.82 2927 |   +0.33 1272 |   -0.98 1598 |  SMU
2405  Claudia Crespo Sanchez    =  -1.49      161  |   -1.10 2522 |   -0.39 2005 |  -25.43 3013 |  Merrimack
2406  Sarah Baker               =  -1.49      223  |   -1.15 2561 |   -0.34 1959 |   -7.59 2152 |  Youngstown St.
2407  Gia Powell                =  -1.50      312  |   -1.24 2621 |   -0.26 1896 |   -5.37 1993 |  Brown
2408  Shiloh Kalenga            =  -1.50      287  |   +0.16 1407 |   -1.66 2915 |  -11.99 2456 |  Kansas City
2409  Aubrey Cook               =  -1.50      113  |   -1.70 2863 |   +0.20 1414 |  -19.35 2812 |  Utah Tech
2410  Tianna Knighton           =  -1.50      134  |   -0.03 1591 |   -1.47 2845 |  -24.77 2997 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Cherish Haywood           =  -1.50      272  |   -1.39 2707 |   -0.11 1744 |  -10.09 2316 |  Radford
2412  Kendall Mosley            =  -1.50      116  |   -1.37 2691 |   -0.13 1764 |   -7.63 2157 |  North Texas
2413  Averie Harding            =  -1.50      173  |   -0.17 1720 |   -1.34 2780 |   -2.85 1760 |  New Hampshire
2414  Macy Wike                 =  -1.50      131  |   +0.30 1307 |   -1.80 2964 |   -4.94 1952 |  USC Upstate
2415  Olivia Young              =  -1.50      407  |   -1.37 2690 |   -0.14 1770 |   -4.06 1861 |  Brown
2416  Courtney Smith            =  -1.50      210  |   -0.41 1964 |   -1.10 2641 |  -18.74 2782 |  Morehead St.
2417  Payton Montgomery         =  -1.51      108  |   -0.65 2162 |   -0.86 2459 |  -10.87 2372 |  Pacific
2418  Karson Martin             =  -1.51      417  |   -0.34 1894 |   -1.17 2686 |   -4.30 1888 |  Tennessee Tech
2419  Emma Kirby                =  -1.51      301  |   -2.04 3009 |   +0.53 1105 |   -6.89 2099 |  Sacred Heart
2420  Shaine Parker             =  -1.51      216  |   -1.95 2973 |   +0.43 1175 |  -20.47 2855 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Mia Nicastro              =  -1.52      331  |   -0.33 1889 |   -1.19 2700 |   -9.00 2244 |  Western Ill.
2422  Madison Ayers             =  -1.52      279  |   -0.50 2034 |   -1.02 2592 |  -16.60 2684 |  Southeast Mo. St.
2423  Eszter Turi               =  -1.52      134  |   -0.65 2166 |   -0.87 2468 |  -26.48 3047 |  Saint Peter's
2424  Molly Driscoll            =  -1.52      293  |   -0.74 2241 |   -0.78 2367 |  -11.11 2399 |  American
2425  Tia Bryant                =  -1.52      137  |   -0.92 2375 |   -0.60 2204 |  -24.02 2974 |  Gardner-Webb
2426  Lucy Hood                 =  -1.53      152  |   -0.41 1965 |   -1.12 2656 |   -3.11 1780 |  ETSU
2427  Kamryn Grant              =  -1.53      258  |   -1.07 2500 |   -0.46 2081 |  -16.93 2701 |  Florida A&M
2428  Katie Criswell            =  -1.54      218  |   -0.77 2264 |   -0.76 2356 |  -12.98 2509 |  Belmont
2429  Emma Heaney               =  -1.54      135  |   -1.54 2775 |   -0.00 1623 |  -12.48 2480 |  Lafayette
2430  Jessica Woods             =  -1.54      410  |   -0.58 2106 |   -0.96 2541 |  -15.84 2644 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Maci Rhoades              =  -1.54      172  |   -0.93 2383 |   -0.62 2225 |  -15.32 2628 |  Valparaiso
2432  Comari Mitchell           =  -1.54      175  |   -2.13 3037 |   +0.59 1056 |   -2.66 1743 |  Hofstra
2433  Allison Schwertner        =  -1.55      274  |   -0.82 2302 |   -0.73 2312 |   -7.99 2184 |  Boston U.
2434  Makayla Minshall          =  -1.55      241  |   -0.71 2215 |   -0.84 2432 |  -12.47 2479 |  Queens (NC)
2435  Riley Milausnic           =  -1.55      116  |   -1.65 2834 |   +0.10 1516 |  -18.39 2756 |  UNC Asheville
2436  Tea Cleante               =  -1.55      192  |   -1.93 2967 |   +0.38 1224 |   +5.04 1080 |  Kansas St.
2437  Monet Witherspoon         =  -1.55      100  |   -1.11 2531 |   -0.45 2068 |  -11.26 2411 |  Brown
2438  Mathis Dritz              =  -1.55      104  |   -0.91 2366 |   -0.65 2248 |   -9.99 2303 |  Columbia
2439  Zhen Verburgt             =  -1.56      282  |   -1.10 2519 |   -0.46 2082 |  -10.02 2308 |  Ball St.
2440  Hailey Jackson            =  -1.56      364  |   -0.01 1565 |   -1.55 2874 |   -0.81 1583 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Sophie Buzzard            =  -1.56      298  |   -0.38 1933 |   -1.18 2699 |   -1.19 1614 |  Seattle U
2442  Sophi Hutchison           =  -1.56      142  |   -1.67 2842 |   +0.11 1508 |  -10.28 2331 |  La Salle
2443  Abby Duchscherer          =  -1.56      120  |   -0.46 2001 |   -1.11 2648 |  -19.11 2798 |  North Dakota
2444  Maddie Moody              =  -1.57      248  |   -0.00 1557 |   -1.57 2880 |   -2.60 1735 |  Marshall
2445  Rachel Griffin            =  -1.58      177  |   -1.95 2975 |   +0.38 1232 |  -17.04 2709 |  Alabama St.
2446  Skyla Mastronardi         =  -1.58      154  |   -0.81 2294 |   -0.77 2361 |   -3.74 1831 |  William & Mary
2447  Mya Cotto                 =  -1.58      312  |   -1.55 2778 |   -0.03 1654 |  -16.57 2679 |  Little Rock
2448  Mydrea Moore              =  -1.58      287  |   -1.39 2710 |   -0.18 1825 |  -14.57 2589 |  CSU Bakersfield
2449  Ava Black                 =  -1.58      338  |   -0.93 2389 |   -0.65 2246 |  -15.28 2626 |  Penn St.
2450  Viktoria Ranisavljevic    =  -1.58      275  |   -1.04 2477 |   -0.54 2150 |   -3.02 1775 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Lena Walz                 =  -1.58      322  |   -1.44 2729 |   -0.14 1776 |   -8.52 2219 |  Mercyhurst
2452  Kasey Bretones            =  -1.59      327  |   -0.22 1769 |   -1.37 2794 |   -7.43 2140 |  Marist
2453  Stephanie Utomi           =  -1.59      327  |   -1.48 2749 |   -0.11 1740 |   -7.06 2110 |  Detroit Mercy
2454  Elle Snyder               =  -1.59      303  |   -1.92 2961 |   +0.33 1274 |   -9.06 2252 |  Quinnipiac
2455  Alahnna Simpson           =  -1.59      259  |   -0.87 2346 |   -0.72 2300 |  -18.56 2766 |  Eastern Ill.
2456  Grace Lesko               =  -1.59      110  |   -1.67 2839 |   +0.07 1549 |  -11.85 2447 |  Coastal Carolina
2457  Halle Dolliver            =  -1.60      361  |   -0.42 1970 |   -1.18 2695 |  -12.11 2463 |  Omaha
2458  Amber Furch               =  -1.60      186  |   -0.73 2232 |   -0.87 2467 |  -18.63 2770 |  Long Beach St.
2459  Raimi McCrary             =  -1.60      119  |   -0.36 1912 |   -1.24 2738 |   -0.02 1508 |  Abilene Christian
2460  Evelini Smith             =  -1.60      176  |   +0.56 1112 |   -2.16 3062 |   -4.10 1868 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Emily VanTimmeren         =  -1.60      219  |   -1.21 2606 |   -0.39 2008 |   -7.13 2116 |  Western Mich.
2462  Kimora Berry              =  -1.61      173  |   -0.93 2380 |   -0.69 2281 |  -17.77 2736 |  Niagara
2463  Addison Klosterbuer       =  -1.62      174  |   -0.99 2428 |   -0.63 2228 |  -14.89 2608 |  North Dakota
2464  Marckalia Celestine       =  -1.62      181  |   -1.67 2843 |   +0.05 1569 |   -3.75 1833 |  North Ala.
2465  Audrey Chen               =  -1.62      211  |   -0.54 2079 |   -1.08 2629 |  -10.54 2348 |  Cornell
2466  Haya Abdel Aal            =  -1.62      122  |   -1.44 2727 |   -0.18 1823 |  -28.63 3089 |  Bellarmine
2467  Hailee Brennen            =  -1.62      100  |   -0.70 2203 |   -0.93 2518 |  -12.64 2488 |  IU Indy
2468  Jasmine Matthews          =  -1.62      250  |   +0.18 1391 |   -1.81 2966 |   -5.60 2008 |  Nicholls
2469  Amiyah Ferguson           =  -1.62      253  |   -1.76 2899 |   +0.13 1487 |   -3.18 1790 |  Bethune-Cookman
2470  Keileen Thompson-Edwards  =  -1.63      132  |   -1.97 2981 |   +0.34 1263 |  -31.25 3117 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Madison Carlton           =  -1.63      227  |   -0.23 1780 |   -1.40 2809 |   -0.18 1520 |  Houston
2472  Avril Smith               =  -1.63      305  |   -0.01 1562 |   -1.63 2904 |  -12.36 2472 |  Omaha
2473  Brenae Jones-Grant        =  -1.63      261  |   -1.58 2793 |   -0.05 1684 |   -9.90 2295 |  Queens (NC)
2474  Emily Monson              =  -1.64      309  |   -0.26 1808 |   -1.38 2800 |   -8.03 2188 |  Jacksonville St.
2475  Jayla Williams            =  -1.65      162  |   -1.87 2946 |   +0.22 1383 |   -9.33 2269 |  Creighton
2476  Elana Weisman             =  -1.65      331  |   -1.09 2512 |   -0.56 2173 |   -6.06 2047 |  Bucknell
2477  Devyn Quigley             =  -1.65      389  |   +0.58 1098 |   -2.23 3088 |  -16.87 2695 |  Penn St.
2478  Jolie Bonderer            =  -1.65      210  |   -1.82 2924 |   +0.17 1449 |  -20.25 2846 |  Southeast Mo. St.
2479  Kamryn McLaurin           =  -1.65      241  |   -1.70 2864 |   +0.05 1576 |  -18.90 2788 |  UTRGV
2480  Evelyn Freeman            =  -1.65      175  |   -0.37 1924 |   -1.28 2755 |  -10.77 2358 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Carla Baguda              =  -1.65      140  |   -1.21 2600 |   -0.45 2070 |  -16.58 2680 |  Samford
2482  Teriyah McFadden          =  -1.65      314  |   -1.96 2979 |   +0.30 1296 |  -14.62 2593 |  LIU
2483  Mecca Alexander           =  -1.65      124  |   -0.99 2431 |   -0.66 2258 |  -23.26 2945 |  Cal Poly
2484  Payton Rechlicz           =  -1.65      379  |   -0.65 2160 |   -1.01 2582 |   -7.93 2182 |  Milwaukee
2485  London Harvey             =  -1.66      212  |   -1.47 2744 |   -0.18 1824 |  -10.07 2314 |  Longwood
2486  Ralee Bare                =  -1.66      100  |   -1.72 2874 |   +0.06 1564 |  -21.42 2884 |  Radford
2487  Carrington Davis          =  -1.66      118  |   -1.25 2628 |   -0.41 2033 |  -11.72 2439 |  UC Davis
2488  Laryn Scott               =  -1.66      264  |   -0.83 2311 |   -0.84 2433 |   -5.24 1980 |  Nicholls
2489  Amerie Flowers            =  -1.66      245  |   -0.47 2013 |   -1.19 2702 |  -10.00 2305 |  Indiana St.
2490  Taniya Lawson             =  -1.67      240  |   -1.59 2801 |   -0.08 1707 |  -32.43 3129 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Olivia Owens              =  -1.67      314  |   -0.79 2278 |   -0.88 2478 |   -1.69 1658 |  San Diego
2492  Kendal Brueggen           =  -1.67      233  |   -0.30 1865 |   -1.36 2793 |   -2.10 1693 |  Missouri St.
2493  Carley Hamilton           =  -1.67      153  |   -0.30 1854 |   -1.38 2801 |  -18.85 2787 |  McNeese
2494  Paulina Reichenauer       =  -1.68      117  |   -1.06 2492 |   -0.61 2221 |  -15.44 2632 |  Queens (NC)
2495  Mikaylah Manley           =  -1.68      139  |   -0.60 2126 |   -1.07 2628 |  -11.62 2433 |  Louisiana
2496  Elise Jaeger              =  -1.68      324  |   -0.27 1817 |   -1.41 2814 |  -12.80 2501 |  UNI
2497  Rosalie Mercille          =  -1.68      397  |   +0.09 1479 |   -1.77 2956 |  -10.25 2330 |  Loyola Chicago
2498  Juliana Aragon            =  -1.68      344  |   +0.56 1113 |   -2.24 3093 |   -5.24 1979 |  Cal St. Fullerton
2499  Keiryn McGuff             =  -1.69      137  |   -0.79 2281 |   -0.90 2498 |   -4.14 1872 |  San Francisco
2500  Avary Brewer              =  -1.69      133  |   -1.19 2584 |   -0.51 2122 |  -16.51 2675 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Mylee Stiefel             =  -1.69      166  |   -1.13 2553 |   -0.56 2172 |  -14.93 2609 |  Western Ill.
2502  Jermesha Frierson         =  -1.70      361  |   -1.39 2706 |   -0.31 1932 |   -3.76 1834 |  Arkansas St.
2503  Destiny Macharia          =  -1.70      129  |   -0.53 2069 |   -1.17 2685 |   +5.87 1006 |  Butler
2504  LeAire Nicks              =  -1.70      178  |   -1.57 2786 |   -0.13 1763 |  -20.68 2861 |  Norfolk St.
2505  Bailey Breen              =  -1.71      133  |   -1.31 2654 |   -0.40 2016 |  -21.33 2882 |  Maine
2506  Kaylee Ward               =  -1.71      198  |   -0.28 1836 |   -1.43 2820 |  -16.53 2677 |  Oral Roberts
2507  Kendall Sneed             =  -1.71      301  |   -1.11 2527 |   -0.61 2211 |   -3.76 1835 |  East Carolina
2508  Mackenzie Mori            =  -1.71      104  |   -1.23 2615 |   -0.48 2103 |  -21.80 2897 |  Maine
2509  Anya George               =  -1.72      309  |   -1.79 2918 |   +0.08 1546 |  -21.53 2889 |  Coppin St.
2510  Ryann Jennings            =  -1.72      308  |   -0.14 1694 |   -1.58 2891 |   -7.27 2127 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Nal'La Bennett            =  -1.72      323  |   -2.01 2998 |   +0.29 1312 |   -9.06 2250 |  Longwood
2512  Jasmine Fearne            =  -1.72      199  |   -0.06 1615 |   -1.66 2914 |  -17.87 2741 |  Wright St.
2513  Pearson McVay             =  -1.73      114  |   -1.72 2875 |   -0.01 1635 |  -22.20 2911 |  Little Rock
2514  Elliott Jessup            =  -1.73      185  |   -1.30 2651 |   -0.43 2051 |  -15.24 2623 |  Alabama St.
2515  Allison Clarke            =  -1.73      350  |   +0.10 1465 |   -1.83 2978 |   +0.34 1474 |  LMU (CA)
2516  Danijela Kujovic          =  -1.73      200  |   -0.68 2188 |   -1.06 2618 |  -18.70 2778 |  Long Beach St.
2517  ADENA.WEBSTER             =  -1.73      517  |   -1.17 2573 |   -0.56 2175 |   -9.71 2287 |  South Carolina St.
2518  Irene Asensio Mañosa      =  -1.74      175  |   -0.89 2354 |   -0.85 2445 |   -9.82 2291 |  Ohio
2519  Maria Mejia               =  -1.74      153  |   -0.98 2426 |   -0.75 2343 |  -19.70 2827 |  UC Riverside
2520  Hayden Kaut               =  -1.74      125  |   +0.09 1483 |   -1.82 2974 |  -14.03 2554 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Jizelle James             =  -1.74      189  |   -2.18 3052 |   +0.45 1163 |  -15.99 2650 |  Norfolk St.
2522  Eva Love                  =  -1.74      181  |   -1.46 2737 |   -0.28 1909 |   -4.94 1951 |  Air Force
2523  Page Greenburg            =  -1.74      175  |   -0.77 2265 |   -0.97 2550 |   -8.11 2197 |  Robert Morris
2524  Maddie Kiper              =  -1.75      113  |   -2.24 3066 |   +0.49 1124 |  -22.42 2922 |  Kent St.
2525  Maddison Krug             =  -1.75      144  |   -1.08 2502 |   -0.67 2265 |  -17.76 2734 |  Lafayette
2526  Kimora Hughes             =  -1.75      227  |   -2.04 3010 |   +0.29 1304 |  -10.14 2320 |  Troy
2527  Nicole Melious            =  -1.75      404  |   +0.72  991 |   -2.47 3128 |   -0.27 1528 |  Siena
2528  Dylan Mogel               =  -1.75      108  |   -0.80 2285 |   -0.96 2537 |   -6.24 2059 |  Seattle U
2529  Teyahna Bond              =  -1.75      193  |   -0.62 2143 |   -1.14 2664 |  -14.47 2577 |  Hawaii
2530  Sidni Middleton           =  -1.76      298  |   -0.67 2183 |   -1.08 2633 |  -16.06 2655 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Inés Monteagudo           =  -1.76      166  |   +0.06 1506 |   -1.81 2970 |  -12.00 2457 |  Boston U.
2532  Teaira Kelley             =  -1.76      367  |   -0.71 2219 |   -1.05 2611 |  -13.78 2544 |  New Haven
2533  Charlotte Adams-Lopez     =  -1.76      355  |   -0.52 2054 |   -1.24 2734 |   -5.26 1981 |  Brown
2534  Sophie Alexander          =  -1.77      109  |   -1.71 2872 |   -0.05 1682 |   -9.05 2249 |  Bowling Green
2535  Yasmyn Palmer             =  -1.77      308  |   -0.40 1959 |   -1.37 2795 |  -15.89 2645 |  Ark.-Pine Bluff
2536  Liv Blomkvist             =  -1.77      220  |   -1.06 2491 |   -0.71 2293 |  -17.13 2712 |  Wyoming
2537  Adlee Blacklock           =  -1.77      381  |   -0.76 2258 |   -1.01 2583 |  -10.15 2321 |  San Jose St.
2538  Simran Williams           =  -1.77      162  |   -1.04 2478 |   -0.73 2313 |  -31.47 3119 |  Morgan St.
2539  Azalia Hoover             =  -1.77      114  |   -0.57 2099 |   -1.20 2706 |  -29.37 3096 |  Grambling
2540  Ari Mason                 =  -1.78      194  |   -1.04 2474 |   -0.74 2326 |  -19.97 2841 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Caroline Thiel            =  -1.78      109  |   -1.22 2607 |   -0.56 2170 |  -10.92 2376 |  Charlotte
2542  Karen Nimo                =  -1.78      369  |   -1.28 2645 |   -0.50 2118 |  -21.06 2872 |  Coppin St.
2543  Tahjae Hawes              =  -1.78      184  |   -0.06 1608 |   -1.73 2940 |   -8.44 2215 |  Bethune-Cookman
2544  Nalah Smith               =  -1.78      206  |   -1.68 2846 |   -0.11 1741 |  -10.05 2311 |  Brown
2545  Kyra Webb                 =  -1.78      194  |   -1.98 2984 |   +0.20 1415 |  -10.24 2328 |  Hawaii
2546  Mimi Moon                 =  -1.79      119  |   -0.91 2370 |   -0.88 2475 |  -11.13 2401 |  Cal St. Fullerton
2547  Jana Nogues               =  -1.79      413  |   -0.95 2409 |   -0.84 2434 |  -11.80 2442 |  Valparaiso
2548  Teresa Kiewiet            =  -1.79      170  |   -1.63 2817 |   -0.16 1789 |  -15.17 2618 |  Lafayette
2549  Rayne Durant              =  -1.79      311  |   -0.81 2297 |   -0.98 2554 |   -7.71 2165 |  Howard
2550  Taler Thornton            =  -1.79      255  |   -1.67 2845 |   -0.12 1752 |  -16.44 2673 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Olivia Smith              =  -1.79      376  |   -1.32 2670 |   -0.47 2093 |   -8.96 2240 |  IU Indy
2552  Ella Averill              =  -1.79      187  |   -1.28 2642 |   -0.51 2131 |   -5.05 1963 |  Fordham
2553  Gracie Kelsey             =  -1.79      250  |   +0.55 1122 |   -2.34 3112 |   -9.59 2282 |  New Mexico
2554  Laura Di Stefano          =  -1.79      161  |   -1.91 2958 |   +0.12 1500 |   +7.62  867 |  Tulsa
2555  Anyra Wilson              =  -1.80      367  |   -1.08 2510 |   -0.71 2298 |   -4.91 1948 |  Nicholls
2556  Kateri Poole              =  -1.80      193  |   -1.07 2498 |   -0.73 2320 |   +3.32 1214 |  Arkansas
2557  Erika Mace                =  -1.80      392  |   -0.88 2350 |   -0.92 2513 |   -9.99 2304 |  San Jose St.
2558  Olivia Grgicevich Lassey  =  -1.80      302  |   -0.60 2125 |   -1.20 2704 |   -9.69 2285 |  Manhattan
2559  Sophia Rampulla           =  -1.80      125  |   -0.72 2222 |   -1.09 2635 |  -15.83 2643 |  Milwaukee
2560  Mikayla Parks             =  -1.81      292  |   -0.27 1818 |   -1.55 2872 |   +4.94 1090 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Shariah Baynes            =  -1.82      269  |   -1.31 2657 |   -0.51 2121 |   -2.17 1698 |  UMBC
2562  Bria Watkins              =  -1.82      299  |   -1.13 2551 |   -0.69 2282 |   -1.47 1636 |  Drexel
2563  Samiya Jones              =  -1.83      169  |   -1.07 2496 |   -0.76 2348 |  -14.04 2556 |  Belmont
2564  Olivia Shaughnessy        =  -1.83      181  |   -2.54 3128 |   +0.71  959 |  -10.30 2334 |  Loyola Maryland
2565  Acacia Hayes              =  -1.83      219  |   -1.51 2762 |   -0.32 1938 |  -22.46 2925 |  Utah St.
2566  Senoj Jones               =  -1.83      315  |   -1.65 2830 |   -0.18 1819 |  -16.11 2658 |  Little Rock
2567  Joi Johnson               =  -1.83      150  |   -0.98 2421 |   -0.85 2451 |  -19.71 2829 |  Jackson St.
2568  Ebba Zalamans             =  -1.83      218  |   -0.38 1941 |   -1.45 2830 |  -15.11 2615 |  West Florida
2569  Achol Agok                =  -1.84      322  |   -2.41 3103 |   +0.57 1075 |   -3.34 1804 |  UMass Lowell
2570  Tyla Heard                =  -1.84      353  |   -1.12 2539 |   -0.72 2302 |  -11.06 2394 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Alyssa Bowen              =  -1.84      143  |   -0.60 2121 |   -1.24 2731 |  -19.55 2820 |  Utah Tech
2572  Jadyn Fife                =  -1.84      204  |   -0.44 1985 |   -1.40 2810 |   -9.49 2276 |  East Texas A&M
2573  Zoe Guice                 =  -1.85      240  |   -0.59 2114 |   -1.25 2742 |  -18.42 2758 |  Eastern Mich.
2574  Emmanuelle Kaldjob        =  -1.85      185  |   -0.94 2399 |   -0.90 2500 |  -24.43 2986 |  Chicago St.
2575  Tyler Edwards             =  -1.85      226  |   -0.95 2403 |   -0.90 2497 |  -10.51 2346 |  Loyola Maryland
2576  Alli Harness              =  -1.85      132  |   -1.67 2840 |   -0.19 1827 |  -11.23 2408 |  Western Mich.
2577  Atreonia Garner           =  -1.86      110  |   -1.63 2815 |   -0.23 1859 |  -22.11 2909 |  Little Rock
2578  Leila Nunez               =  -1.86      372  |   -1.32 2667 |   -0.54 2154 |  -13.21 2519 |  LIU
2579  Reneyia Pickering         =  -1.86      250  |   -0.10 1650 |   -1.76 2954 |  -13.57 2532 |  Lafayette
2580  Maddie Rice               =  -1.86      303  |   -0.02 1581 |   -1.84 2979 |   -1.71 1663 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Hannah Wallace            =  -1.86      177  |   -1.86 2943 |   +0.00 1617 |  -10.29 2333 |  Sam Houston
2582  Paris Bass                =  -1.87      140  |   -2.34 3089 |   +0.47 1152 |  -22.23 2915 |  Chicago St.
2583  Maggie Hartwig            =  -1.87      122  |   -0.52 2052 |   -1.35 2787 |  -15.07 2613 |  South Dakota St.
2584  Deborah Orianegbena       =  -1.87      318  |   -0.06 1616 |   -1.81 2968 |  -16.01 2651 |  South Alabama
2585  Kayden Clark              =  -1.87      250  |   -0.77 2263 |   -1.10 2645 |  -17.36 2721 |  Le Moyne
2586  Hailey Smith              =  -1.88      282  |   -1.35 2679 |   -0.53 2145 |  -12.75 2499 |  IU Indy
2587  Millie Perry              =  -1.88      164  |   -0.09 1645 |   -1.79 2960 |   -6.40 2069 |  Rider
2588  Shaila Forman             =  -1.88      298  |   -0.64 2153 |   -1.24 2737 |   -9.41 2273 |  Lamar University
2589  MORGAN.COCHRAN            =  -1.88      184  |   -2.16 3045 |   +0.28 1320 |  -14.96 2610 |  South Carolina St.
2590  Asiah Baxter              =  -1.88      230  |   -0.93 2382 |   -0.96 2539 |   -8.17 2200 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ana Conde                 =  -1.89      197  |   -1.10 2520 |   -0.79 2380 |  -15.96 2648 |  Denver
2592  Kyaija Stewart            =  -1.89      173  |   -1.26 2633 |   -0.63 2235 |  -18.99 2793 |  Presbyterian
2593  Avery Knapp               =  -1.89      125  |   -0.73 2229 |   -1.16 2682 |  -25.08 3005 |  Cal Poly
2594  Lea Nadolny               =  -1.89      304  |   -2.27 3073 |   +0.37 1238 |  -14.00 2553 |  ULM
2595  Feryal Defne Atli         =  -1.90      264  |   +0.67 1025 |   -2.57 3142 |  -10.89 2373 |  App State
2596  Jada Bates                =  -1.90      257  |   -0.75 2250 |   -1.15 2675 |  -11.70 2437 |  N.C. A&T
2597  Nia Coleman               =  -1.90      354  |   -0.53 2062 |   -1.37 2799 |  -11.90 2448 |  West Florida
2598  Jarius Powers             =  -1.90      264  |   -1.52 2768 |   -0.38 1998 |  -11.53 2425 |  Lindenwood
2599  Tyana Walker              =  -1.91      340  |   -0.74 2238 |   -1.17 2684 |   +1.50 1367 |  Elon
2600  Ashantay Noble            =  -1.91      235  |   -1.86 2941 |   -0.05 1680 |  -13.60 2533 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Rhianna Battles           =  -1.91      172  |   -1.36 2685 |   -0.55 2162 |  -17.82 2740 |  Jackson St.
2602  Janette Aarnio            =  -1.91      428  |   +0.43 1202 |   -2.34 3110 |  -16.18 2665 |  UTRGV
2603  Amijah Price              =  -1.91      300  |   -0.47 2014 |   -1.44 2826 |   -7.83 2175 |  Louisiana
2604  Paige Lofing              =  -1.91      240  |   -0.06 1611 |   -1.85 2986 |  -12.69 2494 |  Montana
2605  Ashley Childers           =  -1.91      204  |   -0.68 2185 |   -1.24 2728 |  -10.94 2378 |  Cornell
2606  Rissi Smith               =  -1.92      116  |   -0.17 1722 |   -1.75 2950 |  -25.54 3017 |  Stonehill
2607  Mason Borcherding         =  -1.92      179  |   -0.46 2003 |   -1.46 2837 |   -3.13 1783 |  Boise St.
2608  Valerie Norwood           =  -1.92      135  |   -2.00 2996 |   +0.08 1545 |  -14.27 2569 |  New Mexico
2609  Sara Barhoum              =  -1.93      268  |   -0.82 2306 |   -1.11 2649 |  -20.63 2859 |  Portland St.
2610  Danyelle London           =  -1.93      131  |   -1.38 2697 |   -0.56 2168 |   -1.37 1627 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Lily Deng Lual            =  -1.93      108  |   -1.63 2818 |   -0.30 1924 |  -33.55 3141 |  Niagara
2612  Kennedy Horton            =  -1.94      177  |   -0.72 2227 |   -1.21 2712 |  -21.96 2902 |  UT Martin
2613  Yolanda Floyd             =  -1.94      269  |   -0.52 2057 |   -1.41 2815 |  -17.32 2719 |  Presbyterian
2614  Kayla Stidham             =  -1.94      139  |   -1.13 2546 |   -0.81 2403 |   -6.55 2079 |  Bowling Green
2615  Cece McNair               =  -1.94      182  |   -0.59 2108 |   -1.35 2786 |  -12.69 2495 |  Milwaukee
2616  Madison Johnson           =  -1.95      250  |   -2.09 3026 |   +0.14 1473 |  -18.54 2763 |  CSU Bakersfield
2617  Ciona Wells               =  -1.95      199  |   -1.74 2890 |   -0.21 1850 |  -15.40 2630 |  North Dakota
2618  Audrey Bhesania           =  -1.96      212  |   -1.36 2688 |   -0.59 2196 |  -16.10 2657 |  Saint Mary's (CA)
2619  Kelsey Langston           =  -1.96      248  |   -2.27 3075 |   +0.32 1284 |  -12.03 2458 |  Cornell
2620  Victoria Baker            =  -1.96      412  |   -0.29 1848 |   -1.67 2919 |  -11.99 2455 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Ne'vaeh Buntley           =  -1.96      247  |   -0.65 2161 |   -1.31 2771 |  -17.21 2714 |  Jackson St.
2622  Lexi Salazar              =  -1.96      221  |   -0.29 1845 |   -1.67 2920 |  -11.44 2420 |  American
2623  Lauren Walker             =  -1.97      157  |   -0.98 2423 |   -0.99 2558 |  -16.88 2696 |  UNI
2624  Cece Bonner               =  -1.97      313  |   -0.13 1688 |   -1.84 2982 |  -13.97 2552 |  Oakland
2625  Susan Fahnbulleh          =  -1.97      254  |   -1.19 2589 |   -0.78 2373 |  -21.97 2903 |  Southeastern La.
2626  Ana Oliveira Dias         =  -1.97      274  |   -0.85 2328 |   -1.12 2661 |  -15.60 2638 |  Georgia St.
2627  Cameron McNamara          =  -1.97      297  |   -1.32 2664 |   -0.65 2252 |   +1.69 1348 |  Bryant
2628  Dianna Blake              =  -1.97      230  |   -1.69 2862 |   -0.28 1912 |  -26.26 3036 |  N.C. Central
2629  Draya Wacker              =  -1.98      111  |   -0.34 1893 |   -1.64 2907 |  -11.56 2429 |  Weber St.
2630  Summer Faleafa            =  -1.98      271  |   -1.69 2859 |   -0.29 1919 |  -12.67 2491 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Hana Predojevic           =  -1.98      372  |   +0.27 1326 |   -2.26 3096 |  -17.52 2724 |  Campbell
2632  Miracle Akpotayobo        =  -1.98      111  |   -1.18 2581 |   -0.80 2396 |  -27.54 3070 |  Alabama A&M
2633  Kiara Williams            =  -1.99      257  |   -1.11 2529 |   -0.88 2479 |   -9.71 2286 |  La Salle
2634  Alma Rashelbach           =  -1.99      141  |   -2.38 3098 |   +0.39 1213 |  -27.57 3072 |  Northern Ky.
2635  Dalayja Hurt-Floyd        =  -1.99      186  |   -1.98 2985 |   -0.01 1632 |  -36.51 3163 |  Southern U.
2636  Adriana Blazquez          =  -1.99      336  |   -0.79 2276 |   -1.20 2708 |   -6.73 2088 |  SIUE
2637  Matilde Motta             =  -2.01      201  |   -1.65 2835 |   -0.36 1969 |  -15.37 2629 |  McNeese
2638  Saniah Tyler              =  -2.01      225  |   -1.92 2962 |   -0.09 1729 |  -14.41 2573 |  Lindenwood
2639  Kyara Champagne           =  -2.01      211  |   -0.26 1812 |   -1.75 2947 |  -26.45 3043 |  Chicago St.
2640  Erin Edmonds              =  -2.01      297  |   -1.31 2661 |   -0.70 2287 |   -0.24 1526 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jayden Terry              =  -2.01      332  |   +0.45 1184 |   -2.46 3127 |  -18.67 2776 |  Wright St.
2642  Ava Stoller               =  -2.01      444  |   -1.41 2716 |   -0.61 2208 |  -17.00 2705 |  Eastern Ill.
2643  Kambili Nelson            =  -2.01      156  |   -1.16 2563 |   -0.86 2458 |  -23.79 2964 |  Mississippi Val.
2644  Arlisha Boston            =  -2.02      125  |   -1.62 2809 |   -0.40 2017 |  -13.63 2536 |  Hampton
2645  Malohni Warren            =  -2.03      189  |   -1.00 2434 |   -1.03 2602 |  -17.23 2716 |  CSU Bakersfield
2646  Chloe Donnell             =  -2.03      242  |   -1.00 2435 |   -1.03 2603 |  -22.12 2910 |  Northwestern St.
2647  Anna Lassan               =  -2.03      147  |   -1.04 2472 |   -0.99 2564 |  -14.24 2567 |  Detroit Mercy
2648  Hannah Richardson         =  -2.03      154  |   -0.30 1863 |   -1.72 2936 |  -19.20 2800 |  Lipscomb
2649  Jade Hamilton-Gill        =  -2.03      197  |   -0.94 2392 |   -1.09 2640 |  -26.82 3052 |  Chicago St.
2650  Laia Monclova             =  -2.03      412  |   -1.28 2643 |   -0.75 2344 |  -12.47 2478 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Ava Miller                =  -2.03      120  |   -2.60 3136 |   +0.57 1074 |   -8.35 2211 |  South Dakota
2652  Kayla Lorenz              =  -2.03      273  |   -0.90 2365 |   -1.13 2662 |  -11.80 2443 |  San Jose St.
2653  Kamryn Kitchen            =  -2.04      346  |   -0.28 1843 |   -1.75 2951 |   -6.36 2065 |  Coastal Carolina
2654  Ryan Oldaker              =  -2.04      251  |   -1.69 2854 |   -0.35 1966 |   -9.93 2299 |  Marist
2655  Breasia Coit              =  -2.04      114  |   -0.90 2361 |   -1.14 2671 |  -24.17 2980 |  Florida A&M
2656  Aeris Macon               =  -2.04      215  |   -1.00 2441 |   -1.04 2605 |  -23.35 2948 |  Grambling
2657  Kelyn Johnson             =  -2.04      162  |   -0.94 2395 |   -1.10 2646 |  -23.26 2946 |  Evansville
2658  Kailani Lindsey           =  -2.04      233  |   -0.76 2254 |   -1.29 2759 |   -3.77 1836 |  Eastern Ky.
2659  NyAsia McKelvey           =  -2.05      280  |   -2.16 3043 |   +0.11 1504 |  -16.86 2694 |  Central Conn. St.
2660  Ava Lamonica              =  -2.05      412  |   -1.64 2827 |   -0.40 2021 |  -10.96 2386 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Lilly Amor                =  -2.05      329  |   +0.88  866 |   -2.93 3179 |   -2.43 1717 |  San Diego
2662  Charlese McClendon        =  -2.05      226  |   -1.51 2765 |   -0.54 2156 |  -15.96 2647 |  Alabama St.
2663  McKayla Miller            =  -2.05      361  |   -0.94 2394 |   -1.11 2652 |  -14.18 2564 |  Lipscomb
2664  Konstantina Mantziori     =  -2.07      292  |   -1.01 2452 |   -1.05 2616 |  -11.95 2453 |  Lindenwood
2665  Amaya Robinson            =  -2.07      184  |   +0.68 1023 |   -2.75 3164 |   -7.82 2174 |  Duquesne
2666  Meioshe Mason             =  -2.08      215  |   -1.07 2499 |   -1.01 2588 |  -19.38 2815 |  Eastern Ill.
2667  Dasia Hyams               =  -2.08      380  |   -0.75 2248 |   -1.33 2777 |  -16.14 2661 |  Houston Christian
2668  Abby Eller                =  -2.10      120  |   -1.77 2903 |   -0.33 1947 |  -21.23 2878 |  Wofford
2669  Olivia Johnson            =  -2.10      150  |   -2.40 3102 |   +0.30 1300 |  -18.73 2781 |  UNC Asheville
2670  Olivia Vick               =  -2.11      176  |   +0.45 1180 |   -2.56 3139 |  -21.33 2881 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kaliya Perry              =  -2.11      292  |   -1.24 2624 |   -0.87 2469 |  -21.05 2871 |  UMES
2672  Haylie Adamski            =  -2.11      310  |   -1.33 2673 |   -0.78 2369 |  -14.65 2594 |  Lafayette
2673  Graecyn Parahi            =  -2.12      247  |   -1.40 2714 |   -0.72 2301 |  -17.78 2738 |  UC Riverside
2674  Kailee Beaudion-Foliaki   =  -2.12      216  |   -0.44 1987 |   -1.68 2922 |   -6.01 2039 |  Northeastern
2675  Anna Rodgers              =  -2.13      263  |   -1.98 2983 |   -0.15 1779 |  -23.57 2954 |  Bellarmine
2676  ALEX.CROUSE               =  -2.13      239  |   -1.05 2485 |   -1.08 2630 |  -10.82 2364 |  SFA
2677  Mya Crawford              =  -2.13      315  |   -1.10 2525 |   -1.03 2601 |   -9.45 2275 |  Drake
2678  Laniah Davis              =  -2.13      162  |   -1.21 2605 |   -0.92 2517 |  -14.61 2592 |  NIU
2679  Kristina Rakotobe         =  -2.14      210  |   -1.35 2681 |   -0.78 2374 |   -8.56 2221 |  UNC Greensboro
2680  Megan Rullo               =  -2.14      100  |   -1.45 2731 |   -0.69 2285 |  -10.99 2390 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Tylissa Henderson         =  -2.14      268  |   -0.66 2180 |   -1.48 2849 |  -23.00 2939 |  Grambling
2682  Maya Zilbershlag          =  -2.14      164  |   -1.18 2575 |   -0.96 2545 |   -4.33 1892 |  Purdue
2683  Morane Dossou             =  -2.15      250  |   -0.28 1834 |   -1.87 2991 |   -7.02 2107 |  UT Arlington
2684  Frode Flos van der Schans =  -2.15      146  |   -2.05 3011 |   -0.11 1739 |  -10.13 2318 |  FIU
2685  Riley Stoker              =  -2.16      133  |   -0.19 1747 |   -1.97 3017 |  -13.82 2547 |  App State
2686  Niveya Henley             =  -2.17      233  |   -0.11 1658 |   -2.06 3039 |  -17.89 2742 |  Saint Mary's (CA)
2687  Madisyn Moore-Nicholson   =  -2.17      171  |   -1.38 2704 |   -0.78 2377 |  -14.58 2590 |  American
2688  Stella Allison            =  -2.17      341  |   -2.22 3059 |   +0.05 1568 |  -18.01 2746 |  Northwestern St.
2689  Falon Bedke               =  -2.17      123  |   -2.58 3133 |   +0.42 1194 |   -4.96 1953 |  Chattanooga
2690  Katie Ledden              =  -2.17      100  |   -1.72 2882 |   -0.45 2071 |  -19.45 2818 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Missy Nuku                =  -2.18      262  |   -2.67 3146 |   +0.50 1123 |  -10.41 2343 |  Sacred Heart
2692  Riley Talbert             =  -2.18      317  |   -0.53 2070 |   -1.65 2909 |  -14.83 2605 |  Kennesaw St.
2693  Hannah Smith              =  -2.18      341  |   -0.12 1669 |   -2.06 3040 |  -11.46 2423 |  Troy
2694  Riley Rismiller           =  -2.18      241  |   -0.49 2026 |   -1.69 2927 |  -19.03 2794 |  Kent St.
2695  Payton Dunbar             =  -2.18      243  |   -0.16 1713 |   -2.02 3029 |  -10.97 2387 |  Providence
2696  Ashanti Dias              =  -2.18      229  |   -0.88 2349 |   -1.30 2766 |  -19.41 2816 |  Long Beach St.
2697  Madison Butcher           =  -2.18      137  |   -1.59 2798 |   -0.59 2198 |  -24.20 2981 |  Cal Poly
2698  Maddy Rendall             =  -2.19      128  |   -0.13 1692 |   -2.05 3038 |  -15.58 2637 |  West Florida
2699  Meja Jägerskog            =  -2.19      126  |   -0.29 1844 |   -1.90 3000 |   -8.60 2223 |  Vermont
2700  Jawelle Daquin            =  -2.19      161  |   -2.02 3003 |   -0.17 1810 |  -28.62 3088 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Laura Vera Ramirez        =  -2.19      352  |   -1.24 2620 |   -0.96 2534 |  -11.73 2440 |  New Haven
2702  Ysabella Von Seipler      =  -2.19      169  |   -0.92 2379 |   -1.27 2748 |  -24.12 2976 |  Cal Poly
2703  Nicole Willardson         =  -2.20      236  |   -1.03 2468 |   -1.17 2689 |   -7.35 2132 |  Weber St.
2704  Genesis Harris            =  -2.21      231  |   -2.25 3069 |   +0.05 1578 |  -20.64 2860 |  Tennessee St.
2705  Noa Lopez Tallon          =  -2.21      261  |   -1.38 2705 |   -0.83 2420 |   -8.80 2234 |  UAlbany
2706  Jayda Maves               =  -2.21      262  |   -1.74 2893 |   -0.47 2091 |  -14.66 2596 |  North Dakota
2707  Makylah Moore             =  -2.21      300  |   -0.32 1877 |   -1.89 2999 |  -20.43 2852 |  UMES
2708  Emmanuelle Broude         =  -2.22      166  |   -1.49 2753 |   -0.73 2322 |  -17.22 2715 |  Wofford
2709  Alia Cordone              =  -2.22      101  |   -2.00 2993 |   -0.22 1857 |  -10.20 2324 |  New Hampshire
2710  Kate McGinnis             =  -2.22      195  |   -0.35 1904 |   -1.87 2990 |  -14.39 2572 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Dakota Alston             =  -2.22      135  |   -1.83 2930 |   -0.40 2014 |  -31.04 3113 |  Morgan St.
2712  Brooke Paquette           =  -2.23      336  |   -1.41 2721 |   -0.81 2406 |  -22.38 2921 |  Stonehill
2713  Kyra Taylor               =  -2.23      151  |   -1.68 2849 |   -0.55 2163 |  -14.77 2602 |  Winthrop
2714  Maya Summerville          =  -2.23      142  |   -1.50 2760 |   -0.73 2310 |  -10.91 2375 |  Northeastern
2715  Kiera Neal                =  -2.24      160  |   -1.24 2622 |   -1.00 2572 |  -10.50 2345 |  Bethune-Cookman
2716  Carley Voce               =  -2.24      116  |   -1.41 2717 |   -0.83 2430 |  -25.39 3012 |  Lafayette
2717  Azjah Reeves              =  -2.24      251  |   -1.00 2440 |   -1.24 2735 |  -19.10 2797 |  Presbyterian
2718  Kylie Morris              =  -2.25      175  |   -1.02 2459 |   -1.22 2720 |  -18.28 2754 |  LIU
2719  Erin Maguire              =  -2.25      243  |   -0.30 1856 |   -1.95 3011 |  -19.46 2819 |  UTRGV
2720  Chasity Wilson            =  -2.25      195  |   -1.39 2709 |   -0.86 2456 |  -25.51 3016 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Evelyn Tounkara           =  -2.25      357  |   -0.81 2296 |   -1.44 2828 |  -15.44 2631 |  Saint Mary's (CA)
2722  Fleur Gamal               =  -2.25      205  |   -1.60 2803 |   -0.65 2249 |  -15.05 2612 |  Colgate
2723  Finley Kennedy            =  -2.27      321  |   -1.26 2634 |   -1.01 2580 |  -13.88 2549 |  West Florida
2724  Sumayah McIntosh          =  -2.27      146  |   -2.34 3087 |   +0.07 1552 |  -24.35 2984 |  Alabama A&M
2725  Nyodie Guerard            =  -2.27      363  |   -2.37 3095 |   +0.10 1520 |  -21.53 2888 |  Mount St. Mary's
2726  Maliyah Lofton            =  -2.27      261  |   -1.76 2900 |   -0.51 2126 |   -5.02 1958 |  Mercer
2727  Iriona Gravley            =  -2.28      171  |   -1.02 2463 |   -1.25 2745 |  -22.01 2904 |  FDU
2728  Dalanna Carter            =  -2.28      362  |   -0.65 2159 |   -1.63 2906 |  -11.35 2416 |  Old Dominion
2729  Kimora Fagan              =  -2.28      131  |   -0.73 2233 |   -1.55 2873 |  -16.33 2669 |  Kansas City
2730  Kyera Thornsbury          =  -2.28      310  |   -0.26 1804 |   -2.03 3032 |   -9.56 2280 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Aaliyah Smith             =  -2.28      342  |   -0.00 1551 |   -2.28 3103 |  -17.26 2718 |  Northern Ariz.
2732  Carla Subirats            =  -2.28      254  |   -2.60 3135 |   +0.31 1286 |   -8.20 2203 |  UMass Lowell
2733  Na'Kayjah Holman          =  -2.29      120  |   -0.81 2292 |   -1.48 2850 |  -22.21 2913 |  UT Martin
2734  Carlotta Cocuzza          =  -2.30      183  |   -1.23 2611 |   -1.07 2626 |  -11.80 2444 |  CSUN
2735  Alexis Davis              =  -2.30      262  |   -1.37 2695 |   -0.93 2520 |  -19.71 2828 |  Norfolk St.
2736  Mariah Reed-Jones         =  -2.30      224  |   -1.56 2782 |   -0.74 2335 |  -24.22 2983 |  Mississippi Val.
2737  Ana Milanovic             =  -2.31      166  |   -1.61 2805 |   -0.70 2288 |   -8.34 2209 |  LMU (CA)
2738  Paris Locke               =  -2.31      268  |   -1.48 2748 |   -0.83 2423 |  -11.46 2422 |  N.C. A&T
2739  India McMahon             =  -2.31      127  |   -1.08 2508 |   -1.23 2724 |  -18.63 2773 |  Northwestern St.
2740  Leah Bullard              =  -2.32      210  |   -1.65 2831 |   -0.66 2261 |  -18.99 2792 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Claire Gregwer            =  -2.32      437  |   -0.75 2245 |   -1.57 2881 |   -3.92 1851 |  Purdue Fort Wayne
2742  Dresha Moore              =  -2.32      314  |   -1.45 2733 |   -0.86 2464 |  -16.91 2700 |  CSU Bakersfield
2743  Karly Fischer             =  -2.32      243  |   -2.07 3019 |   -0.25 1883 |  -11.57 2430 |  Marist
2744  Zoe Mesuch                =  -2.32      433  |   +0.26 1336 |   -2.58 3143 |  -10.81 2360 |  Navy
2745  Chelsea Dike              =  -2.33      112  |   -1.59 2800 |   -0.74 2328 |  -15.48 2633 |  East Carolina
2746  Jesslynn Jalomo           =  -2.33      191  |   -1.08 2505 |   -1.25 2740 |  -16.58 2683 |  UTRGV
2747  Mariah Hardy              =  -2.33      206  |   -1.69 2861 |   -0.64 2240 |  -11.27 2412 |  Bucknell
2748  Shayla Cordis             =  -2.33      156  |   -1.00 2438 |   -1.33 2776 |  -23.61 2956 |  Northern Ariz.
2749  Heidi Smith               =  -2.33      348  |   -1.72 2878 |   -0.61 2219 |  -16.40 2671 |  Morehead St.
2750  Jayci Allen               =  -2.33      359  |   -0.97 2418 |   -1.37 2796 |   -7.63 2158 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kayla Lindsey             =  -2.33      262  |   -1.78 2907 |   -0.56 2169 |  -13.88 2548 |  ULM
2752  Sydney Postell            =  -2.34      162  |   -1.55 2781 |   -0.78 2376 |  -22.44 2924 |  Le Moyne
2753  Molly Joyce               =  -2.34      348  |   -1.36 2683 |   -0.98 2555 |   -1.46 1633 |  South Dakota
2754  Nevaeh Dickman            =  -2.34      468  |   -1.25 2629 |   -1.09 2638 |  -17.25 2717 |  Eastern Ill.
2755  McKenna Hoyt              =  -2.35      103  |   -1.21 2602 |   -1.14 2665 |  -21.58 2890 |  Longwood
2756  Sumer Lee                 =  -2.35      231  |   -1.41 2719 |   -0.94 2524 |  -18.55 2764 |  Cal Poly
2757  Taylor Barner             =  -2.35      246  |   -1.11 2534 |   -1.24 2727 |  -11.34 2415 |  Providence
2758  Charlotte Abraham         =  -2.35      403  |   -1.43 2726 |   -0.92 2515 |   -7.80 2173 |  Washington St.
2759  Natalia Williams          =  -2.35      204  |   -0.15 1704 |   -2.20 3078 |  -12.32 2470 |  Indiana St.
2760  Wesleigh Fergsuon         =  -2.35      172  |   -0.52 2056 |   -1.83 2977 |  -22.51 2927 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Peyton Olufson            =  -2.35      116  |   -0.77 2268 |   -1.58 2889 |  -10.34 2336 |  Saint Louis
2762  Kylani Rookstool          =  -2.36      433  |   -0.10 1651 |   -2.26 3100 |  -16.15 2662 |  Utah St.
2763  Jessica Wangolo           =  -2.36      161  |   -1.14 2557 |   -1.22 2717 |  -22.06 2908 |  Le Moyne
2764  Hannah Fields             =  -2.37      323  |   -1.63 2816 |   -0.73 2323 |  -17.50 2722 |  Houston Christian
2765  Avari Berry               =  -2.37      428  |   -0.66 2174 |   -1.71 2933 |  -10.82 2365 |  McNeese
2766  Savannah Davis            =  -2.37      378  |   -0.13 1681 |   -2.24 3091 |   -6.40 2068 |  Tennessee Tech
2767  Angie Smith               =  -2.37      267  |   -2.49 3122 |   +0.12 1495 |  -16.37 2670 |  Oakland
2768  Liz Udeze                 =  -2.37      151  |   -0.13 1690 |   -2.24 3092 |  -16.90 2699 |  Hawaii
2769  Kayla Solomon             =  -2.37      352  |   -1.93 2968 |   -0.44 2063 |   -5.01 1956 |  UMass Lowell
2770  Jameela James             =  -2.38      147  |   -1.28 2646 |   -1.10 2642 |  -11.68 2435 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Ryan Davis                =  -2.38      214  |   -1.28 2647 |   -1.10 2643 |  -14.82 2604 |  Queens (NC)
2772  Maria Kealy               =  -2.39      249  |   -0.27 1820 |   -2.12 3050 |  -11.91 2449 |  Quinnipiac
2773  Olivia Poulivaati         =  -2.39      296  |   -0.89 2357 |   -1.51 2861 |  -13.22 2520 |  Nevada
2774  Cadence Dykstra           =  -2.39      277  |   -2.34 3091 |   -0.05 1687 |  -14.54 2586 |  Lindenwood
2775  Summer Henderson          =  -2.40      104  |   -1.91 2956 |   -0.49 2106 |  -21.69 2893 |  Winthrop
2776  Laura Frances Willis      =  -2.40      250  |   -1.60 2802 |   -0.80 2394 |  -18.98 2790 |  A&M-Corpus Christi
2777  Dylan Tse                 =  -2.40      119  |   -2.15 3041 |   -0.25 1882 |  -23.24 2943 |  UC Riverside
2778  Simone Pugh-Greaves       =  -2.40      100  |   -2.33 3086 |   -0.06 1700 |  -24.58 2990 |  New Haven
2779  Lily Esparza              =  -2.40      142  |   -1.23 2610 |   -1.18 2694 |  -21.62 2891 |  Denver
2780  Sara Menendez             =  -2.41      117  |   -0.83 2317 |   -1.58 2886 |  -25.14 3007 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Meegan Fahy               =  -2.41      337  |   -0.97 2420 |   -1.44 2825 |   -4.52 1917 |  Purdue Fort Wayne
2782  Laia Izquierdo Altimira   =  -2.41      224  |   -1.84 2932 |   -0.57 2186 |  -10.95 2382 |  Manhattan
2783  Myla Benton               =  -2.41      175  |   -1.15 2560 |   -1.27 2747 |  -10.25 2329 |  Temple
2784  Zoie Lofton               =  -2.42      103  |   -1.57 2787 |   -0.85 2443 |  -31.22 3116 |  Stetson
2785  Jailyn Williams           =  -2.42      351  |   -1.73 2885 |   -0.68 2279 |   -4.93 1949 |  Ga. Southern
2786  Alexa Hocevar             =  -2.42      370  |   -1.20 2595 |   -1.22 2721 |   -4.59 1924 |  Cleveland St.
2787  Imani Warren              =  -2.42      286  |   -1.74 2891 |   -0.68 2274 |   -4.13 1870 |  UTEP
2788  Sophia Priestley          =  -2.43      155  |   -1.61 2806 |   -0.82 2413 |  -31.82 3126 |  Wagner
2789  Dekyra Mitchell           =  -2.43      160  |   -1.14 2559 |   -1.29 2758 |  -34.02 3147 |  Alcorn
2790  Chazlyn Dettor            =  -2.43      240  |   -0.81 2298 |   -1.62 2902 |  -18.73 2780 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Amarah Streiff            =  -2.43      257  |   -1.03 2465 |   -1.41 2811 |  -13.15 2516 |  Colgate
2792  Savannah Stoker           =  -2.44      323  |   +0.61 1072 |   -3.04 3186 |  -14.84 2606 |  Utah Tech
2793  Ana Zesati                =  -2.44      200  |   -0.96 2413 |   -1.48 2848 |  -14.57 2588 |  Manhattan
2794  Claudia Marina Gonzalez   =  -2.45      241  |   -1.31 2662 |   -1.13 2663 |  -22.79 2936 |  Merrimack
2795  Jaida Cameron             =  -2.45      186  |   -1.11 2535 |   -1.33 2778 |  -23.62 2958 |  UMES
2796  Amanda Ajobiewe           =  -2.45      310  |   -1.20 2598 |   -1.24 2736 |   -1.07 1603 |  Georgetown
2797  Julia Hall                =  -2.45      315  |   -1.09 2515 |   -1.36 2789 |  -10.55 2350 |  IU Indy
2798  Ane Valle                 =  -2.45      332  |   -2.44 3111 |   -0.02 1641 |  -10.11 2317 |  FDU
2799  Mia Jordan                =  -2.45      202  |   -2.01 3000 |   -0.45 2069 |  -10.93 2377 |  Fla. Atlantic
2800  Ndeye Sokhna Konteye      =  -2.46      107  |   -1.69 2855 |   -0.77 2363 |  -18.33 2755 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Kaitlyn Adams             =  -2.46      277  |   -1.75 2894 |   -0.72 2306 |  -33.41 3138 |  Texas Southern
2802  Aaliyah Gayles            =  -2.46      322  |   -0.58 2105 |   -1.88 2993 |  -19.44 2817 |  Utah St.
2803  Sol Depetris              =  -2.48      199  |   -0.52 2053 |   -1.96 3014 |  -11.09 2396 |  Bowling Green
2804  Anna Campanelli           =  -2.48      228  |   -1.59 2799 |   -0.89 2488 |  -20.16 2844 |  Kent St.
2805  Gemma Wichmann            =  -2.49      208  |   -1.74 2889 |   -0.75 2338 |  -14.70 2600 |  Loyola Chicago
2806  Hedda Hakanson            =  -2.49      135  |   -1.53 2774 |   -0.96 2536 |  -11.07 2395 |  UMass Lowell
2807  Avery Simmons             =  -2.49      132  |   -0.89 2356 |   -1.61 2900 |  -17.90 2744 |  Loyola Maryland
2808  Kamora Morgan             =  -2.49      273  |   -1.02 2458 |   -1.47 2847 |  -21.47 2885 |  Morehead St.
2809  Bojana Radnjic            =  -2.50      261  |   -2.24 3067 |   -0.25 1888 |   -6.17 2054 |  Idaho St.
2810  Kensley Feltner           =  -2.50      413  |   -0.61 2132 |   -1.89 2996 |  -18.17 2750 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Tanavia Turpin            =  -2.50      322  |   -2.19 3054 |   -0.31 1929 |  -13.71 2540 |  New Haven
2812  Arissa Jenkins            =  -2.50       99  |   -1.21 2601 |   -1.29 2760 |  -23.50 2950 |  Kennesaw St.
2813  Celina Vilcinskas         =  -2.51      220  |   -2.16 3047 |   -0.34 1957 |  -27.40 3067 |  Charleston So.
2814  Olivia Austin             =  -2.51      269  |   -2.60 3138 |   +0.09 1534 |   -9.36 2270 |  Dartmouth
2815  Tyra Robinson             =  -2.52      173  |   -1.85 2938 |   -0.67 2267 |  -13.01 2511 |  SIUE
2816  Aaliyah Grant             =  -2.52      255  |   -1.84 2936 |   -0.68 2272 |  -26.30 3038 |  N.C. Central
2817  Kamryn Wilson             =  -2.53      316  |   -0.95 2402 |   -1.58 2888 |   -7.76 2169 |  Lamar University
2818  Kate Donovan              =  -2.53      217  |   -1.54 2777 |   -0.99 2563 |   -4.07 1864 |  NJIT
2819  Keanna Coburn             =  -2.53      160  |   -1.47 2743 |   -1.06 2619 |  -26.06 3027 |  Mississippi Val.
2820  Jordyn Coleman            =  -2.53      119  |   -1.36 2682 |   -1.18 2692 |  -20.57 2857 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  London Harris             =  -2.54      167  |   -1.48 2751 |   -1.05 2615 |  -17.62 2728 |  North Dakota
2822  Taylor Swanson            =  -2.54      221  |   -2.62 3140 |   +0.09 1538 |  -20.27 2847 |  UC Riverside
2823  Kylah Silver              =  -2.54      252  |   -2.55 3130 |   +0.01 1607 |  -10.04 2310 |  Providence
2824  MADDIE.PENNEY             =  -2.54      307  |   -1.49 2755 |   -1.05 2614 |  -18.59 2768 |  UT Martin
2825  Sini Luukkonen            =  -2.54      343  |   -0.57 2094 |   -1.98 3020 |  -16.89 2697 |  Kent St.
2826  Teniesha Clarke           =  -2.54      219  |   -1.05 2482 |   -1.50 2856 |  -15.30 2627 |  Akron
2827  CC Quigley                =  -2.55      123  |   -2.16 3042 |   -0.39 2007 |  -21.66 2892 |  Lipscomb
2828  Olivia Hilliard           =  -2.55      212  |   -1.20 2596 |   -1.35 2788 |   -7.75 2167 |  East Carolina
2829  Venla Ulander             =  -2.55      249  |   -2.04 3008 |   -0.52 2136 |  -10.84 2367 |  North Ala.
2830  Summer Davis              =  -2.56      315  |   -1.81 2922 |   -0.74 2337 |  -23.65 2959 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Remy Hearn                =  -2.56      195  |   -1.71 2870 |   -0.85 2440 |  -26.71 3050 |  Houston Christian
2832  Kailee Bransford          =  -2.56      169  |   -1.69 2857 |   -0.87 2471 |  -19.30 2809 |  Akron
2833  Natiah Nelson             =  -2.56      248  |   -1.65 2833 |   -0.91 2506 |   -7.17 2120 |  Toledo
2834  Avery Kelley              =  -2.57      353  |   -0.86 2334 |   -1.71 2934 |  -19.89 2836 |  Evansville
2835  Anise Geiger              =  -2.57      188  |   -0.09 1638 |   -2.48 3129 |  -34.22 3150 |  Delaware St.
2836  Amaris Timmons            =  -2.57      123  |   -1.58 2794 |   -0.99 2561 |  -14.14 2563 |  Purdue Fort Wayne
2837  Kyla Hayes                =  -2.57      269  |   -0.27 1824 |   -2.30 3106 |   -3.11 1779 |  St. Bonaventure
2838  Kalise Hill               =  -2.57      278  |   -0.61 2140 |   -1.96 3015 |  -22.79 2935 |  UMES
2839  Lina Fimbo                =  -2.57      318  |   -1.18 2576 |   -1.39 2807 |  -19.60 2822 |  UTRGV
2840  Ophelia Powell            =  -2.58      118  |   -0.98 2424 |   -1.60 2899 |  -24.81 2999 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Janavia Gage              =  -2.59      154  |   -2.07 3021 |   -0.51 2127 |  -12.71 2496 |  Charlotte
2842  Kayten Donley             =  -2.59      450  |   -0.39 1942 |   -2.21 3081 |  -14.57 2587 |  Oral Roberts
2843  Sydney Piekny             =  -2.60      231  |   -0.79 2283 |   -1.81 2965 |  -17.11 2710 |  North Dakota
2844  Teagan Colvin             =  -2.60      377  |   -1.18 2578 |   -1.42 2816 |  -20.69 2863 |  Portland St.
2845  Kailani Merrell           =  -2.61      147  |   -1.99 2990 |   -0.62 2224 |   -8.72 2229 |  George Mason
2846  Nandinkhusel Nyamjav      =  -2.61      351  |   +0.35 1269 |   -2.96 3180 |  -18.67 2777 |  Tennessee St.
2847  Kellyn Hunter             =  -2.61      185  |   -1.42 2723 |   -1.19 2701 |  -25.32 3010 |  Bellarmine
2848  Candela Garcia-Escribano  =  -2.62      398  |   -2.62 3139 |   +0.01 1612 |  -17.77 2737 |  Stetson
2849  Yasmine Djibril           =  -2.62      317  |   -2.07 3020 |   -0.54 2159 |  -11.00 2392 |  Canisius
2850  Taylor Johnson            =  -2.62      149  |   -1.67 2841 |   -0.96 2533 |  -28.03 3076 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Mireia Mustaros           =  -2.62      340  |   -1.61 2807 |   -1.01 2590 |  -22.82 2937 |  Evansville
2852  Deniya Thornton           =  -2.63      248  |   -2.36 3093 |   -0.27 1902 |  -35.43 3156 |  Southern U.
2853  Peyton Dincher            =  -2.63      133  |   -1.63 2820 |   -1.00 2571 |  -27.56 3071 |  Le Moyne
2854  Layke Fields              =  -2.64      170  |   -2.92 3166 |   +0.29 1313 |  -13.05 2512 |  Mercyhurst
2855  Dru Carlton               =  -2.65      336  |   +0.37 1248 |   -3.03 3183 |  -25.96 3025 |  Morgan St.
2856  Tre'Miyah Berry           =  -2.66      174  |   -1.48 2752 |   -1.17 2687 |  -21.48 2886 |  UNC Asheville
2857  Avery Blue                =  -2.66      145  |   -2.05 3012 |   -0.61 2213 |  -36.73 3167 |  Wagner
2858  Tove Caesar               =  -2.66      313  |   -0.61 2139 |   -2.05 3037 |  -17.79 2739 |  Houston Christian
2859  Delora Pricop             =  -2.66      117  |   -0.69 2202 |   -1.97 3019 |  -34.69 3153 |  Northwestern St.
2860  Maryan Eniafe             =  -2.67       99  |   -1.71 2868 |   -0.96 2538 |  -22.04 2905 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Tyra Taylor               =  -2.67      282  |   -1.23 2618 |   -1.44 2827 |  -18.39 2757 |  Ark.-Pine Bluff
2862  Kyori Lloyd               =  -2.67      131  |   -1.92 2960 |   -0.75 2346 |  -25.54 3018 |  UC Riverside
2863  Madeline Gibbs            =  -2.67      185  |   -1.50 2758 |   -1.17 2688 |   -3.93 1853 |  Eastern Wash.
2864  Kenedie Haruna            =  -2.67      243  |   -1.10 2516 |   -1.57 2884 |  -19.91 2838 |  Niagara
2865  Marley Jeffers            =  -2.67      236  |   -2.91 3164 |   +0.24 1368 |  -26.88 3055 |  UMES
2866  Anistan Leu               =  -2.67      217  |   -2.18 3051 |   -0.49 2110 |  -18.74 2783 |  Omaha
2867  Sidney Smith              =  -2.67      179  |   -0.51 2043 |   -2.17 3066 |  -11.58 2431 |  Elon
2868  Nisaa Muhammad            =  -2.68      179  |   -2.25 3068 |   -0.43 2056 |  -10.96 2385 |  UT Arlington
2869  Kyleigh Brown             =  -2.69      393  |   -0.26 1807 |   -2.43 3124 |  -20.38 2850 |  Portland St.
2870  Grace Okih                =  -2.69      177  |   -0.99 2429 |   -1.70 2930 |  -26.45 3044 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Savannah Rowland          =  -2.69      171  |   -1.95 2977 |   -0.74 2331 |  -33.32 3137 |  Bellarmine
2872  Dylande Innocent          =  -2.69      145  |   -0.78 2274 |   -1.91 3003 |  -25.08 3004 |  Presbyterian
2873  Ava Sollenne              =  -2.70      185  |   -0.69 2196 |   -2.02 3027 |  -14.06 2557 |  Quinnipiac
2874  Isys Dunphy               =  -2.71      139  |   -1.57 2788 |   -1.14 2667 |  -24.81 2998 |  Central Conn. St.
2875  Yasmeen Brightwell        =  -2.71      139  |   -0.98 2422 |   -1.73 2941 |  -26.44 3041 |  Presbyterian
2876  Alexa Washington          =  -2.71      283  |   -1.78 2908 |   -0.93 2523 |  -10.23 2327 |  North Florida
2877  Maya Anderson             =  -2.71      261  |   -1.80 2921 |   -0.91 2504 |  -12.13 2464 |  Detroit Mercy
2878  Shun'teria Anumele        =  -2.71      144  |   -1.79 2913 |   -0.93 2519 |  -29.31 3095 |  Alabama A&M
2879  Safiyah Sugapong          =  -2.72      105  |   -2.00 2994 |   -0.72 2304 |  -25.70 3023 |  Denver
2880  Cristen Carter            =  -2.72      246  |   -1.91 2957 |   -0.81 2400 |  -22.06 2907 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Lihi Azouri               =  -2.72      211  |   -0.46 1999 |   -2.26 3099 |  -19.23 2801 |  Saint Mary's (CA)
2882  Kara Bartels              =  -2.72      235  |   -2.33 3084 |   -0.39 2010 |  -26.21 3035 |  Central Mich.
2883  Taziya Harris             =  -2.72      194  |   -1.40 2711 |   -1.33 2775 |  -26.29 3037 |  Alabama A&M
2884  London Gamble             =  -2.73      251  |   -1.94 2971 |   -0.79 2386 |  -19.62 2823 |  UC Riverside
2885  Aaliyah Broadus           =  -2.73      175  |   -1.69 2856 |   -1.05 2609 |  -10.66 2354 |  Wichita St.
2886  Leah Middleton            =  -2.75      442  |   -1.03 2470 |   -1.71 2935 |  -10.33 2335 |  NIU
2887  Raven LeXander            =  -2.75      183  |   -2.01 3001 |   -0.74 2332 |  -22.05 2906 |  Stetson
2888  Bella Edwards             =  -2.75      115  |   -1.01 2444 |   -1.75 2948 |  -20.44 2853 |  Kansas City
2889  Arene Iyekekpolor         =  -2.76      153  |   -1.16 2566 |   -1.60 2897 |  -35.56 3157 |  Alcorn
2890  Cassidy Gladney           =  -2.76      253  |   -1.18 2574 |   -1.59 2894 |  -19.29 2808 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Krystal Haddock           =  -2.77      227  |   -1.95 2976 |   -0.82 2414 |  -22.32 2918 |  Presbyterian
2892  Anaja Hall                =  -2.78      118  |   -2.06 3014 |   -0.72 2305 |  -47.31 3203 |  Southern U.
2893  Shaniyah McCarthy         =  -2.78      152  |   -0.60 2119 |   -2.19 3074 |  -27.33 3065 |  Florida A&M
2894  Naima Diawara             =  -2.79      309  |   -1.19 2585 |   -1.60 2898 |   -9.92 2297 |  Detroit Mercy
2895  Zala Srot                 =  -2.79      239  |   -1.55 2780 |   -1.24 2730 |   -9.02 2246 |  Fordham
2896  Sydney Pettis             =  -2.79      120  |   -1.75 2896 |   -1.05 2610 |  -41.94 3193 |  Texas Southern
2897  Mya Mayberry              =  -2.80      133  |   -1.28 2644 |   -1.52 2868 |  -21.23 2877 |  North Florida
2898  Liana Salamone            =  -2.80      343  |   -1.68 2852 |   -1.12 2657 |  -16.99 2704 |  Central Conn. St.
2899  Tocarra Johnson           =  -2.81      146  |   -1.99 2988 |   -0.82 2417 |  -16.70 2688 |  Winthrop
2900  Breayah Jefferson         =  -2.82      163  |   -1.36 2684 |   -1.46 2838 |  -30.03 3104 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Jasmine Felton            =  -2.82      459  |   -0.83 2320 |   -1.99 3023 |  -16.77 2692 |  Campbell
2902  Jadaya Branch             =  -2.83      367  |   -1.16 2568 |   -1.66 2917 |  -23.83 2969 |  LSU New Orleans
2903  Lila Posthuma             =  -2.83      275  |   -0.60 2124 |   -2.23 3086 |   -9.75 2288 |  Bradley
2904  Aaliyah Baldwin           =  -2.83      350  |   -2.07 3017 |   -0.76 2353 |  -18.00 2745 |  Georgia St.
2905  Lillian Merow             =  -2.84      145  |   -0.62 2142 |   -2.22 3084 |  -30.60 3109 |  Southeastern La.
2906  Ebony Taylor-Smith        =  -2.84      269  |   -0.59 2113 |   -2.25 3095 |  -19.91 2837 |  Long Beach St.
2907  Dariasia Pitts            =  -2.84      231  |   -2.36 3092 |   -0.49 2104 |  -19.95 2839 |  UNC Asheville
2908  Jahzara Leamon            =  -2.85      146  |   -1.82 2929 |   -1.03 2599 |  -36.26 3159 |  Morgan St.
2909  Aloni Oliver              =  -2.86      159  |   -0.63 2147 |   -2.23 3089 |  -24.62 2992 |  CSU Bakersfield
2910  Carlota Rey Martinez      =  -2.86      156  |   -1.91 2959 |   -0.95 2530 |  -15.21 2620 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Jolie Mantz               =  -2.87      232  |   -2.47 3117 |   -0.40 2013 |  -20.40 2851 |  South Alabama
2912  Haley Poser               =  -2.87      285  |   -1.09 2513 |   -1.78 2959 |  -16.23 2667 |  Lafayette
2913  Anja Bukvic               =  -2.87      171  |   -1.03 2467 |   -1.84 2983 |  -10.55 2349 |  Northeastern
2914  Peyton Wohlford           =  -2.88      179  |   -1.36 2686 |   -1.51 2864 |  -22.25 2916 |  Wyoming
2915  Corynne Hauser            =  -2.88      156  |   -1.05 2480 |   -1.83 2976 |  -18.63 2772 |  Kent St.
2916  Aretha Linger             =  -2.88      275  |   -1.34 2675 |   -1.54 2870 |  -20.81 2864 |  Presbyterian
2917  Hailey Buckman            =  -2.89      376  |   -0.83 2315 |   -2.07 3042 |  -20.54 2856 |  Southeast Mo. St.
2918  Lily Ba                   =  -2.90      108  |   -1.74 2892 |   -1.15 2677 |  -21.30 2880 |  Wichita St.
2919  Amber Howard              =  -2.90      255  |   -1.31 2653 |   -1.59 2895 |  -23.18 2941 |  Coppin St.
2920  Ebere Egbirika            =  -2.90      191  |   -1.69 2858 |   -1.21 2715 |  -25.69 3022 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Mireia Jurado             =  -2.91      234  |   -1.20 2597 |   -1.71 2932 |  -14.67 2597 |  Loyola Chicago
2922  Grace Lanier              =  -2.92      425  |   -1.01 2445 |   -1.91 3005 |  -16.75 2689 |  Georgia St.
2923  Londyn Walker             =  -2.93      276  |   -2.50 3124 |   -0.44 2061 |  -17.15 2713 |  Alabama St.
2924  Oliwia Pelka              =  -2.94      302  |   -1.04 2479 |   -1.89 2998 |  -15.75 2641 |  Eastern Mich.
2925  Jayla Koser               =  -2.95      316  |   -2.17 3048 |   -0.78 2371 |  -24.52 2988 |  Mount St. Mary's
2926  Dallas Pierce             =  -2.95      106  |   -1.94 2969 |   -1.01 2586 |  -33.41 3139 |  Delaware St.
2927  Emilie Sorensen           =  -2.95      383  |   -1.98 2986 |   -0.97 2548 |  -11.16 2405 |  NIU
2928  Kendal Moxey              =  -2.95      311  |   -0.55 2085 |   -2.40 3117 |  -19.75 2830 |  Le Moyne
2929  Morgan Boyd               =  -2.95      166  |   -0.24 1789 |   -2.71 3160 |  -21.95 2901 |  McNeese
2930  Da'Naya Ross              =  -2.96      389  |   -0.07 1617 |   -2.89 3175 |  -24.37 2985 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Gianna Ericksen           =  -2.96      253  |   -1.72 2877 |   -1.25 2739 |  -29.74 3101 |  LSU New Orleans
2932  Caroline Eaglin           =  -2.97      225  |   -2.07 3016 |   -0.90 2495 |  -26.46 3046 |  Northern Ky.
2933  Nyah Hardy                =  -2.97      167  |   -1.98 2982 |   -0.99 2567 |  -24.59 2991 |  Eastern Ill.
2934  Ruzgar Christina Boyle    =  -2.98      136  |   -2.13 3035 |   -0.85 2449 |  -18.53 2762 |  Manhattan
2935  Alecia Doyle              =  -2.98      268  |   -2.11 3032 |   -0.87 2470 |  -12.53 2483 |  NIU
2936  Mikayla Taborn            =  -2.98      188  |   -2.23 3061 |   -0.76 2350 |  -22.38 2919 |  Campbell
2937  Alexis Swillis            =  -2.98      340  |   -1.47 2746 |   -1.51 2863 |  -13.31 2523 |  Nevada
2938  Raegan Starks             =  -2.99      318  |   -1.44 2728 |   -1.56 2876 |  -18.58 2767 |  Tennessee St.
2939  Ashley Buragas            =  -2.99      309  |   -2.01 3002 |   -0.98 2556 |  -18.95 2789 |  Le Moyne
2940  Armanda Sindalawa         =  -3.00      280  |   -2.09 3025 |   -0.91 2501 |   -8.32 2208 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Lily Espelet              =  -3.00      310  |   -0.86 2337 |   -2.14 3053 |  -18.98 2791 |  UT Martin
2942  Braelynn Barnett          =  -3.01      140  |   -1.79 2917 |   -1.21 2710 |  -12.75 2498 |  San Diego
2943  Giselle Dogan             =  -3.01      142  |   -1.19 2594 |   -1.82 2971 |  -19.36 2813 |  SIUE
2944  Nikki Stanic              =  -3.01      227  |   -1.16 2567 |   -1.85 2985 |  -17.59 2726 |  Houston Christian
2945  Kaelyn Flowers            =  -3.01      326  |   -1.02 2461 |   -1.99 3022 |  -15.12 2616 |  Kennesaw St.
2946  Dessirae Ulmer            =  -3.03      136  |   -1.51 2763 |   -1.52 2867 |  -29.59 3099 |  Cal Poly
2947  Mercy Lasu                =  -3.03      123  |   -1.93 2965 |   -1.10 2647 |  -38.85 3184 |  Morgan St.
2948  Kendall Dykstra           =  -3.03      234  |   -0.82 2307 |   -2.21 3082 |  -19.31 2811 |  Utah Tech
2949  Mariah Jones              =  -3.04      183  |   -1.13 2548 |   -1.90 3001 |  -31.75 3125 |  Delaware St.
2950  Selenay Tanik             =  -3.04      354  |   -0.87 2343 |   -2.17 3068 |  -23.25 2944 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Allia von Schlegell       =  -3.04      410  |   -0.95 2407 |   -2.09 3045 |  -13.31 2524 |  Valparaiso
2952  Regan Juenemann           =  -3.04      104  |   -1.90 2954 |   -1.15 2674 |  -30.20 3106 |  Omaha
2953  Indiya Bowen              =  -3.04      369  |   -1.18 2580 |   -1.86 2988 |  -17.53 2725 |  Ark.-Pine Bluff
2954  Noemi Arvai               =  -3.05      297  |   -1.63 2814 |   -1.42 2817 |  -22.43 2923 |  Long Beach St.
2955  Kayla Hopson              =  -3.05      298  |   -1.31 2655 |   -1.74 2944 |  -12.84 2503 |  Quinnipiac
2956  Kristen Kelly             =  -3.05      383  |   -1.47 2742 |   -1.58 2890 |  -22.20 2912 |  Merrimack
2957  Olivia Smith              =  -3.06      422  |   -0.79 2282 |   -2.27 3101 |  -18.56 2765 |  UT Martin
2958  Tyler Jones               =  -3.07      246  |   -1.47 2745 |   -1.60 2896 |  -25.56 3020 |  UT Martin
2959  Yazmin Edwards            =  -3.07      174  |   -2.70 3150 |   -0.37 1990 |  -13.50 2530 |  UMass Lowell
2960  Solene Jackson            =  -3.08      177  |   -2.02 3004 |   -1.06 2620 |  -16.61 2686 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Erin Henry                =  -3.08      314  |   -2.08 3022 |   -1.00 2573 |  -16.28 2668 |  ULM
2962  Camryn Golston            =  -3.09      321  |   -0.56 2088 |   -2.53 3133 |  -19.30 2810 |  South Alabama
2963  Jamaria Freeman           =  -3.10      323  |   -2.29 3079 |   -0.80 2397 |  -17.73 2732 |  UNC Asheville
2964  Sara Basaran              =  -3.10      325  |   -1.31 2658 |   -1.79 2961 |  -24.89 3001 |  Northern Ky.
2965  Lakresha Edwards          =  -3.11      376  |   -2.19 3055 |   -0.92 2512 |   -3.00 1773 |  Fordham
2966  Molly Masingale           =  -3.11      287  |   -1.77 2905 |   -1.34 2782 |  -14.10 2559 |  Wofford
2967  Simone Lewis              =  -3.11      161  |   -2.45 3114 |   -0.66 2256 |  -18.74 2784 |  Holy Cross
2968  Asia Keels                =  -3.12      327  |   -1.82 2926 |   -1.31 2768 |  -21.49 2887 |  Norfolk St.
2969  Kailey Kalet              =  -3.13      213  |   -1.02 2454 |   -2.11 3047 |  -14.25 2568 |  Loyola Maryland
2970  Abby Price                =  -3.13      249  |   -1.70 2865 |   -1.43 2821 |  -19.88 2835 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Keelie Kronberger         =  -3.13      289  |   -0.99 2430 |   -2.14 3054 |  -17.50 2723 |  Oral Roberts
2972  Elena Bertrand            =  -3.15      206  |   -2.41 3104 |   -0.74 2329 |  -18.20 2752 |  Lipscomb
2973  Eli Clark                 =  -3.15      367  |   -1.70 2866 |   -1.45 2835 |  -18.63 2771 |  Le Moyne
2974  Sophia Georgiades         =  -3.16      349  |   -1.71 2871 |   -1.44 2829 |  -10.35 2338 |  Boston U.
2975  Eryn McKinzie             =  -3.16      289  |   -1.68 2850 |   -1.47 2846 |  -24.20 2982 |  Southeastern La.
2976  Alexiz Graise             =  -3.17      106  |   -2.38 3096 |   -0.79 2388 |  -38.52 3180 |  Morgan St.
2977  Yar Manyiel               =  -3.17      179  |   -2.67 3145 |   -0.50 2119 |  -24.15 2977 |  Southeast Mo. St.
2978  Amaya Shaw                =  -3.17      253  |   -1.36 2687 |   -1.81 2967 |  -21.29 2879 |  UNC Asheville
2979  Merit Innocent            =  -3.18      348  |   -1.26 2636 |   -1.91 3004 |  -26.87 3054 |  Morgan St.
2980  Aunyai' Deere             =  -3.18      304  |   -1.23 2616 |   -1.95 3010 |  -23.77 2963 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Shania Nichols            =  -3.18      182  |   -1.34 2674 |   -1.84 2984 |  -18.65 2775 |  Kennesaw St.
2982  Lanae Riley               =  -3.18      330  |   -0.65 2163 |   -2.53 3134 |  -22.23 2914 |  Morehead St.
2983  Maya McCorkle             =  -3.19      371  |   -2.38 3097 |   -0.81 2405 |  -26.90 3058 |  Delaware St.
2984  Madison Bush-Lewis        =  -3.19      348  |   -3.50 3196 |   +0.31 1290 |  -10.71 2356 |  Winthrop
2985  Sydney Thomas             =  -3.19      100  |   -0.92 2372 |   -2.28 3102 |  -43.78 3199 |  Prairie View
2986  Daniella Matus            =  -3.20      165  |   -1.15 2562 |   -2.04 3036 |  -17.90 2743 |  Delaware
2987  Stella Sgro               =  -3.20      151  |   -2.13 3038 |   -1.07 2624 |  -38.34 3179 |  Wagner
2988  Nicora Patrick            =  -3.20      164  |   -1.79 2915 |   -1.41 2813 |  -23.88 2971 |  Central Conn. St.
2989  Paula Acin                =  -3.20      168  |   -3.05 3176 |   -0.15 1785 |  -11.62 2434 |  FIU
2990  Kaylynn Janes             =  -3.20      191  |   -3.00 3173 |   -0.20 1844 |  -19.82 2833 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Kayla Sullivan            =  -3.21      149  |   -1.47 2741 |   -1.74 2946 |  -23.98 2973 |  Kennesaw St.
2992  Aliza Murray              =  -3.21      156  |   -2.42 3108 |   -0.79 2387 |  -30.30 3108 |  UMES
2993  Ella Pelletier            =  -3.22      347  |   -1.27 2639 |   -1.95 3009 |  -23.91 2972 |  Stonehill
2994  Ella Wedin                =  -3.24      204  |   -1.79 2916 |   -1.45 2833 |  -22.49 2926 |  Saint Mary's (CA)
2995  Natalie Barnes            =  -3.24      246  |   -1.64 2823 |   -1.61 2901 |  -16.76 2690 |  Samford
2996  Reese Roggenburk          =  -3.26      249  |   -2.37 3094 |   -0.89 2486 |  -26.13 3030 |  Stonehill
2997  Olivia Alvarez            =  -3.29      421  |   -2.01 2999 |   -1.28 2752 |  -13.79 2545 |  Maine
2998  Iva Medugorac             =  -3.29      367  |   -1.80 2920 |   -1.49 2851 |  -24.05 2975 |  Charleston So.
2999  JADORE.HAYES.HAYES        =  -3.29      319  |   -1.08 2501 |   -2.22 3085 |  -14.73 2601 |  South Carolina St.
3000  Aliyah Collins            =  -3.30      361  |   -1.01 2449 |   -2.29 3105 |  -21.83 2900 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kate Allard               =  -3.30      376  |   -0.54 2075 |   -2.76 3165 |   -9.91 2296 |  Boston U.
3002  Jailynn Clayton           =  -3.31      288  |   -2.62 3141 |   -0.68 2277 |  -23.81 2965 |  UMES
3003  Neta Mayshar              =  -3.31      121  |   -1.85 2937 |   -1.47 2843 |  -16.54 2678 |  Vermont
3004  Naiya Carney              =  -3.32      248  |   -3.24 3188 |   -0.09 1727 |  -22.94 2938 |  A&M-Corpus Christi
3005  Laila Hankerson           =  -3.32      241  |   -2.12 3034 |   -1.20 2705 |  -16.46 2674 |  Colgate
3006  Zaria Hurston             =  -3.33      246  |   -2.21 3057 |   -1.12 2658 |  -38.96 3185 |  Southern U.
3007  Kenadi Banks              =  -3.33      138  |   -1.34 2677 |   -1.99 3021 |  -42.88 3194 |  N.C. Central
3008  Molly Corcoran            =  -3.33      114  |   -0.85 2329 |   -2.49 3130 |  -25.28 3008 |  Colgate
3009  Julieta Ceja              =  -3.34      411  |   -3.55 3198 |   +0.21 1403 |  -17.72 2731 |  South Alabama
3010  Janiya Murphy             =  -3.34      181  |   -1.89 2952 |   -1.45 2831 |  -34.14 3148 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Joy Osigwe                =  -3.36      135  |   -1.19 2592 |   -2.17 3067 |  -20.97 2869 |  Fordham
3012  Clara Glad                =  -3.36      442  |   -1.99 2992 |   -1.37 2797 |  -19.25 2804 |  Eastern Ill.
3013  Karmen McDuffie           =  -3.37      105  |   -1.71 2869 |   -1.67 2918 |  -40.83 3191 |  Mount St. Mary's
3014  Laynee Torres-Kahapea     =  -3.38      345  |   -1.35 2680 |   -2.03 3031 |  -21.80 2896 |  Portland St.
3015  Lenora Nkangwen           =  -3.39      196  |   -2.59 3134 |   -0.80 2393 |  -30.70 3110 |  Mount St. Mary's
3016  Praise Matthews           =  -3.40      147  |   -2.39 3101 |   -1.00 2575 |  -28.55 3084 |  Le Moyne
3017  Hillary Offing            =  -3.40      181  |   -1.58 2792 |   -1.82 2973 |  -19.96 2840 |  Valparaiso
3018  Kendal Robinson           =  -3.40      200  |   -1.49 2757 |   -1.91 3002 |  -10.34 2337 |  Wichita St.
3019  Kennedy Coles             =  -3.41      188  |   -1.84 2935 |   -1.57 2879 |  -28.39 3082 |  Niagara
3020  Makayla Legette           =  -3.42      329  |   -2.47 3118 |   -0.95 2528 |  -21.11 2874 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Corniya Clay              =  -3.42      253  |   -1.73 2884 |   -1.70 2928 |  -14.84 2607 |  Canisius
3022  Katie Leonard             =  -3.43      259  |   -1.62 2810 |   -1.81 2969 |  -14.54 2584 |  Cornell
3023  Natalie Huff              =  -3.43      315  |   -1.27 2640 |   -2.15 3060 |  -23.21 2942 |  Southeastern La.
3024  Bailey Burns              =  -3.43      190  |   -2.42 3110 |   -1.01 2579 |  -43.61 3198 |  Texas Southern
3025  Chloe Sisco               =  -3.44      214  |   -2.42 3106 |   -1.02 2597 |  -27.57 3073 |  Chicago St.
3026  Emma Dasovich             =  -3.44      268  |   -1.64 2826 |   -1.80 2962 |  -24.17 2979 |  Northern Ariz.
3027  Nyaluak Dak               =  -3.46      194  |   -1.22 2609 |   -2.23 3090 |  -22.61 2929 |  Omaha
3028  Phoena Dadson             =  -3.47      124  |   -2.00 2995 |   -1.47 2844 |  -35.07 3154 |  Stonehill
3029  Ahmani Klabunde           =  -3.49      271  |   -0.76 2253 |   -2.73 3162 |  -14.53 2583 |  Queens (NC)
3030  Mimi Lazarevic            =  -3.49      143  |   -0.45 1994 |   -3.04 3185 |  -28.61 3087 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Annika Corcoran           =  -3.50      193  |   -2.76 3156 |   -0.74 2333 |  -13.74 2543 |  Cleveland St.
3032  Nahia Esnaola             =  -3.51      193  |   -1.64 2822 |   -1.87 2992 |  -36.53 3164 |  Wagner
3033  Megan Sias                =  -3.51      269  |   -1.29 2648 |   -2.23 3087 |  -29.57 3098 |  Stonehill
3034  Sophie Chard Peloquin     =  -3.52      123  |   -0.93 2385 |   -2.59 3144 |  -32.89 3133 |  UT Martin
3035  Kayla Martin              =  -3.52      273  |   -2.80 3158 |   -0.72 2307 |  -22.77 2934 |  Gardner-Webb
3036  Nina Višnjevac            =  -3.52      212  |   -0.37 1928 |   -3.15 3188 |  -19.26 2805 |  American
3037  Julia Webster             =  -3.52      269  |   -2.29 3077 |   -1.24 2729 |  -27.09 3061 |  Stonehill
3038  Ava Smith                 =  -3.53      302  |   -1.75 2897 |   -1.78 2958 |  -17.60 2727 |  Utah Tech
3039  Zoe Newland               =  -3.53      320  |   -1.88 2947 |   -1.65 2911 |  -22.25 2917 |  Southeast Mo. St.
3040  Maren McKenna             =  -3.54      119  |   -2.17 3049 |   -1.38 2802 |  -21.81 2898 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jade Brown                =  -3.55      245  |   -3.25 3190 |   -0.29 1920 |  -19.67 2825 |  Omaha
3042  Taylor Donaldson          =  -3.55      309  |   -1.38 2702 |   -2.17 3069 |  -20.61 2858 |  Wyoming
3043  Ella Meabon               =  -3.56      307  |   -2.39 3099 |   -1.17 2690 |  -14.48 2579 |  Colgate
3044  Lena Most                 =  -3.57      122  |   -0.70 2205 |   -2.87 3173 |  -31.12 3114 |  Cal Poly
3045  Rylan Buschell            =  -3.57      257  |   -2.97 3171 |   -0.60 2203 |  -28.55 3085 |  Central Mich.
3046  Amy Pateman               =  -3.59      124  |   -1.74 2887 |   -1.85 2987 |  -30.87 3111 |  UC Riverside
3047  Izabella Asp              =  -3.59      173  |   -0.95 2406 |   -2.64 3155 |  -14.69 2599 |  UMass Lowell
3048  Cadence Johnson           =  -3.60      159  |   -2.42 3107 |   -1.18 2693 |  -21.73 2894 |  UAlbany
3049  Payton Miller             =  -3.61      357  |   -2.11 3031 |   -1.50 2858 |  -19.12 2799 |  Northwestern St.
3050  Marianah Achol            =  -3.62      266  |   -1.93 2964 |   -1.69 2925 |  -37.53 3171 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Triniti Ralston           =  -3.62      285  |   -2.34 3090 |   -1.28 2756 |  -26.61 3048 |  Bellarmine
3052  Talia Harris              =  -3.62      312  |   -1.19 2587 |   -2.43 3126 |  -21.08 2873 |  Kent St.
3053  Janae Tyler               =  -3.62      177  |   -1.58 2791 |   -2.04 3035 |  -27.97 3075 |  Kent St.
3054  Katarina Veljovic         =  -3.63      274  |   -1.95 2974 |   -1.68 2921 |  -26.70 3049 |  Niagara
3055  Danaeja Romero- Ah Sam    =  -3.63      286  |   -1.32 2663 |   -2.31 3108 |  -24.56 2989 |  Georgia St.
3056  Dezuray McGill            =  -3.63      225  |   -2.25 3070 |   -1.38 2803 |  -16.05 2653 |  North Florida
3057  Caitlin Lord              =  -3.65      107  |   -2.19 3053 |   -1.46 2840 |  -37.09 3168 |  A&M-Corpus Christi
3058  Jaela Smith               =  -3.65      193  |   -2.23 3063 |   -1.42 2818 |  -37.54 3172 |  Alcorn
3059  Kailyn Berry              =  -3.66      279  |   -1.63 2819 |   -2.03 3033 |  -22.64 2931 |  Long Beach St.
3060  Vanessa Wimberly          =  -3.67      294  |   -1.98 2987 |   -1.68 2923 |  -23.82 2966 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Kristen Johnson           =  -3.67      236  |   -1.59 2796 |   -2.08 3044 |  -22.69 2932 |  Florida A&M
3062  Breana Delaney            =  -3.67      284  |   -2.16 3044 |   -1.51 2862 |  -26.86 3053 |  Stonehill
3063  Sidney Skrobot            =  -3.67      147  |   -3.15 3184 |   -0.52 2140 |  -26.19 3034 |  Western Ill.
3064  Faye Williams             =  -3.68      253  |   -2.60 3137 |   -1.08 2631 |  -26.13 3031 |  Southeast Mo. St.
3065  Janessa Williams          =  -3.69      342  |   -1.74 2886 |   -1.96 3013 |  -17.12 2711 |  LIU
3066  DeAvion Wilson            =  -3.71      343  |   -1.76 2902 |   -1.95 3012 |  -33.50 3140 |  Texas Southern
3067  Jaida Helm                =  -3.72      281  |   -1.19 2588 |   -2.54 3136 |  -30.26 3107 |  Delaware St.
3068  Sierra Chambers           =  -3.73      385  |   -1.84 2934 |   -1.89 2995 |  -12.07 2461 |  Nevada
3069  Michaela Bogans           =  -3.73      327  |   -3.23 3187 |   -0.50 2113 |  -34.35 3152 |  Texas Southern
3070  Sophia Zufelt             =  -3.73      287  |   -1.56 2784 |   -2.17 3070 |  -18.80 2786 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Alana Shields             =  -3.75      199  |   -1.69 2860 |   -2.06 3041 |  -37.70 3175 |  Prairie View
3072  Asia Wilson               =  -3.76      325  |   -1.23 2619 |   -2.52 3132 |  -14.47 2578 |  Buffalo
3073  Demya Porter              =  -3.76      219  |   -2.26 3072 |   -1.50 2859 |  -37.60 3174 |  Southern U.
3074  Briana Young              =  -3.76      198  |   -2.22 3060 |   -1.54 2871 |  -19.07 2795 |  Buffalo
3075  Payton Futch              =  -3.77      188  |   -2.28 3076 |   -1.49 2853 |  -23.57 2953 |  Little Rock
3076  Mackenzie Joseph          =  -3.79      169  |   -2.09 3024 |   -1.69 2926 |  -34.22 3151 |  LSU New Orleans
3077  Laura Ring                =  -3.79      258  |   -1.67 2844 |   -2.12 3049 |  -13.72 2542 |  Manhattan
3078  Sophia Ross               =  -3.79      146  |   -2.58 3132 |   -1.22 2716 |  -27.83 3074 |  UNC Asheville
3079  Princess Anderson         =  -3.80      346  |   -2.15 3040 |   -1.65 2910 |  -27.51 3069 |  Grambling
3080  TRINITY.BUTLER            =  -3.80      272  |   -2.23 3062 |   -1.58 2885 |  -16.04 2652 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Gaia Castelli             =  -3.83      261  |   -1.68 2847 |   -2.15 3058 |  -27.47 3068 |  Northern Ky.
3082  Persais Williams          =  -3.83      235  |   -2.45 3113 |   -1.37 2798 |  -25.08 3006 |  Florida A&M
3083  Maja Dilen                =  -3.84      240  |   -1.58 2795 |   -2.26 3097 |  -24.67 2994 |  Wright St.
3084  Nihoa Dunn                =  -3.85      314  |   -0.65 2169 |   -3.19 3191 |  -23.82 2968 |  Portland St.
3085  Kati Ollilainen           =  -3.87      346  |   -3.12 3182 |   -0.74 2336 |  -19.23 2802 |  Wyoming
3086  Sarah Hurley              =  -3.87      251  |   -1.68 2851 |   -2.19 3075 |  -13.69 2538 |  Cleveland St.
3087  Kiyla Fowler              =  -3.88      224  |   -1.52 2767 |   -2.36 3115 |  -28.60 3086 |  Mount St. Mary's
3088  Noelle Hubert             =  -3.89      364  |   -2.45 3112 |   -1.44 2823 |  -25.61 3021 |  Northern Ky.
3089  Lucia Chico Fernandez     =  -3.91      128  |   -1.72 2881 |   -2.19 3076 |  -36.46 3161 |  Long Beach St.
3090  Amira Ofunniyin           =  -3.91      207  |   -2.46 3115 |   -1.45 2832 |  -25.82 3024 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Lamaria Estridge          =  -3.91      245  |   -1.32 2668 |   -2.59 3145 |  -23.73 2962 |  Saint Peter's
3092  Jade Campbell             =  -3.92      146  |   -1.99 2989 |   -1.93 3008 |  -38.78 3183 |  Niagara
3093  Aaliyah Youngblood        =  -3.95      390  |   -0.28 1829 |   -3.67 3204 |   -8.70 2228 |  Indiana St.
3094  Favour Anyaele            =  -3.95      282  |   -3.34 3192 |   -0.61 2215 |  -22.73 2933 |  Stetson
3095  Bray'ana Miles            =  -3.96      495  |   -2.53 3127 |   -1.43 2822 |  -23.53 2951 |  Coppin St.
3096  Blessing Teamer           =  -3.99      162  |   -2.42 3109 |   -1.57 2883 |  -33.19 3134 |  Little Rock
3097  Chrishunti Walker         =  -4.02      116  |   -2.51 3125 |   -1.50 2860 |  -47.42 3204 |  Alcorn
3098  Taryn Thompson            =  -4.02      210  |   -2.68 3147 |   -1.34 2781 |  -27.05 3060 |  Gardner-Webb
3099  Terren Coffil             =  -4.02      359  |   -1.23 2612 |   -2.80 3170 |  -20.33 2849 |  South Alabama
3100  Mia Smith                 =  -4.03      175  |   -1.89 2949 |   -2.14 3052 |  -28.06 3077 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Lauren Nelson             =  -4.03      190  |   -1.87 2945 |   -2.17 3065 |  -39.64 3186 |  Alcorn
3102  Tacko Sy                  =  -4.05      144  |   -1.86 2944 |   -2.18 3073 |  -40.55 3189 |  Bellarmine
3103  Marina Artero             =  -4.05      436  |   -2.70 3151 |   -1.34 2784 |  -23.66 2960 |  Evansville
3104  Ixana Winters             =  -4.05      357  |   -2.16 3046 |   -1.88 2994 |  -25.07 3003 |  Mississippi Val.
3105  Leigha Acoff              =  -4.05      211  |   -1.65 2829 |   -2.40 3118 |  -33.23 3135 |  Bellarmine
3106  Jazlyn Johnson            =  -4.06      119  |   -1.65 2828 |   -2.41 3119 |  -47.09 3202 |  Alcorn
3107  Jordan Jackson            =  -4.06      384  |   -0.56 2093 |   -3.50 3200 |  -18.01 2747 |  Houston Christian
3108  Dejah Morris              =  -4.08      219  |   -1.89 2950 |   -2.18 3072 |  -37.58 3173 |  Texas Southern
3109  Jamie Kent                =  -4.08      374  |   -1.65 2832 |   -2.43 3123 |  -23.33 2947 |  Merrimack
3110  Madison Holden            =  -4.08      350  |   -0.75 2249 |   -3.33 3197 |  -26.03 3026 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Samari Taylor             =  -4.10      372  |   -1.85 2940 |   -2.25 3094 |  -27.02 3059 |  Coppin St.
3112  Mazzy O'Brien             =  -4.11      213  |   -2.81 3161 |   -1.30 2762 |  -29.11 3092 |  Chicago St.
3113  Tajenae Gooden            =  -4.12      350  |   -0.48 2020 |   -3.64 3203 |  -31.16 3115 |  LSU New Orleans
3114  Micah Cooper              =  -4.14      240  |   -1.10 2524 |   -3.04 3184 |  -32.71 3132 |  Southeastern La.
3115  Violeta Rojas             =  -4.14      279  |   -2.31 3081 |   -1.84 2980 |  -27.13 3063 |  Niagara
3116  Rosie Akot                =  -4.15      164  |   -3.23 3186 |   -0.92 2510 |  -31.66 3123 |  Long Beach St.
3117  Leekaya Burke Perryman    =  -4.16      137  |   -1.62 2811 |   -2.53 3135 |  -35.35 3155 |  Omaha
3118  Addison Melton            =  -4.16      365  |   -1.38 2698 |   -2.78 3167 |  -20.69 2862 |  Tennessee St.
3119  Sana'a Garrett            =  -4.16      305  |   -1.74 2888 |   -2.42 3122 |  -24.65 2993 |  Norfolk St.
3120  Annarose Tyre             =  -4.17      400  |   -1.00 2437 |   -3.17 3190 |  -15.07 2614 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  LaNicia Parker            =  -4.18      326  |   -1.80 2919 |   -2.37 3116 |  -20.97 2870 |  UNC Asheville
3122  Keona McGee               =  -4.20      383  |   -1.56 2785 |   -2.64 3153 |  -25.44 3014 |  Chicago St.
3123  Alana Powell              =  -4.22      398  |   -2.65 3143 |   -1.57 2882 |  -23.82 2967 |  Mount St. Mary's
3124  Mariam Alowonle           =  -4.22      159  |   -2.08 3023 |   -2.14 3055 |  -43.38 3197 |  Grambling
3125  Becca Milon               =  -4.26      289  |   -2.06 3013 |   -2.20 3079 |  -23.39 2949 |  Northwestern St.
3126  Sylia Vigka               =  -4.26      105  |   -2.12 3033 |   -2.15 3057 |  -50.18 3205 |  Wagner
3127  Gabrielle Edo             =  -4.26      241  |   -2.81 3160 |   -1.45 2836 |  -33.97 3146 |  LSU New Orleans
3128  Layla Mapp                =  -4.28      125  |   -1.72 2879 |   -2.56 3140 |  -46.10 3201 |  Wagner
3129  Coumba Keita              =  -4.29      224  |   -3.69 3202 |   -0.60 2206 |  -31.63 3122 |  Bellarmine
3130  Shiriah Harris            =  -4.33      228  |   -2.75 3153 |   -1.58 2887 |  -26.40 3040 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Nseije Ortiz              =  -4.36      276  |   -3.08 3180 |   -1.28 2754 |  -20.88 2866 |  CSU Bakersfield
3132  Johari Hall               =  -4.37      156  |   -1.58 2790 |   -2.80 3169 |  -31.52 3120 |  Lafayette
3133  Zara Sestan               =  -4.38      403  |   -3.59 3199 |   -0.79 2384 |  -26.37 3039 |  Charleston So.
3134  Sille-Liis Mölder         =  -4.40      253  |   -2.26 3071 |   -2.14 3056 |  -23.73 2961 |  A&M-Corpus Christi
3135  Abigail Shoff             =  -4.42      332  |   -2.21 3058 |   -2.21 3083 |  -20.29 2848 |  Saint Mary's (CA)
3136  CHASE.THOMAS              =  -4.43      534  |   -2.32 3083 |   -2.10 3046 |  -12.59 2486 |  South Carolina St.
3137  Jada Landers              =  -4.44      208  |   -2.86 3162 |   -1.58 2892 |  -38.76 3182 |  Texas Southern
3138  Dacarra Ward              =  -4.45      278  |   -2.11 3030 |   -2.34 3111 |  -25.29 3009 |  Southeast Mo. St.
3139  Avani Tella               =  -4.45      247  |   -3.54 3197 |   -0.91 2505 |  -12.50 2481 |  Mercer
3140  Jah'Nae Stevens           =  -4.45      145  |   -1.82 2928 |   -2.63 3150 |  -32.53 3130 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Rhian Comery              =  -4.45      401  |   -0.28 1833 |   -4.18 3208 |  -27.11 3062 |  LSU New Orleans
3142  Jordan Brooks             =  -4.51      225  |   -2.50 3123 |   -2.01 3026 |  -26.90 3057 |  Gardner-Webb
3143  Olivia Borsutzki          =  -4.51      294  |   -2.78 3157 |   -1.74 2942 |  -28.11 3079 |  Merrimack
3144  Dzenifera Rieksta         =  -4.53      244  |   -2.11 3029 |   -2.42 3121 |  -31.74 3124 |  Northern Ky.
3145  Courtney Swider           =  -4.57      179  |   -2.14 3039 |   -2.43 3125 |  -25.50 3015 |  Wofford
3146  Agatha Agba               =  -4.58      191  |   -2.42 3105 |   -2.17 3063 |  -39.65 3187 |  Wagner
3147  Taylor Crawford           =  -4.59      138  |   -1.72 2883 |   -2.87 3172 |  -37.09 3169 |  Mississippi Val.
3148  Valentina Vrcan           =  -4.59      323  |   -2.03 3006 |   -2.56 3141 |  -20.81 2865 |  Central Conn. St.
3149  Alaina Nettles            =  -4.65      133  |   -1.78 2910 |   -2.87 3171 |  -43.22 3195 |  Charleston So.
3150  Talia Zurinskas           =  -4.65      118  |   -1.86 2942 |   -2.79 3168 |  -36.61 3165 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Genesis Schneeberg        =  -4.65      303  |   -2.29 3078 |   -2.36 3114 |  -23.59 2955 |  Campbell
3152  Eboni Clay                =  -4.66      444  |   -3.67 3200 |   -0.99 2566 |  -27.34 3066 |  N.C. Central
3153  Amanda Baumgarte          =  -4.66      326  |   -2.69 3149 |   -1.97 3018 |  -14.54 2585 |  Manhattan
3154  Sophie Locatelli          =  -4.67      415  |   -2.96 3170 |   -1.71 2931 |  -20.16 2843 |  Stetson
3155  Zainab Olalekan           =  -4.67      192  |   -1.78 2911 |   -2.89 3174 |  -19.23 2803 |  UTEP
3156  Asha Walker               =  -4.67      172  |   -2.55 3129 |   -2.12 3051 |  -31.86 3127 |  A&M-Corpus Christi
3157  Valentina Saric           =  -4.68      340  |   -3.45 3194 |   -1.23 2725 |  -26.11 3028 |  Mount St. Mary's
3158  Alisha Nunley             =  -4.68      226  |   -3.32 3191 |   -1.36 2791 |  -43.29 3196 |  Southern U.
3159  Niah Rhodes               =  -4.68      317  |   -0.74 2237 |   -3.94 3205 |  -23.11 2940 |  Florida A&M
3160  Jayden Scott              =  -4.71      398  |   -1.45 2730 |   -3.27 3194 |  -22.59 2928 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Mahogany Cottingham       =  -4.74      280  |   -3.85 3205 |   -0.89 2485 |  -32.60 3131 |  Delaware St.
3162  Chloe Crawford            =  -4.74      206  |   -2.13 3036 |   -2.62 3149 |  -36.46 3162 |  N.C. Central
3163  Delaney Cooper            =  -4.76      205  |   -2.57 3131 |   -2.19 3077 |  -33.30 3136 |  Coppin St.
3164  Kayce Hyman               =  -4.76      293  |   -2.76 3155 |   -2.01 3025 |  -29.74 3100 |  Bellarmine
3165  Diamond Fields            =  -4.77      188  |   -2.66 3144 |   -2.11 3048 |  -15.26 2624 |  St. Bonaventure
3166  Telynn Lee-Rose           =  -4.79      360  |   -2.95 3169 |   -1.84 2981 |  -28.11 3080 |  Mississippi Val.
3167  Jayla Cornelius           =  -4.81      322  |   -2.17 3050 |   -2.64 3154 |  -37.38 3170 |  Texas Southern
3168  Kaylie Carr               =  -4.81      261  |   -2.49 3121 |   -2.32 3109 |  -35.92 3158 |  Prairie View
3169  Rylee Sagester            =  -4.85      336  |   -1.54 2776 |   -3.31 3196 |  -24.50 2987 |  Wright St.
3170  Janai Jordan              =  -4.87      313  |   -2.81 3159 |   -2.07 3043 |  -18.72 2779 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Emerson Thompson          =  -4.90      295  |   -2.64 3142 |   -2.26 3098 |  -23.87 2970 |  Campbell
3172  Jailenn Green             =  -4.92      231  |   -2.27 3074 |   -2.65 3158 |  -33.69 3143 |  Central Mich.
3173  Destinie Gordon           =  -4.93      407  |   -2.51 3126 |   -2.41 3120 |  -27.21 3064 |  LSU New Orleans
3174  Saray White               =  -5.02      171  |   -2.24 3065 |   -2.78 3166 |  -24.99 3002 |  CSUN
3175  Jacque Giron              =  -5.02      213  |   -3.25 3189 |   -1.78 2957 |  -40.66 3190 |  Prairie View
3176  Joi Williams              =  -5.09      339  |   -3.36 3193 |   -1.73 2938 |  -26.13 3029 |  Merrimack
3177  Ja'la Douglas             =  -5.10      318  |   -2.46 3116 |   -2.63 3151 |  -31.01 3112 |  Mississippi Val.
3178  Gabby Sweeney             =  -5.10      205  |   -3.08 3179 |   -2.02 3030 |  -17.00 2706 |  Rider
3179  Sierra Patricio           =  -5.10      287  |   -2.94 3168 |   -2.16 3061 |  -26.76 3051 |  Saint Peter's
3180  Jada Johnson              =  -5.11      121  |   -1.55 2779 |   -3.56 3201 |  -51.12 3207 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Iva Cholakoska            =  -5.12      240  |   -2.47 3119 |   -2.65 3157 |  -34.15 3149 |  Charleston So.
3182  Skye Pepp                 =  -5.15      383  |   -3.15 3185 |   -1.99 3024 |  -29.99 3103 |  Delaware St.
3183  Sophia Edwin              =  -5.21      462  |   -3.03 3174 |   -2.17 3071 |  -26.46 3045 |  LSU New Orleans
3184  Bryana Block              =  -5.32      412  |   -3.67 3201 |   -1.66 2913 |  -28.45 3083 |  Mississippi Val.
3185  Mihjae Hayes              =  -5.37      435  |   -2.02 3005 |   -3.34 3198 |  -30.19 3105 |  Morgan St.
3186  Sydnei Marshall           =  -5.40      383  |   -1.82 2925 |   -3.58 3202 |  -29.49 3097 |  Mississippi Val.
3187  Sofia Ekh                 =  -5.43      387  |   -3.14 3183 |   -2.29 3104 |  -28.07 3078 |  Charleston So.
3188  Grace Strickland          =  -5.53      286  |   -2.99 3172 |   -2.54 3137 |  -39.71 3188 |  Texas Southern
3189  Eva Andrews               =  -5.54      328  |   -2.30 3080 |   -3.25 3193 |  -28.64 3090 |  Mount St. Mary's
3190  Victoria Morris           =  -5.55      544  |   -2.92 3165 |   -2.63 3152 |  -26.45 3042 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Alyssa Febres             =  -5.56      277  |   -2.48 3120 |   -3.07 3187 |  -26.90 3056 |  Presbyterian
3192  Alivia Landy              =  -5.58      279  |   -4.59 3206 |   -1.00 2568 |  -37.75 3176 |  Wagner
3193  Jalyn Moore               =  -5.60      366  |   -2.69 3148 |   -2.91 3177 |  -26.13 3032 |  Niagara
3194  Lauren Cummings           =  -5.69      240  |   -2.39 3100 |   -3.30 3195 |  -36.70 3166 |  Charleston So.
3195  Kenya Ramsey              =  -5.73      149  |   -3.08 3178 |   -2.65 3159 |  -51.71 3208 |  Morgan St.
3196  Jada Morgan               =  -5.78      179  |   -2.87 3163 |   -2.90 3176 |  -45.75 3200 |  Alcorn
3197  Chardae Rumph             =  -5.94      250  |   -2.94 3167 |   -3.00 3182 |  -38.11 3177 |  Morgan St.
3198  Skylah Kemp               =  -6.09      282  |   -2.10 3028 |   -3.99 3206 |  -36.36 3160 |  Delaware St.
3199  Mia Carter                =  -6.09      266  |   -3.09 3181 |   -3.00 3181 |  -32.23 3128 |  Chicago St.
3200  Sami Mancini              =  -6.12      242  |   -1.99 2991 |   -4.12 3207 |  -33.72 3144 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Jisca Bila                =  -6.18      222  |   -2.72 3152 |   -3.45 3199 |  -38.59 3181 |  Niagara
3202  Joyce Mulumba             =  -6.23      254  |   -3.06 3177 |   -3.16 3189 |  -38.11 3178 |  Mississippi Val.
3203  Jillian Dingler           =  -6.26      442  |   -3.71 3204 |   -2.55 3138 |  -21.76 2895 |  Central Conn. St.
3204  Kaiden Kreinhagen         =  -6.27      473  |   -3.05 3175 |   -3.22 3192 |  -25.55 3019 |  Evansville
3205  Shrouq Amer               =  -6.38      374  |   -3.47 3195 |   -2.92 3178 |  -33.85 3145 |  N.C. Central
3206  Janna Dauer               =  -6.42      166  |   -3.69 3203 |   -2.72 3161 |  -50.78 3206 |  Wagner
3207  Lana Beslic               =  -7.26      292  |   -4.61 3207 |   -2.65 3156 |  -41.45 3192 |  Wagner
3208  Marisa Gant               =  -7.30      322  |   -4.70 3208 |   -2.60 3148 |  -33.58 3142 |  Chicago St.
```
